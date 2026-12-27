# Auditoría transversal — lote 8b, M01 U02 (2026-12-27)

Base main: PR #61 squash 845bd888d0368ef1440ce1460a32424bf04d57e2; workflow 52149917701, siete jobs satisfactorios incluido deploy. Pages HTTP 200 en laboratorio M01, encabezado Controles cuantitativos U01, born_transfer y 117,8 verificados. Sin PR abierto al comienzo. 136/142 primeras ampliaciones publicadas. Issue #39 no asigna reto adicional a M01.

## Evidencia individual

| ID | Revisión cualitativa y evidencia de ampliación |
|---|---|
| M01.U02.L01 | Conserva objetivos, actividad frente a concentración, equilibrio dinámico, Henderson–Hasselbalch, balances, cuadrática y cúbica, capacidad diferencial, problemas y regulación abierta. Deriva residual monótono, existencia y unicidad con intervalo físico de bisección; controla especies y electroneutralidad. Caso cuantitativo de blanco y dilución de ácido, pH 3,507 a 6,979, blanco 7, contraste artefacto pH 8; añade curva original, aplicación a control de pH en ensayos y límites (temperatura/CO₂/ionicidad/calibración). Notebook ejecutado y prueba de carga, neutralidad y error de aproximación. |
| M01.U02.L02 | Conserva grupos funcionales, estereoquímica, enlace de condensación, balances de polímeros, arquitectura de membranas, efecto hidrofóbico y transferencia estructura-función; no cambia prerrequisitos. Desarrolla PC 34:1 con fórmula a partir de dos ésteres, masas neutra y protonada, cuatro candidatos restringidos y contraste 34:2, diagrama original. Distingue anotación de especie, cadenas y posiciones respaldadas; controles de matriz, estándares, blancos, réplicas, aductos, fragmentación y límites de inferencia. Notebook ejecutado y pruebas de dominio, masa y candidatos. |

## Fuentes y alcance real

Extractos accesibles cotejados en OpenStax Chemistry 2e §§14.2, 14.3, 14.6 (autoionización, fuerzas de ácido y capacidad); Biology 2e §§2.3, 3.2, 3.3 (carbono, carbohidratos y lípidos); PubChem CID 11234 y 5497103 (fórmulas de las especies), Liebisch et al. JLR 2020 doi:10.1194/jlr.S120001025 (anotación por nivel de evidencia) y LC-ESI-HRMS doi:10.1007/s00216-023-05080-0 (uso de separadores). Se aportan localizadores en recursos. No se reproduce texto ni figuras de fuentes. No se recuperaron capítulos privados para un nuevo cotejo; permanecen los cotejos históricos documentados, sin afirmación de lectura íntegra. Referencias de capítulos y evidencia privada aún requieren cierre global.

## Validación

- Fuente, seguridad pública, navegación y git diff --check: satisfactorios. 136 pruebas: 134 satisfactorias y 2 omitidas. Notebook M01: nueve celdas ejecutadas, resultados reproducidos.
- Pandoc HTML5/MathJax en las siete páginas modificadas, sin delimitadores literales detectados. Inspección visual aislada de cuatro figuras de U02 a 310 px: contenido íntegro, nuevas etiquetas legibles. Diagramas no implican datos medidos. CI Quarto/controles responsive (360/390/768/1280) pendiente de ejecución sobre el head; no se declara validación completa local en navegador.
- Tras publicación, 138/142 primeras ampliaciones; quedan cuatro de M01 U03–U04, además del cierre académico global (incluye fuentes, aplicaciones, figuras y complementos). V3.1, IDs, horas, objetivos, puertas, evaluación, proyectos, licencias y progreso intactos. M13/M14 no iniciados.
