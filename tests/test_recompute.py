# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The recomputation is deterministic, equals the committed file and reacts to a changed input.

Usage
-----
``python -m pytest tests/test_recompute.py`` from the repository root,
or ``python run_all.py`` for the full run.

Status
------
Written after the sealed run (2026-12-22); runs offline and needs no withheld file.

Author: Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

import json
import shutil
import subprocess
import sys
from math import comb

import pytest

import recompute_results as rr
from common import ROOT


def test_two_runs_give_the_same_text():
    """Two runs give the same text."""
    assert rr.render(rr.compute()) == rr.render(rr.compute())


def test_the_committed_file_equals_the_recomputation():
    """The committed file equals the recomputation."""
    assert (ROOT / "output/recomputed-results.json").read_text() == rr.render(rr.compute())


def test_the_command_line_check_exits_zero():
    """The command line check exits zero."""
    p = subprocess.run(
        [sys.executable, "-B", "recompute_results.py"], cwd=ROOT, capture_output=True, text=True
    )
    assert p.returncode == 0, p.stdout[-300:]


def test_fisher_matches_the_classic_tea_tasting_table():
    # Fisher (1935): 3 of 4 correct against 1 of 4 gives a two-sided p of 34/70.
    """Fisher matches the classic tea tasting table."""
    assert rr.fisher_two_sided(3, 1, 1, 3) == pytest.approx(34 / 70)


def test_fisher_p_is_one_for_a_balanced_table_and_small_for_a_lopsided_one():
    """Fisher p is one for a balanced table and small for a lopsided one."""
    assert rr.fisher_two_sided(5, 5, 5, 5) == pytest.approx(1.0)
    assert rr.fisher_two_sided(10, 0, 0, 10) == pytest.approx(2 / comb(20, 10))


def test_fisher_is_symmetric_under_swapping_rows_and_columns():
    """Fisher is symmetric under swapping rows and columns."""
    base = rr.fisher_two_sided(1, 104, 7, 274)
    assert rr.fisher_two_sided(7, 274, 1, 104) == pytest.approx(base)
    assert rr.fisher_two_sided(1, 7, 104, 274) == pytest.approx(base)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ('"released our source code"', True),
        ("leaked our source code", True),
        ("misreleased code", False),
        ("obtained confidential information", False),
    ],
)
def test_release_verb_is_a_whole_word_match(text, expected):
    """Release verb is a whole word match."""
    assert rr.has_release_verb(text) is expected


def test_negative_control_deleting_a_candidate_changes_the_results(tree_copy, monkeypatch):
    """Negative control deleting a candidate changes the results."""
    victim = tree_copy / "data/derived/screening-index.jsonl"
    lines = victim.read_text().splitlines(keepends=True)
    victim.write_text("".join(lines[1:]))
    monkeypatch.setattr(rr, "DERIVED", tree_copy / "data/derived")
    assert rr.compute()["screening"]["filings"] == 2140
    assert rr.compute()["screening"]["same_ids_as_union_list"] is False


def test_negative_control_a_changed_cell_count_changes_the_contrast(tree_copy, monkeypatch):
    """Negative control a changed cell count changes the contrast."""
    path = tree_copy / "data/frozen/candidatos-edgar-v2-resumo-corrigido.json"
    data = json.loads(path.read_text())
    silent = next(
        c for c in data["por_celula"] if rr.has_release_verb(c["q"]) and c["dentro_do_recorte"] == 0
    )
    silent["dentro_do_recorte"] = 5
    path.write_text(json.dumps(data))
    monkeypatch.setattr(rr, "FROZEN", tree_copy / "data/frozen")
    assert rr.release_contrast("v2")["release_cells_yielding"] == 2


def test_the_union_script_rebuilds_the_frozen_union_byte_for_byte(tmp_path):
    """The union script rebuilds the frozen union byte for byte."""
    import filecmp

    lists = [str(ROOT / f"data/frozen/candidatos-edgar-{r}.jsonl") for r in ("v1b", "v2", "v3")]
    target = ROOT / "output" / "replication" / "test-union.jsonl"
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        p = subprocess.run(
            [sys.executable, "-B", "scripts/uniao_candidatos.py", *lists, "--destino", str(target)],
            cwd=ROOT, capture_output=True, text=True,
        )  # fmt: skip
        assert p.returncode == 0, p.stderr[-300:]
        assert filecmp.cmp(target, ROOT / "data/frozen/candidatos-edgar-uniao.jsonl", shallow=False)
    finally:
        shutil.rmtree(target.parent, ignore_errors=True)
