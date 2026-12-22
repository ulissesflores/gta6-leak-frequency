# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Single entry point: verify the hash chain, re-derive what can be, test and check the seal.

Purpose
-------
Runs, in order:

1. ``verify_sealed_chain.py`` -- the sealed run: every shipped file hashes to its leaf and every
   redacted copy to its public hash; every stage hash, the ROOT and the chain head are recomputed
   from the leaves;
1b. ``tools/redact_public_copies.py`` -- the books of the redacted copies: each copy hashes to the
   register, register and leaves agree, and no public data field holds an archive file name (with
   ``--originals DIR`` the copies are also re-derived from the sealed originals);
2. the union of the three search rounds, rebuilt by ``scripts/uniao_candidatos.py`` (the sealed
   script, unchanged) from the three round lists, in a folder that is not sealed; the result must
   equal the frozen union byte for byte;
3. the screening index, re-derived by ``tools/extract_screening_index.py --check`` -- this step
   needs the withheld screening file and is reported as SKIPPED when it is absent;
4. ``recompute_results.py`` -- every count recomputed from frozen data, compared with
   ``output/recomputed-results.json``;
5. ``verify_paper_numbers.py`` -- every number the article prints against its source;
6. ``pytest``;
7. ``make_provenance.py --verify`` -- the seal of this package (last, so that nothing the earlier
   steps write can be missed).

A step that cannot run because an input is withheld is SKIPPED, never PASSED, and the summary
counts it. Evidence that was frozen and cannot be re-run offline is not run here at all; see
``REPRODUCIBILITY.md`` ("What cannot be re-run").

Inputs
------
- the repository tree; optionally ``--triage PATH`` (the withheld screening file, for step 3) and
  ``--originals DIR`` (the sealed originals, for step 1b)

Outputs
-------
- ``output/replication/`` (the rebuilt union; ignored by git, never sealed)
- a summary on standard output; exit code = number of failed steps

Usage
-----
``python run_all.py [--triage PATH] [--originals DIR]``

Status
------
Written on 2026-12-22, after the sealed run. A replication, not a second analysis.

Author
------
Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

from __future__ import annotations

import filecmp
import os
import re
import subprocess
import sys

from common import ROOT

REPLICA = ROOT / "output" / "replication"
FROZEN = ROOT / "data" / "frozen"
ROUND_LISTS = ("v1b", "v2", "v3")


# A separator is one or two backslashes (a Windows path, or its escaped form in a printed
# exception) or a slash; a name may hold a space or an apostrophe inside it, never at its end.
_SEP = r"(?:\\{1,2}|/)"
_NAME = r"(?:[\w.@+~$-]|'(?=\w)|[ ](?=[\w.@+~$-]))+"
_LAST = r"(?:[\w.@+~$-]|'(?=\w))+"
ABSOLUTE_PATH = re.compile(
    r"(?<![\w.:/\\>-])"
    rf"(?:[A-Za-z]:{_SEP}|\\{{2,4}}|/)"
    rf"(?:{_NAME}{_SEP})+(?:{_LAST})?"
)


def scrub(text: str) -> str:
    """Replace every absolute path in a status line by a placeholder.

    A status line is what a reader pastes into a bug report, and an absolute path names the
    machine and the user; the repository root becomes ``<repo>`` and any other path ``<path>``.
    Windows paths (also with doubled backslashes), network paths and names with an apostrophe
    are covered.

    Parameters
    ----------
    text : str
        A line printed by a checker.

    Returns
    -------
    str
        The same line without absolute paths.
    """
    root = str(ROOT)
    text = text.replace(root, "<repo>").replace(root.replace("\\", "\\\\"), "<repo>")
    return ABSOLUTE_PATH.sub("<path>", text)


def run(args: list[str]) -> subprocess.CompletedProcess:
    """Run one of the package's scripts with this interpreter, from the repository root.

    Parameters
    ----------
    args : list of str
        Arguments after the interpreter.

    Returns
    -------
    subprocess.CompletedProcess
        Finished process with text output.
    """
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    return subprocess.run(
        [sys.executable, *args], cwd=ROOT, capture_output=True, text=True, env=env
    )


def step(args: list[str]) -> tuple[str, str]:
    """Run a checker and report its last line.

    Parameters
    ----------
    args : list of str
        Arguments after the interpreter.

    Returns
    -------
    tuple of str
        ``PASS`` or ``FAIL``, and the last line of the output.
    """
    p = run(args)
    last = (p.stdout.strip().splitlines() or p.stderr.strip().splitlines() or [""])[-1]
    return ("PASS" if p.returncode == 0 else "FAIL"), scrub(last)


def replicate_union() -> tuple[str, str]:
    """Rebuild the union of the rounds and compare it with the frozen one.

    Returns
    -------
    tuple of str
        Status and message.
    """
    REPLICA.mkdir(parents=True, exist_ok=True)
    target = REPLICA / "candidatos-edgar-uniao.jsonl"
    lists = [str(FROZEN / f"candidatos-edgar-{r}.jsonl") for r in ROUND_LISTS]
    p = run(["scripts/uniao_candidatos.py", *lists, "--destino", str(target)])
    if p.returncode != 0:
        return "FAIL", (p.stderr.strip().splitlines() or ["union script failed"])[-1]
    same = filecmp.cmp(target, FROZEN / "candidatos-edgar-uniao.jsonl", shallow=False)
    if same:
        return "PASS", "union of the three rounds identical, byte for byte, to the frozen union"
    return "FAIL", "the rebuilt union differs from data/frozen/candidatos-edgar-uniao.jsonl"


def screening_index(triage: str | None) -> tuple[str, str]:
    """Re-derive the screening index when the withheld screening file is available.

    Parameters
    ----------
    triage : str or None
        Path of the withheld screening file, or ``None``.

    Returns
    -------
    tuple of str
        ``PASS``, ``FAIL`` or ``SKIPPED``, and a message.
    """
    if not triage:
        return "SKIPPED", "needs the withheld screening file (pass --triage PATH)"
    return step(["tools/extract_screening_index.py", "--triage", triage, "--check"])


def main(argv: list[str]) -> int:
    """Run every step and print a summary.

    Parameters
    ----------
    argv : list of str
        ``--triage PATH`` supplies the withheld screening file; ``--originals DIR`` the sealed
        originals of the redacted copies.

    Returns
    -------
    int
        Number of failed steps.
    """
    triage = argv[argv.index("--triage") + 1] if "--triage" in argv else None
    originals = (
        ["--originals", argv[argv.index("--originals") + 1]] if "--originals" in argv else []
    )
    steps = [
        ("hash chain", lambda: step(["verify_sealed_chain.py"])),
        ("redacted copies", lambda: step(["tools/redact_public_copies.py", *originals])),
        ("union of the rounds", replicate_union),
        ("screening index", lambda: screening_index(triage)),
        ("recomputed results", lambda: step(["recompute_results.py"])),
        ("paper numbers", lambda: step(["verify_paper_numbers.py"])),
        ("tests", lambda: step(["-m", "pytest", "-q", "-p", "no:cacheprovider"])),
    ]
    failed = skipped = 0
    for name, fn in steps:
        status, msg = fn()
        failed += status == "FAIL"
        skipped += status == "SKIPPED"
        print(f"[{status:7}] {name}: {scrub(msg)}", flush=True)
    status, msg = step(["make_provenance.py", "--verify"])
    failed += status == "FAIL"
    note = f", {skipped} skipped (input withheld)" if skipped else ""
    print(f"ALL STEPS PASSED{note}" if not failed else f"{failed} step(s) failed{note}", flush=True)
    print(msg)
    return failed


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
