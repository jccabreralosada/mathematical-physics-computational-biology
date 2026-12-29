# Cotejo bibliográfico focalizado — lote 11d (28-12-2026)

Base main `fcfde14d8ac280dc9945cb0c53bcfe78a0a6e9a3`, PR #76; [workflow 52430577543](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52430577543) con seis controles y deploy satisfactorios. Pages M07.U05.L01 HTTP 200 con la precisión sobre esperanza E. No había PR abierto.

Se cotejaron pasajes del contenido de Xiong, *Essential Bioinformatics* (2006), y Klug et al., *Conceptos de genética*, 8.ª ed. (2006), versiones privadas autorizadas. Localizadores impresos verificados contra paginación PDF; no se publica material privado. Se precisan citas locales y, donde faltaba, la clave existente en metadatos. No se sustituye documentación actual ni se atribuyen al texto histórico algoritmos, interfaces o herramientas posteriores. No se cambia la exposición cuantitativa original.

| ID | Fuente y localizador impreso | Contraste y límites |
|---|---|---|
| M08.U01.L02 | Xiong, 245–246, 248 | Terminación de cadena por ddNTP, fragmentación y ensamblaje posterior. Se acota localizador histórico ya presente; no fundamenta Illumina, PacBio ni Nanopore. |
| M09.U01.L01 | Xiong, 246, 248 | Jerarquía de lecturas, contigs y scaffolds. El manual describe longitudes tecnológicas de su época y solapamientos; el curso distingue contig continuo de scaffold con huecos, sin adoptar esas condiciones como universales. |
| M09.U01.L02 | Xiong, 246, 248 | Unión por solapamiento de lecturas y orientación. El ejemplo de novo preserva hipótesis, ambigüedades y control del referente; no atribuir los grafos modernos al manual. |
| M09.U03.L01 | Xiong, 250, 252 | Predicción génica y asignación funcional mediante evidencias múltiples. No confundir similitud con prueba funcional ni atribuir la sintaxis GFF3 actual al libro. |
| M09.U03.L02 | Xiong, 130, 258 | Historia de genes frente a especies; orden compartido de genes (sintenia). Se conserva la distinción entre nodos de duplicación y especiación en árboles génicos; la exposición simplificada del libro no justifica que todo nodo sea duplicación. |
| M09.U04.L01 | Xiong, 257 | Comparación histórica de repertorios para identificar genes compartidos entre genomas. El pangenoma de familias, criterio de núcleo, curvas, control de acumulación y límites del curso no se atribuyen a ese pasaje. |
| M09.U05.L02 | Klug, 726–727 | Frecuencias alélicas/genotípicas y unión aleatoria resultante en proporciones HWE; el muestreo, MAF, modelo de llamadas y caso aplicado del curso son desarrollos propios. |
| M09.U07.L01 | Xiong, 163–165 | Remuestreo y proporción de aparición de clados; estabilidad bajo estrategia/modelo, no exactitud del árbol. La p. 164 presenta una asociación aproximada 70 %/95 % que no es regla universal; conservar interpretación condicional y documentación actual de IQ-TREE. |

Con 11d se documentan 36 cotejos focalizados adicionales de lecciones distintas desde 11a (28 ya publicados, ocho en este lote). No equivalen a lectura íntegra de todas las fuentes ni cierre bibliográfico. M09 restantes con referencias modernas requieren su contraste específico; seguir con estructura/proteómica y materiales estadísticos/matemáticos del plan. V3.1, horas, objetivos, puertas, progreso, licencias y M13/M14 intactos.

Validación local: 147 pruebas (145 satisfactorias, dos omitidas), fuente, seguridad, navegación y diff sin errores; ocho conversiones Pandoc HTML5/MathJax/citeproc sin citas no resueltas. Render Quarto y cuatro anchuras pendientes de CI.
