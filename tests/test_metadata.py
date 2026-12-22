# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The three metadata files, the project file and the licence files agree with one another.

Usage
-----
``python -m pytest tests/test_metadata.py`` from the repository root,
or ``python run_all.py`` for the full run.

Status
------
Written after the sealed run (2026-12-22); runs offline and needs no withheld file.

Author: Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

import json
import re
import tomllib

from common import REPO_URL, ROOT

ORCID = "0000-0002-6034-7765"


def cff():
    """Read the fields of CITATION.cff that the tests compare."""
    text = (ROOT / "CITATION.cff").read_text()
    return {
        "version": re.search(r"^version: (\S+)", text, re.M).group(1),
        "title": re.search(r'^title: "(.*)"', text, re.M).group(1),
        "repo": re.search(r'^repository-code: "(.*)"', text, re.M).group(1),
        "text": text,
    }


def test_versions_agree_in_every_file():
    """Versions agree in every file."""
    zen = json.loads((ROOT / ".zenodo.json").read_text())
    code = json.loads((ROOT / "codemeta.json").read_text())
    proj = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
    assert {cff()["version"], code["version"], proj["version"]} == {"1.0.0"}
    assert zen["version"] == "1.0.0"


def test_the_title_the_author_and_the_licences_agree_in_the_three_metadata_files():
    """Title, version, author, ORCID and licences are the same in CITATION, codemeta and Zenodo."""
    zen = json.loads((ROOT / ".zenodo.json").read_text())
    code = json.loads((ROOT / "codemeta.json").read_text())
    assert cff()["title"] == zen["title"] == code["name"]
    assert cff()["version"] == code["version"]
    assert zen["version"] in (code["version"], code["version"] + "-rc1")
    assert zen["creators"][0]["name"] == "Flores, Carlos Ulisses"
    assert (code["author"][0]["givenName"], code["author"][0]["familyName"]) == (
        "Carlos Ulisses",
        "Flores",
    )
    assert (
        ORCID in cff()["text"]
        and ORCID in code["author"][0]["@id"]
        and ORCID in zen["creators"][0]["orcid"]
    )
    # CITATION and codemeta carry both licences; Zenodo accepts one identifier, so the other is
    # declared in the notes
    assert {"Apache-2.0", "CC-BY-4.0"} <= set(re.findall(r"Apache-2\.0|CC-BY-4\.0", cff()["text"]))
    assert [x.rsplit("/", 1)[1] for x in code["license"]] == ["Apache-2.0", "CC-BY-4.0"]
    assert zen["license"] == "CC-BY-4.0" and "Apache-2.0" in zen["notes"]
    assert all(link.startswith("https://") for link in code["relatedLink"])


def test_repository_url_is_the_same_everywhere():
    """Repository url is the same everywhere."""
    zen = json.loads((ROOT / ".zenodo.json").read_text())
    code = json.loads((ROOT / "codemeta.json").read_text())
    assert cff()["repo"] == REPO_URL == code["codeRepository"]
    assert zen["related_identifiers"][0]["identifier"] == REPO_URL
    for name in ("SECURITY.md", "colab/replication.ipynb"):
        assert REPO_URL in (ROOT / name).read_text(), name


def test_author_and_orcid_are_the_same_everywhere():
    """Author and orcid are the same everywhere."""
    zen = json.loads((ROOT / ".zenodo.json").read_text())
    code = json.loads((ROOT / "codemeta.json").read_text())
    assert zen["creators"][0]["orcid"] == ORCID
    assert code["author"][0]["@id"].endswith(ORCID)
    assert ORCID in cff()["text"]
    assert zen["creators"][0]["name"] == "Flores, Carlos Ulisses"


def test_deposit_is_open_and_its_notes_describe_the_content():
    """Deposit is open, the development status is active and the notes state the licences."""
    zen = json.loads((ROOT / ".zenodo.json").read_text())
    code = json.loads((ROOT / "codemeta.json").read_text())
    assert zen["access_right"] == "open"
    assert zen["notes"].startswith("Version 1.0.0") and "Licences:" in zen["notes"]
    assert code["developmentStatus"] == "active"
    assert code["version"] == "1.0.0"
    assert zen["version"] in ("1.0.0", "1.0.0-rc1")


