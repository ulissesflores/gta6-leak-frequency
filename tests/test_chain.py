# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The hash chain: it verifies, and any change to a shipped byte or a register entry breaks it.

Usage
-----
``python -m pytest tests/test_chain.py`` from the repository root,
or ``python run_all.py`` for the full run.

Status
------
Written after the sealed run (2026-12-22); runs offline and needs no withheld file.

Author: Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

import json
import subprocess
import sys

import pytest

import verify_sealed_chain as vsc
from common import ROOT, read_json

ROOT_HASH = "fd466cb46d2721f96c452a8feb7ca9d4925ae1b45c1feea75b3b18e79f42ee0b"
CHAIN_HEAD = "32b77f551752ce47e022d1adbfb9cc2a1a463fa40df8dd68a6f637d6f6d134e2"
PREV_HEAD = "e507909b47f65399d86193c08a816d9099abe7c61cf2c141e059a6879a5103d0"


@pytest.fixture
def broken_tree(tree_copy, monkeypatch):
    """Point the checker at a scratch copy of the tree."""
    monkeypatch.setattr(vsc, "ROOT", tree_copy)
    monkeypatch.setattr(vsc, "REGISTER", tree_copy / "docs/evidence/sealed-leaves.json")
    return tree_copy


def test_the_chain_verifies_and_reproduces_the_sealed_root_and_head():
    """The chain verifies and reproduces the sealed root and head."""
    problems, report = vsc.verify()
    assert problems == []
    assert report["root"] == ROOT_HASH
    assert report["chain_head"] == CHAIN_HEAD
    assert report["prev_chain_head"] == PREV_HEAD
    assert list(report["stages"]) == [
        "environment", "code", "config", "prereg", "data", "results", "figures", "tables", "paper",
    ]  # fmt: skip


def test_the_committed_report_equals_the_recomputed_one():
    """The committed report equals the recomputed one."""
    _, report = vsc.verify()
    assert read_json(ROOT / "output" / "chain-verification.json") == json.loads(json.dumps(report))


def test_the_stage_hashes_printed_in_the_article_appear_in_the_report():
    """The stage hashes printed in the article appear in the report."""
    stages = vsc.verify()[1]["stages"]
    assert stages["results"]["hash"].startswith("c8bc1105f7c176a6")
    assert stages["data"]["hash"].startswith("cadfce4ea9375097")


def test_every_leaf_is_counted_once_as_recomputed_redacted_or_affirmed():
    """Every leaf is counted once as recomputed, redacted or affirmed."""
    report = vsc.verify()[1]
    assert report["leaves"] == 66
    assert report["leaves_recomputed_from_files"] == 22
    assert report["leaves_redacted_public_copy_verified"] == 12
    assert report["leaves_affirmed_by_manifest_only"] == 32
    assert 22 + 12 + 32 == report["leaves"]


def test_negative_control_one_flipped_byte_of_the_frozen_data_breaks_the_chain(broken_tree):
    """Negative control one flipped byte of the frozen data breaks the chain."""
    victim = broken_tree / "data/frozen/edgar-cobertura-anual.json"  # a shipped leaf
    raw = bytearray(victim.read_bytes())
    raw[100] ^= 0x01
    victim.write_bytes(bytes(raw))
    problems, _ = vsc.verify()
    assert any("edgar-cobertura-anual.json" in p for p in problems)


def test_negative_control_one_flipped_byte_of_a_redacted_copy_is_caught(broken_tree):
    """Negative control one flipped byte of a redacted copy is caught."""
    victim = broken_tree / "data/frozen/candidatos-edgar-v3.jsonl"
    raw = bytearray(victim.read_bytes())
    raw[100] ^= 0x01
    victim.write_bytes(bytes(raw))
    problems, _ = vsc.verify()
    assert any(
        "redacted copy differs from its public hash: data/frozen/candidatos" in p for p in problems
    )


def test_negative_control_a_missing_redacted_copy_is_caught(broken_tree):
    """Negative control a missing redacted copy is caught."""
    (broken_tree / "data/frozen/recall-local-v2.json").unlink()
    problems, _ = vsc.verify()
    assert any("redacted copy missing: data/frozen/recall-local-v2.json" in p for p in problems)


def test_negative_control_a_redacted_leaf_cannot_change_its_sealed_hash(broken_tree):
    """Negative control a redacted leaf cannot change its sealed hash."""
    path = broken_tree / "docs/evidence/sealed-leaves.json"
    reg = json.loads(path.read_text())
    leaf = next(e for e in reg["leaves"] if e["status"] == "redacted")
    leaf["sha256"] = "0" * 64
    path.write_text(json.dumps(reg))
    problems, _ = vsc.verify()
    assert any("register and manifest disagree" in p for p in problems)


