# DATASUS - SIHD

Espelho **não oficial** e automatizado dos arquivos do SIHD/SUS publicados pelo DATASUS.
Fonte: `ftp://ftp2.datasus.gov.br/public/sistemas/dsweb/SIHD/Programas`.

## Como baixar

**Um arquivo:** clique no nome nas tabelas abaixo ou abra o [Release](https://github.com/MiguelReisB/SIHD-SUS/releases/tag/arquivos).

> Os itens *Source code* do Release **não** contêm os arquivos do SIHD.

**Tudo de uma vez, no Windows (PowerShell):**

```powershell
mkdir SIHD; cd SIHD
$ProgressPreference = 'SilentlyContinue'
(irm https://api.github.com/repos/MiguelReisB/SIHD-SUS/releases/tags/arquivos).assets | ForEach-Object { iwr $_.browser_download_url -OutFile $_.name -UseBasicParsing }
```

**Linux ou Mac:**

```bash
mkdir SIHD && cd SIHD
curl -s https://api.github.com/repos/MiguelReisB/SIHD-SUS/releases/tags/arquivos | grep -o '"browser_download_url": *"[^"]*"' | cut -d'"' -f4 | xargs -n1 curl -LO
```

**Com o [GitHub CLI](https://cli.github.com) (após `gh auth login`):**

```bash
gh release download arquivos --repo MiguelReisB/SIHD-SUS --dir SIHD
```

Tabela Unificada: [repositório SIGTAP](https://github.com/RenatoKR/SIGTAP).

## SIHD2

| Arquivo | Tamanho |
|---|---|
| [leiame_SIHD2.txt](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/leiame_SIHD2.txt) | 0.7 MB |
| [SIHD2_2360.exe](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/SIHD2_2360.exe) | 59.6 MB |
| [SIHD2_2350.exe](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/SIHD2_2350.exe) | 58.9 MB |

## SISAIH01

| Arquivo | Tamanho |
|---|---|
| [sisaih01_ver2550.exe](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/sisaih01_ver2550.exe) | 16.4 MB |
| [sisaih01_ver2542.exe](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/sisaih01_ver2542.exe) | 25.2 MB |
| [sisaih01_ver2541.exe](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/sisaih01_ver2541.exe) | 16.0 MB |
| [sisaih01_ver2540.exe](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/sisaih01_ver2540.exe) | 25.2 MB |
| [sisaih01_leiame.txt](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/sisaih01_leiame.txt) | 0.4 MB |

## DSIHD017 (o número do meio é o código IBGE da UF)

Baixe só o arquivo do **seu estado**, da competência que vai processar, e coloque na pasta de instalação do SIHD2.
Os comandos de baixar tudo trazem todos os estados.

Formato do nome: `DSIHD017_UF_AAAAMM.ZIP`. Códigos de UF:

11 RO · 12 AC · 13 AM · 14 RR · 15 PA · 16 AP · 17 TO · 21 MA · 22 PI · 23 CE · 24 RN · 25 PB · 26 PE · 27 AL · 28 SE · 29 BA · 31 MG · 32 ES · 33 RJ · 35 SP · 41 PR · 42 SC · 43 RS · 50 MS · 51 MT · 52 GO · 53 DF

| Código | UF | Arquivo | Tamanho |
|---|---|---|---|
| 53 | DF | [DSIHD017_53_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_53_202610.ZIP) | 3.4 MB |
| 53 | DF | [DSIHD017_53_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_53_202609.ZIP) | 3.4 MB |
| 52 | GO | [DSIHD017_52_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_52_202610.ZIP) | 6.8 MB |
| 52 | GO | [DSIHD017_52_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_52_202609.ZIP) | 6.8 MB |
| 51 | MT | [DSIHD017_51_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_51_202610.ZIP) | 4.0 MB |
| 51 | MT | [DSIHD017_51_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_51_202609.ZIP) | 3.9 MB |
| 50 | MS | [DSIHD017_50_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_50_202610.ZIP) | 3.1 MB |
| 50 | MS | [DSIHD017_50_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_50_202609.ZIP) | 3.1 MB |
| 43 | RS | [DSIHD017_43_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_43_202610.ZIP) | 13.0 MB |
| 43 | RS | [DSIHD017_43_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_43_202609.ZIP) | 12.5 MB |
| 42 | SC | [DSIHD017_42_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_42_202610.ZIP) | 10.5 MB |
| 42 | SC | [DSIHD017_42_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_42_202609.ZIP) | 10.4 MB |
| 41 | PR | [DSIHD017_41_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_41_202610.ZIP) | 16.5 MB |
| 41 | PR | [DSIHD017_41_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_41_202609.ZIP) | 16.4 MB |
| 35 | SP | [DSIHD017_35_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_35_202610.ZIP) | 44.3 MB |
| 35 | SP | [DSIHD017_35_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_35_202609.ZIP) | 44.2 MB |
| 33 | RJ | [DSIHD017_33_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_33_202610.ZIP) | 14.1 MB |
| 33 | RJ | [DSIHD017_33_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_33_202609.ZIP) | 14.1 MB |
| 32 | ES | [DSIHD017_32_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_32_202610.ZIP) | 4.5 MB |
| 32 | ES | [DSIHD017_32_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_32_202609.ZIP) | 4.5 MB |
| 31 | MG | [DSIHD017_31_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_31_202610.ZIP) | 24.4 MB |
| 31 | MG | [DSIHD017_31_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_31_202609.ZIP) | 24.2 MB |
| 29 | BA | [DSIHD017_29_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_29_202610.ZIP) | 14.8 MB |
| 29 | BA | [DSIHD017_29_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_29_202609.ZIP) | 14.9 MB |
| 28 | SE | [DSIHD017_28_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_28_202610.ZIP) | 1.8 MB |
| 28 | SE | [DSIHD017_28_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_28_202609.ZIP) | 1.8 MB |
| 27 | AL | [DSIHD017_27_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_27_202610.ZIP) | 2.6 MB |
| 27 | AL | [DSIHD017_27_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_27_202609.ZIP) | 2.6 MB |
| 26 | PE | [DSIHD017_26_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_26_202610.ZIP) | 9.8 MB |
| 26 | PE | [DSIHD017_26_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_26_202609.ZIP) | 9.8 MB |
| 25 | PB | [DSIHD017_25_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_25_202610.ZIP) | 3.8 MB |
| 25 | PB | [DSIHD017_25_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_25_202609.ZIP) | 3.8 MB |
| 24 | RN | [DSIHD017_24_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_24_202610.ZIP) | 3.0 MB |
| 24 | RN | [DSIHD017_24_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_24_202609.ZIP) | 3.0 MB |
| 23 | CE | [DSIHD017_23_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_23_202610.ZIP) | 9.1 MB |
| 23 | CE | [DSIHD017_23_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_23_202609.ZIP) | 9.0 MB |
| 22 | PI | [DSIHD017_22_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_22_202610.ZIP) | 3.3 MB |
| 22 | PI | [DSIHD017_22_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_22_202609.ZIP) | 3.3 MB |
| 21 | MA | [DSIHD017_21_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_21_202610.ZIP) | 7.2 MB |
| 21 | MA | [DSIHD017_21_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_21_202609.ZIP) | 7.2 MB |
| 17 | TO | [DSIHD017_17_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_17_202610.ZIP) | 1.6 MB |
| 17 | TO | [DSIHD017_17_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_17_202609.ZIP) | 1.6 MB |
| 16 | AP | [DSIHD017_16_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_16_202610.ZIP) | 0.9 MB |
| 16 | AP | [DSIHD017_16_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_16_202609.ZIP) | 0.9 MB |
| 15 | PA | [DSIHD017_15_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_15_202610.ZIP) | 8.5 MB |
| 15 | PA | [DSIHD017_15_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_15_202609.ZIP) | 8.6 MB |
| 14 | RR | [DSIHD017_14_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_14_202610.ZIP) | 0.4 MB |
| 14 | RR | [DSIHD017_14_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_14_202609.ZIP) | 0.4 MB |
| 13 | AM | [DSIHD017_13_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_13_202610.ZIP) | 3.9 MB |
| 13 | AM | [DSIHD017_13_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_13_202609.ZIP) | 3.9 MB |
| 12 | AC | [DSIHD017_12_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_12_202610.ZIP) | 0.7 MB |
| 12 | AC | [DSIHD017_12_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_12_202609.ZIP) | 0.8 MB |
| 11 | RO | [DSIHD017_11_202610.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_11_202610.ZIP) | 2.0 MB |
| 11 | RO | [DSIHD017_11_202609.ZIP](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/DSIHD017_11_202609.ZIP) | 2.0 MB |

## Instaladores (primeira instalação)

| Arquivo | Tamanho |
|---|---|
| [INSTALL_SIHD.exe](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/INSTALL_SIHD.exe) | 7.8 MB |
| [INSTALACAO_SISAIH0102.exe](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/INSTALACAO_SISAIH0102.exe) | 9.5 MB |
| [Firebird-1.5.5.4926-3-Win32.exe](https://github.com/MiguelReisB/SIHD-SUS/releases/download/arquivos/Firebird-1.5.5.4926-3-Win32.exe) | 2.7 MB |

## Dados públicos

Arquivos públicos mantidos pelo Ministério da Saúde. Este repositório apenas facilita o acesso.

---

Última atualização dos arquivos: 08/12/2026 19:31 (Brasília)
