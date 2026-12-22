# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The workflows follow the supply-chain rules; requirements are hash-pinned; the notebook is sound.

Usage
-----
``python -m pytest tests/test_ci_and_notebook.py`` from the repository root,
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

from common import ROOT

WORKFLOWS = sorted((ROOT / ".github" / "workflows").glob("*.yml"))
USES = re.compile(r"^\s*-?\s*uses:\s*(\S+)", re.M)


def test_the_four_workflows_exist():
    """The four workflows exist."""
    assert {p.name for p in WORKFLOWS} == {"ci.yml", "codeql.yml", "scorecard.yml"}
    assert (ROOT / ".github" / "dependabot.yml").is_file()


@pytest.mark.parametrize("path", WORKFLOWS, ids=lambda p: p.name)
def test_every_action_is_pinned_to_a_full_commit_sha(path):
    """Every action is pinned to a full commit sha."""
    refs = USES.findall(path.read_text())
    assert refs
    for ref in refs:
        assert re.fullmatch(r"[\w./-]+@[0-9a-f]{40}", ref), ref


@pytest.mark.parametrize("path", WORKFLOWS, ids=lambda p: p.name)
def test_token_is_read_only_at_the_top_and_credentials_are_not_persisted(path):
    """Token is read only at the top and credentials are not persisted."""
    text = path.read_text()
    assert re.search(r"^permissions:\s*(\{\}|read-all|\n  contents: read)", text, re.M)
    assert "pull_request_target" not in text
    for block in re.findall(r"uses: actions/checkout@\S+\n(?:\s+with:\n(?:\s+\S.*\n)+)?", text):
        assert "persist-credentials: false" in block


def test_ci_installs_only_hash_pinned_requirements():
    """Ci installs only hash pinned requirements."""
    text = (ROOT / ".github/workflows/ci.yml").read_text()
    installs = re.findall(r"pip install (.*)", text)
    assert installs
    assert all("--require-hashes" in i for i in installs)


@pytest.mark.parametrize(
    "name", [".github/requirements/ci.txt", ".github/requirements/lint.txt", "requirements.lock"]
)
def test_every_pin_has_a_hash(name):
    """Every pin has a hash."""
    text = (ROOT / name).read_text()
    pins = re.findall(r"^([A-Za-z0-9_.-]+)==", text, re.M)
    assert pins
    for pin in pins:
        block = re.search(rf"^{re.escape(pin)}==.*?(?=^\S|\Z)", text, re.M | re.S).group(0)
        assert "--hash=sha256:" in block, pin


def test_requirements_were_compiled_from_inside_the_repository():
    """Requirements were compiled from inside the repository."""
    for name in (".github/requirements/ci.txt", "requirements.lock"):
        text = (ROOT / name).read_text()
        assert "uv pip compile" in text
        assert "/Users/" not in text


def test_the_ci_lint_job_covers_every_code_file_written_after_the_seal():
    """The ci lint job covers every code file written after the seal."""
    text = (ROOT / ".github/workflows/ci.yml").read_text()
    line = next(x for x in text.splitlines() if "interrogate" in x and "run:" in x)
    for name in (
        "common.py", "run_all.py", "make_provenance.py", "recompute_results.py",
        "verify_paper_numbers.py", "verify_sealed_chain.py", "scripts/verify_chain.py",
        "tools/", "tests/",
    ):  # fmt: skip
        assert name in line, name


def test_notebook_is_valid_json_with_the_expected_structure():
    """Notebook is valid json with the expected structure."""
    nb = json.loads((ROOT / "colab/replication.ipynb").read_text())
    assert nb["nbformat"] == 4
    assert nb["cells"][0]["cell_type"] == "markdown"
    opening = "".join(nb["cells"][0]["source"])
    for needed in ("Apache-2.0", "0000-0002-6034-7765", "Carlos Ulisses Flores"):
        assert needed in opening
    code = "".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code")
    assert "git clone" in code and "run_all.py" in code
    assert "verify_paper_numbers.py" in code and "paper_numbers.json" in code
    assert all(
        c.get("outputs") == [] and c.get("execution_count") is None
        for c in nb["cells"]
        if c["cell_type"] == "code"
    )


def test_notebook_validates_against_nbformat_when_installed():
    """Notebook validates against nbformat when installed."""
    nbformat = pytest.importorskip("nbformat")
    nbformat.validate(nbformat.read(str(ROOT / "colab/replication.ipynb"), as_version=4))


def test_the_verify_job_installs_nbformat_so_the_notebook_test_runs():
    """CI requirements pin nbformat with hashes and keep the pytest pin of requirements.txt."""
    compiled = (ROOT / ".github/requirements/ci.txt").read_text()
    source = (ROOT / ".github/requirements/ci.in").read_text()
    assert re.search(r"^nbformat==[\d.]+ \\\n\s+--hash=sha256:", compiled, re.M)
    pytest_pin = re.search(r"^pytest==[\d.]+", (ROOT / "requirements.txt").read_text(), re.M).group(
        0
    )
    assert pytest_pin in source and pytest_pin in compiled
    assert "ci.in" in compiled


