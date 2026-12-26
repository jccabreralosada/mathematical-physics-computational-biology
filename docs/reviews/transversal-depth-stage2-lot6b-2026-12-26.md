# Auditoría transversal — lote 6b, M03 U02 (2026-12-26)

Base main: PR #50, squash 52bc0a1723c1b72ba8a987cf8eb172c624055c10; workflow main 51994728654, siete jobs (incluido deploy) satisfactorios. Pages HTTP 200 en laboratorio M03, con encabezado Controles cuantitativos U01 y valores 0,381966 y 0,729844. Sin PR abierto al comenzar. Leídos gobierno académico, bibliográfico, flujo y revisión transversal inicial; issue #39 consultado. El currículo y los estados se conservan.

## Evidencia por lección

| ID | Criterio y evidencia |
|---|---|
| M03.U02.L01 | Conserva las derivaciones de fracción híbrida, doble horquilla, topología y cadena condicional de fidelidad, y ejercicios. Refuerza recuperación de polaridad, protección de reiniciación, comparación cuantitativa de los modelos de copia y distinción entre media y distribución. Diagrama original con sentido de todas las hebras y fragmentos. Caso detector: igual p y distintas oportunidades producen aproximadamente 200/100 llamadas, detecciones verdaderas 160/80; deriva r=sp+a(1-p), reconstruye p=0,00001, establece no identificación con s=a, controles sin error, selección, dependencia y unidad de análisis. |
| M03.U02.L02 | Conserva mecanismos BER/NER/MMR/HR/NHEJ, fase de lectura, VAF, dosis y variabilidad binomial. Distingue lesión, copia y diferencia persistente; examina alternativas a desaparición de marcador y normalización. Caso de 10 000 sitios: 80 TP, 20 FN, 99 FP y 9801 TN; sensibilidad 0,8, especificidad 0,99, precisión 0,447; deriva fracción positiva, caso raro 0,0741 y límites. Figuras de reparación y simulación con unidades y error Monte Carlo; miniproyecto optativo de diferencia sintética con verdad conocida. |

## Material complementario y fuentes

- Laboratorio con reto #39: hipótesis previa, algoritmo con dos sorteos por sitio, semilla 20261226, controles de detector perfecto, prevalencia cero y sensibilidad cero; 100 000 sitios por escenario, 0,01037/0,01109/0,01866/0,05048 vs teoría 0,01/0,01079/0,0179/0,0495; errores estándar y transferencia hasta un millón en bloques, memoria constante. No usa secuencias reales ni introduce horas obligatorias; no sustituye los retos de alineamiento/cobertura.
- Formulario, índices, README, notebook y recursos focalizados ampliados. Se consultaron las secciones abiertas OpenStax Biology 2e 14.3 (modelos y evidencia de densidad), 14.5 (orígenes, complejos, extremos) y 14.6 (corrección y escisión), y NHGRI SNP (definición y nomenclatura); no se reprodujeron textos ni figuras. Los casos cuantitativos son derivaciones originales verificadas con código. El acceso web directo al artículo íntegro de Meselson–Stahl y al capítulo NCBI repair devolvió una barrera de acceso. La búsqueda de la bibliografía privada pertinente no arrojó el texto de la edición: los localizadores existentes no se dan por recotejados. Queda pendiente acceso a esos archivos para revisión integral, sin redistribuirlos.
- Las tres figuras son generadas por el script original del módulo; registro del nuevo activo conforme a la convención existente, sin cambiar licencias de proyecto; se inspeccionaron aisladas a 310 px. No equivale a inspección visual de páginas completas.

## Controles y pendientes

- 125 pruebas locales: 123 pasan, dos omitidas por dependencias ajenas al lote. Fuente, seguridad, navegación, diff; Pandoc HTML5/MathJax de siete páginas sin delimitadores matemáticos literales detectados. Siete celdas Python del notebook ejecutadas secuencialmente con salidas comprobadas; no se ejecutó kernel Jupyter. Quarto completo y Chromium 360/390/768/1280 corresponden al CI; control visual manual y revisión bibliográfica integral quedan pendientes.
- Tras publicación: 116/142 primeras ampliaciones, 26 restantes (ocho M03, dieciocho M01–M02). No se declara módulo validado ni auditoría global completa. No se modifica V3.1, IDs, horas, objetivos, puertas, evaluación, proyectos, licencias, progreso ni M13/M14.
