# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Derive the public copies of the sealed files that cannot be published byte for byte.

Purpose
-------
Some sealed files carry the file names of public filings (which can name a person), literal
sentences of companies, or comments of the working copy. A sealed file is never edited in place:
it is withheld or, here, published as a *redacted copy* made by a fixed, versioned rule. This tool
holds the rules and keeps the books:

1. ``--originals DIR`` reads the sealed originals (they must hash to the sealed leaves), applies
   the rules, and either compares the result with the shipped copies (default) or writes them
   (``--write``), together with ``docs/evidence/redaction-register.json`` (file, rule, number of
   occurrences, SHA-256 before and after);
2. with no ``--originals`` it verifies what a third party can verify: each shipped copy hashes to
   the register, and no public data field holds a raw archive file name.

The rules (``docs/adr/0007``): ``R1`` the file name of a filing becomes ``doc-`` plus ten hex
digits of its SHA-256 (``tools/public_ids.py``); ``R2`` an address of a document becomes the
address of the folder of the filing; ``R3`` a literal sentence of a company is dropped (neither the
sentence nor a hash or a length of it is published; the cell and the counts stay); ``R4`` the
comments, docstrings and example literals of a script are rewritten while its code stays the same
(compared by a normalised syntax tree); ``R5`` the platform and interpreter strings of the run
manifest are generalised (the manifest is the roof of the chain, never a leaf).

Inputs
------
- ``--originals DIR``: the private folder holding the sealed files at their sealed paths

Outputs
-------
- with ``--write``: the redacted copies, ``docs/evidence/redaction-register.json`` and the
  ``public_sha256`` of each redacted leaf in ``docs/evidence/sealed-leaves.json``
- a report on standard output; exit code = number of problems

Usage
-----
``python tools/redact_public_copies.py [--originals DIR [--write]] [--root PATH]``

Status
------
Written on 2026-12-22, after the sealed run. Third parties verify the aggregates and the hashes of
the copies; they cannot rebuild the correspondence between a public id and a file name without the
originals or the public archive.

Author
------
Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common import ROOT, read_json, sha256_file  # noqa: E402
from tools.public_ids import (  # noqa: E402
    ACCESSION,
    ARCHIVE,
    FOLDER,
    OPAQUE,
    folder_url,
    looks_like_document_name,
    opaque_id,
    opaque_name,
)

REGISTER = "docs/evidence/redaction-register.json"
LEAVES = "docs/evidence/sealed-leaves.json"
FROZEN = "data/frozen/"
CANDIDATES = (
    "candidatos-edgar.jsonl",
    "candidatos-edgar-v1b.jsonl",
    "candidatos-edgar-v2.jsonl",
    "candidatos-edgar-v3.jsonl",
    "candidatos-edgar-uniao.jsonl",
)
SUMMARIES = (
    "candidatos-edgar-v2-resumo.json",
    "candidatos-edgar-v2-resumo-corrigido.json",
    "candidatos-edgar-v3-resumo.json",
    "candidatos-edgar-v3-resumo-corrigido.json",
)
RECALL = "recall-local-v2.json"
SCRIPT = "scripts/provenance_chain.py"
REPLACED = "scripts/verify_chain.py"
GENERALISED = {"platform": "macOS", "python": "Python 3"}
REASON_PERSONS = (
    "The file name of an exhibit of a public filing can be the name of a person (an individual "
    "contract); the name is replaced by an opaque stand-in and the address by the folder of the "
    "filing, so that no public copy names anyone. Accessions, counts and joins are unchanged."
)
REASON_SENTENCES = (
    "Literal sentences of company filings about access to source code are dropped, with no hash "
    "and no length of them; cells, counts and the result of the recall check are unchanged. The "
    "file names and addresses follow R1 and R2."
)
REASON_SCRIPT = (
    "Comments, docstrings and example literals of the working copy are rewritten for publication, "
    "and the code is the same (equal normalised syntax tree)."
)
REASON_REPLACED = (
    "The sealed script of this name needs every sealed file on disk and is withheld. The file at "
    "this path is a public replacement that delegates to verify_sealed_chain.py; it is not the "
    "sealed script, and the sealed hash of the leaf is affirmed by the manifest."
)
REASON_MANIFEST = (
    "The manifest is the roof of the chain and never a leaf: its platform and interpreter strings "
    "are generalised and its ROOT and chain head are untouched."
)


