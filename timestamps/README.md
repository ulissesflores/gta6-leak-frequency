<!--
SPDX-License-Identifier: CC-BY-4.0
Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Timestamps of amendments 7, 8 and 9 of the preregistration

Two independent public timestamps, made on 2026-12-22, for the hash of each of the last three
amendments of the preregistration. **Only hashes were sent; the text of the amendments is withheld
and is not in this repository** ([ADR 0005](../docs/adr/0005-a-sealed-file-that-cannot-be-published-stays-out.md)).
Amendments 7, 8 and 9 are each a separate dated file outside the sealed preregistration ([ADR 0003](../docs/adr/0003-amendments-live-in-their-own-file.md)).
The preregistration file itself, with its first six amendments, was not stamped again: its hash is
already in the sealed chain ([`docs/evidence/preregistration.json`](../docs/evidence/preregistration.json)),
and this repository's seal does not move because of these files.

What a stamp proves: that the 64-character hash in the `.sha256` file existed at the time of the
stamp. It does not prove what the amendment says (the text is withheld), and the amendments 1 to 6
were not stamped ([ADR 0004](../docs/adr/0004-provenance-proves-integrity-not-date.md)).

| Amendment | Hash file (SHA-256 of the withheld text) | OpenTimestamps | RFC 3161 (FreeTSA) | Stamped (GMT) |
|---|---|---|---|---|
| 7 | `AMENDMENT-07-2026-12-22.md.sha256` | `.ots` | `.tsq` (request), `.tsr` (reply) | 2026-12-22 07:18:06 |
| 8 | `AMENDMENT-08-2026-12-22.md.sha256` | `.ots` | `.tsq`, `.tsr` | 2026-12-22 07:18:09 |
| 9 | `AMENDMENT-09-2026-12-22.md.sha256` | `.ots` | `.tsq`, `.tsr` | 2026-12-22 19:48:27 |

The object stamped is the `.sha256` file itself (one line: hash, two spaces, file name). A holder of
the amendment text checks the chain in two steps: `sha256sum AMENDMENT-07-2026-12-22.md` gives the
hash in the `.sha256` file, and the commands below show that the `.sha256` file is the stamped one.

## Verify

From this folder. `freetsa-cacert.pem` and `freetsa-tsa.crt` are the certificates of the time
stamping authority, as published at <https://freetsa.org>. They are Free TSA's, redistributed unmodified
and outside the licences of this package (Free TSA declares no licence for them; see `NOTICE` and
`LICENSES/LicenseRef-Third-Party-Certificate.txt`).

```bash
# RFC 3161: the reply signs the hash of the .sha256 file; expect "Verification: OK"
openssl ts -verify -data AMENDMENT-07-2026-12-22.md.sha256 -in AMENDMENT-07-2026-12-22.md.sha256.tsr \
  -CAfile freetsa-cacert.pem -untrusted freetsa-tsa.crt
openssl ts -verify -data AMENDMENT-08-2026-12-22.md.sha256 -in AMENDMENT-08-2026-12-22.md.sha256.tsr \
  -CAfile freetsa-cacert.pem -untrusted freetsa-tsa.crt
openssl ts -verify -data AMENDMENT-09-2026-12-22.md.sha256 -in AMENDMENT-09-2026-12-22.md.sha256.tsr \
  -CAfile freetsa-cacert.pem -untrusted freetsa-tsa.crt

# the time inside the reply
openssl ts -reply -in AMENDMENT-07-2026-12-22.md.sha256.tsr -text | grep "Time stamp"

# OpenTimestamps (pip install opentimestamps-client): the proof file is next to the .sha256 file
ots verify AMENDMENT-07-2026-12-22.md.sha256.ots
ots verify AMENDMENT-08-2026-12-22.md.sha256.ots
ots verify AMENDMENT-09-2026-12-22.md.sha256.ots
```

`openssl` prints a warning that the TSA certificate "is not a CA cert"; that is expected, it is the
signing certificate of the authority, not a root.

## State of the OpenTimestamps proofs

The proofs of amendments 7 and 8 are complete: `ots upgrade` replaced the calendar commitments by Bitcoin block
attestations on 2026-12-22 (amendment 7: block 981148; amendment 8: block 981167; `ots info` on each
`.ots` file lists the attestation). The RFC 3161 replies were complete from the start. The proof of amendment 9 was upgraded the same day (block 981218), so the three OpenTimestamps proofs are complete.
