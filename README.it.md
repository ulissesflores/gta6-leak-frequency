<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img src="assets/brand/banner-it-light.svg" width="100%" alt="Frequenza delle fughe di codice sorgente e di materiale pre-rilascio: un audit degli strumenti che la misurerebbero. 6 su 6 strumenti squalificati, 10 su 10 controlli superati, un risultato negativo; criteri preregistrati, catena di hash SHA-256, 122 numeri dell'articolo legati alla fonte">
</picture>

<h3>Nessuno strumento sottoposto ad audit conta le fughe di codice sorgente e di materiale pre-rilascio, quindi non esiste una serie di dati che consenta di verificare l'affermazione che tali fughe siano sempre più frequenti. Questo pacchetto raccoglie l'evidenza sigillata, i dati congelati che si possono pubblicare e tutte le verifiche, così non dovete fidarvi della parola dell'autore.</h3>

<p><b>Limiti:</b> questo è un risultato negativo sugli strumenti, non una stima di frequenza, tendenza o rischio. I 1122 documenti soddisfano i criteri del filtro dichiarato e sono in attesa di valutazione umana; non sono stati conteggiati come incidenti.</p>

[![Codice: Apache-2.0](https://img.shields.io/badge/codice-Apache--2.0-blue.svg)](LICENSE)
[![Dati e testo: CC BY 4.0](https://img.shields.io/badge/dati_e_testo-CC_BY_4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11 o successivo](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![829 test superati](https://img.shields.io/badge/test-829_passing-brightgreen.svg)](tests/)
[![CI](https://github.com/ulissesflores/gta6-leak-frequency/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/gta6-leak-frequency/actions/workflows/ci.yml)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/gta6-leak-frequency/blob/main/colab/replication.ipynb)
[![Conforme a REUSE](https://img.shields.io/badge/REUSE-compliant-green.svg)](REUSE.toml)
[![Riproducibile: catena SHA-256](https://img.shields.io/badge/riproducibile-SHA--256_chain-blueviolet.svg)](SHA256SUMS)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18579/badge)](https://www.bestpractices.dev/projects/18579)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25537610-blue.svg)](https://doi.org/10.5281/zenodo.25537610)

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

<sub>Questa traduzione non è stata rivista da un madrelingua.</sub>

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/findings-it-dark.svg">
  <img src="assets/brand/findings-it-light.svg" width="100%" alt="Quattro schede. Audit degli strumenti: nessuno dei sei strumenti (EuRepoC, SEC 8-K Item 1.05, FBI IC3, Verizon DBIR, VERIS / VCDB, Advisen) soddisfa tutti e otto i criteri. Batteria di controlli: 10 su 10 controlli superati; nessuna delle 715 interrogazioni pre-rilascio ha individuato il caso noto. Corrispondenze del filtro dichiarato: 2141 documenti vagliati (719 con formulazioni che indicano un evento avvenuto o in corso, 403 con formulazioni dubitative, 1019 con formulazioni ipotetiche), 1122 in attesa di valutazione umana, da 271 organizzazioni; documenti, non incidenti. Esplorativo, non è un risultato: 63 su 1122 documenti della coda corrispondono a un'interrogazione sul codice sorgente; 1 su 105 interrogazioni con verbo di divulgazione, contro 7 su 281 senza, hanno restituito almeno un documento (test esatto di Fisher, p = 0,69)">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" width="100%" alt="Registrazione del terminale: make_provenance.py --verify conferma il sigillo del pacchetto; poi run_all.py ricalcola la catena sigillata, ricostruisce l'unione delle tre ricerche, ricalcola ogni conteggio, verifica i 122 numeri dell'articolo, esegue i test e termina con ALL STEPS PASSED, 1 skipped (input withheld)">
</picture>
<p align="center"><sub>Esecuzione reale, registrata con <a href="https://github.com/charmbracelet/vhs">vhs</a> dagli script in <a href="assets/demo">assets/demo</a> dopo il sigillo finale. Il terminale è in inglese in tutte le lingue.</sub></p>

> [!IMPORTANT]
> **Risultato.** Sei strumenti candidati (EuRepoC, Item 1.05 del Form 8-K della SEC, FBI IC3, Verizon DBIR, VERIS / VCDB e Advisen) sono stati sottoposti ad audit rispetto a otto criteri della preregistrazione, e nessuno li soddisfa: 6 su 6 squalificati, ogni squalifica ancorata a una frase della documentazione dello strumento stesso. Tutti e dieci i controlli della batteria sono stati superati, e 715 interrogazioni pre-rilascio non corrispondono, in un test locale, all'unico caso noto. Una ricerca nell'archivio pubblico della SEC ha vagliato 2141 documenti (1935 depositi distinti) e ne ha messi 1122 (982 depositi), di 271 organizzazioni, in una coda per la lettura umana: corrispondenze di un filtro dichiarato, non conteggiate come incidenti. La serie temporale presupposta dall'affermazione secondo cui tali fughe sono sempre più frequenti non esiste nello spazio sottoposto ad audit, e questo pacchetto non ne costruisce una.

> [!NOTE]
> **Stato.** Versione 1.0.0, preparata il 2026-12-22. Il pacchetto ha il DOI concettuale [10.5281/zenodo.25537610](https://doi.org/10.5281/zenodo.25537610), che rimanda sempre alla versione più recente; le due edizioni dell'articolo sono in [`docs/article/`](docs/article/).

> [!NOTE]
> **Studio indipendente.** Questo studio non è affiliato a Rockstar Games o a Take-Two Interactive, né da esse sponsorizzato o approvato; i marchi appartengono ai rispettivi proprietari. Questo repository non contiene materiale trafugato, non rimanda a esso e non lo accetta.

## L'articolo

| Edizione | File e DOI |
|---|---|
| **Inglese:** *Wanted: The Number Nobody Has. The GTA VI Leak and Six Instruments That Do Not Count Leaks of This Kind*, Codex Hash Research Report 2026-05 | [PDF](docs/article/wanted-the-number-nobody-has.en.pdf) · [DOCX](docs/article/wanted-the-number-nobody-has.en.docx) · DOI [10.5281/zenodo.25537775](https://doi.org/10.5281/zenodo.25537775) |
| Portoghese (Brasile): *Procurado: o número que ninguém tem. O vazamento do GTA VI e seis instrumentos que não contam vazamentos desse tipo* | [PDF](docs/article/procurado-o-numero-que-ninguem-tem.pt-BR.pdf) · [DOCX](docs/article/procurado-o-numero-que-ninguem-tem.pt-BR.docx) · DOI [10.5281/zenodo.25537785](https://doi.org/10.5281/zenodo.25537785) |
| Italiano: *Ricercato: il numero che nessuno ha. La fuga di GTA VI e sei strumenti che non contano fughe di questo tipo* (traduzione provvisoria del titolo) · spagnolo ed ebraico | Edizioni non disponibili; leggete l'edizione inglese |

L'Appendice B dell'articolo elenca ciò che viene distribuito e ciò che non viene reso pubblico; lo stesso registro, file per file, è in [`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json).

**Perché questa domanda.** Nasce da un fatto pubblico: il 2022-09-19 l'editore di un grande videogioco ha dichiarato un'intrusione nella propria rete, e la relazione trimestrale della sua capogruppo, depositata presso la SEC il 2022-11-08, cita filmati dei primi sviluppi del "prossimo Grand Theft Auto". L'articolo usa quel caso solo come motivazione e come controllo positivo della propria ricerca; non descrive, non indica né collega alcun materiale trapelato, e non nomina nessuna persona.

## Che cosa apporta questo pacchetto

1. **Un risultato negativo con una catena di custodia documentata.** Sei strumenti candidati sottoposti ad audit rispetto a otto criteri della preregistrazione: 6 su 6 squalificati. Ogni verdetto è ancorato a una frase della documentazione dello strumento stesso, con l'indirizzo e lo SHA-256 del documento ([`data/audit/`](data/audit/)).
2. **Uno strumento di verifica dell'audit che può fallire.** 10 su 10 controlli sono superati, tra cui uno che inietta un verdetto `REAL` in uno strumento e deve riaprire la questione (codice di uscita 2), e 715 interrogazioni pre-rilascio non corrispondono all'unico caso noto.
3. **Conteggi che non sono incidenti.** Una ricerca per filtro dichiarato nell'archivio pubblico della SEC ha vagliato 2141 documenti (1935 depositi distinti) e ne ha messi 1122 (982 depositi), di 271 organizzazioni, in una coda di valutazione umana. Il pacchetto li chiama corrispondenze; nessuno li ha valutati.
4. **Un pacchetto che si verifica da solo.** La catena di hash dell'esecuzione sigillata viene ricalcolata dai file distribuiti (22 foglie su 66 dai file distribuiti e 12 da copie pubbliche con dati identificativi oscurati; le altre 32 hanno hash dichiarati dal manifest e non verificabili localmente), e 122 numeri dell'articolo sono legati a un file sorgente (84 ricalcolati, 36 trascritti dalle evidenze documentali, 2 hash sigillati).

## In sintesi

|  |  |
|---|---|
| Che cos'è | Pacchetto di replicazione dell'articolo: catena di hash sigillata, dati congelati che si possono pubblicare, registri dell'audit degli strumenti e le verifiche. Titolo del repository: *Frequenza delle fughe di codice sorgente e di materiale pre-rilascio: un audit degli strumenti che la misurerebbero* |
| Domanda | Le fughe di codice sorgente e di materiale pre-rilascio sono sempre più frequenti? La risposta qui: nessuno strumento sottoposto ad audit può dirlo |
| Audit | Sei strumenti (EuRepoC, Item 1.05 del Form 8-K della SEC, FBI IC3, Verizon DBIR, VERIS / VCDB, Advisen) rispetto a 8 criteri; una batteria di 10 controlli |
| Ricerca | Archivio pubblico a testo integrale della SEC (EDGAR); 25 anni solari (dal 2001 al 2025); tre ricerche la cui unione ha 2141 documenti di 332 organizzazioni |
| Replicare | Python 3.11 o successivo; il codice dello studio usa solo la libreria standard e `pytest` esegue i test; pochi secondi |
| Non distribuito | Il testo della preregistrazione e altri 21 file sigillati di lavoro (solo l'hash), 3 file di frasi letterali di documenti che possono nominare persone, i file dell'articolo dell'esecuzione sigillata (sostituiti dalle edizioni in `docs/article/`), documenti di terzi; 12 file sigillati sono distribuiti esclusivamente sotto forma di copie con dati identificativi oscurati, con i nomi di file dei documenti sostituiti da identificatori opachi; vedi [`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json) |

## Avvio rapido

In un ambiente con Python 3.11 o successivo:

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes --no-deps -r requirements.lock
python run_all.py
```

Output atteso (il tempo varia; la fase di selezione viene omessa perché richiede un file che questo pacchetto non distribuisce; l'hash di catena di questa versione è anche in [`output/provenance.json`](output/provenance.json)):

```text
[PASS   ] hash chain: chain verified: 22 of 66 leaves recomputed from files, 12 redacted (public copy verified, sealed hash affirmed), 32 affirmed by the manifest only (withheld); 9 stages -> ROOT fd466cb46d27... -> chain_head 32b77f551752...
[PASS   ] redacted copies: redaction verified: 13 copies
[PASS   ] union of the rounds: union of the three rounds identical, byte for byte, to the frozen union
[SKIPPED] screening index: needs the withheld screening file (pass --triage PATH)
[PASS   ] recomputed results: recomputed results identical to output/recomputed-results.json
[PASS   ] paper numbers: paper numbers: 122 of 122 hold ({'recomputed': 84, 'transcribed': 36, 'sealed': 2})
[PASS   ] tests: 829 passed in <seconds>s
ALL STEPS PASSED, 1 skipped (input withheld)
provenance verified: 75 files, chain_hash 85dcac0741eaf190ae7181ae8432d0aba7ab0c5a80070550cae9971a80ca8e29
```

Per verificare solo il sigillo (libreria standard, secondi): `python3 -I make_provenance.py --verify`.

Senza configurare un ambiente locale: [`colab/replication.ipynb`](colab/replication.ipynb) clona questo repository ed esegue lo stesso comando. Ciò che si può e non si può rifare, e perché, è in [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) (in inglese).

## Risultati

Criteri non soddisfatti da ciascuno strumento (K1-K7b), nella lettura della sonda e nella lettura del testo dell'articolo (Riquadro 1 dell'articolo). Evidenza trascritta: l'audit è stato eseguito una volta, nel periodo in cui sono state prodotte le evidenze sigillate.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/results-it-dark.svg">
  <img src="assets/brand/results-it-light.svg" width="100%" alt="Criteri non soddisfatti dai sei strumenti tra gli otto criteri K1-K7b, nella lettura della sonda e nella lettura del testo dell'articolo: EuRepoC non soddisfa K7; SEC 8-K Item 1.05 non soddisfa K5 e K7; FBI IC3 non soddisfa K4, K6 e K7b (e K7 nella lettura del testo); Verizon DBIR non soddisfa K4 e K6 (e K7 nella lettura del testo); VERIS / VCDB non soddisfa K1 e K4 nella lettura della sonda, K4 e K7 nella lettura del testo; Advisen non soddisfa K3 e K7">
</picture>

| Misura | Valore | Classe di evidenza |
|---|---|---|
| Strumenti squalificati | 6 su 6 | trascritta |
| Controlli della batteria superati | 10 su 10 | trascritta |
| Documenti vagliati (unione delle tre ricerche) | 2141: 719 con formulazioni che indicano un evento avvenuto o in corso, 403 con formulazioni dubitative, 1019 con formulazioni ipotetiche | ricalcolata |
| Documenti nella coda di valutazione umana (accadimento + dubbio), organizzazioni | 1122 documenti di 271 organizzazioni | ricalcolata |
| Documenti della coda che corrispondono a un'interrogazione sul codice sorgente | 63 su 1122 (esplorativo) | ricalcolata |
| Interrogazioni che hanno restituito almeno un documento, con e senza verbo di divulgazione (ricerca v2) | 1 su 105 contro 7 su 281, test esatto di Fisher, p = 0,69 (esplorativo) | ricalcolata |

Ogni numero qui sopra è una voce di [`paper_numbers.json`](paper_numbers.json), legata al file e al campo che lo contengono e verificata da [`verify_paper_numbers.py`](verify_paper_numbers.py) e da test. I numeri `recomputed` (ricalcolati) sono derivati qui da dati congelati; i `transcribed` (trascritti) sono letti da evidenza congelata che non si può rifare offline (vedi [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)).

## Che cosa si afferma e che cosa no

| Affermato | Non affermato |
|---|---|
| Nessuno dei sei strumenti sottoposti ad audit soddisfa gli 8 criteri; ogni squalifica è ancorata alla documentazione dello strumento stesso | Che questi sei siano tutti gli strumenti esistenti (l'elenco è esplicito ma non esaustivo), o che tutti e otto i criteri siano stati applicati prima dell'audit: parte del loro uso è stata registrata da un emendamento successivo |
| Lo strumento di verifica dell'audit supera 10 su 10 controlli | Che lo strumento giudichi la pertinenza: spetta all'autore stabilire se il passo citato giustifichi il giudizio di non conformità |
| 2141 documenti hanno soddisfatto i criteri di un filtro dichiarato e 1122 attendono la valutazione umana | Che uno qualsiasi sia un incidente, una violazione o una fuga di codice sorgente: nessuno li ha valutati, e circa il 19,5% delle frasi della coda contiene terminologia relativa a controversie legali (un indicatore lessicale che può sottostimare o sovrastimare; il tasso di falsi positivi non è stato misurato) |
| La serie temporale presupposta dall'affermazione secondo cui tali fughe sono sempre più frequenti non esiste nello spazio sottoposto ad audit | Alcuna stima di frequenza, tendenza o rischio; nessuna serie di incidenza è pubblicata, e i dati esplorativi non consentono di trarre conclusioni inferenziali |
| Il codice distribuito ricalcola ogni numero `recomputed` e la catena sigillata dai file distribuiti | Che la ricerca, il vaglio o l'audit si possano ripetere qui: sono evidenza congelata, e 36 numeri ne sono trascritti |

**Esecuzione congelata:** `20261222T074926Z` (ROOT `fd466cb46d27…`, testa della catena `32b77f551752…`), mai ricostruita; la ricerca nell'archivio della SEC è un servizio aggiornato continuamente, quindi le stesse interrogazioni potrebbero non restituire oggi gli stessi documenti. Significato dei campi e come leggere la classe di un documento (lessicale, non un incidente): [`data/README.md`](data/README.md) (in inglese).

## Integrità

Tre livelli e un limite. Nessuno chiede di fidarsi dell'autore:

1. **Esecuzione sigillata.** [`runs/`](runs/) contiene il manifesto con la catena di hash a nove fasi dello studio. `verify_sealed_chain.py` ricalcola ogni fase, il ROOT e la testa della catena dalle foglie: 22 foglie su 66 provengono da file distribuiti, altre 12 da copie pubbliche con dati identificativi oscurati (ciascuna verificata con l'hash della copia, mentre l'hash sigillato è affermato dal manifesto; i nomi di file dei documenti diventano identificatori opachi, [ADR 0007](docs/adr/0007-public-copies-redact-document-names.md)); le altre 32 sono trattenute, con hash dichiarati dal manifest e non verificabili localmente. [`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json) indica il motivo di ciascuna: 22 sono file di lavoro (la preregistrazione tra questi), 3 contengono frasi letterali di documenti che possono nominare persone, 4 sono file dell'articolo dell'esecuzione sigillata, sostituiti dalle edizioni in `docs/article/`, 3 non servono per ricalcolare un numero.
2. **Sigillo del pacchetto.** [`SHA256SUMS`](SHA256SUMS) copre 75 file (dati, registri di evidenza, test, verificatori) e [`output/provenance.json`](output/provenance.json) contiene il suo hash di catena; `python3 -I make_provenance.py --verify` ricalcola entrambi con la sola libreria standard. L'arte e la registrazione in `assets/` restano fuori dal sigillo, perché la registrazione mostra l'hash di catena.
3. **Numeri stampati.** [`paper_numbers.json`](paper_numbers.json) lega 122 numeri dell'articolo a una fonte: 84 ricalcolati, 36 trascritti (evidenza congelata che non si può rifare offline: si verifica che articolo e registro concordino, non che la misura si ripeta) e 2 hash sigillati.
4. **Limite.** I sigilli provano l'integrità, non la data: la catena sigillata non ha un marcatore temporale esterno (ADR [0004](docs/adr/0004-provenance-proves-integrity-not-date.md)); solo gli ultimi tre emendamenti della preregistrazione (7, 8 e 9) sono stati marcati, il 2026-12-22, con il solo hash e su due servizi (OpenTimestamps, le cui prove sono complete, con attestazione in blocchi Bitcoin, e RFC 3161), in [`timestamps/`](timestamps/README.md). I commit sono firmati con una chiave SSH; GitHub mostra "Verified" solo quando quella chiave è registrata nell'account dell'autore. I tag di release sono firmati con la stessa chiave. Il testo della preregistrazione non viene reso pubblico; [`docs/evidence/preregistration.json`](docs/evidence/preregistration.json) riporta l'hash del file e quello dei byte che precedono ciascuno dei suoi 6 emendamenti, i quali mostrano che il testo precedente a ogni emendamento è quello che fu congelato, non quando.

## Struttura

```text
run_all.py, make_provenance.py  punto di ingresso unico e sigillo del pacchetto (SHA256SUMS)
verify_sealed_chain.py          ricalcola la catena di hash dell'esecuzione sigillata dai file distribuiti
recompute_results.py            ogni conteggio dell'articolo, ricalcolato da dati congelati
verify_paper_numbers.py         ogni numero stampato rispetto alla sua fonte (paper_numbers.json)
runs/                           il manifesto dell'esecuzione sigillata: la catena di hash dello studio
data/frozen/                    risultati di ricerca e riepiloghi di vaglio (copie con dati identificativi oscurati)
data/derived/                   indice di vaglio senza frasi, derivato da un file trattenuto
data/audit/                     registri dell'audit degli strumenti, del conteggio VCDB e delle sonde di recall
data/README.md                  dizionario dei dati: che cos'è ogni file e come leggere la classe di un documento
timestamps/                     marcature temporali pubbliche degli emendamenti 7, 8 e 9 (solo hash) e come verificarle
scripts/, tools/                gli script sigillati che si distribuiscono (byte per byte, uno con informazioni omesse) e il wrapper di verifica della catena; l'estrattore dell'indice di vaglio e lo strumento di oscuramento dei dati
docs/evidence/                  registro delle foglie sigillate, delle copie con dati identificativi oscurati e hash dei prefissi della preregistrazione
docs/adr/                       decisioni, una per file
docs/community/                 codice di condotta e guida al contributo in altre quattro lingue
docs/code-reference.md          scopo, ingressi, uscite, autore e licenza di ogni script
output/                         figure, tabelle, risultati ricalcolati, rapporto sulla catena, sigillo del pacchetto
tests/                          un test per numero dell'articolo, controlli negativi, albero pubblico, arte del README
colab/                          notebook di replicazione
assets/                         arte del README disegnata da codice (brand/make_brand.py), marchio del laboratorio, registrazione (demo/)
```

La documentazione e il codice nuovo sono in inglese. L'evidenza sigillata è in parte in portoghese e non è tradotta: tradurla spezzerebbe i suoi hash.

## Autore

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores** — CTO e Ricercatore Capo, Codex Hash Research Laboratory, San Paolo, Brasile.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Sito web](https://img.shields.io/badge/web-ulissesflores.com-black.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](https://lattes.cnpq.br/6905246706890561)

## Citazione

Citate il pacchetto con il suo DOI concettuale, che rimanda sempre alla versione più recente:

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

Ogni versione conserva anche il proprio DOI di versione, per citare uno stato esatto (la prima release candidate ha [10.5281/zenodo.25537611](https://doi.org/10.5281/zenodo.25537611)). Ogni edizione dell'articolo ha un DOI proprio: inglese [10.5281/zenodo.25537775](https://doi.org/10.5281/zenodo.25537775), portoghese [10.5281/zenodo.25537785](https://doi.org/10.5281/zenodo.25537785); vedere [`CITATION.cff`](CITATION.cff).

## Come contribuire

Sono benvenuti rapporti di replicazione, nuove verifiche delle fonti e correzioni dei verificatori: vedi [`CONTRIBUTING.md`](CONTRIBUTING.md) (in inglese; anche in [Português](docs/community/CONTRIBUTING.pt-BR.md), [Español](docs/community/CONTRIBUTING.es.md), [Italiano](docs/community/CONTRIBUTING.it.md) e [עברית](docs/community/CONTRIBUTING.he.md)). La partecipazione segue il [Codice di Condotta](docs/community/CODE_OF_CONDUCT.it.md); le segnalazioni di sicurezza, privacy e condotta passano dal modulo privato indicato in [`SECURITY.md`](SECURITY.md).

## Licenza

Codice: Apache-2.0 ([`LICENSE`](LICENSE), [`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt)). Dati, testo e figure: CC BY 4.0 ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)). Il marchio del Codex Hash Research Laboratory (`assets/brand/lab-lockup-*.png`) non è coperto da nessuna delle due licenze. Vedi [`NOTICE`](NOTICE) e, file per file, [`REUSE.toml`](REUSE.toml).

## Riferimenti bibliografici fondamentali

Le opere su cui si regge l'audit. L'elenco completo è nell'articolo.

- Avanzi, B., Tan, X., Taylor, G., & Wong, B. (2025). On the evolution of data breach reporting patterns and frequency in the United States: A cross-state analysis. *North American Actuarial Journal, 29*(4), 833–864. https://doi.org/10.1080/10920277.2025.2457491
- Edwards, B., Hofmeyr, S., & Forrest, S. (2016). Hype and heavy tails: A closer look at data breaches. *Journal of Cybersecurity, 2*(1). https://doi.org/10.1093/cybsec/tyw003
- Kostyuk, N., Lee, K., & Lindsay, J. (2026). Coding conflict: Bias and visibility in cyber-incident data construction. *International Studies Quarterly, 70*(4), article sqag080. https://doi.org/10.1093/isq/sqag080
- Rethlefsen, M. L., Kirtley, S., Waffenschmidt, S., Ayala, A. P., Moher, D., Page, M. J., Koffel, J. B., & PRISMA-S Group. (2021). PRISMA-S: An extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews. *Systematic Reviews, 10*, Article 39. https://doi.org/10.1186/s13643-020-01542-z
- Take-Two Interactive Software, Inc. (2022). *Form 10-Q: Quarterly report for the quarterly period ended September 30, 2022* (accession no. 0001628280-22-028716). U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/946581/000162828022028716/ttwo-20220930.htm
- van den Akker, O. R., Weston, S. J., Campbell, L., Chopik, W. J., Damian, R. I., Davis-Kean, P. E., Hall, A. N., Kosie, J. E., Kruse, E., Olsen, J., Ritchie, S. J., Valentine, K. D., van 't Veer, A. E., & Bakker, M. (2021). Preregistration of secondary data analysis: A template and tutorial. *Meta-Psychology, 5*. https://doi.org/10.15626/MP.2020.2625
- Vićić, J., Baram, G., & Gartzke, E. (2026). What lurks beneath the tip of the iceberg? Exploring the "missingness" problem in cyber events data. *International Interactions, 52*(2), 185–212. https://doi.org/10.1080/03050629.2026.2625714
- Woods, D. W., & Böhme, R. (2021). SoK: Quantifying cyber risk. *2021 IEEE Symposium on Security and Privacy*. https://doi.org/10.1109/sp40001.2021.00053
