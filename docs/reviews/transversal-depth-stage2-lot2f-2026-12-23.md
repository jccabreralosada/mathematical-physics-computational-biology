# Auditoría transversal — etapa 2, lote 2f (2026-12-23)

Base exacta: f2aabe12fc34245b374c356b708c6ddec9a9df3e (PR #30, squash). Workflow de main 51294040202 completado con éxito, incluido deploy. Se comprobó en Pages M10.U03.L02 con el desarrollo TMM y aplicación de composición. Alcance: M10.U04–U06, índices, repaso, recursos, laboratorio y controles. No altera V3.1, IDs, horas, objetivos, puertas, proyecto ni estado in_review.

| Lección | Intervención y evidencia |
|---|---|
| M10.U04.L01 | Definiciones de confusión, interacción y covariable; prueba de invariancia con columnas dependientes; contraste dentro de lote y ejemplo de cultivos ficticios con interacción; figura l07 y ejercicio de cuatro celdas. |
| M10.U04.L02 | Dimensiones, covarianza, condición de Lagrange, traza y empate de autovalores; cuatro muestras, lote explica 80 % y estímulo 20 %; escala y controles; figura l08. |
| M10.U05.L01 | Integración gamma–Poisson, varianza relativa y piso por dispersión; comparación de profundidad y donantes independientes; figura l09 y respuesta con offset. |
| M10.U05.L02 | Contraste y covarianza, diferencias Wald/QL/voom, definición FDR y regla BH, efecto e incertidumbre de dos genes artificiales; figura l10 y solución con covarianza. |
| M10.U06.L01 | Inversa MA, ceros, z-score, comparación de escalas y ejemplo de mezcla sin regulación; figura l11, contraste entre p y magnitud. |
| M10.U06.L02 | Media generadora, parámetros y verdad conocida; FDP, sensibilidad y Jaccard, límites de una realización y transferencia a protocolo futuro; figura l12 y prueba de falsos descubrimientos. |

## Fuentes, activos y límites

- Consulta directa autorizada de Díaz Monroy y Morales Rivera, *Análisis estadístico de datos multivariados*, Universidad Nacional de Colombia, 1.ª ed. 2012, sección 7.4.1–7.4.2, pp. impresas 281–283 (PDF 309–311): problema de covarianza, trazas, interpretación y estandarización; se cotejó título y edición. La exposición, ejemplos y derivaciones son propios; no se redistribuye el libro ni sus figuras.
- Cotejo de Love et al. (2014), DOI 10.1186/s13059-014-0550-8, modelo NB, función de varianza y contrastes; Law et al. (2014), DOI 10.1186/gb-2014-15-2-r29, descripción de estimación media-varianza y pesos de precisión; viñeta DESeq2 secciones Model matrix not full rank y MA-plot; sección 2.12 del manual edgeR de desarrollo consultado. Versiones del R local no cotejadas porque no está instalado; CI prueba las versiones que instala. No se afirma lectura de todos los capítulos ni cotejo nuevo de todo el catálogo.
- Inspección visual conjunta de l07–l12 y contraste con código generador: matriz con dígitos, PC1/PC2, curva NB, barras BH, MA y efectos descriptivos. Se añadieron pies interpretativos y alt específicos, sin alterar las seis imágenes. El gráfico diagnóstico R añade leyendas de lote y condición y varianza explicada; su inspección tras ejecución permanece pendiente. No se presentan datos simulados como observaciones clínicas.

## Validaciones y continuidad

- Fuente, seguridad, navegación y git diff --check aprobados. 101 pruebas locales: 99 aprobadas, dos omitidas por dependencias M06. Celdas Python de M10 ejecutadas secuencialmente en espacio limpio (no kernel Jupyter); generador original conserva los resultados de referencia. Render preliminar Pandoc HTML5/MathJax de doce páginas satisfactorio (no equivale a Quarto ni navegador). No se ejecutó R ni Quarto localmente; CI debe ejecutar notebook limpio, R, render Quarto y cuatro viewports. No se simula revisión independiente.
- Controles de FDP/sensibilidad y Jaccard añadidos al modelo y notebook con caso conocido, universo explícito y casos degenerados. El análisis R no cambia contraste, filtro ni inferencia, sólo explica codificación del gráfico. Se conserva evidencia, estado y límites.
- Al publicar: 39/142 lecciones con ampliación registrada, 103 pendientes de intervención específica; M10 completa ampliación de 12 lecciones. No es auditoría académica final. Pendiente cierre de materiales, bibliografía restante y validación científica/visual global. Siguiente M11–M12, M01–M07, complementarios y cierre. M13/M14 planificados, progreso intacto.
