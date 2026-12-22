# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The tree that goes public holds nothing that the study decided to keep out.

These checks are generic and run on any machine. They list the files a commit would carry
(``git ls-files`` when the folder is a repository, a walk with an exclusion list otherwise), so an
environment folder with any name does not matter. Vocabulary that must not circulate is stored as
SHA-256 digests of tokens, never in clear.

Usage
-----
``python -m pytest tests/test_public_tree.py`` from the repository root,
or ``python run_all.py`` for the full run.

Status
------
Written after the sealed run (2026-12-22); runs offline and needs no withheld file.

Author: Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

import hashlib
import json
import re
import subprocess

import pytest

from common import ROOT
from tools import public_ids as pid
from tools import redact_public_copies as red

SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".ruff_cache", "replication"}
# images (the README mark and the terminal recordings) and the binary timestamp proofs
BINARY = {".png", ".gif", ".ots", ".tsq", ".tsr", ".pdf", ".docx"}
# certificates of the time-stamping authority: base64 that decodes to its contact data
CERTIFICATES = {".pem", ".crt"}


def tracked_like_files():
    """List the files the repository carries: the tracked ones.

    Returns
    -------
    list of Path
        Existing files, sorted. Without git metadata the tree is walked, skipping caches,
        environments and replication output.
    """
    if (ROOT / ".git").exists():
        raw = subprocess.run(
            ["git", "ls-files", "-z"],
            cwd=ROOT,
            capture_output=True,
            check=True,
        ).stdout.decode("utf-8")
        names = sorted({n for n in raw.split("\0") if n})
        return [ROOT / n for n in names if (ROOT / n).is_file() and n != ".DS_Store"]
    out = []
    for p in sorted(ROOT.rglob("*")):
        if p.is_file() and p.name != ".DS_Store" and not SKIP_DIRS & set(p.relative_to(ROOT).parts):
            out.append(p)
    return out


FILES = tracked_like_files()
TEXT = [p for p in FILES if p.suffix not in BINARY]


@pytest.mark.parametrize("path", TEXT, ids=[str(p.relative_to(ROOT)) for p in TEXT])
def test_no_personal_path_in_any_text_file(path):
    """No personal path in any text file."""
    text = path.read_text(encoding="utf-8")
    assert not re.search(r"/Users/[A-Za-z0-9_.-]+/", text), path
    assert not re.search(r"/home/[A-Za-z0-9_.-]+/", text), path
    assert "C:\\Users\\" not in text, path


@pytest.mark.parametrize("path", TEXT, ids=[str(p.relative_to(ROOT)) for p in TEXT])
def test_no_email_address_in_any_text_file(path):
    # the sealed manifest and the data carry no addresses; metadata files carry none either
    """No email address in any text file (certificates are base64 and are not read for it)."""
    if path.suffix in CERTIFICATES:
        return
    assert not re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", path.read_text(encoding="utf-8")), path


def test_no_personal_path_or_machine_name_in_the_images():
    """Images carry no personal path and no home folder in their bytes."""
    for path in (p for p in FILES if p.suffix in BINARY):
        raw = path.read_bytes()
        assert b"/Users/" not in raw and b"/home/" not in raw, path


