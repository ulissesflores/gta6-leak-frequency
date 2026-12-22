# Contributing

**English** · [Português (Brasil)](docs/community/CONTRIBUTING.pt-BR.md) · [Español](docs/community/CONTRIBUTING.es.md) · [Italiano](docs/community/CONTRIBUTING.it.md) · [עברית](docs/community/CONTRIBUTING.he.md)

This package records a study that has already run, so most of it cannot change: the files listed
in `runs/*/manifest.json` are leaves of a hash chain and any edit breaks it.

Useful contributions:

- **Replication reports.** Run `python run_all.py` (Python 3.11 or later) and open an issue with
  the summary it prints and your platform.
- **Re-fetching a third-party source.** `data/audit/instrument-audit.json` gives the address, the
  SHA-256 and the verbatim phrase of every document the audit read. If a document changed or a
  phrase is not there, say so: that is a finding about the evidence, not a bug.
- **Bugs in the checkers** (`verify_sealed_chain.py`, `recompute_results.py`,
  `verify_paper_numbers.py`, `run_all.py`, `make_provenance.py`, `tools/`, `tests/`): a pull
  request with a test that fails before the fix.
- **A new search round or an adjudication of the queue** is a new study: please publish it as such
  and cite this package.

Code written after the sealed run follows `ruff` (line length 100, numpy docstrings) and
`interrogate` at 100%. Security and privacy reports: see
[SECURITY.md](SECURITY.md).

## What is not accepted here

This repository studies how leaks are counted; it is not a place to find, share or request leaked
material. Do not post, in an issue, a pull request, a comment or a file, an address, a mirror, a
forum thread, a torrent, a copy or instructions to obtain any leaked or stolen material (source
code, assets, footage, documents or personal data). Anything of the kind is deleted without notice
and may be reported to the platform and to the owners of the material. Reports and discussion of
the study itself, with public sources, are welcome.

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
