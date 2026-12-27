# Auditoría transversal — lote 6e, M03 U05 (2026-12-26)

Base main: PR #53 squash b8374c2dce74aa6cd354ca6d44e6ef34c5ccfc85. Workflow main 52035862446, siete jobs satisfactorios incluido deploy; Pages HTTP 200 en laboratorio M03 con encabezado Controles cuantitativos U04 y valores 0,6859 y 0,01728. Sin PR abierto al inicio. Se siguen criterios de gobierno y revisión transversal del 23-12. El reto U02 del issue #39 no se duplica; U05 no introduce obligación nueva.

## Evidencia individual

| ID | Revisión y controles |
|---|---|
| M03.U05.L01 | Se conservan y contrastan meiosis, segregación, dominancia, independencia, binomial, fase, testcross, epistasis y penetrancia. Se corrigen dos fracciones mal delimitadas y notación de estimador. Derivación de verosimilitud binomial, máximo condicionado al dominio, error estándar aproximado 0,0283 con 40/200; contraste de log-verosimilitud 38,55, sin confundir con valor p ni posterior. Caso sintético de recuperación diferencial: 0,20 real se observa como 0,1111; recuperación igual cancela sesgo, fase no identificable en r=0,5. Ejercicio adicional con solución y figura de verosimilitud reproducible. |
| M03.U05.L02 | Conserva genealogías, patrones de transmisión, condicionamiento, ligado al X, varianza, evidencia y anotación normal HBB. Distingue penetrancia de medición y expresividad; tabla de tres genotipos, Bayes derivado, posteriores aa 0,7619/0,0678 con presencia/ausencia, 0,6682 con detector calibrado, control perfecto/no informativo. Amplía interpretación de varianza con covarianza positiva, 13 en lugar de 10, desplazamiento uniforme de media e imposibilidad de atribuir término compartido. No datos humanos individuales ni predicciones clínicas. |

## Materiales y fuentes

- Índices, resumen/formulario, laboratorio, README, notebook, código, pruebas y registro de figuras (Punnett y pedigrí redimensionados; curva original nueva, manteniendo convención previa de licencia). Inspección aislada de las tres a 310 px; no sustituye render de sitio en los cuatro anchos.
- Cotejo focalizado de OpenStax Biology 2e §§12.3 y 13.1: segregación, distribución independiente, recombinación y ligamiento. MedlinePlus Genetics, texto de penetrancia y expresividad y apartado Normal Function de HBB: distinción de frecuencia y manifestación, beta-globina y hemoglobina adulta. Las funciones y derivaciones son originales. Ficha NCBI Gene 3043 no recuperada directamente; no se afirma verificación en este lote de identificadores, coordenadas o versiones. No se recuperaron capítulos privados de Klug y resta cotejo bibliográfico íntegro. Referencias públicas enlazadas en el lugar pertinente.
- 128 pruebas locales: 126 correctas y dos omitidas por dependencias ajenas al lote; validación fuente, seguridad, navegación y diff; Pandoc HTML5/MathJax de siete páginas sin delimitadores literales. Siete celdas ejecutadas secuencialmente (no kernel Jupyter). Quarto y navegador 360/390/768/1280 pendientes de CI.
- Tras publicación: 122/142 primeras ampliaciones, 20 restantes (dos M03 y dieciocho M01–M02), sin confundir con cierre académico global. V3.1, IDs, horas, objetivos, puertas, evaluación, proyectos, licencias y progreso intactos; M13/M14 no iniciados.
