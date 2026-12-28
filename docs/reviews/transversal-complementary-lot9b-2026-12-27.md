# Auditoría complementaria — lote 9b (27-12-2026, Bogotá)

Base: PR #65 publicado, squash d0051c36d6ebe4804870fd5d58e17a738b8e4ae2, [workflow main 52214483889](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52214483889), siete jobs satisfactorios incluyendo deploy. Se consultaron los laboratorios M07, M08, M09 en Pages (HTTP 200 y encabezados de retos de mutación, cobertura y distancias presentes), y descarga discovery.py (HTTP 200). Se registró publicación en #39. Sin PR abierto y main coincidente antes del nuevo lote.

## Evidencia del material complementario

| Página | Diagnóstico y ampliación |
|---|---|
| M10 laboratorio | El proyecto existente con NB, tres métodos R y verdad simulada se conserva. Faltaba exploración optativa repetida de sesgo e identificabilidad con diseño modificable y contraste teórico. Generador Poisson aditivo original, 12 donantes con 3 tamaños de diseño, efecto de lote 0/15, condición 0/5, 100 réplicas por variante; contraste agrupado y estratificado. Para efecto 5 y lote 15, esperanzas 5/10/20 y medias 4,790/9,813/20,013; estratificado 4,790/4,824/no identificable. Nulo desbalanceado media 4,778 frente a −0,233. Control determinista con medias exactas y casillas vacías. |
| M11 laboratorio | Conserva QC, scRNA, pseudobulk, proyecto PBMC y notebook. Se añade agrupamiento de dos centros sobre tres conteos con peso de dimensión técnica, 12 donantes y 240 células por réplica, semillas y desplazamientos por donante. Verdad usada sólo para validar etiquetas después del agrupamiento. Con lote 15 y pesos 0/1/2: concordancia tipo 0,977/0,521/0,506 y lote 0,507/0,966/0,985. Control gamma=0, comparación de permutación de etiquetas, inicialización degenerada y número de fallos (1/100 en una configuración). No inferencia por célula ni evaluación clínica. |
| Código/figuras | Script compartido descargable discovery_omics.py, biblioteca estándar, semilla y réplicas parametrizables, carpeta nueva con manifiesto, CSV por réplica y resumen. Dos figuras originales regeneradas por scripts/figures_omics_discovery.py, inspeccionadas aisladamente a resolución de origen, con escala, leyenda, unidad y EE. No se confunde incertidumbre de Monte Carlo con incertidumbre biológica. El código no sustituye los laboratorios obligatorios. Descarga única añadida a allowlist independiente y recursos Quarto; control de paridad source satisfactorio. |

## Cotejo focalizado

- DESeq2, [Analyzing RNA-seq data with DESeq2](https://bioconductor.posit.co/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html), apartados Model matrix not full rank y Linear combinations: columnas idénticas, confusión perfecta y falta de comparación identificable. No se atribuye al software el contraste aditivo docente.
- [Single-cell best practices, Annotation](https://www.sc-best-practices.org/cellular-structure/annotation/), apartado From markers to cluster annotation, distinción entre agrupamiento y asignación de tipo mediante marcadores, necesidad de evidencia de contexto; no se afirma que este reto implemente su algoritmo.
- Se localizaron Squair et al. 2021 DOI 10.1038/s41467-021-25960-2 y metadatos; el texto completo en Nature y PMC no fue accesible en la consulta actual (bloqueo temporal). No se atribuye recotejo integral nuevo. Los localizadores privados anteriores siguen pendientes. Los escenarios, código y gráficos son originales, no datos clínicos.

## Validación y pendientes

Ejecución Python 3.12.16 con 100 réplicas y semilla 42 (manifiesto, 2000 registros por réplica y 20 filas de resumen, respectivamente total de experimentos y escenarios), resultados reproducidos. Pruebas 144: 142 satisfactorias y dos omitidas por dependencias; validadores fuente/seguridad, navegación y diff check satisfactorios. Se detectó y corrigió el falso positivo de notación del nombre discovery_omics.py colocándolo en código inline; sin cambio a detector. Quarto local no disponible: CI del nuevo head con render, viewport, links, despliegue y descarga pendientes.

No se cierra la auditoría por CI; aún falta revisar material complementario restante, siete páginas raíz, evaluación visual integral y recotejo de bibliografía (incluidos archivos privados). V3.1, horas obligatorias, IDs, objetivos, puertas, proyectos, evaluación, licencias y progreso intactos. Se difieren A/B y módulos no desarrollados. No iniciar M13/M14.
