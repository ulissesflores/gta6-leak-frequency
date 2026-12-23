<!--
SPDX-License-Identifier: CC-BY-4.0
Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Architecture

The package is a set of checkers around frozen files. Nothing here collects data.

```text
sealed run (runs/<id>/manifest.json)
   9 stages -> ROOT -> chain head          verify_sealed_chain.py
        leaves: shipped | redacted | withheld   docs/evidence/sealed-leaves.json
                              |
                              +-- redacted copies  tools/redact_public_copies.py
                                                   docs/evidence/redaction-register.json
frozen data (data/frozen, data/audit) --> recompute_results.py --> output/recomputed-results.json
                                                                        |
article numbers (paper_numbers.json) --> verify_paper_numbers.py <------+
all of the above, plus tests --> run_all.py --> make_provenance.py (SHA256SUMS, chain_hash)
```

| Layer | Files | Role |
|---|---|---|
| Sealed run | `runs/`, `verify_sealed_chain.py`, `docs/evidence/` | the nine-stage hash chain of the study and the register of what ships |
| Public copies | `tools/redact_public_copies.py`, `tools/public_ids.py` | fixed rules that replace document file names, verbatim phrases and informational strings |
| Derived data | `tools/extract_screening_index.py`, `data/derived/` | sentence-free screening index from a withheld file |
| Recomputation | `recompute_results.py`, `scripts/uniao_candidatos.py` | derived counts of the article, from frozen data |
| Numbers | `paper_numbers.json`, `verify_paper_numbers.py` | each printed number tied to a file and field, with a class of evidence |
| Package seal | `make_provenance.py`, `SHA256SUMS`, `output/provenance.json` | a second seal over the files of this package |
| Entry point | `run_all.py`, `scripts/verify_chain.py` | the full run and the light chain check |

The two seals never mix: the sealed run is never rebuilt; the package seal is rebuilt whenever a file
of the package changes. Decisions are in [`adr/`](adr/); the purpose, inputs and outputs of every
script are in [`code-reference.md`](code-reference.md).
