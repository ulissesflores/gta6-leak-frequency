# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The folder of public timestamps is complete and each proof points at its hash file.

Usage
-----
``python -m pytest tests/test_timestamps.py`` from the repository root,
or ``python run_all.py`` for the full run.

Status
------
Written on 2026-12-22 with the timestamps of amendments 7, 8 and 9; runs offline (it checks that the
digest of each hash file is inside its OpenTimestamps proof and its RFC 3161 request and reply, not
the signatures: ``timestamps/README.md`` has the commands for those).

Author: Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

import hashlib
import re

import pytest

from common import ROOT

FOLDER = ROOT / "timestamps"
AMENDMENTS = ("07", "08", "09")


def hash_file(n):
    """Return the path of the hash file of amendment ``n``."""
    return FOLDER / f"AMENDMENT-{n}-2026-12-22.md.sha256"


@pytest.mark.parametrize("n", AMENDMENTS)
def test_each_amendment_has_a_hash_file_and_the_two_proofs(n):
    """Each amendment has a hash file, an OpenTimestamps proof and an RFC 3161 request and reply."""
    for suffix in ("", ".ots", ".tsq", ".tsr"):
        assert (FOLDER / f"{hash_file(n).name}{suffix}").is_file(), (n, suffix)


@pytest.mark.parametrize("n", AMENDMENTS)
def test_the_hash_file_is_one_line_with_a_sha256_and_the_name_of_the_withheld_text(n):
    """The hash file holds one SHA-256 and the name of the withheld text, and no text of it."""
    lines = hash_file(n).read_text(encoding="utf-8").splitlines()
    assert len(lines) == 1
    assert re.fullmatch(rf"[0-9a-f]{{64}}  AMENDMENT-{n}-2026-12-22\.md", lines[0])


@pytest.mark.parametrize("n", AMENDMENTS)
def test_the_stamped_object_is_the_hash_file(n):
    """The digest of the hash file is inside the proof, the request and the reply."""
    digest = hashlib.sha256(hash_file(n).read_bytes()).digest()
    for suffix in (".ots", ".tsq", ".tsr"):
        raw = (FOLDER / f"{hash_file(n).name}{suffix}").read_bytes()
        assert digest in raw, suffix


def test_the_amendments_have_different_hashes_and_the_text_is_not_shipped():
    """The hashes differ, and no file carries the text of an amendment."""
    hashes = [hash_file(n).read_text().split()[0] for n in AMENDMENTS]
    assert len(set(hashes)) == len(hashes)
    assert not [p for p in FOLDER.iterdir() if p.suffix == ".md" and p.name != "README.md"]


def test_the_certificates_are_pem_and_the_readme_has_both_verification_commands():
    """The certificates are PEM and the README gives ``openssl ts -verify`` and ``ots verify``."""
    for name in ("freetsa-cacert.pem", "freetsa-tsa.crt"):
        assert (FOLDER / name).read_text().startswith("-----BEGIN CERTIFICATE-----"), name
    readme = (FOLDER / "README.md").read_text(encoding="utf-8")
    assert "openssl ts -verify" in readme and "ots verify" in readme
    assert "withheld" in readme and "ots upgrade" in readme


def test_the_readmes_and_adr_say_the_timestamps_were_made():
    """ADR 0004 and the five READMEs point to ``timestamps/``; none says it was not requested."""
    adr = (ROOT / "docs/adr/0004-provenance-proves-integrity-not-date.md").read_text(
        encoding="utf-8"
    )
    assert "timestamps/" in adr and "no external timestamp has been requested" not in adr
    for name in ("README.md", "README.pt-BR.md", "README.es.md", "README.it.md", "README.he.md"):
        text = (ROOT / name).read_text(encoding="utf-8")
        assert "timestamps/" in text, name
        assert "nenhum carimbo de tempo externo foi pedido" not in text, name
