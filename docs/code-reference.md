# Code reference

Every script of the study, shipped or not: purpose, inputs, outputs, author and licence. Author of
all of them: Carlos Ulisses Flores, Codex Hash Research Laboratory,
[ORCID 0000-0002-6034-7765](https://orcid.org/0000-0002-6034-7765). Licence of all of them:
Apache-2.0.

The scripts under `scripts/` are leaves of the sealed hash chain and carry no SPDX header, because
adding one would change their hash; [REUSE.toml](../REUSE.toml) assigns their licence instead. Files
written after the sealed run carry a full header and a numpy-style docstring.

Each sealed leaf has one of three statuses in [docs/evidence/sealed-leaves.json](evidence/sealed-leaves.json):
`shipped` (byte for byte), `redacted` (a public copy made by a fixed rule, with the sealed hash
affirmed and the hash of the copy verified; [redaction register](evidence/redaction-register.json),
[ADR 0007](adr/0007-public-copies-redact-document-names.md)) or `withheld` (hash only).

## Shipped sealed scripts

| Script | Status | Purpose | Inputs | Outputs |
|---|---|---|---|---|
| `scripts/provenance_chain.py` | `redacted` (rule R4: comments, docstrings and example literals rewritten; the code is the same, checked by a normalised syntax tree) | The staged Merkle hash chain: a Merkle tree (RFC 6962) per stage, the stages folded into a ROOT, the ROOT linked to the previous chain head. Standard library only. Has an executable tamper-detection self-test (`selftest`). | a tree of files and a stage configuration (`build`); a sealed manifest (`verify`) | the provenance object; exit code = number of mismatches |
| `scripts/uniao_candidatos.py` | `shipped` (byte-identical to the sealed leaf) | Unites the candidate lists of the search rounds into one set. The union only adds, never removes, so it cannot select a result; each candidate keeps the union of the queries that retrieved it. | candidate lists (`.jsonl`) and `--destino` | the union list; exit 1 if the union is smaller than its largest input |

## Sealed scripts withheld from the package

Their hash is a leaf of the chain and appears in [docs/evidence/sealed-leaves.json](evidence/sealed-leaves.json)
with the reason they stay out. The purposes below are given so that the chain can be read.

| Script | Purpose |
|---|---|
| `scripts/coleta_serie.py` | Runs the declared queries of the first round against the archive, pages each to the end, filters by the declared product class and freezes the result. Enumerates candidates; decides nothing. |
| `scripts/coleta_serie_v2.py` | The same for the generating grammar of the second and third rounds: expands the declared product of lists and runs every cell, reporting the empty ones too. |
| `scripts/medir_cobertura_edgar.py` | Measures the continuity of the archive, calendar year by calendar year, as data rather than as the source's promise. |
| `scripts/adjudica_serie.py` | Screens the candidates against the inclusion criterion and nothing else: separates a sentence that states that something happened from risk-factor language that states it as a possibility. |
| `scripts/prepara_adjudicacao.py` | Groups the screening by organization and writes the queue for human reading. Decides nothing. |
| `scripts/recall_local_v2.py` | Runs the grammar locally over filings already downloaded, to ask what the search source does not answer. |
| `scripts/metadata_resumo.py`, `scripts/corrige_resumos.py` | Derive the provenance metadata of a frozen summary from the configuration it summarizes, and regenerate the three summaries beside the originals, never over them. |
| `scripts/make_run.py` | Compiles the sealed results file (`output/results.json`) from the frozen data. |
| `scripts/recontagem_liberacao_por_rodada.py` | Recounts the release-verb contrast in rounds two and three without touching the sealed results file. Its logic is re-implemented in `recompute_results.py`. |
| `scripts/make_figures.py`, `scripts/make_tables.py` | Draw the figures and write the tables from the sealed results file, one dataset per language. |
| `scripts/make_export.py`, `scripts/fix_docx_tables.py` | Publication tooling of the article. Not needed to reproduce a number. |
| `scripts/build_run.py` | Seals the run: computes the chain over the artifacts and writes the manifest. |
| `scripts/analise.py` | Estimators of the preregistered trend analysis, not used for any published number once the claim was reduced (see ADR 0001). |
| `scripts/retirar_um_criterio.py` | Leave-one-out test over the eight criteria; re-implemented in `recompute_results.py` from `data/audit/`. |
| `scripts/verify_figures.py` | Verifies the figure-to-claim pairing; needs the article text and the sealed results file, which are not shipped. |

## Code written after the sealed run (full header, numpy docstrings, `interrogate` 100%)

| File | Purpose | Inputs | Outputs |
|---|---|---|---|
| `common.py` | Paths, SHA-256 and JSON readers. | none | none |
| `scripts/verify_chain.py` | **Not the sealed script of the same name.** The article (Appendix B) names `python3 scripts/verify_chain.py`; the sealed script needs every sealed file on disk and is withheld, so this file is its public replacement and only delegates to `verify_sealed_chain.py`. It is not a leaf of the chain: the leaf of this path stays affirmed by the manifest (register rule R6). | `runs/`, `docs/evidence/` | the report of `verify_sealed_chain.py` |
| `verify_sealed_chain.py` | Verifies the sealed chain from the leaves of the manifest, the shipped files and the redacted copies; counts what it recomputed, what it verified as a public copy and what it only affirms. | `runs/*/manifest.json`, `docs/evidence/sealed-leaves.json` | report; `--write`: `output/chain-verification.json` |
| `recompute_results.py` | Recomputes the derived counts of the article from frozen data and copies recorded measurements (standard library only; Fisher's exact test by `math.comb`). | `data/` | compare with, or `--write`, `output/recomputed-results.json` |
| `verify_paper_numbers.py` | Checks each printed number against its source file; with `--paper`, against the article text. | `paper_numbers.json` | one line per mismatch |
| `tools/extract_screening_index.py` | Derives the sentence-free screening index from the withheld screening file, with opaque filing ids and folder addresses, and marks the polarity of the one sentence file. | `--triage PATH` | `data/derived/*` or, with `--check`, a comparison |
| `tools/public_ids.py` | The rule that replaces an archive file name by an opaque stand-in and an address by the folder of the filing; the detector of raw file names. | none | none |
| `tools/redact_public_copies.py` | Rules R1 to R6 and the books of the redacted copies: derives them from the sealed originals when these are at hand, and verifies copies, register and leaves when not. | `--originals DIR` (optional) | `docs/evidence/redaction-register.json`; a report |
| `make_provenance.py` | Builds or verifies the package seal (`SHA256SUMS`, `chain_hash`). | the tree | `SHA256SUMS`, `output/provenance.json` |
| `run_all.py` | Single entry point: runs the steps above and the tests. | the tree | summary; exit code = failed steps |
| `tests/*.py` | The assertions behind every published number, the negative controls and the checks of the public tree. | the tree | pass or fail |
| `assets/brand/make_brand.py` | Draws the README banner, the four finding cards and the audit figure as SVG, in five languages and two themes, and derives the dark laboratory mark. Outside the seal; `tests/test_readme_assets.py` checks its input values and that the files exist. | `output/recomputed-results.json`, `data/audit/instrument-audit.json`, `paper_numbers.json` | `assets/brand/*.svg`, `assets/brand/lab-lockup-dark.png` |
| `assets/demo/verify-{light,dark}.tape` | VHS scripts that record the README terminal demo (`make_provenance.py --verify`, then `run_all.py`). Recorded after the final seal; outside the seal. | the repository | `assets/demo/verify-{light,dark}.gif` |
