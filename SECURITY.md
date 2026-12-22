# Security and privacy policy

This repository is a replication package: frozen data, records of an audit, scripts and tests. It
runs no service and holds no credentials. Two kinds of report are in scope.

## What to report

1. **Integrity.** A shipped file that does not match its leaf of the sealed hash chain, its line of
   `SHA256SUMS` or the `chain_hash`; a check of `run_all.py` that passes when it should fail.
2. **Privacy.** Anything in the package that exposes a person, or the author's private working
   environment, beyond what [docs/evidence/sealed-leaves.json](docs/evidence/sealed-leaves.json)
   already declares. The study counts organizations and filings; no natural person is a unit of
   analysis, and any record that names one is a defect to report.

## How to report

Report a vulnerability privately through GitHub's private vulnerability reporting:
https://github.com/ulissesflores/gta6-leak-frequency/security/advisories/new

Please do not open a public issue for a privacy report. Say which file and line, what it exposes or
breaks, and how you found it.

## Disclosure timeline

A report is acknowledged within 14 days. A confirmed problem is fixed in a new version within 90
days, and the fix is described in that version's release notes; coordinated disclosure follows
after the fix is published. Versions already deposited on Zenodo cannot be deleted: the correction
says what changed.

## Supported versions

Only the latest version is corrected.
