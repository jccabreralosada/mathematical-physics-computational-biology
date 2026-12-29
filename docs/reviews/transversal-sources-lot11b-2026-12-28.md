# Cotejo bibliográfico focalizado — lote 11b (28-12-2026)

Base: main `d1f9920fb08403dd7158e39b2466e9ad3773104d`, PR #74; [workflow 52395818756](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52395818756), seis controles y deploy satisfactorios, Pages M03.U01.L02 HTTP 200 con la nueva referencia sobre digestión con nucleasas. No había PR abierto.

## Cotejo, alcance y decisión por lección

Se recuperó la edición privada autorizada de Klug, Cummings y Spencer (2006), *Conceptos de genética*, 8.ª ed., ISBN 978-84-2055-014-5. Se cotejaron pasajes focalizados del contenido, no sólo índice. Localizadores impresos comprobados contra la paginación del PDF. Se añaden citas en el punto de uso de nueve lecciones; la exposición y los ejemplos propios se conservan. No se publica material privado ni se atribuyen al libro las derivaciones del curso.

| ID | Páginas impresas | Afirmación contrastada y límites |
|---|---|---|
| M03.U04.L01 | 453, 455, 459, 475 | Operón lac, regulación negativa por interacción represor-operador, CAP y remodelado cromatínico. Consistente; no atribuir el modelo de ocupación ni generalizar el operón a eucariotas. |
| M03.U04.L02 | 479–480, 486–487 | Modificaciones de histonas y metilación dependiente del tejido. El texto del curso conserva cautela sobre contexto, correlación y persistencia; la recurrencia de memoria es derivación propia, no evidencia de herencia transgeneracional. |
| M03.U05.L01 | 46–49, 113, 115 | Segregación equiprobable ideal, fecundación, cuadro de Punnett y ligamiento; loci próximos se asocian más que loci no ligados. El ejemplo y los cálculos del curso no son reproducción del manual. |
| M03.U05.L02 | 63–64 | Representación de genealogías y patrones autosómicos recesivo/dominante. Los patrones son idealizaciones, no reglas diagnósticas; se preservan los límites por penetrancia y evidencia molecular. |
| M03.U06.L01 | 541 | Identificación por cebadores complementarios y extensión dependiente de polimerasa; no extrapolar PCR ideal a eficiencia real de qPCR ni a cuantificación clínica. |
| M04.U01.L01 | 726–727 | Relación de frecuencias alélicas/genotípicas, p², 2pq, q² bajo unión aleatoria. El caso y los contrastes son propios; equilibrio no significa ausencia de todas las fuerzas en una población real. |
| M04.U01.L02 | 733–735 | Éxito reproductivo y supervivencia diferencial alteran la frecuencia alélica; el curso formaliza aptitudes relativas y normalización. No confundir selección con intención o adaptación individual. |
| M04.U02.L01 | 741–742 | Migración con intercambio genético, pérdida y fijación aleatorias en poblaciones pequeñas. El núcleo de transición binomial del curso es explícitamente un modelo ideal y no un dato del manual. |
| M04.U02.L02 | 759–760 | Concepto biológico de especie, limitaciones en fósiles y barreras pre/postcigóticas. No convertir una diferencia de frecuencias en diagnóstico de especiación; se mantiene el modelo propio de mezcla y divergencia. |

M03.U06.L02 (CRISPR) conserva fuentes modernas y evidencia editorial previa; la edición de 2006 no fundamenta CRISPR-Cas como herramienta de edición. No se le asigna una referencia retrospectiva.

Los 17 cotejos privados focalizados de 11a–11b no equivalen a cierre de todas las lecturas bibliográficas del plan. Continúan pendientes los capítulos pertinentes de Xiong y Vega Castro/Reyes Montaño, Klug para otras lecciones de genética y otros textos de estadística/matemáticas del plan. Se conserva la auditoría cualitativa de 142 lecciones, 126 páginas complementarias y 180 figuras ya publicada. No se cambia progreso, V3.1, horas, objetivos, evaluación, puertas, licencias ni alcance.

Validación local: 147 pruebas (145 satisfactorias, dos omitidas), validadores fuente, seguridad y navegación; diff sin errores después de retirar un espacio final preexistente; nueve conversiones Pandoc HTML5/MathJax/citeproc sin citas no resueltas. Render Quarto y comprobación a cuatro anchuras pendientes de CI.