# --- serialization ------------------------------------------------------------------------------
def jsonl_variants(rows: list[dict]):
    """Yield the plausible serializations of a JSON Lines file, with their names."""
    for sort_keys in (True, False):
        for ascii_ in (False, True):
            yield (
                f"jsonl sort_keys={sort_keys} ensure_ascii={ascii_}",
                "".join(
                    json.dumps(r, ensure_ascii=ascii_, sort_keys=sort_keys) + "\n" for r in rows
                ),
            )


def json_variants(obj):
    """Yield the plausible serializations of a JSON file, with their names."""
    for indent in (2, 1, None):
        for sort_keys in (False, True):
            for ascii_ in (False, True):
                text = json.dumps(obj, indent=indent, ensure_ascii=ascii_, sort_keys=sort_keys)
                for nl in ("\n", ""):
                    yield (
                        f"json indent={indent} sort_keys={sort_keys} ascii={ascii_} nl={bool(nl)}",
                        text + nl,
                    )


def detect_serializer(text: str, kind: str):
    """Find the serialization that reproduces ``text`` byte for byte after a parse.

    Parameters
    ----------
    text : str
        The original file.
    kind : str
        ``jsonl`` or ``json``.

    Returns
    -------
    tuple
        The parsed content and a function that serializes new content the same way.

    Raises
    ------
    ValueError
        If no known serialization reproduces the original, so a copy could not be proven faithful.
    """
    if kind == "jsonl":
        rows = [json.loads(x) for x in text.splitlines() if x.strip()]
        for name, out in jsonl_variants(rows):
            if out == text:
                return rows, (name, lambda new, n=name: dict(jsonl_variants(new))[n])
    else:
        obj = json.loads(text)
        for name, out in json_variants(obj):
            if out == text:
                return obj, (name, lambda new, n=name: dict(json_variants(new))[n])
    raise ValueError("no known serialization reproduces the original byte for byte")


# --- the rules on data --------------------------------------------------------------------------
def accession_of(record: dict) -> str:
    """Return the accession number of a candidate or finding record, from its original fields."""
    acc = str(record.get("adsh") or str(record.get("id", "")).partition(":")[0])
    if not ACCESSION.match(acc):
        raise ValueError(f"record without an accession number (fields: {sorted(record)[:8]})")
    return acc


def redact_node(node, counts: Counter, sentences: bool, acc: str | None = None):
    """Apply R1 to R3 to a parsed JSON value, keeping key order.

    Parameters
    ----------
    node : object
        Parsed JSON value.
    counts : Counter
        Incremented per rule and field.
    sentences : bool
        Whether R3 applies (``recall-local-v2.json``).
    acc : str or None
        Accession number of the record being walked, from its original fields.

    Returns
    -------
    object
        The redacted value.
    """
    if isinstance(node, list):
        return [redact_node(x, counts, sentences, acc) for x in node]
    if not isinstance(node, dict):
        return node
    if "id" in node and isinstance(node["id"], str) and ACCESSION.match(node["id"][:20]):
        acc = accession_of(node)
    out = {}
    for key, value in node.items():
        if key == "id" and isinstance(value, str) and ":" in value:
            out[key] = opaque_id(value)
            counts["R1:id"] += 1
        elif key == "arquivo_edgar":
            out[key] = opaque_name(value)
            counts["R1:arquivo_edgar"] += 1
        elif key == "documentos" and isinstance(value, list):
            out[key] = [opaque_id(v) for v in value]
            counts["R1:documentos"] += len(value)
        elif key == "url" and isinstance(value, str) and value.startswith(ARCHIVE):
            out[key] = folder_url(value, acc or "")
            counts["R2:url"] += 1
        elif key == "frase" and sentences:
            counts["R3:frase"] += 1  # dropped: no hash and no length of the sentence either
        else:
            out[key] = redact_node(value, counts, sentences, acc)
    return out