def digest(text):
    """Return the hex SHA-256 of ``text``."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# The synthetic control word is assembled from three made-up parts, so that it never occurs as one
# token in the tree text that the vocabulary check reads; its digest is derived from it here.
CONTROL_WORD = "-".join(["zz", "synthetic", "forbidden"])
SYNTHETIC_DIGEST = digest(CONTROL_WORD)


# File names that stay out of the tree, kept as SHA-256 digests of the lower-case name. Only a
# synthetic control (a made-up name, written in clear in this line) is listed: a digest of a real
# name can be confirmed by a dictionary, so none is published.
FORBIDDEN_NAME_DIGESTS = {digest(CONTROL_WORD + ".md")}


def forbidden_files(names, digests=FORBIDDEN_NAME_DIGESTS):
    """Return the names that a public tree must not carry (changelog, roadmap, listed digests)."""
    lowered = {n.lower() for n in names}
    return {n for n in lowered if n in {"changelog.md", "roadmap.md"} or digest(n) in digests}


def test_no_changelog_roadmap_or_unlisted_file_names():
    """No changelog, roadmap or file with a forbidden name is shipped."""
    assert forbidden_files(p.name for p in FILES) == set()


def test_positive_control_the_file_name_check_fires_on_a_listed_name():
    """Positive control: a synthetic name whose digest is listed is flagged, other names are not."""
    listed = {digest(CONTROL_WORD + ".md")}
    assert forbidden_files(["README.md", CONTROL_WORD.title() + ".md"], listed) == {
        CONTROL_WORD + ".md"
    }
    assert forbidden_files(["ROADMAP.md", "run_all.py"], listed) == {"roadmap.md"}
    assert forbidden_files(["README.md", "run_all.py"], listed) == set()


# The only office and pdf documents of the package: the two editions of the article, each
# pinned by the MD5 of the file that carries its DOI (the Zenodo deposit is permanent).
ARTICLE_DIR = "docs/article/"
ARTICLE_FILES = {
    ARTICLE_DIR + "wanted-the-number-nobody-has.en.pdf": "d329f83cfb407920feb0b110131443a8",
    ARTICLE_DIR + "wanted-the-number-nobody-has.en.docx": "8b20571f74f2ef883aa29eaf9d3c302a",
    ARTICLE_DIR
    + "procurado-o-numero-que-ninguem-tem.pt-BR.pdf": "aaa774fb054d2208b501a3e41aa43b19",
    ARTICLE_DIR
    + "procurado-o-numero-que-ninguem-tem.pt-BR.docx": "538ccf05c53bbfb9d98b567c22af2777",
}


def test_the_only_documents_are_the_four_article_files_pinned_by_md5():
    """The only pdf and office documents are the four article files, each pinned by MD5."""
    documents = {
        p.relative_to(ROOT).as_posix()
        for p in FILES
        if p.suffix.lower() in {".pdf", ".docx", ".doc", ".odt"}
    }
    assert documents == set(ARTICLE_FILES)
    for name, md5 in ARTICLE_FILES.items():
        raw = (ROOT / name).read_bytes()
        assert hashlib.md5(raw, usedforsecurity=False).hexdigest() == md5, name
    assert not (ROOT / "docs" / "paper").exists()


def test_the_article_files_carry_no_personal_path_or_address():
    """The text and the properties inside the article files carry no path or address."""
    import zipfile

    for name in ARTICLE_FILES:
        path = ROOT / name
        assert b"/Users/" not in path.read_bytes() and b"/home/" not in path.read_bytes()
        if path.suffix != ".docx":
            continue
        with zipfile.ZipFile(path) as z:
            for part in ("word/document.xml", "docProps/core.xml", "docProps/app.xml"):
                text = z.read(part).decode("utf-8").replace("@2x", "")
                assert "/Users/" not in text and "/home/" not in text, (name, part)
                assert not re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text), (name, part)


def test_gitignore_keeps_the_working_folder_and_replication_output_out():
    """Gitignore keeps the working folder and the replication output out, not the editions."""
    lines = (ROOT / ".gitignore").read_text().splitlines()
    for needed in ("docs/paper/", "output/replication/"):
        assert needed in lines, needed
    assert not {"docs/**/*.pdf", "docs/**/*.docx", "docs/article/"} & set(lines)


def test_no_third_party_document_is_redistributed():
    # data/audit holds records, not the documents they quote
    """No third party document is redistributed."""
    big = [p for p in FILES if "data/audit" in p.as_posix() and p.stat().st_size > 50_000]
    assert big == []
    assert not [p for p in FILES if p.suffix in {".htm", ".html", ".gz", ".tar", ".zip"}]


def test_no_file_larger_than_a_few_megabytes():
    """No file larger than a few megabytes."""
    assert [p for p in FILES if p.stat().st_size > 5_000_000] == []


def test_the_screening_index_has_no_sentence_text():
    """The screening index has no sentence text and no archive file name."""
    allowed = {
        "id", "cik", "entity", "form", "file_date", "sic", "url", "doc_sha256", "class",
        "strategies", "hypothetical_sentences", "cells",
    }  # fmt: skip
    rows = [
        json.loads(x)
        for x in (ROOT / "data/derived/screening-index.jsonl").read_text().splitlines()
    ]
    assert len(rows) == 2141
    for r in rows:
        assert set(r) == allowed
        accession, _, name = r["id"].partition(":")
        assert pid.ACCESSION.match(accession) and pid.OPAQUE.match(name), r["id"]
        assert pid.FOLDER.match(r["url"]), r["url"]
        assert accession.replace("-", "") in r["url"]


def test_the_one_shipped_sentence_file_is_a_single_negation():
    """The one shipped sentence file is a single negation, annotated and not reclassified."""
    rows = [
        json.loads(x)
        for x in (ROOT / "data/derived/release-cell-sentences.jsonl").read_text().splitlines()
    ]
    assert {r["sentence"] for r in rows} == {"We have never released our source code from escrow."}
    assert len({r["entity"] for r in rows}) == 1
    assert len(rows) == 13
    assert {r["polarity"] for r in rows} == {"negated"}
    assert {r["class"] for r in rows} == {"OCORRIDO"}  # the class is lexical and unchanged
    assert all(pid.OPAQUE.match(r["id"].partition(":")[2]) for r in rows)


CONTRACT_NAME = re.compile(
    r"[\w.-]*(employment|agreement|agmt|executive|consulting|separation|severance)[\w.-]*"
    r"\.(htm|html|txt|pdf)",
    re.IGNORECASE,
)


def data_files():
    """List the JSON and JSON Lines files of the public data."""
    return sorted(p for p in (ROOT / "data").rglob("*") if p.suffix in {".json", ".jsonl"})


@pytest.mark.parametrize("path", data_files(), ids=lambda p: str(p.relative_to(ROOT)))
def test_no_public_data_file_holds_a_raw_archive_file_name(path):
    """No public data file holds a raw archive file name (id, url, arquivo_edgar, documentos)."""
    text = path.read_text(encoding="utf-8")
    assert not CONTRACT_NAME.search(text), "a contract-like file name is in this data file"
    assert red.raw_names_in(ROOT) == []


def test_positive_control_the_raw_name_detector_fires_on_synthetic_contract_names():
    """Positive control: the detector fires on synthetic contract file names, not on opaque ids."""
    rows = [
        {"id": "0000000003-24-000003:jane-doe-employmentagreement.htm"},
        {"url": "https://www.sec.gov/Archives/edgar/data/12/000000000324000003/ex10-john-roe.htm"},
        {"arquivo_edgar": "ex101_jane-doe-agmt.txt"},
        {"documentos": ["0000000003-24-000003:consulting-agreement-roe.htm"]},
    ]
    for row in rows:
        assert list(red.raw_name_values(row)), row
        assert CONTRACT_NAME.search(json.dumps(row)) or "ex10-john-roe" in json.dumps(row)
    ok = {
        "id": "0000000003-24-000003:doc-0123456789",
        "url": "https://www.sec.gov/Archives/edgar/data/12/000000000324000003/",
        "arquivo_edgar": "doc-0123456789",
        "documentos": ["0000000003-24-000003:doc-0123456789"],
    }
    assert list(red.raw_name_values(ok)) == []


# Vocabulary that must not appear in any public text: digests of lower-case tokens (digits become
# "#") and of two-word sequences. Only the synthetic control is listed; its pre-image is
# CONTROL_WORD above, a made-up word.
FORBIDDEN_TOKEN_DIGESTS = {SYNTHETIC_DIGEST}
WORD = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def token_digests(text):
    """Return the digests of every token and every adjacent token pair of ``text``."""
    tokens = [re.sub(r"\d", "#", t) for t in WORD.findall(text.lower())]
    grams = set(tokens) | {f"{a} {b}" for a, b in zip(tokens, tokens[1:], strict=False)}
    return {digest(g): g for g in grams}


def forbidden_hits(text, digests=FORBIDDEN_TOKEN_DIGESTS):
    """Return the forbidden digests that occur in ``text`` (as token or token pair)."""
    return set(token_digests(text)) & set(digests)


def test_no_forbidden_vocabulary_in_the_public_text():
    """No file of the public text holds a token or pair whose digest is on the list."""
    for path in TEXT:
        assert not forbidden_hits(path.read_text(encoding="utf-8")), path


def test_positive_control_the_vocabulary_check_fires_on_a_synthetic_token():
    """Positive control: a synthetic token with a known digest fails, clean text passes."""
    listed = {SYNTHETIC_DIGEST}
    assert forbidden_hits(f"A line with {CONTROL_WORD.upper()} inside.", listed) == listed
    assert forbidden_hits("The audit probe passes 10 of 10 controls.", listed) == set()
    assert forbidden_hits("The audit probe passes 10 of 10 controls.") == set()


FILE_NAME = re.compile(r"[\w.-]+\.(?:htm|html|txt|pdf)", re.IGNORECASE)
OPAQUE_ID = re.compile(r"doc-[0-9a-f]{10}")


def opaque_ids_in_data():
    """Return every opaque document id (``doc-`` and ten hex digits) present under ``data/``."""
    found = set()
    for path in (ROOT / "data").rglob("*"):
        if path.is_file():
            found |= set(OPAQUE_ID.findall(path.read_text(encoding="utf-8")))
    return found


# The one document the article itself cites by address: a corporate quarterly report (the case the
# study starts from). It is named in the references on purpose; every other name is a finding.
CITED_DOCUMENT_ID = "doc-8914eb2506"


def names_matching_ids(text, ids):
    """Return the file-name-like strings of ``text`` whose opaque id is in ``ids``.

    The cited quarterly report is exempt (its address is a reference of the article).
    """
    hits = set()
    for name in FILE_NAME.findall(text):
        for variant in {name, name.lower()}:
            opaque = pid.opaque_name(variant)
            if opaque in ids and opaque != CITED_DOCUMENT_ID:
                hits.add(name)
    return hits


def test_no_file_name_in_tests_or_docs_maps_to_an_id_of_the_published_data():
    """No file-name-like string outside ``data/`` hashes to an opaque id that ``data/`` holds."""
    ids = opaque_ids_in_data()
    assert len(ids) > 1000
    for path in TEXT:
        rel = path.relative_to(ROOT).parts
        if rel[0] in {"data", "runs"} or path.name == "SHA256SUMS":
            continue
        assert not names_matching_ids(path.read_text(encoding="utf-8"), ids), path


def test_positive_control_a_name_that_maps_to_a_published_id_is_found():
    """Positive control: a synthetic name whose id is in the set is found; another is not."""
    ids = {pid.opaque_name("zz-synthetic-name.htm")}
    assert names_matching_ids("see ZZ-Synthetic-Name.htm here", ids) == {"ZZ-Synthetic-Name.htm"}
    assert names_matching_ids("see zz-synthetic-name.htm here", ids) == {"zz-synthetic-name.htm"}
    assert names_matching_ids("see other-name.htm here", ids) == set()
    assert names_matching_ids("no file name at all", ids) == set()


def test_working_tree_is_a_git_repository_of_its_own_when_present():
    """Working tree is a git repository of its own when present."""
    if not (ROOT / ".git").exists():
        pytest.skip("no git metadata in this copy")
    top = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"], cwd=ROOT, capture_output=True, text=True
    ).stdout.strip()
    assert top == str(ROOT)


def binary_files():
    """Return the tracked files that hold a NUL byte, as repository-relative POSIX paths."""
    return sorted(p.relative_to(ROOT).as_posix() for p in FILES if b"\0" in p.read_bytes())


def listed_binary_files(notice):
    """Return the paths of the "Binary files" table of NOTICE.

    Parameters
    ----------
    notice : str
        Text of NOTICE.

    Returns
    -------
    list of str
        First column of every table row after the "Binary files." paragraph.
    """
    block = notice.split("Binary files.", 1)[1].split("\n\n")
    rows = next(b for b in block if b.startswith("| Path"))
    return sorted(r.split("|")[1].strip() for r in rows.splitlines()[2:])


def test_binary_files_are_exactly_the_18_listed_in_the_notice():
    """The tracked binary files are exactly the 18 that the NOTICE table lists."""
    listed = listed_binary_files((ROOT / "NOTICE").read_text(encoding="utf-8"))
    assert len(listed) == 18
    assert binary_files() == listed


def test_the_binary_check_fails_on_an_unlisted_binary():
    """Negative control: a binary outside the list would not match the table."""
    listed = listed_binary_files((ROOT / "NOTICE").read_text(encoding="utf-8"))
    assert sorted([*listed, "assets/extra.bin"]) != binary_files()
