# 0006. Scorecard limits that this repository accepts

- Status: accepted
- Date: 2026-12-22

## Context

OpenSSF Scorecard scores the practices of a repository. A single-maintainer research package cannot
satisfy every check, and a score raised by pretending would be worth less than the one it earns.

## Decision

The repository meets the checks that live in its files: actions pinned by full commit SHA,
read-only workflow tokens, hash-pinned requirements, a security policy with a reporting link and a
deadline, a licence, dependency updates proposed by Dependabot, static analysis by CodeQL, and no
executable binaries in the tree. The lint job installs ruff through its action with the version
and the SHA-256 of the release archive pinned (`checksum:` in `ci.yml`), so the tool is verified,
not only named.

Settings of the hosting service (branch rules, secret scanning, dependency alerts) are applied right
after the first push, as repository settings; they are not files, and this document does not claim
them before they exist. The Scorecard workflow has only a manual trigger: its first run is started by hand after the
branch is protected, so the first published score is the protected one. The weekly run is added in the
first release pull request.

What stays low for structural reasons, and only that:

- **Branch-Protection**: capped below the maximum because the top tiers need a second reviewer.
- **Code-Review** and **Contributors**: one author reviews no one else's change and has no
  second organization behind the package.
- **Maintained**: a repository younger than 90 days scores low whatever it contains.
- **Fuzzing**: the code is a set of checkers for frozen files, not a parser of untrusted input.

Declared as absent until they exist: **Signed-Releases** (needs a release), **CII-Best-Practices**
(a badge needs an application by the maintainer) and **Packaging** (this is not a package published
to a registry).

## Alternatives considered

- **Raise the score by workarounds** (a second account to approve changes, an approval that is not
  a review, a rule with a hidden bypass). Rejected: the number would say something the repository
  does not do.
- **Fuzz the checkers to obtain the Fuzzing point.** Rejected: the inputs are frozen, hashed files,
  so a fuzzer would test nothing a reader depends on.
- **Install ruff with an unpinned action version.** Rejected: a moving tool breaks the formatting
  check without a change in the code; the pin keeps it reproducible and verified.
- **Say nothing about the low checks.** Rejected: a reader would take a low score for neglect.

## Consequences

The Scorecard result will show those checks as low and the file says why, so a reader does not take
the low score for neglect. A check that depends on a setting is scored only after the setting
exists.
