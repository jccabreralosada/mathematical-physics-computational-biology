# M10 — recotejo focalizado y dominio numérico (2027-01-01)

Estado: en revisión. Esta evidencia delimita nueve lecciones; no sustituye el seguimiento integral de objetivos, fuentes, evaluación, figuras ni accesibilidad.

| Lección | Fuente pública consultada, localizador | Alcance y control |
|---|---|---|
| M10.U01.L01 | Galaxy, Reference-based RNA-Seq data analysis, réplicas | Unidad biológica distinta de réplica técnica; consolidación sin seudorreplicación. |
| M10.U01.L02 | NCBI SRA Anatomy, EXPERIMENT | Jerarquía de registros, deduplicación e identificación de muestra. |
| M10.U02.L01 | SAM v1, §1.4, CIGAR | N requiere contexto y no implica observación de las bases omitidas. |
| M10.U02.L02 | featureCounts, Example commands; Salmon 1.12.0, Quantification File | Fragmentos, longitud efectiva y estimación no equivalen a observaciones directas. |
| M10.U03.L01 | Zhao, Ye y Stanton (2020), pp. 906–907, Caution/Discussions | Composición y escala; TPM no garantiza comparabilidad entre muestras. |
| M10.U04.L01 | DESeq2, Model matrix not full rank, Linear combinations | Confusión perfecta; añadir réplicas de las mismas filas no aumenta rango. El ejemplo usa rango algebraico de racionales representados, no tolerancia numérica. |
| M10.U04.L02 | DESeq2, Blind dispersion estimation | Exploración y control de calidad distintos de corrección del lote. |
| M10.U05.L01 | DESeq2, The DESeq2 model | Factor de escala, media y dispersión; no atribuir la implementación al modelo docente. |
| M10.U06.L01 | DESeq2, MA-plot | Media normalizada, contraste y efecto; distinguir media geométrica y media normalizada. |

Localizadores y enlaces en las lecciones y sus recursos; dos claves BibTeX nuevas. Los ejemplos y controles son originales y sintéticos.

## Reproducibilidad focalizada
- Python: `python -m unittest tests.test_m09_m10 tests.test_m10_domains`, 18 pruebas exitosas. Se controlan iterables finitos de un paso, razones subnormales, variación racional cerca de uno y factores de escala en rango representable. Diez celdas del notebook se ejecutaron en orden en un proceso Python nuevo, no vía kernel Jupyter limpio.
- R: exportación del modelo con semilla incorporada (42), `Rscript analysis.R toy_input toy_results`, R 4.3.3, DESeq2 1.42.0, edgeR 4.0.16, limma 3.58.1. Los tres métodos: 60 genes elegibles y disponibles, 10 rechazos verdaderos y 0 falsos en esta realización artificial. No permite estimar potencia ni FDR poblacional con una sola realización; tampoco sustituye validación con otros escenarios. La exportación posterior a la corrección es idéntica byte a byte.
- Reto optativo de descubrimiento M10/M11 (issue #39), semilla 42 y 100 réplicas: ejecución exitosa; contraste interno no disponible con confusión perfecta, no se sustituye el proyecto obligatorio.
- Notación fuente y conversión Pandoc con MathJax/citeproc; no acredita por sí sola Quarto, renderizado efectivo, inspección a cuatro anchuras ni accesibilidad.

Pendientes: cobertura y coherencia integral, contraste adicional por objetivo, revisión visual y notación renderizada, evaluación y proyecto completos, verificación de publicación. Ninguna puerta curricular se declara satisfecha.
