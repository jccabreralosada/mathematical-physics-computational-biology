# M06 — recotejo focalizado U01/U06 y contratos (01-01-2027)

Incremento parcial de Fase 1; no cierre. Contraste de extractos de documentación pública oficial:

| Lección | Localizador | Alcance |
|---|---|---|
| M06.U01.L01 | Python Tutorial §15 y math.isclose | Error de representación; tolerancia absoluta cerca de cero, comprobación de finitud distinta. |
| M06.U01.L02 | R Intro §§2.4–2.5 | Máscaras de NA/NaN, comparación, valores no finitos; denominadores observados. |
| M06.U06.L01 | scikit-learn Common pitfalls, Data leakage, GroupKFold | Transformaciones ajustadas sólo en entrenamiento, grupos disjuntos y número de folds. No garantiza balance por clase. |
| M06.U06.L02 | Quarto Managing Execution, Freeze, Caching y Notebooks | Entradas externas, caché y ejecución explícita de notebook; render no implica recomputación. |

Los enlaces y claves BibTeX se registran en las lecciones. Se corrigieron dominios: entradas/sumas no representables en media, matrices de conteos vacías, claves de réplica o metadatos incompletos y marcadores no numéricos/infinitos; ausencias intencionales se preservan. Pruebas Python (15, incluyendo Bio y AnnData, entorno local) y script R con Bioconductor y proyecto completados. Se ejecutaron secuencialmente 12 celdas de código del notebook, no mediante kernel limpio; no se regeneraron sus salidas guardadas. Casos artificiales, sin datos de pacientes. La comprobación de R no equivale a equivalencia bit a bit con Python. Pendientes publicación, revisión de notación y visuales a cuatro anchuras, cotejo íntegro por objetivo y ejecución del informe Quarto.
