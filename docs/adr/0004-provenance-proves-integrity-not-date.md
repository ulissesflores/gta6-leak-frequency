# 0004. The hash chain proves integrity, not date

- Status: accepted
- Date: 2026-12-22

## Context

The preregistration claims that the plan came before the data. A hash chain proves that the bytes
have not changed since they were hashed; it does not say when. A third-party timestamp (OpenTimestamps
anchored in Bitcoin, or an RFC 3161 token) would prove the date, and sending a hash to a timestamp
service is a step outside this package.

## Decision

The package states in its README, in REPRODUCIBILITY.md and in the register what the chain proves:
integrity of the sealed bytes and consistency of the stages, not the time they were frozen. The
dates written in the amendments are the author's declarations, presented as such.

Two timestamps were requested on 2026-12-22, by hash alone, for the last three amendments of the
preregistration (7, 8 and 9, each in its own file outside the sealed text): one OpenTimestamps proof
and one RFC 3161 reply per amendment, kept in `timestamps/` with the commands that verify them. The
preregistration file itself was not stamped again, because its hash is already in the sealed chain.
The OpenTimestamps proofs of amendments 7, 8 and 9 have been upgraded (`ots upgrade`) to Bitcoin block
attestations (blocks 981148, 981167 and 981218).

## Alternatives considered

- Timestamp the sealed run's hashes as well. Not done: a timestamp made today proves only that the
  hash existed today, which is true and says nothing about August; it can still be added at release.
- Claim the anteriority from the amendment dates. Rejected: it would claim more than the evidence.
- Stamp the full preregistration again. Rejected: it adds a date for a hash the chain already holds.

## Consequences

The claim "the plan was frozen before the data" rests on the author's word and on the order of the
stages inside the sealed chain (the preregistration stage precedes the data stage in the fold), not
on a public clock. Only amendments 7, 8 and 9 have one, and a timestamp proves the existence of a
hash at a time, never what the withheld text says.
