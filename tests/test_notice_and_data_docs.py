# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""NOTICE delimits the quoted third-party phrases; ``data/README.md`` tells how to read the index.

Usage
-----
``python -m pytest tests/test_notice_and_data_docs.py`` from the repository root,
or ``python run_all.py`` for the full run.

Status
------
Written on 2026-12-22; runs offline.

Author: Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

import json

import pytest

from common import ROOT

READMES = ("README.md", "README.pt-BR.md", "README.es.md", "README.it.md", "README.he.md")


def anchors():
    """Return the quoted third-party phrases of the instrument audit, as (phrase, source) pairs."""
    audit = json.loads((ROOT / "data/audit/instrument-audit.json").read_text(encoding="utf-8"))
    return [(a["phrase"], i["id"]) for i in audit["instruments"] for a in i["anchors"]]


def test_notice_lists_every_quoted_phrase_outside_the_licence_with_its_source():
    """NOTICE says the audit phrases are outside the licence and lists each with its address."""
    notice = (ROOT / "NOTICE").read_text(encoding="utf-8")
    pairs = anchors()
    assert len(pairs) == 15
    assert "OUTSIDE the licence of this package" in notice
    for phrase, _ in pairs:
        assert f'"{phrase}"' in notice, phrase
    audit = json.loads((ROOT / "data/audit/instrument-audit.json").read_text(encoding="utf-8"))
    for instrument in audit["instruments"]:
        for source in instrument["sources"]:
            assert source["url"] in notice, source["url"]


def test_notice_lists_the_release_sentence_and_the_probe_phrases_with_their_sources():
    """Every third-party quotation outside the audit file is in NOTICE with its source."""
    notice = (ROOT / "NOTICE").read_text(encoding="utf-8")
    sentences = {
        json.loads(x)["sentence"]
        for x in (ROOT / "data/derived/release-cell-sentences.jsonl").read_text().splitlines()
    }
    assert sentences == {"We have never released our source code from escrow."}
    probes = json.loads((ROOT / "data/audit/probes.json").read_text(encoding="utf-8"))
    present = probes["prerelease_recall_probe"]["probe_control_present"]
    assert len(present) == 4
    for text in sentences | set(present):
        assert f'"{text}"' in notice, text
    assert "0001628280-22-028716" in notice and "CIK=0001543916" in notice
    assert "20 quotations" in notice


def test_reuse_toml_puts_the_time_stamp_replies_outside_both_licences():
    """The RFC 3161 replies embed the Free TSA certificates; REUSE.toml annotates them so."""
    reuse = (ROOT / "REUSE.toml").read_text(encoding="utf-8")
    assert '"timestamps/*.tsr"' in reuse and "LicenseRef-Third-Party-Certificate" in reuse
    notice = (ROOT / "NOTICE").read_text(encoding="utf-8")
    assert "timestamps/*.tsr" in notice and "All four files are" in notice


def test_each_quoted_phrase_is_short_enough_to_be_a_quotation():
    """No quoted phrase is longer than 25 words (the limit NOTICE states)."""
    assert max(len(phrase.split()) for phrase, _ in anchors()) <= 25


def test_the_zenodo_record_and_notice_explain_the_single_licence_field():
    """The deposit holds one licence in its field and says where the other one is."""
    zen = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    assert zen["license"] == "CC-BY-4.0"
    assert "Apache-2.0" in zen["notes"] and "one identifier" in zen["notes"]
    assert "outside both licences" in zen["notes"]


def test_data_readme_says_the_class_is_lexical_and_the_13_occurrences_are_negative():
    """``data/README.md`` calls the class lexical and says the 13 sentences are all negative."""
    text = (ROOT / "data/README.md").read_text(encoding="utf-8")
    assert "lexical" in text and "not a finding about an incident" in text
    assert "13 sentences" in text and "all negative" in text
    rows = [
        json.loads(line)
        for line in (ROOT / "data/derived/release-cell-sentences.jsonl").read_text().splitlines()
    ]
    assert len(rows) == 13 and {r["polarity"] for r in rows} == {"negated"}
    index = [
        json.loads(line)
        for line in (ROOT / "data/derived/screening-index.jsonl").read_text().splitlines()
    ]
    cell = [r for r in index if "released our source code" in r["cells"]]
    assert len(cell) == 13 and {r["class"] for r in cell} == {"OCORRIDO"}


@pytest.mark.parametrize("name", READMES)
def test_every_readme_links_the_data_dictionary_and_the_timestamps(name):
    """Each README links ``data/README.md`` and ``timestamps/README.md``."""
    text = (ROOT / name).read_text(encoding="utf-8")
    assert "(data/README.md)" in text, name
    assert "(timestamps/README.md)" in text or "(timestamps/)" in text, name