def redact_text(rel: str, text: str) -> tuple[str, Counter, str, int]:
    """Redact one sealed data file.

    Parameters
    ----------
    rel : str
        Path of the file in the package.
    text : str
        The sealed original.

    Returns
    -------
    tuple
        The public text, the counts per rule and field, the serialization name and the row count.
    """
    name = rel.rsplit("/", 1)[-1]
    counts: Counter = Counter()
    if name in CANDIDATES:
        rows, (serial, dump) = detect_serializer(text, "jsonl")
        new = [redact_node(r, counts, False) for r in rows]
        if len({r["id"] for r in new}) != len({r["id"] for r in rows}):
            raise ValueError(f"{rel}: public ids collide")
        if name == "candidatos-edgar-uniao.jsonl":
            new.sort(
                key=lambda r: (r["file_date"], r["id"])
            )  # the order of scripts/uniao_candidatos.py
        return dump(new), counts, serial, len(new)
    obj, (serial, dump) = detect_serializer(text, "json")
    new = redact_node(obj, counts, name == RECALL)
    return dump(new), counts, serial, len(counts)


# --- the rule on the script ---------------------------------------------------------------------
def _canon(node):
    """Canonical form of a syntax node: class, non-empty fields; Zenodo example numbers masked."""
    if isinstance(node, ast.AST):
        fields = [
            (f, _canon(v))
            for f, v in ast.iter_fields(node)
            if v not in (None, []) and f not in {"type_params", "kind", "is_lazy"}
        ]
        return (type(node).__name__, tuple(fields))
    if isinstance(node, list):
        return tuple(_canon(x) for x in node)
    if isinstance(node, str):
        return re.sub(r"zenodo\.\d+", "zenodo.#", node)
    return repr(node)


def ast_fingerprint(source: str) -> str:
    """Hash the code of a script, without comments, docstrings or example DOI numbers.

    Parameters
    ----------
    source : str
        Python source.

    Returns
    -------
    str
        SHA-256 of the canonical syntax tree: identical for two scripts that differ only in
        comments, docstrings and the digits of a ``zenodo.<digits>`` example literal.
    """
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
            body = node.body
            if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
                if isinstance(body[0].value.value, str):
                    node.body = body[1:] or [ast.Pass()]
    return hashlib.sha256(repr(_canon(tree)).encode()).hexdigest()


def generalise_manifest(text: str) -> str:
    """Apply R5 to the text of a run manifest, keeping its indentation and key order.

    Parameters
    ----------
    text : str
        The sealed manifest, indented by two spaces.

    Returns
    -------
    str
        The manifest with ``contexto_informativo`` generalised.

    Raises
    ------
    ValueError
        If re-serializing the manifest unchanged does not reproduce it byte for byte.
    """
    obj = json.loads(text)
    tail = "\n" if text.endswith("\n") else ""
    if json.dumps(obj, indent=2, ensure_ascii=False) + tail != text:
        raise ValueError("the manifest is not serialized the way this tool writes it")
    obj["contexto_informativo"] = dict(GENERALISED)
    return json.dumps(obj, indent=2, ensure_ascii=False) + tail


# --- books --------------------------------------------------------------------------------------
def targets(root: Path) -> list[str]:
    """List the paths whose public copy is redacted, in register order."""
    run = sorted((root / "runs").glob("*/manifest.json"))
    paths = [f"{FROZEN}{n}" for n in (*CANDIDATES, *SUMMARIES, RECALL)] + [SCRIPT, REPLACED]
    return paths + [p.relative_to(root).as_posix() for p in run]


