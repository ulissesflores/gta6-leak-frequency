# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The audit records are well formed, and the screening-index extractor does what it says.

Usage
-----
``python -m pytest tests/test_audit_and_extractor.py`` from the repository root,
or ``python run_all.py`` for the full run.

Status
------
Written after the sealed run (2026-12-22); runs offline and needs no withheld file.

Author: Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

import json
import re

import pytest

from common import ROOT, read_json
from tools import extract_screening_index as esi
from tools import public_ids as pid

AUDIT = read_json(ROOT / "data/audit/instrument-audit.json")
CRITERIA = ["K1", "K2", "K3", "K4", "K5", "K6", "K7", "K7b"]
HEX64 = re.compile(r"[0-9a-f]{64}")


def test_eight_criteria_and_six_instruments():
    """Eight criteria and six instruments."""
    assert [c["id"] for c in AUDIT["criteria"]] == CRITERIA
    assert [i["id"] for i in AUDIT["instruments"]] == [
        "EuRepoC",
        "SEC",
        "IC3",
        "Verizon",
        "VERIS",
        "Advisen",
    ]


@pytest.mark.parametrize("instrument", AUDIT["instruments"], ids=lambda i: i["id"])
def test_each_disqualification_is_anchored_in_a_hashed_source_with_a_phrase(instrument):
    """Each disqualification is anchored in a hashed source with a phrase."""
    assert instrument["verdict"] == "DISQUALIFIED"
    assert instrument["sources"]
    for src in instrument["sources"]:
        assert src["url"].startswith("https://")
        assert HEX64.fullmatch(src["sha256"])
    assert set(instrument["probe_failed_criteria"]) <= set(CRITERIA)
    assert {a["criterion"] for a in instrument["anchors"]} == set(
        instrument["probe_failed_criteria"]
    )
    assert all(len(a["phrase"]) >= 8 for a in instrument["anchors"])


def test_every_instrument_fails_at_least_one_criterion_by_either_reading():
    """Every instrument fails at least one criterion by either reading."""
    for i in AUDIT["instruments"]:
        assert i["probe_failed_criteria"] and i["text_failed_criteria"]


def test_harness_control_numbers_are_consecutive_and_the_real_probe_expects_zero():
    """Harness control numbers are consecutive and the real probe expects zero."""
    controls = AUDIT["harness"]["controls"]
    assert [c["n"] for c in controls] == list(range(1, 11))
    assert next(c for c in controls if c["kind"] == "real-probe")["expected_exit"] == 0
    assert all(c["expected_exit"] in {0, 1, 2} for c in controls)


def test_evidence_logs_carry_only_a_hash_and_no_path():
    """Evidence logs carry only a hash and no path."""
    for f in ("instrument-audit", "vcdb-count", "probes"):
        for log in read_json(ROOT / f"data/audit/{f}.json")["evidence_logs"]:
            assert HEX64.fullmatch(log["sha256"])
            assert "/" not in log["id"]


def test_vcdb_sources_are_identified_by_hash_and_not_shipped():
    """Vcdb sources are identified by hash and not shipped."""
    v = read_json(ROOT / "data/audit/vcdb-count.json")["source"]
    assert HEX64.fullmatch(v["tarball_sha256"]) and HEX64.fullmatch(v["enum_sha256"])
    assert v["tarball_bytes"] == 48996033


# --- the extractor ------------------------------------------------------------------------------
def fake_row(i, cell, cls="OCORRIDO", sentence="A sentence.", name="f.htm"):
    """Build one synthetic screening record (accession ``000000000i-24-000001``)."""
    acc = f"{i:010d}-24-000001"
    return {
        "id": f"{acc}:{name}", "cik": "0000000001", "entidade": "Org Ltd. (CIK 0000000001)",
        "form": "10-K", "file_date": "2024-01-01", "sic": "7372",
        "url": f"https://www.sec.gov/Archives/edgar/data/1/{acc.replace('-', '')}/{name}",
        "sha256": "a" * 64, "triagem": cls, "estrategias": ['"x y"'], "frases_hipoteticas": 2,
        "frases": [{"alvo": cell, "frase": sentence, "marcadores": [], "triagem": cls}],
    }  # fmt: skip


