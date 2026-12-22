<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Como contribuir

[English](../../CONTRIBUTING.md) · **Português (Brasil)** · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Este pacote registra um estudo que já foi executado, então quase nada nele pode mudar: os arquivos
listados em `runs/*/manifest.json` são folhas de uma cadeia de hash e qualquer edição a quebra.

Contribuições úteis:

- **Relatos de replicação.** Rode `python run_all.py` (Python 3.11 ou superior) e abra uma issue com
  o resumo que ele imprime e a sua plataforma.
- **Nova consulta a uma fonte de terceiros.** `data/audit/instrument-audit.json` traz o endereço, o
  SHA-256 e a frase literal de cada documento que a auditoria leu. Se um documento mudou ou a frase
  não está lá, diga: isso é um achado sobre a evidência, não um defeito.
- **Defeitos nos verificadores** (`verify_sealed_chain.py`, `recompute_results.py`,
  `verify_paper_numbers.py`, `run_all.py`, `make_provenance.py`, `tools/`, `tests/`): um pull
  request com um teste que falhe antes da correção.
- **Uma nova busca na base ou a adjudicação da fila** é um estudo novo: publique-o como tal e
  cite este pacote.

O código escrito depois da execução selada segue o `ruff` (linhas de 100 caracteres, docstrings no
estilo numpy) e o `interrogate` em 100%. Relatos de segurança e de privacidade: veja
[SECURITY.md](../../SECURITY.md).

## O que não é aceito aqui

Este repositório estuda como vazamentos são contados; não é lugar para achar, compartilhar ou pedir
material vazado. Não publique, em issue, pull request, comentário ou arquivo, endereço, espelho,
tópico de fórum, torrent, cópia ou instrução para obter qualquer material vazado ou roubado
(código-fonte, recursos do jogo, imagens, documentos ou dados pessoais). O que aparecer é apagado sem
aviso e pode ser denunciado à plataforma e aos donos do material. Relatos e discussão sobre o estudo,
com fontes públicas, são bem-vindos.

A participação segue o [Código de Conduta](../../CODE_OF_CONDUCT.md).
