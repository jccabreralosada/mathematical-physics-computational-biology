# Auditoría transversal — lote 4a, M05 U03/U07 (2026-12-24)

Base PR #42 fusionado en 3772109de684f45058e81af0a5c601b09c99af2d; main workflow 51532896493 siete jobs satisfactorios, deploy incluido. HTTP 200 a M06/lab.html, contenido nuevo verificado («Controles cuantitativos U05», «Controles cuantitativos U06», 0,625 y donor_leakage_demo). Sin PR abierto al inicio. Gobierno, informe transversal e issue #39 consultados. M06 termina primera pasada, no certificación integral.

## Evidencia por lección

| Lección | Correcciones y controles |
|---|---|
| M05.U03.L01 | Mantiene axiomas, conteo, Bayes y selección; añade derivación de complemento por cadena condicional, casos límite y diferencia independencia de extracciones vs eventos de parejas. Placa artificial: 90 positivos verdaderos, 495 falsos, posterior 0,15385 frente a 2/3 con otra tasa base; control negativo/positivo y límites de generalización. |
| M05.U03.L02 | Conserva masa/densidad, CDF y descomposición; deriva esperanza y varianza del número de pares bajo uniformidad, independencia por pares no mutua, distingue evento de conteo. Mezcla sintética de estados celulares, media 4 y varianza 5, dentro 1/entre 4; peso 0,9 da media 2,4 y varianza 2,44. Covarianza de medias y cota para rho. |
| M05.U07.L01 | Conserva prueba de insesgadez por asignación y diseño factorial; ejemplo 160 células en 8 donantes, varianza 0,38125 frente a 0,025, efecto de diseño 15,25. Comparación con 16 donantes y 10 células. Contrastes por lote 2 frente a 7 confundido, interacción 3; fija errata que confundía dos condiciones de efectos principales (no B=0/T). |
| M05.U07.L02 | Conserva derivación y contraste individual/múltiple; deriva cota SE Monte Carlo y distingue intervalo puntual, potencia analítica 0,293 y 0,807, rechazo 0,508 por confusión a n=16 frente a 0,05 en balance; controles de unidad, diseño y modelo. |

Reto adicional issue #39 en el laboratorio y enlaces desde índices U03/U07: 90–120 min optativos, sin alterar horas, objetivos, proyecto, puertas ni evaluación. Pregunta/predicción, hipótesis, enumeración, derivación exacta, aproximación con límite, Python estándar autocontenido, puente a R probado de M06, tabla, curva, Wilson, control de borde, ejercicio de transferencia. No se usan IDs reales, no recomendación de claves de producción.
Ejecutado: 365 códigos, n=22/23 exacto 0,4756953/0,5072972; curva 10000 ensayos por punto con semillas 2026+i, n=23 hits 5089, SE 0,0049992; Wilson [0,499100;0,518693], n=15 no cubre puntualmente la teoría (no se cambió semilla). Un millón de ensayos (n=23, semilla 2026, lote 2000) dio 507393 colisiones, 0,507393, SE 0,000499945, Wilson [0,506413;0,508373], duración observada 7,47 s en un proceso local (no benchmark universal). No se exige ejecutar un millón para completar contenido central. M06 correspondiente ya publicado (PR #41), A/B y posteriores pendientes.

## Fuentes realmente consultadas

- Se cotejaron pasajes pertinentes de un manual privado autorizado. Por privacidad, no se publican su identificación, localizadores ni material de la colección. Se mantiene pendiente el registro bibliográfico privado verificable y la revisión de otras referencias previamente indexadas.

- OpenStax Introductory Statistics 2e, §3.3 (reglas de probabilidad) y §4.2 (momentos discretos). MIT 6.042J, capítulo 16, sección 16.4, complemento y coincidencias; NIST Handbook 7.2.4.1, Wilson; MSMB cap. 1, Monte Carlo y §1.4.1 potencia; cap. 13, Randomization y diseño. Cotejo focalizado, no lectura integral de todos los textos. Ejemplos y derivaciones propios.
- Figuras originales events, cdf, design y power regeneradas con mayor proporción vertical o tamaño compacto; se conservan valores, ejes, casos y leyendas. Nueva curva collisions generada con resultados de código, inspección de imágenes aisladas a ancho aproximado 310 px; no revisión de páginas completas ni certificación de 4 viewports. Activo original con licencia pendiente de definición como otros del curso (no se modifica licencia).

## Controles y pendientes

- 117 pruebas locales (115 aprobadas, 2 omitidas por dependencias M06 ajenas al lote). Controles de enumeración exacta, estabilidad, errores de dominio, invariancia por tamaño de lote, reproducibilidad, momentos y potencias. Código de todas las celdas M05 ejecutado secuencialmente en proceso Python local; no kernel Jupyter limpio. Source, seguridad, navegación y diff check. Pandoc HTML5/MathJax preliminar de 9 páginas; Quarto no disponible localmente. R nuevo no se ejecuta localmente: se enlaza reto R de M06 publicado y comprobado en CI. Quarto, checks remotos y 360/390/768/1280 pendientes; cierre académico/bibliográfico/visual integral posterior.
- Tras publicación de este lote: 90/142 primeras ampliaciones, 52 restantes M01–M05 (12 M05 y 40 M01–M04). No declarar auditoría integral finalizada. Sin cambios al currículo V3.1, estados in_review, IDs, horas, objetivos, evaluación, proyectos, puertas, privacidad, progreso ni M13/M14.

La página consolidada de bibliografía y recursos se conserva en su versión anterior; su actualización queda pendiente de revisión de privacidad. Las fuentes públicas y localizadores abiertos se documentan aquí y en las lecciones, sin redistribuir documentos privados.
