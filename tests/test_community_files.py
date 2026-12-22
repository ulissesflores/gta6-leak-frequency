# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The community-health files exist in the five languages and route reports to the private form.

Usage
-----
``python -m pytest tests/test_community_files.py`` from the repository root,
or ``python run_all.py`` for the full run.

Status
------
Written on 2026-12-22; runs offline.

Author: Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

import re

import pytest

from common import ROOT

LANGS = ("pt-BR", "es", "it", "he")
FORM = "https://github.com/ulissesflores/gta6-leak-frequency/security/advisories/new"


def conduct_files():
    """Return the five code-of-conduct files: English at the root, four in docs/community."""
    return [ROOT / "CODE_OF_CONDUCT.md"] + [
        ROOT / "docs/community" / f"CODE_OF_CONDUCT.{lang}.md" for lang in LANGS
    ]


@pytest.mark.parametrize("path", conduct_files(), ids=lambda p: p.name)
def test_each_code_of_conduct_sends_reports_to_the_private_form_and_names_no_address(path):
    """Each code of conduct names the private form and carries no e-mail address."""
    text = path.read_text(encoding="utf-8")
    assert FORM in text and "[INSERT" not in text and "[INSERIR" not in text
    assert not re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text)
    assert "Contributor Covenant" in text


@pytest.mark.parametrize("lang", LANGS)
def test_contributing_exists_in_every_language_and_links_the_code_of_conduct(lang):
    """CONTRIBUTING exists in the four other languages and each one links the code of conduct."""
    text = (ROOT / "docs/community" / f"CONTRIBUTING.{lang}.md").read_text(encoding="utf-8")
    assert "CODE_OF_CONDUCT" in text and "SECURITY.md" in text
    english = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
    assert f"docs/community/CONTRIBUTING.{lang}.md" in english


def test_issue_forms_close_blank_issues_and_the_pull_request_template_lists_the_checks():
    """Blank issues are off, two forms exist, and the PR template lists the seal checks."""
    config = (ROOT / ".github/ISSUE_TEMPLATE/config.yml").read_text(encoding="utf-8")
    assert "blank_issues_enabled: false" in config and FORM in config
    for name in ("bug_report.yml", "result_mismatch.yml"):
        assert (ROOT / ".github/ISSUE_TEMPLATE" / name).is_file(), name
    template = (ROOT / ".github/PULL_REQUEST_TEMPLATE.md").read_text(encoding="utf-8")
    assert "make_provenance.py --verify" in template and "python run_all.py" in template


def test_security_policy_names_the_same_private_form():
    """SECURITY.md gives the private report link that the conduct code and the forms use."""
    assert "security/advisories/new" in (ROOT / "SECURITY.md").read_text(encoding="utf-8")
