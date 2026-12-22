<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Contribuire

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · **Italiano** · [עברית](CONTRIBUTING.he.md)

Questo pacchetto documenta uno studio già eseguito, quindi quasi nulla può cambiare: i file elencati
in `runs/*/manifest.json` sono foglie di una catena di hash e qualsiasi modifica la spezza.

Contributi utili:

- **Rapporti di replicazione.** Esegui `python run_all.py` (Python 3.11 o successivo) e apri una
  issue con il riepilogo che stampa e la tua piattaforma.
- **Nuova consultazione di una fonte di terze parti.** `data/audit/instrument-audit.json` riporta
  l'indirizzo, lo SHA-256 e la frase letterale di ogni documento letto dall'audit. Se un documento è
  cambiato o la frase non c'è, segnalalo: è un risultato sull'evidenza, non un difetto.
- **Difetti nei verificatori** (`verify_sealed_chain.py`, `recompute_results.py`,
  `verify_paper_numbers.py`, `run_all.py`, `make_provenance.py`, `tools/`, `tests/`): una pull
  request con un test che fallisce prima della correzione.
- **Un nuovo ciclo di ricerca o l'aggiudicazione della coda** è uno studio nuovo: pubblicalo come
  tale e cita questo pacchetto.

Il codice scritto dopo l'esecuzione sigillata segue `ruff` (righe di 100 caratteri, docstring in
stile numpy) e `interrogate` al 100%. Segnalazioni di sicurezza e di privacy: vedi
[SECURITY.md](../../SECURITY.md).

## Cosa non viene accettato qui

Questo repository studia come si contano le fughe di materiale; non è un luogo dove trovare,
condividere o chiedere materiale trapelato. Non pubblicate, in una issue, una pull request, un
commento o un file, un indirizzo, uno specchio, una discussione su un forum, un torrent, una copia o
istruzioni per ottenere materiale trapelato o rubato (codice sorgente, risorse del gioco, filmati,
documenti o dati personali). Quanto compare viene cancellato senza preavviso e può essere segnalato
alla piattaforma e ai proprietari del materiale. Segnalazioni e discussioni sullo studio, con fonti
pubbliche, sono benvenute.

La partecipazione è regolata dal [Codice di Condotta](../../CODE_OF_CONDUCT.md).
