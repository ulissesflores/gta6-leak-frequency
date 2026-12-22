# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Opaque identifiers for the filings of a public archive: no file name, only the accession.

Purpose
-------
A filing in the SEC archive is identified by an accession number and a file name. The file name is
chosen by the filer and, for exhibits such as individual employment agreements, it can contain a
person's name. The public copies of this package therefore never carry the file name: the name
becomes an opaque identifier (``doc-`` plus ten hexadecimal digits of the SHA-256 of the name) and
the address points to the folder of the filing, which names nobody. The same function is used by
the extractor of the screening index and by the redaction of the frozen copies, so every join key
is preserved and every count is unchanged.

Inputs
------
- identifiers of the form ``<accession>:<file name>`` and addresses of the public archive

Outputs
-------
- identifiers of the form ``<accession>:doc-<10 hex digits>`` and folder addresses

Usage
-----
``from tools.public_ids import opaque_id, opaque_name, folder_url, looks_like_document_name``

Status
------
Written on 2026-12-22, after the sealed run. The hash is not a secret: anyone who opens the
folder of a filing in the public archive can recompute it. The package simply does not
redistribute the names (``docs/adr/0007``).

Author
------
Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

from __future__ import annotations

import hashlib
import re

ACCESSION = re.compile(r"^\d{10}-\d{2}-\d{6}$")
OPAQUE = re.compile(r"^doc-[0-9a-f]{10}$")
ARCHIVE = "https://www.sec.gov/Archives/edgar/data"
FOLDER = re.compile(r"^https://www\.sec\.gov/Archives/edgar/data/\d+/\d{18}/$")
# the words that mark a contract or an exhibit about a person, in any file name
CONTRACT_WORDS = re.compile(
    r"employment|agreement|agmt|executive|consulting|separation|severance|retention|"
    r"offerletter|indemnif|noncompet|non-compet|confidentiality|ceo|cfo",
    re.IGNORECASE,
)
DOCUMENT_SUFFIX = re.compile(r"\.(htm|html|txt|pdf|xml|xlsx?|docx?)$", re.IGNORECASE)


def opaque_name(name: str) -> str:
    """Return the opaque stand-in of a file name.

    Parameters
    ----------
    name : str
        File name as the archive shows it.

    Returns
    -------
    str
        ``doc-`` followed by the first ten hexadecimal digits of the SHA-256 of ``name``.
    """
    return "doc-" + hashlib.sha256(name.encode("utf-8")).hexdigest()[:10]


def opaque_id(filing_id: str) -> str:
    """Replace the file-name part of ``<accession>:<file name>`` by its opaque stand-in.

    Parameters
    ----------
    filing_id : str
        Identifier whose first part is an accession number.

    Returns
    -------
    str
        ``<accession>:doc-<10 hex digits>``.

    Raises
    ------
    ValueError
        If the identifier has no accession number or no file name.
    """
    accession, sep, name = filing_id.partition(":")
    if not (sep and name and ACCESSION.match(accession)):
        raise ValueError(f"not an '<accession>:<file name>' identifier: {filing_id!r}")
    return f"{accession}:{opaque_name(name)}"


def folder_url(url: str, accession: str) -> str:
    """Return the address of the folder of a filing, from any address of the archive.

    Parameters
    ----------
    url : str
        Address of a document of the archive (a file in the folder, or the full-submission file).
    accession : str
        Accession number of the filing, with hyphens.

    Returns
    -------
    str
        ``https://www.sec.gov/Archives/edgar/data/<cik>/<accession without hyphens>/``.

    Raises
    ------
    ValueError
        If the address is not under the archive or its folder does not match the accession.
    """
    m = re.match(rf"^{re.escape(ARCHIVE)}/(\d+)/(.+)$", url)
    if not m or not ACCESSION.match(accession):
        raise ValueError(f"not an address of the archive: {url!r}")
    flat = accession.replace("-", "")
    rest = m.group(2)
    if not (rest.startswith(flat + "/") or rest == f"{accession}.txt"):
        raise ValueError(f"the address does not belong to accession {accession}: {url!r}")
    return f"{ARCHIVE}/{m.group(1)}/{flat}/"


def looks_like_document_name(value: str) -> bool:
    """Tell whether a string is a raw archive file name (the thing the public copies must not hold).

    Parameters
    ----------
    value : str
        Any string value of a public data file.

    Returns
    -------
    bool
        True if the value ends in a document suffix, or contains a contract word next to a file
        suffix. Opaque identifiers and folder addresses are False.
    """
    tail = value.rsplit(":", 1)[-1].rsplit("/", 1)[-1]
    if OPAQUE.match(tail) or FOLDER.match(value):
        return False
    return bool(DOCUMENT_SUFFIX.search(tail) or CONTRACT_WORDS.search(tail) and "." in tail)
