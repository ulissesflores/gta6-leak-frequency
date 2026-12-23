<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img src="assets/brand/banner-en-light.svg" width="100%" alt="Frequency of source-code and pre-release leaks: an audit of the instruments that would measure it. 6 of 6 instruments disqualified, 10 of 10 controls pass, a negative result; criteria from the preregistration, SHA-256 hash chain, 122 entries of the article's number inventory tied to a source field">
</picture>

<h3>None of the six audited instruments measures leaks of source code and pre-release material under all eight criteria, so none supplies a series to test whether such leaks are becoming more frequent. This package holds the sealed evidence, the frozen data that can be published and the checks that run on them.</h3>

<p><b>Limits:</b> this is a negative result about instruments, not an estimate of frequency, trend or risk. The 1122 filing documents are matches of a declared filter that awaits human adjudication, never counted incidents.</p>

[![Code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![Data and text: CC BY 4.0](https://img.shields.io/badge/data_%26_text-CC_BY_4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11 or later](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![828 tests passing](https://img.shields.io/badge/tests-828_passing-brightgreen.svg)](tests/)
[![CI](https://github.com/ulissesflores/gta6-leak-frequency/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/gta6-leak-frequency/actions/workflows/ci.yml)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/gta6-leak-frequency/blob/main/colab/replication.ipynb)
[![REUSE compliant](https://img.shields.io/badge/REUSE-compliant-green.svg)](REUSE.toml)
[![Reproducible: SHA-256 chain](https://img.shields.io/badge/reproducible-SHA--256_chain-blueviolet.svg)](SHA256SUMS)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18579/badge)](https://www.bestpractices.dev/projects/18579)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25537610-blue.svg)](https://doi.org/10.5281/zenodo.25537610)

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/findings-en-dark.svg">
  <img src="assets/brand/findings-en-light.svg" width="100%" alt="Four cards. Instrument audit: none of the six instruments (EuRepoC, SEC 8-K Item 1.05, FBI IC3, Verizon DBIR, VERIS / VCDB, Advisen) meets all eight criteria. Control harness: 10 of 10 controls passed; 715 pre-release queries, 0 match the known case. Declared-filter matches: 2141 filing documents screened (719 occurrence language, 403 doubtful, 1019 hypothetical), 1122 from 271 organizations awaiting human adjudication; documents, not incidents. Exploratory, not a finding: 63 of 1122 queue documents match a source-code query; in search v2, 1 of 105 queries with a release verb against 7 of 281 without one yielded at least one document in scope (Fisher exact p = 0.69)">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" width="100%" alt="Terminal recording: make_provenance.py --verify confirms the package seal, then run_all.py recomputes the sealed chain, rebuilds the union of the three searches, recomputes the derived counts, checks the 122 inventory entries, runs the tests, reports ALL STEPS PASSED, 1 skipped (input withheld), and prints the package seal">
</picture>
<p align="center"><sub>Real run, recorded with <a href="https://github.com/charmbracelet/vhs">vhs</a> from the scripts in <a href="assets/demo">assets/demo</a> after the final seal. The terminal is in English in every language.</sub></p>

> [!IMPORTANT]
> **Finding.** Six candidate instruments (EuRepoC, SEC Form 8-K Item 1.05, FBI IC3, Verizon DBIR, VERIS / VCDB and Advisen) were audited against eight criteria of the preregistration, and none satisfies them: 6 of 6 disqualified, each disqualification anchored in a phrase of the instrument's own documentation. A search of the public SEC archive screened 2141 filing documents and put 1122 of them in a queue for human reading: matches of a declared filter, never counted incidents. None of the six instruments supplies the series that "such leaks are becoming more frequent" presupposes, and this package does not build one.

> [!NOTE]
> **Status.** Version 1.0.0, prepared on 2026-12-22. The package has the concept DOI [10.5281/zenodo.25537610](https://doi.org/10.5281/zenodo.25537610), which always resolves to the latest version; the two editions of the article are in [`docs/article/`](docs/article/).

> [!NOTE]
> **Independent study.** This study is not affiliated with, sponsored by or endorsed by Rockstar Games or Take-Two Interactive; the trademarks belong to their owners. This repository contains no leaked material, points to none and accepts none.

## The article

| Edition | Files and DOI |
|---|---|
| **English:** *Wanted: The Number Nobody Has. The GTA VI Leak and Six Instruments That Do Not Count Leaks of This Kind*, Codex Hash Research Report 2026-05 | [PDF](docs/article/wanted-the-number-nobody-has.en.pdf) · [DOCX](docs/article/wanted-the-number-nobody-has.en.docx) · DOI [10.5281/zenodo.25537775](https://doi.org/10.5281/zenodo.25537775) |
| Portuguese (Brazil): *Procurado: o número que ninguém tem. O vazamento do GTA VI e seis instrumentos que não contam vazamentos desse tipo* | [PDF](docs/article/procurado-o-numero-que-ninguem-tem.pt-BR.pdf) · [DOCX](docs/article/procurado-o-numero-que-ninguem-tem.pt-BR.docx) · DOI [10.5281/zenodo.25537785](https://doi.org/10.5281/zenodo.25537785) |
| Spanish, Italian, Hebrew | Not available; read the English edition |

Appendix B of the article lists what ships and what is withheld; the same register, file by file, is [`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json).

**Why this question.** It began with a public event: on 2022-09-19 the publisher of a major game declared a network intrusion, and its parent company's quarterly report filed with the SEC on 2022-11-08 mentions early development footage for "the next Grand Theft Auto". The article uses that case only as motivation and as the positive control of its search; it does not describe, point to or link any leaked material, and names no person.

## What this contributes

1. **A negative result with custody.** Six candidate instruments audited against eight criteria of the preregistration: 6 of 6 disqualified. Each verdict is anchored in a phrase of the instrument's own documentation, with the document's address and SHA-256 ([`data/audit/`](data/audit/)).
2. **An audit probe that can fail.** 10 of 10 controls pass, among them one that injects a REAL verdict into an instrument and must reopen the question (exit code 2), and 715 pre-release queries do not match the one known case.
3. **Counts that are not incidents.** A declared-filter search of the public SEC archive screened 2141 filing documents (1935 distinct filings, by accession number) and put 1122 of them (982 filings), from 271 organizations, in a human adjudication queue. The package calls them matches; nobody has adjudicated them.
4. **A package that checks itself.** The sealed run's hash chain is recomputed (22 of 66 original leaves from shipped files; the other 44 hashes are affirmed by the manifest, and for 12 of those a public copy ships, checked against its own hash), and 122 entries of the article's number inventory are tied to a source field (84 recomputed, 36 transcribed evidence, 2 sealed hashes).

## At a glance

|  |  |
|---|---|
| What it is | Replication package of the article: sealed hash chain, frozen data that can be published, records of the instrument audit, and the checks. Repository title: *Frequency of source-code and pre-release leaks: an audit of the instruments that would measure it* |
| Question | Are leaks of source code and pre-release material becoming more frequent? The answer here: no audited instrument can say |
| Audit | Six instruments (EuRepoC, SEC Form 8-K Item 1.05, FBI IC3, Verizon DBIR, VERIS / VCDB, Advisen) against 8 criteria; a control harness of 10 controls |
| Search | Public full-text archive of the SEC (EDGAR); 25 calendar years (2001 to 2025); three searches whose union has 2141 filing documents from 332 organizations |
| Replicate | Python 3.11 or later; the replication checkers use only the standard library, `pytest` runs the tests; a few seconds |
| Not distributed | The preregistration text and 21 other sealed working files (hash only), 3 files of verbatim filing sentences that may name individuals, the article files of the sealed run (replaced by the editions in `docs/article/`), third-party documents; 12 sealed files ship only as redacted copies, with document file names replaced by opaque ids; see [`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json) |

## Quick start

In a Python 3.11 or later environment:

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes --no-deps -r requirements.lock
python run_all.py
```

Expected output (the time varies; the screening step is skipped because it needs a file that this package does not ship; the chain hash of this version is also in [`output/provenance.json`](output/provenance.json)):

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

To check only the seal (standard library, seconds): `python3 -I make_provenance.py --verify`.

No local setup: [`colab/replication.ipynb`](colab/replication.ipynb) clones this repository and runs the same command. What can and cannot be re-run, and why, is in [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Results

Failed criteria of each instrument (K1 to K7b), in the probe reading and in the reading of the article's text (Box 1 of the article). Transcribed evidence: the audit ran once, in the sealed era.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/results-en-dark.svg">
  <img src="assets/brand/results-en-light.svg" width="100%" alt="Failed criteria of the six instruments against the eight criteria K1 to K7b, in the probe reading and in the reading of the article's text: EuRepoC fails K7; SEC 8-K Item 1.05 fails K5 and K7; FBI IC3 fails K4, K6 and K7b (and K7 in the text reading); Verizon DBIR fails K4 and K6 (and K7 in the text reading); VERIS / VCDB fails K1 and K4 in the probe reading, K4 and K7 in the text reading; Advisen fails K3 and K7">
</picture>

| Measure | Value | Class of evidence |
|---|---|---|
| Instruments disqualified | 6 of 6 | transcribed |
| Controls of the harness passed | 10 of 10 | transcribed |
| Filing documents screened (union of the three searches) | 2141: 719 occurrence language, 403 doubtful, 1019 hypothetical | recomputed |
| Filing documents in the human adjudication queue (occurrence + doubtful), organizations | 1122 from 271 | recomputed |
| Queue filing documents that match a source-code query | 63 of 1122 (exploratory) | recomputed |
| Queries that yielded a filing document in scope, with and without a release verb (search v2) | 1 of 105 against 7 of 281, Fisher exact p = 0.69 (exploratory) | recomputed |

Each number above has an entry in [`paper_numbers.json`](paper_numbers.json), tied to the file and field that hold it and checked by [`verify_paper_numbers.py`](verify_paper_numbers.py) and by tests. `recomputed` numbers are derived here from frozen data; `transcribed` ones are read from frozen evidence that cannot be re-run offline (see [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)).

## What is and is not claimed

| Claimed | Not claimed |
|---|---|
| None of the six audited instruments satisfies the 8 criteria; each disqualification is anchored in the instrument's own documentation | That these six are all the instruments that exist (the list is enumerated, not exhaustive), or that all eight criteria were applied before the audit: part of their use was recorded by an amendment after it |
| The audit probe passes 10 of 10 controls | That the probe judges relevance: whether an anchor supports a failure remains the author's judgement |
| 2141 filing documents matched a declared filter and 1122 await human adjudication | That any of them is an incident, a breach or a leak of source code: nobody adjudicated them, and about 19.5% of the queue's sentences carry litigation language (a lexical proxy that may undercount or overcount; its false-positive rate was not measured) |
| The series that "such leaks are becoming more frequent" presupposes does not exist in the audited space | Any estimate of frequency, trend or risk; no incidence series is published, and the exploratory figures carry no inference |
| The shipped code recomputes the derived counts and checks recorded measurements, hashes and identifiers; of the sealed chain it recomputes 22 of 66 original leaves | That the search, the screening or the audit can be repeated here: they are frozen evidence, and 36 numbers are transcribed from it |

**Frozen:** the sealed run `20261222T074926Z` (ROOT `fd466cb46d27…`, chain head `32b77f551752…`), never rebuilt; the search of the SEC archive is a live service, so the same queries need not return the same filings today. Field meanings, and how to read the class of a filing (lexical, not an incident): [`data/README.md`](data/README.md).

## Integrity

Three layers and one limit. The checks show internal consistency; what is withheld cannot be checked from here:

1. **Sealed run.** [`runs/`](runs/) holds the manifest with the nine-stage hash chain of the study. `verify_sealed_chain.py` recomputes each stage, the ROOT and the chain head from the leaves: 22 of 66 leaves come from shipped files, and the other 44 hashes are affirmed by the manifest. For 12 of those a public copy ships, checked against its own hash (the file names of archive documents are replaced by opaque ids, [ADR 0007](docs/adr/0007-public-copies-redact-document-names.md)); the other 32 are withheld. [`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json) says why for each one: 22 are working files (the preregistration among them), 3 hold verbatim filing sentences that may name individuals, 4 are article files of the sealed run, replaced by the editions in `docs/article/`, 3 are not needed to recompute a number.
2. **Package seal.** [`SHA256SUMS`](SHA256SUMS) covers 75 files (data, evidence records, tests, checkers) and [`output/provenance.json`](output/provenance.json) holds its chain hash; `python3 -I make_provenance.py --verify` recomputes both with the standard library. The art and the recording in `assets/` stay outside the seal, because the recording shows the chain hash.
3. **Printed numbers.** [`paper_numbers.json`](paper_numbers.json) ties the 122 entries of the article's number inventory to source fields: 84 recomputed, 36 transcribed (frozen evidence that cannot be re-run offline) and 2 sealed hashes. The check compares the inventory with those fields; the automated comparison with the text of the article needs the Markdown, which is withheld.
4. **Limit.** The seals prove integrity, not date: the sealed chain carries no external timestamp (ADR [0004](docs/adr/0004-provenance-proves-integrity-not-date.md)); only the last three amendments of the preregistration (7, 8 and 9) were stamped, on 2026-12-22, by hash alone with two services (OpenTimestamps, whose proofs are complete, with Bitcoin block attestations, and RFC 3161), in [`timestamps/`](timestamps/README.md). The author signs commits with an SSH key; commits created on GitHub can carry the signature of GitHub. The preregistration text stays withheld; [`docs/evidence/preregistration.json`](docs/evidence/preregistration.json) gives the hash of the file and of the bytes before each of its 6 amendments; checking them needs the withheld file.

## Layout

```text
run_all.py, make_provenance.py  single entry point and the package seal (SHA256SUMS)
verify_sealed_chain.py          recompute the sealed run's hash chain from the shipped files
recompute_results.py            derived counts of the article, recomputed from frozen data
verify_paper_numbers.py         each inventory entry against its source (paper_numbers.json)
runs/                           the sealed run manifest: the hash chain of the study
data/frozen/                    search results and screening summaries (redacted copies)
data/derived/                   screening index without sentences, derived from a withheld file
data/audit/                     records of the instrument audit, the VCDB count and the recall probes
data/README.md                  data dictionary: what each file is and how to read the class of a filing
timestamps/                     public timestamps of amendments 7, 8 and 9 (hashes only) and how to verify them
scripts/, tools/                the sealed scripts that ship (byte for byte, one redacted), the chain-check wrapper; the screening-index extractor and the redaction tool
docs/evidence/                  register of sealed leaves, of redacted copies and the preregistration prefix hashes
docs/adr/                       decisions, one per file
docs/community/                 code of conduct and contributing guide in four more languages
docs/code-reference.md          purpose, inputs, outputs, author and licence of every script
output/                         figures, tables, recomputed results, chain report, package seal
tests/                          two tests per inventory entry, negative controls, public tree, inputs of the README art
colab/                          replication notebook
assets/                         README art drawn by code (brand/make_brand.py), laboratory mark, recording (demo/)
```

Documentation and new code are in English. The sealed evidence is in part in Portuguese and is not translated: translating it would break its hashes.

## Author

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores** — CTO and Chief Researcher, Codex Hash Research Laboratory, São Paulo, Brazil.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-black.svg)](https://ulissesflores.com) ·
[Page of this repository](https://ulissesflores.com/en/repositorios/gta6-leak-frequency)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](https://lattes.cnpq.br/6905246706890561)

## Citation

Cite the package by its concept DOI, which always resolves to the latest version:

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

Each version also keeps its own version DOI, to cite one exact state (the first release candidate has [10.5281/zenodo.25537611](https://doi.org/10.5281/zenodo.25537611)). Each edition of the article has a DOI of its own: English [10.5281/zenodo.25537775](https://doi.org/10.5281/zenodo.25537775), Portuguese [10.5281/zenodo.25537785](https://doi.org/10.5281/zenodo.25537785); see [`CITATION.cff`](CITATION.cff).

## Contributing

Replication reports, source re-checks and checker fixes are welcome: see [`CONTRIBUTING.md`](CONTRIBUTING.md) (also in [Português](docs/community/CONTRIBUTING.pt-BR.md), [Español](docs/community/CONTRIBUTING.es.md), [Italiano](docs/community/CONTRIBUTING.it.md) and [עברית](docs/community/CONTRIBUTING.he.md)). Participation follows the [Code of Conduct](CODE_OF_CONDUCT.md); security, privacy and conduct reports go through the private form named in [`SECURITY.md`](SECURITY.md).

## License

Code: Apache-2.0 ([`LICENSE`](LICENSE), [`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt)). Data, text and figures: CC BY 4.0 ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)), except the third-party material listed in [`NOTICE`](NOTICE). The Codex Hash Research Laboratory mark (`assets/brand/lab-lockup-*.png`) is not covered by either licence. See [`NOTICE`](NOTICE) and, file by file, [`REUSE.toml`](REUSE.toml).

## Anchor references

The works the audit leans on. The full list is in the article.

- Avanzi, B., Tan, X., Taylor, G., & Wong, B. (2025). On the evolution of data breach reporting patterns and frequency in the United States: A cross-state analysis. *North American Actuarial Journal, 29*(4), 833–864. https://doi.org/10.1080/10920277.2025.2457491
- Edwards, B., Hofmeyr, S., & Forrest, S. (2016). Hype and heavy tails: A closer look at data breaches. *Journal of Cybersecurity, 2*(1). https://doi.org/10.1093/cybsec/tyw003
- Kostyuk, N., Lee, K., & Lindsay, J. (2026). Coding conflict: Bias and visibility in cyber-incident data construction. *International Studies Quarterly, 70*(4), article sqag080. https://doi.org/10.1093/isq/sqag080
- Rethlefsen, M. L., Kirtley, S., Waffenschmidt, S., Ayala, A. P., Moher, D., Page, M. J., Koffel, J. B., & PRISMA-S Group. (2021). PRISMA-S: An extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews. *Systematic Reviews, 10*, Article 39. https://doi.org/10.1186/s13643-020-01542-z
- Take-Two Interactive Software, Inc. (2022). *Form 10-Q: Quarterly report for the quarterly period ended September 30, 2022* (accession no. 0001628280-22-028716). U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/946581/000162828022028716/ttwo-20220930.htm
- van den Akker, O. R., Weston, S. J., Campbell, L., Chopik, W. J., Damian, R. I., Davis-Kean, P. E., Hall, A. N., Kosie, J. E., Kruse, E., Olsen, J., Ritchie, S. J., Valentine, K. D., van 't Veer, A. E., & Bakker, M. (2021). Preregistration of secondary data analysis: A template and tutorial. *Meta-Psychology, 5*. https://doi.org/10.15626/MP.2020.2625
- Vićić, J., Baram, G., & Gartzke, E. (2026). What lurks beneath the tip of the iceberg? Exploring the "missingness" problem in cyber events data. *International Interactions, 52*(2), 185–212. https://doi.org/10.1080/03050629.2026.2625714
- Woods, D. W., & Böhme, R. (2021). SoK: Quantifying cyber risk. *2021 IEEE Symposium on Security and Privacy*. https://doi.org/10.1109/sp40001.2021.00053
