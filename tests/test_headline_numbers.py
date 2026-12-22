# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""One assertion per headline number, written out by hand and read from the recomputation.

The values on the right are the ones the article prints. The recomputation in
``recompute_results.py`` derives the ``recomputed`` ones from frozen data; the ``transcribed`` ones
(the instrument audit, the control harness, the VCDB count, the recall probe and the litigation
proxy) are read from the frozen records in ``data/audit/`` and are marked as such.

Usage
-----
``python -m pytest tests/test_headline_numbers.py`` from the repository root,
or ``python run_all.py`` for the full run.

Status
------
Written after the sealed run (2026-12-22); runs offline and needs no withheld file.

Author: Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

import pytest

import recompute_results as rr


@pytest.fixture(scope="module")
def r():
    """Recompute every count once for the module."""
    return rr.compute()


# --- transcribed: the instrument audit and the control harness ---------------------------------
def test_six_of_six_instruments_are_disqualified(r):
    """Six of six instruments are disqualified."""
    h = r["harness_and_probes"]
    assert (h["instruments_disqualified"], h["instruments_audited"]) == (6, 6)
    assert h["criteria"] == 8


def test_ten_of_ten_controls_of_the_harness_pass(r):
    """Ten of ten controls of the harness pass."""
    h = r["harness_and_probes"]
    assert (h["controls_passed"], h["controls"]) == (10, 10)


def test_the_one_decisive_control_expects_exit_two():
    """The one decisive control expects exit two."""
    audit = rr.read_json(rr.AUDIT / "instrument-audit.json")
    decisive = [c for c in audit["harness"]["controls"] if c["kind"] == "decisive"]
    assert [(c["n"], c["expected_exit"]) for c in decisive] == [(5, 2)]


def test_the_leave_one_out_changes_only_for_k7_and_only_euRepoc(r):
    """The leave one out changes only for k7 and only euRepoc."""
    for reading in r["leave_one_out"].values():
        assert {k: v for k, v in reading.items() if v} == {"K7": ["EuRepoC"]}


def test_715_prerelease_queries_do_not_match_the_one_known_case(r):
    """715 prerelease queries do not match the one known case."""
    h = r["harness_and_probes"]
    assert (h["prerelease_cells"], h["prerelease_cells_matching"]) == (715, 0)
    assert r["referent"]["found_in_first_two_rounds"] == 0
    assert r["referent"]["candidates_in_first_two_rounds"] == 1084


# --- recomputed: the search and the screening ---------------------------------------------------
def test_2141_screened_1122_in_the_queue_271_organizations(r):
    """2141 screened 1122 in the queue 271 organizations."""
    s = r["screening"]
    assert (s["filings"], s["queue_filings"], s["organizations_in_queue"]) == (2141, 1122, 271)
    assert s["organizations_in_union"] == 332
    assert s["by_class"] == {"DUVIDOSO": 403, "HIPOTETICO": 1019, "OCORRIDO": 719}
    assert s["same_ids_as_union_list"] is True


def test_the_positive_control_is_found_in_the_union_and_in_the_screening(r):
    """The positive control is found in the union and in the screening."""
    ref = r["referent"]
    assert ref["enumerated_in_union"] == 1
    assert ref["present_in_screening"] == 1
    assert ref["class_in_screening"] == "OCORRIDO"
    assert ref["occurrences_by_round"] == {"v1b": 0, "v2": 0, "v3": 1}


def test_63_queue_filings_match_a_query_about_source_code(r):
    """63 queue filings match a query about source code."""
    s = r["source_code_object"]
    assert (s["filings"], s["companies"], s["sentences"]) == (63, 7, 66)
    assert s["queue_filings"] == 1122


def test_round_v2_386_cells_one_of_105_against_seven_of_281(r):
    """Round v2 386 cells one of 105 against seven of 281."""
    c = r["release_contrast"]["v2"]
    assert (c["cells"], c["release_cells"], c["release_cells_yielding"]) == (386, 105, 1)
    assert (c["other_cells"], c["other_cells_yielding"]) == (281, 7)
    assert c["fisher_p"] == pytest.approx(0.689, abs=0.0005)
    assert c["yielding_release_cells"] == ['"released our source code"']