def build(originals: Path, root: Path) -> tuple[dict[str, str], dict]:
    """Make the public copies and the register from the sealed originals.

    Parameters
    ----------
    originals : Path
        Private folder with the sealed files at their sealed paths.
    root : Path
        Root of the package.

    Returns
    -------
    tuple
        The public text of each data file and the register (the script is hand-written, so only
        its entry is computed).
    """
    leaves = {e["path"]: e for e in read_json(root / LEAVES)["leaves"]}
    texts: dict[str, str] = {}
    entries = []
    for rel in targets(root):
        is_manifest = rel.startswith("runs/")
        src = originals / rel
        before = sha256_file(src)
        if not is_manifest and before != leaves[rel]["sha256"]:
            raise SystemExit(f"{rel}: the original is not the sealed file")
        entry = {"path": rel, "sha256_before": before, "size_before": src.stat().st_size}
        if rel == SCRIPT:
            public = root / rel
            entry |= {
                "rules": ["R4"],
                "fields": ["comments", "docstrings", "example literals"],
                "code_fingerprint_sha256": ast_fingerprint(src.read_text(encoding="utf-8")),
                "reason": REASON_SCRIPT,
            }
            texts[rel] = public.read_text(encoding="utf-8")
        elif rel == REPLACED:
            texts[rel] = (root / rel).read_text(encoding="utf-8")
            entry |= {
                "rules": ["R6"],
                "fields": ["whole file"],
                "public_is_replacement": True,
                "reason": REASON_REPLACED,
            }
        elif is_manifest:
            texts[rel] = generalise_manifest(src.read_text(encoding="utf-8"))
            entry |= {
                "rules": ["R5"],
                "fields": ["contexto_informativo"],
                "reason": REASON_MANIFEST,
            }
        else:
            text, counts, serial, rows = redact_text(rel, src.read_text(encoding="utf-8"))
            texts[rel] = text
            rules = sorted({k.split(":")[0] for k in counts})
            entry |= {
                "rules": rules,
                "occurrences": dict(sorted(counts.items())),
                "serialization": serial,
                "reason": REASON_SENTENCES if "R3" in rules else REASON_PERSONS,
            }
        data = texts[rel].encode("utf-8")
        entry |= {"sha256_after": hashlib.sha256(data).hexdigest(), "size_after": len(data)}
        entries.append(entry)
    register = {
        "_about": (
            "Redacted public copies of sealed files. 'sha256_before' is the sealed hash (the "
            "leaf of the run manifest), affirmed here and not verifiable without the original; "
            "'sha256_after' is the hash of the copy this package ships, verified by "
            "verify_sealed_chain.py. The rules R1 to R5 are in tools/redact_public_copies.py "
            "and docs/adr/0007."
        ),
        "rules": {
            "R1": "file name of a filing -> doc- + first 10 hex digits of the SHA-256 of the name",
            "R2": "address of a document -> address of the folder of the filing",
            "R3": "literal company sentence -> dropped (no hash, no length)",
            "R4": "script comments, docstrings and example literals rewritten; same code",
            "R5": "platform and interpreter strings of the manifest generalised",
            "R6": "the sealed script is withheld; a public wrapper takes its path",
        },
        "files": entries,
    }
    return texts, register


def verify_public(root: Path) -> list[str]:
    """Verify what a third party can: copies hash to the register, leaves agree, no raw names.

    Parameters
    ----------
    root : Path
        Root of the package.

    Returns
    -------
    list of str
        The problems found (empty when everything holds).
    """
    problems: list[str] = []
    reg = read_json(root / REGISTER)
    leaves = {e["path"]: e for e in read_json(root / LEAVES)["leaves"]}
    for e in reg["files"]:
        path = root / e["path"]
        if not path.is_file():
            problems.append(f"redacted copy missing: {e['path']}")
            continue
        if sha256_file(path) != e["sha256_after"]:
            problems.append(f"redacted copy differs from the register: {e['path']}")
        if e["path"] in leaves:
            leaf = leaves[e["path"]]
            if leaf.get("status") != "redacted":
                problems.append(f"leaf not marked redacted: {e['path']}")
            elif (leaf["sha256"], leaf.get("public_sha256")) != (
                e["sha256_before"],
                e["sha256_after"],
            ):
                problems.append(f"leaf and register disagree: {e['path']}")
        if e["rules"] == ["R4"]:
            have = ast_fingerprint(path.read_text(encoding="utf-8"))
            if have != e["code_fingerprint_sha256"]:
                problems.append(f"the code of {e['path']} differs from the sealed code")
    registered = {e["path"] for e in reg["files"]}
    for p, leaf in leaves.items():
        if leaf["status"] == "redacted" and p not in registered:
            problems.append(f"redacted leaf without a register entry: {p}")
    problems += raw_names_in(root)
    return problems


