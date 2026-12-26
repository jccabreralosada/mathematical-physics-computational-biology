# Auditoría transversal — lote 6c, M03 U03 (2026-12-26)

Base main PR #51 squash 3f853f355aff46ab8b61010075d40569d30355a2. Workflow 52008802986: siete jobs satisfactorios incluido deploy; Pages HTTP 200 en laboratorio M03, encabezado Práctica complementaria U02, 1,866, 97949 y 0,01866. Publicación de reto registrado en issue #39. Sin PR abierto. Se siguen el estándar académico, protocolo de fuentes y revisión transversal ya consultados. Issue #39: no se duplica el reto; U03 cubre expresión, que enlaza con M10.

## Evidencia por lección

| ID | Evidencia de ampliación cualitativa y controles |
|---|---|
| M03.U03.L01 | Mantiene orientación, balances dinámicos, estados estacionarios, semivida, procesamiento e identificabilidad; aclara polimerasas, UTR/CDS, diferencia entre exón y codón, productos y coordinación temporal. Figura original de dos isoformas. Deriva rendimiento de maduración y demuestra conservación de flujo, 10/50 vs 5/75 precursor/maduro con producción idéntica; casos k=0 y pérdida pre nula. Caso de dos isoformas con señales calibradas S/U: 100/70 y 100/25, proporciones 70/30 y 25/75; demuestra no identificación por señal común e incompatibilidad U>S; diferencia calibración de conteo bruto y distingue muestras independientes de lecturas. |
| M03.U03.L02 | Mantiene combinatoria, maquinaria, coste energético simplificado, balance y efectos de variantes. Tabla parcial explícita de código estándar y ejemplo comparativo con tabla mitocondrial NCBI, sin inferir origen biológico. Deriva respuesta acoplada mediante convolución, caso de tasas iguales, unidades, límite inicial cuadrático y equilibrio. RNA 34,5866, proteína 79,9153 a 10 min, vs 59,3994 con tasas iguales; comparación por cuadratura independiente y figura normalizada. Caso ocupación/flujo R=J tau derivado por tiempos acumulados, 6/2 frente a 6/4 y 9/6, distingue actividad, abundancia y síntesis, controles de residencia y abandono. |

## Materiales y fuentes

- Índices, formulario, laboratorio, notebook, código, pruebas, recursos y figuras. Se consultaron OpenStax Biology 2e §§15.3–15.5 (organización, procesamiento y traducción), catálogo NCBI Genetic Codes tablas 1/2 (convención T/U), apartado de cuantificación por uniones de Quantifying transcriptome diversity: a review y resumen de Ingolia et al. 2009 (fundamento del perfilado). Ejemplos numéricos, deducciones y gráficos originales; no se reproducen figuras/textos de terceros. No se ha podido recotejar el texto privado de las ediciones históricas en esta fase: la búsqueda del lote anterior no recuperó dichos archivos, y queda revisión íntegra de referencias al cierre. Tampoco se atribuye lectura íntegra de los artículos de síntesis/perfilado. Las nuevas referencias focalizadas están enlazadas en las lecciones y recursos.
- Figuras originales de transcripción y traducción regeneradas, nueva curva acoplada con parámetros explícitos, origen y registro de activo bajo la convención existente. Inspección aislada a 310 px: etiquetas y relaciones legibles; no es inspección integral del sitio.

## Validación y límites

- 126 pruebas locales: 124 correctas, dos omitidas por dependencias ajenas al lote. Pruebas nuevas: conservación de flujo, no identificación/incompatibilidad de señal, cuadratura de punto medio 10 000 subintervalos, tasas iguales/casi iguales, extremos y flujo. Fuente, safety, navegación y diff; Pandoc HTML5/MathJax de siete páginas sin delimitadores literales; siete celdas Python ejecutadas secuencialmente con salidas, no kernel Jupyter. Quarto y controles de Chromium 360/390/768/1280 pendientes de CI; revisión visual manual integral pendiente.
- Tras publicación 118/142 primeras ampliaciones; quedan 24 (seis M03 y dieciocho M01–M02). Esto no certifica cierre académico, bibliográfico o visual. Sin cambio de V3.1, IDs, horas, objetivos, puertas, evaluación, proyectos, licencias, progreso ni M13/M14.
