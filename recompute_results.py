# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Recompute every count of the article from the frozen data shipped in this package.

Purpose
-------
The sealed results file (``output/results.json`` of the sealed run) is not shipped, because its
text carries the author's working vocabulary (``docs/adr/0002``). This script re-derives, with the
standard library only, the numbers it held and the exploratory ones the article adds, from files
that are shipped and whose hashes are checked by ``verify_sealed_chain.py``:

- coverage of the archive per calendar year (``data/frozen/edgar-cobertura-anual.json``);
- the three search rounds, their zero-yield cells and their candidates (the round summaries and
  the candidate lists under ``data/frozen/``);
- the union of the rounds and the positive control of the chain (the preregistered referent);
- the screening counts, from the sentence-free index ``data/derived/screening-index.jsonl``;
- the release-verb contrast of each round, with the two-sided Fisher exact test;
- the release cells, the access side and the source-code object in the adjudication queue;
- the arithmetic that rests on transcribed frozen evidence (``data/audit/``): the leave-one-out
  table, the litigation proxy, the VCDB counts and the control harness.

Inputs
------
- ``data/frozen/*``, ``data/derived/*``, ``data/audit/*``

Outputs
-------
- default: compares the recomputation with ``output/recomputed-results.json`` and prints one line
  per section; exit code 1 on any difference
- ``--write``: rewrites ``output/recomputed-results.json``

Usage
-----
``python recompute_results.py [--write]``

Status
------
Written on 2026-12-22, after the sealed run. A recomputation, not a second analysis: no choice of
method here is new.

Author
------
Carlos Ulisses Flores (Codex Hash Research Laboratory), ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from math import comb

from common import ROOT, read_json, read_jsonl

FROZEN = ROOT / "data" / "frozen"
DERIVED = ROOT / "data" / "derived"
AUDIT = ROOT / "data" / "audit"
OUTPUT = ROOT / "output" / "recomputed-results.json"

RELEASE_VERBS = ("disclosed", "published", "released", "leaked")
# Family label of the one v2 query outside the grammar (an audit superset), as frozen.
AUDIT_FAMILY = "superconjunto de auditoria"
REFERENT_ACCESSION = "0001628280-22-028716"
REFERENT_CIK = "0000946581"
NOT_HYPOTHETICAL = ("OCORRIDO", "DUVIDOSO")
ROUNDS = (
    ("v1b", "candidatos-edgar-v1b-resumo-corrigido.json", "candidatos-edgar-v1b.jsonl"),
    ("v2", "candidatos-edgar-v2-resumo-corrigido.json", "candidatos-edgar-v2.jsonl"),
    ("v3", "candidatos-edgar-v3-resumo-corrigido.json", "candidatos-edgar-v3.jsonl"),
)


def fisher_two_sided(a: int, b: int, c: int, d: int) -> float:
    """Return the two-sided Fisher exact p-value of the 2x2 table ``[[a, b], [c, d]]``.

    Tables at most as probable as the observed one are summed (the rule of ``scipy.stats``), with
    the same relative tolerance, so the result matches it to the printed precision.

    Parameters
    ----------
    a, b, c, d : int
        Cell counts; row 1 is ``a, b`` and row 2 is ``c, d``.

    Returns
    -------
    float
        The p-value.
    """
    n1, n2, k = a + b, c + d, a + c
    total = comb(n1 + n2, k)

    def prob(x: int) -> float:
        """Hypergeometric probability that the first cell equals ``x``."""
        return comb(n1, x) * comb(n2, k - x) / total

    p_obs = prob(a)
    lo, hi = max(0, k - n2), min(n1, k)
    return sum(p for p in (prob(x) for x in range(lo, hi + 1)) if p <= p_obs * (1 + 1e-7))


def has_release_verb(text: str) -> bool:
    """Tell whether a query or cell target contains one of the four release verbs as a word.

    Parameters
    ----------
    text : str
        Query text.

    Returns
    -------
    bool
        ``True`` when a release verb appears as a whole word.
    """
    return any(re.search(rf"\b{v}\b", text) for v in RELEASE_VERBS)


def norm_cell(q: str) -> str:
    """Normalize a query string to the form used for cell targets (no quotes, lower case).

    Parameters
    ----------
    q : str
        Query text, possibly wrapped in double quotes.

    Returns
    -------
    str
        The text without surrounding quotes, in lower case.
    """
    return q.strip('"').lower()


def coverage() -> dict:
    """Summarize the annual coverage count of the archive.

    Returns
    -------
    dict
        Window, number of years, empty years, minimum and maximum of the uncapped years and the
        capped years with the cap value.
    """
    raw = read_json(FROZEN / "edgar-cobertura-anual.json")
    per_year = raw["por_ano"] if "por_ano" in raw else raw
    years = sorted(int(y) for y in per_year)
    capped = [y for y in years if per_year[str(y)]["relacao"] != "eq"]
    uncapped = {y: per_year[str(y)]["valor"] for y in years if y not in capped}
    lo, hi = min(uncapped, key=uncapped.get), max(uncapped, key=uncapped.get)
    return {
        "first_year": years[0],
        "last_year": years[-1],
        "years": len(years),
        "empty_years": sum(1 for y in years if per_year[str(y)]["valor"] <= 0),
        "min_year": lo,
        "min_count": uncapped[lo],
        "max_year": hi,
        "max_count": uncapped[hi],
        "capped_years": capped,
        "cap_value": per_year[str(capped[0])]["valor"] if capped else None,
    }


def rounds() -> tuple[dict, dict[str, list[str]], dict[str, set[str]]]:
    """Summarize the three search rounds.

    Returns
    -------
    tuple
        The per-round summary, a map from each normalized cell target to the rounds that ran it,
        and the set of distinct candidate ids per round (from the candidate lists).
    """
    out: dict[str, dict] = {}
    origin: dict[str, list[str]] = defaultdict(list)
    ids: dict[str, set[str]] = {}
    for name, summary_file, candidates_file in ROUNDS:
        r = read_json(FROZEN / summary_file)
        cands = read_jsonl(FROZEN / candidates_file)
        ids[name] = {c["id"] for c in cands}
        cells = r.get("por_celula") or r["estrategias"]
        for c in cells:
            origin[norm_cell(c["q"])].append(name)
        entry = {
            "config_sha256": r["config_sha256"],
            "config_declared_on": r["config_declarado_em"],
            "enumeration": "generating grammar"
            if "por_celula" in r
            else "list of declared strategies",
            "space_enumerated": r.get("celulas_enumeradas", len(r.get("estrategias", []))),
            "space_run": r.get("celulas_rodadas"),
            "zero_yield": len(r["estrategias_com_rendimento_zero_no_recorte"]),
            "raw_total": r["bruto_total"],
            "in_window_total": r["no_recorte_total"],
            "distinct_candidates": r["candidatos_distintos"],
            "organizations": r["organizacoes_distintas_por_cik"],
            "distinct_candidates_from_list": len(ids[name]),
            "organizations_from_list": len({c["cik"] for c in cands}),
        }
        out[name] = entry
    return out, dict(origin), ids


def release_contrast(round_name: str) -> dict:
    """Count release-verb cells against the other cells of one grammar round.

    Parameters
    ----------
    round_name : str
        ``"v2"`` or ``"v3"``.

    Returns
    -------
    dict
        Cell counts, how many of each arm yielded a document in the window, the rates, the Fisher
        p-value and the cells of the release arm that yielded.
    """
    file = dict((n, f) for n, f, _ in ROUNDS)[round_name]
    cells = read_json(FROZEN / file)["por_celula"]
    with_verb = [c for c in cells if has_release_verb(c["q"])]
    without = [c for c in cells if not has_release_verb(c["q"])]
    y_with = [c for c in with_verb if c["dentro_do_recorte"] > 0]
    y_without = [c for c in without if c["dentro_do_recorte"] > 0]
    rv, cv, rs, sv = len(y_with), len(with_verb), len(y_without), len(without)
    audit = [c for c in cells if c.get("familia") == AUDIT_FAMILY]
    grammar_without = [c for c in without if c.get("familia") != AUDIT_FAMILY]
    gs = len([c for c in grammar_without if c["dentro_do_recorte"] > 0])
    gv = len(grammar_without)
    return {
        "cells": len(cells),
        "grammar_cells": len(cells) - len(audit),
        "audit_query_cells": len(audit),
        "audit_query_documents_in_window": sum(c["dentro_do_recorte"] for c in audit),
        "without_audit_query": {
            "other_cells": gv,
            "other_cells_yielding": gs,
            "other_rate_pct": round(100 * gs / gv, 2),
            "rate_ratio": round((gs / gv) / (rv / cv), 2),
            "fisher_p": round(fisher_two_sided(rv, cv - rv, gs, gv - gs), 3),
        },
        "release_cells": cv,
        "release_cells_yielding": rv,
        "other_cells": sv,
        "other_cells_yielding": rs,
        "release_rate_pct": round(100 * rv / cv, 2),
        "other_rate_pct": round(100 * rs / sv, 2),
        "rate_ratio": round((rs / sv) / (rv / cv), 1),
        "fisher_p": round(fisher_two_sided(rv, cv - rv, rs, sv - rs), 3),
        "yielding_release_cells": [c["q"] for c in y_with],
    }


def screening(rows: list[dict], union_ids: set[str]) -> dict:
    """Count the screening of the union: classes, queue, organizations, sentences and industry.

    Parameters
    ----------
    rows : list of dict
        The screening index rows.
    union_ids : set of str
        Ids of the distinct candidates of the union (from the candidate list).

    Returns
    -------
    dict
        The counts the article prints.
    """
    queue = [r for r in rows if r["class"] in NOT_HYPOTHETICAL]
    sic_all = Counter(r["sic"] for r in rows)
    return {
        "filings": len(rows),
        "same_ids_as_union_list": {r["id"] for r in rows} == union_ids,
        "by_class": dict(sorted(Counter(r["class"] for r in rows).items())),
        "queue_filings": len(queue),
        "organizations_in_queue": len({r["cik"] for r in queue}),
        "organizations_in_union": len({r["cik"] for r in rows}),
        "kept_sentences": sum(sum(r["cells"].values()) for r in rows),
        "queue_sentences": sum(sum(r["cells"].values()) for r in queue),
        "cells_in_queue": len({c for r in queue for c in r["cells"]}),
        "sic_7372_filings": sic_all["7372"],
        "sic_other_filings": {k: v for k, v in sorted(sic_all.items()) if k != "7372"},
        "sic_7372_in_queue": sum(1 for r in queue if r["sic"] == "7372"),
    }


def queue_release_cells(rows: list[dict], origin: dict[str, list[str]]) -> dict:
    """Describe the release-verb cells that reached the adjudication queue.

    Parameters
    ----------
    rows : list of dict
        The screening index rows.
    origin : dict
        Map from normalized cell target to the rounds that ran it.

    Returns
    -------
    dict
        Number of cells, sentences and filings, and how many cells come from each round (or from
        none, when the cell text matched across punctuation).
    """
    queue = [r for r in rows if r["class"] in NOT_HYPOTHETICAL]
    sentences: Counter = Counter()
    filings: dict[str, set[str]] = defaultdict(set)
    for r in queue:
        for cell, n in r["cells"].items():
            sentences[cell] += n
            filings[cell].add(r["id"])
    release = [c for c in sentences if has_release_verb(c)]
    where = Counter(",".join(origin.get(c.lower(), ["none"])) for c in release)
    return {
        "cells": len(release),
        "sentences": sum(sentences[c] for c in release),
        "filings": len(set().union(*(filings[c] for c in release))),
        "cells_by_round": dict(sorted(where.items())),
        "cells_exact_queries": len(release) - where.get("none", 0),
    }


def access_side(rows: list[dict]) -> dict:
    """Count the v2 cells without a release verb, document by cell, by class.

    Parameters
    ----------
    rows : list of dict
        The screening index rows.

    Returns
    -------
    dict
        Occurrences by class, the queue part (occurrences, filings, companies) and the largest cell.
    """
    cells = read_json(FROZEN / "candidatos-edgar-v2-resumo-corrigido.json")["por_celula"]
    without = {norm_cell(c["q"]) for c in cells if not has_release_verb(c["q"])}
    audit = {norm_cell(c["q"]) for c in cells if c.get("familia") == AUDIT_FAMILY}
    by_class: Counter = Counter()
    by_class_grammar: Counter = Counter()
    per_cell: Counter = Counter()
    companies: set[str] = set()
    filings: set[str] = set()
    audit_occurrences = 0
    for r in rows:
        for q in r["strategies"]:
            if norm_cell(q) in without:
                by_class[r["class"]] += 1
                if norm_cell(q) in audit:
                    audit_occurrences += 1
                else:
                    by_class_grammar[r["class"]] += 1
                if r["class"] != "HIPOTETICO":
                    companies.add(r["cik"])
                    filings.add(r["id"])
                    per_cell[norm_cell(q)] += 1
    top_cell, top_n = per_cell.most_common(1)[0]
    return {
        "occurrences_by_class": dict(sorted(by_class.items())),
        "occurrences_total": sum(by_class.values()),
        "queue_occurrences": sum(per_cell.values()),
        "queue_filings": len(filings),
        "queue_companies": len(companies),
        "largest_cell": top_cell,
        "largest_cell_occurrences": top_n,
        "audit_query_occurrences": audit_occurrences,
        "without_audit_query": {
            "occurrences_by_class": dict(sorted(by_class_grammar.items())),
            "occurrences_total": sum(by_class_grammar.values()),
        },
    }


def source_code_object(rows: list[dict]) -> dict:
    """Count queue filings that matched a cell whose target contains ``source code``.

    Parameters
    ----------
    rows : list of dict
        The screening index rows.

    Returns
    -------
    dict
        Filings, companies and sentences, and the size of the queue for comparison.
    """
    queue = [r for r in rows if r["class"] in NOT_HYPOTHETICAL]
    hit = [r for r in queue if any("source code" in c for c in r["cells"])]
    return {
        "queue_filings": len(queue),
        "filings": len(hit),
        "companies": len({r["cik"] for r in hit}),
        "sentences": sum(n for r in queue for c, n in r["cells"].items() if "source code" in c),
        "queue_sentences": sum(sum(r["cells"].values()) for r in queue),
    }


def referent(ids: dict[str, set[str]], rows: list[dict]) -> dict:
    """Run the positive control of the chain: the preregistered referent must be found twice.

    Parameters
    ----------
    ids : dict
        Distinct candidate ids per round.
    rows : list of dict
        The screening index rows.

    Returns
    -------
    dict
        Occurrences of the referent in each list, in the union and in the screening, with its
        screening class and the SHA-256 of the screened document.
    """
    prefix = REFERENT_ACCESSION + ":"
    per_round = {n: sum(1 for i in s if i.startswith(prefix)) for n, s in ids.items()}
    union = read_jsonl(FROZEN / "candidatos-edgar-uniao.jsonl")
    found = [r for r in rows if r["id"].startswith(prefix)]
    first_two = ids["v1b"] | ids["v2"]
    return {
        "accession": REFERENT_ACCESSION,
        "cik": REFERENT_CIK,
        "occurrences_by_round": per_round,
        "enumerated_in_union": sum(1 for r in union if r["adsh"] == REFERENT_ACCESSION),
        "found_in_first_two_rounds": sum(1 for i in first_two if i.startswith(prefix)),
        "candidates_in_first_two_rounds": len(first_two),
        "present_in_screening": len(found),
        "class_in_screening": found[0]["class"] if found else None,
        "document_sha256": found[0]["doc_sha256"] if found else None,
        "retrieved_by": found[0]["strategies"] if found else None,
    }


def escrow_sentences() -> dict:
    """Describe the sentences of the one release cell of the source-code grammar in the queue.

    Returns
    -------
    dict
        Number of sentences, distinct texts, filings and organizations.
    """
    rows = read_jsonl(DERIVED / "release-cell-sentences.jsonl")
    return {
        "sentences": len(rows),
        "distinct_texts": len({r["sentence"] for r in rows}),
        "filings": len({r["id"] for r in rows}),
        "entities": len({r["entity"] for r in rows}),
        "classes": sorted({r["class"] for r in rows}),
        "text": rows[0]["sentence"] if rows else None,
    }


def litigation(rows: list[dict]) -> dict:
    """Do the arithmetic of the litigation proxy and tie its cells to the screening index.

    Parameters
    ----------
    rows : list of dict
        The screening index rows.

    Returns
    -------
    dict
        Group totals, the overall rate, the highest-yield cell and whether every transcribed cell
        count equals the sentences of that cell in the index.
    """
    data = read_json(AUDIT / "probes.json")["litigation_by_cell"]
    in_index: Counter = Counter()
    for r in rows:
        if r["class"] in NOT_HYPOTHETICAL:
            in_index.update(r["cells"])
    top = data["top_cells"]
    g1, g2 = data["group_misappropriat"], data["group_other"]
    total = g1["sentences"] + g2["sentences"]
    marked = g1["with_litigation"] + g2["with_litigation"]
    best = max(top, key=lambda c: c["sentences"])
    small = max(
        (c for c in top if c["sentences"] < 100),
        key=lambda c: c["with_litigation"] / c["sentences"],
    )
    return {
        "sentences": total,
        "with_litigation": marked,
        "rate_pct": round(100 * marked / total, 1),
        "group_misappropriat_pct": round(100 * g1["with_litigation"] / g1["sentences"]),
        "group_other_pct": round(100 * g2["with_litigation"] / g2["sentences"]),
        "highest_yield_cell_pct": round(100 * best["with_litigation"] / best["sentences"]),
        "top_rate_cell": small["cell"],
        "top_rate_cell_sentences": small["sentences"],
        "top_rate_cell_pct": round(100 * small["with_litigation"] / small["sentences"]),
        "total_equals_index": total == sum(in_index.values()),
        "transcribed_cells_equal_index": all(in_index[c["cell"]] == c["sentences"] for c in top),
        "queue_filings": data["queue_filings"],
    }


def leave_one_out() -> dict:
    """Rebuild the leave-one-out table from the transcribed verdicts of the audit.

    Returns
    -------
    dict
        For each reading (the probe's and the article's) and each criterion, the instruments that
        would stop failing if that one criterion were removed.
    """
    audit = read_json(AUDIT / "instrument-audit.json")
    criteria = [c["id"] for c in audit["criteria"]]
    out: dict[str, dict] = {}
    for reading, field in (("probe", "probe_failed_criteria"), ("article", "text_failed_criteria")):
        sets = {i["id"]: set(i[field]) for i in audit["instruments"]}
        out[reading] = {k: sorted(n for n, s in sets.items() if s == {k}) for k in criteria}
    return out


def vcdb() -> dict:
    """Check and summarize the transcribed VCDB count.

    Returns
    -------
    dict
        The totals, whether the by-year table adds up to them, the years of the ``Source code``
        incidents and the empty years of the whole span and of the preregistered window.
    """
    v = read_json(AUDIT / "vcdb-count.json")
    by_year = {int(y): n for y, n in v["incidents_by_year"].items()}
    sc_years = {int(y): n for y, n in v["source_code_incidents_by_year"].items()}
    lo, hi = v["window"]["first_year"], v["window"]["last_year"]
    span = range(v["year_min"], v["year_max"] + 1)
    return {
        "incidents": v["incidents_validated"],
        "by_year_sum": sum(by_year.values()),
        "years_with_incident": len(by_year),
        "span_years": len(span),
        "empty_years_in_span": sum(1 for y in span if y not in by_year),
        "empty_years_in_window": sum(1 for y in range(lo, hi + 1) if y not in by_year),
        "window_years_with_incident": sum(1 for y in range(lo, hi + 1) if y in by_year),
        "source_code_incidents": sum(sc_years.values()),
        "source_code_distinct_years": len(sc_years),
        "source_code_in_window": sum(n for y, n in sc_years.items() if lo <= y <= hi),
        "source_code_years_in_window": sum(1 for y in sc_years if lo <= y <= hi),
        "source_code_data_disclosure_yes": v["source_code_publication_fields"][
            "data_disclosure_yes"
        ],
        "source_code_publishing_error": v["source_code_publication_fields"]["publishing_error"],
        "source_code_posted_on_personal_forum": v["source_code_publication_fields"][
            "posted_on_personal_forum"
        ],
        "secrets_incidents": v["compromised_data_varieties"]["Secrets"],
        "personal_incidents": v["compromised_data_varieties"]["Personal"],
        "count_2013": by_year[2013],
        "count_2022": by_year[2022],
        "count_2023": by_year[2023],
        "count_2024": by_year[2024],
    }


def harness_and_probes() -> dict:
    """Summarize the transcribed harness, instrument verdicts and recall probes.

    Returns
    -------
    dict
        Instruments audited and disqualified, controls passed, and the recall-probe cell counts.
    """
    audit = read_json(AUDIT / "instrument-audit.json")
    controls = audit["harness"]["controls"]
    probes = read_json(AUDIT / "probes.json")
    grammars = list(probes["prerelease_recall_probe"]["candidate_grammars"].values())
    return {
        "instruments_audited": len(audit["instruments"]),
        "instruments_disqualified": sum(
            i["verdict"] == "DISQUALIFIED" for i in audit["instruments"]
        ),
        "criteria": len(audit["criteria"]),
        "controls": len(controls),
        "controls_passed": sum(c["expected_exit"] == c["observed_exit"] for c in controls),
        "controls_negative": sum(c["kind"] == "negative" for c in controls),
        "prerelease_cells": grammars[0]["cells"],
        "prerelease_cells_matching": grammars[0]["cells_matching_referent"],
        "umbrella_cells": grammars[1]["cells"],
        "umbrella_cells_matching": grammars[1]["cells_matching_referent"],
        "footage_query_filings": probes["forbidden_modifier_measurement"][1]["sic_7372"],
        "footage_query_organizations": probes["forbidden_modifier_measurement"][1][
            "organizations_by_cik"
        ],
    }


def compute() -> dict:
    """Run every recomputation.

    Returns
    -------
    dict
        All sections, ready to be compared with ``output/recomputed-results.json``.
    """
    rows = read_jsonl(DERIVED / "screening-index.jsonl")
    per_round, origin, ids = rounds()
    union = read_jsonl(FROZEN / "candidatos-edgar-uniao.jsonl")
    union_ids = {r["id"] for r in union}
    return {
        "schema": 1,
        "coverage": coverage(),
        "rounds": per_round,
        "union": {
            "distinct_candidates": len(union_ids),
            "organizations": len({r["cik"] for r in union}),
            "sum_of_rounds": sum(r["distinct_candidates"] for r in per_round.values()),
            "equals_union_of_round_lists": union_ids == set().union(*ids.values()),
        },
        "referent": referent(ids, rows),
        "screening": screening(rows, union_ids),
        "release_contrast": {"v2": release_contrast("v2"), "v3": release_contrast("v3")},
        "queue_release_cells": queue_release_cells(rows, origin),
        "access_side": access_side(rows),
        "source_code_object": source_code_object(rows),
        "escrow_sentences": escrow_sentences(),
        "litigation": litigation(rows),
        "leave_one_out": leave_one_out(),
        "vcdb": vcdb(),
        "harness_and_probes": harness_and_probes(),
    }


def render(results: dict) -> str:
    """Serialize the results with sorted keys.

    Parameters
    ----------
    results : dict
        Output of ``compute``.

    Returns
    -------
    str
        Indented JSON, newline-terminated.
    """
    return json.dumps(results, indent=1, ensure_ascii=False, sort_keys=True) + "\n"


def main(argv: list[str]) -> int:
    """Recompute, then write or compare ``output/recomputed-results.json``.

    Parameters
    ----------
    argv : list of str
        ``--write`` rewrites the committed file; otherwise it is compared.

    Returns
    -------
    int
        0 when the recomputation equals the committed file (or was written), 1 otherwise.
    """
    text = render(compute())
    if "--write" in argv:
        OUTPUT.write_text(text, encoding="utf-8")
        print(f"wrote {OUTPUT.relative_to(ROOT)}")
        return 0
    same = OUTPUT.is_file() and OUTPUT.read_text(encoding="utf-8") == text
    results = json.loads(text)
    for name, section in results.items():
        if isinstance(section, dict):
            print(f"  {name}: {len(section)} entries")
    print(
        f"recomputed results {'identical to' if same else 'DIFFER from'} {OUTPUT.relative_to(ROOT)}"
    )
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
