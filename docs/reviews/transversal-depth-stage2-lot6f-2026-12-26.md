# Auditoría transversal — lote 6f, M03 U06 (2026-12-26)

Base main: PR #54 squash be7bd6b3eed5d23fdb267db38af6ceb69d9dc2b2. Workflow 52048518250, siete jobs satisfactorios incluido deploy; Pages HTTP 200 en laboratorio M03, encabezado Controles cuantitativos U05 y valores 0,1111/0,6682 verificados. Sin PR abierto al inicio. Criterios del gobierno académico y revisión transversal 23-12. El reto de mutación sintética del issue #39 se encuentra en U02 y no se duplica.

## Evidencia individual

| ID | Revisión y controles |
|---|---|
| M03.U06.L01 | Conserva mecanismo molecular, crecimiento, umbral, calibración, error de ciclo, normalización, réplicas, sesgos y controles. Corrige índices de cantidad y notación. Deriva cociente de cocientes con factores de amplificación distintos, 2,9908 frente a 4 ideal (33,7 % de sobreestimación relativa al modelo), recuperación de caso ideal y contraste cero, referencia que cambia independientemente y límites de interpretación. Figura recalculada y ajustada para móvil; explica eje log y cruces. Ejercicio de transferencia, práctica de código y verificación de igualdad. Datos ficticios, sin protocolo experimental. |
| M03.U06.L02 | Conserva mecanismo conceptual CRISPR/reparación, evidencia causal y límites éticos, varianza binomial, mezcla, anotación del gen normal y proyecto. Separa ambigüedad de clasificación de incertidumbre de muestreo: deriva [0,25; 0,40] y [0,30; 0,35] de conteos simbólicos; diferencia entre −0,10 y 0,10, signo no identificable. Casos sin faltantes/todos inciertos, independencia de unidades y supuestos explícitos. Diferencia composición y actividad, referencias cruzadas a anotación previa de HBB. Esquema de resultados moleculares legible, con alternativas y evaluación separada; no diseño de intervenciones ni predicción clínica. |

## Materiales y fuentes

- Índices, resumen/formulario, laboratorio, README, notebook, código, pruebas, tracker; dos figuras originales regeneradas con mismo registro de activos y licencia. Inspección aislada de ambas a 310 px; no equivale a revisión visual del sitio.
- Cotejo focalizado: OpenStax Biology 2e §17.1, apartado de amplificación de ácidos nucleicos; NHGRI ficha PCR y página de edición, marco conceptual y limitaciones éticas; Pfaffl (2001), resumen público de cuantificación relativa con eficiencias distintas, DOI 10.1093/nar/29.9.e45, sin afirmar lectura íntegra. Índices públicos de NCBI Gene 3043: se contrastaron GRCh38.p14 y T2T-CHM13v2.0, cromosoma 11, coordenadas y productos de referencia, en concordancia con U01.L02 y proyecto; no se consultó la secuencia ni se revalidó la ficha completa. Klug privado no recuperado; resta cotejo bibliográfico íntegro. Modelos, derivaciones y casos originales.
- 129 pruebas locales: 127 correctas, dos omitidas por dependencias ajenas al lote. Validación de fuente, seguridad, navegación, diff, Pandoc HTML5/MathJax siete páginas sin delimitadores literales. Siete celdas ejecutadas secuencialmente (no kernel Jupyter). Quarto y navegador a 360/390/768/1280 pendientes de CI.
- Tras publicación: 124/142 primeras ampliaciones; dieciocho restantes (M01 y M02). M03 quedará cubierto por primeras ampliaciones, no validado académicamente en su totalidad. V3.1, IDs, horas, objetivos, puertas, proyectos, evaluación, licencias y progreso intactos; M13/M14 no iniciados.

## Corrección técnica PR #55 (27-12-2026)

El workflow 52055174242, job site-build 160955265645, renderizó 487 archivos y validó rutas, pero el navegador detectó desbordamiento horizontal en laboratorio M03 a 360 px (documento 390 px frente a viewport 360 px). Dos llamadas largas en código inline superaban la columna. Se separaron nombres de función y argumentos, preservando entradas, orden, resultados y notebook ejecutable. No se relajan controles ni se cambia CSS global. Revalidación fuente, seguridad, navegación, diff, Pandoc MathJax y pruebas locales; verificación Quarto y cuatro anchos pendiente del nuevo workflow. No fusionar hasta aprobación de todos los controles.
