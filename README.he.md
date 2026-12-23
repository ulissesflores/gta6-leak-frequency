<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img src="assets/brand/banner-he-light.svg" width="100%" alt="תדירות הדלפות של קוד מקור וחומר טרום־שחרור: ביקורת של הכלים שהיו מודדים אותה. 6 מתוך 6 כלים נפסלו, כל עשר בדיקות הבקרה עברו בהצלחה, תוצאה שלילית; קריטריונים מהרישום המקדים, שרשרת גיבוב SHA-256, 122 רשומות במלאי המספרים של המאמר קשורות לשדה מקור">
</picture>

<h3 dir="rtl">אף אחד מששת הכלים שנבדקו אינו מודד הדלפות של קוד מקור ושל חומר טרום־שחרור לפי כל שמונת הקריטריונים, ולכן אף אחד מהם אינו מספק סדרת נתונים לבחינת השאלה אם הדלפות כאלה נעשות תכופות יותר. החבילה הזו מכילה את הראיות החתומות, את הנתונים הקפואים שניתן לפרסם ואת הבדיקות שרצות עליהם.</h3>

<p dir="rtl"><b>מגבלות:</b> זו תוצאה שלילית על הכלים, לא הערכה של תדירות, מגמה או סיכון. 1122 מסמכי הדיווח הם התאמות של מסנן מוצהר שממתינות להכרעה אנושית; הן לא נספרו כאירועים.</p>