def raw_names_in(root: Path) -> list[str]:
    """List the public data fields that still hold a raw archive file name."""
    bad: list[str] = []
    for path in sorted((root / "data").rglob("*")):
        if path.suffix not in {".json", ".jsonl"} or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        docs = (
            [json.loads(x) for x in text.splitlines() if x.strip()]
            if path.suffix == ".jsonl"
            else [json.loads(text)]
        )
        for doc in docs:
            bad += [
                f"{path.relative_to(root)}: a raw archive file name of {len(v)} characters"
                for v in raw_name_values(doc)
            ]
    return bad[:20]


def raw_name_values(node, key: str = ""):
    """Yield the values of identifier-like fields that are not opaque, in a parsed document."""
    if isinstance(node, dict):
        for k, v in node.items():
            yield from raw_name_values(v, k)
    elif isinstance(node, list):
        for v in node:
            yield from raw_name_values(v, key)
    elif isinstance(node, str):
        accession_id = ":" in node and ACCESSION.match(node.partition(":")[0])
        if (
            key in {"id", "documentos"}
            and accession_id
            and not OPAQUE.match(node.partition(":")[2])
        ):
            yield node
        elif key == "arquivo_edgar" and not OPAQUE.match(node):
            yield node
        elif node.startswith(ARCHIVE) and not FOLDER.match(node):
            yield node
        elif key in {"id", "arquivo_edgar", "documentos"} and looks_like_document_name(node):
            yield node


def main(argv: list[str]) -> int:
    """Run the derivation or the public verification.

    Parameters
    ----------
    argv : list of str
        Command-line arguments.

    Returns
    -------
    int
        Number of problems.
    """
    ap = argparse.ArgumentParser(description="Redacted public copies of the sealed files.")
    ap.add_argument("--originals", type=Path)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--root", type=Path, default=ROOT)
    a = ap.parse_args(argv)
    root = a.root
    if not a.originals:
        problems = verify_public(root)
        for p in problems:
            print("FAIL ", p)
        print(
            f"redaction verified: {len(read_json(root / REGISTER)['files'])} copies"
            if not problems
            else f"{len(problems)} problem(s)"
        )
        return len(problems)
    texts, register = build(a.originals, root)
    problems = 0
    for rel, text in texts.items():
        target = root / rel
        same = target.is_file() and target.read_text(encoding="utf-8") == text
        if a.write and not same:
            target.write_text(text, encoding="utf-8")
            print(f"wrote {rel}")
        elif not same:
            print(f"FAIL  {rel} differs from the derivation")
            problems += 1
        else:
            print(f"OK    {rel} identical to the derivation")
    if a.write:
        (root / REGISTER).write_text(
            json.dumps(register, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        leaves = read_json(root / LEAVES)
        by = {e["path"]: e for e in register["files"]}
        for leaf in leaves["leaves"]:
            if leaf["path"] in by:
                leaf["status"] = "redacted"
                leaf["public_sha256"] = by[leaf["path"]]["sha256_after"]
                leaf["public_size"] = by[leaf["path"]]["size_after"]
                leaf["redaction"] = "+".join(by[leaf["path"]]["rules"])
                leaf.pop("category", None)
                leaf.pop("reason", None)
        (root / LEAVES).write_text(
            json.dumps(leaves, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    elif (root / REGISTER).is_file():
        shipped = read_json(root / REGISTER)
        problems += shipped != register
        print("OK    register identical" if shipped == register else "FAIL  register differs")
    return problems


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