def test_negative_control_a_changed_leaf_hash_in_the_manifest_breaks_the_chain(broken_tree):
    """Negative control a changed leaf hash in the manifest breaks the chain."""
    path = next((broken_tree / "runs").glob("*/manifest.json"))
    manifest = json.loads(path.read_text())
    leaf = manifest["provenance"]["stages"][4]["leaves"][0]
    leaf["sha256"] = "0" * 64
    path.write_text(json.dumps(manifest))
    problems, _ = vsc.verify()
    assert any("stage data" in p for p in problems)
    assert any("ROOT" in p for p in problems)


def test_negative_control_a_withheld_file_with_the_wrong_content_is_caught(broken_tree):
    """Negative control a withheld file with the wrong content is caught."""
    (broken_tree / "scripts").mkdir(exist_ok=True)
    (broken_tree / "scripts/analise.py").write_text("print('not the sealed file')\n")
    problems, _ = vsc.verify()
    assert any("withheld file present but differs" in p for p in problems)


def test_negative_control_a_missing_shipped_file_is_caught(broken_tree):
    """Negative control a missing shipped file is caught."""
    (broken_tree / "env.json").unlink()
    problems, _ = vsc.verify()
    assert any("shipped file missing: env.json" in p for p in problems)


def test_negative_control_register_and_manifest_must_agree(broken_tree):
    """Negative control register and manifest must agree."""
    path = broken_tree / "docs/evidence/sealed-leaves.json"
    reg = json.loads(path.read_text())
    reg["leaves"][0]["size"] += 1
    path.write_text(json.dumps(reg))
    problems, _ = vsc.verify()
    assert any("register and manifest disagree" in p for p in problems)


def test_the_original_hashing_code_passes_its_own_selftest():
    """The original hashing code passes its own selftest."""
    p = subprocess.run(
        [sys.executable, "-B", "scripts/provenance_chain.py", "selftest"],
        cwd=ROOT, capture_output=True, text=True,
    )  # fmt: skip
    assert p.returncode == 0, p.stdout[-400:] + p.stderr[-400:]


def test_withheld_files_are_not_in_the_package_and_each_has_a_reason():
    """Withheld files are not in the package and each has a reason."""
    reg = read_json(ROOT / "docs/evidence/sealed-leaves.json")["leaves"]
    withheld = [e for e in reg if e["status"] == "withheld"]
    assert len(withheld) == 32
    for e in withheld:
        assert e["category"] in {
            "working-material",
            "privacy-persons",
            "not-before-doi",
            "not-needed",
        }
        assert e["reason"]
        assert not (ROOT / e["path"]).exists(), e["path"]
    assert {e["path"] for e in withheld if e["stage"] == "paper"} == {
        "docs/paper/paper-final-en.docx", "docs/paper/paper-final-en.pdf",
        "docs/paper/paper-final.docx", "docs/paper/paper-final.pdf",
    }  # fmt: skip


def test_the_three_statuses_partition_the_register_and_redacted_leaves_have_a_register_entry():
    """The three statuses partition the register and redacted leaves have a register entry."""
    reg = read_json(ROOT / "docs/evidence/sealed-leaves.json")["leaves"]
    assert {e["status"] for e in reg} == {"shipped", "redacted", "withheld"}
    books = {
        e["path"]: e for e in read_json(ROOT / "docs/evidence/redaction-register.json")["files"]
    }
    for e in (x for x in reg if x["status"] == "redacted"):
        assert (e["sha256"], e["public_sha256"]) == (
            books[e["path"]]["sha256_before"],
            books[e["path"]]["sha256_after"],
        )
        assert e["sha256"] != e["public_sha256"]  # a redacted copy is never the sealed file


def test_the_command_the_article_names_runs_from_the_root_and_exits_zero():
    """The command the article names (Appendix B) runs from the root and exits zero."""
    p = subprocess.run(
        [sys.executable, "-B", "scripts/verify_chain.py"], cwd=ROOT, capture_output=True, text=True
    )
    assert p.returncode == 0, p.stdout[-400:] + p.stderr[-400:]
    assert "chain verified" in p.stdout and "9 stages" in p.stdout


def test_the_command_the_article_names_fails_when_the_chain_is_broken(tree_copy):
    """The command the article names fails when the chain is broken."""
    victim = tree_copy / "data/frozen/candidatos-edgar-v3.jsonl"
    victim.write_text(victim.read_text() + "\n")
    p = subprocess.run(
        [sys.executable, "-B", "scripts/verify_chain.py"],
        cwd=tree_copy,
        capture_output=True,
        text=True,
    )
    assert p.returncode != 0 and "chain NOT verified" in p.stdout
