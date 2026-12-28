# Auditoría transversal — lote 8d, M01 U04 (2026-12-27)

Base main: PR #63 squash 789bb3827992d512b9da8818fb43af2d8d5ba11a; workflow 52178803013 siete jobs satisfactorios incluido deploy. Pages HTTP 200 en laboratorio M01, encabezado Controles cuantitativos U03, assay_rate y peptide_charge verificados. Sin PR abierto al comienzo. 140/142 primeras ampliaciones publicadas. Issue #39 no asigna reto nuevo a M01.

## Evidencia individual

| ID | Revisión cualitativa y evidencia de ampliación |
|---|---|
| M01.U04.L01 | Conserva termodinámica, primera y segunda leyes, potencial químico, equilibrio y redox, balance de diez etapas de glucólisis y regeneración NAD. Desarrolla ecuación de balance de marca en reservorio único, solución exponencial, inversión para flujo y semimarcaje; P=10, flujos 1 y 5, fracciones 0,1450 y 0,5057. Control de flujo nulo, saturación, precursor, abundancia natural y límites de identificación de rutas. Nueva figura de marcaje y esquema de glucólisis dispuesto verticalmente, notebook y pruebas. |
| M01.U04.L02 | Conserva compartimentos, ocho reacciones TCA, cadena, gradiente electroquímico, Nernst, balances de ATP y lanzaderas, regulación y dinámica de flujos. Desarrolla caso operacional de respirometría con basal 100, fondo 15, ATP asociado 60/30, fuga 25/55, reserva 50/20; balance, normalización, controles y límites de inferencia. Describe perturbar gradiente frente a medir ATP sin protocolo experimental. Nueva figura de OCR, esquema respiratorio en dos paneles y gráfica de energía adaptada; notebook ejecutado y pruebas. |

## Fuentes y alcance real

Cotejo focalizado de extractos de OpenStax Chemistry 2e §16.4 (Gibbs y equilibrio), Biology 2e §§7.2–7.4 y 7.7 (glucólisis, piruvato/TCA, fosforilación oxidativa, regulación); Jang, Chen y Rabinowitz (2018), Metabolomics and Isotope Tracing, sección de cinética de marcaje y tamaño de reservorio; Brand y Nicholls (2011), Assessing mitochondrial dysfunction in cells, control respiratorio celular y fondo no mitocondrial. Las figuras y ejemplos son originales y sintéticos. Las páginas Reactome de glucólisis y TCA no devolvieron texto legible para nuevo cotejo; no se afirma lectura de rutas completas. Los localizadores previos de bibliografía privada siguen pendientes de recotejo; búsqueda previa de biblioteca y nueva búsqueda en Drive no recuperaron el libro Lehninger. No se redistribuye material protegido.

## Validación

- Fuente, seguridad pública, navegación y git diff --check: satisfactorios. 138 pruebas: 136 satisfactorias y 2 omitidas. Notebook M01: nueve celdas ejecutadas, resultados reproducidos.
- Pandoc HTML5/MathJax en siete páginas modificadas sin delimitadores literales detectados. Inspección visual aislada de cinco figuras U04 en área de 310 px; tres existentes mejoradas, dos nuevas. CI Quarto y responsive 360/390/768/1280 pendientes para el head. No equivale a render integral local ni revisión independiente.
- Este lote completa la cobertura de primera ampliación de las 142 lecciones cuando se acredite su publicación. El cierre científico, recotejo de catálogo privado y fuentes, comprobación integral de índices, laboratorios, resúmenes, figuras y páginas complementarias siguen pendientes. No declarar cierre académico ni cambiar status. V3.1, IDs, horas, objetivos, puertas, evaluación, proyectos, licencias y progreso intactos. M13/M14 no iniciados.
