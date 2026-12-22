#!/usr/bin/env python3
"""Une os candidatos das duas estratégias num conjunto só — a composição da série primária.

Extensão não é substituição (Emenda 3, item 1): a gramática v2 e a lista v1 se sobrepõem pouco,
e tomar uma no lugar da outra trocaria um buraco de recall por outro. A união é **monotônica**:
só adiciona candidato, nunca remove, e por isso não pode selecionar resultado.

O campo `estrategias` de cada candidato é a união das estratégias que o trouxeram — é o que
permite, depois, restringir a série à sensibilidade da v1 sem uma segunda adjudicação.

    python3 scripts/uniao_candidatos.py A.jsonl B.jsonl --destino U.jsonl
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entradas", nargs="+", type=lambda s: Path(s).resolve())
    ap.add_argument("--destino", required=True, type=lambda s: Path(s).resolve())
    a = ap.parse_args(argv)

    uniao: dict[str, dict] = {}
    tamanhos = []
    for caminho in a.entradas:
        regs = [json.loads(l) for l in caminho.read_text(encoding="utf-8").splitlines()
                if l.strip()]
        tamanhos.append((caminho.name, len(regs)))
        for r in regs:
            alvo = uniao.setdefault(r["id"], {**r, "estrategias": []})
            for e in r["estrategias"]:
                if e not in alvo["estrategias"]:
                    alvo["estrategias"].append(e)

    if len(uniao) < max(n for _, n in tamanhos):
        raise SystemExit(f"[FAIL] união com {len(uniao)} candidatos, menor que a maior entrada "
                         f"({tamanhos}) — união que encolhe não é união")

    ordenados = sorted(uniao.values(), key=lambda r: (r["file_date"], r["id"]))
    a.destino.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n"
                                 for r in ordenados), encoding="utf-8")
    entradas = " + ".join(f"{n} ({q})" for n, q in tamanhos)
    print(f"[PASS] {entradas} -> {len(ordenados)} candidato(s) distinto(s) em "
          f"{len({r['cik'] for r in ordenados})} organização(ões) por CIK -> "
          f"{a.destino.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