def public_id(i, name="f.htm"):
    """Return the public id the extractor must give to the synthetic record ``i``."""
    return f"{i:010d}-24-000001:{pid.opaque_name(name)}"


def test_derive_drops_sentences_and_keeps_counts_per_cell():
    """Derive drops sentences and keeps counts per cell."""
    rows = [fake_row(2, "obtained trade secrets"), fake_row(1, "obtained trade secrets")]
    rows[0]["frases"].append(
        {"alvo": "other cell", "frase": "Another.", "marcadores": [], "triagem": "x"}
    )
    index, sentences = esi.derive(rows)
    assert [r["id"] for r in index] == sorted([public_id(1), public_id(2)])  # sorted by public id
    assert next(r for r in index if r["id"] == public_id(2))["cells"] == {
        "obtained trade secrets": 1,
        "other cell": 1,
    }
    assert all("frases" not in r and "sentence" not in r for r in index)
    assert sentences == []  # the release cell is not among them


def test_derive_copies_only_the_release_cell_sentences():
    """Derive copies only the release cell sentences."""
    rows = [fake_row(1, esi.RELEASE_CELL, sentence="We never did."), fake_row(2, "x")]
    _, sentences = esi.derive(rows)
    assert [s["sentence"] for s in sentences] == ["We never did."]
    assert [s["polarity"] for s in sentences] == ["negated"]
    assert [s["class"] for s in sentences] == ["OCORRIDO"]  # the annotation never reclassifies


def test_polarity_is_a_declared_lexical_rule():
    """Polarity is a declared lexical rule."""
    assert esi.polarity("We have never released our source code from escrow.") == "negated"
    assert esi.polarity("The source code was not released.") == "negated"
    assert esi.polarity("The attackers released our source code.") == "not_negated"


# a person's name inside a contract file name, in a synthetic filing
PERSON_NAMES = ("jane-doe-employmentagreement.htm", "ex101_john-roe-executive-agmt.txt")


@pytest.mark.parametrize("name", PERSON_NAMES)
def test_the_file_name_of_a_contract_never_reaches_the_index_or_the_sentences(name):
    """The file name of a contract never reaches the index or the sentences."""
    rows = [fake_row(1, esi.RELEASE_CELL, sentence="We never did.", name=name)]
    index, sentences = esi.derive(rows)
    text = esi.render(index) + esi.render(sentences)
    stem = name.rsplit(".", 1)[0]
    assert stem not in text and name not in text
    for token in ("employment", "agreement", "agmt", "executive", "jane", "roe", ".htm", ".txt"):
        assert token not in text, token
    assert index[0]["id"] == public_id(1, name)
    assert index[0]["url"] == "https://www.sec.gov/Archives/edgar/data/1/000000000124000001/"
    assert sentences[0]["id"] == index[0]["id"]  # the join key between the two files holds


def test_the_public_id_is_deterministic_and_keeps_the_accession():
    """The public id is deterministic and keeps the accession."""
    a = pid.opaque_id("0000000002-24-000002:sample-a.htm")
    assert a == pid.opaque_id("0000000002-24-000002:sample-a.htm")
    assert a.startswith("0000000002-24-000002:doc-") and pid.OPAQUE.match(a.partition(":")[2])
    assert a != pid.opaque_id("0000000002-24-000002:sample-b.htm")


def test_two_filings_that_would_share_a_public_id_are_refused():
    """Two filings that would share a public id are refused."""
    rows = [fake_row(1, "c"), fake_row(1, "c")]
    with pytest.raises(ValueError, match="share the public id"):
        esi.derive(rows)


@pytest.mark.parametrize(
    "bad",
    ["not-an-id", "0000000002-24-000002:", "xx:file.htm", ":file.htm"],
)
def test_an_identifier_without_accession_or_name_is_refused(bad):
    """An identifier without accession or name is refused."""
    with pytest.raises(ValueError):
        pid.opaque_id(bad)


