<!-- atualizado: 09/12/2026 - 19:41:16 -->

<h1 align="center">📊 DATASUS - SIHD</h1>

<p align="center">
  <a href="https://github.com/MiguelReisB/SIHD-DATASUS/actions/workflows/sync-sihd.yml"><img alt="GitHub Actions" src="https://img.shields.io/github/actions/workflow/status/MiguelReisB/SIHD-DATASUS/sync-sihd.yml?label=GitHub%20Actions&amp;logo=githubactions&amp;style=for-the-badge&amp;logoColor=white"></a>
  <img alt="Última atualização" src="https://img.shields.io/static/v1?label=%C3%9Altima%20atualiza%C3%A7%C3%A3o&amp;message=09%2F12%2F2026%20-%2019%3A41%3A16&amp;style=for-the-badge&amp;color=blue">
</p>

Espelho **não oficial** e automatizado dos arquivos do **SIHD/SUS** publicados pelo DATASUS, atualizado todos os dias.

Os arquivos ficam nas [Releases](https://github.com/MiguelReisB/SIHD-DATASUS/releases/tag/arquivos), fora do histórico do Git, então clonar o repositório é rápido.

Fonte oficial: `ftp://ftp2.datasus.gov.br/public/sistemas/dsweb/SIHD/Programas/`

## Como baixar

**Um arquivo:** clique no nome nas tabelas abaixo ou abra o [Release](https://github.com/MiguelReisB/SIHD-DATASUS/releases/tag/arquivos).

> Os itens *Source code* do Release **não** contêm os arquivos do DATASUS. Pode desconsiderar.

**Tudo de uma vez, no Windows (PowerShell):**

```powershell
mkdir DATASUS; cd DATASUS
$ProgressPreference = 'SilentlyContinue'
$r = irm https://api.github.com/repos/MiguelReisB/SIHD-DATASUS/releases/tags/arquivos
irm "$($r.assets_url)?per_page=100" | ForEach-Object { iwr $_.browser_download_url -OutFile $_.name -UseBasicParsing }
```

**Linux ou Mac:**

```bash
mkdir DATASUS && cd DATASUS
url=$(curl -s https://api.github.com/repos/MiguelReisB/SIHD-DATASUS/releases/tags/arquivos | grep -o '"assets_url": *"[^"]*"' | cut -d'"' -f4)
curl -s "$url?per_page=100" | grep -o '"browser_download_url": *"[^"]*"' | cut -d'"' -f4 | xargs -n1 curl -LO
```

**Com o [GitHub CLI](https://cli.github.com) (após `gh auth login`):**

```bash
gh release download arquivos --repo MiguelReisB/SIHD-DATASUS --dir DATASUS
```

## SIHD2

| Arquivo | Tamanho | Data no DATASUS |
|---|---|---|
| [SIHD2_2360.exe](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/SIHD2_2360.exe) | 59.6 MB | 13/11/2026 |
| [SIHD2_2350.exe](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/SIHD2_2350.exe) | 58.9 MB | 18/10/2026 |
| [leiame_SIHD2.txt](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/leiame_SIHD2.txt) | 734 KB | 13/11/2026 |

## SISAIH01

| Arquivo | Tamanho | Data no DATASUS |
|---|---|---|
| [sisaih01_ver2550.exe](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/sisaih01_ver2550.exe) | 16.4 MB | 18/11/2026 |
| [sisaih01_ver2542.exe](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/sisaih01_ver2542.exe) | 25.2 MB | 24/11/2026 |
| [sisaih01_ver2541.exe](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/sisaih01_ver2541.exe) | 16.0 MB | 02/11/2026 |
| [sisaih01_ver2540.exe](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/sisaih01_ver2540.exe) | 25.2 MB | 19/10/2026 |
| [sisaih01_leiame.txt](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/sisaih01_leiame.txt) | 393 KB | 18/11/2026 |

## DSIHD017

Baixe só o arquivo do **seu estado**, da competência que vai processar, e coloque na pasta de instalação do SIHD2. Os comandos de baixar tudo trazem todos os estados.

Formato do nome: `DSIHD017_UF_AAAAMM.ZIP`, em que UF é o código IBGE do estado.

| Código | UF | Arquivo | Tamanho | Data no DATASUS |
|---|---|---|---|---|
| 11 | RO | [DSIHD017_11_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_11_202610.ZIP) | 2.0 MB | 11/11/2026 |
| 11 | RO | [DSIHD017_11_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_11_202609.ZIP) | 2.0 MB | 15/10/2026 |
| 12 | AC | [DSIHD017_12_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_12_202610.ZIP) | 756 KB | 11/11/2026 |
| 12 | AC | [DSIHD017_12_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_12_202609.ZIP) | 828 KB | 15/10/2026 |
| 13 | AM | [DSIHD017_13_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_13_202610.ZIP) | 3.9 MB | 11/11/2026 |
| 13 | AM | [DSIHD017_13_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_13_202609.ZIP) | 3.9 MB | 15/10/2026 |
| 14 | RR | [DSIHD017_14_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_14_202610.ZIP) | 445 KB | 11/11/2026 |
| 14 | RR | [DSIHD017_14_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_14_202609.ZIP) | 437 KB | 15/10/2026 |
| 15 | PA | [DSIHD017_15_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_15_202610.ZIP) | 8.5 MB | 11/11/2026 |
| 15 | PA | [DSIHD017_15_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_15_202609.ZIP) | 8.6 MB | 15/10/2026 |
| 16 | AP | [DSIHD017_16_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_16_202610.ZIP) | 908 KB | 11/11/2026 |
| 16 | AP | [DSIHD017_16_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_16_202609.ZIP) | 894 KB | 15/10/2026 |
| 17 | TO | [DSIHD017_17_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_17_202610.ZIP) | 1.6 MB | 11/11/2026 |
| 17 | TO | [DSIHD017_17_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_17_202609.ZIP) | 1.6 MB | 15/10/2026 |
| 21 | MA | [DSIHD017_21_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_21_202610.ZIP) | 7.2 MB | 11/11/2026 |
| 21 | MA | [DSIHD017_21_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_21_202609.ZIP) | 7.2 MB | 15/10/2026 |
| 22 | PI | [DSIHD017_22_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_22_202610.ZIP) | 3.3 MB | 11/11/2026 |
| 22 | PI | [DSIHD017_22_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_22_202609.ZIP) | 3.3 MB | 15/10/2026 |
| 23 | CE | [DSIHD017_23_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_23_202610.ZIP) | 9.1 MB | 11/11/2026 |
| 23 | CE | [DSIHD017_23_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_23_202609.ZIP) | 9.0 MB | 15/10/2026 |
| 24 | RN | [DSIHD017_24_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_24_202610.ZIP) | 3.0 MB | 11/11/2026 |
| 24 | RN | [DSIHD017_24_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_24_202609.ZIP) | 3.0 MB | 15/10/2026 |
| 25 | PB | [DSIHD017_25_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_25_202610.ZIP) | 3.8 MB | 11/11/2026 |
| 25 | PB | [DSIHD017_25_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_25_202609.ZIP) | 3.8 MB | 15/10/2026 |
| 26 | PE | [DSIHD017_26_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_26_202610.ZIP) | 9.8 MB | 11/11/2026 |
| 26 | PE | [DSIHD017_26_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_26_202609.ZIP) | 9.8 MB | 15/10/2026 |
| 27 | AL | [DSIHD017_27_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_27_202610.ZIP) | 2.6 MB | 11/11/2026 |
| 27 | AL | [DSIHD017_27_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_27_202609.ZIP) | 2.6 MB | 15/10/2026 |
| 28 | SE | [DSIHD017_28_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_28_202610.ZIP) | 1.8 MB | 11/11/2026 |
| 28 | SE | [DSIHD017_28_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_28_202609.ZIP) | 1.8 MB | 15/10/2026 |
| 29 | BA | [DSIHD017_29_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_29_202610.ZIP) | 14.8 MB | 11/11/2026 |
| 29 | BA | [DSIHD017_29_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_29_202609.ZIP) | 14.9 MB | 15/10/2026 |
| 31 | MG | [DSIHD017_31_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_31_202610.ZIP) | 24.4 MB | 11/11/2026 |
| 31 | MG | [DSIHD017_31_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_31_202609.ZIP) | 24.2 MB | 15/10/2026 |
| 32 | ES | [DSIHD017_32_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_32_202610.ZIP) | 4.5 MB | 11/11/2026 |
| 32 | ES | [DSIHD017_32_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_32_202609.ZIP) | 4.5 MB | 15/10/2026 |
| 33 | RJ | [DSIHD017_33_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_33_202610.ZIP) | 14.1 MB | 11/11/2026 |
| 33 | RJ | [DSIHD017_33_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_33_202609.ZIP) | 14.1 MB | 15/10/2026 |
| 35 | SP | [DSIHD017_35_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_35_202610.ZIP) | 44.3 MB | 11/11/2026 |
| 35 | SP | [DSIHD017_35_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_35_202609.ZIP) | 44.2 MB | 15/10/2026 |
| 41 | PR | [DSIHD017_41_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_41_202610.ZIP) | 16.5 MB | 11/11/2026 |
| 41 | PR | [DSIHD017_41_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_41_202609.ZIP) | 16.4 MB | 15/10/2026 |
| 42 | SC | [DSIHD017_42_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_42_202610.ZIP) | 10.5 MB | 11/11/2026 |
| 42 | SC | [DSIHD017_42_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_42_202609.ZIP) | 10.4 MB | 15/10/2026 |
| 43 | RS | [DSIHD017_43_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_43_202610.ZIP) | 13.0 MB | 11/11/2026 |
| 43 | RS | [DSIHD017_43_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_43_202609.ZIP) | 12.5 MB | 15/10/2026 |
| 50 | MS | [DSIHD017_50_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_50_202610.ZIP) | 3.1 MB | 11/11/2026 |
| 50 | MS | [DSIHD017_50_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_50_202609.ZIP) | 3.1 MB | 15/10/2026 |
| 51 | MT | [DSIHD017_51_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_51_202610.ZIP) | 4.0 MB | 11/11/2026 |
| 51 | MT | [DSIHD017_51_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_51_202609.ZIP) | 3.9 MB | 15/10/2026 |
| 52 | GO | [DSIHD017_52_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_52_202610.ZIP) | 6.8 MB | 11/11/2026 |
| 52 | GO | [DSIHD017_52_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_52_202609.ZIP) | 6.8 MB | 15/10/2026 |
| 53 | DF | [DSIHD017_53_202610.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_53_202610.ZIP) | 3.4 MB | 11/11/2026 |
| 53 | DF | [DSIHD017_53_202609.ZIP](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/DSIHD017_53_202609.ZIP) | 3.4 MB | 15/10/2026 |

## Instaladores (primeira instalação)

| Arquivo | Tamanho | Data no DATASUS |
|---|---|---|
| [INSTALL_SIHD.exe](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/INSTALL_SIHD.exe) | 7.8 MB | 31/01/2012 |
| [INSTALACAO_SISAIH0102.exe](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/INSTALACAO_SISAIH0102.exe) | 9.5 MB | 31/01/2012 |
| [Firebird-1.5.5.4926-3-Win32.exe](https://github.com/MiguelReisB/SIHD-DATASUS/releases/download/arquivos/Firebird-1.5.5.4926-3-Win32.exe) | 2.7 MB | 31/01/2012 |

## Créditos

- Ideia do espelho: [RenatoKR](https://github.com/RenatoKR) e seus repositórios [SIASUS](https://github.com/RenatoKR/SIASUS) e [SIGTAP](https://github.com/RenatoKR/SIGTAP).
- Tabela Unificada de Procedimentos: [RenatoKR/SIGTAP](https://github.com/RenatoKR/SIGTAP), também não oficial, mas funciona como espelho, assim como este repositório.
- Arquivos: Ministério da Saúde / DATASUS.

## Dados públicos

Os arquivos são públicos e mantidos pelo Ministério da Saúde. Este repositório apenas facilita o acesso para download.

---

Última atualização dos arquivos: **09/12/2026 - 19:41:16** (Brasília)
