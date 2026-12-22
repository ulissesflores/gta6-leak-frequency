# ruff: noqa: E501
# (the article titles are long single strings that must match the README character for character)
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Every number drawn on the README art equals the number the article prints, and the five READMEs agree.

Claim map (no picture without a claim)
--------------------------------------
``assets/brand/make_brand.py`` reads its numbers from ``output/recomputed-results.json`` and
``data/audit/instrument-audit.json`` (``dados()``, standard library only); these tests compare
them with the entries of ``paper_numbers.json``, which are themselves tied to the article:

- banner and card (a): six of six instruments disqualified (N037, N038), eight criteria (N039),
  and the six disqualifications counted from the verdicts of the audit file itself;
- card (b): ten of ten controls (N040, N041), 715 pre-release queries and none matching (N042, N043);
- card (c): 2141 filings (N016), 719, 403 and 1019 by class (N020 to N022), 1122 in the human
  queue (N017) from 271 organizations (N018);
- card (d), exploratory: 63 queue filings with a source-code query (N047), 1 of 105 against 7 of
  281 (N033 to N036), Fisher p of 0.69 (N066, printed .689 in the article);
- banner footer: the number of article numbers tied to a source (122, with their three classes);
- audit figure: the failed criteria of each instrument, in the probe reading and in the text
  reading, as in the audit file, and the cross-check with Box 1 of the article.

It also checks that the 30 SVG files of the art exist and carry no local path, that the five
README files share the language selector, the article title in their language and every
headline number, and that every local file they link exists.

Usage
-----
``python -m pytest tests/test_readme_assets.py`` from the repository root,
or ``python run_all.py`` for the full run.

Status
------
Written after the sealed run (2026-12-22); runs offline and needs no withheld file.

Author: Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

import importlib.util
import json
import re
import subprocess
import sys

import pytest

import verify_paper_numbers as vpn
from common import ROOT

BRAND = ROOT / "assets" / "brand"
NUMBERS = {e["id"]: e for e in vpn.load()}
LANGS = ("en", "pt-BR", "es", "it", "he")
ARTICLE_PDFS = (
    "docs/article/wanted-the-number-nobody-has.en.pdf",
    "docs/article/procurado-o-numero-que-ninguem-tem.pt-BR.pdf",
)
KNOWN_DOIS = {
    "10.5281/zenodo.25537610",
    "10.5281/zenodo.25537611",
    "10.5281/zenodo.25537775",
    "10.5281/zenodo.25537785",
}
READMES = {
    "en": "README.md",
    "pt-BR": "README.pt-BR.md",
    "es": "README.es.md",
    "it": "README.it.md",
    "he": "README.he.md",
}
TITLES = {
    "en": "Wanted: The Number Nobody Has. The GTA VI Leak and Six Instruments That Do Not Count Leaks of This Kind",
    "pt-BR": "Procurado: o número que ninguém tem. O vazamento do GTA VI e seis instrumentos que não contam vazamentos desse tipo",
    "es": "Se busca: el número que nadie tiene. La filtración de GTA VI y seis instrumentos que no cuentan filtraciones de este tipo",
    "it": "Ricercato: il numero che nessuno ha. La fuga di GTA VI e sei strumenti che non contano fughe di questo tipo",
    "he": "מבוקש: המספר שאין לאף אחד. הדלפת GTA VI ושישה מכשירי מדידה שאינם סופרים הדלפות מסוג זה",
}
HEADLINE = ("2141", "1122", "271", "715", "63", "719", "403", "1019", "122", "84", "36")


