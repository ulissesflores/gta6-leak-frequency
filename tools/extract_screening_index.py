# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Derive the sentence-free screening index from the sealed screening file.

Purpose
-------
The sealed screening of the union of the three search rounds
(``data/frozen/triagem-edgar-uniao.jsonl``) keeps, for every filing, the verbatim sentences that
matched the declared filter. Those sentences come from public filings and can name private
individuals as parties to litigation, so the file is not shipped (see ``docs/adr/0002``). This tool
derives what the counts need: per filing, the class given by the screening, the identifiers, the
strategies that retrieved it and, per search cell, how many sentences matched. It also copies the
sentences of one cell, the only one the article quotes, and marks each with its polarity.

The archive file name of a filing is never copied: it is chosen by the filer and, for exhibits such
as individual employment agreements, it can name a person. The identifier keeps the accession
number and replaces the file name by an opaque stand-in; the address points to the folder of the
filing (``tools/public_ids.py``, ``docs/adr/0007``).

Inputs
------
- ``--triage PATH``: the sealed screening file; its SHA-256 must equal the leaf in
  ``docs/evidence/sealed-leaves.json``
- ``--root PATH``: repository root (default: the root of this checkout)

Outputs
-------
- ``data/derived/screening-index.jsonl`` (one object per filing, sorted by the public id)
- ``data/derived/release-cell-sentences.jsonl`` (the sentences of the cell ``RELEASE_CELL``)
- ``data/derived/screening-index.meta.json`` (source hash, counts, definition of every field)
- with ``--check``: nothing is written; the three files are compared byte for byte instead

Usage
-----
``python tools/extract_screening_index.py --triage /path/to/triagem-edgar-uniao.jsonl [--check]``

Status
------
Written on 2026-12-22, after the sealed run. Anyone who holds the sealed screening file can run it
with ``--check``; the package ships only its output.

Author
------
Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common import ROOT, read_json, read_jsonl, sha256_file  # noqa: E402
from tools.public_ids import folder_url, opaque_id  # noqa: E402

SEALED_PATH = "data/frozen/triagem-edgar-uniao.jsonl"
RELEASE_CELL = "released our source code"
# a sentence is negated when it carries one of these words: a lexical annotation, not a class
NEGATION = re.compile(r"\b(never|not|no|neither|nor|without|cannot)\b|n't", re.IGNORECASE)
FIELDS = {
    "id": "filing identifier: accession number, a colon and an opaque stand-in for the archive "
    "file name (doc- plus ten hex digits of the SHA-256 of the name; the name is not published)",
    "cik": "registrant identifier assigned by the regulator (the organization)",
    "entity": "registrant name as shown by the archive",
    "form": "form type of the filing",
    "file_date": "filing date (ISO 8601)",
    "sic": "four-digit industry code of the registrant",
    "url": "address of the folder of the filing in the public archive (not of a file in it)",
    "doc_sha256": "SHA-256 of the filing text as retrieved",
    "class": "LEXICAL class of the matched sentences by mood: OCORRIDO (past or present tense), "
    "DUVIDOSO (doubtful) or HIPOTETICO (hypothetical). A match of the filter is not an incident "
    "(docs/adr/0002); in particular a negated sentence can be classed OCORRIDO",
    "strategies": "search queries that retrieved the filing",
    "hypothetical_sentences": "number of sentences classed as hypothetical and not kept",
    "cells": "number of kept sentences per matched cell (query target)",
}


def polarity(sentence: str) -> str:
    """Annotate a sentence as negated or not, by a declared lexical rule.

    Parameters
    ----------
    sentence : str
        A sentence kept by the screening.

    Returns
    -------
    str
        ``negated`` if the sentence holds a negation word (``NEGATION``), else ``not_negated``.
        A lexical annotation: it does not change the class given by the screening.
    """
    return "negated" if NEGATION.search(sentence) else "not_negated"


