# Auditoría transversal — etapa 2, lote 2h (2026-12-23)

Base publicada: PR #32, squash 9373939ec698c7a2c971ef3985af67deb7e52ac5. Workflow main 51339984243: siete jobs satisfactorios, incluido deploy; en site-build se comprobaron los pasos Quarto render, validación de salida y Responsive browser checks, cuyo script recorre las páginas desarrolladas a 360/390/768/1280 px y revisa ecuaciones (también soluciones desplegadas), desbordamiento, navegación, controles e imágenes. Se confirmó contenido nuevo de M11.U03.L02 (Jaccard/unión difusa) en Pages. Esto acredita controles automatizados del sitio publicado, no lectura visual humana exhaustiva ni rigor científico.

Alcance: M11.U04–U05 (cuatro lecciones), índices, laboratorio/notebook, resumen y fuentes. Lectura del QMD anterior y ampliación de explicaciones originales sin modificar currículo V3.1, objetivos, horas, puertas, proyecto/fixture, IDs ni estado in_review. No hay cambios de progreso, M13/M14 ni costos nuevos.

| Lección | Evidencia y criterios |
|---|---|
| M11.U04.L01 | Define arista, componente y comunidad; construcción con distancias, unión e intersección; deduce Q agregado y delta de fusión, calcula 5/14 con puente y ARI con marginales; caso T condicionado a donante, controles de k, QC, marcadores; distingue cálculo de Leiden/CPM real. |
| M11.U04.L02 | Tipo/estado/cluster, evidencia positiva y negativa; fondo de marcador, ejemplo de inversión de ranking; rechazo, cobertura, exactitud sobre aceptados y por clase; muestra artificial inflamatoria, anotación jerárquica, validación en donantes separados y control de mezcla. |
| M11.U05.L01 | Unidad experimental y réplicas técnicas, derivación con covarianzas (y límites), efecto de diseño, suma de conteos y conservación, GLM con offset y confusión; ejemplo 8 donantes, efecto y error estándar; no confunde tamaño efectivo con donantes ni fracciones con DE. |
| M11.U05.L02 | Estimandos por sujeto y pool, denominadores/faltantes, inversión por tamaños de captura, varianza total, beta-binomial y covarianza composicional, multiplicidad con ejemplo BH y condiciones; caso cuantitativo B y controles de recuperación/etiqueta/lote. |

## Fuentes y figuras

- Newman (2010), *Networks: An Introduction*, OUP, ISBN 9780199206650, sec. 7.13.1, ecuaciones 7.66–7.70: consulta real del PDF autorizado (páginas PDF 228–229; no se identificó paginación impresa con certeza). Comparación de expectativa por grado, matriz de modularidad y doble conteo; derivación original y ejercicio con puente. No se reproduce el libro.
- Traag, Waltman y van Eck (2019), DOI 10.1038/s41598-019-41695-z: resumen e introducción/discusión de modularidad, CPM y conectividad; OSCA 3.16 sec. 7.2: comparación con referencia y selección de marcadores entre pares; Seurat PBMC3k (archivo v3.1), sección de identidad de clusters y MS4A1 como marcador orientador. No se atribuye a estos recursos prueba de especificidad absoluta de genes.
- OSCA 3.21, sec. 4.3: agregación de conteos por combinación de muestra y etiqueta; Squair et al. (2021), DOI 10.1038/s41467-021-25960-2, resumen (variación entre réplicas y falsos positivos, no artículo íntegro); Single-cell best practices, Compositional analysis, cierre composicional y necesidad de réplicas. Fuentes públicas localizadas/consultadas, no cotejo total del catálogo.
- Inspección conjunta de los cuatro originales y su código (l07 grafo con puente, l08 dos scores, l09 varianzas 4+9/m y 13/m, l10 media frente a pool). Leyendas/alt mejorados, figuras conservadas sin copiar imágenes privadas. Visibilidad del gráfico R de M10 sigue pendiente; el CI ejecuta R pero no conserva esa imagen como artefacto.

## Validación

- Seguridad de fuentes, source validator (incluido detector de notación), navegación y diff check satisfactorios. 103 tests locales: 101 aprobados, 2 omitidos por dependencias M06. Añade validación de Q con puente y gamma, rechazo de anotación, cobertura, efecto de diseño y diferencia de pool, incluido total cero. El modelo limita explícitamente vecinos no propios a diez antes de simetrizar; no cambia el fixture ni pretende replicar conectividades ponderadas de Scanpy.
- Se ejecutaron celdas del notebook de forma secuencial en un proceso Python, excepto AnnData y Scanpy/igraph ausentes en entorno; controles nuevos y fixture (756, 732, 12 donantes, conservación) aprobados. No es ejecución en kernel limpio completa. Render Pandoc HTML5/MathJax preliminar de nueve páginas; no sustituye Quarto ni navegador. Para este nuevo lote quedan pendientes CI, cuatro anchos, inspección visual del sitio publicado, cotejo completo y cierre académico global.
- Tras publicar, 49/142 lecciones con ampliación registrada; 93 todavía requieren intervención específica. El alcance siguiente es M11.U06.L02 y U07 (revisar también U06.L01 previamente ampliada), M12, M01–M07 y validación transversal de materiales y fuentes. No iniciar antes de verificar el deploy de este lote.
