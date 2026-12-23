<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img src="assets/brand/banner-pt-BR-light.svg" width="100%" alt="Frequência de vazamentos de código-fonte e de material pré-lançamento: uma auditoria dos instrumentos que a mediriam. 6 de 6 instrumentos desqualificados, 10 de 10 controles passam, um resultado negativo; critérios do pré-registro, cadeia de hash SHA-256, 122 entradas do inventário de números do artigo ligadas a um campo da fonte">
</picture>

<h3>Nenhum dos seis instrumentos auditados mede vazamentos de código-fonte e de material pré-lançamento sob todos os oito critérios, então nenhum fornece uma série para testar se esses vazamentos estão ficando mais frequentes. Este pacote reúne a evidência selada, os dados congelados que podem ser publicados e as verificações que rodam sobre eles.</h3>

<p><b>Limites:</b> este é um resultado negativo sobre instrumentos, não uma estimativa de frequência, tendência ou risco. Os 1122 documentos apresentados à SEC atendem a um filtro declarado e aguardam avaliação por revisores humanos. Nenhum foi contabilizado como incidente.</p>

[![Código: Apache-2.0](https://img.shields.io/badge/código-Apache--2.0-blue.svg)](LICENSE)
[![Dados e texto: CC BY 4.0](https://img.shields.io/badge/dados_e_texto-CC_BY_4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11 ou superior](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![828 testes passando](https://img.shields.io/badge/testes-828_passing-brightgreen.svg)](tests/)
[![CI](https://github.com/ulissesflores/gta6-leak-frequency/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/gta6-leak-frequency/actions/workflows/ci.yml)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/gta6-leak-frequency/blob/main/colab/replication.ipynb)
[![Em conformidade com REUSE](https://img.shields.io/badge/REUSE-compliant-green.svg)](REUSE.toml)
[![Reprodutível: cadeia SHA-256](https://img.shields.io/badge/reprodutível-SHA--256_chain-blueviolet.svg)](SHA256SUMS)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18579/badge)](https://www.bestpractices.dev/projects/18579)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25537610-blue.svg)](https://doi.org/10.5281/zenodo.25537610)

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/findings-pt-BR-dark.svg">
  <img src="assets/brand/findings-pt-BR-light.svg" width="100%" alt="Quatro cartões. Auditoria dos instrumentos: nenhum dos seis instrumentos (EuRepoC, SEC 8-K Item 1.05, FBI IC3, Verizon DBIR, VERIS / VCDB, Advisen) atende ao conjunto dos oito critérios. Bateria de controles: 10 de 10 controles aprovados; nenhuma das 715 consultas de pré-lançamento correspondeu ao caso conhecido. Correspondências do filtro declarado: 2141 documentos triados (719 com linguagem indicativa de ocorrência, 403 com linguagem de dúvida e 1019 com linguagem hipotética), 1122 documentos de 271 organizações aguardam avaliação humana; documentos, não incidentes. Exploratório, não é achado: 63 de 1122 documentos da fila correspondem a uma consulta sobre código-fonte; na busca v2, 1 de 105 consultas com verbo de divulgação, contra 7 de 281 sem ele, retornou pelo menos um documento dentro do recorte (teste exato de Fisher, p = 0,69)">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" width="100%" alt="Gravação de terminal: make_provenance.py --verify confirma o selo do pacote; depois run_all.py recalcula a cadeia selada, refaz a união das três buscas, recalcula as contagens derivadas, confere as 122 entradas do inventário, roda os testes, informa ALL STEPS PASSED, 1 skipped (input withheld) e imprime o selo do pacote">
</picture>
<p align="center"><sub>Execução real, gravada com <a href="https://github.com/charmbracelet/vhs">vhs</a> a partir dos scripts em <a href="assets/demo">assets/demo</a> depois do selo final. O terminal está em inglês em todos os idiomas.</sub></p>

> [!IMPORTANT]
> **Achado.** Seis instrumentos candidatos (EuRepoC, Item 1.05 do Form 8-K da SEC, FBI IC3, Verizon DBIR, VERIS / VCDB e Advisen) foram avaliados segundo oito critérios do pré-registro, e nenhum os satisfaz: 6 de 6 desqualificados, cada desqualificação ancorada em uma frase da documentação do próprio instrumento. Uma busca no arquivo público da SEC triou 2141 documentos e pôs 1122 deles numa fila para leitura humana: correspondências de um filtro declarado, nunca incidentes contados. Nenhum dos seis instrumentos fornece a série que a afirmação "esses vazamentos estão ficando mais frequentes" pressupõe, e este pacote não constrói uma.

> [!NOTE]
> **Situação.** Versão 1.0.0, preparada em 2026-12-22. O pacote tem o DOI de conceito [10.5281/zenodo.25537610](https://doi.org/10.5281/zenodo.25537610), que sempre direciona à versão mais recente; as duas edições do artigo estão em [`docs/article/`](docs/article/).

> [!NOTE]
> **Estudo independente.** Este estudo não tem afiliação, patrocínio nem aprovação da Rockstar Games ou da Take-Two Interactive; as marcas pertencem aos seus donos. Este repositório não contém material vazado, não aponta para ele e não o aceita.

## O artigo

| Edição | Arquivos e DOI |
|---|---|
| **Português (Brasil):** *Procurado: o número que ninguém tem. O vazamento do GTA VI e seis instrumentos que não contam vazamentos desse tipo* | [PDF](docs/article/procurado-o-numero-que-ninguem-tem.pt-BR.pdf) · [DOCX](docs/article/procurado-o-numero-que-ninguem-tem.pt-BR.docx) · DOI [10.5281/zenodo.25537785](https://doi.org/10.5281/zenodo.25537785) |
| Inglês: *Wanted: The Number Nobody Has. The GTA VI Leak and Six Instruments That Do Not Count Leaks of This Kind*, Codex Hash Research Report 2026-05 | [PDF](docs/article/wanted-the-number-nobody-has.en.pdf) · [DOCX](docs/article/wanted-the-number-nobody-has.en.docx) · DOI [10.5281/zenodo.25537775](https://doi.org/10.5281/zenodo.25537775) |
| Espanhol, italiano, hebraico | Indisponíveis; leia a edição em inglês |

O Apêndice B do artigo lista o que é distribuído e o que fica retido; o mesmo registro, arquivo por arquivo, está em [`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json).

**Por que esta pergunta.** Ela nasceu de um fato público: em 2022-09-19 a publicadora de um grande jogo declarou uma intrusão em sua rede, e o relatório trimestral da controladora, entregue à SEC em 2022-11-08, menciona imagens do início do desenvolvimento do "próximo Grand Theft Auto". O artigo usa esse caso só como motivação e como controle positivo da sua busca; não descreve, não aponta nem fornece links para nenhum material vazado, e não nomeia pessoa alguma.

## Contribuições deste pacote

1. **Um resultado negativo com cadeia de custódia documentada.** Seis instrumentos candidatos avaliados segundo oito critérios do pré-registro: 6 de 6 desqualificados. Cada veredito está ancorado em uma frase da documentação do próprio instrumento, com o endereço e o SHA-256 do documento ([`data/audit/`](data/audit/)).
2. **Um mecanismo de verificação da auditoria que pode falhar.** 10 de 10 controles passam, entre eles um que injeta um veredito `REAL` em um instrumento e precisa reabrir a questão (código de saída 2), e 715 consultas de pré-lançamento não recuperaram o único caso conhecido.
3. **Contagens que não são incidentes.** Uma busca por filtro declarado no arquivo público da SEC triou 2141 documentos (1935 protocolos distintos) e pôs 1122 deles (982 protocolos), apresentados por 271 organizações, numa fila de avaliação por revisores humanos. O pacote os chama de correspondências; ainda não foram avaliados.
4. **Um pacote que se verifica sozinho.** A cadeia de hash da execução selada é recalculada (22 de 66 folhas originais a partir dos arquivos distribuídos; os outros 44 hashes são afirmados pelo manifesto e, para 12 deles, há uma cópia pública conferida com o próprio hash), e 122 entradas do inventário de números do artigo estão ligadas a um campo da fonte (84 recalculadas, 36 transcritas das evidências, 2 hashes selados).

## Em resumo

|  |  |
|---|---|
| O que é | Pacote de replicação do artigo: cadeia de hash selada, dados congelados que podem ser publicados, registros da auditoria dos instrumentos e as verificações. Título do repositório: *Frequência de vazamentos de código-fonte e de material pré-lançamento: uma auditoria dos instrumentos que a mediriam* |
| Pergunta | Vazamentos de código-fonte e de material pré-lançamento estão ficando mais frequentes? A resposta aqui: nenhum instrumento auditado consegue dizer |
| Auditoria | Seis instrumentos (EuRepoC, Item 1.05 do Form 8-K da SEC, FBI IC3, Verizon DBIR, VERIS / VCDB, Advisen) contra 8 critérios; uma bateria de 10 controles |
| Busca | Arquivo público de texto integral da SEC (EDGAR); 25 anos-calendário (2001 a 2025); três buscas cuja união tem 2141 documentos de 332 organizações |
| Replicar | Python 3.11 ou superior; os verificadores da replicação usam só a biblioteca padrão, e o `pytest` roda os testes; alguns segundos |
| Não distribuído | O texto do pré-registro e outros 21 arquivos selados de trabalho (só o hash), 3 arquivos de frases literais de documentos que podem nomear pessoas, os arquivos do artigo da execução selada (substituídos pelas edições em `docs/article/`), documentos de terceiros; 12 arquivos selados só saem como cópias com dados identificadores ocultados, com os nomes de arquivo dos documentos trocados por identificadores opacos; veja [`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json) |

## Início rápido

Em um ambiente com Python 3.11 ou superior:

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes --no-deps -r requirements.lock
python run_all.py
```

Saída esperada (o tempo varia; a etapa de triagem é pulada porque precisa de um arquivo que este pacote não distribui; o hash de cadeia desta versão também está em [`output/provenance.json`](output/provenance.json)):

```text
[PASS   ] hash chain: chain verified: 22 of 66 leaves recomputed from files, 12 redacted (public copy verified, sealed hash affirmed), 32 affirmed by the manifest only (withheld); 9 stages -> ROOT fd466cb46d27... -> chain_head 32b77f551752...
[PASS   ] redacted copies: redaction verified: 13 copies
[PASS   ] union of the rounds: union of the three rounds identical, byte for byte, to the frozen union
[SKIPPED] screening index: needs the withheld screening file (pass --triage PATH)
[PASS   ] recomputed results: recomputed results identical to output/recomputed-results.json
[PASS   ] paper numbers: paper numbers: 122 of 122 hold ({'recomputed': 84, 'transcribed': 36, 'sealed': 2})
[PASS   ] tests: 828 passed, 1 skipped in <seconds>s
ALL STEPS PASSED, 1 skipped (input withheld)
provenance verified: 75 files, chain_hash 85dcac0741eaf190ae7181ae8432d0aba7ab0c5a80070550cae9971a80ca8e29
```

Para conferir só o selo (biblioteca padrão, segundos): `python3 -I make_provenance.py --verify`.

Sem configuração local: [`colab/replication.ipynb`](colab/replication.ipynb) clona este repositório e roda o mesmo comando. O que pode e o que não pode ser refeito, e por quê, está em [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) (em inglês).

## Resultados

Critérios que cada instrumento não atende (K1 a K7b), na leitura da sonda e na leitura do texto do artigo (Quadro 1 do artigo). Evidência transcrita: a auditoria foi executada uma única vez, no período de produção das evidências seladas.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/results-pt-BR-dark.svg">
  <img src="assets/brand/results-pt-BR-light.svg" width="100%" alt="Critérios que os seis instrumentos não atendem entre os oito critérios K1 a K7b, na leitura da sonda e na leitura do texto do artigo: o EuRepoC não atende ao K7; o SEC 8-K Item 1.05 não atende ao K5 e ao K7; o FBI IC3 não atende ao K4, ao K6 e ao K7b (e ao K7 na leitura do texto); o Verizon DBIR não atende ao K4 e ao K6 (e ao K7 na leitura do texto); o VERIS / VCDB não atende ao K1 e ao K4 na leitura da sonda, ao K4 e ao K7 na leitura do texto; o Advisen não atende ao K3 e ao K7">
</picture>

| Medida | Valor | Classe de evidência |
|---|---|---|
| Instrumentos desqualificados | 6 de 6 | transcrita |
| Controles da bateria aprovados | 10 de 10 | transcrita |
| Documentos triados (união das três buscas) | 2141: 719 com linguagem indicativa de ocorrência, 403 com linguagem de dúvida e 1019 com linguagem hipotética | recalculada |
| Documentos na fila de avaliação por revisores humanos (ocorrência + dúvida), organizações | 1122 documentos de 271 organizações | recalculada |
| Documentos da fila que correspondem a uma consulta sobre código-fonte | 63 de 1122 (exploratório) | recalculada |
| Consultas que retornaram pelo menos um documento dentro do recorte, com e sem verbo de divulgação (busca v2) | 1 de 105 contra 7 de 281, teste exato de Fisher, p = 0,69 (exploratório) | recalculada |

Cada número acima tem uma entrada em [`paper_numbers.json`](paper_numbers.json), ligada ao arquivo e ao campo que o guardam e conferida por [`verify_paper_numbers.py`](verify_paper_numbers.py) e por testes. Os números `recomputed` (recalculados) saem daqui, a partir dos dados congelados; os `transcribed` (transcritos) são lidos de evidência congelada que não se refaz offline (veja [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)).

## O que se afirma e o que não se afirma

| Afirmado | Não afirmado |
|---|---|
| Nenhum dos seis instrumentos auditados satisfaz os 8 critérios; cada desqualificação está ancorada na documentação do próprio instrumento | Que esses seis sejam todos os instrumentos que existem (a lista é enumerada, não exaustiva), ou que os oito critérios tenham sido todos aplicados antes da auditoria: parte do seu uso foi registrada por uma emenda depois dela |
| O mecanismo de verificação da auditoria passa em 10 de 10 controles | Que o mecanismo julgue relevância: cabe ao autor avaliar se o trecho citado justifica a reprovação |
| 2141 documentos atenderam aos critérios de um filtro declarado e 1122 aguardam avaliação por revisores humanos | Que algum deles seja um incidente, uma violação ou um vazamento de código-fonte: ainda não foram avaliados, e cerca de 19,5% das frases da fila trazem linguagem de litígio (um indicador lexical que pode subcontar ou sobrecontar; não medimos a taxa de falso positivo) |
| A série temporal necessária para sustentar a afirmação de que esses vazamentos estão se tornando mais frequentes não existe no espaço auditado | Qualquer estimativa de frequência, tendência ou risco; nenhuma série de incidência é publicada, e os números exploratórios não permitem tirar conclusões inferenciais |
| O código distribuído recalcula as contagens derivadas e confere medidas, hashes e identificadores registrados; da cadeia selada, recalcula 22 de 66 folhas originais | Que a busca, a triagem ou a auditoria possam ser repetidas aqui: são evidência congelada, e 36 números são transcritos dela |

**Execução congelada:** `20261222T074926Z` (ROOT `fd466cb46d27…`, cabeça da cadeia `32b77f551752…`), nunca refeita; a busca no arquivo da SEC é um serviço atualizado continuamente, então as mesmas consultas podem não devolver hoje os mesmos documentos. Significado dos campos e como ler a classe de um documento (lexical, não um incidente): [`data/README.md`](data/README.md) (em inglês).

## Integridade

Três camadas e um limite. As verificações mostram consistência interna; o que foi retido não pode ser conferido daqui:

1. **Execução selada.** [`runs/`](runs/) guarda o manifesto com a cadeia de hash de nove etapas do estudo. `verify_sealed_chain.py` recalcula cada etapa, o ROOT e a cabeça da cadeia a partir das folhas: 22 de 66 folhas vêm de arquivos distribuídos, e os outros 44 hashes são afirmados pelo manifesto. Para 12 deles há uma cópia pública, conferida com o próprio hash (os nomes de arquivo dos documentos viram identificadores opacos, [ADR 0007](docs/adr/0007-public-copies-redact-document-names.md)); as outras 32 ficam retidas. [`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json) diz o motivo de cada uma: 22 são arquivos de trabalho (o pré-registro entre eles), 3 guardam frases literais de documentos que podem nomear pessoas, 4 são arquivos do artigo da execução selada, substituídos pelas edições em `docs/article/`, outros 3 arquivos não são necessários para recalcular um número.
2. **Selo do pacote.** [`SHA256SUMS`](SHA256SUMS) cobre 75 arquivos (dados, registros de evidência, testes, verificadores) e [`output/provenance.json`](output/provenance.json) guarda o seu hash de cadeia; `python3 -I make_provenance.py --verify` recalcula os dois só com a biblioteca padrão. A arte e a gravação em `assets/` ficam fora do selo, porque a gravação mostra o hash de cadeia.
3. **Números impressos.** [`paper_numbers.json`](paper_numbers.json) liga as 122 entradas do inventário de números do artigo a campos da fonte: 84 recalculadas, 36 transcritas (evidência congelada que não se refaz offline) e 2 hashes selados. A verificação compara o inventário com esses campos; a comparação automática com o texto do artigo exige o Markdown, que está retido.
4. **Limite.** Os selos provam integridade, não data: a cadeia selada não tem carimbo de tempo externo (ADR [0004](docs/adr/0004-provenance-proves-integrity-not-date.md)); só as três últimas emendas do pré-registro (7, 8 e 9) foram carimbadas, em 2026-12-22, apenas pelo hash e em dois serviços (OpenTimestamps, cujas provas estão completas, com atestação em blocos do Bitcoin, e RFC 3161), em [`timestamps/`](timestamps/README.md). O autor assina os commits com uma chave SSH; commits criados no GitHub podem levar a assinatura do GitHub. O texto do pré-registro continua retido; [`docs/evidence/preregistration.json`](docs/evidence/preregistration.json) traz o hash do arquivo e o dos bytes anteriores a cada uma das suas 6 emendas; conferi-los exige o arquivo retido.

## Estrutura

```text
run_all.py, make_provenance.py  ponto de entrada único e o selo do pacote (SHA256SUMS)
verify_sealed_chain.py          recalcula a cadeia de hash da execução selada a partir dos arquivos distribuídos
recompute_results.py            contagens derivadas do artigo, recalculadas a partir dos dados congelados
verify_paper_numbers.py         cada entrada do inventário contra a sua fonte (paper_numbers.json)
runs/                           o manifesto da execução selada: a cadeia de hash do estudo
data/frozen/                    resultados de busca e resumos de triagem (cópias com dados identificadores ocultados)
data/derived/                   índice de triagem sem frases, derivado de um arquivo retido
data/audit/                     registros da auditoria dos instrumentos, da contagem do VCDB e das sondas de recall
data/README.md                  dicionário de dados: o que é cada arquivo e como ler a classe de um documento
timestamps/                     carimbos de tempo públicos das emendas 7, 8 e 9 (só hashes) e como verificá-los
scripts/, tools/                os scripts selados que são distribuídos (byte a byte, um deles com informações suprimidas) e o script auxiliar de verificação da cadeia; o extrator do índice de triagem e a ferramenta de ocultação de dados
docs/evidence/                  registro das folhas seladas, das cópias com dados identificadores ocultados e os hashes dos prefixos do pré-registro
docs/adr/                       decisões, uma por arquivo
docs/community/                 código de conduta e guia de contribuição em mais quatro idiomas
docs/code-reference.md          finalidade, entradas, saídas, autor e licença de cada script
output/                         figuras, tabelas, resultados recalculados, relatório da cadeia, selo do pacote
tests/                          dois testes por entrada do inventário, controles negativos, árvore pública, entradas da arte do README
colab/                          caderno de replicação
assets/                         arte do README desenhada por código (brand/make_brand.py), marca do laboratório, gravação (demo/)
```

A documentação e o código novo estão em inglês. A evidência selada está em parte em português e não é traduzida: traduzi-la quebraria os seus hashes.

## Autor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores** — CTO e Pesquisador-Chefe, Codex Hash Research Laboratory, São Paulo, Brasil.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Site](https://img.shields.io/badge/web-ulissesflores.com-black.svg)](https://ulissesflores.com) ·
[Página deste repositório](https://ulissesflores.com/repositorios/gta6-leak-frequency)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](https://lattes.cnpq.br/6905246706890561)

## Citação

Cite o pacote pelo DOI de conceito, que sempre direciona à versão mais recente:

```bibtex
@dataset{flores_gta6_leak_frequency,
  author    = {Flores, Carlos Ulisses},
  title     = {Frequency of source-code and pre-release leaks: an audit of the instruments that would measure it (replication package)},
  year      = {2026},
  version   = {1.0.0},
  doi       = {10.5281/zenodo.25537610},
  url       = {https://github.com/ulissesflores/gta6-leak-frequency}
}
```

Cada versão também guarda o seu DOI de versão, para citar um estado exato (a primeira candidata a release tem [10.5281/zenodo.25537611](https://doi.org/10.5281/zenodo.25537611)). Cada edição do artigo tem um DOI próprio: inglês [10.5281/zenodo.25537775](https://doi.org/10.5281/zenodo.25537775), português [10.5281/zenodo.25537785](https://doi.org/10.5281/zenodo.25537785); veja [`CITATION.cff`](CITATION.cff).

## Como contribuir

Relatos de replicação, nova conferência de fontes e correções dos verificadores são bem-vindos: veja [`CONTRIBUTING.md`](CONTRIBUTING.md) (em inglês; também em [Português](docs/community/CONTRIBUTING.pt-BR.md), [Español](docs/community/CONTRIBUTING.es.md), [Italiano](docs/community/CONTRIBUTING.it.md) e [עברית](docs/community/CONTRIBUTING.he.md)). A participação segue o [Código de Conduta](docs/community/CODE_OF_CONDUCT.pt-BR.md); relatos de segurança, privacidade e conduta vão pelo formulário privado indicado em [`SECURITY.md`](SECURITY.md).

## Licença

Código: Apache-2.0 ([`LICENSE`](LICENSE), [`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt)). Dados, texto e figuras: CC BY 4.0 ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)), salvo o material de terceiros listado no [`NOTICE`](NOTICE). A marca do Codex Hash Research Laboratory (`assets/brand/lab-lockup-*.png`) não é coberta por nenhuma das duas licenças. Veja [`NOTICE`](NOTICE) e, arquivo por arquivo, [`REUSE.toml`](REUSE.toml).

## Referências-âncora

Os trabalhos em que a auditoria se apoia. A lista completa está no artigo.

- Avanzi, B., Tan, X., Taylor, G., & Wong, B. (2025). On the evolution of data breach reporting patterns and frequency in the United States: A cross-state analysis. *North American Actuarial Journal, 29*(4), 833–864. https://doi.org/10.1080/10920277.2025.2457491
- Edwards, B., Hofmeyr, S., & Forrest, S. (2016). Hype and heavy tails: A closer look at data breaches. *Journal of Cybersecurity, 2*(1). https://doi.org/10.1093/cybsec/tyw003
- Kostyuk, N., Lee, K., & Lindsay, J. (2026). Coding conflict: Bias and visibility in cyber-incident data construction. *International Studies Quarterly, 70*(4), article sqag080. https://doi.org/10.1093/isq/sqag080
- Rethlefsen, M. L., Kirtley, S., Waffenschmidt, S., Ayala, A. P., Moher, D., Page, M. J., Koffel, J. B., & PRISMA-S Group. (2021). PRISMA-S: An extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews. *Systematic Reviews, 10*, Article 39. https://doi.org/10.1186/s13643-020-01542-z
- Take-Two Interactive Software, Inc. (2022). *Form 10-Q: Quarterly report for the quarterly period ended September 30, 2022* (accession no. 0001628280-22-028716). U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/946581/000162828022028716/ttwo-20220930.htm
- van den Akker, O. R., Weston, S. J., Campbell, L., Chopik, W. J., Damian, R. I., Davis-Kean, P. E., Hall, A. N., Kosie, J. E., Kruse, E., Olsen, J., Ritchie, S. J., Valentine, K. D., van 't Veer, A. E., & Bakker, M. (2021). Preregistration of secondary data analysis: A template and tutorial. *Meta-Psychology, 5*. https://doi.org/10.15626/MP.2020.2625
- Vićić, J., Baram, G., & Gartzke, E. (2026). What lurks beneath the tip of the iceberg? Exploring the "missingness" problem in cyber events data. *International Interactions, 52*(2), 185–212. https://doi.org/10.1080/03050629.2026.2625714
- Woods, D. W., & Böhme, R. (2021). SoK: Quantifying cyber risk. *2021 IEEE Symposium on Security and Privacy*. https://doi.org/10.1109/sp40001.2021.00053
