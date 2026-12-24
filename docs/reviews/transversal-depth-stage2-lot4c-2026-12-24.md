# Auditoría transversal — lote 4c, M05 U04–U05 (2026-12-24)

Base PR #44 squash f694150dbfdf0272f117155a824d00e9773d2080, workflow main 51591386019: siete jobs satisfactorios, incluido deploy. Comprobación HTTP 200 del laboratorio M05: contenido nuevo Controles cuantitativos U01/U02, 5,571 y 3,895. Se mantienen los retos optativos de M05/M06 del issue #39 ya publicados; no se introducen nuevas obligaciones. Gobierno, informe transversal y objetivos consultados.

## Evidencia de revisión por lección

| ID | Rigor, profundidad, aplicación y controles |
|---|---|
| M05.U04.L01 | Conserva construcciones Bernoulli/binomial, Poisson y NB. Desarrolla soporte, media y corrección por población finita de hipergeométrica con covarianza entre extracciones; segundo momento factorial Poisson y mezcla gamma–Poisson por integración. Compara masas y colas de igual media 10: P(K≥16) 0,005909/0,048740/0,198322, con control de truncamiento. Caso seis bibliotecas sintéticas: media 10, varianza 67,2, dispersión de momentos 0,572; exposición, sobredispersión, controles de límite y no identificación de causas. |
| M05.U04.L02 | Mantiene densidad, estandarización, derivaciones y TCL; distingue convergencia central de precisión relativa en colas binomiales y corrección de continuidad. Desarrolla CDF, densidad y cuantiles lognormales. Intensidad sintética calibrada: mediana 100, media 113,31 y región central [37,53;266,45]; 10000 simulaciones semilla 2026, media 113,3033, mediana 100,0366 y 9496 dentro de intervalo. Distingue región predictiva, SE en escala log, error Monte Carlo, saturación y ruido aditivo. |
| M05.U05.L01 | Conserva varianza insesgada, leyes límite e información de Fisher; explicita hipótesis y derivada/perfil de MV normal (incluida inexistencia del máximo interior si datos constantes). Bootstrap de media enumerando 27 secuencias, SE 0,943 vs corregido 1,155; distingue unidades independientes. Modelo Poisson con exposiciones 1,2,1 y cuentas 8,22,11: MV 10,25 y SE plug-in 1,601; deriva ambos, controla exposición unitaria y frontera, advierte sobre sobredispersión, composición y duplicar filas. |
| M05.U05.L02 | Distingue cobertura nominal y garantizada. Desarrolla densidad t mediante mezcla normal-gamma, momentos y cuantiles. Cobertura binomial exacta a n=10, p=0,05: Wald 0,40023, Wilson 0,91386; evalúa otros p y explica discreción. Caso experimental emparejado sintético: media de diferencias 2, SE 0,577, IC t [0,516;3,484], aleatorización exacta 4/64=0,0625. Diferencia nulo agudo y nulo de media, condiciones de diseño, umbral 3 y no selección retrospectiva del contraste. |

Se mantienen objetivos, prerrequisitos, ejercicios y demostraciones útiles; se amplían laboratorio, notebook, repaso e índices con resultados y controles. Casos sintéticos, no evidencia clínica. Revisión asistida, no revisión independiente.

## Fuentes y visualizaciones

- Cotejo focalizado de fuentes abiertas: MSMB cap. 8 §§8.4.1–8.4.2 (conteos y dispersión), caps. 2 y 4 (verosimilitud y remuestreo); DLMF §7.2 (funciones de error), NIST §§1.3.6.6.1 y 1.3.6.6.9 (normal y lognormal); OpenStax Introductory Statistics 2e §§7.1, 7.3 y 8.2 (TCL e intervalo t); NIST §7.2.4.1 (Wilson), Penn State STAT 414 §§16.5 y 26.4 (chi cuadrado e inferencia t) y STAT 415 lección 4 (MV). Enlaces relevantes en lecciones. No implica lectura completa de esas obras.
- Cotejados pasajes de una fuente privada autorizada sobre masas, momentos, densidad normal/estandarización y TCL. Metadatos y localizadores privados no publicados. No se localizó el manual privado de inferencia pertinente a U05; su cotejo y la revisión completa del catálogo quedan pendientes, sin bloquear esta ampliación con fuentes públicas verificadas. No se modificó el catálogo consolidado.
- Cuatro figuras originales (counts, normal, se, testing) regeneradas más compactas; se inspeccionaron aisladas a ~310 px: ejes, unidades pertinentes, curvas/puntos, leyendas y colas visibles. No equivale a render de toda la página ni modifica licencias.

## Controles y pendientes

- 119 pruebas locales: 117 aprobadas y dos omitidas por dependencias ajenas a M05. Todas las celdas de código M05 ejecutadas en secuencia en proceso Python, no kernel Jupyter. Se contrastaron ejemplos numéricos, controles de frontera, cobertura y aleatorización; validación de fuente, seguridad, navegación y diff. Conversión preliminar Pandoc HTML5/MathJax de ocho páginas; Quarto no disponible localmente. Pendientes CI y navegación/render a 360/390/768/1280 px.
- Tras publicación efectiva: 98/142 primeras ampliaciones, 44 restantes (4 M05 U06/U08, 40 M01–M04). El cierre académico, bibliográfico y visual integral sigue pendiente para el programa. Invariantes: currículo V3.1, horas, objetivos, estados in_review, proyectos obligatorios, puertas, evaluación, progreso, licencias y M13/M14.