def test_codeql_and_scorecard_start_from_no_permissions():
    """The global token of codeql.yml and scorecard.yml is empty; jobs ask for what they need."""
    for name in ("codeql.yml", "scorecard.yml"):
        text = (ROOT / ".github/workflows" / name).read_text()
        assert re.search(r"^permissions: \{\}$", text, re.M), name
        assert "read-all" not in text, name
        assert "    permissions:\n      security-events: write" in text, name


def test_run_all_status_lines_carry_no_absolute_path():
    """A status line that a reader pastes into a report names no machine, user or path."""
    import run_all

    home = "/".join(["", "Users", "someone", "a b", "c.json"])
    line = f"FileNotFoundError: '{ROOT}/data/x.jsonl' and '{home}'"
    assert run_all.scrub(line) == "FileNotFoundError: '<repo>/data/x.jsonl' and '<path>'"
    assert run_all.scrub("see https://example.org/a/b and data/frozen/x") == (
        "see https://example.org/a/b and data/frozen/x"
    )


def test_scrub_covers_windows_network_and_apostrophe_paths():
    """Windows paths (also doubled), network shares and names with an apostrophe are hidden."""
    import run_all

    bs = "\\"
    parts = ["Users", "O'Brien", "Ana Maria", "x.csv"]
    paths = [
        "C:" + bs + bs.join(parts),
        "C:" + bs * 2 + (bs * 2).join(parts),
        bs * 2 + bs.join(["server", "share", "dir", "f.txt"]),
        bs * 4 + (bs * 2).join(["server", "share", "f.txt"]),
        "/" + "/".join(["srv", "O'Brien", "data", "f.csv"]),
    ]
    for path in paths:
        assert run_all.scrub(f"cannot open {path} now") == "cannot open <path> now", path
        assert run_all.scrub(f"'{path}' failed") == "'<path>' failed", path
    assert (
        run_all.scrub("1 / 2, and/or 12/05/2026, a " + bs + " b")
        == "1 / 2, and/or 12/05/2026, a " + bs + " b"
    )


def test_run_all_prints_the_summary_only_after_the_seal_check(monkeypatch, capsys):
    """A broken seal never comes after a line that says all steps passed."""
    import run_all

    def fake_step(args):
        """Fail only the seal check."""
        if args[0] == "make_provenance.py":
            return "FAIL", "provenance MISMATCH: 1 file(s) differ"
        return "PASS", "ok"

    monkeypatch.setattr(run_all, "step", fake_step)
    monkeypatch.setattr(run_all, "replicate_union", lambda: ("PASS", "ok"))
    assert run_all.main([]) == 1
    out = capsys.readouterr().out
    assert "ALL STEPS PASSED" not in out and "1 step(s) failed" in out
    assert out.rstrip().splitlines()[-1].startswith("provenance MISMATCH")


def test_informational_inventory_lists_only_what_git_versions(tmp_path, monkeypatch):
    """A file that an ignore rule hides never reaches the informational list of the seal."""
    import shutil
    import subprocess

    import make_provenance

    if shutil.which("git") is None:
        pytest.skip("git is not installed")
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    (tmp_path / ".gitignore").write_text("private-notes/\n")
    (tmp_path / "private-notes").mkdir()
    (tmp_path / "private-notes" / "a-name.pdf").write_text("x")
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "kept.md").write_text("x")
    monkeypatch.setattr(make_provenance, "ROOT", tmp_path)
    assert make_provenance.informational_files(set()) == [".gitignore", "docs/kept.md"]
    assert make_provenance.informational_files({"docs/kept.md"}) == [".gitignore"]


def test_scorecard_runs_only_by_hand_until_the_first_release_pull_request():
    """The workflow that publishes the score starts only by hand (the first score is protected)."""
    text = (ROOT / ".github" / "workflows" / "scorecard.yml").read_text(encoding="utf-8")
    triggers = text.split("\npermissions:")[0].split("\non:\n")[1]
    code = "\n".join(line for line in triggers.splitlines() if not line.lstrip().startswith("#"))
    assert "workflow_dispatch:" in code
    assert "push:" not in code and "branch_protection_rule:" not in code


def test_hosted_notebook_has_no_cell_that_handles_the_originals():
    """The Colab notebook never takes the sealed originals (they may hold names of people)."""
    nb = json.loads((ROOT / "colab" / "replication.ipynb").read_text(encoding="utf-8"))
    text = "\n".join("".join(c["source"]) for c in nb["cells"])
    assert "ORIGINALS" not in text and "--originals" not in text
