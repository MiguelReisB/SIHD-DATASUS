#!/usr/bin/env python3
"""Script que serve de espelho dos arquivos do SIHD. Usa apenas a biblioteca padrão do Python.

  python sync.py simular  ->  mostra o que seria baixado/apagado (não grava nada)
  python sync.py          ->  baixa para as pastas locais (que o git ignora)
  python sync.py publicar ->  envia para o Release e gera o README (usado no Actions)
"""
import datetime
import ftplib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HOST, PORTA = "ftp2.datasus.gov.br", 21
PASTA_FTP = "/public/sistemas/dsweb/SIHD/Programas"
RAIZ = Path(__file__).resolve().parent
TAG = "arquivos"  # nome do Release que guarda os binários

# (pasta, subpasta no FTP, padrão, divisor, quantos grupos manter)
# O número entre parênteses é a versão. Divisor 10 agrupa 2360, 2361, 2362...
# para manter o pacote completo junto com as correções dele.
FILTROS = [
    ("sihd2", "", r"^SIHD2_(\d{4})\.exe$", 10, 2),
    ("sisaih01", "", r"^sisaih01_ver(\d{4})\.exe$", 10, 2),
    ("dsihd017", "DSIHD017", r"^DSIHD017_\d{2}_(\d{6})\.zip$", 1, 2),
]
# Nomes fixos. Os documentos são sempre baixados de novo.
INSTALADORES = ["INSTALL_SIHD.exe", "INSTALACAO_SISAIH0102.exe",
                "Firebird-1.5.5.4926-3-Win32.exe"]
DOCUMENTOS = {"leiame_SIHD2.txt": "sihd2", "sisaih01_leiame.txt": "sisaih01"}


def conectar():
    ftp = ftplib.FTP(encoding="latin-1")
    ftp.connect(HOST, PORTA, timeout=60)
    ftp.login()
    ftp.voidcmd("TYPE I")
    return ftp