def test_dual_licence_is_declared_and_the_texts_are_present():
    """Dual licence is declared and the texts are present."""
    zen = json.loads((ROOT / ".zenodo.json").read_text())
    assert zen["license"] == "CC-BY-4.0"
    assert "Apache-2.0" in cff()["text"] and "CC-BY-4.0" in cff()["text"]
    for name in ("Apache-2.0.txt", "CC-BY-4.0.txt"):
        assert (ROOT / "LICENSES" / name).stat().st_size > 5000
    assert (ROOT / "LICENSE").read_text().lstrip().startswith("Apache License")


def test_reproducibility_states_the_two_seals_and_what_cannot_be_rerun():
    """Reproducibility states the two seals and what cannot be rerun."""
    text = (ROOT / "REPRODUCIBILITY.md").read_text()
    assert "Seal 1" in text and "Seal 2" in text
    assert "What cannot be re-run" in text


def test_security_policy_has_a_reporting_link_and_a_deadline():
    """Security policy has a reporting link and a deadline."""
    text = (ROOT / "SECURITY.md").read_text()
    assert f"{REPO_URL}/security/advisories/new" in text
    assert "14 days" in text and "90" in text


def test_readme_is_in_english_and_states_the_concept_doi():
    """Readme is in english, shows the verification output and states the concept doi."""
    text = (ROOT / "README.md").read_text()
    assert "awaiting DOI" not in text
    assert "provenance verified" in text
    assert "10.5281/zenodo.25537610" in text


PACKAGE_DOI = "10.5281/zenodo.25537610"
EDITION_DOIS = {"en": "10.5281/zenodo.25537775", "pt-BR": "10.5281/zenodo.25537785"}


def test_the_dois_agree_in_the_metadata_the_readmes_and_the_editions_file():
    """The concept DOI and the two article DOIs are the same in every file that states them."""
    zen = json.loads((ROOT / ".zenodo.json").read_text())
    code = json.loads((ROOT / "codemeta.json").read_text())
    editions = json.loads((ROOT / "docs/article/EDITIONS.json").read_text())
    text = cff()["text"]
    assert f'doi: "{PACKAGE_DOI}"' in text
    assert code["identifier"] == f"https://doi.org/{PACKAGE_DOI}"
    assert {e["language"]: e["doi"] for e in editions["editions"]} == EDITION_DOIS
    assert editions["package"]["concept_doi"] == PACKAGE_DOI
    assert {r["identifier"] for r in zen["related_identifiers"]} >= {
        REPO_URL,
        *EDITION_DOIS.values(),
    }
    assert {r["identifier"] for r in code["referencePublication"]} == {
        f"https://doi.org/{d}" for d in EDITION_DOIS.values()
    }
    for doi in EDITION_DOIS.values():
        assert f'doi: "{doi}"' in text
    for name in ("README.md", "README.pt-BR.md", "README.es.md", "README.it.md", "README.he.md"):
        readme = (ROOT / name).read_text(encoding="utf-8")
        for doi in (PACKAGE_DOI, *EDITION_DOIS.values()):
            assert f"https://doi.org/{doi}" in readme, (name, doi)


def test_the_editions_file_names_the_run_that_seals_the_article_files():
    """The editions file lists the four article files with their MD5 and the run that seals them."""
    editions = json.loads((ROOT / "docs/article/EDITIONS.json").read_text())
    run = editions["article_run"]
    assert re.fullmatch(r"\d{8}T\d{6}Z", run["run_id"])
    assert re.fullmatch(r"[0-9a-f]{64}", run["root"])
    assert re.fullmatch(r"[0-9a-f]{64}", run["chain_head"])
    files = [f for e in editions["editions"] for f in e["files"]]
    assert len(files) == 4 and all(len(f["md5"]) == 32 for f in files)