def _make_brand():
    """Import ``assets/brand/make_brand.py`` without drawing (it needs matplotlib only in ``main``)."""
    spec = importlib.util.spec_from_file_location("make_brand", BRAND / "make_brand.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


MB = _make_brand()
D = MB.dados()


def _value(number_id):
    """Return the numeric value of an entry of ``paper_numbers.json``."""
    return NUMBERS[number_id]["value"]


def test_instrument_cards_match_the_article():
    """Banner and card (a): six of six, eight criteria, and the verdicts of the audit file add up."""
    assert D["instruments_audited"] == _value("N038") == 6
    assert D["instruments_disqualified"] == _value("N037") == 6
    assert D["criteria_count"] == _value("N039") == 8 == len(D["criteria"])
    audit = json.loads((ROOT / "data/audit/instrument-audit.json").read_text(encoding="utf-8"))
    assert [i["verdict"] for i in audit["instruments"]] == ["DISQUALIFIED"] * 6
    assert {i for i, _p, _t in D["instruments"]} == set(MB.INSTRUMENT_NAMES)


def test_control_card_matches_the_article():
    """Card (b): ten of ten controls, 715 pre-release queries, none matching the known case."""
    assert (D["controls_passed"], D["controls"]) == (_value("N040"), _value("N041")) == (10, 10)
    assert (D["prerelease_queries"], D["prerelease_match"]) == (_value("N042"), _value("N043"))
    assert D["prerelease_match"] == 0


def test_match_card_matches_the_article():
    """Card (c): 2141 filings by class, 1122 in the queue, 271 organizations (filings, not incidents)."""
    assert D["screened"] == _value("N016")
    assert D["queue"] == _value("N017")
    assert D["organizations"] == _value("N018")
    assert D["by_class"] == {
        "OCORRIDO": _value("N020"),
        "DUVIDOSO": _value("N021"),
        "HIPOTETICO": _value("N022"),
    }
    assert sum(D["by_class"].values()) == D["screened"]
    assert D["by_class"]["OCORRIDO"] + D["by_class"]["DUVIDOSO"] == D["queue"]


def test_exploratory_card_matches_the_article():
    """Card (d): 63 queue filings with a source-code query; 1 of 105 against 7 of 281; Fisher 0.69."""
    assert D["source_code_filings"] == _value("N047")
    with_verb, with_yield, without, without_yield, p = D["release"]
    assert (with_verb, with_yield) == (_value("N033"), _value("N034")) == (105, 1)
    assert (without, without_yield) == (_value("N035"), _value("N036")) == (281, 7)
    assert (
        round(p, 2) == round(_value("N066"), 2) == 0.69
    )  # the card shows two places, the article three


def test_article_number_inventory_counts():
    """The banner footer counts 122 article numbers: 84 recomputed, 36 transcribed, 2 sealed."""
    assert D["article_numbers"] == len(NUMBERS) == 122
    assert D["article_numbers_by_class"] == {"recomputed": 84, "transcribed": 36, "sealed": 2}


def test_audit_figure_matches_box_1_of_the_article():
    """Audit figure: the text reading fails exactly the criteria that Box 1 lists, plus the probe's own."""
    by_id = {i: (set(p), set(t)) for i, p, t in D["instruments"]}
    box_1 = {  # failed criteria, as the article's Box 1 and Section 3.2 state them
        "EuRepoC": {"K7"},
        "SEC": {"K5", "K7"},
        "IC3": {"K4", "K6", "K7b"},
        "Verizon": {"K4", "K6"},
        "VERIS": {"K4"},
        "Advisen": {"K3", "K7"},
    }
    for ident, listed in box_1.items():
        probe, text = by_id[ident]
        assert listed <= probe | text, ident
        assert probe | text <= listed | {"K1", "K7"}, ident  # the notes of Box 1: K1 and K7
    assert by_id["VERIS"] == ({"K1", "K4"}, {"K4", "K7"})
    assert by_id["IC3"] == ({"K4", "K6", "K7b"}, {"K4", "K6", "K7", "K7b"})


@pytest.mark.parametrize("lang", LANGS)
def test_art_files_exist_without_local_paths(lang):
    """Each language has its banner, cards and audit figure in both themes, path-free."""
    for piece in ("banner", "findings", "results"):
        for theme in ("light", "dark"):
            svg = BRAND / f"{piece}-{lang}-{theme}.svg"
            text = svg.read_text(encoding="utf-8")
            assert "/Users/" not in text and "/home/" not in text, svg.name


def test_laboratory_mark_has_both_themes_and_its_licence():
    """The lockup exists in light and dark, and the mark has its licence text and NOTICE line."""
    assert (BRAND / "lab-lockup-light.png").is_file()
    assert (BRAND / "lab-lockup-dark.png").is_file()
    assert (ROOT / "LICENSES" / "LicenseRef-Codex-Hash-mark.txt").is_file()
    assert "laboratory mark" in (ROOT / "NOTICE").read_text(encoding="utf-8").lower()


@pytest.mark.parametrize("lang", LANGS)
def test_readme_has_the_selector_the_title_and_the_headline_numbers(lang):
    """Each README: selector with the current language in bold, the article title, the numbers."""
    text = (ROOT / READMES[lang]).read_text(encoding="utf-8")
    assert TITLES[lang] in text
    for name, label in (
        ("README.md", "English"),
        ("README.pt-BR.md", "Português (Brasil)"),
        ("README.es.md", "Español"),
        ("README.it.md", "Italiano"),
        ("README.he.md", "עברית"),
    ):
        if name == READMES[lang]:
            assert f"**{label}**" in text and f"[{label}]({name})" not in text
        else:
            assert f"[{label}]({name})" in text, (lang, name)
    for token in HEADLINE:
        assert re.search(rf"(?<![\d.,]){token}(?![\d])", text), (lang, token)


@pytest.mark.parametrize("lang", LANGS)
def test_readme_links_resolve_and_nothing_unpublished_is_announced(lang):
    """Every local link or image exists; only the article PDFs and the known DOIs appear."""
    text = (ROOT / READMES[lang]).read_text(encoding="utf-8")
    targets = re.findall(r'(?:src|srcset|href)="([^"]+)"|\]\(([^)\s]+)\)', text)
    for target in (a or b for a, b in targets):
        if re.match(r"(https?:|mailto:|#)", target):
            continue
        assert (ROOT / target.split("#")[0]).exists(), (lang, target)
    pdfs = set(re.findall(r"[\w/.-]+\.pdf", text.lower()))
    assert pdfs <= {name.lower() for name in ARTICLE_PDFS}, (lang, pdfs)
    assert set(re.findall(r"10\.5281/zenodo\.\d+", text)) <= KNOWN_DOIS, lang
    assert not re.search(r"TBD|PREENCHER|to be minted|PLACEHOLDER", text, re.IGNORECASE)


def test_every_picture_is_embedded_with_both_themes_and_an_alt_text():
    """The English README embeds banner, cards, recording and audit figure with <picture> and alt."""
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    for piece in ("banner-en", "findings-en", "results-en"):
        assert (
            f"assets/brand/{piece}-dark.svg" in text and f"assets/brand/{piece}-light.svg" in text
        )
    assert "assets/demo/verify-dark.gif" in text and "assets/demo/verify-light.gif" in text
    assert text.count("<picture>") >= 5 and 'alt=""' not in text


@pytest.mark.parametrize("theme", ("light", "dark"))
def test_recording_script_is_clean(theme):
    """The VHS script types plain commands with a bare prompt and names no path or machine."""
    tape = (ROOT / "assets" / "demo" / f"verify-{theme}.tape").read_text(encoding="utf-8")
    assert 'Env PS1 "$ "' in tape
    assert "/Users/" not in tape and "/home/" not in tape and "~" not in tape
    assert "python run_all.py" in tape and "make_provenance.py --verify" in tape


@pytest.mark.parametrize("lang", LANGS)
def test_readme_prints_the_current_seal_and_the_leaf_counts(lang):
    """Each README prints the run, ROOT, chain head, leaf counts and chain hash of this version."""
    text = (ROOT / READMES[lang]).read_text(encoding="utf-8")
    report = json.loads((ROOT / "output" / "chain-verification.json").read_text())
    seal = json.loads((ROOT / "output" / "provenance.json").read_text())
    assert report["run_id"] in text
    assert report["root"][:12] in text and report["chain_head"][:12] in text
    assert seal["chain_hash"] in text
    line = (
        f"{report['leaves_recomputed_from_files']} of {report['leaves']} leaves recomputed from "
        f"files, {report['leaves_redacted_public_copy_verified']} redacted"
    )
    assert line in text and f"{report['leaves_affirmed_by_manifest_only']} affirmed" in text


def collected_tests():
    """Return the number of tests that ``pytest --collect-only`` finds in this repository."""
    out = subprocess.run(
        [sys.executable, "-m", "pytest", "--collect-only", "-q", "-p", "no:cacheprovider"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    ).stdout
    found = re.search(r"(\d+) tests? collected", out)
    return int(found.group(1)) if found else sum(1 for x in out.splitlines() if "::" in x)


@pytest.mark.parametrize("lang", LANGS)
def test_readme_prints_the_number_of_tests_that_pytest_collects(lang):
    """The printed ``N passed, M skipped`` adds up to the collected tests; the badge says N.

    The sum holds whether or not ``nbformat`` is installed (that test is skipped or passes) and
    whether or not the folder is a git clone (one test is skipped without git metadata). The
    folder is listed with ``git ls-files``, so ignored files do not change the count.
    """
    text = (ROOT / READMES[lang]).read_text(encoding="utf-8")
    passed, skipped = re.search(r"tests: (\d+) passed(?:, (\d+) skipped)?", text).groups()
    assert int(passed) + int(skipped or 0) == collected_tests()
    assert f"{passed}_passing" in text and f"[![{passed} " in text


@pytest.mark.parametrize("lang", LANGS)
def test_readme_has_the_colab_and_ci_badges(lang):
    """Each README carries the Open in Colab and the CI badge, with the same targets."""
    text = (ROOT / READMES[lang]).read_text(encoding="utf-8")
    repo = "https://github.com/ulissesflores/gta6-leak-frequency"
    notebook = "colab.research.google.com/github/ulissesflores/gta6-leak-frequency/blob/main/colab/replication.ipynb"
    assert f"](https://{notebook})" in text and "colab-badge.svg" in text
    assert f"{repo}/actions/workflows/ci.yml/badge.svg" in text
    assert f"]({repo}/actions/workflows/ci.yml)" in text
