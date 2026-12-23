# ruff: noqa: E501
# (one translated sentence per line is easier to review than wrapped strings)
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README artwork as code: banner, finding cards and audit figure in five languages.

Purpose
-------
Draws, with matplotlib, the SVG banner, the four finding cards and the audit figure for each
README language (en, pt-BR, es, it, he; Hebrew mirrored right to left) in a light and a dark
theme, and derives the dark laboratory lockup from the light one. Every number on the art is
read by ``dados()`` from the package's own data files, and ``tests/test_readme_assets.py``
asserts that the values read here equal the ones in ``paper_numbers.json``.

Claim map (no picture without a claim)
--------------------------------------
- ``banner-<lang>-<theme>.svg``: title and thesis of the article (the number that would show
  that such leaks are becoming more frequent does not exist in the six audited instruments).
  The icon is a mark, not data: three dashed bars (the series the claim presupposes) over a
  solid baseline.
- ``findings-<lang>-<theme>.svg``, four cards, each number from ``dados()``:
  (a) six of six instruments disqualified against the eight criteria of the preregistration
  <- ``data/audit/instrument-audit.json`` and ``output/recomputed-results.json``
  (``harness_and_probes``); class ``transcribed`` (frozen evidence that cannot be re-run);
  (b) ten of ten harness controls passed; 715 pre-release queries, none matches the known case
  <- ``harness_and_probes``; class ``transcribed``;
  (c) 2141 filings screened (719 occurrence language, 403 doubtful, 1019 hypothetical) and
  1122 of them, from 271 organizations, awaiting human adjudication <- ``screening``; class
  ``recomputed``; the unit is filings, matches of a declared filter, never incidents;
  (d) exploratory only: 63 of the 1122 queue documents match a source-code query; 1 of 105
  queries with a release verb against 7 of 281 without one yielded a filing (two-sided
  Fisher p = 0.69) <- ``source_code_object`` and ``release_contrast.v2``; class ``recomputed``.
- ``results-<lang>-<theme>.svg``: the failed criteria of each instrument in the probe reading
  and in the reading of the article's text (Box 1 and Section 3.2) <-
  ``data/audit/instrument-audit.json``.

Inputs
------
- ``output/recomputed-results.json``, ``data/audit/instrument-audit.json`` and
  ``paper_numbers.json``
