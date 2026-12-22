# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Make the repository root importable from the tests and give them a scratch copy of the tree.

Usage
-----
Loaded by pytest on its own; it has no command of its own.

Status
------
Written after the sealed run (2026-12-22); runs offline and needs no withheld file.

Author: Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True


def tracked_names():
    """Return the tracked file names, or ``None`` when the folder has no git metadata."""
    if not (ROOT / ".git").exists():
        return None
    raw = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True)
    return [n for n in raw.stdout.decode("utf-8").split("\0") if n]


@pytest.fixture
def tree_copy(tmp_path):
    """Copy the repository into a temporary folder: tracked files, or the tree without caches."""
    dest = tmp_path / "copy"
    names = tracked_names()
    if names is None:
        shutil.copytree(
            ROOT,
            dest,
            ignore=shutil.ignore_patterns(
                ".git",
                ".venv",
                "venv",
                "__pycache__",
                ".pytest_cache",
                ".ruff_cache",
                "replication",
            ),
        )
        return dest
    for name in names:
        if (ROOT / name).is_file():
            (dest / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, dest / name)
    return dest
