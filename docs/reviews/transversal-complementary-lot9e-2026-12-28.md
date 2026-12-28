# Auditoría complementaria M05–M08 — lote 9e (28-12-2026, Bogotá)

Base: PR #68 publicado, squash `d29de79be0c0c8b044fc5c21a6f6b8730833fdb6`, [workflow main 52262874445](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52262874445), siete jobs exitosos incluido deploy. Las cuatro páginas de repaso nuevas en Pages devolvieron HTTP 200 y los encabezados específicos de transferencia. Sin PR abierto, main coincidente. El site-build del PR #68 (161593886842) registró 268 páginas a cada ancho 360, 390, 768, 1280.

## Revisión complementaria de 42 páginas

Se inspeccionan 26 índices de unidad, cuatro índices de módulo, cuatro formularios, cuatro laboratorios y cuatro recursos. Se conservan proyectos, teoría, objetivos, ejercicios y miniproyectos optativos ya publicados. Los casos nuevos son transferencia de conceptos con resolución calculada, no preguntas de evaluación formal.

| Página o grupo | Evidencia y decisión |
|---|---|
| M05 índice, U01–U08 | Ruta de álgebra a análisis multivariante; casos conductores existentes, U03/U07 enlazan reto de colisiones. Añade referencia al nuevo caso de asignación de mediciones. |
| M05 formulario | Revisa dominio de calibración saturante; compara 8×20 y 16×10 células con varianzas 4 y 9 UA². Errores estándar 0,746 y 0,553, frente a ingenuo 0,285. Deriva efecto de diseño, controles de varianza nula y una medición por donante, límites de costes y diseño. |
| M05 laboratorio | Conserva controles de inversa, covarianza, Bayes, conteos, cobertura, multiplicidad, simulación, PCA, proyecto ómico y reto de colisiones #39; diez celdas ejecutadas. |
| M05 recursos | Conserva catálogo histórico e indicación explícita de falta de lectura integral; recoteja efecto de agrupación en la fuente pública CDC. |
| M06 índice, U01–U06 | Mantiene prerrequisito M05 y sus contratos de tipos, cardinalidad, cálculo, visualización, secuencias y reproducibilidad. Enlaza transferencia de fuga por preprocesamiento. |
| M06 formulario | Caso de imputación y centrado, entrenamiento (2,4,6,ausente), prueba (10,ausente): media 4 frente a 5,5 contaminada; control al sustituir 10 por 1000, caso sin observados. No se atribuye efecto universal sobre exactitud. Precisa denominadores no nulos en cota de error relativo. |
| M06 laboratorio | Conserva join con mismo conteo pero IDs incorrectos, matrices y dispersión, controles de ausencia, colisiones, contenedores y proyecto reproducible. Ocho primeras celdas ejecutadas; novena falla localmente por Biopython no instalado; celdas restantes no verificadas en esta ejecución. El workflow anterior m06-python-lab y m06-r-lab sí concluyó con éxito. |
| M06 recursos | Mantiene referencias por unidad; recotejo focalizado de guía oficial scikit-learn sobre separación y transformaciones aprendidas. |
| M07 índice, U01–U07 | Conserva procedencia, calidad, coordenadas, formatos, DP, búsqueda, perfiles y estructura; enlaza nuevo control de espacio de búsqueda. |
| M07 formulario | E-value con score 30 bits y espacio de 10^7 versus veinte veces mayor: 0,00931 frente a 0,18626; cobertura distinta (15/80%), esperanza agregada para 100 consultas, control con doble tamaño y un bit. Precisa dominio Phred y vector forward de masa cero. |
| M07 laboratorio | Mantiene FASTQ, intervalos, banderas, alineamiento exacto, score/semillas, HMM, RMSD, proyecto y reto optativo de mutación. Diez celdas de código ejecutadas. |
| M07 recursos | Mantiene localizadores históricos Xiong y especificaciones actuales; recotejo FAQ NCBI de E-value; no se ejecutó BLAST. |
| M08 índice; U01–U02 | Mantiene cadena de medición, tecnologías, geometría, calidad y profundidad; orienta a comparación lectura/fragmento. |
| M08 U03–U05 índices | Sustituye indicación genérica por controles de denominador/Q30, CIGAR/solapamiento y hashes/estados por ID. |
| M08 formulario | Caso de dos mates solapados y un fragmento independiente: suma de profundidad 14 frente a 12; amplitud a uno 10/12 en ambos, a dos 4/12 y 2/12. Control sin intersección; distingue molécula, fragmento y lectura. |
| M08 laboratorio | Conserva selección/consenso, N50, profundidad, recorte y CIGAR, proyecto de cinco lecturas ficticias y reto de cobertura. Seis celdas ejecutadas. |
| M08 recursos | Mantiene Galaxy y especificaciones; recotejo manual samtools depth sobre solapamiento y deleciones. No se ejecutó samtools para el caso idealizado. |

## Fuentes y controles

Extractos realmente consultados: [CDC NHANES Variance Estimation](https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx/SampleDesign.aspx), efectos de agrupación y diseño; [scikit-learn Common pitfalls §12.2](https://scikit-learn.org/stable/common_pitfalls.html), ajuste de transformaciones sólo en entrenamiento; [NCBI BLAST FAQ](https://blast.ncbi.nlm.nih.gov/doc/blast-help/FAQ.html), interpretación E-value y tamaño efectivo; [samtools depth manual](https://www.htslib.org/doc/samtools-depth.html), opción -s y Caveats. No se afirma lectura integral, ni nuevo acceso a archivos privados, ni se redistribuyen éstos. Casos y cálculos propios.

Validaciones locales: navegación, fuente, seguridad y diff check satisfactorios; 147 pruebas, 145 satisfactorias y dos omitidas. 26 celdas de M05/M07/M08 ejecutadas en procesos Python limpios (extraídas de JSON, no en kernel Jupyter); M06 intentado, falta Biopython, no se instaló ni se alteraron dependencias; primeras ocho celdas ejecutadas, novena falla. R y Quarto no disponibles localmente. CI completo del nuevo head, render, revisión visual posterior, squash y publicación pendientes. No declarar cierre científico por CI. V3.1, horas, IDs, objetivos, proyectos, puertas, evaluación, progreso y coste intactos. Pendiente M09–M12 complementarios, figuras y recotejo privado/integral. M13/M14 no iniciados.
