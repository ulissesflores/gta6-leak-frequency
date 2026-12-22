#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Verify the sealed hash chain of the study: the command the article names.

Purpose
-------
The article (Appendix B) says ``python3 scripts/verify_chain.py`` recomputes the chain and exits 0
only if each of the nine stages matches. The sealed script of that name needs every sealed file on
disk, and some sealed files are not published. This file is its public replacement: it hands the
work to ``verify_sealed_chain.py``, which recomputes every stage hash from the leaves of the sealed
manifest (shipped files and redacted copies are checked against their hashes, withheld files take
part with their sealed hash) and compares the stages, the ROOT and the chain head with the sealed
values.

This file is not the sealed script: the sealed one is withheld, and the leaf of this path is
affirmed by the manifest (``docs/evidence/redaction-register.json``, rule R6).

Inputs
------
- the repository tree (``runs/``, ``docs/evidence/`` and the shipped files)

Outputs
-------
- the report of ``verify_sealed_chain.py`` on standard output; exit code = number of problems

Usage
-----
``python3 scripts/verify_chain.py`` from the root of the repository (``--write`` also writes
``output/chain-verification.json``).

Status
------
Written on 2026-12-22, after the sealed run. A wrapper; it adds no check of its own.

Author
------
Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import verify_sealed_chain  # noqa: E402

if __name__ == "__main__":
    sys.exit(verify_sealed_chain.main(sys.argv[1:]))
