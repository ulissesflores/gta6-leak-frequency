# Reproducibility

This package carries two kinds of seal, and they prove different things.

## Seal 1: frozen evidence (proves non-tampering, cannot be re-run)

The search of the SEC full-text archive ran in three rounds, whose configurations were declared on
2026-08-30, 2026-09-01 and 2026-09-02; the screening of the union followed. The archive is a live service whose index changes, so the same
queries need not return the same filings today. What the seal proves is that the shipped bytes are
the bytes that were hashed when the run was sealed (the run id is the folder name under `runs/`):
of the 66 leaves of the sealed run, 22 are in this package byte for byte and are recomputed by
`verify_sealed_chain.py`; 12 ship as redacted public copies (see "Redacted copies" below), whose
sealed hash is affirmed by the manifest and whose copy is verified against its own hash; the other
32 are withheld, and the sealed manifest affirms their hash without this package being able to
verify it ([docs/evidence/sealed-leaves.json](docs/evidence/sealed-leaves.json) lists each one,
with the reason). The hashes of the filings the screening read are in `data/derived/screening-index.jsonl`
(`doc_sha256`); a reader can fetch a filing by its address and compare.

The same holds for the audit of the instruments (`data/audit/`): it transcribes what the audit found
and quotes one phrase from each third-party document, identified by address and SHA-256. Checking the
phrase means fetching the document; this package does not redistribute it.

## Seal 2: reproducible derivation (re-run it)

Everything computed from frozen data is re-run by `run_all.py`:

| Step | What is re-run | Expected |
|---|---|---|
| Hash chain | stage hashes, ROOT and chain head from the leaves of the sealed manifest; each redacted copy against its public hash | ROOT `fd466cb4...`, chain head `32b77f55...`, as sealed |
| Redacted copies | `tools/redact_public_copies.py` | the register of copies agrees with the leaves and no public field holds a document file name; with `--originals DIR` the copies are re-derived from the sealed originals |
| Union of rounds | `scripts/uniao_candidatos.py` (the sealed script) on the three round lists | identical, byte for byte, to `data/frozen/candidatos-edgar-uniao.jsonl` |
| Screening index | `tools/extract_screening_index.py --check` | needs the withheld screening file; SKIPPED without it |
| Counts | `recompute_results.py` | identical to `output/recomputed-results.json` |
| Numbers | `verify_paper_numbers.py` | every printed number matches its source file |
| Tests | `pytest` | all pass, including the negative controls |
| Seal | `make_provenance.py --verify` | `SHA256SUMS` and `chain_hash` unchanged |

The package seal (`SHA256SUMS`, `chain_hash`) is a second seal with its own name: it covers the files
of this package. It never replaces the sealed run of the study, which is never rebuilt.

Every number the article prints is in `paper_numbers.json` with a class: `recomputed` (derived here
from frozen data), `transcribed` (read from a frozen record that cannot be re-run offline; the
check is that the article and the record agree, not that the measurement repeats) or `sealed` (a
hash of the chain). The three are never mixed in a count.

## Redacted copies

Twelve files of the sealed run would expose the names of archive documents (some are named after
the people who signed them) or phrases of working notes. The package ships a copy made by a fixed,
versioned rule (`tools/redact_public_copies.py`, rules R1 to R6, [ADR 0007](docs/adr/0007-public-copies-redact-document-names.md)),
and `docs/evidence/redaction-register.json` records for each copy the rule, the number of
replacements, the sealed hash before and the hash of the copy after. No count or published number
changes: the checks that recompute them run on the copies. What a third party can and cannot do is
stated in the ADR: the derivation of a copy from its original can be re-run only by someone who
holds the original; the copy itself, its hash and the register are checked by anyone.

The recorded environment is `env.json`, the first leaf of the chain, shipped byte for byte and never
edited: it lists the Python version and the three analysis packages with their versions, and no
platform, machine or user (its comment is in Portuguese, the language of the sealed evidence). The
platform is an informational field of the run manifest, generalised to "macOS" and "Python 3" (the manifest is the roof of the chain, not a leaf, so the
ROOT does not depend on it).

## Two tracks

- **Track 1 (light, seconds).** Standard library only, no installation:
  `python3 -I make_provenance.py --verify` (package seal) and `python3 scripts/verify_chain.py`
  (sealed chain; a wrapper of `verify_sealed_chain.py`, not a leaf of the chain).
- **Track 2 (full, `run_all.py`).** Everything in the table above, including the tests; needs the
  hash-pinned `requirements.lock`.

## How to run

```bash
python3.11 -m venv .venv && . .venv/bin/activate
pip install --require-hashes --no-deps -r requirements.lock
python run_all.py
```

Expected last line: `provenance verified: ...`. Python 3.11 or later; the study's own code uses only
the standard library.

## What cannot be re-run, and why

- **The search.** It queries a live archive; the sealed results are the evidence, and a new search is a
  new round with its own configuration, not a replication.
- **The screening.** It reads filings that this package does not redistribute, and its sentence-level
  output is withheld because verbatim sentences from public filings can name private
  individuals. The derived index in `data/derived/` is what the counts need; with the withheld file
  (`--triage PATH`) `run_all.py` re-derives the index and compares it.
- **The adjudication.** Nobody adjudicated the queue. The study counts matches of a declared filter
  and does not count incidents; the human step is future work, and nothing here simulates it.
- **The instrument audit and the control harness.** They read third-party documents and a database
  tarball (the VERIS Community Database, CC-BY-SA-4.0, about 49 MB) that this package does not
  redistribute. The records are shipped as data; the harness ran in the sealed-era environment
  and its ten results are transcribed.
- **The preregistration.** It is withheld; the hash of the file and the hash of the bytes before each of its six amendments are in
  `docs/evidence/preregistration.json`. These hashes show that the text before each amendment is the text that was frozen; they do not
  show when it was frozen, because the text has no external timestamp (see
  [docs/adr/0004](docs/adr/0004-provenance-proves-integrity-not-date.md)); only the hashes of its
  amendments 7, 8 and 9 were stamped, on 2026-12-22 (`timestamps/README.md`).
- **The sealed results file and the article files.** They are withheld; the figures and the tables
  that can be published are shipped, and the counts they hold are recomputed.

## Languages

The sealed evidence is in Portuguese in part and is not translated: translating it would break its
hashes. The code written after the sealed run, the records in `data/audit/` and `data/derived/`, and
this file are in English.
