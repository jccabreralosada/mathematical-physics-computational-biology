# Auditoría transversal — etapa 2, lote 2g (2026-12-23)

Base: 00e80133c8c07401d33567201980bc05e9e3cfcf (PR #31 publicado: workflow main 51317027334 éxito incluido deploy; contenido nuevo comprobado en M10.U06.L02 en Pages). Alcance M11.U01–U03 y complementarios. V3.1, IDs, horas, objetivos, puertas, fixture, proyecto y estado in_review preservados. No se toca progreso ni M13/M14.

| Lección | Evidencia de revisión y mejora |
|---|---|
| M11.U01.L01 | Jerarquía donante-muestra-barcode, esperanza y varianza total, Bayes de captura, caso de composición vs estado y ejercicio de estimandos por donante; figura l01 y OSCA multisample. |
| M11.U01.L02 | Captura y transcripción inversa, unidad de UMI, derivación ocupación y probabilidad de colisiones, saturación de marcador; figura l02 y resumen Smart-seq2 de Picelli et al. |
| M11.U02.L01 | Reconstrucción valores/índices/punteros CSR, condición de ahorro, capas y unión exterior, caso de característica no medida; figura l03 y API AnnData/concat. |
| M11.U02.L02 | Diferencias daño/multiplete/ambiente, fracción mitocondrial y sobreposición de puntos, mezcla invertida y no identificabilidad, filtros con retención diferencial; figura l04 y Quality Control de Single-cell best practices. |
| M11.U03.L01 | Varianza de proporciones multinomiales, efecto log, Pearson y variantes HVG; cambio composicional y marcador raro; figura l05 (pie corregido: sólo fracciones), API Scanpy y Normalization. |
| M11.U03.L02 | PCA y traza; afinidades gaussianas, simétricas y cola pesada de t-SNE, perplejidad; unión difusa y pérdida UMAP; comparación Jaccard, lote y límite de interpretación; figura l06 y fuentes originales/guía. |

## Cotejo bibliográfico y visual

- Díaz Monroy y Morales Rivera (2012), *Análisis estadístico de datos multivariados*, 1.ª ed., pp. impresas 281–283 (PDF 309–311): consulta directa de las páginas de covarianza, traza, estandarización y varianza explicada. Se reutiliza referencia sin redistribuir libro privado. No se identificó en esa consulta un manual privado actual de scRNA-seq, por lo cual se usan fuentes modernas públicas para los protocolos.
- Picelli et al., DOI 10.1038/nprot.2014.006: resumen y límites de método, no protocolo íntegro. OSCA multisample: descripción del enfoque por muestras y pseudobulk. OSCA QC (versión 3.19, métricas y diferencias de tecnología), Single-cell best practices: Quality Control (corrección ambiental, dobletes por captura) y Normalization (residuos de Pearson). API AnnData (obs,var,layers y matrices pareadas) y concat (relleno exterior), API Scanpy highly_variable_genes (escalas por variante). Van der Maaten y Hinton (2008), secciones 2–3 y ecuaciones 1–5; UMAP guía How UMAP Works (unión difusa y entropía cruzada). Consulta de secciones pertinentes, no cotejo íntegro de todas las referencias.
- Inspección visual conjunta de originales l01–l06 y contraste con código generador; se mejoran pies, explicaciones y texto alternativo. l03 ilustra matriz, no almacén CSR interno; l04 tiene perfiles repetidos superpuestos; l05 sólo fracciones; l06 colorea verdad artificial, no etiquetas inferidas. No se publican datos reales. La inspección visual del nuevo gráfico R de M10 permanece pendiente; CI anterior ejecutó R con éxito, pero no conservó su imagen como artefacto y R local no está disponible.

## Verificación

- Fuente, seguridad, navegación y diff check satisfactorios. Detector de notación encontró identificadores de la API HVG con guion bajo sin protección; se corrigieron con código en línea y se revalidó. 102 pruebas locales: 100 aprobadas, dos omitidas por dependencias M06.
- Celdas Python de M11 ejecutadas secuencialmente en el entorno local (excepto dos celdas que requieren AnnData y Scanpy/igraph no instalados); controles nuevos y fixture sin cambios aprobados. No se presenta como ejecución en kernel limpio ni como ejecución de UMAP/Leiden. Render Pandoc HTML5/MathJax preliminar de doce páginas. Pendientes controles CI, Quarto y cuatro viewports obligatorios, además de revisión científica global.
- Al publicar, 45/142 lecciones con ampliación registrada; 97 pendientes de intervención específica. Continuar M11.U04–U07, M12, M01–M07 y revisión integral de materiales/fuentes. No declarar cierre académico de ninguna fase por CI ni extensión.