def test_the_folder_address_must_belong_to_the_accession():
    """The folder address must belong to the accession."""
    ok = "https://www.sec.gov/Archives/edgar/data/12/000000000324000003/x-agmt.txt"
    assert pid.folder_url(ok, "0000000003-24-000003") == (
        "https://www.sec.gov/Archives/edgar/data/12/000000000324000003/"
    )
    old = "https://www.sec.gov/Archives/edgar/data/12/0000000003-24-000003.txt"
    assert pid.folder_url(old, "0000000003-24-000003").endswith("/000000000324000003/")
    with pytest.raises(ValueError):
        pid.folder_url(ok, "0000000003-24-000004")
    with pytest.raises(ValueError):
        pid.folder_url("https://example.test/x.htm", "0000000003-24-000003")


def test_the_contract_detector_flags_raw_names_and_spares_opaque_ones():
    """The contract detector flags raw names and spares opaque ones (positive control)."""
    for raw in ("jane-doe-employmentag.htm", "roe-agmt.txt", "ex102-mary-roe-executive.htm"):
        assert pid.looks_like_document_name(raw), raw
        assert pid.looks_like_document_name(f"0000000003-24-000003:{raw}"), raw
    assert pid.looks_like_document_name("0000000003-24-000003:sample-a.htm")
    assert not pid.looks_like_document_name("0000000003-24-000003:doc-0123456789")
    assert not pid.looks_like_document_name(
        "https://www.sec.gov/Archives/edgar/data/12/000000000324000003/"
    )


def test_render_is_stable_and_one_line_per_object():
    """Render is stable and one line per object."""
    text = esi.render([{"b": 1, "a": 2}, {"a": 3}])
    assert text == '{"a": 2, "b": 1}\n{"a": 3}\n'


def test_meta_counts_filings_sentences_and_classes():
    """Meta counts filings sentences and classes."""
    index, _ = esi.derive([fake_row(1, "c"), fake_row(2, "c", cls="HIPOTETICO")])
    meta = esi.build_meta("f" * 64, index)
    assert (meta["filings"], meta["kept_sentences"]) == (2, 2)
    assert meta["by_class"] == {"HIPOTETICO": 1, "OCORRIDO": 1}
    assert meta["source_shipped"] is False
    assert "doc-" in meta["fields"]["id"] and "folder" in meta["fields"]["url"]
    assert "LEXICAL" in meta["fields"]["class"]
    assert set(meta["release_sentence_fields"]) >= {"polarity", "class", "sentence"}


def test_main_refuses_a_file_that_is_not_the_sealed_screening_file(tmp_path, capsys):
    """Main refuses a file that is not the sealed screening file."""
    other = tmp_path / "triage.jsonl"
    other.write_text(json.dumps(fake_row(1, "c")) + "\n")
    assert esi.main(["--triage", str(other)]) == 1
    assert "not the sealed screening file" in capsys.readouterr().out


def test_main_check_detects_a_changed_shipped_index(tree_copy, tmp_path, monkeypatch):
    # a stand-in "sealed" file: patch the register so its hash is the stand-in's hash
    """Main check detects a changed shipped index."""
    rows = [fake_row(1, "c", name="richard-roe-employmentag.htm")]
    stand_in = tmp_path / "triage.jsonl"
    stand_in.write_text("".join(json.dumps(r) + "\n" for r in rows))
    reg_path = tree_copy / "docs/evidence/sealed-leaves.json"
    reg = json.loads(reg_path.read_text())
    next(e for e in reg["leaves"] if e["path"] == esi.SEALED_PATH)["sha256"] = esi.sha256_file(
        stand_in
    )
    reg_path.write_text(json.dumps(reg))
    assert (
        esi.main(["--triage", str(stand_in), "--root", str(tree_copy)]) == 0
    )  # writes the derivation
    assert esi.main(["--triage", str(stand_in), "--root", str(tree_copy), "--check"]) == 0
    index = tree_copy / "data/derived/screening-index.jsonl"
    assert "richard-roe" not in index.read_text() and "employment" not in index.read_text()
    index.write_text(index.read_text().replace("7372", "7373"))
    assert esi.main(["--triage", str(stand_in), "--root", str(tree_copy), "--check"]) == 1
