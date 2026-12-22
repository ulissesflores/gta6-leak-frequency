# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Shared helpers of the replication package: paths, hashing and JSON readers.

Purpose
-------
One place for the three things every checker needs: the repository root, the SHA-256 of a file
and a reader for JSON and JSON Lines. Nothing here depends on a third-party package.

Inputs
------
- none (functions take the paths they read)

Outputs
-------
- none (functions return values)

Usage
-----
``from common import ROOT, sha256_file, read_json, read_jsonl``

Status
------
Written on 2026-12-22, after the sealed run; it is not part of the sealed chain.

Author
------
Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ulissesflores/gta6-leak-frequency"


def sha256_file(path: Path) -> str:
    """Return the hex SHA-256 of a file, read in blocks.

    Parameters
    ----------
    path : Path
        File to hash.

    Returns
    -------
    str
        Lower-case hexadecimal digest of the literal bytes.
    """
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def read_json(path: Path):
    """Read a UTF-8 JSON file.

    Parameters
    ----------
    path : Path
        File to read.

    Returns
    -------
    object
        The parsed document.
    """
    return json.loads(Path(path).read_text(encoding="utf-8"))


def read_jsonl(path: Path) -> list[dict]:
    """Read a UTF-8 JSON Lines file, skipping blank lines.

    Parameters
    ----------
    path : Path
        File to read.

    Returns
    -------
    list of dict
        One parsed object per non-blank line (an empty file gives an empty list).
    """
    return [
        json.loads(line)
        for line in Path(path).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
