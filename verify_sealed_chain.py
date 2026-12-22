# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Verify the sealed hash chain of the study from the files this package ships.

Purpose
-------
The study sealed its inputs, code, results, figures and tables in a hash chain (a Merkle tree per
stage, the stages folded into a ROOT, the ROOT linked to the previous chain head). The sealed run
is shipped as ``runs/<run>/manifest.json``; ``scripts/provenance_chain.py`` is the original
hashing code, with the comments rewritten (``docs/adr/0007``). Not every sealed file can be
published as it is: a withheld file is listed with its sealed hash in
``docs/evidence/sealed-leaves.json``, and a redacted file is shipped as a public copy. Each leaf has
one of three statuses:

- ``shipped``: the file is in the package byte for byte and hashes to its leaf;
- ``redacted``: the package ships a public copy (``docs/evidence/redaction-register.json``). The
  sealed hash is affirmed by the manifest; the hash of the public copy is verified here;
- ``withheld``: the file is not in the package; its sealed hash is affirmed by the manifest.

This checker does four things:

1. the register and the manifest list exactly the same leaves, with the same sealed hash and size;
2. every shipped file hashes to its leaf, every redacted copy hashes to its public hash, and a
   withheld file, if present, hashes to its leaf too;
3. every stage hash is recomputed from the leaves of the manifest, so a redacted or withheld file
   takes part with its sealed hash and nothing else;
4. the stage hashes fold to the ROOT, and the ROOT links to the chain head, both as sealed.

What is verified and what is only affirmed is counted and printed: a withheld leaf, and the sealed
hash of a redacted one, are affirmed by the manifest, not verified here.

Inputs
------
- ``runs/*/manifest.json``, ``docs/evidence/sealed-leaves.json`` and the shipped files

Outputs
-------
- a report on standard output; exit code = number of problems
- ``--write``: writes ``output/chain-verification.json``

Usage
-----
``python verify_sealed_chain.py [--write]``

Status
------
Written on 2026-12-22, after the sealed run. The sealed run is never rebuilt or re-sealed;
the manifest shipped here has only its informational platform strings generalised.

Author
------
Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

from __future__ import annotations

import json
import sys

from common import ROOT, read_json, sha256_file

sys.path.insert(0, str(ROOT / "scripts"))
import provenance_chain as pc  # noqa: E402

REGISTER = ROOT / "docs" / "evidence" / "sealed-leaves.json"
REPORT = ROOT / "output" / "chain-verification.json"


def manifest_path():
    """Locate the single sealed run manifest.

    Returns
    -------
    Path
        The ``manifest.json`` under ``runs/``.
    """
    found = sorted((ROOT / "runs").glob("*/manifest.json"))
    if len(found) != 1:
        raise SystemExit(f"expected one sealed run, found {len(found)}")
    return found[0]


def verify() -> tuple[list[str], dict]:
    """Run the four checks.

    Returns
    -------
    tuple
        The list of problems (empty when the chain holds) and the report.
    """
    problems: list[str] = []
    manifest = read_json(manifest_path())
    prov = manifest["provenance"]
    register = read_json(REGISTER)["leaves"]

    sealed = {
        (lf["path"], lf["sha256"], lf["size"]) for st in prov["stages"] for lf in st["leaves"]
    }
    listed = {(e["path"], e["sha256"], e["size"]) for e in register}
    for item in sorted(sealed ^ listed):
        problems.append(f"register and manifest disagree on {item[0]}")

    recomputed = affirmed = absent_shipped = public_copies = 0
    for e in register:
        path = ROOT / e["path"]
        if e["status"] == "redacted":
            if not path.is_file():
                problems.append(f"redacted copy missing: {e['path']}")
            elif sha256_file(path) != e.get("public_sha256"):
                problems.append(f"redacted copy differs from its public hash: {e['path']}")
            else:
                public_copies += 1
        elif e["status"] == "shipped":
            if not path.is_file():
                problems.append(f"shipped file missing: {e['path']}")
                absent_shipped += 1
            elif sha256_file(path) != e["sha256"]:
                problems.append(f"shipped file differs from its sealed hash: {e['path']}")
            else:
                recomputed += 1
        elif path.is_file():
            if sha256_file(path) != e["sha256"]:
                problems.append(
                    f"withheld file present but differs from its sealed hash: {e['path']}"
                )
            else:
                recomputed += 1
        else:
            affirmed += 1

    stage_hashes, stage_report = [], {}
    for st in prov["stages"]:
        pairs = [(lf["path"], lf["sha256"]) for lf in st["leaves"]]
        # a "file" stage is the hash of its one file; a "tree" stage, the Merkle root of its leaves
        h = bytes.fromhex(pairs[0][1]) if st["kind"] == "file" else pc.tree_hash(pairs)
        stage_hashes.append(h)
        if h.hex() != st["hash"]:
            problems.append(f"stage {st['name']}: hash recomputed from the leaves differs")
        stage_report[st["name"]] = {"leaves": len(pairs), "hash": h.hex()}
    root = pc.fold(stage_hashes)
    head = pc.link_head(prov["prev_chain_head"], root)
    if root != prov["root"]:
        problems.append("ROOT recomputed from the stages differs from the sealed ROOT")
    if head != prov["chain_head"]:
        problems.append("chain_head recomputed from the ROOT differs from the sealed one")
    if [s["name"] for s in prov["stages"]] != prov["stage_order"]:
        problems.append("stage order differs from the declared order")

    report = {
        "run_id": manifest["run_id"],
        "leaves": len(register),
        "leaves_recomputed_from_files": recomputed,
        "leaves_redacted_public_copy_verified": public_copies,
        "leaves_affirmed_by_manifest_only": affirmed,
        "stages": stage_report,
        "root": root,
        "prev_chain_head": prov["prev_chain_head"],
        "chain_head": head,
    }
    return problems, report


def main(argv: list[str]) -> int:
    """Print the verdict and optionally write the report.

    Parameters
    ----------
    argv : list of str
        ``--write`` writes ``output/chain-verification.json``.

    Returns
    -------
    int
        Number of problems.
    """
    problems, report = verify()
    for p in problems:
        print("FAIL ", p)
    if "--write" in argv:
        REPORT.write_text(json.dumps(report, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        print(f"wrote {REPORT.relative_to(ROOT)}")
    if problems:
        print(f"chain NOT verified: {len(problems)} problem(s)")
    else:
        print(
            f"chain verified: {report['leaves_recomputed_from_files']} of {report['leaves']} "
            f"leaves recomputed from files, {report['leaves_redacted_public_copy_verified']} "
            f"redacted (public copy verified, sealed hash affirmed), "
            f"{report['leaves_affirmed_by_manifest_only']} affirmed "
            f"by the manifest only (withheld); {len(report['stages'])} stages -> ROOT "
            f"{report['root'][:12]}... -> chain_head {report['chain_head'][:12]}..."
        )
    return len(problems)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
