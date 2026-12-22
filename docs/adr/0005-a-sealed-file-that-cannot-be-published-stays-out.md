# 0005. A sealed file that cannot be published stays out or ships as a redacted copy

- Status: accepted
- Date: 2026-12-22

## Context

Of the 66 leaves of the sealed run, 44 cannot be published as they are: the preregistration, the
sealed results file, the configurations and most scripts are working material; three screening
files hold verbatim sentences that can name private individuals; ten frozen data files carry the
names of archive documents (some of them named after the people who signed them); four files are
the article PDF and DOCX, which enter only with the DOI. The files are sealed: editing them breaks
the chain.

## Decision

A file that cannot be published is withheld, or ships as a redacted public copy
([ADR 0007](0007-public-copies-redact-document-names.md)). Its sealed hash stays in the manifest
and in `docs/evidence/sealed-leaves.json`, with a status, a category and a reason.
`verify_sealed_chain.py` counts what it recomputed from shipped files (22 leaves), what it verified
on a redacted copy while affirming the sealed hash (12) and what the manifest only affirms (32),
and prints the three. Where the counts depend on a withheld file, a derived file without the private
content ships instead (`data/derived/screening-index.jsonl`, made by
`tools/extract_screening_index.py`), and the tool can re-derive it from the withheld file to prove
the derivation.

## Alternatives considered

- Edit the sealed files in place. Rejected: it breaks the sealed chain.
- Re-seal a clean run. Rejected: a release would anchor this ROOT, and a new ROOT is a new run.
- Ship everything and rely on redaction by the reader. Rejected: privacy is decided before publishing.

## Consequences

A third party cannot verify the withheld leaves, only that the manifest and the register agree about
them, and verifies the redacted ones against the hash of the public copy. The author can move a
file from withheld to shipped by adding the file and changing one status. The chain is intact
either way.
