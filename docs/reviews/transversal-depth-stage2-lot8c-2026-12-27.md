# Auditoría transversal — lote 8c, M01 U03 (2026-12-27)

Base main: PR #62 squash 43b7dacfec06df61d758d8f1b6d93246c75c06c7; workflow 52164477102 siete jobs satisfactorios incluido deploy. Pages HTTP 200 en laboratorio M01, encabezado Controles cuantitativos U02, 760,585082 y weak_acid_with_water verificados. Sin PR abierto al comienzo. 138/142 primeras ampliaciones publicadas. Issue #39 no asigna reto nuevo a M01.

## Evidencia individual

| ID | Revisión cualitativa y evidencia de ampliación |
|---|---|
| M01.U03.L01 | Mantiene estructura, enlaces, niveles proteicos, especiación diprótica, carga, energía de plegamiento, nucleótidos y orientación; ajusta notación del pI y fracciones. Desarrolla carga media con sitios independientes, monotonía y cero, ejemplo de péptidos DDA/KKA/AAA (−2,089/+1,909/−0,091 a pH 7), pI, selección razonada de intercambio iónico, controles de pH/sal/identidad y límites de retención. Figura calculada y rediseño de bloques para lectura estrecha; notebook reproducido y pruebas de pI, signo y extremos. |
| M01.U03.L02 | Conserva derivaciones de acción de masas, conservación, transitorio cuasiestacionario, Michaelis–Menten, inhibición e identificabilidad y ejercicios. Añade caso de calibración óptica y blanco temporal, fórmula de pendiente, resultado 4 frente a 5 μM/min, comprobación de conversión inicial, residuo y comparación de hipótesis competitiva/acompetitiva a 2 y 20 mM, controles de interferencia, replicación y límites; nueva figura de progreso y dos gráficas ajustadas a ancho estrecho. Notebook ejecutado y pruebas de dominio, pendiente y residuo. |

## Fuentes y alcance real

Cotejo focalizado de extractos accesibles de OpenStax Biology 2e §§3.4, 3.5, 6.5 (estructura proteica, nucleótidos y orientación, catálisis); EMBL Protein Expression and Purification Core Facility, Ion Exchange Chromatography (signo, elución); Assay Guidance Manual, Basics of Enzymatic Assays for HTS, NBK92007 (velocidad inicial, blancos, linealidad, condiciones). Las curvas y series son originales y sintéticas. Se intentaron búsquedas en biblioteca autorizada por títulos y autores de Vega/Reyes, Klug/Cummings/Spencer y Lehninger; no retornaron los libros pertinentes completos, sólo resultados no correspondientes o documentos de planificación. No se declara nuevo cotejo privado; permanecen localizadores históricos. Paginas Babraham y videos no revalidados. Se requiere cierre bibliográfico global.

## Validación

- Fuente, seguridad pública, navegación y git diff --check: satisfactorios. 137 pruebas: 135 satisfactorias y 2 omitidas. Notebook M01: nueve celdas ejecutadas, resultados reproducidos.
- Pandoc HTML5/MathJax en siete páginas modificadas: sin delimitadores literales detectados. Inspección de seis figuras aisladas de U03 en área de 310 px; rediseñadas cuatro existentes para lectura estrecha, curvas preservadas y dos nuevas. CI Quarto y validaciones responsive (360/390/768/1280) pendientes de ejecución sobre este head. No se declara render integral local ni revisión independiente.
- Tras publicación: 140/142 primeras ampliaciones; restan dos de M01 U04, además de revisión científica, bibliográfica, visual y de complementos global. V3.1, IDs, horas, objetivos, puertas, evaluación, proyectos, licencias y progreso intactos. M13/M14 no iniciados.
