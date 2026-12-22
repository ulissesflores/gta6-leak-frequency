# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The redacted public copies: the rules, the books, the joins and the negative controls.

Purpose
-------
Pins what ``docs/adr/0007`` decides: no public data file holds an archive file name, every
redacted copy hashes to the register, the register and the leaves agree, the union of the rounds
is still the union script run on the redacted lists, and the code of the one redacted script is the
sealed code.

Inputs
------
- the shipped tree; synthetic records for the rules

Outputs
-------
- none (assertions)

Usage
-----
``python -m pytest -q tests/test_redaction.py``

Status
------
Written on 2026-12-22, after the sealed run. Runs offline and needs no withheld file.

Author
------
Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

import json
import subprocess
import sys
from collections import Counter

import pytest

from common import ROOT, read_json, read_jsonl
from tools import public_ids as pid
from tools import redact_public_copies as red

BOOKS = read_json(ROOT / red.REGISTER)
LEAVES = {e["path"]: e for e in read_json(ROOT / red.LEAVES)["leaves"]}
ACC = "0000000003-24-000003"


def test_the_register_covers_exactly_the_redacted_leaves_and_the_manifest():
    """The register covers exactly the redacted leaves and the manifest."""
    paths = {e["path"] for e in BOOKS["files"]}
    redacted = {p for p, e in LEAVES.items() if e["status"] == "redacted"}
    assert paths - redacted == {p for p in paths if p.startswith("runs/")}
    assert redacted <= paths and len(redacted) == 12
    assert {r for e in BOOKS["files"] for r in e["rules"]} == {"R1", "R2", "R3", "R4", "R5", "R6"}


def test_every_public_copy_hashes_to_the_register_and_nothing_names_a_file():
    """Every public copy hashes to the register and nothing names a file."""
    assert red.verify_public(ROOT) == []


def test_the_counts_of_the_register_are_the_counts_of_the_data():
    """The counts of the register are the counts of the data."""
    by = {e["path"].rsplit("/", 1)[-1]: e for e in BOOKS["files"]}
    assert by["candidatos-edgar-uniao.jsonl"]["occurrences"] == {
        "R1:arquivo_edgar": 2141,
        "R1:id": 2141,
    }
    assert by["candidatos-edgar-v3-resumo-corrigido.json"]["occurrences"] == {"R1:documentos": 1116}
    assert by["recall-local-v2.json"]["occurrences"] == {"R1:id": 24, "R2:url": 24, "R3:frase": 24}
    assert len(read_jsonl(ROOT / "data/frozen/candidatos-edgar-uniao.jsonl")) == 2141


def test_the_same_function_gives_the_same_public_id_in_every_file():
    """The same function gives the same public id in every file (joins hold)."""
    union = {r["id"] for r in read_jsonl(ROOT / "data/frozen/candidatos-edgar-uniao.jsonl")}
    index = {r["id"] for r in read_jsonl(ROOT / "data/derived/screening-index.jsonl")}
    assert union == index and len(union) == 2141
    rounds = set()
    for name in ("v1b", "v2", "v3"):
        rounds |= {r["id"] for r in read_jsonl(ROOT / f"data/frozen/candidatos-edgar-{name}.jsonl")}
    assert rounds == union
    summary = read_json(ROOT / "data/frozen/candidatos-edgar-v3-resumo-corrigido.json")
    docs = {d for cell in summary["por_celula"] for d in cell["documentos"]}
    assert docs <= union


