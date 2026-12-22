# 0007. Public copies redact the file names of filings, and the sealed hash is affirmed

- Status: accepted
- Date: 2026-12-22

## Context

The frozen data identify every filing by an accession number and the file name the filer gave the
document in the public archive. For most filings the name is generic (`exhibit-a.htm`). For
exhibits such as individual employment, consulting or separation agreements, the filer's file name
often carries the surname of the executive. The name appeared in `id`, `arquivo_edgar` and `url` of
ten sealed data files and of the derived screening index, next to a class (`OCORRIDO`) that is a
lexical reading of a sentence and not a finding about anyone. `SECURITY.md` treats a record that
names a natural person as a defect, and the study is about instruments and organizations, not
people. The same ten files could not simply be edited: they are leaves of the sealed chain.

Three other files had the same problem in a smaller form: a record of company sentences about access
to source code (`data/frozen/recall-local-v2.json`), a script whose comments and example
literals were written for the working copy (`scripts/provenance_chain.py`), and the manifest, whose
informational platform strings identified the machine of the run.

## Decision

1. **Sealed hash affirmed, public copy verified.** A leaf has a third status, `redacted`, next to
   `shipped` and `withheld`. The package ships a public copy; `docs/evidence/redaction-register.json`
   records, per file, the rule, the number of occurrences, the SHA-256 of the sealed original
   (`sha256_before`, the leaf of the manifest, affirmed and not verifiable here) and of the copy
   (`sha256_after`, verified by `verify_sealed_chain.py` and by the tests). The stages, the ROOT and
   the chain head are still recomputed from the sealed hashes, so the chain verifies unchanged.
2. **Rules, versioned and deterministic** (`tools/redact_public_copies.py`, `tools/public_ids.py`):
   R1 the file name becomes `doc-` plus the first ten hexadecimal digits of the SHA-256 of the name,
   inside `id`, `arquivo_edgar` and the `documentos` lists; R2 an address of a document becomes the
   address of the folder of the filing, which names nobody; R3 a literal company sentence is
   dropped, with no hash and no length of it (an unsalted digest of a known sentence can be confirmed
   by guessing); R4 the comments, docstrings and example literals of the one script are
   rewritten and its code is the same, checked by the hash of a normalised syntax tree (docstrings
   dropped, the digits of a `zenodo.<digits>` example masked) recorded in the register; R5 the
   platform and interpreter strings of the manifest are generalised (the manifest is the roof of the
   chain, never a leaf, so no hash moves); R6 the sealed script `scripts/verify_chain.py` is withheld
   and a public wrapper takes its path.
3. **Fix at the source.** `tools/extract_screening_index.py` applies R1 and R2 itself, so a new
   derivation cannot bring the names back. Its tests use synthetic names inside file names and
   addresses, and `tests/test_public_tree.py` fails if any `id`, `url` or `arquivo_edgar` of any
   public data file holds a raw archive file name or a contract word next to a file suffix.
4. **Nothing else moves.** Joins hold because every file uses the same function (the union of the
   rounds is the union script run on the redacted lists, and the test compares it with the shipped
   union); every count, every class and the 112 numbers of the number table are unchanged.
5. **The release sentences** are annotated with a `polarity` (`negated` or `not_negated`) by a
   declared lexical rule in the extractor. The annotation does not change the class: the 13
   sentences of the release cell are negations (the company states it never released its code) and
   stay `OCORRIDO`, which the data dictionary now says is a lexical class (ADR 0002).
6. **Not touched:** `env.json` is the genesis of the chain, a sealed leaf shipped as it is; it lists
   the interpreter and three package versions, and no platform, machine name, user, path or address.

## Alternatives considered

- Keep the names: rejected; it contradicts the stated policy and invites a reader or a search
  engine to associate a person with a class.
- Delete the rows: rejected; counts, joins and the number table would change.
- Re-seal a run with redacted data: rejected; a new ROOT is a new run, and the article already
  cites the seals of this one.
- A salted or keyed pseudonym: rejected; nobody could check the redaction, and the original names
  are public in the archive anyway.

## Consequences

- **What the package no longer contains:** the file names. A person who reads the public data finds
  accessions, opaque ids and folder addresses.
- **What it does not claim:** the opaque id is a hash of a public name, not a secret. Anyone who
  opens the folder of a filing in the SEC archive can recompute the hash of each name in it and match
  it to our id, and the filer's own address stays public there. The package does not redistribute
  the names; it does not make them unrecoverable.
- **What a third party can verify:** every count and aggregate (`run_all.py`), the hash of every
  public copy (`verify_sealed_chain.py`), the register, and that the code of the one redacted script
  is the sealed code. **What they cannot do** without the originals: check that a public copy was
  derived from the sealed bytes, or tell, from the package alone, which file of which filing a
  public id stands for. The sealed hash of each redacted leaf is affirmed by the manifest, as for a
  withheld leaf; the originals stay in the author's private archive.
- A fresh derivation of the redacted copies is possible for anyone who holds the sealed originals:
  `python tools/redact_public_copies.py --originals DIR` compares the result with the shipped copies
  byte for byte.
- **Environment leaf:** `env.json` is the genesis of the chain and ships unchanged, because its
  bytes are hashed into the ROOT. It names the interpreter and three package versions (needed to
  reproduce the run) and no platform, machine, user or path; it is the one place where exact
  versions stay.
- **Chain link:** the manifest records the chain head of the preceding export of the same study
  (`prev_chain_head`). That earlier manifest is not part of this package, so the link is stated, not
  resolvable from the shipped files; the ROOT and chain head of this run are recomputed in full.
