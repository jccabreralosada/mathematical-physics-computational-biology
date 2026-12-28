# Auditoría complementaria — lote 9a (27-12-2026)

Base publicada: PR #64, squash 79a83dd1ed5ed7f9273ccc64bc0622cf766958a7. Workflow main [52192564478](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52192564478), siete jobs satisfactorios, incluido despliegue. Se consultó Pages M01/lab.html (HTTP 200, controles U04, respiration_metrics y tracer_fraction presentes). Sin PR abierto en la consulta inicial. Las 142 primeras ampliaciones quedaron publicadas; no equivale a cierre académico.

## Evidencia transversal

Se recuperó el log del job site-build 161395578135 y se extrajeron 1044 resultados de scripts/check_viewports.mjs: 261 páginas únicas en cada ancho 360, 390, 768 y 1280. Se contrastó el conjunto con los 261 QMD de modules/ (142 lecciones y 119 páginas complementarias). El [inventario](viewport-evidence-2026-12-27.csv) acredita los resultados del main anterior, no el nuevo head. Comprueba contención horizontal, render MathJax incluidas soluciones abiertas, navegación, referencias, imágenes y controles responsivos según el script. No certifica corrección científica, calidad visual manual, ni las siete páginas raíz. El [índice de evidencias](lesson-evidence-index-2026-12-27.csv) enlaza cada ID con documentos de revisión individual existentes (incluido documento inicial para dos lecciones), no es una nueva revisión bibliográfica.

## Material complementario corregido (issue #39)

| Página | Diagnóstico y evidencia nueva |
|---|---|
| M07 laboratorio | Ejercicios de alineamiento existentes se conservan. Se añade reto autónomo, pregunta/predicción, mutación de verdad conocida, comparación de score global óptimo con ruta posicional, derivación binomial, semilla y 200 réplicas, gráfico de media con EE, controles y transferencia a indels. A p=0,3: 0,2996 ± 0,0101 EE; extremos exactos. |
| M08 laboratorio | Conserva práctica de profundidad; extiende con comparación de media por réplica vs esperanza binomial exacta y Poisson; 100 bases, lecturas 10, profundidad 3×: 0,9577 frente a 0,9576, EE 0,0026; conservación y heterogeneidad. Gráfico original y entrega reproducible. |
| M09 laboratorio | Conserva casos de genómica, pangenoma y filogenómica. Compara distancia posicional con JC69 bajo modelo deliberadamente mal especificado, explícitamente no historia evolutiva. A p=0,6 hay 50/200 réplicas fuera del dominio y a p=0,3 hay 1/200. Solución con transferencia y limitaciones. |
| Código y figuras | discovery.py descargable y offline con CSV agregado y por réplica; reutiliza DP existente. Figuras reproducibles por scripts/figures_discovery.py; pruebas de extremos, parámetros no válidos, repetibilidad y comparación con esperanza. Recursos registrados sin cambios a licencias existentes. |

Cotejo focalizado: EMBL-EBI Training, [Pairwise sequence alignment](https://www.ebi.ac.uk/training/online/courses/guide-to-sequence-analysis-tools/sequence-alignment/pairwise-sequence-alignment/), apartados Alignment types, Scoring system, Dynamic programming; SAMtools 1.25 [coverage](https://www.htslib.org/doc/samtools-coverage), DESCRIPTION, distinción covbases, coverage y meandepth; University of Minnesota Duluth, [Mathematical Foundations of Bioinformatics, Part 1](https://www.d.umn.edu/~mhampton/Bioinformatics/Part-1/), sección Models of DNA substitution and evolutionary distance, fórmula JC69 y varianza de D. Los ejemplos, cálculos y gráficos son propios, no datos clínicos. Los localizadores privados citados antes siguen pendientes de recotejo integral; no se atribuye lectura nueva de libros privados en este lote.

## Validación y pendientes

Python 3.12.16: ejecución del script y resultados arriba; 140 pruebas, 138 satisfactorias y 2 omitidas por dependencias. Validadores de fuente/seguridad y diff check satisfactorios. Render Quarto completo, viewport del nuevo head, checks remotos y publicación pendientes. El reto M03 ya tiene evidencia anterior (PR #51); M05 #43 y M06 #41 también. M10/M11 y las otras páginas complementarias, inspección visual, cotejo bibliográfico integral y fuentes privadas pendientes; A/B y módulos posteriores explícitamente diferidos. V3.1, horas obligatorias, IDs, evaluación, puertas, proyectos, progreso y alcance se preservan; M13/M14 no iniciados.

### Corrección de CI (27-12-2026, Bogotá)

En el head 1446802575fb6f1c9d704a7843b2ec872a66096c, workflow [52200888405](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52200888405), cinco jobs aprobaron; Quarto renderizó 268 páginas, pero el job site-build 161422313633 falló en validate.py output: `unexpected output: labs/M07/discovery.py`. No se ejecutó responsive y no se fusionó. Se corrige el registro explícito de esa única descarga autorizada y se incorpora la comparación temprana entre recursos Quarto y la lista independiente de descargas para detectar desajustes antes del render. La validación de salida y las restricciones de privacidad se mantienen; no se admiten CSV generados ni otros archivos arbitrarios. Nuevo head, CI, viewport y Pages pendientes.
Revalidación local de esta corrección: source, safety y diff check satisfactorios; 141 pruebas, 139 aprobadas y 2 omitidas por dependencias. Quarto local no disponible; se requiere nuevo CI completo.
