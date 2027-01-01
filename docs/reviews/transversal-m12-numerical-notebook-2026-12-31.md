# M12 — controles numéricos, cuaderno y cotejos focalizados (2026-12-31)

Estado: candidato en revisión, no cierre de módulo ni de fase. Base pública comprobada: 845b5184798707b6a6d977936ece25a585f7a4c8; modelo original blob b3320298597fb878f3754f7a48df517bcd05c078.

## Hallazgos, corrección y evidencia

| Alcance | Hallazgo reproducido | Corrección y verificación |
|---|---|---|
| U01/L01, U01/L02 | Temperatura y tasas extremas finitas causaban pérdida de precisión o tiempos nulos; masa modificada infinita | Razones representadas y control de rango, rechazo de booleanos; pruebas de saturación, cancelación y subnormales. |
| U02/L01, U02/L02 | Inversión m/z y ppm podían desbordar; cociente DIA podía redondear a cero o cruzar un entero | Racionales de valores representados y anchuras decimales nominales; errores explícitos si el resultado positivo no es representable; pruebas del límite entero y rango extremo. |
| U03/L01, U03/L02 | Puntuaciones y probabilidades booleanas aceptadas; el umbral de coincidencias requiere dominio explícito | Validación de entradas numéricas y distancias de coincidencias exactas para los operandos representados; pruebas de rechazo y regresión. |
| U05/L01 | Norma por cuadrados desbordaba o perdía distancias diminutas; contactos podían fallar aun con comparación definida | Norma escalada y comparación exacta con umbral; pruebas de escalas 1e-200, 1e200 y extremos 1e308. |
| Laboratorio y cuaderno | Gráficos requerían identificación explícita de proteínas, umbral FDR y ejes PAE | Tres figuras originales regeneradas e inspeccionadas: escalones y acercamiento FDR, intervalos marginales con identificadores/forma/color BH, matriz PAE artificial con unidades y escalas. |

## Cotejo focalizado público
- Python 3.12, documentación fractions (constructor desde flotante o texto decimal) y Floating-Point Arithmetic, Representation Error: distinción entre precisión del valor representado y valor físico.
- Unimod 21 y 35, campos Composition, Monoisotopic, Specificity Definition y verificación; no implica evidencia experimental de sitio.
- EMBL-EBI, curso AlphaFold2, PAE (definición, figura 16 y relación con confianza local), pLDDT (confianza local y posibles razones de puntuación baja). Figuras del cuaderno propias, no derivadas de datos de AlphaFold.
- Localizadores y enlaces en recursos/BibTeX; no se afirma cotejo completo de otros capítulos, ni nueva lectura privada.

## Pruebas reproducibles locales
- 23 pruebas de M11/M12 exitosas (incluye tres grupos de casos límite nuevos).
- Las salidas completas de analyze para semillas 42 y 43 son idénticas al modelo base.
- Ejecución secuencial de todas las celdas de código del cuaderno en proceso Python limpio con dependencias científicas reales: 120 objetivos q<=0.01, 24 contrastes, 6 seleccionados, 9 grados de libertad para la semilla 43; tres figuras revisadas visualmente. No equivale a ejecución en kernel Jupyter por CI.
- Conversión local Pandoc de nueve QMD modificados; lint de notación del repositorio ejecutado sobre los nueve, sin hallazgos; pendiente render completo Quarto, cuatro resoluciones con soluciones abiertas, checks del head y publicación.

## Pendientes
Cotejo completo y consolidación privada/pública por lección y recurso, comprobación de evaluaciones y proyectos reservados sin exposición, validación editorial y científica integral. Mantener M12 en revisión y no avanzar M13/M14 hasta el cierre de la fase. No se modifican currículo, horas, objetivos ni progreso personal.

Continuidad comprobada: PR #92 M11 publicado, main 845b5184798707b6a6d977936ece25a585f7a4c8, workflow 52906236786 siete jobs exitosos incluido deploy; cinco lecciones y lab HTTP 200 con marcadores actualizados, descargas modelo/cuaderno idénticas a blobs de main.
