<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Cómo contribuir

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español** · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Este paquete registra un estudio que ya se ejecutó, así que casi nada en él puede cambiar: los
archivos listados en `runs/*/manifest.json` son hojas de una cadena de hash y cualquier edición la
rompe.

Contribuciones útiles:

- **Informes de replicación.** Ejecuta `python run_all.py` (Python 3.11 o posterior) y abre una
  issue con el resumen que imprime y tu plataforma.
- **Volver a consultar una fuente de terceros.** `data/audit/instrument-audit.json` da la
  dirección, el SHA-256 y la frase literal de cada documento que leyó la auditoría. Si un documento
  cambió o la frase no está, dilo: es un hallazgo sobre la evidencia, no un error.
- **Errores en los verificadores** (`verify_sealed_chain.py`, `recompute_results.py`,
  `verify_paper_numbers.py`, `run_all.py`, `make_provenance.py`, `tools/`, `tests/`): un pull
  request con una prueba que falle antes de la corrección.
- **Una nueva ronda de búsqueda o la adjudicación de la cola** es un estudio nuevo: publícalo como
  tal y cita este paquete.

El código escrito después de la ejecución sellada sigue `ruff` (líneas de 100 caracteres,
docstrings de estilo numpy) e `interrogate` al 100 %. Informes de seguridad y de privacidad:
consulta [SECURITY.md](../../SECURITY.md).

## Lo que no se acepta aquí

Este repositorio estudia cómo se cuentan las filtraciones; no es un lugar para encontrar, compartir ni
pedir material filtrado. No publique, en una issue, un pull request, un comentario o un archivo, una
dirección, un espejo, un hilo de foro, un torrent, una copia ni instrucciones para obtener material
filtrado o robado (código fuente, recursos del juego, imágenes, documentos o datos personales). Lo que
aparezca se borra sin aviso y puede denunciarse a la plataforma y a los dueños del material. Los
informes y la discusión sobre el estudio, con fuentes públicas, son bienvenidos.

La participación se rige por el [Código de Conducta](../../CODE_OF_CONDUCT.md).
