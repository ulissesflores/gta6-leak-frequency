# 0003. Amendments to a preregistration live in their own file

- Status: accepted
- Date: 2026-12-22

## Context

This study's preregistration holds its six dated amendments in the same file as the plan, appended
under section 7. The text before the first amendment is 12992 bytes with a known hash, so the pair
proves the plan was not edited in place; but every amendment changes the hash of the whole file, and
a reader has to know the byte offsets to check the plan separately from its amendments.

## Decision

The package records the limitation instead of hiding it: `docs/evidence/preregistration.json` gives
the hash of the whole file, of the 12992-byte prefix and of the bytes before each amendment, so a
holder of the file can check the sequence with `head -c`. For future studies by the same author the plan is
frozen once and each amendment is a separate dated file (`AMENDMENT-N.md`), each with its own hash.

## Alternatives considered

- Split the file now. Rejected: it is a leaf of the sealed chain; changing it breaks the chain.
- Say nothing. Rejected: the limitation is real and cheap to state.

## Consequences

The prefix hashes are only checkable by someone who holds the file, which this package withholds (see
ADR 0005). The register is a convenience for the author and for an auditor given the file, not
independent proof.
