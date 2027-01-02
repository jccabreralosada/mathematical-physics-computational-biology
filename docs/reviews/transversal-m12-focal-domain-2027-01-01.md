# M12 — recotejo focalizado y controles de registros

Fecha: 1 de enero de 2027. Estado: en revisión, no cierre integral.

| Lección | Fuente pública consultada | Alcance contrastado |
|---|---|---|
| U03.L02 | Elias y Gygi (2007), pp. 208, 210–211, Assumption 1 y Concatenated database searches | Solapamiento de péptidos y competencia conjunta; no prueba de corrección +1 ni control de FDR de proteínas. |
| U04.L02 | Ritchie et al. (2015), Blocking and random effects y Testing for DE | Correlación intrabloque y moderación por característica; no crea unidades biológicas ni valida directamente intensidades proteómicas. |

Se consultaron extractos pertinentes con localizadores, no lectura íntegra. Ejemplos originales: intersección de 10 secuencias en bases de igual tamaño; tres pares con diferencias 1, 2, 1, media 4/3 y SE 1/3. Se conserva separación de niveles FDR e inferencia diferencial.

- Antes, qvalues y bh con iteradores de un solo paso lanzaban TypeError. Se materializan una vez y preservan orden de entrada; se verifican igualdad con listas, entrada vacía y rechazo de mediciones inválidas. 25/25 pruebas M11/M12, incluidas pruebas de dominio y proyecto.
- M12 notebook: ocho celdas de código ejecutadas secuencialmente en proceso Python nuevo con éxito, no ejecución en kernel Jupyter limpio. Semilla 42: 120 objetivos con q ≤ 0,01; 24 proteínas sintéticas contrastadas, seis seleccionadas P00–P05, nueve grados residuales. P00 efecto 1,49037 y SE 0,07442. No prueba control poblacional de FDR ni potencia, no realiza proteómica experimental ni predicción estructural. No guarda resultados del cuaderno ni figuras incidentales.
- Pendientes: evidencia por objetivo/recurso, revisión visual y de notación renderizada con Quarto, pruebas y verificación de publicación. Sin cambios de currículo, tiempo, evaluación, proyectos ni puertas de aprendizaje.
