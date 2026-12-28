# Auditoría complementaria M09–M12 — lote 9f (28-12-2026, Bogotá)

Base: PR #69 publicado, squash `6f90d85821e2e7383ad3d81eb5f3d59b5901c31d`, [workflow main 52282096225](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52282096225), siete jobs satisfactorios, incluido deploy. Cuatro formularios M05–M08 consultados en Pages: HTTP 200 y encabezados nuevos de transferencia presentes. Sin PR abierto y main coincidente. El site-build del PR #69 registró 268 páginas en cada ancho 360/390/768/1280.

## Revisión complementaria de 41 páginas

25 índices de unidad, cuatro índices de módulo, cuatro formularios, cuatro laboratorios y cuatro recursos. Se conservan objetivos, horas, casos, proyectos y retos optativos. Se revisan conceptos, condiciones, transferencia y evidencia; no se confunde esta revisión con cierre científico de cada referencia o con CI.

| Página o conjunto | Evidencia y decisión |
|---|---|
| M09 índice y U01–U07 | Conserva prerrequisitos, ruta y puertas; añade comprobaciones de ambigüedad por k-mer, recorrido, N50/NG50, fase, familia/copia, rutas, faltantes, LD, confusión, distancias y soporte. |
| M09 formulario | Precisa dominio de log-verosimilitud binaria y n diploide llamado. Caso A seis llamados y ocho ALT; B diez llamados y diez ALT: diferencia observada 1/6, cotas completas −0,1 a +0,3. Controles extremos y ausencia total de llamadas; no es IC ni asociación causal. |
| M09 laboratorio | Conserva cadenas no únicas, grafos, continuidad, pangenoma, genotipado, LD, estratos y saturación, proyecto y reto de distancia #39. Nueve celdas ejecutadas. |
| M09 recursos | Conserva localizadores por unidad y cautelas de acceso. Recotejo de denominadores de frecuencia PLINK, no ejecución de herramienta ni nuevos libros privados. |
| M10 índice y U01–U06 | Conserva puertas, diseño, cuantificación, modelos y visualización. U01–U03 incorporan controles de corrida/donante, CIGAR y conservación de conteos, factores y composición; U04–U06 mantienen controles específicos previos. |
| M10 formulario | Precisa denominadores de abundancia y condición de covarianza. Con igual total esperado 800, cuatro versus ocho donantes, dispersión 0,08: CV 0,146 y 0,106. Control Poisson y límite de profundidad. No predice potencia, coste ni tamaño recomendado. |
| M10 laboratorio | Conserva controles de metadatos, asignación, TPM, factores, interacción, PCA, NB, BH, proyecto R de tres métodos y reto optativo de lote/identificabilidad. Nueve celdas Python ejecutadas; R no disponible localmente y no reejecutado. |
| M10 recursos | Conserva documentación y referencias históricas; recotejo focalizado modelo NB y factores de tamaño en Bioconductor, sin equiparar cálculo analítico a ejecución DESeq2. |
| M11 índice y U01–U07 | Conserva controles de captura/UMI, QC, escala, grafos, pseudobulk, integración, trayectoria y comunicación; enlaza caso de sesgo de captura. |
| M11 formulario | Aclara varianza de media de donante, condiciones log-normalización y colisión cierta al superar catálogo. Composición verdadera 40/60 y dos eficiencias: proporción A observada 0,25 frente a 0,4, inversión calibrada recupera 0,4. Control captura uniforme o nula, identificación y límites de abundancia absoluta. |
| M11 laboratorio | Mantiene matrices, QC, normalización, grafo, anotación, pseudobulk, trayectorias, comunicación, PBMC y reto optativo #39. Cuatro primeras celdas ejecutadas; quinta falla por ausencia de AnnData en entorno local, restantes no ejecutadas. |
| M11 recursos | Conserva OSCA/guías de métodos y localizadores previos; recotejo extracto comparativo de sesgo de captura y preparación. No usa datos del estudio. |
| M12 índice y U01–U05 | Conserva controles específicos de estructura, plegamiento, PTM, adquisición, PSM, FDR, diseño y PAE. Enlaza transferencia de péptido compartido. |
| M12 formulario | Precisa ion positivo protonado, condiciones de Welch y grados residuales. Caso señal compartida constante 100, exclusiva A 80→20; cantidades A/B 80/20→20/80, cambios log2 −2 y +2. Control incompatibilidad y medición ausente, modelo de respuesta ideal. |
| M12 laboratorio | Conserva masas, ciclo DIA, identificación, FDR y sensibilidad, contraste, PAE/RMSD, proyecto con etapas artificiales separadas. Siete celdas ejecutadas. |
| M12 recursos | Conserva bibliografía científica y referencias abiertas; recotejo resumen de problema de inferencia de proteína y péptido compartido, no lectura integral ni nuevos textos privados. |

## Fuentes y validación

Extractos realmente consultados: [PLINK 2.0, Basic statistics](https://www.cog-genomics.org/plink/2.0/basic_stats), cómputo de frecuencias; [DESeq2 manual, DESeq Details](https://bioconductor.org/packages/release/bioc/manuals/DESeq2/man/DESeq2.pdf#page=9) y [DESeq protocol, NB](https://www.bioconductor.org/help/course-materials/2013/CSAMA2013/tuesday/afternoon/DESeq_protocol.pdf#page=39), factores y dispersión; [Systematic assessment of tissue dissociation and storage biases (2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7265231/), comparación de composiciones detectadas; [Nesvizhskii y Aebersold (2005), resumen](https://pubmed.ncbi.nlm.nih.gov/16009968/), inferencia de proteínas. Casos y cálculos propios, no se redistribuyen fuentes privadas. No nuevo acceso a los textos privados ni certificación de lectura íntegra.

Se ejecutaron 25 celdas M09/M10/M12 en tres procesos Python limpios, código extraído de JSON, no Jupyter. M11 parcial (cuatro celdas completas, falta dependencia AnnData; sin instalación). R y Quarto no disponibles localmente. Validación fuente, seguridad, navegación, diff check satisfactorios; 147 pruebas, 145 satisfactorias y dos omitidas. CI nuevo, render responsive, revisión visual posterior, squash y publicación pendientes. No se declara cierre académico. Restan evaluación visual integral de figuras, recotejo privado autorizado, consolidación de evidencias y validación final. V3.1, horas, objetivos, IDs, puertas, evaluación, proyectos, progreso y licencias intactos; no inicio de M13/M14.