[![קוד: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![נתונים וטקסט: CC BY 4.0](https://img.shields.io/badge/data_%26_text-CC_BY_4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11 ומעלה](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![828 בדיקות עוברות](https://img.shields.io/badge/tests-828_passing-brightgreen.svg)](tests/)
[![CI](https://github.com/ulissesflores/gta6-leak-frequency/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/gta6-leak-frequency/actions/workflows/ci.yml)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/gta6-leak-frequency/blob/main/colab/replication.ipynb)
[![תואם REUSE](https://img.shields.io/badge/REUSE-compliant-green.svg)](REUSE.toml)
[![ניתן לשחזור: שרשרת SHA-256](https://img.shields.io/badge/reproducible-SHA--256_chain-blueviolet.svg)](SHA256SUMS)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18579/badge)](https://www.bestpractices.dev/projects/18579)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25537610-blue.svg)](https://doi.org/10.5281/zenodo.25537610)

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

<sub dir="rtl">התרגום לעברית של קובץ זה עדיין לא נבדק על ידי דובר עברית כשפת אם.</sub>

</div>

<div dir="rtl">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/findings-he-dark.svg">
  <img src="assets/brand/findings-he-light.svg" width="100%" alt="ארבעה כרטיסים. ביקורת הכלים: אף אחד מששת הכלים (EuRepoC, SEC 8-K Item 1.05, FBI IC3, Verizon DBIR, VERIS / VCDB, Advisen) אינו עומד בכל שמונת הקריטריונים. מערך הבקרות: 10 מתוך 10 בקרות עברו; 715 שאילתות טרום־שחרור, אף אחת מהן לא התאימה למקרה הידוע. התאמות של המסנן המוצהר: 2141 מסמכי דיווח נסרקו (719 בניסוח המעיד על התרחשות, 403 בלשון מסופקת, 1019 בלשון היפותטית), 1122 מסמכים מ־271 ארגונים ממתינים לבדיקה אנושית; מסמכים, לא אירועים. חקרני, לא ממצא: 63 מתוך 1122 מסמכי התור תואמים שאילתה על קוד מקור; בחיפוש v2, 1 מתוך 105 שאילתות עם פועל המציין חשיפה או פרסום, לעומת 7 מתוך 281 בלעדיו, הניבה לפחות מסמך דיווח אחד שבתחום החיפוש (המבחן המדויק של פישר, p = 0.69)">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" width="100%" alt="הקלטת מסוף: make_provenance.py --verify מאשר את חותם החבילה; אחר כך run_all.py מחשב מחדש את השרשרת החתומה, בונה מחדש את האיחוד של שלושת החיפושים, מחשב מחדש את הספירות הנגזרות, בודק את 122 רשומות המלאי, מריץ את הבדיקות, מדווח ALL STEPS PASSED, 1 skipped (input withheld) ומדפיס את חותם החבילה">
</picture>
<p align="center"><sub>הרצה אמיתית, מוקלטת ב־<a href="https://github.com/charmbracelet/vhs">vhs</a> באמצעות הסקריפטים ב־<a href="assets/demo">assets/demo</a> אחרי החותם הסופי. המסוף באנגלית בכל השפות.</sub></p>

</div>

> [!IMPORTANT]
> **ממצא.** שישה כלים מועמדים (<span dir="ltr">EuRepoC</span>, סעיף 1.05 בטופס <span dir="ltr">8-K</span> של ה־<span dir="ltr">SEC</span>, <span dir="ltr">FBI IC3</span>, <span dir="ltr">Verizon DBIR</span>, <span dir="ltr">VERIS / VCDB</span> ו־<span dir="ltr">Advisen</span>) נבדקו מול שמונה קריטריונים מהרישום המקדים, ואף אחד מהם אינו מקיים אותם: 6 מתוך 6 נפסלו, וכל פסילה מעוגנת במשפט מהתיעוד של הכלי עצמו. חיפוש בארכיון הציבורי של ה־SEC סרק 2141 מסמכי דיווח והציב 1122 מהם בתור לקריאה אנושית: התאמות של מסנן מוצהר; הן לא נספרו כאירועים. אף אחד מששת הכלים אינו מספק את סדרת הנתונים שהטענה "הדלפות כאלה נעשות תכופות יותר" מניחה, והחבילה הזו אינה בונה אותה.

> [!NOTE]
> **מצב.** גרסה 1.0.0, הוכנה ב־2026-12-22. לחבילה יש מזהה DOI משותף לכל הגרסאות [10.5281/zenodo.25537610](https://doi.org/10.5281/zenodo.25537610), שמפנה תמיד לגרסה האחרונה; שתי מהדורות המאמר נמצאות ב־[`docs/article/`](docs/article/).

> [!NOTE]
> **מחקר עצמאי.** מחקר זה אינו קשור ל־<span dir="ltr">Rockstar Games</span> או ל־<span dir="ltr">Take-Two Interactive</span>, ואינו ממומן או מאושר על ידי אחת מהן; הסימנים המסחריים שייכים לבעליהם. המאגר הזה אינו מכיל חומר שהודלף, אינו מפנה אליו ואינו מקבל אותו.

<div dir="rtl">

## המאמר

| מהדורה | קבצים ו־DOI |
|---|---|
| **אנגלית:** *Wanted: The Number Nobody Has. The GTA VI Leak and Six Instruments That Do Not Count Leaks of This Kind*, Codex Hash Research Report 2026-05 | [PDF](docs/article/wanted-the-number-nobody-has.en.pdf) · [DOCX](docs/article/wanted-the-number-nobody-has.en.docx) · DOI [10.5281/zenodo.25537775](https://doi.org/10.5281/zenodo.25537775) |
| פורטוגזית (ברזיל): *Procurado: o número que ninguém tem. O vazamento do GTA VI e seis instrumentos que não contam vazamentos desse tipo* | [PDF](docs/article/procurado-o-numero-que-ninguem-tem.pt-BR.pdf) · [DOCX](docs/article/procurado-o-numero-que-ninguem-tem.pt-BR.docx) · DOI [10.5281/zenodo.25537785](https://doi.org/10.5281/zenodo.25537785) |
| עברית: *מבוקש: המספר שאין לאף אחד. הדלפת GTA VI ושישה מכשירי מדידה שאינם סופרים הדלפות מסוג זה* (תרגום זמני של הכותרת) · ספרדית ואיטלקית | המהדורות אינן זמינות; קראו את המהדורה באנגלית |

נספח B במאמר מפרט מה מופץ ומה אינו זמין לציבור; אותו רישום, קובץ אחר קובץ, נמצא ב־[`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json).

**למה השאלה הזו.** היא נולדה מאירוע ציבורי: ב־2022-09-19 המו"ל של משחק גדול הודיע על חדירה לרשת שלו, והדוח הרבעוני של חברת האם, שהוגש ל־SEC ב־2022-11-08, מזכיר צילומים משלבי הפיתוח הראשונים של "the next Grand Theft Auto". המאמר משתמש במקרה הזה רק כמניע וכבקרה חיובית של החיפוש שלו; הוא אינו מתאר, אינו מצביע ואינו מקשר לשום חומר שהודלף, ואינו מזכיר אדם בשמו.

## מה החבילה תורמת

1. **תוצאה שלילית עם שרשרת משמורת.** שישה כלים מועמדים נבדקו מול שמונה קריטריונים מהרישום המקדים: 6 מתוך 6 נפסלו. כל קביעה מעוגנת במשפט מהתיעוד של הכלי עצמו, עם כתובת המסמך ו־SHA-256 שלו (<span dir="ltr">[`data/audit/`](data/audit/)</span>).
2. **כלי הבדיקה של הביקורת שיכול להיכשל.** כל עשר בדיקות הבקרה עברו בהצלחה, ובהן אחת שמזריקה לכלי קביעה מסוג `REAL` ואמורה לפתוח מחדש את השאלה (קוד יציאה 2), ו־715 שאילתות טרום־שחרור אינן תואמות את המקרה הידוע היחיד.
3. **ספירות שאינן אירועים.** חיפוש במסנן מוצהר בארכיון הציבורי של ה־SEC סרק 2141 מסמכי דיווח (1935 דיווחים נפרדים, לפי מספר גישה) והציב 1122 מהם (982 דיווחים), מ־271 ארגונים, בתור להכרעה אנושית. החבילה קוראת להם התאמות; איש לא הכריע בהם.
4. **חבילה שבודקת את עצמה.** שרשרת הגיבוב של ההרצה החתומה מחושבת מחדש (22 מתוך 66 עלים מקוריים מהקבצים המופצים; 44 הגיבובים האחרים מוצהרים במניפסט, ול־12 מהם יש עותק ציבורי שנבדק מול הגיבוב שלו), ו־122 רשומות במלאי המספרים של המאמר קשורות לשדה מקור (84 חושבו מחדש, 36 הועתקו מן הראיות המקוריות, 2 גיבובים חתומים).

## במבט חטוף

|  |  |
|---|---|
| מה זה | חבילת השחזור של המאמר: שרשרת גיבוב חתומה, נתונים קפואים שניתן לפרסם, רישומי ביקורת הכלים והבדיקות. כותרת המאגר: *תדירות הדלפות של קוד מקור וחומר טרום־שחרור: ביקורת של הכלים שהיו מודדים אותה* |
| שאלה | האם הדלפות של קוד מקור ושל חומר טרום־שחרור נעשות תכופות יותר? התשובה כאן: אף כלי שנבדק אינו יכול לומר |
| ביקורת | שישה כלים (<span dir="ltr">EuRepoC</span>, סעיף 1.05 בטופס <span dir="ltr">8-K</span> של ה־<span dir="ltr">SEC</span>, <span dir="ltr">FBI IC3</span>, <span dir="ltr">Verizon DBIR</span>, <span dir="ltr">VERIS / VCDB</span>, <span dir="ltr">Advisen</span>) מול 8 קריטריונים; מערך של 10 בקרות |
| חיפוש | הארכיון הציבורי של ה־SEC (EDGAR) בטקסט מלא; 25 שנים קלנדריות (2001 עד 2025); שלושה חיפושים שהאיחוד שלהם מונה 2141 דיווחים מ־332 ארגונים |
| שחזור | Python 3.11 ומעלה; כלי הבדיקה של השחזור משתמשים רק בספרייה הסטנדרטית, ו־`pytest` מריץ את הבדיקות; כמה שניות |
| לא מופץ | טקסט הרישום המקדים ו־21 קבצי עבודה חתומים נוספים (גיבוב בלבד), 3 קבצים של משפטים שהועתקו כלשונם מדיווחים שעשויים להזכיר אנשים, קובצי המאמר של ההרצה החתומה (הוחלפו במהדורות שב־`docs/article/`), מסמכים של צדדים שלישיים; 12 קבצים חתומים יוצאים רק כעותקים שפרטים מזהים הוסרו מהם, ושמות הקבצים של המסמכים מוחלפים במזהים אטומים; ראו [`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json) |

## התחלה מהירה

בסביבת Python 3.11 ומעלה:

<div dir="ltr">

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes --no-deps -r requirements.lock
python run_all.py
```

</div>

הפלט הצפוי (הזמן משתנה; המערכת מדלגת על שלב הסריקה כי הוא דורש קובץ שהחבילה הזו אינה מפיצה; ערך הגיבוב של השרשרת בגרסה זו נמצא גם ב־[`output/provenance.json`](output/provenance.json)):

<div dir="ltr">

```text
[PASS   ] hash chain: chain verified: 22 of 66 leaves recomputed from files, 12 redacted (public copy verified, sealed hash affirmed), 32 affirmed by the manifest only (withheld); 9 stages -> ROOT fd466cb46d27... -> chain_head 32b77f551752...
[PASS   ] redacted copies: redaction verified: 13 copies
[PASS   ] union of the rounds: union of the three rounds identical, byte for byte, to the frozen union
[SKIPPED] screening index: needs the withheld screening file (pass --triage PATH)
[PASS   ] recomputed results: recomputed results identical to output/recomputed-results.json
[PASS   ] paper numbers: paper numbers: 122 of 122 hold ({'recomputed': 84, 'transcribed': 36, 'sealed': 2})
[PASS   ] tests: 828 passed, 1 skipped in <seconds>s
ALL STEPS PASSED, 1 skipped (input withheld)
provenance verified: 75 files, chain_hash 85dcac0741eaf190ae7181ae8432d0aba7ab0c5a80070550cae9971a80ca8e29
```

</div>

כדי לבדוק רק את החותם (הספרייה הסטנדרטית, שניות): <span dir="ltr">`python3 -I make_provenance.py --verify`</span>.

בלי התקנה מקומית: [`colab/replication.ipynb`](colab/replication.ipynb) משכפל את המאגר הזה ומריץ את אותה פקודה. מה ניתן ומה לא ניתן להריץ מחדש, ומדוע, מפורט ב־[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) (באנגלית).

## תוצאות

הקריטריונים שכל כלי אינו מקיים (<span dir="ltr">K1–K7b</span>), בקריאת הבדיקה ובקריאת הטקסט של המאמר (תיבה 1 במאמר). ראיה שהועתקה מן המקור: הביקורת הורצה פעם אחת, בתקופה שבה נאספו הראיות החתומות.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/results-he-dark.svg">
  <img src="assets/brand/results-he-light.svg" width="100%" alt="הקריטריונים שששת הכלים אינם מקיימים מבין שמונת הקריטריונים K1 עד K7b, בקריאת הבדיקה ובקריאת הטקסט של המאמר: EuRepoC אינו מקיים את K7; SEC 8-K Item 1.05 אינו מקיים את K5 ו־K7; FBI IC3 אינו מקיים את K4, K6 ו־K7b (ואת K7 בקריאת הטקסט); Verizon DBIR אינו מקיים את K4 ו־K6 (ואת K7 בקריאת הטקסט); VERIS / VCDB אינו מקיים את K1 ו־K4 בקריאת הבדיקה, את K4 ו־K7 בקריאת הטקסט; Advisen אינו מקיים את K3 ו־K7">
</picture>

| מדד | ערך | סוג הראיה |
|---|---|---|
| כלים שנפסלו | 6 מתוך 6 | הועתקה מן הראיות |
| בקרות המערך שעברו | 10 מתוך 10 | הועתקה מן הראיות |
| מסמכי דיווח שנסרקו (איחוד שלושת החיפושים) | 2141 בסך הכול, מהם 719 בניסוח המעיד על התרחשות, 403 בלשון מסופקת, 1019 בלשון היפותטית | חושבה מחדש |
| מסמכי דיווח בתור ההכרעה האנושית (התרחשות + ספק), ארגונים | 1122 מסמכים מ־271 ארגונים | חושבה מחדש |
| מסמכי התור שתואמים שאילתה על קוד מקור | 63 מתוך 1122 (חקרני) | חושבה מחדש |
| שאילתות שהניבו מסמך דיווח שבתחום החיפוש, עם פועל המציין חשיפה או פרסום ובלעדיו (חיפוש v2) | 1 מתוך 105 לעומת 7 מתוך 281, המבחן המדויק של פישר, p = 0.69 (חקרני) | חושבה מחדש |

לכל מספר לעיל יש רשומה ב־[`paper_numbers.json`](paper_numbers.json), הקשורה לקובץ ולשדה שמכילים אותו ונבדקת על ידי [`verify_paper_numbers.py`](verify_paper_numbers.py) ועל ידי בדיקות. מספרי `recomputed` (חושבו מחדש) נגזרים כאן מנתונים קפואים; מספרי `transcribed` (הועתקו מן הראיות) נקראים מראיה קפואה שאי אפשר להריץ מחדש בלי רשת (ראו [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)).

## מה נטען ומה לא

| נטען | לא נטען |
|---|---|
| אף אחד מששת הכלים שנבדקו אינו מקיים את 8 הקריטריונים; כל פסילה מעוגנת בתיעוד של הכלי עצמו | שששת אלה הם כל הכלים הקיימים (הרשימה מנויה ואינה ממצה), או ששמונת הקריטריונים הוחלו כולם לפני הביקורת: חלק מהשימוש בהם נרשם בתיקון מאוחר יותר |
| כלי הבדיקה של הביקורת עובר 10 מתוך 10 בקרות | שהכלי שופט רלוונטיות: המחבר הוא שקובע אם הקטע המצוטט מצדיק את הקביעה שהכלי אינו עומד בקריטריון |
| 2141 מסמכי דיווח התאימו למסנן מוצהר ו־1122 ממתינים להכרעה אנושית | שמי מהם הוא אירוע, פריצה או הדלפת קוד מקור: איש לא הכריע בהם, וכ־19.5% ממשפטי התור נושאים לשון של התדיינות (מדד לשוני עקיף שעלול להפחית או להגדיל את הספירה; שיעור החיוביים הכוזבים לא נמדד) |
| סדרת הנתונים הנדרשת לבחינת הטענה "הדלפות כאלה נעשות תכופות יותר" אינה קיימת במרחב שנבדק | שום הערכה של תדירות, מגמה או סיכון; לא מתפרסמת סדרת נתוני היארעות, ואין להסיק מסקנות מן הנתונים הגישושיים |
| הקוד המופץ מחשב מחדש את הספירות הנגזרות ובודק מדידות, גיבובים ומזהים רשומים; מהשרשרת החתומה הוא מחשב מחדש 22 מתוך 66 עלים מקוריים | שאפשר לחזור כאן על החיפוש, על הסריקה או על הביקורת: אלה ראיות קפואות, ו־36 מספרים הועתקו מהן |

**קפוא:** ההרצה החתומה `20261222T074926Z` (<span dir="ltr">ROOT `fd466cb46d27…`</span>, ראש השרשרת <span dir="ltr">`32b77f551752…`</span>), שלא נבנתה מחדש; החיפוש בארכיון ה־SEC הוא שירות שמתעדכן באופן שוטף, ולכן אותן שאילתות עשויות שלא להחזיר היום אותם דיווחים. משמעות השדות ואיך לקרוא את סיווג הדיווח (לקסיקלית, לא אירוע): [`data/README.md`](data/README.md) (באנגלית).

## שלמות

שלוש שכבות ומגבלה אחת. הבדיקות מראות עקביות פנימית; את מה שלא פורסם אי אפשר לבדוק מכאן:

1. **ההרצה החתומה.** <span dir="ltr">[`runs/`](runs/)</span> שומר את המניפסט עם שרשרת הגיבוב בת תשעת השלבים של המחקר. `verify_sealed_chain.py` מחשב מחדש כל שלב, את ה־ROOT ואת ראש השרשרת מהעלים: 22 מתוך 66 עלים מגיעים מקבצים מופצים, ו־44 הגיבובים האחרים מוצהרים במניפסט. ל־12 מהם יש עותק ציבורי, שנבדק מול הגיבוב שלו (שמות הקבצים של המסמכים הופכים למזהים אטומים, [ADR 0007](docs/adr/0007-public-copies-redact-document-names.md)); ה־32 האחרים נשמרים ללא פרסום. [`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json) מציין את הסיבה לכל אחד: 22 הם קבצי עבודה (הרישום המקדים ביניהם), 3 מכילים משפטים שהועתקו כלשונם מדיווחים שעשויים להזכיר אנשים, 4 הם קובצי המאמר של ההרצה החתומה (הוחלפו במהדורות שב־`docs/article/`), 3 אינם נחוצים כדי לחשב מספר מחדש.
2. **חותם החבילה.** [`SHA256SUMS`](SHA256SUMS) מכסה 75 קבצים (נתונים, רישומי ראיות, בדיקות, מאמתים) ו־[`output/provenance.json`](output/provenance.json) שומר את ערך הגיבוב של השרשרת שלו; <span dir="ltr">`python3 -I make_provenance.py --verify`</span> מחשב את שניהם מחדש רק עם הספרייה הסטנדרטית. האיורים וההקלטה ב־<span dir="ltr">`assets/`</span> נשארים מחוץ לחותם, כי ההקלטה מציגה את ערך הגיבוב של השרשרת.
3. **מספרים מודפסים.** [`paper_numbers.json`](paper_numbers.json) קושר את 122 הרשומות במלאי המספרים של המאמר לשדות מקור: 84 חושבו מחדש, 36 הועתקו מן הראיות (ראיה קפואה שאי אפשר להריץ מחדש בלי רשת) ו־2 גיבובים חתומים. הבדיקה משווה את המלאי לשדות האלה; ההשוואה האוטומטית לטקסט המאמר דורשת את קובץ ה־Markdown, שאינו כלול בחבילה.
4. **מגבלה.** החותמות מוכיחות שלמות, לא תאריך: לשרשרת החתומה אין חותמת זמן חיצונית (ADR [0004](docs/adr/0004-provenance-proves-integrity-not-date.md)); רק שלושת התיקונים האחרונים של הרישום המקדים (7, 8 ו־9) קיבלו חותמת זמן, ב־2026-12-22, על הגיבוב בלבד ובשני שירותים (OpenTimestamps, שהוכחותיו שלמות, עם אישור בבלוקים של ביטקוין, ו־RFC 3161), ב־<span dir="ltr">[`timestamps/`](timestamps/README.md)</span>. המחבר חותם על הקומיטים במפתח <span dir="ltr">SSH</span>; קומיטים שנוצרו ב־<span dir="ltr">GitHub</span> עשויים לשאת את החתימה של <span dir="ltr">GitHub</span>. טקסט הרישום המקדים אינו מופץ; [`docs/evidence/preregistration.json`](docs/evidence/preregistration.json) נותן את הגיבוב של הקובץ ושל הבתים שלפני כל אחד מ־6 התיקונים שלו; כדי לבדוק אותם נדרש הקובץ שלא פורסם.

## מבנה

<div dir="ltr">

```text
run_all.py, make_provenance.py  נקודת כניסה יחידה וחותם החבילה (SHA256SUMS)
verify_sealed_chain.py          מחשב מחדש את שרשרת הגיבוב של ההרצה החתומה מהקבצים המופצים
recompute_results.py            ספירות נגזרות של המאמר, מחושבות מחדש מנתונים קפואים
verify_paper_numbers.py         כל רשומה במלאי מול מקורה (paper_numbers.json)
runs/                           מניפסט ההרצה החתומה: שרשרת הגיבוב של המחקר
data/frozen/                    תוצאות החיפוש וסיכומי הסריקה (עותקים שפרטים מזהים הוסרו מהם)
data/derived/                   אינדקס סריקה בלי משפטים, נגזר מקובץ שאינו מופץ
data/audit/                     רישומי ביקורת הכלים, ספירת VCDB ובדיקות ה־recall
data/README.md                  מילון נתונים: מה כל קובץ ואיך לקרוא את סיווג הדיווח
timestamps/                     חותמות זמן ציבוריות של תיקונים 7, 8 ו־9 (גיבובים בלבד) ואיך לאמת אותן
scripts/, tools/                הסקריפטים החתומים שמופצים (בית אחר בית, אחד שפרטים מזהים הוסרו ממנו) ועטיפת בדיקת השרשרת; מחלץ אינדקס הסריקה וכלי הסרת הפרטים המזהים
docs/evidence/                  רישום העלים החתומים, העותקים שפרטים מזהים הוסרו מהם וגיבובי הקידומות של הרישום המקדים
docs/adr/                       החלטות, אחת בכל קובץ
docs/community/                 קוד התנהגות ומדריך תרומה בארבע שפות נוספות
docs/code-reference.md          מטרה, קלטים, פלטים, מחבר ורישיון של כל סקריפט
output/                         איורים, טבלאות, תוצאות שחושבו מחדש, דוח השרשרת, חותם החבילה
tests/                          שתי בדיקות לכל רשומה במלאי, בקרות שליליות, העץ הציבורי, נתוני הקלט של איורי ה־README
colab/                          מחברת שחזור
assets/                         איורי ה־README שצוירו בקוד (brand/make_brand.py), סמל המעבדה, ההקלטה (demo/)
```

</div>

התיעוד והקוד החדש באנגלית. הראיות החתומות הן בחלקן בפורטוגזית ואינן מתורגמות: תרגומן היה משנה את ערכי הגיבוב שלהן.

## מחבר

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

<span dir="ltr">**Carlos Ulisses Flores**</span> — CTO וחוקר ראשי, <span dir="ltr">Codex Hash Research Laboratory</span>, סאו פאולו, ברזיל.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![אתר](https://img.shields.io/badge/web-ulissesflores.com-black.svg)](https://ulissesflores.com) ·
[העמוד של מאגר זה](https://ulissesflores.com/he/repositorios/gta6-leak-frequency)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](https://lattes.cnpq.br/6905246706890561)

## ציטוט

צטטו את החבילה לפי מזהה ה־DOI המשותף לכל הגרסאות, שמפנה תמיד לגרסה האחרונה:

<div dir="ltr">

```bibtex
@dataset{flores_gta6_leak_frequency,
  author    = {Flores, Carlos Ulisses},
  title     = {Frequency of source-code and pre-release leaks: an audit of the instruments that would measure it (replication package)},
  year      = {2026},
  version   = {1.0.0},
  doi       = {10.5281/zenodo.25537610},
  url       = {https://github.com/ulissesflores/gta6-leak-frequency}
}
```

</div>

כל גרסה שומרת גם DOI של הגרסה, כדי לצטט מצב מדויק (למועמדת הגרסה הראשונה יש [10.5281/zenodo.25537611](https://doi.org/10.5281/zenodo.25537611)). לכל מהדורה של המאמר יש DOI משלה: אנגלית [10.5281/zenodo.25537775](https://doi.org/10.5281/zenodo.25537775), פורטוגזית [10.5281/zenodo.25537785](https://doi.org/10.5281/zenodo.25537785); ראו [`CITATION.cff`](CITATION.cff).

## איך לתרום

דוחות שחזור, בדיקה חוזרת של מקורות ותיקוני מאמתים מתקבלים בברכה: ראו [`CONTRIBUTING.md`](CONTRIBUTING.md) (באנגלית; גם ב־[Português](docs/community/CONTRIBUTING.pt-BR.md), [Español](docs/community/CONTRIBUTING.es.md), [Italiano](docs/community/CONTRIBUTING.it.md) ו־[עברית](docs/community/CONTRIBUTING.he.md)). ההשתתפות כפופה ל[קוד ההתנהגות](docs/community/CODE_OF_CONDUCT.he.md); דיווחי אבטחה, פרטיות והתנהגות עוברים בטופס הפרטי שמוזכר ב־[`SECURITY.md`](SECURITY.md).

## רישיון

קוד: Apache-2.0 ([`LICENSE`](LICENSE), [`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt)). נתונים, טקסט ואיורים: CC BY 4.0 ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)), למעט חומר של צד שלישי המפורט ב־[`NOTICE`](NOTICE). סמל ה־Codex Hash Research Laboratory (`assets/brand/lab-lockup-*.png`) אינו מכוסה באף אחד מהרישיונות. ראו [`NOTICE`](NOTICE) ואת פירוט הרישיונות לכל קובץ ב־[`REUSE.toml`](REUSE.toml).

## מקורות עוגן

העבודות שעליהן נשענת הביקורת. הרשימה המלאה נמצאת במאמר.

<div dir="ltr">

- Avanzi, B., Tan, X., Taylor, G., & Wong, B. (2025). On the evolution of data breach reporting patterns and frequency in the United States: A cross-state analysis. *North American Actuarial Journal, 29*(4), 833–864. https://doi.org/10.1080/10920277.2025.2457491
- Edwards, B., Hofmeyr, S., & Forrest, S. (2016). Hype and heavy tails: A closer look at data breaches. *Journal of Cybersecurity, 2*(1). https://doi.org/10.1093/cybsec/tyw003
- Kostyuk, N., Lee, K., & Lindsay, J. (2026). Coding conflict: Bias and visibility in cyber-incident data construction. *International Studies Quarterly, 70*(4), article sqag080. https://doi.org/10.1093/isq/sqag080
- Rethlefsen, M. L., Kirtley, S., Waffenschmidt, S., Ayala, A. P., Moher, D., Page, M. J., Koffel, J. B., & PRISMA-S Group. (2021). PRISMA-S: An extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews. *Systematic Reviews, 10*, Article 39. https://doi.org/10.1186/s13643-020-01542-z
- Take-Two Interactive Software, Inc. (2022). *Form 10-Q: Quarterly report for the quarterly period ended September 30, 2022* (accession no. 0001628280-22-028716). U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/946581/000162828022028716/ttwo-20220930.htm
- van den Akker, O. R., Weston, S. J., Campbell, L., Chopik, W. J., Damian, R. I., Davis-Kean, P. E., Hall, A. N., Kosie, J. E., Kruse, E., Olsen, J., Ritchie, S. J., Valentine, K. D., van 't Veer, A. E., & Bakker, M. (2021). Preregistration of secondary data analysis: A template and tutorial. *Meta-Psychology, 5*. https://doi.org/10.15626/MP.2020.2625
- Vićić, J., Baram, G., & Gartzke, E. (2026). What lurks beneath the tip of the iceberg? Exploring the "missingness" problem in cyber events data. *International Interactions, 52*(2), 185–212. https://doi.org/10.1080/03050629.2026.2625714
- Woods, D. W., & Böhme, R. (2021). SoK: Quantifying cyber risk. *2021 IEEE Symposium on Security and Privacy*. https://doi.org/10.1109/sp40001.2021.00053

</div>

</div>