def test_the_union_is_still_the_union_script_run_on_the_redacted_rounds():
    """The union is still the union script run on the redacted rounds, byte for byte."""
    folder = ROOT / "output" / "replication"  # the script prints its target relative to the root
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "union-from-test.jsonl"
    lists = [str(ROOT / f"data/frozen/candidatos-edgar-{r}.jsonl") for r in ("v1b", "v2", "v3")]
    try:
        p = subprocess.run(
            [sys.executable, "-B", "scripts/uniao_candidatos.py", *lists, "--destino", str(target)],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        assert p.returncode == 0, p.stderr[-300:]
        assert target.read_text() == (ROOT / "data/frozen/candidatos-edgar-uniao.jsonl").read_text()
    finally:
        target.unlink(missing_ok=True)


def test_the_public_copy_of_the_script_has_the_sealed_code():
    """The public copy of the script has the sealed code (fingerprint recorded in the register)."""
    entry = next(e for e in BOOKS["files"] if e["path"] == red.SCRIPT)
    source = (ROOT / red.SCRIPT).read_text(encoding="utf-8")
    assert red.ast_fingerprint(source) == entry["code_fingerprint_sha256"]


def test_the_fingerprint_ignores_comments_docstrings_and_example_numbers_but_not_code():
    """The fingerprint ignores comments, docstrings and example numbers but not code."""
    base = 'def f(x):\n    """Doc."""\n    # note\n    return x == "10.5281/zenodo.0000000"\n'
    same = 'def f(x):\n    """Other words."""\n    return x == "10.5281/zenodo.0000001"  # c\n'
    other = 'def f(x):\n    """Doc."""\n    return x != "10.5281/zenodo.0000000"\n'
    renamed = 'def g(x):\n    return x == "10.5281/zenodo.0000000"\n'
    assert red.ast_fingerprint(base) == red.ast_fingerprint(same)
    assert red.ast_fingerprint(base) != red.ast_fingerprint(other)
    assert red.ast_fingerprint(base) != red.ast_fingerprint(renamed)
    assert red.ast_fingerprint('X = "other text"\n') != red.ast_fingerprint('X = "another text"\n')


def test_the_rules_on_a_synthetic_candidate_row_and_a_summary_and_a_finding():
    """The rules on a synthetic candidate row, a summary and a finding (R1 R2 R3)."""
    name = "john-roe-executive-agmt.txt"
    row = {"adsh": ACC, "arquivo_edgar": name, "id": f"{ACC}:{name}", "cik": "1"}
    counts = Counter()
    out = red.redact_node(row, counts, False)
    assert out == {
        "adsh": ACC,
        "arquivo_edgar": pid.opaque_name(name),
        "id": f"{ACC}:{pid.opaque_name(name)}",
        "cik": "1",
    }
    assert counts == {"R1:arquivo_edgar": 1, "R1:id": 1}
    finding = {
        "id": f"{ACC}:{name}",
        "url": f"https://www.sec.gov/Archives/edgar/data/12/{ACC.replace('-', '')}/{name}",
        "frases": [{"frase": "Hackers accessed our code.", "celula": "c"}],
    }
    out = red.redact_node(finding, Counter(), True)
    assert out["url"].endswith(f"/{ACC.replace('-', '')}/") and name not in json.dumps(out)
    assert "frase" not in out["frases"][0]
    assert out["frases"][0] == {"celula": "c"}  # no sentence, no hash, no length of it
    summary = red.redact_node({"documentos": [f"{ACC}:{name}"]}, Counter(), False)
    assert summary == {"documentos": [f"{ACC}:{pid.opaque_name(name)}"]}


def test_serialization_that_cannot_be_reproduced_is_refused():
    """A serialization that cannot be reproduced byte for byte is refused."""
    with pytest.raises(ValueError, match="no known serialization"):
        red.detect_serializer('{"a":  1}\n', "json")  # two spaces after the colon
    rows, (name, dump) = red.detect_serializer('{"a": 1, "b": "é"}\n', "jsonl")
    assert rows == [{"a": 1, "b": "é"}] and dump([{"a": 2}]) == '{"a": 2}\n' and "jsonl" in name


def test_the_manifest_is_generalised_and_the_chain_does_not_notice():
    """The manifest is generalised and the chain does not notice (R5)."""
    path = next((ROOT / "runs").glob("*/manifest.json"))
    manifest = read_json(path)
    assert manifest["contexto_informativo"] == red.GENERALISED
    text = path.read_text(encoding="utf-8")
    assert red.generalise_manifest(text) == text  # idempotent
    with pytest.raises(ValueError):
        red.generalise_manifest(text.replace("\n  ", "\n    ", 1))


def test_negative_control_a_copy_that_drifts_from_the_register_is_caught(tree_copy):
    """Negative control a copy that drifts from the register is caught."""
    victim = tree_copy / "data/frozen/recall-local-v2.json"
    victim.write_text(victim.read_text().replace("ADOBE", "ADOBX", 1))
    problems = red.verify_public(tree_copy)
    assert any(
        "redacted copy differs from the register: data/frozen/recall-local-v2.json" in p
        for p in problems
    )


def test_negative_control_a_raw_name_put_back_is_caught(tree_copy):
    """Negative control a raw file name put back is caught, whatever the register says."""
    victim = tree_copy / "data/derived/screening-index.jsonl"
    text = victim.read_text()
    first = json.loads(text.splitlines()[0])
    first["id"] = first["id"].split(":")[0] + ":richard-roe-employmentag.htm"
    victim.write_text(json.dumps(first) + "\n" + "\n".join(text.splitlines()[1:]) + "\n")
    found = red.raw_names_in(tree_copy)
    assert found and not any("richard-roe" in p for p in found)  # reported, never echoed


def test_negative_control_a_changed_script_body_is_caught(tree_copy):
    """Negative control a changed script body is caught by the fingerprint."""
    victim = tree_copy / red.SCRIPT
    victim.write_text(victim.read_text().replace("assert n == len(sums) == 4", "assert n >= 0"))
    problems = red.verify_public(tree_copy)
    assert any(
        "the code of scripts/provenance_chain.py differs from the sealed code" in p
        for p in problems
    )
