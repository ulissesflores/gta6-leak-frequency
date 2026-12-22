# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Check every number the article prints against the file it comes from.

Purpose
-------
``paper_numbers.json`` lists each printed number: the text as printed, the numeric value, the
tolerance, the class of the evidence behind it and the key of a JSON file of this package that
holds it. Three classes, never mixed:

- ``recomputed``: the number is derived by ``recompute_results.py`` from frozen data that this
  package ships (a real reproduction);
- ``transcribed``: the number is read from a frozen record that this package ships as data
  (``data/audit/``, ``docs/evidence/``) because the measurement cannot be run again offline
  (a third-party archive, a retired endpoint); the check is that the article and the record agree,
  not that the measurement repeats;
- ``sealed``: the number is a hash of the sealed chain, recomputed by ``verify_sealed_chain.py``.

Inputs
------
- ``paper_numbers.json`` and the JSON files it names
- optional ``--paper PATH``: the article's Markdown (it is not shipped). Then every
  ``<!-- num:KEY -->`` marker of the text must be covered by an entry, the number that follows the
  marker must equal the entry's printed text, and every entry's ``anchor`` sentence must appear
  in the text with the printed number inside it

Outputs
-------
- one line per problem, then a summary; exit code = number of problems

Usage
-----
``python verify_paper_numbers.py [--paper PATH]``

Status
------
Written on 2026-12-22, after the sealed run.

Author
------
Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from common import ROOT, read_json

TABLE = ROOT / "paper_numbers.json"
CLASSES = ("recomputed", "transcribed", "sealed")
WORDS = {
    w: i for i, w in enumerate("zero one two three four five six seven eight nine ten".split())
}
WORDS["none"] = 0
MARKER = re.compile(r"<!--\s*num:(\S+)\s*-->\s*(\d[\d.]*)")


def parse_number(text: str) -> float:
    """Convert a number as printed (``2141``, ``.69``, ``19.5%``, ``eight``) to float.

    Parameters
    ----------
    text : str
        Printed value; a trailing ``%`` is ignored and small number words are accepted.

    Returns
    -------
    float
        The numeric value.
    """
    t = text.strip().rstrip("%").replace(",", "")
    if t.lower() in WORDS:
        return float(WORDS[t.lower()])
    return float(t if not t.startswith(".") else "0" + t)


def load() -> list[dict]:
    """Read the number table.

    Returns
    -------
    list of dict
        Entries of ``paper_numbers.json``.
    """
    return read_json(TABLE)["numbers"]


def lookup(file: str, key: str):
    """Read one value of a JSON file by a dotted key (list indices are numbers).

    Parameters
    ----------
    file : str
        Path of the JSON file relative to the repository root.
    key : str
        Dotted key, e.g. ``release_contrast.v2.fisher_p``.

    Returns
    -------
    object
        The value found.
    """
    node = read_json(ROOT / file)
    for part in key.split("."):
        node = node[int(part)] if isinstance(node, list) else node[part]
    return node


def check(entry: dict) -> str | None:
    """Compare one entry with its source.

    Parameters
    ----------
    entry : dict
        One entry of the table.

    Returns
    -------
    str or None
        A message when the number does not hold, else ``None``.
    """
    src = entry["source"]
    try:
        got = lookup(src["file"], src["field"])
    except (OSError, KeyError, IndexError, ValueError) as e:
        return f"{entry['id']}: source unreadable ({type(e).__name__}: {e})"
    want = entry["value"]
    if isinstance(want, str):
        ok = got.startswith(want) if entry.get("match") == "prefix" else got == want
        return None if ok else f"{entry['id']}: printed {want!r}, source {str(got)[:24]!r}"
    if isinstance(got, bool) or not isinstance(got, (int, float)):
        return f"{entry['id']}: source is not a number ({got!r})"
    if abs(got - want) > entry["tol"] + 1e-12:
        return (
            f"{entry['id']}: printed {entry['printed']} ({want}), source {got}, tol {entry['tol']}"
        )
    return None


def printed_consistent(entry: dict) -> bool:
    """Check that the printed text and the stored value agree.

    Parameters
    ----------
    entry : dict
        One entry of the table.

    Returns
    -------
    bool
        ``True`` when the printed text parses to the stored value (or the value is a string).
    """
    if isinstance(entry["value"], str):
        return entry["printed"].rstrip("\u2026") == entry["value"]
    return abs(parse_number(entry["printed"]) - entry["value"]) < 1e-9


def structure_problems(entries: list[dict]) -> list[str]:
    """Check the shape of the table.

    Parameters
    ----------
    entries : list of dict
        Entries of the table.

    Returns
    -------
    list of str
        One message per structural problem: duplicate ids, unknown class, missing field.
    """
    out, seen = [], set()
    for e in entries:
        if e["id"] in seen:
            out.append(f"{e['id']}: duplicate id")
        seen.add(e["id"])
        if e.get("class") not in CLASSES:
            out.append(f"{e['id']}: class {e.get('class')!r} is not one of {CLASSES}")
        for field in ("claim", "printed", "value", "source"):
            if field not in e:
                out.append(f"{e['id']}: missing {field}")
        if not isinstance(e.get("value"), str) and "tol" not in e:
            out.append(f"{e['id']}: numeric entry without tolerance")
    return out


def paper_problems(entries: list[dict], text: str) -> list[str]:
    """Check the table against the article text.

    Parameters
    ----------
    entries : list of dict
        Entries of the table.
    text : str
        The article's Markdown.

    Returns
    -------
    list of str
        Problems: a marker without an entry, a marker whose number is not the printed one, an
        anchor missing from the text or one that does not contain the printed number.
    """
    out = []
    by_key = {e["sealed_path"]: e for e in entries if e.get("sealed_path")}
    flat = re.sub(r"\s+", " ", text)
    for key, token in MARKER.findall(text):
        e = by_key.get(key)
        if e is None:
            out.append(f"marker num:{key} has no entry")
        elif token.rstrip(".") != e["printed"]:
            out.append(f"marker num:{key} prints {token!r}, entry says {e['printed']!r}")
    for e in entries:
        anchor = e.get("anchor")
        if anchor is None:
            continue
        a = re.sub(r"\s+", " ", anchor)
        if a not in flat:
            out.append(f"{e['id']}: anchor not found in the article")
        elif e["printed"] not in a:
            out.append(f"{e['id']}: printed {e['printed']!r} is not inside its anchor")
    return out


def main(argv: list[str]) -> int:
    """Check all numbers; with ``--paper PATH`` also check them against the article text.

    Parameters
    ----------
    argv : list of str
        Command-line arguments.

    Returns
    -------
    int
        Number of problems.
    """
    entries = load()
    problems = structure_problems(entries)
    problems += [m for e in entries if (m := check(e))]
    problems += [
        f"{e['id']}: printed text {e['printed']!r} does not match value {e['value']}"
        for e in entries
        if not printed_consistent(e)
    ]
    if "--paper" in argv:
        text = Path(argv[argv.index("--paper") + 1]).read_text(encoding="utf-8")
        problems += paper_problems(entries, text)
    for p in problems:
        print("MISMATCH", p)
    by_class = {c: sum(e["class"] == c for e in entries) for c in CLASSES}
    print(
        f"paper numbers: {len(entries) - len({p.split(':')[0] for p in problems})} of "
        f"{len(entries)} hold ({by_class})"
        if not problems
        else f"paper numbers: {len(problems)} problem(s) in {len(entries)} entries"
    )
    return len(problems)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