def test_round_v3_thirteen_of_75_against_26_of_200(r):
    """Round v3 thirteen of 75 against 26 of 200."""
    c = r["release_contrast"]["v3"]
    assert (c["release_cells_yielding"], c["release_cells"]) == (13, 75)
    assert (c["other_cells_yielding"], c["other_cells"]) == (26, 200)
    assert c["fisher_p"] == pytest.approx(0.437, abs=0.0005)


def test_the_release_cells_of_the_queue(r):
    """The release cells of the queue."""
    q = r["queue_release_cells"]
    assert (q["cells"], q["sentences"], q["filings"]) == (15, 312, 264)
    assert q["cells_by_round"] == {"none": 1, "v2": 1, "v3": 13}
    assert r["screening"]["kept_sentences"] == 1385


def test_thirteen_identical_sentences_from_one_organization(r):
    """Thirteen identical sentences from one organization."""
    e = r["escrow_sentences"]
    assert (e["sentences"], e["distinct_texts"], e["entities"]) == (13, 1, 1)
    assert e["text"] == "We have never released our source code from escrow."


def test_the_access_side(r):
    """The access side."""
    a = r["access_side"]
    assert a["occurrences_total"] == 827
    assert a["occurrences_by_class"]["HIPOTETICO"] == 773
    assert (a["queue_occurrences"], a["queue_filings"], a["queue_companies"]) == (54, 43, 6)
    assert a["largest_cell_occurrences"] == 24


def test_the_search_rounds(r):
    """The search rounds."""
    rounds = r["rounds"]
    assert [rounds[k]["space_enumerated"] for k in ("v1b", "v2", "v3")] == [17, 386, 275]
    assert [rounds[k]["zero_yield"] for k in ("v1b", "v2", "v3")] == [11, 378, 236]
    assert [rounds[k]["distinct_candidates"] for k in ("v1b", "v2", "v3")] == [280, 829, 1059]
    assert [rounds[k]["organizations"] for k in ("v1b", "v2", "v3")] == [13, 84, 268]
    assert rounds["v3"]["raw_total"] == 26710
    assert r["union"]["distinct_candidates"] == 2141
    assert r["union"]["equals_union_of_round_lists"] is True


def test_the_coverage_of_the_archive_is_continuous_over_25_years(r):
    """The coverage of the archive is continuous over 25 years."""
    c = r["coverage"]
    assert (c["first_year"], c["last_year"], c["years"], c["empty_years"]) == (2001, 2025, 25, 0)
    assert (c["min_year"], c["min_count"], c["max_count"]) == (2009, 3233, 8899)
    assert (c["capped_years"], c["cap_value"]) == ([2021], 10000)


def test_the_screened_class_is_packaged_software(r):
    """The screened class is packaged software."""
    s = r["screening"]
    assert (s["sic_7372_filings"], s["sic_7372_in_queue"]) == (2139, 1122)
    assert s["sic_other_filings"] == {"3572": 1, "7373": 1}


# --- transcribed: VCDB, litigation proxy -------------------------------------------------------
def test_vcdb_10047_incidents_and_20_with_source_code(r):
    """Vcdb 10047 incidents and 20 with source code."""
    v = r["vcdb"]
    assert (v["incidents"], v["by_year_sum"], v["source_code_incidents"]) == (10047, 10047, 20)
    assert (v["source_code_distinct_years"], v["source_code_in_window"]) == (9, 19)
    assert v["source_code_years_in_window"] == 8
    assert (v["years_with_incident"], v["empty_years_in_span"]) == (33, 23)
    assert v["empty_years_in_window"] == 0
    assert (v["secrets_incidents"], v["personal_incidents"]) == (300, 4042)
    assert (v["count_2013"], v["count_2022"], v["count_2023"], v["count_2024"]) == (
        1939,
        6,
        749,
        10,
    )


def test_the_litigation_proxy_is_consistent_with_the_screening(r):
    """The litigation proxy is consistent with the screening."""
    lit = r["litigation"]
    assert (lit["sentences"], lit["with_litigation"], lit["rate_pct"]) == (1385, 270, 19.5)
    assert lit["total_equals_index"] is True
    assert lit["transcribed_cells_equal_index"] is True
    assert (lit["group_misappropriat_pct"], lit["group_other_pct"]) == (65, 3)
    assert (lit["highest_yield_cell_pct"], lit["top_rate_cell_pct"]) == (67, 86)
