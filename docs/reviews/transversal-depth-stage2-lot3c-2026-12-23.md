# Auditoría transversal — etapa 2, lote 3c (2026-12-23)

Base: PR #38, squash a796826bf04c655572ffcfb22c920b0b5c11d5ab, workflow main 51479450483, siete jobs exitosos incluido deploy. Acceso HTTP 200 a Pages y contenido M07.U06.L02 comprobado (forward escalado, valor 0,591, control de 2000 símbolos y título avanzado). No había PR abierto. Revisión del gobierno y del informe transversal inicial.

## Decisiones y evidencia

| Lección | Revisión académica y corrección |
|---|---|
| M06.U01.L01 | Conserva invariante inductiva, alias, entorno y kernel; distingue contrato de tipo, dominio y rango. Agrega caso señal neta en UA (12/7, diferencia 5), perturbación del blanco, controles de no mutación, booleano y desbordamiento. Media finita mediante fsum y excepciones explícitas. Figura de ejecución apilada. |
| M06.U01.L02 | Conserva R/IDE, semántica de NA y matrices; precisa coerción, factores, reciclaje y ejes con ejemplo de correcciones 11/21/32/42. Contraste de medias CD3 ficticio: interceptos 10/14, coeficientes 4/−4 UA, predicciones idénticas; límites de medición y diseño. Matriz u07 preservada. |
| M06.U02.L01 | Conserva demostración constructiva del pivote; añade máscara de presencia, conteo válido versus total, demostración de media ponderada. Caso ex vivo sintético: media por célula 4 UA versus media por donante 3,5 UA; distintos estimandos y dependencia. Diagrama largo-ancho vertical y máscara explícita. |
| M06.U02.L02 | Conserva fórmulas inner/left y validaciones pandas/R; deriva outer, control de cobertura en ambos sentidos. Caso de claves duplicadas y huérfanas que cancelan conteo, media 6 → 7,5 → 28/3 UA; control de permutación y rechazo. Figura join vertical. |

Índices, laboratorio, repaso, recursos, notebook, código Python, R y pruebas actualizados. V3.1, 30 horas M06, IDs, objetivos, puertas, fixture, proyecto y estados in_review intactos. No se cambian evaluaciones, progreso ni M13/M14.

## Fuentes realmente consultadas y límites

- Python Tutorial: sección 4 (control de flujo, iteración y funciones) y 15 (representación binaria de flotantes); interpretación del contrato y ejemplos originales.
- R Core Team, An Introduction to R: índice y localizadores de secciones 2 (vectores y faltantes), 4 (factores), 5 (matrices y reciclaje). No se afirma cotejo integral del manual.
- R for Data Science 2e: capítulo 5 (introducción, datos ordenados, pivotes) y capítulo 19 (introducción, claves y tipos de unión). Referencias a capítulos 16 y 18 son ampliación de ruta de lectura, no lectura integral acreditada.
- pandas.merge: documentación de API, advertencia de nulidad, semántica de inner/left/outer y parámetros de control. La formulación de cardinalidad y los ejemplos son propios.
- La búsqueda del material privado de R de la UV no resolvió una fuente de programación básica pertinente: un HTML de material R consultado tenía FPCA y regresión funcional (fuera de alcance de U01–U02). No se certifica cotejo de la colección privada para este lote; queda pendiente localizar y comprobar recursos pertinentes, sin publicar material privado. Tampoco se certifica nuevo cotejo completo del Handbook ni de Jupyter/IDE.
- Figuras originales u01, u02 y u08 reorganizadas verticalmente para legibilidad estrecha, inspeccionadas como imágenes; datos no cambian. u07 inspeccionada y conservada. No equivale a revisión visual de la página completa.

## Comprobaciones locales y pendientes

- 112 pruebas locales (110 aprobadas, 2 omitidas por dependencias M06), incluidos controles sobre booleanos, no finitos, desbordamiento y sesgo por join. Source, seguridad, navegación y diff check.
- Celdas U01/U02 de notebook ejecutadas secuencialmente en proceso Python: vacío y duplicados rechazados, fixture conserva 40 donantes, nuevo control de metadatos corruptos rechazado. No ejecución de notebook completo ni kernel limpio local; Rscript no disponible localmente, R y Notebook íntegros pendientes de CI. Pandoc HTML5/MathJax preliminar de nueve páginas (cuatro lecciones, dos índices y tres complementos); Quarto y anchos 360/390/768/1280 pendientes de checks remotos y revisión de páginas.
- Al publicar: 78/142 primeras ampliaciones registradas; 64 lecciones de M01–M06 restantes para primera pasada. Cierre integral académico, bibliográfico, visual y complementos aún pendiente.
- Issue #39 leído: reto de reproducibilidad de colisiones corresponde a M06.U03/U04 (vectorización, lotes, gráfico e incertidumbre), se integrará en el siguiente lote pertinente; mantener práctica opcional sin alterar horas obligatorias. M05.U03/U07 se abordará durante su auditoría. Retos A/B y módulos posteriores pendientes; no se inicia M13/M14.
