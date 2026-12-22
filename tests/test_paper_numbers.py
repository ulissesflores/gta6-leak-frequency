# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Every number the article prints is an assertion: it holds against its source, or the test fails.

Usage
-----
``python -m pytest tests/test_paper_numbers.py`` from the repository root,
or ``python run_all.py`` for the full run.

Status
------
Written after the sealed run (2026-12-22); runs offline and needs no withheld file.

Author: Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

import copy
import json

import pytest

import verify_paper_numbers as vpn

ENTRIES = vpn.load()


@pytest.mark.parametrize("entry", ENTRIES, ids=[e["id"] for e in ENTRIES])
def test_number_holds_against_its_source(entry):
    """Number holds against its source."""
    assert vpn.check(entry) is None, entry["claim"]


@pytest.mark.parametrize("entry", ENTRIES, ids=[e["id"] for e in ENTRIES])
def test_printed_text_matches_value(entry):
    """Printed text matches value."""
    assert vpn.printed_consistent(entry), entry["claim"]


def test_table_is_well_formed():
    """Table is well formed."""
    assert vpn.structure_problems(ENTRIES) == []


def test_inventory_has_the_three_classes_and_a_floor():
    """Inventory has the three classes and a floor."""
    by_class = {c: sum(e["class"] == c for e in ENTRIES) for c in vpn.CLASSES}
    assert all(n > 0 for n in by_class.values()), by_class
    assert len(ENTRIES) >= 90


def test_every_marker_key_of_the_article_is_covered():
    """Every marker key of the article is covered."""
    keys = {e["sealed_path"] for e in ENTRIES if e.get("sealed_path")}
    assert len(keys) == 36  # the 36 distinct <!-- num:KEY --> markers of the English edition


def test_marker_check_catches_an_uncovered_marker_and_a_changed_number():
    """Marker check catches an uncovered marker and a changed number."""
    text = "x <!-- num:casamentos.triados_na_uniao -->2141 filings, <!-- num:no.such.key -->7 y"
    problems = vpn.paper_problems(ENTRIES, text)
    assert any("no.such.key" in p for p in problems)
    altered = text.replace("2141", "2142")
    assert any("prints '2142'" in p for p in vpn.paper_problems(ENTRIES, altered))


def test_anchor_check_catches_a_missing_sentence():
    """Anchor check catches a missing sentence."""
    probes = [e for e in ENTRIES if e.get("anchor")]
    assert probes
    assert vpn.paper_problems(probes[:1], "an article that does not contain the anchor")


def test_negative_control_one_changed_number_breaks_the_check():
    """Negative control one changed number breaks the check."""
    entry = copy.deepcopy(next(e for e in ENTRIES if e["printed"] == "2141"))
    entry["value"] += 1
    assert vpn.check(entry) is not None
    assert not vpn.printed_consistent(entry)


def test_negative_control_one_changed_source_value_breaks_the_check(tree_copy, monkeypatch):
    """Negative control one changed source value breaks the check."""
    path = tree_copy / "output" / "recomputed-results.json"
    data = json.loads(path.read_text())
    data["screening"]["filings"] += 1
    path.write_text(json.dumps(data))
    entry = next(e for e in ENTRIES if e["source"]["field"] == "screening.filings")
    assert vpn.check(entry) is None
    monkeypatch.setattr(vpn, "ROOT", tree_copy)
    assert vpn.check(entry) is not None