def montar_plano(ftp):
    """Decide o que deve existir. Retorna (arquivos, pastas completas, falhas)."""
    plano, completas, falhas = [], set(), []

    def item(pasta, sub, nome, doc=False):
        caminho = "/".join(p for p in (PASTA_FTP, sub, nome) if p)
        ftp.voidcmd("TYPE I")  # a listagem muda para modo texto, que recusa SIZE
        plano.append({"pasta": pasta, "nome": nome, "ftp": caminho,
                      "tamanho": ftp.size(caminho), "doc": doc})

    for pasta, sub, padrao, divisor, quantos in FILTROS:
        try:
            ftp.cwd(f"{PASTA_FTP}/{sub}")
            nomes = [n.rsplit("/", 1)[-1] for n in ftp.nlst()]
        except ftplib.error_perm as erro:
            falhas.append(f"{pasta}: não consegui listar ({erro})")
            continue
        versoes = {n: int(m[1]) // divisor for n in nomes if (m := re.match(padrao, n, re.I))}
        if not versoes:
            falhas.append(f"{pasta}: nada casa com {padrao}. Últimos nomes na pasta: "
                          + ", ".join(sorted(nomes)[-10:]))
            continue
        grupos = sorted(set(versoes.values()))[-quantos:]
        for nome in sorted(n for n, v in versoes.items() if v in grupos):
            item(pasta, sub, nome)
        completas.add(pasta)

    ftp.cwd(PASTA_FTP)
    raiz = set(ftp.nlst())
    for nome in INSTALADORES + list(DOCUMENTOS):
        if nome not in raiz:
            falhas.append(f"{nome}: não está no FTP")
        elif nome in DOCUMENTOS:
            item(DOCUMENTOS[nome], "", nome, doc=True)
        else:
            item("instaladores", "", nome)
    return plano, completas, falhas


def baixar(ftp, arquivo):
    destino = RAIZ / arquivo["pasta"] / arquivo["nome"]
    if (not arquivo["doc"] and destino.exists()
            and destino.stat().st_size == arquivo["tamanho"]):
        return destino
    destino.parent.mkdir(exist_ok=True)
    parcial = destino.with_name(destino.name + ".part")
    try:
        with open(parcial, "wb") as saida:
            ftp.retrbinary("RETR " + arquivo["ftp"], saida.write)
        parcial.replace(destino)
    finally:
        parcial.unlink(missing_ok=True)
    return destino


def obsoletos(nomes, plano, pasta, padrao):
    manter = {a["nome"] for a in plano}
    return [n for n in nomes if n not in manter and re.match(padrao, n, re.I)]


def local(ftp, plano, completas, simular):
    for arquivo in plano:
        destino = RAIZ / arquivo["pasta"] / arquivo["nome"]
        if arquivo["doc"] or not destino.exists() or destino.stat().st_size != arquivo["tamanho"]:
            mb = arquivo["tamanho"] / 1024 / 1024
            print(f"baixar  {arquivo['pasta']}/{arquivo['nome']} ({mb:.1f} MB)")
            if not simular:
                baixar(ftp, arquivo)
    for pasta, _, padrao, _, _ in FILTROS:
        if pasta in completas and (RAIZ / pasta).is_dir():
            nomes = [a.name for a in (RAIZ / pasta).iterdir()]
            for nome in obsoletos(nomes, plano, pasta, padrao):
                print(f"apagar  {pasta}/{nome}")
                if not simular:
                    (RAIZ / pasta / nome).unlink()


def release(*args):
    return subprocess.run(["gh", "release", *args], check=True,
                          stdout=subprocess.PIPE, text=True).stdout


def publicar(plano, completas):
    try:
        publicados = json.loads(release("view", TAG, "--json", "assets"))["assets"]
    except subprocess.CalledProcessError:
        release("create", TAG, "--title", "Arquivos SIHD",
                "--notes", "Versões atuais, atualizadas automaticamente.")
        publicados = []
    tamanhos = {a["name"]: a["size"] for a in publicados}

    for arquivo in plano:
        if not arquivo["doc"] and tamanhos.get(arquivo["nome"]) == arquivo["tamanho"]:
            continue
        print("enviar ", arquivo["nome"])
        # conexão nova por arquivo: o envio demora e o FTP pode derrubar a antiga
        with conectar() as ftp:
            caminho = baixar(ftp, arquivo)
        release("upload", TAG, str(caminho), "--clobber")

    # só chega aqui se todos os envios deram certo
    for pasta, _, padrao, _, _ in FILTROS:
        if pasta in completas:
            for nome in obsoletos(tamanhos, plano, pasta, padrao):
                print("apagar ", nome)
                release("delete-asset", TAG, nome, "--yes")


MARCA = "Última atualização dos arquivos:"


def gerar_readme(plano):
    repo = os.environ["GITHUB_REPOSITORY"]
    base = f"https://github.com/{repo}/releases/download/{TAG}"
    api = f"https://api.github.com/repos/{repo}/releases/tags/{TAG}"
    linhas = [
        "# DATASUS - SIHD",
        "",
        "Espelho **não oficial** e automatizado dos arquivos do SIHD/SUS publicados pelo DATASUS.",
        f"Fonte: `ftp://{HOST}{PASTA_FTP}`.",
        "",
        "## Como baixar",
        "",
        "**Um arquivo:** clique no nome nas tabelas abaixo ou abra o "
        f"[Release](https://github.com/{repo}/releases/tag/{TAG}).",
        "",
        "> Os itens *Source code* do Release **não** contêm os arquivos do SIHD. Pode apenas desconsiderar.",
        "",
        "**Tudo de uma vez, no Windows (PowerShell):**",
        "",
        "```powershell",
        "mkdir SIHD; cd SIHD",
        "$ProgressPreference = 'SilentlyContinue'",
        f"(irm {api}).assets | ForEach-Object {{ iwr $_.browser_download_url -OutFile $_.name -UseBasicParsing }}",
        "```",
        "",
        "**Linux ou Mac:**",
        "",
        "```bash",
        "mkdir SIHD && cd SIHD",
        f"curl -s {api} | grep -o '\"browser_download_url\": *\"[^\"]*\"' | cut -d'\"' -f4 | xargs -n1 curl -LO",
        "```",
        "",
        "**Com o [GitHub CLI](https://cli.github.com) (após `gh auth login`):**",
        "",
        "```bash",
        f"gh release download {TAG} --repo {repo} --dir SIHD",
        "```",
        "",
        "Tabela Unificada: [repositório SIGTAP](https://github.com/RenatoKR/SIGTAP) também não oficial, mas funciona como um espelho, assim como este repositório.",
        "Créditos para [RenatoKR](https://github.com/RenatoKR).",
    ]
    titulos = {
        "sihd2": "SIHD2",
        "sisaih01": "SISAIH01",
        "dsihd017": "DSIHD017 (o número do meio é o código IBGE da UF)",
        "instaladores": "Instaladores (primeira instalação)",
    }
    for pasta in dict.fromkeys(a["pasta"] for a in plano):
        linhas += ["", f"## {titulos[pasta]}", ""]
        if pasta == "dsihd017":
            linhas += [
                "Baixe só o arquivo do **seu estado**, da competência que vai processar, "
                "e coloque na pasta de instalação do SIHD2.",
                "Os comandos de baixar tudo trazem todos os estados.",
                "",
                "Formato do nome: `DSIHD017_UF_AAAAMM.ZIP`. Códigos de UF:",
                "",
                "11 RO · 12 AC · 13 AM · 14 RR · 15 PA · 16 AP · 17 TO · 21 MA · 22 PI · "
                "23 CE · 24 RN · 25 PB · 26 PE · 27 AL · 28 SE · 29 BA · 31 MG · 32 ES · "
                "33 RJ · 35 SP · 41 PR · 42 SC · 43 RS · 50 MS · 51 MT · 52 GO · 53 DF",
                "",
            ]
        if pasta == "dsihd017":
            linhas += ["| Código | UF | Arquivo | Tamanho |", "|---|---|---|---|"]
            ufs = {
                "11": "RO", "12": "AC", "13": "AM", "14": "RR", "15": "PA",
                "16": "AP", "17": "TO", "21": "MA", "22": "PI", "23": "CE",
                "24": "RN", "25": "PB", "26": "PE", "27": "AL", "28": "SE",
                "29": "BA", "31": "MG", "32": "ES", "33": "RJ", "35": "SP",
                "41": "PR", "42": "SC", "43": "RS", "50": "MS", "51": "MT",
                "52": "GO", "53": "DF",
            }
        else:
            linhas += ["| Arquivo | Tamanho |", "|---|---|"]
        for a in sorted((a for a in plano if a["pasta"] == pasta),
                        key=lambda a: a["nome"], reverse=True):
            if pasta == "dsihd017":
                match = re.match(r"^DSIHD017_(\d{2})_", a["nome"], re.I)
                codigo = match.group(1) if match else ""
                linhas.append(f"| {codigo} | {ufs.get(codigo, '')} | [{a['nome']}]({base}/{a['nome']}) | {a['tamanho'] / 1024 / 1024:.1f} MB |")
            else:
                linhas.append(f"| [{a['nome']}]({base}/{a['nome']}) | {a['tamanho'] / 1024 / 1024:.1f} MB |")
    linhas += [
        "",
        "## Dados públicos",
        "",
        "Arquivos públicos mantidos pelo Ministério da Saúde. "
        "Este repositório apenas facilita o acesso para download dos arquivos.",
        "",
        "---",
        "",
    ]
    corpo = "\n".join(linhas) + "\n" + MARCA
    readme = RAIZ / "README.md"
    # Só muda a data quando o resto muda, para não gerar um commit por dia
    if readme.exists() and readme.read_text(encoding="utf-8").startswith(corpo):
        return
    brasilia = datetime.timezone(datetime.timedelta(hours=-3))
    agora = datetime.datetime.now(brasilia).strftime("%d/%m/%Y %H:%M")
    readme.write_text(f"{corpo} {agora} (Brasília)\n", encoding="utf-8")


def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else "baixar"
    if modo not in ("simular", "baixar", "publicar"):
        print(__doc__)
        return 2
    with conectar() as ftp:
        plano, completas, falhas = montar_plano(ftp)
        if modo != "publicar":
            local(ftp, plano, completas, simular=modo == "simular")
    if modo == "publicar":
        publicar(plano, completas)
        gerar_readme(plano)
    total = sum(a["tamanho"] for a in plano) / 1024 / 1024
    print(f"Total dos arquivos atuais: {total:.0f} MB")
    for falha in falhas:
        print("ERRO:", falha)
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