def derive(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    """Reduce screening records to the index and to the sentences of ``RELEASE_CELL``.

    The file name of every filing is replaced by its opaque stand-in and the address by the folder
    of the filing; the accession, the class and every count are kept.

    Parameters
    ----------
    rows : list of dict
        Records of the sealed screening file.

    Returns
    -------
    tuple of list of dict
        The index rows and the release-cell sentence rows, both sorted by the public filing id.

    Raises
    ------
    ValueError
        If two filings get the same public id, or an id or address has an unexpected shape.
    """
    index, sentences = [], []
    seen: set[str] = set()
    for r in rows:
        public_id = opaque_id(r["id"])
        if public_id in seen:
            raise ValueError(f"two filings share the public id {public_id}")
        seen.add(public_id)
        cells = Counter(f["alvo"] for f in r["frases"])
        index.append(
            {
                "id": public_id,
                "cik": r["cik"],
                "entity": r["entidade"],
                "form": r["form"],
                "file_date": r["file_date"],
                "sic": r["sic"],
                "url": folder_url(r["url"], r["id"].partition(":")[0]),
                "doc_sha256": r["sha256"],
                "class": r["triagem"],
                "strategies": r["estrategias"],
                "hypothetical_sentences": r["frases_hipoteticas"],
                "cells": dict(sorted(cells.items())),
            }
        )
        sentences += [
            {
                "id": public_id,
                "entity": r["entidade"],
                "form": r["form"],
                "file_date": r["file_date"],
                "class": r["triagem"],
                "polarity": polarity(f["frase"]),
                "sentence": f["frase"],
            }
            for f in r["frases"]
            if f["alvo"] == RELEASE_CELL
        ]
    return sorted(index, key=lambda x: x["id"]), sorted(sentences, key=lambda x: x["id"])


def render(objs: list[dict]) -> str:
    """Serialize objects as JSON Lines with sorted keys.

    Parameters
    ----------
    objs : list of dict
        Objects to write.

    Returns
    -------
    str
        One line per object, newline-terminated.
    """
    return "".join(json.dumps(o, ensure_ascii=False, sort_keys=True) + "\n" for o in objs)


def build_meta(source_sha: str, index: list[dict]) -> dict:
    """Describe the derivation.

    Parameters
    ----------
    source_sha : str
        SHA-256 of the sealed screening file.
    index : list of dict
        The index rows.

    Returns
    -------
    dict
        Metadata with the source hash, the counts and the meaning of each field.
    """
    return {
        "source": SEALED_PATH,
        "source_sha256": source_sha,
        "source_shipped": False,
        "reason": "verbatim sentences from public filings can name private individuals",
        "generator": "tools/extract_screening_index.py",
        "filings": len(index),
        "kept_sentences": sum(sum(r["cells"].values()) for r in index),
        "by_class": dict(sorted(Counter(r["class"] for r in index).items())),
        "document_names": "not published: the id keeps the accession and an opaque stand-in of the "
        "file name; the url points to the folder of the filing (docs/adr/0007)",
        "release_cell": RELEASE_CELL,
        "release_sentence_fields": {
            "id": "public filing id, as in the index",
            "entity": "registrant name as shown by the archive",
            "form": "form type of the filing",
            "file_date": "filing date (ISO 8601)",
            "class": "lexical class given by the screening, unchanged",
            "polarity": "negated or not_negated, by the lexical rule below; it annotates the "
            "sentence and does not change the class",
            "sentence": "the sentence as filed",
        },
        "polarity_rule": NEGATION.pattern,
        "fields": FIELDS,
    }


def main(argv: list[str]) -> int:
    """Run the derivation, or compare it with the shipped files.

    Parameters
    ----------
    argv : list of str
        Command-line arguments.

    Returns
    -------
    int
        0 on success (or when ``--check`` finds the shipped files identical), 1 otherwise.
    """
    ap = argparse.ArgumentParser(description="Derive the sentence-free screening index.")
    ap.add_argument("--triage", type=Path, required=True)
    ap.add_argument("--root", type=Path, default=ROOT)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)

    leaves = {
        e["path"]: e for e in read_json(a.root / "docs/evidence/sealed-leaves.json")["leaves"]
    }
    source_sha = sha256_file(a.triage)
    if source_sha != leaves[SEALED_PATH]["sha256"]:
        print(f"FAIL  the file given is not the sealed screening file ({source_sha[:12]}...)")
        return 1
    index, sentences = derive(read_jsonl(a.triage))
    outputs = {
        "data/derived/screening-index.jsonl": render(index),
        "data/derived/release-cell-sentences.jsonl": render(sentences),
        "data/derived/screening-index.meta.json": json.dumps(
            build_meta(source_sha, index), indent=1, ensure_ascii=False
        )
        + "\n",
    }
    failed = 0
    for rel, text in outputs.items():
        target = a.root / rel
        if a.check:
            same = target.is_file() and target.read_text(encoding="utf-8") == text
            failed += not same
            print(("OK    " if same else "FAIL  ") + f"{rel} identical to the derivation")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            print(f"wrote {rel}")
    return failed


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
