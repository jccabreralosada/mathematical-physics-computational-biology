# Auditoría transversal — etapa 2, lote 3d (2026-12-23)

Base: PR #40, squash 970d36569e7f6ffe0217ce8a9ea252c8fe328f70; workflow main 51497596605, siete jobs exitosos incluido deploy. Pages respondió HTTP 200 a M06.U02.L02 y se comprobó contenido nuevo (28/3, 7,5, huérfanas, Nivel avanzado). No había PR abierto al comenzar. Gobierno e informe transversal inicial consultados.

## Decisiones y evidencia por lección

| Lección | Revisión académica y corrección |
|---|---|
| M06.U03.L01 | Conserva formas, ejes, broadcasting y dispersión. Añade reconstrucción CSR por punteros, cuentas de bytes y control de ejes de matriz célula-gen; distingue ceros almacenados de ausencias. |
| M06.U03.L02 | Conserva solución y residual, precisa condicionamiento; deriva regla trapezoidal para el ejemplo, compara refinamiento y error real. Mezcla de sensores hipotética: perturbación relativa de entrada cercana a 0,024 % y cambio de solución cercano a 63 %; contraste de sistema mejor condicionado, sin inferir mecanismo biológico. |
| M06.U04.L01 | Conserva densidad de histograma, escalas, accesibilidad. Deriva SD/SE y distinción de estimandos; contraste pareado por donante frente a pseudorreplicación técnica; controles de unidades, independencia y elección de barras. |
| M06.U04.L02 | Conserva normalización, máscaras y preprocesamiento; explicita pérdida por cierre composicional y analiza límites de una señal censurada artificial, variando supuesto de faltantes. Evita imputación universal y fuga de datos. |

Se preservan IDs, objetivos, horas obligatorias, puertas, rúbrica y estados in_review. Índices U03/U04, laboratorio, repaso, recursos, notebook, código Python y R, pruebas y registro actualizados. No se cambia progreso ni M13/M14.

## Reto optativo issue #39

Colisiones sintéticas, 90–120 min extra opcionales: predicción anterior a cálculo, derivación exacta con independencia y uniformidad, enumeración pequeña, comparación escalar/vectorial, lotes, curva con intervalos Wilson puntuales, transferencia a 1000 posibilidades y limitaciones. Usando Python 3.12.16, NumPy 2.3.5, pandas 2.2.3 y semilla 42: n=23,m=365, teoría 0,5072972343; curva 10120 de 20000 (0,5060; Wilson [0,49907; 0,512927]). Métodos escalar y vectorial dieron 4991 de 10000 con misma configuración; medición individual aproximada 0,0295 s frente a 0,00264 s, no benchmark universal. Arrays principales 184000 frente a 391000 bytes. Un millón por lotes de 2000: 507690, SE 0,00049994, 782000 bytes de arrays; proceso Linux independiente registró 146816 KiB RSS máximo (incluye bibliotecas). Con m=1000, n=37 es inferior a 0,5, n=38 superior. Gráfico nuevo original reproducido desde código. No se usan datos personales. M05.U03/U07 se tratará durante su auditoría; módulos A/B y posteriores pendientes.

## Fuentes consultadas y límites

- NumPy Broadcasting, Generator e integers: compatibilidad de formas y muestreo entero con extremo superior excluido; documentación pública de la API.
- SciPy Sparse Arrays User Guide y API solve/quad: almacenamiento disperso, nnz, sistema lineal y estimación de error de cuadratura.
- Matplotlib Axes.errorbar: barras de error; scikit-learn Common pitfalls y StandardScaler (introducción, preprocesamiento).
- NIST Engineering Statistics Handbook 7.2.4.1: intervalo Wilson para una proporción. Derivaciones y ejemplos sintéticos propios.
- Búsqueda por títulos de material privado (Ross, Introduction to R y Handbook) sin resultado pertinente. No se certifica cotejo completo de las referencias privadas, R4DS, ggplot2 ni del Handbook para estas cuatro lecciones. Las referencias anteriores orientan la lectura, no constituyen certificado bibliográfico global.
- Inspección de imágenes u03, u09, u10 y u04: diagramas coherentes con argumentos, leyendas y ejes presentes; conservar material existente. u13 inspeccionada, relación teoría/MC explícita. u04 tiene dos paneles horizontales; legibilidad en ancho estrecho queda pendiente de inspección de página. La inspección de imágenes aisladas no equivale a validar render de páginas.

## Controles y pendientes

- 114 pruebas locales (112 aprobadas, 2 omitidas por dependencias M06). Source, seguridad, navegación y diff check; ejecución secuencial en nuevo proceso Python de celdas hasta el reto: controles cuantitativos, datos y curva reproducibles, sin afirmar kernel limpio o notebook completo. Rscript no disponible localmente.
- Render preliminar HTML5/MathJax con Pandoc de nueve páginas; no equivale a Quarto. Render Quarto, R, notebook completo y controles 360/390/768/1280 pendientes de CI y revisión visual de páginas.
- Al publicar: 82/142 primeras ampliaciones registradas, 60 lecciones restantes para primera pasada. Cierre académico, bibliográfico y visual integral pendiente en las 142 y sus complementos.