def test_notice_does_not_claim_the_issue_forms_for_apache_and_names_the_certificate_exception():
    """NOTICE excepts the CC-BY issue forms from the Apache-2.0 YAML and names FreeTSA."""
    notice = (ROOT / "NOTICE").read_text(encoding="utf-8")
    assert "every .yml file except the three issue forms" in notice
    assert "every .py, .sh, .ipynb and .yml file" not in notice
    for form in ("config.yml", "bug_report.yml", "result_mismatch.yml"):
        assert form in notice
        text = (ROOT / ".github/ISSUE_TEMPLATE" / form).read_text(encoding="utf-8")
        assert "SPDX-" + "License-Identifier: CC-BY-4.0" in text  # split: not a tag of this file
    assert "Free TSA" in notice and "declare no licence" in notice
    assert "LicenseRef-Third-Party-Certificate" in (ROOT / "REUSE.toml").read_text(encoding="utf-8")
    assert (ROOT / "LICENSES/LicenseRef-Third-Party-Certificate.txt").is_file()


def test_the_covenant_copyright_is_only_on_the_code_of_conduct_files():
    """Ehmke's copyright is on the Code of Conduct files only."""
    toml = (ROOT / "REUSE.toml").read_text(encoding="utf-8")
    block = next(b for b in toml.split("[[annotations]]") if "2014 Coraline Ada Ehmke" in b)
    assert "CODE_OF_CONDUCT" in block
    assert "CONTRIBUTING" not in block and "PULL_REQUEST_TEMPLATE" not in block
    assert "docs/community/**" not in block


def test_every_contributing_file_and_form_refuses_leaked_material():
    """The five CONTRIBUTING files, the issue forms and the PR template refuse leaked material."""
    contributing = [
        ROOT / "CONTRIBUTING.md",
        *sorted((ROOT / "docs/community").glob("CONTRIBUTING.*.md")),
    ]
    assert len(contributing) == 5
    for path in contributing:
        text = path.read_text(encoding="utf-8")
        assert "torrent" in text.lower() or "טורנט" in text, path
    for path in sorted((ROOT / ".github/ISSUE_TEMPLATE").glob("*_*.yml")):
        text = " ".join(path.read_text(encoding="utf-8").split())
        assert "leaked or stolen material" in text and "obtain leaked material" in text, path
    pr = (ROOT / ".github/PULL_REQUEST_TEMPLATE.md").read_text(encoding="utf-8")
    assert "leaked or stolen material" in pr


def _jsonl(rel):
    """Read a JSON-lines file of the repository."""
    text = (ROOT / rel).read_text(encoding="utf-8")
    return [json.loads(line) for line in text.splitlines()]


def _flat(rel):
    """Read a text file with every run of whitespace turned into one space."""
    return " ".join((ROOT / rel).read_text(encoding="utf-8").split())


def test_notice_counts_the_control_phrases_as_the_probe_file_does():
    """NOTICE says how many control phrases the probe file lists as present and as absent."""
    probe = json.loads((ROOT / "data/audit/probes.json").read_text(encoding="utf-8"))
    probe = probe["prerelease_recall_probe"]
    words = {3: "three", 4: "four"}
    present, absent = len(probe["probe_control_present"]), len(probe["probe_control_absent"])
    text = _flat("NOTICE")
    assert f"are the {words[present]} control phrases listed in data/audit/probes.json" in text
    assert f"the {words[absent]} phrases of the same file listed as absent" in text


def test_findings_place_the_polarity_in_the_sentences_file_not_in_the_index():
    """The negation flag lives in release-cell-sentences.jsonl; the index has no such field."""
    index = _jsonl("data/derived/screening-index.jsonl")
    sentences = _jsonl("data/derived/release-cell-sentences.jsonl")
    assert not any("polarity" in row for row in index)
    assert sum(row.get("polarity") == "negated" for row in sentences) == 13
    text = _flat("docs/findings.md")
    assert (
        "the file `data/derived/release-cell-sentences.jsonl` marks them `polarity: negated`"
        in text
    )
    assert "the screening index marks" not in text


def test_documents_and_filings_are_told_apart_in_every_readme():
    """2141 documents are 1935 filings and the queue of 1122 is 982: the five READMEs say so."""
    index = _jsonl("data/derived/screening-index.jsonl")
    queue = [row for row in index if row["class"] in ("OCORRIDO", "DUVIDOSO")]
    filings = {row["id"].split(":")[0] for row in index}
    queue_filings = {row["id"].split(":")[0] for row in queue}
    assert (len(index), len(filings), len(queue), len(queue_filings)) == (2141, 1935, 1122, 982)
    for name in READMES:
        text = (ROOT / name).read_text(encoding="utf-8")
        assert "1935" in text and "982" in text, name
