# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Build or verify the package seal: ``SHA256SUMS`` plus one ``chain_hash`` over it.

Purpose
-------
``SHA256SUMS`` (``sha256sum -c`` format) lists every file that carries science: the frozen data
and the evidence records, the sealed scripts, figures and tables, the sealed run manifest, the
recomputed results, the number table, the checkers and the tests. ``chain_hash`` is the SHA-256 of
``SHA256SUMS`` itself, so a single value
summarises the package. Files that only describe it (READMEs, images, ADRs, workflows, metadata)
are listed in ``output/provenance.json`` as informational and are not hashed, so editing a README
does not move the seal.

Inputs
------
- the repository tree, selected by ``SEALED`` below

Outputs
-------
- ``SHA256SUMS`` and ``output/provenance.json`` (``--build``)
- a pass or fail line (``--verify``); exit code 0 when the seal holds

Usage
-----
``python -I make_provenance.py --build`` or ``python -I make_provenance.py --verify``;
equivalently ``sha256sum -c SHA256SUMS``.

Status
------
Written on 2026-12-22, after the sealed run. This is the seal of the package, a second seal
with its own name; it never touches or replaces the sealed run in ``runs/``.

Author
------
Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SUMS = ROOT / "SHA256SUMS"
PROVENANCE = ROOT / "output" / "provenance.json"
SEALED = (
    "data/**/*",
    "docs/evidence/*",
    "env.json",
    "output/figures/*",
    "output/tables/*",
    "output/recomputed-results.json",
    "output/chain-verification.json",
    "runs/**/*",
    "scripts/*.py",
    "tools/*.py",
    "tests/*.py",
    "common.py",
    "paper_numbers.json",
    "recompute_results.py",
    "verify_paper_numbers.py",
    "verify_sealed_chain.py",
    "run_all.py",
    "make_provenance.py",
    "requirements.txt",
    "requirements.lock",
    "pyproject.toml",
)
SKIP_PARTS = {
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    ".DS_Store",
    ".venv",
    "venv",
    "uv.lock",
}


def sha256(path: Path) -> str:
    """Return the hex SHA-256 of a file.

    Parameters
    ----------
    path : Path
        File to hash.

    Returns
    -------
    str
        Lower-case hexadecimal digest.
    """
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def sealed_files() -> list[Path]:
    """List the files covered by the seal, sorted by path.

    Returns
    -------
    list of Path
        Files matched by ``SEALED``, without caches.
    """
    found = set()
    for pattern in SEALED:
        for p in ROOT.glob(pattern):
            if p.is_file() and not SKIP_PARTS & set(p.relative_to(ROOT).parts):
                found.add(p)
    return sorted(found, key=lambda p: p.relative_to(ROOT).as_posix())


def tracked_paths() -> set[str] | None:
    """List the paths git versions: tracked files and new files that no ignore rule hides.

    Returns
    -------
    set of str or None
        Paths relative to the root, or ``None`` when git or a git working copy is missing.
    """
    try:
        done = subprocess.run(
            [
                "git",
                "-C",
                str(ROOT),
                "ls-files",
                "-z",
                "--cached",
                "--others",
                "--exclude-standard",
            ],
            capture_output=True,
            check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return {p for p in done.stdout.decode("utf-8").split("\0") if p}


def informational_files(sealed: set[str]) -> list[str]:
    """List the files of the tree that the seal does not cover, for the informational record.

    The list comes from what git versions, so a file that an ignore rule hides (a private working
    file next to the checkout) never reaches ``output/provenance.json``; without git it falls
    back to the files on disk.

    Parameters
    ----------
    sealed : set of str
        Paths covered by the seal.

    Returns
    -------
    list of str
        Sorted paths, without the seal files themselves and without caches.
    """
    paths = tracked_paths()
    if paths is None:
        paths = {
            p.relative_to(ROOT).as_posix()
            for p in ROOT.rglob("*")
            if p.is_file() and ".git" not in p.parts
        }
    skip = sealed | {"SHA256SUMS", "output/provenance.json"}
    return sorted(
        p
        for p in paths
        if p not in skip and not SKIP_PARTS & set(Path(p).parts) and (ROOT / p).is_file()
    )


def render() -> str:
    """Render the ``SHA256SUMS`` text for the current tree.

    Returns
    -------
    str
        One ``<digest>  <path>`` line per sealed file.
    """
    return "".join(f"{sha256(p)}  {p.relative_to(ROOT).as_posix()}\n" for p in sealed_files())


def build() -> int:
    """Write ``SHA256SUMS`` and ``output/provenance.json``.

    Returns
    -------
    int
        Always 0.
    """
    text = render()
    SUMS.write_text(text)
    chain = hashlib.sha256(text.encode()).hexdigest()
    sealed = {p.relative_to(ROOT).as_posix() for p in sealed_files()}
    info = informational_files(sealed)
    PROVENANCE.parent.mkdir(exist_ok=True)
    PROVENANCE.write_text(
        json.dumps(
            {
                "chain_hash": chain,
                "definition": "SHA-256 of the file SHA256SUMS",
                "sealed_files": len(sealed),
                "informational_not_hashed": info,
            },
            indent=1,
        )
        + "\n"
    )
    print(f"seal built: {len(sealed)} files, chain_hash {chain}")
    return 0


def verify() -> int:
    """Recompute the seal and compare it with the committed one.

    Returns
    -------
    int
        0 when ``SHA256SUMS`` and ``chain_hash`` both match, 1 otherwise.
    """
    text = render()
    chain = hashlib.sha256(text.encode()).hexdigest()
    stored = json.loads(PROVENANCE.read_text())["chain_hash"]
    if SUMS.read_text() == text and stored == chain:
        print(f"provenance verified: {text.count(chr(10))} files, chain_hash {chain}")
        return 0
    old = dict(line.split("  ", 1)[::-1] for line in SUMS.read_text().splitlines())
    new = dict(line.split("  ", 1)[::-1] for line in text.splitlines())
    changed = sorted(k for k in old.keys() | new.keys() if old.get(k) != new.get(k))
    print(f"provenance MISMATCH: {len(changed)} file(s) differ, e.g. {changed[:5]}")
    return 1


if __name__ == "__main__":
    sys.exit(verify() if "--verify" in sys.argv else build() if "--build" in sys.argv else 2)
