<!--
SPDX-License-Identifier: CC-BY-4.0
Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Findings

Results of the study and the checks that bound them, in the order the article presents them. The
numbers below come from [`paper_numbers.json`](../paper_numbers.json),
[`output/recomputed-results.json`](../output/recomputed-results.json) and the screening index; the first two are
checked by `verify_paper_numbers.py` and the tests, and the counts 2141, 1935, 1122 and 982 by
`tests/test_notice_and_data_docs.py`. The study is a negative result about instruments: it
estimates no frequency, trend or risk.

## 1. The instruments

Six candidate instruments were audited against eight criteria declared in the preregistration
(K1 to K7b): EuRepoC, SEC Form 8-K Item 1.05, FBI IC3, Verizon DBIR, VERIS / VCDB and Advisen.
**6 of 6 fail**, each in a phrase of the instrument's own documentation, with the address and the
SHA-256 of the document ([`data/audit/`](../data/audit/)). The control harness passes **10 of 10**
controls, 8 of them negative (a control that must fail does fail), among them one that injects a real
verdict into an instrument and must reopen the question.

| Check | Value |
|---|---|
| Instruments audited / disqualified | 6 / 6 |
| Controls passed | 10 of 10 |
| Pre-release queries / matching the one known case | 715 / 0 |
| Leave-one-out: instruments that rest on a single criterion | 1 (EuRepoC, on K7 alone) |

## 2. The screening of the SEC archive

Three searches of the public full-text archive (25 calendar years, 2001 to 2025) have a union of
**2141 filing documents** (1935 distinct filings, by accession number) from 332 organizations. A
declared lexical filter classed 719 as occurrence language, 403 as doubtful and 1019 as
hypothetical; the 1122 documents of the first two classes (982 filings), from 271
organizations, form a queue for human reading. They are matches of a filter, not incidents: nobody
adjudicated them.

Two limits travel with the number. About 19.5% of the sentences of the queue carry litigation
language (a lexical proxy that may undercount or overcount; its false-positive rate was not measured). And the class is lexical: 13 sentences classed as occurrence language
are negations ("We have never released our source code from escrow."); the file
`data/derived/release-cell-sentences.jsonl` marks them `polarity: negated` (join it to the
screening index by `id`; the index itself has no polarity field) and leaves the class untouched,
because the class is part of the sealed count.

## 3. Sensitivity (exploratory, no inference)

| Reading | Value |
|---|---|
| Queue filing documents matching a source-code query | 63 of 1122 |
| Search v2: cells with a release verb that yielded a filing | 1 of 105 (against 7 of 281 without one; Fisher exact p = 0.689; 0.679 without the one audit query among the 281) |
| Search v3: same contrast | 13 of 75 (against 26 of 200; Fisher exact p = 0.44) |
| VERIS / VCDB: incidents flagged as source-code disclosure, any year | 20 of 10047 |

The contrasts are post hoc and carry no claim. They are in the package so that a reader can see that
the release-verb distinction does not separate the cells in either search.

## 4. What the package does not show

- That these six are all the instruments that exist: the list is enumerated, not exhaustive.
- That any queue filing is an incident, a breach or a leak.
- Any incidence series. The coverage of the archive search is 25 years, with one capped year (2021,
  cap 10000), and no series is published.

The limits of the integrity claim (the seals prove integrity, not date) are in
[ADR 0004](adr/0004-provenance-proves-integrity-not-date.md).
