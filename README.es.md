<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img src="assets/brand/banner-es-light.svg" width="100%" alt="Frecuencia de filtraciones de código fuente y de material previo al lanzamiento: una auditoría de los instrumentos que la medirían. 6 de 6 instrumentos descalificados, se superaron los 10 controles, un resultado negativo; criterios del prerregistro, cadena de hash SHA-256, 122 entradas del inventario de números del artículo ligadas a un campo de la fuente">
</picture>

<h3>Ninguno de los seis instrumentos auditados mide las filtraciones de código fuente y de material previo al lanzamiento bajo los ocho criterios, así que ninguno aporta una serie para comprobar si esas filtraciones son cada vez más frecuentes. Este paquete reúne la evidencia sellada, los datos congelados que pueden publicarse y las comprobaciones que se ejecutan sobre ellos.</h3>

<p><b>Límites:</b> este es un resultado negativo sobre instrumentos, no una estimación de frecuencia, tendencia o riesgo. Los 1122 documentos presentados ante la SEC cumplen los criterios del filtro declarado y están pendientes de revisión humana. Ninguno se contó como incidente.</p>

[![Código: Apache-2.0](https://img.shields.io/badge/código-Apache--2.0-blue.svg)](LICENSE)
[![Datos y texto: CC BY 4.0](https://img.shields.io/badge/datos_y_texto-CC_BY_4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11 o superior](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![828 pruebas superadas](https://img.shields.io/badge/pruebas-828_passing-brightgreen.svg)](tests/)
[![CI](https://github.com/ulissesflores/gta6-leak-frequency/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/gta6-leak-frequency/actions/workflows/ci.yml)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/gta6-leak-frequency/blob/main/colab/replication.ipynb)
[![Conforme con REUSE](https://img.shields.io/badge/REUSE-compliant-green.svg)](REUSE.toml)
[![Reproducible: cadena SHA-256](https://img.shields.io/badge/reproducible-SHA--256_chain-blueviolet.svg)](SHA256SUMS)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18579/badge)](https://www.bestpractices.dev/projects/18579)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25537610-blue.svg)](https://doi.org/10.5281/zenodo.25537610)

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

<sub>Esta traducción no ha sido revisada por un hablante nativo.</sub>

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/findings-es-dark.svg">
  <img src="assets/brand/findings-es-light.svg" width="100%" alt="Cuatro tarjetas. Auditoría de los instrumentos: ninguno de los seis instrumentos (EuRepoC, SEC 8-K Item 1.05, FBI IC3, Verizon DBIR, VERIS / VCDB, Advisen) cumple los ocho criterios en su conjunto. Batería de controles: se superaron los 10 controles; 715 consultas sobre material previo al lanzamiento, 0 coinciden con el caso conocido. Coincidencias del filtro declarado: 2141 documentos cribados (719 con lenguaje de ocurrencia, 403 con lenguaje dudoso y 1019 con lenguaje hipotético), 1122 documentos de 271 organizaciones esperan evaluación humana; documentos, no incidentes. Exploratorio, no es un hallazgo: 63 de 1122 documentos de la cola coinciden con una consulta sobre código fuente; en la búsqueda v2, 1 de 105 consultas con verbo de divulgación, frente a 7 de 281 sin él, devolvió al menos un documento dentro del alcance (prueba exacta de Fisher, p = 0,69)">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" width="100%" alt="Grabación de terminal: make_provenance.py --verify confirma el sello del paquete; luego run_all.py recalcula la cadena sellada, rehace la unión de las tres búsquedas, recalcula los recuentos derivados, comprueba las 122 entradas del inventario, ejecuta las pruebas, informa ALL STEPS PASSED, 1 skipped (input withheld) e imprime el sello del paquete">
</picture>
<p align="center"><sub>Ejecución real, grabada con <a href="https://github.com/charmbracelet/vhs">vhs</a> a partir de los scripts de <a href="assets/demo">assets/demo</a> tras el sello final. El terminal está en inglés en todos los idiomas.</sub></p>

> [!IMPORTANT]
> **Hallazgo.** Seis instrumentos candidatos (EuRepoC, Item 1.05 del Form 8-K de la SEC, FBI IC3, Verizon DBIR, VERIS / VCDB y Advisen) se auditaron frente a ocho criterios del prerregistro, y ninguno los cumple: 6 de 6 descalificados, cada descalificación anclada en una frase de la documentación del propio instrumento. Una búsqueda en el archivo público de la SEC cribó 2141 documentos y puso 1122 de ellos en una cola para lectura humana: coincidencias de un filtro declarado, nunca incidentes contados. Ninguno de los seis instrumentos aporta la serie que presupone la afirmación "esas filtraciones son cada vez más frecuentes", y este paquete no construye una.

> [!NOTE]
> **Estado.** Versión 1.0.0, preparada el 2026-12-22. El paquete tiene el DOI de concepto [10.5281/zenodo.25537610](https://doi.org/10.5281/zenodo.25537610), que siempre remite a la versión más reciente; las dos ediciones del artículo están en [`docs/article/`](docs/article/).

> [!NOTE]
> **Estudio independiente.** Este estudio no tiene afiliación, patrocinio ni aprobación de Rockstar Games ni de Take-Two Interactive; las marcas pertenecen a sus dueños. Este repositorio no contiene material filtrado, no remite a él y no lo acepta.

## El artículo

| Edición | Archivos y DOI |
|---|---|
| **Inglés:** *Wanted: The Number Nobody Has. The GTA VI Leak and Six Instruments That Do Not Count Leaks of This Kind*, Codex Hash Research Report 2026-05 | [PDF](docs/article/wanted-the-number-nobody-has.en.pdf) · [DOCX](docs/article/wanted-the-number-nobody-has.en.docx) · DOI [10.5281/zenodo.25537775](https://doi.org/10.5281/zenodo.25537775) |
| Portugués (Brasil): *Procurado: o número que ninguém tem. O vazamento do GTA VI e seis instrumentos que não contam vazamentos desse tipo* | [PDF](docs/article/procurado-o-numero-que-ninguem-tem.pt-BR.pdf) · [DOCX](docs/article/procurado-o-numero-que-ninguem-tem.pt-BR.docx) · DOI [10.5281/zenodo.25537785](https://doi.org/10.5281/zenodo.25537785) |
| Español: *Se busca: el número que nadie tiene. La filtración de GTA VI y seis instrumentos que no cuentan filtraciones de este tipo* (traducción provisional del título) · italiano y hebreo | No disponibles; consulte la edición en inglés |

El Apéndice B del artículo enumera lo que se distribuye y lo que se retiene; el mismo registro, archivo por archivo, está en [`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json).

**Por qué esta pregunta.** Nació de un hecho público: el 2022-09-19 la editora de un gran videojuego declaró una intrusión en su red, y el informe trimestral de su matriz, presentado ante la SEC el 2022-11-08, menciona imágenes del desarrollo temprano del "próximo Grand Theft Auto". El artículo usa ese caso solo como motivación y como control positivo de su búsqueda; no describe, señala ni enlaza ningún material filtrado, y no nombra a ninguna persona.

## Qué aporta este paquete

1. **Un resultado negativo con cadena de custodia documentada.** Seis instrumentos candidatos auditados frente a ocho criterios del prerregistro: 6 de 6 descalificados. Cada veredicto está anclado en una frase de la documentación del propio instrumento, con la dirección y el SHA-256 del documento ([`data/audit/`](data/audit/)).
2. **Un mecanismo de comprobación de la auditoría que puede fallar.** Se superan los 10 controles, entre ellos uno que inyecta un veredicto `REAL` en un instrumento y debe reabrir la cuestión (código de salida 2), y 715 consultas sobre material previo al lanzamiento no coinciden con el único caso conocido.
3. **Recuentos que no son incidentes.** Una búsqueda por filtro declarado en el archivo público de la SEC cribó 2141 documentos (1935 presentaciones distintas) y puso 1122 de ellos (982 presentaciones), presentados por 271 organizaciones, en una cola de evaluación por revisores humanos. El paquete los llama coincidencias; todavía no se han evaluado.
4. **Un paquete que se comprueba a sí mismo.** La cadena de hash de la ejecución sellada se recalcula (22 de 66 hojas originales a partir de los archivos distribuidos; los otros 44 hashes los afirma el manifiesto y, para 12 de ellos, hay una copia pública comprobada con su propio hash), y 122 entradas del inventario de números del artículo están ligadas a un campo de la fuente (84 recalculadas, 36 transcritas de las evidencias, 2 hashes sellados).

## De un vistazo

|  |  |
|---|---|
| Qué es | Paquete de replicación del artículo: cadena de hash sellada, datos congelados que pueden publicarse, registros de la auditoría de los instrumentos y las comprobaciones. Título del repositorio: *Frecuencia de filtraciones de código fuente y de material previo al lanzamiento: una auditoría de los instrumentos que la medirían* |
| Pregunta | ¿Son cada vez más frecuentes las filtraciones de código fuente y de material previo al lanzamiento? La respuesta aquí: ningún instrumento auditado puede decirlo |
| Auditoría | Seis instrumentos (EuRepoC, Item 1.05 del Form 8-K de la SEC, FBI IC3, Verizon DBIR, VERIS / VCDB, Advisen) frente a 8 criterios; una batería de 10 controles |
| Búsqueda | Archivo público de texto completo de la SEC (EDGAR); 25 años naturales (2001 a 2025); tres búsquedas cuya unión tiene 2141 documentos de 332 organizaciones |
| Replicar | Python 3.11 o superior; los verificadores de la replicación usan solo la biblioteca estándar y `pytest` ejecuta las pruebas; unos segundos |
| No distribuido | El texto del prerregistro y otros 21 archivos sellados de trabajo (solo el hash), 3 archivos de frases literales de documentos que pueden nombrar personas, los archivos del artículo de la ejecución sellada (sustituidos por las ediciones de `docs/article/`), documentos de terceros; 12 archivos sellados solo salen como copias con datos identificativos ocultos, con los nombres de archivo de los documentos sustituidos por identificadores opacos; véase [`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json) |

## Inicio rápido

En un entorno con Python 3.11 o superior:

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes --no-deps -r requirements.lock
python run_all.py
```

Salida esperada (el tiempo varía; el paso de cribado se omite porque necesita un archivo que este paquete no distribuye; el hash de cadena de esta versión también está en [`output/provenance.json`](output/provenance.json)):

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

Para comprobar solo el sello (biblioteca estándar, segundos): `python3 -I make_provenance.py --verify`.

Sin necesidad de configurar un entorno local: [`colab/replication.ipynb`](colab/replication.ipynb) clona este repositorio y ejecuta el mismo comando. Lo que puede y no puede rehacerse, y por qué, está en [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) (en inglés).

## Resultados

Criterios que incumple cada instrumento (K1 a K7b), en la lectura de la sonda y en la lectura del texto del artículo (Recuadro 1 del artículo). Evidencia transcrita: la auditoría se ejecutó una vez, en el período en que se generaron las evidencias selladas.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/results-es-dark.svg">
  <img src="assets/brand/results-es-light.svg" width="100%" alt="Criterios que incumplen los seis instrumentos entre los ocho criterios K1 a K7b, en la lectura de la sonda y en la lectura del texto del artículo: EuRepoC incumple K7; SEC 8-K Item 1.05 incumple K5 y K7; FBI IC3 incumple K4, K6 y K7b (y K7 en la lectura del texto); Verizon DBIR incumple K4 y K6 (y K7 en la lectura del texto); VERIS / VCDB incumple K1 y K4 en la lectura de la sonda, K4 y K7 en la lectura del texto; Advisen incumple K3 y K7">
</picture>

| Medida | Valor | Clase de evidencia |
|---|---|---|
| Instrumentos descalificados | 6 de 6 | transcrita |
| Controles de la batería superados | 10 de 10 | transcrita |
| Documentos cribados (unión de las tres búsquedas) | 2141: 719 con lenguaje de ocurrencia, 403 con lenguaje dudoso y 1019 con lenguaje hipotético | recalculada |
| Documentos en la cola de evaluación por revisores humanos (ocurrencia + duda), organizaciones | 1122 documentos de 271 organizaciones | recalculada |
| Documentos de la cola que coinciden con una consulta sobre código fuente | 63 de 1122 (exploratorio) | recalculada |
| Consultas que devolvieron al menos un documento dentro del alcance, con y sin verbo de divulgación (búsqueda v2) | 1 de 105 frente a 7 de 281, prueba exacta de Fisher, p = 0,69 (exploratorio) | recalculada |

Cada número anterior tiene una entrada en [`paper_numbers.json`](paper_numbers.json), ligada al archivo y al campo que lo contienen y comprobada por [`verify_paper_numbers.py`](verify_paper_numbers.py) y por pruebas. Los números `recomputed` (recalculados) se derivan aquí de datos congelados; los `transcribed` (transcritos) se leen de evidencia congelada que no puede rehacerse sin conexión (véase [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)).

## Qué se afirma y qué no

| Afirmado | No afirmado |
|---|---|
| Ninguno de los seis instrumentos auditados cumple los 8 criterios; cada descalificación está anclada en la documentación del propio instrumento | Que estos seis sean todos los instrumentos que existen (la lista está enumerada, no es exhaustiva), ni que los ocho criterios se aplicaran todos antes de la auditoría: parte de su uso se registró en una enmienda posterior |
| El mecanismo de comprobación de la auditoría supera los 10 controles | Que el mecanismo juzgue la relevancia: corresponde al autor determinar si el pasaje citado justifica el incumplimiento del criterio |
| 2141 documentos cumplieron los criterios de un filtro declarado y 1122 esperan evaluación por revisores humanos | Que alguno sea un incidente, una brecha o una filtración de código fuente: todavía no se han evaluado, y alrededor del 19,5% de las frases de la cola contiene lenguaje de litigio (un indicador léxico que puede subcontar o sobrecontar; no se midió la tasa de falsos positivos) |
| La serie temporal que presupone la afirmación de que esas filtraciones son cada vez más frecuentes no existe en el espacio auditado | Ninguna estimación de frecuencia, tendencia o riesgo; no se publica ninguna serie de incidencia, y las cifras exploratorias no permiten extraer conclusiones inferenciales |
| El código distribuido recalcula los recuentos derivados y comprueba medidas, hashes e identificadores registrados; de la cadena sellada, recalcula 22 de 66 hojas originales | Que la búsqueda, el cribado o la auditoría puedan repetirse aquí: son evidencia congelada, y 36 números se transcriben de ella |

**Ejecución congelada:** `20261222T074926Z` (ROOT `fd466cb46d27…`, cabeza de la cadena `32b77f551752…`), nunca rehecha; la búsqueda en el archivo de la SEC es un servicio que se actualiza continuamente, así que las mismas consultas pueden no devolver hoy los mismos documentos. Significado de los campos y cómo leer la clase de un documento (léxica, no un incidente): [`data/README.md`](data/README.md) (en inglés).

## Integridad

Tres capas y un límite. Las comprobaciones muestran consistencia interna; lo retenido no puede comprobarse desde aquí:

1. **Ejecución sellada.** [`runs/`](runs/) guarda el manifiesto con la cadena de hash de nueve etapas del estudio. `verify_sealed_chain.py` recalcula cada etapa, el ROOT y la cabeza de la cadena a partir de las hojas: 22 de 66 hojas proceden de archivos distribuidos, y los otros 44 hashes los afirma el manifiesto. Para 12 de ellos hay una copia pública, comprobada con su propio hash (los nombres de archivo de los documentos pasan a ser identificadores opacos, [ADR 0007](docs/adr/0007-public-copies-redact-document-names.md)); las otras 32 se retienen. [`docs/evidence/sealed-leaves.json`](docs/evidence/sealed-leaves.json) da el motivo de cada una: 22 son archivos de trabajo (el prerregistro entre ellos), 3 guardan frases literales de documentos que pueden nombrar personas, 4 son archivos del artículo de la ejecución sellada, sustituidos por las ediciones de `docs/article/`, 3 no hacen falta para recalcular un número.
2. **Sello del paquete.** [`SHA256SUMS`](SHA256SUMS) cubre 75 archivos (datos, registros de evidencia, pruebas, verificadores) y [`output/provenance.json`](output/provenance.json) guarda su hash de cadena; `python3 -I make_provenance.py --verify` recalcula ambos solo con la biblioteca estándar. El arte y la grabación de `assets/` quedan fuera del sello, porque la grabación muestra el hash de cadena.
3. **Números impresos.** [`paper_numbers.json`](paper_numbers.json) liga las 122 entradas del inventario de números del artículo a campos de la fuente: 84 recalculadas, 36 transcritas (evidencia congelada que no puede rehacerse sin conexión) y 2 hashes sellados. La comprobación compara el inventario con esos campos; la comparación automática con el texto del artículo exige el Markdown, que está retenido.
4. **Límite.** Los sellos prueban integridad, no fecha: la cadena sellada no tiene sello de tiempo externo (ADR [0004](docs/adr/0004-provenance-proves-integrity-not-date.md)); solo las tres últimas enmiendas del prerregistro (7, 8 y 9) se sellaron, el 2026-12-22, únicamente por su hash y en dos servicios (OpenTimestamps, cuyas pruebas están completas, con atestación en bloques de Bitcoin, y RFC 3161), en [`timestamps/`](timestamps/README.md). El autor firma los commits con una clave SSH; los commits creados en GitHub pueden llevar la firma de GitHub. El texto del prerregistro sigue retenido; [`docs/evidence/preregistration.json`](docs/evidence/preregistration.json) da el hash del archivo y el de los bytes anteriores a cada una de sus 6 enmiendas; comprobarlos exige el archivo retenido.

## Estructura

```text
run_all.py, make_provenance.py  punto de entrada único y sello del paquete (SHA256SUMS)
verify_sealed_chain.py          recalcula la cadena de hash de la ejecución sellada a partir de los archivos distribuidos
recompute_results.py            recuentos derivados del artículo, recalculados a partir de datos congelados
verify_paper_numbers.py         cada entrada del inventario frente a su fuente (paper_numbers.json)
runs/                           el manifiesto de la ejecución sellada: la cadena de hash del estudio
data/frozen/                    resultados de búsqueda y resúmenes de cribado (copias con datos identificativos ocultos)
data/derived/                   índice de cribado sin frases, derivado de un archivo retenido
data/audit/                     registros de la auditoría de los instrumentos, del recuento de VCDB y de las sondas de recall
data/README.md                  diccionario de datos: qué es cada archivo y cómo leer la clase de un documento
timestamps/                     sellos de tiempo públicos de las enmiendas 7, 8 y 9 (solo hashes) y cómo verificarlos
scripts/, tools/                los scripts sellados que se distribuyen (byte a byte, uno con información suprimida) y el script auxiliar de verificación de la cadena; el extractor del índice de cribado y la herramienta de ocultación de datos
docs/evidence/                  registro de hojas selladas, de copias con datos identificativos ocultos y hashes de los prefijos del prerregistro
docs/adr/                       decisiones, una por archivo
docs/community/                 código de conducta y guía de contribución en cuatro idiomas más
docs/code-reference.md          finalidad, entradas, salidas, autor y licencia de cada script
output/                         figuras, tablas, resultados recalculados, informe de la cadena, sello del paquete
tests/                          dos pruebas por entrada del inventario, controles negativos, árbol público, entradas del arte del README
colab/                          cuaderno de replicación
assets/                         arte del README dibujado por código (brand/make_brand.py), marca del laboratorio, grabación (demo/)
```

La documentación y el código nuevo están en inglés. La evidencia sellada está en parte en portugués y no se traduce: traducirla rompería sus hashes.

## Autor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores** — CTO e Investigador Jefe, Codex Hash Research Laboratory, São Paulo, Brasil.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Sitio web](https://img.shields.io/badge/web-ulissesflores.com-black.svg)](https://ulissesflores.com) ·
[Página de este repositorio](https://ulissesflores.com/es/repositorios/gta6-leak-frequency)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](https://lattes.cnpq.br/6905246706890561)

## Cita

Cite el paquete por su DOI de concepto, que siempre remite a la versión más reciente:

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

Cada versión conserva además su DOI de versión, para citar un estado exacto (la primera candidata a release tiene [10.5281/zenodo.25537611](https://doi.org/10.5281/zenodo.25537611)). Cada edición del artículo tiene un DOI propio: inglés [10.5281/zenodo.25537775](https://doi.org/10.5281/zenodo.25537775), portugués [10.5281/zenodo.25537785](https://doi.org/10.5281/zenodo.25537785); véase [`CITATION.cff`](CITATION.cff).

## Cómo contribuir

Se agradecen los informes de replicación, la nueva comprobación de fuentes y las correcciones de los verificadores: consulte [`CONTRIBUTING.md`](CONTRIBUTING.md) (en inglés; también en [Português](docs/community/CONTRIBUTING.pt-BR.md), [Español](docs/community/CONTRIBUTING.es.md), [Italiano](docs/community/CONTRIBUTING.it.md) y [עברית](docs/community/CONTRIBUTING.he.md)). La participación sigue el [Código de Conducta](docs/community/CODE_OF_CONDUCT.es.md); los informes de seguridad, privacidad y conducta van por el formulario privado que indica [`SECURITY.md`](SECURITY.md).

## Licencia

Código: Apache-2.0 ([`LICENSE`](LICENSE), [`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt)). Datos, texto y figuras: CC BY 4.0 ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)), salvo el material de terceros listado en [`NOTICE`](NOTICE). La marca del Codex Hash Research Laboratory (`assets/brand/lab-lockup-*.png`) no está cubierta por ninguna de las dos licencias. Véase [`NOTICE`](NOTICE) y, archivo por archivo, [`REUSE.toml`](REUSE.toml).

## Referencias ancla

Los trabajos en los que se apoya la auditoría. La lista completa está en el artículo.

- Avanzi, B., Tan, X., Taylor, G., & Wong, B. (2025). On the evolution of data breach reporting patterns and frequency in the United States: A cross-state analysis. *North American Actuarial Journal, 29*(4), 833–864. https://doi.org/10.1080/10920277.2025.2457491
- Edwards, B., Hofmeyr, S., & Forrest, S. (2016). Hype and heavy tails: A closer look at data breaches. *Journal of Cybersecurity, 2*(1). https://doi.org/10.1093/cybsec/tyw003
- Kostyuk, N., Lee, K., & Lindsay, J. (2026). Coding conflict: Bias and visibility in cyber-incident data construction. *International Studies Quarterly, 70*(4), article sqag080. https://doi.org/10.1093/isq/sqag080
- Rethlefsen, M. L., Kirtley, S., Waffenschmidt, S., Ayala, A. P., Moher, D., Page, M. J., Koffel, J. B., & PRISMA-S Group. (2021). PRISMA-S: An extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews. *Systematic Reviews, 10*, Article 39. https://doi.org/10.1186/s13643-020-01542-z
- Take-Two Interactive Software, Inc. (2022). *Form 10-Q: Quarterly report for the quarterly period ended September 30, 2022* (accession no. 0001628280-22-028716). U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/946581/000162828022028716/ttwo-20220930.htm
- van den Akker, O. R., Weston, S. J., Campbell, L., Chopik, W. J., Damian, R. I., Davis-Kean, P. E., Hall, A. N., Kosie, J. E., Kruse, E., Olsen, J., Ritchie, S. J., Valentine, K. D., van 't Veer, A. E., & Bakker, M. (2021). Preregistration of secondary data analysis: A template and tutorial. *Meta-Psychology, 5*. https://doi.org/10.15626/MP.2020.2625
- Vićić, J., Baram, G., & Gartzke, E. (2026). What lurks beneath the tip of the iceberg? Exploring the "missingness" problem in cyber events data. *International Interactions, 52*(2), 185–212. https://doi.org/10.1080/03050629.2026.2625714
- Woods, D. W., & Böhme, R. (2021). SoK: Quantifying cyber risk. *2021 IEEE Symposium on Security and Privacy*. https://doi.org/10.1109/sp40001.2021.00053