- ``assets/brand/lab-lockup-light.png`` (the laboratory's original mark)

Outputs
-------
- ``assets/brand/{banner,findings,results}-<lang>-<light|dark>.svg`` (30 files)
- ``assets/brand/lab-lockup-dark.png``
- prints the number of files written

Usage
-----
``uv run --no-project --python 3.12 --with matplotlib==3.11.2 python -I assets/brand/make_brand.py``

Hebrew needs matplotlib 3.11 or newer (libraqm, for bidirectional text). Text is drawn as
outlines (``svg.fonttype = path``) and ``svg.hashsalt`` is fixed, so the SVGs depend on no
installed font. ``dados()`` needs only the standard library, so the tests run without matplotlib.
The art is not part of the seal: it is drawn once and kept in git.

Status
------
Drawn after the sealed run and the package seal; not part of the sealed evidence.

Author
------
Carlos Ulisses Flores (Codex Hash Research Laboratory),
ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/gta6-leak-frequency
"""

import json
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
INSTRUMENT_NAMES = {
    "EuRepoC": "EuRepoC",
    "SEC": "SEC 8-K Item 1.05",
    "IC3": "FBI IC3",
    "Verizon": "Verizon DBIR",
    "VERIS": "VERIS / VCDB",
    "Advisen": "Advisen",
}
CLASSES = ("OCORRIDO", "DUVIDOSO", "HIPOTETICO")  # occurred, doubtful, hypothetical (as sealed)
THEMES = {
    "light": {
        "bg": "#F6F8FA",
        "ink": "#0B1B2B",
        "muted": "#57606A",
        "line": "#D0D7DE",
        "card": "#FFFFFF",
        "accent": "#0969DA",
        "accent2": "#1A7F37",
        "warn": "#BC4C00",
        "series": ("#0969DA", "#1A7F37", "#8C959F"),
    },
    "dark": {
        "bg": "#0D1117",
        "ink": "#E6EDF3",
        "muted": "#9BA7B4",
        "line": "#30363D",
        "card": "#161B22",
        "accent": "#58A6FF",
        "accent2": "#3FB950",
        "warn": "#F0883E",
        "series": ("#58A6FF", "#3FB950", "#6E7681"),
    },
}

# Text of each language. Fields in braces receive numbers already formatted by ``num``. "dec" is
# the decimal mark; "rtl" mirrors the drawing. LRM (U+200E) keeps Latin codes and numbers in
# order inside Hebrew text. Hebrew has not been reviewed by a native speaker.
_L = "\u200e"
TEXTS = {
    "en": {
        "dec": ".",
        "rtl": False,
        "banner": (
            "Frequency of source-code and pre-release leaks",
            "An audit of the instruments that would measure it",
            "{d} of {n} instruments disqualified · {p} of {c} controls pass · a negative result",
            "Criteria from the preregistration · SHA-256 hash chain · {k} inventory entries tied to a source field",
        ),
        "big": "{a} of {b}",
        "a": ("INSTRUMENT AUDIT", "No instrument meets the eight criteria"),
        "a_sub": "instruments disqualified",
        "a_foot": "Transcribed frozen evidence · criteria from the preregistration",
        "b": ("CONTROL HARNESS", "The audit probe passes its own controls"),
        "b_sub": "controls passed",
        "b_row": "Pre-release vocabulary: {q} queries, {m} match the known case",
        "b_foot": "Transcribed frozen evidence",
        "c": ("DECLARED-FILTER MATCHES", "Documents, not incidents"),
        "c_total": "{n} filing documents screened",
        "c_classes": ("occurrence language", "doubtful language", "hypothetical language"),
        "c_queue": "{q} await human adjudication · {o} organizations",
        "c_note": "occurrence + doubtful; the rest is risk-factor text",
        "c_foot": "Recomputed from frozen data; nobody has adjudicated them",
        "d": ("EXPLORATORY, NOT A FINDING", "Source code in the queue"),
        "d_rows": (
            "{n} of {q} queue documents match a source-code query",
            "Queries with a release verb that yielded a document in scope: {a} of {b}",
            "Queries without a release verb: {c} of {d}",
        ),
        "d_p": "Fisher exact p = {p}",
        "d_foot": "Exploratory contrast, reported as such",
        "r_label": "BOX 1 OF THE ARTICLE",
        "r_title": "Failed criteria of each instrument, in two readings",
        "criteria": (
            "continuous coverage, no gap",
            "national or international reach",
            "searchable archive, reproducible search",
            "selection stability argued with data",
            "floor of 10 years",
            "unit: organization and year",
            "unauthorized public release of pre-release material or source code",
            "confirmed by the affected organization",
        ),
        "r_fail": "fails the criterion",
        "r_ok": "no failure recorded",
        "r_cell": "in each square: left dot = probe reading, right dot = reading of the article's text",
        "r_foot": "Transcribed frozen evidence: each disqualification is anchored in a phrase of the instrument's own documentation, with its address and SHA-256.",
    },
    "pt-BR": {
        "dec": ",",
        "rtl": False,
        "banner": (
            "Frequência de vazamentos de código-fonte e pré-lançamento",
            "Uma auditoria dos instrumentos que a mediriam",
            "{d} de {n} instrumentos desqualificados · {p} de {c} controles passam · um resultado negativo",
            "Critérios do pré-registro · cadeia de hash SHA-256 · {k} entradas do inventário ligadas à fonte",
        ),
        "big": "{a} de {b}",
        "a": ("AUDITORIA DOS INSTRUMENTOS", "Nenhum instrumento atende aos oito critérios"),
        "a_sub": "instrumentos desqualificados",
        "a_foot": "Evidência congelada transcrita · critérios do pré-registro",
        "b": ("BATERIA DE CONTROLES", "A sonda da auditoria passa nos próprios controles"),
        "b_sub": "controles aprovados",
        "b_row": "Vocabulário pré-lançamento: {q} consultas, {m} correspondem ao caso conhecido",
        "b_foot": "Evidência congelada transcrita",
        "c": ("CORRESPONDÊNCIAS DO FILTRO DECLARADO", "Documentos, não incidentes"),
        "c_total": "{n} documentos triados",
        "c_classes": ("linguagem de ocorrência", "linguagem duvidosa", "linguagem hipotética"),
        "c_queue": "{q} aguardam avaliação humana · {o} organizações",
        "c_note": "ocorrência + dúvida; o restante é texto de fatores de risco",
        "c_foot": "Recalculado de dado congelado; ninguém os avaliou",
        "d": ("EXPLORATÓRIO, NÃO É ACHADO", "Código-fonte na fila"),
        "d_rows": (
            "{n} de {q} documentos da fila correspondem a uma consulta sobre código-fonte",
            "Consultas com verbo de liberação que renderam documento no recorte: {a} de {b}",
            "Consultas sem verbo de liberação: {c} de {d}",
        ),
        "d_p": "Fisher exato p = {p}",
        "d_foot": "Contraste exploratório, apresentado como tal",
        "r_label": "QUADRO 1 DO ARTIGO",
        "r_title": "Critérios reprovados por cada instrumento, em duas leituras",
        "criteria": (
            "cobertura contínua, sem lacuna",
            "alcance nacional ou internacional",
            "arquivo consultável, busca reproduzível",
            "estabilidade da seleção argumentada com dados",
            "piso de 10 anos",
            "unidade: organização e ano",
            "divulgação pública não autorizada de material pré-lançamento ou código-fonte",
            "confirmada pela própria organização afetada",
        ),
        "r_fail": "reprova o critério",
        "r_ok": "nenhuma falha registrada",
        "r_cell": "em cada quadrado: ponto à esquerda = leitura da sonda, à direita = leitura do texto do artigo",
        "r_foot": "Evidência congelada transcrita: cada desqualificação está ancorada em uma frase da documentação do próprio instrumento, com endereço e SHA-256.",
    },
    "es": {
        "dec": ",",
        "rtl": False,
        "banner": (
            "Frecuencia de filtraciones de código fuente y prelanzamiento",
            "Una auditoría de los instrumentos que la medirían",
            "{d} de {n} instrumentos descalificados · {p} de {c} controles pasan · un resultado negativo",
            "Criterios del prerregistro · cadena de hash SHA-256 · {k} entradas del inventario ligadas a su fuente",
        ),
        "big": "{a} de {b}",
        "a": ("AUDITORÍA DE LOS INSTRUMENTOS", "Ningún instrumento cumple los ocho criterios"),
        "a_sub": "instrumentos descalificados",
        "a_foot": "Evidencia congelada transcrita · criterios del prerregistro",
        "b": ("BATERÍA DE CONTROLES", "La sonda de la auditoría supera sus propios controles"),
        "b_sub": "controles superados",
        "b_row": "Vocabulario previo al lanzamiento: {q} consultas, {m} coinciden con el caso conocido",
        "b_foot": "Evidencia congelada transcrita",
        "c": ("COINCIDENCIAS DEL FILTRO DECLARADO", "Documentos, no incidentes"),
        "c_total": "{n} documentos cribados",
        "c_classes": ("lenguaje de ocurrencia", "lenguaje dudoso", "lenguaje hipotético"),
        "c_queue": "{q} esperan evaluación humana · {o} organizaciones",
        "c_note": "ocurrencia + duda; el resto es texto de factores de riesgo",
        "c_foot": "Recalculado a partir de datos congelados; nadie los ha evaluado",
        "d": ("EXPLORATORIO, NO ES UN HALLAZGO", "Código fuente en la cola"),
        "d_rows": (
            "{n} de {q} documentos de la cola coinciden con una consulta sobre código fuente",
            "Consultas con verbo de liberación que dieron un documento en el alcance: {a} de {b}",
            "Consultas sin verbo de liberación: {c} de {d}",
        ),
        "d_p": "Fisher exacto p = {p}",
        "d_foot": "Contraste exploratorio, presentado como tal",
        "r_label": "RECUADRO 1 DEL ARTÍCULO",
        "r_title": "Criterios que incumple cada instrumento, en dos lecturas",
        "criteria": (
            "cobertura continua, sin lagunas",
            "alcance nacional o internacional",
            "archivo consultable, búsqueda reproducible",
            "estabilidad de la selección argumentada con datos",
            "piso de 10 años",
            "unidad: organización y año",
            "divulgación pública no autorizada de material previo al lanzamiento o código fuente",
            "confirmada por la propia organización afectada",
        ),
        "r_fail": "incumple el criterio",
        "r_ok": "ningún fallo registrado",
        "r_cell": "en cada cuadro: punto izquierdo = lectura de la sonda, derecho = lectura del texto del artículo",
        "r_foot": "Evidencia congelada transcrita: cada descalificación está anclada en una frase de la documentación del propio instrumento, con su dirección y SHA-256.",
    },
    "it": {
        "dec": ",",
        "rtl": False,
        "banner": (
            "Frequenza di fughe di codice sorgente e pre-rilascio",
            "Un audit degli strumenti che la misurerebbero",
            "{d} su {n} strumenti squalificati · {p} su {c} controlli superati · un risultato negativo",
            "Criteri della preregistrazione · catena di hash SHA-256 · {k} voci dell'inventario legate alla fonte",
        ),
        "big": "{a} su {b}",
        "a": ("AUDIT DEGLI STRUMENTI", "Nessuno strumento soddisfa gli otto criteri"),
        "a_sub": "strumenti squalificati",
        "a_foot": "Evidenza congelata trascritta · criteri della preregistrazione",
        "b": ("BATTERIA DI CONTROLLI", "La sonda dell'audit supera i propri controlli"),
        "b_sub": "controlli superati",
        "b_row": "Vocabolario pre-rilascio: {q} interrogazioni, {m} corrispondono al caso noto",
        "b_foot": "Evidenza congelata trascritta",
        "c": ("CORRISPONDENZE DEL FILTRO DICHIARATO", "Documenti, non incidenti"),
        "c_total": "{n} documenti vagliati",
        "c_classes": ("linguaggio di accadimento", "linguaggio dubbio", "linguaggio ipotetico"),
        "c_queue": "{q} attendono la valutazione umana · {o} organizzazioni",
        "c_note": "accadimento + dubbio; il resto è testo di fattori di rischio",
        "c_foot": "Ricalcolato da dati congelati; nessuno li ha valutati",
        "d": ("ESPLORATIVO, NON È UN RISULTATO", "Codice sorgente nella coda"),
        "d_rows": (
            "{n} su {q} documenti della coda corrispondono a un'interrogazione sul codice sorgente",
            "Interrogazioni con verbo di rilascio che hanno dato un documento nell'ambito: {a} su {b}",
            "Interrogazioni senza verbo di rilascio: {c} su {d}",
        ),
        "d_p": "test esatto di Fisher, p = {p}",
        "d_foot": "Confronto esplorativo, presentato come tale",
        "r_label": "RIQUADRO 1 DELL'ARTICOLO",
        "r_title": "Criteri non soddisfatti da ciascuno strumento, in due letture",
        "criteria": (
            "copertura continua, senza lacune",
            "portata nazionale o internazionale",
            "archivio consultabile, ricerca riproducibile",
            "stabilità della selezione argomentata con i dati",
            "soglia minima di 10 anni",
            "unità: organizzazione e anno",
            "diffusione pubblica non autorizzata di materiale pre-rilascio o codice sorgente",
            "confermata dalla stessa organizzazione colpita",
        ),
        "r_fail": "non soddisfa il criterio",
        "r_ok": "nessun difetto registrato",
        "r_cell": "in ogni riquadro: punto a sinistra = lettura della sonda, a destra = lettura del testo dell'articolo",
        "r_foot": "Evidenza congelata trascritta: ogni squalifica è ancorata a una frase della documentazione dello strumento stesso, con indirizzo e SHA-256.",
    },
    "he": {
        "dec": ".",
        "rtl": True,
        "banner": (
            "תדירות הדלפות של קוד מקור וחומר טרום־שחרור",
            "ביקורת של הכלים שהיו מודדים אותה",
            f"{_L}{{d}}{_L} מתוך {_L}{{n}}{_L} כלים נפסלו · {_L}{{p}}{_L} מתוך {_L}{{c}}{_L} בקרות עוברות · תוצאה שלילית",
            f"קריטריונים מהרישום המקדים · שרשרת גיבוב {_L}SHA-256{_L} · {_L}{{k}}{_L} רשומות מלאי קשורות למקורן",
        ),
        "big": f"{_L}{{a}}{_L} מתוך {_L}{{b}}{_L}",
        "a": ("ביקורת הכלים", "אף כלי אינו עומד בשמונת הקריטריונים"),
        "a_sub": "כלים שנפסלו",
        "a_foot": "ראיה קפואה מתועתקת · קריטריונים מהרישום המקדים",
        "b": ("מערך הבקרות", "בדיקת הביקורת עוברת את הבקרות של עצמה"),
        "b_sub": "בקרות שעברו",
        "b_row": f"אוצר מילים טרום־שחרור: {_L}{{q}}{_L} שאילתות, {_L}{{m}}{_L} תואמות את המקרה הידוע",
        "b_foot": "ראיה קפואה מתועתקת",
        "c": ("התאמות של המסנן המוצהר", "מסמכים, לא אירועים"),
        "c_total": f"{_L}{{n}}{_L} מסמכי דיווח נסרקו",
        "c_classes": ("לשון של התרחשות", "לשון מסופקת", "לשון היפותטית"),
        "c_queue": f"{_L}{{q}}{_L} ממתינים להכרעה אנושית · {_L}{{o}}{_L} ארגונים",
        "c_note": "התרחשות + ספק; השאר הוא טקסט של גורמי סיכון",
        "c_foot": "חושב מחדש מנתונים קפואים; איש לא הכריע בהם",
        "d": ("חקרני, לא ממצא", "קוד מקור בתור"),
        "d_rows": (
            f"{_L}{{n}}{_L} מתוך {_L}{{q}}{_L} מסמכי התור תואמים שאילתה על קוד מקור",
            f"שאילתות עם פועל שחרור שהניבו מסמך בתחום: {_L}{{a}}{_L} מתוך {_L}{{b}}{_L}",
            f"שאילתות בלי פועל שחרור: {_L}{{c}}{_L} מתוך {_L}{{d}}{_L}",
        ),
        "d_p": f"מבחן פישר מדויק, {_L}p = {{p}}{_L}",
        "d_foot": "השוואה חקרנית, מוצגת ככזו",
        "r_label": "תיבה 1 במאמר",
        "r_title": "הקריטריונים שכל כלי אינו מקיים, בשתי קריאות",
        "criteria": (
            "כיסוי רציף, ללא פער",
            "היקף לאומי או בין־לאומי",
            "ארכיון שניתן לחיפוש, חיפוש הניתן לשחזור",
            "יציבות הבחירה מנומקת בנתונים",
            "רף של 10 שנים",
            "יחידה: ארגון ושנה",
            "חשיפה פומבית לא מורשית של חומר טרום־שחרור או של קוד מקור",
            "מאושרת על ידי הארגון שנפגע עצמו",
        ),
        "r_fail": "אינו מקיים את הקריטריון",
        "r_ok": "לא נרשם כשל",
        "r_cell": "בכל ריבוע: הנקודה הימנית = קריאת הבדיקה, השמאלית = קריאת הטקסט של המאמר",
        "r_foot": f"ראיה קפואה מתועתקת: כל פסילה מעוגנת במשפט מהתיעוד של הכלי עצמו, עם כתובתו ו־{_L}SHA-256{_L}.",
    },
}

_MPL = {}


def _mpl():
    """Import matplotlib on first use, so that ``dados()`` runs without it.

    Returns
    -------
    dict
        ``plt`` (pyplot), ``Box`` (``FancyBboxPatch``) and ``Circle``, with the SVG settings
        applied.
    """
    if not _MPL:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.ft2font
        import matplotlib.pyplot as plt
        from matplotlib.patches import Circle, FancyBboxPatch

        plt.rcParams.update(
            {
                "font.family": "DejaVu Sans",
                "svg.fonttype": "path",
                "svg.hashsalt": "gta6-leak-frequency",
            }
        )
        _MPL.update(
            plt=plt,
            Box=FancyBboxPatch,
            Circle=Circle,
            raqm=hasattr(matplotlib.ft2font, "__libraqm_version__"),
        )
    return _MPL


def num(v, places, lang):
    """Format a number with the language's decimal mark (no thousands mark, as the article prints).

    Parameters
    ----------
    v : float
        Value.
    places : int
        Decimal places.
    lang : dict
        Entry of ``TEXTS``.

    Returns
    -------
    str
        ``2141`` and ``0.69`` in English and Hebrew; ``2141`` and ``0,69`` in the others.
    """
    s = f"{v:.{places}f}"
    return s.replace(".", ",") if lang["dec"] == "," else s


def dados():
    """Read from the package's data files every number the art shows.

    Returns
    -------
    dict
        ``criteria`` (ids K1..K7b in the order of the audit file), ``instruments`` (id, failed
        criteria in the probe reading, failed criteria in the text reading), ``instruments_audited``,
        ``instruments_disqualified``, ``criteria_count``, ``controls``, ``controls_passed``,
        ``prerelease_queries``, ``prerelease_match``, ``screened``, ``queue``, ``organizations``,
        ``by_class`` (class -> filings), ``source_code_filings``, ``release`` (v2 contrast: queries
        with a release verb, how many yielded, queries without, how many yielded, Fisher p),
        ``article_numbers`` (how many numbers the article prints and tied to a source).
    """
    results = json.loads((ROOT / "output" / "recomputed-results.json").read_text(encoding="utf-8"))
    audit = json.loads(
        (ROOT / "data" / "audit" / "instrument-audit.json").read_text(encoding="utf-8")
    )
    numbers = json.loads((ROOT / "paper_numbers.json").read_text(encoding="utf-8"))["numbers"]
    harness, screening = results["harness_and_probes"], results["screening"]
    contrast = results["release_contrast"]["v2"]
    return {
        "criteria": [c["id"] for c in audit["criteria"]],
        "instruments": [
            (i["id"], tuple(i["probe_failed_criteria"]), tuple(i["text_failed_criteria"]))
            for i in audit["instruments"]
        ],
        "instruments_audited": harness["instruments_audited"],
        "instruments_disqualified": harness["instruments_disqualified"],
        "criteria_count": harness["criteria"],
        "controls": harness["controls"],
        "controls_passed": harness["controls_passed"],
        "prerelease_queries": harness["prerelease_cells"],
        "prerelease_match": harness["prerelease_cells_matching"],
        "screened": screening["filings"],
        "queue": screening["queue_filings"],
        "organizations": screening["organizations_in_queue"],
        "by_class": {k: screening["by_class"][k] for k in CLASSES},
        "source_code_filings": results["source_code_object"]["filings"],
        "release": (
            contrast["release_cells"],
            contrast["release_cells_yielding"],
            contrast["other_cells"],
            contrast["other_cells_yielding"],
            contrast["fisher_p"],
        ),
        "article_numbers": len(numbers),
        "article_numbers_by_class": dict(Counter(e["class"] for e in numbers)),
    }


class Canvas:
    """A figure whose axes cover the whole canvas, in points, drawn left to right or mirrored.

    All drawing goes through ``text``, ``box`` and ``hline``: with ``rtl`` true the x coordinate
    is mirrored (``x -> width - x``) and horizontal alignment flips, so one layout serves Hebrew.

    Parameters
    ----------
    width, height : int
        Size in points (one unit = one point, the scale of font sizes).
    colour : str
        Background colour.
    rtl : bool
        Draw mirrored, right to left.
    """

    def __init__(self, width, height, colour, rtl=False):
        """Create the figure and the full-bleed axes, with the unit equal to one point."""
        plt = _mpl()["plt"]
        self.fig = plt.figure(figsize=(width / 72, height / 72), facecolor=colour)
        self.ax = self.fig.add_axes((0, 0, 1, 1))
        self.ax.set_xlim(0, width)
        self.ax.set_ylim(0, height)
        self.ax.axis("off")
        self.width, self.rtl = width, rtl

    def box(self, x, y, w, h, fc, ec="none", lw=0.0, r=6, **kw):
        """Draw a rounded rectangle (a circle when ``r`` is half the side), mirrored under ``rtl``.

        Parameters
        ----------
        x, y, w, h : float
            Lower-left corner, width and height, in left-to-right orientation.
        fc, ec : str
            Fill and edge colours.
        lw : float
            Edge width.
        r : float
            Corner radius.
        **kw
            Passed to ``FancyBboxPatch`` (for example ``linestyle``).
        """
        x = self.width - x - w if self.rtl else x
        self.ax.add_patch(
            _mpl()["Box"](
                (x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw, **kw
            )
        )

    def dot(self, cx, cy, r, fc):
        """Draw a filled circle centred at (cx, cy), mirrored under ``rtl``.

        Parameters
        ----------
        cx, cy : float
            Centre, in left-to-right orientation.
        r : float
            Radius.
        fc : str
            Fill colour.
        """
        cx = self.width - cx if self.rtl else cx
        self.ax.add_patch(_mpl()["Circle"]((cx, cy), r, fc=fc, ec="none"))

    def hline(self, x0, x1, y, colour, lw=1.0, dash=(0, (4, 3))):
        """Draw a dashed horizontal line from ``x0`` to ``x1``, mirrored under ``rtl``."""
        if self.rtl:
            x0, x1 = self.width - x0, self.width - x1
        self.ax.plot((x0, x1), (y, y), color=colour, lw=lw, linestyle=dash, solid_capstyle="butt")

    def _put(self, x, y, s, ha, **kw):
        """Place one line of text, mirrored and marked right to left when the canvas is."""
        if self.rtl:
            # RLM first: the paragraph direction is set by the first strong character, and an
            # LRM or a Latin code at the start would otherwise lay the Hebrew sentence out left
            # to right
            x, ha, s = self.width - x, {"left": "right", "right": "left"}.get(ha, ha), "\u200f" + s
        return self.ax.text(x, y, s, ha=ha, **kw)

    def _width(self, t):
        """Return the rendered width of a text object, in points."""
        return t.get_window_extent(self.fig.canvas.get_renderer()).width * 72 / self.fig.dpi

    def text(self, x, y, s, maxw=None, ha="left", floor=0.9, **kw):
        """Write ``s`` at (x, y), measured with the renderer so it fits in ``maxw`` points.

        A text wider than ``maxw`` is shrunk, but never below ``floor`` of its nominal size (the
        floor of its context: 0.9 for body text, lower only for display titles). A text that
        would need less than that is broken into two lines at the word boundary that balances
        them, the second line below the first, and each line is shrunk only as far as the floor
        allows. A text that fits in neither way stops the drawing.

        Parameters
        ----------
        x, y : float
            Anchor point of the first line, in left-to-right orientation.
        s : str
            Text.
        maxw : float, optional
            Maximum width in points; translations differ in length and must not overflow.
        ha : str
            Horizontal alignment (``left``, ``right`` or ``center``), flipped under ``rtl``.
        floor : float
            Smallest fraction of the nominal font size the text may be shrunk to.
        **kw
            Passed to ``Axes.text``.

        Returns
        -------
        int
            Number of lines written (1, or 2 when the text was broken), so a caller can make
            room for what comes next.
        """
        t = self._put(x, y, s, ha, **kw)
        if not maxw:
            return 1
        w = self._width(t)
        if w <= maxw:
            return 1
        scale = maxw / w * 0.98
        if scale >= floor:
            t.set_fontsize(t.get_fontsize() * scale)
            print(f"  font x{scale:.2f}: {s[:60]}")  # to look at the piece
            return 1
        t.remove()
        words = s.split(" ")
        best = None
        for k in range(1, len(words)):
            pair = [" ".join(words[:k]), " ".join(words[k:])]
            probes = [self._put(x, y, line, ha, **kw) for line in pair]
            widest = max(self._width(p) for p in probes)
            for p in probes:
                p.remove()
            if best is None or widest < best[0]:
                best = (widest, pair)
        scale = min(1.0, maxw / best[0] * 0.98) if best else 0.0
        if scale < floor:
            raise SystemExit(f"text does not fit in {maxw} points, even in two lines: {s}")
        size = kw["fontsize"] * scale
        for n, line in enumerate(best[1]):
            self._put(x, y - n * size * 1.2, line, ha, **{**kw, "fontsize": size})
        print(f"  two lines x{scale:.2f}: {s[:60]}")
        return 2

    def save(self, name, colour):
        """Write the SVG into ``OUT`` with no date in the metadata and close the figure."""
        self.fig.savefig(OUT / name, facecolor=colour, metadata={"Date": None})
        _mpl()["plt"].close(self.fig)


def icon(cv, x, y, s, t):
    """Draw the project mark: three dashed bars (the series the claim presupposes) on a baseline.

    Parameters
    ----------
    cv : Canvas
        Target canvas.
    x, y : float
        Lower-left corner.
    s : float
        Side of the square.
    t : dict
        Theme colours.
    """
    cv.box(x, y, s, s, t["card"], t["line"], 1.5, r=s * 0.18)
    for k, frac in enumerate((0.26, 0.44, 0.62)):
        cv.box(
            x + s * (0.20 + 0.22 * k),
            y + s * 0.20,
            s * 0.15,
            s * frac,
            "none",
            t["warn"],
            1.6,
            r=s * 0.02,
            linestyle=(0, (3, 2)),
        )
    cv.box(x + s * 0.14, y + s * 0.16, s * 0.72, s * 0.03, t["accent"], r=1)


def banner(lg, theme, t, d):
    """Draw the README banner for one language and one theme.

    Parameters
    ----------
    lg : str
        Language code (key of ``TEXTS``).
    theme : str
        Theme name (goes into the file name).
    t : dict
        Theme colours.
    d : dict
        Output of ``dados()``.
    """
    L = TEXTS[lg]
    cv = Canvas(1280, 216, t["bg"], L["rtl"])
    icon(cv, 64, 46, 128, t)
    title, sub, thesis, foot = L["banner"]
    fmt = {
        "d": d["instruments_disqualified"],
        "n": d["instruments_audited"],
        "p": d["controls_passed"],
        "c": d["controls"],
        "k": d["article_numbers"],
    }
    cv.text(232, 152, title, 990, floor=0.8, color=t["ink"], fontsize=34, fontweight="bold")
    cv.text(232, 108, sub, 990, color=t["ink"], fontsize=22)
    cv.text(232, 64, thesis.format(**fmt), 990, color=t["accent"], fontsize=17)
    cv.text(232, 26, foot.format(**fmt), 990, color=t["muted"], fontsize=14)
    cv.save(f"banner-{lg}-{theme}.svg", t["bg"])


def card(cv, x, y, t, label, title, label_colour=None):
    """Draw the frame of one finding card (600 x 300) with its source line and statement.

    Parameters
    ----------
    cv : Canvas
        Target canvas.
    x, y : float
        Lower-left corner of the card.
    t : dict
        Theme colours.
    label, title : str
        Small-caps source line and the card's statement.
    label_colour : str, optional
        Colour of the source line (default: the accent colour).
    """
    cv.box(x, y, 600, 300, t["card"], t["line"], 1.4, r=14)
    cv.text(
        x + 28,
        y + 262,
        label,
        544,
        color=label_colour or t["accent"],
        fontsize=13,
        fontweight="bold",
    )
    cv.text(x + 28, y + 228, title, 544, color=t["ink"], fontsize=19, fontweight="bold")


def card_audit(cv, x, y, t, L, d):
    """Card (a): six of six instruments disqualified, with the instrument names.

    Parameters
    ----------
    cv : Canvas
        Target canvas.
    x, y : float
        Lower-left corner of the card.
    t : dict
        Theme colours.
    L : dict
        Entry of ``TEXTS``.
    d : dict
        Output of ``dados()``.
    """
    card(cv, x, y, t, *L["a"])
    big = L["big"].format(a=d["instruments_disqualified"], b=d["instruments_audited"])
    cv.text(x + 28, y + 150, big, 330, color=t["warn"], fontsize=44, fontweight="bold")
    cv.text(x + 28, y + 122, L["a_sub"], 544, color=t["ink"], fontsize=15)
    for k, (ident, _probe, _text) in enumerate(d["instruments"]):
        cx, cy = x + 28 + (k % 3) * 184, y + 80 - (k // 3) * 36
        cv.box(cx, cy, 176, 28, t["bg"], t["line"], 1.0, r=7)
        cv.text(cx + 12, cy + 8, "×", color=t["warn"], fontsize=14, fontweight="bold")
        cv.text(cx + 32, cy + 8, INSTRUMENT_NAMES[ident], 136, color=t["ink"], fontsize=12)
    cv.text(x + 28, y + 14, L["a_foot"], 544, color=t["muted"], fontsize=12)


def card_controls(cv, x, y, t, L, d):
    """Card (b): ten of ten controls passed and the pre-release vocabulary probe.

    Parameters
    ----------
    cv : Canvas
        Target canvas.
    x, y : float
        Lower-left corner of the card.
    t : dict
        Theme colours.
    L : dict
        Entry of ``TEXTS``.
    d : dict
        Output of ``dados()``.
    """
    card(cv, x, y, t, *L["b"])
    big = L["big"].format(a=d["controls_passed"], b=d["controls"])
    cv.text(x + 28, y + 150, big, 330, color=t["accent2"], fontsize=44, fontweight="bold")
    cv.text(x + 28, y + 122, L["b_sub"], 544, color=t["ink"], fontsize=15)
    for k in range(d["controls"]):
        colour = t["accent2"] if k < d["controls_passed"] else t["warn"]
        cv.dot(x + 38 + k * 30, y + 94, 10, colour)
    row = L["b_row"].format(q=d["prerelease_queries"], m=d["prerelease_match"])
    cv.text(x + 28, y + 52, row, 544, color=t["ink"], fontsize=14)
    cv.text(x + 28, y + 14, L["b_foot"], 544, color=t["muted"], fontsize=12)


def card_matches(cv, x, y, t, L, d, lang):
    """Card (c): filings screened by class and the human adjudication queue.

    Parameters
    ----------
    cv : Canvas
        Target canvas.
    x, y : float
        Lower-left corner of the card.
    t : dict
        Theme colours.
    L : dict
        Entry of ``TEXTS``.
    d : dict
        Output of ``dados()``.
    lang : dict
        Entry of ``TEXTS`` (for number formatting).
    """
    card(cv, x, y, t, *L["c"])
    cv.text(
        x + 28,
        y + 186,
        L["c_total"].format(n=num(d["screened"], 0, lang)),
        544,
        color=t["ink"],
        fontsize=22,
        fontweight="bold",
    )
    total, cursor = sum(d["by_class"].values()), x + 28
    for k, cls in enumerate(CLASSES):
        w = 544 * d["by_class"][cls] / total
        cv.box(cursor, y + 142, w - 2, 26, t["series"][k], r=4)
        cv.text(
            cursor + (w - 2) / 2,
            y + 149,
            str(d["by_class"][cls]),
            ha="center",
            color="#FFFFFF",
            fontsize=14,
            fontweight="bold",
        )
        cursor += w
    for k, cls in enumerate(L["c_classes"]):
        lx = x + 28 + k * 184
        cv.box(lx, y + 111, 12, 12, t["series"][k], r=3)
        cv.text(lx + 18, y + 111, cls, 160, color=t["muted"], fontsize=11)
    queue = L["c_queue"].format(q=d["queue"], o=d["organizations"])
    cv.text(x + 28, y + 74, queue, 544, color=t["ink"], fontsize=16, fontweight="bold")
    cv.text(x + 28, y + 50, L["c_note"], 544, color=t["muted"], fontsize=12)
    cv.text(x + 28, y + 14, L["c_foot"], 544, color=t["muted"], fontsize=12)


def card_exploratory(cv, x, y, t, L, d, lang):
    """Card (d): the exploratory source-code contrast, labelled as exploratory.

    Parameters
    ----------
    cv : Canvas
        Target canvas.
    x, y : float
        Lower-left corner of the card.
    t : dict
        Theme colours.
    L : dict
        Entry of ``TEXTS``.
    d : dict
        Output of ``dados()``.
    lang : dict
        Entry of ``TEXTS`` (for number formatting).
    """
    card(cv, x, y, t, *L["d"], label_colour=t["warn"])
    with_verb, with_yield, without, without_yield, p = d["release"]
    rows = (
        L["d_rows"][0].format(n=d["source_code_filings"], q=d["queue"]),
        L["d_rows"][1].format(a=with_yield, b=with_verb),
        L["d_rows"][2].format(c=without_yield, d=without),
    )
    lower = 0  # extra room taken by a row that had to be broken into two lines
    for k, row in enumerate(rows):
        lines = cv.text(x + 28, y + 184 - k * 40 - lower, row, 544, color=t["ink"], fontsize=15)
        lower += (lines - 1) * 4
    cv.text(
        x + 28,
        y + 62,
        L["d_p"].format(p=num(p, 2, lang)),
        544,
        color=t["warn"],
        fontsize=17,
        fontweight="bold",
    )
    cv.text(x + 28, y + 14, L["d_foot"], 544, color=t["muted"], fontsize=12)


def findings(lg, theme, t, d):
    """Draw the four finding cards (2 x 2) for one language and one theme.

    Parameters
    ----------
    lg : str
        Language code (key of ``TEXTS``).
    theme : str
        Theme name (goes into the file name).
    t : dict
        Theme colours.
    d : dict
        Output of ``dados()``.
    """
    L = TEXTS[lg]
    cv = Canvas(1280, 660, t["bg"], L["rtl"])
    card_audit(cv, 30, 340, t, L, d)
    card_controls(cv, 650, 340, t, L, d)
    card_matches(cv, 30, 20, t, L, d, L)
    card_exploratory(cv, 650, 20, t, L, d, L)
    cv.save(f"findings-{lg}-{theme}.svg", t["bg"])


def results(lg, theme, t, d):
    """Draw the audit figure: failed criteria of each instrument, probe and text readings.

    Parameters
    ----------
    lg : str
        Language code (key of ``TEXTS``).
    theme : str
        Theme name (goes into the file name).
    t : dict
        Theme colours.
    d : dict
        Output of ``dados()``.
    """
    L = TEXTS[lg]
    cv = Canvas(1280, 470, t["bg"], L["rtl"])
    cv.box(30, 16, 1220, 438, t["card"], t["line"], 1.4, r=14)
    cv.text(58, 418, L["r_label"], 1160, color=t["accent"], fontsize=13, fontweight="bold")
    cv.text(58, 386, L["r_title"], 1160, color=t["ink"], fontsize=19, fontweight="bold")
    gx, pitch, top = 290, 56, 330
    for j, code in enumerate(d["criteria"]):
        cv.text(
            gx + j * pitch + pitch / 2,
            top + 18,
            code,
            ha="center",
            color=t["muted"],
            fontsize=13,
            fontweight="bold",
        )
    for i, (ident, probe, text) in enumerate(d["instruments"]):
        yy = top - 8 - i * 40
        cv.text(
            58, yy + 4, INSTRUMENT_NAMES[ident], 220, color=t["ink"], fontsize=14, fontweight="bold"
        )
        cv.hline(58, gx + pitch * len(d["criteria"]), yy - 12, t["line"], 0.8, (0, (1, 0)))
        for j, code in enumerate(d["criteria"]):
            cx = gx + j * pitch + pitch / 2
            for off, failed in ((-9, code in probe), (9, code in text)):
                cv.dot(cx + off * 0.9, yy + 9, 6.5, t["warn"] if failed else t["line"])
    lower = 0  # a gloss broken into two lines pushes the next ones down by one line
    for j, gloss in enumerate(L["criteria"]):
        yy = top + 6 - j * 30 - lower
        cv.text(776, yy, f"{d['criteria'][j]}", color=t["muted"], fontsize=12, fontweight="bold")
        lower += (cv.text(818, yy, gloss, 412, color=t["ink"], fontsize=12) - 1) * 14
    cv.dot(65, 82, 7, t["warn"])
    cv.text(80, 77, L["r_fail"], 200, color=t["muted"], fontsize=12)
    cv.dot(297, 82, 7, t["line"])
    cv.text(312, 77, L["r_ok"], 200, color=t["muted"], fontsize=12)
    cv.text(520, 77, L["r_cell"], 700, color=t["muted"], fontsize=12)
    cv.text(58, 36, L["r_foot"], 1160, color=t["muted"], fontsize=12)
    cv.save(f"results-{lg}-{theme}.svg", t["bg"])


def dark_lockup():
    """Derive ``lab-lockup-dark.png`` from the light original: black strokes take the dark ink."""
    from PIL import Image  # a matplotlib dependency; only opens the laboratory's own file

    light = Image.open(OUT / "lab-lockup-light.png").convert("RGBA")
    r, g, b = (int(THEMES["dark"]["ink"][i : i + 2], 16) for i in (1, 3, 5))
    dark = Image.new("RGBA", light.size, (r, g, b, 0))
    dark.putalpha(light.getchannel("A"))
    dark.save(OUT / "lab-lockup-dark.png", optimize=True)


def main():
    """Draw banners, cards and the audit figure in every language and theme, and the dark mark."""
    if not _mpl()["raqm"]:
        raise SystemExit("Hebrew needs matplotlib >= 3.11 (libraqm) for the order of the text")
    d = dados()
    for lg in TEXTS:
        for theme, t in THEMES.items():
            banner(lg, theme, t, d)
            findings(lg, theme, t, d)
            results(lg, theme, t, d)
    dark_lockup()
    print(f"{3 * len(TEXTS) * len(THEMES)} SVG files and 1 PNG -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
