<!--
SPDX-License-Identifier: CC-BY-4.0
Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Data dictionary

What the files under `data/` are, and what a row of them does and does not say. English; the
article and the READMEs are the places for the argument. Folder: `data/audit/` (the audit of six
instruments and three measurements), `data/derived/` (public derivations of withheld files),
`data/frozen/` (the frozen search and screening files).

> [!IMPORTANT]
> **The class of a screened filing is lexical, not a finding about an incident.** The screening
> sorts the sentences that matched a search phrase by grammatical mood: `OCORRIDO` (past or present
> tense), `DUVIDOSO` (doubtful) or `HIPOTETICO` (hypothetical). It is pattern matching on words.
> A filing in the class `OCORRIDO` is not a filing that reports an incident, and the class never
> says that an organization released anything. The reasons are in
> [ADR 0002](../docs/adr/0002-matches-of-the-filter-are-not-incidents.md).

> [!NOTE]
> **The 13 sentences of the cell "released our source code" classed `OCORRIDO` are all negative.**
> They are the sentence "We have never released our source code from escrow", repeated in 13 filings
> of one registrant. The rule that tells it, applied to every sentence of
> [`derived/release-cell-sentences.jsonl`](derived/release-cell-sentences.jsonl), is the regular
> expression in `polarity_rule` of [`derived/screening-index.meta.json`](derived/screening-index.meta.json):
> all 13 are `negated`. Read the index and that file together; the index alone does not carry the
> polarity.

## `derived/screening-index.jsonl` (2141 rows, one per filing document)

The 2141 documents belong to 1935 distinct filings (accession numbers); the 1122 documents of the
human adjudication queue belong to 982.

| Field | Meaning |
|---|---|
| `id` | accession number, a colon and an opaque stand-in for the archive file name (`doc-` and ten hex digits; [ADR 0007](../docs/adr/0007-public-copies-redact-document-names.md)) |
| `cik`, `entity`, `sic` | registrant identifier, name as shown by the archive, four-digit industry code |
| `form`, `file_date` | form type and filing date (ISO 8601) |
| `url` | address of the folder of the filing in the public archive, not of a file in it |
| `doc_sha256` | SHA-256 of the filing text as retrieved |
| `class` | lexical class by mood (box above): 719 `OCORRIDO`, 403 `DUVIDOSO`, 1019 `HIPOTETICO` |
| `cells`, `strategies` | matched search cells with the number of kept sentences; the queries that retrieved the filing |
| `hypothetical_sentences` | sentences classed hypothetical and not kept |

The sentences are not published, except for the one cell above (they can name private
individuals); the reason and the generator are in `derived/screening-index.meta.json`.

## `derived/release-cell-sentences.jsonl` (13 rows)

`id`, `entity`, `form`, `file_date`, `class` (as in the index, unchanged), `polarity` (`negated` or
`not_negated`, by the rule above; it annotates the sentence and does not change the class) and
`sentence` (as filed).

## `frozen/` and `audit/`

| Files | What they are |
|---|---|
| `frozen/candidatos-edgar*.jsonl`, `frozen/triagem-edgar*.jsonl` | candidate filings of each search round and the screening result, identifiers and dates only (Portuguese field names kept as frozen) |
| `frozen/*-resumo*.json` | summaries and corrections of each round |
| `frozen/edgar-cobertura-anual.json` | continuity of the archive, calendar year by calendar year |
| `frozen/recall-local-v2.json` | a recall check of the first search grammar against the second |
| `audit/instrument-audit.json` | the audit of six instruments against eight criteria, with a short verbatim phrase of each third-party document (outside the general licence, see [NOTICE](../NOTICE)) |
| `audit/probes.json`, `audit/vcdb-count.json` | three transcribed measurements and the count measured on the VERIS Community Database |

Licences: the data are CC BY 4.0, except the third-party phrases listed in [NOTICE](../NOTICE).
This file is covered by the package seal (`SHA256SUMS`); it is not a leaf of the sealed run.
