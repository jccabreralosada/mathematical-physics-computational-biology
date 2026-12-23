# Auditoría transversal — etapa 2, lote 2e (2026-12-23)

Base: e9e4f9d9787434d25297a30c4c6fe07648d21a53 (PR #29, squash). Continúa M10.U01–U03, conservando la ampliación previa de M10.U01.L01. No modifica objetivos, IDs, horas, puertas ni evaluación; estado in_review.

| Lección | Profundización |
|---|---|
| M10.U01.L02 | Jerarquía SRA y unidades, manifiesto, tasas ponderadas y condicionales, confusión tejido/condición y motivos de no asignación |
| M10.U02.L01 | Mecanismo de empalme, coordenadas CIGAR completas, búsqueda de anclajes, STAR SJ.out.tab, uso alternativo de exones simulado |
| M10.U02.L02 | Responsabilidades por Bayes, derivación EM en simplex, longitud efectiva, conteo de genes vs estimación de transcritos, identificabilidad |
| M10.U03.L01 | Modelo multinomial ideal, derivación de CPM/FPKM/TPM y composición, ejemplo de activación con abundancia absoluta invariante |
| M10.U03.L02 | Identificabilidad de escala, prueba de robustez ideal de mediana, TMM con media ponderada y recorte, cambio global y referencias externas |

## Cotejo y límites

- Ramsden, *Bioinformatics: An Introduction*, 3.ª ed., Springer (2015), sección 14.1, pp. 224–225 impresas: microarrays, hibridación y medición de ARN. Consulta directa de esas páginas; contexto histórico, no guía moderna de RNA-seq.
- NCBI SRA Metadata and Submission Overview y RNA-Seq Gene Feature Counts (Introduction); documentación STAR (manual, Output splice junctions) y HISAT2 (What is HISAT2?); featureCounts (agrupación por gen y paired-end), Salmon 1.12 formatos de salida y manual DESeq2 estimateSizeFactors. Robinson/Oshlack (2010), DOI 10.1186/gb-2010-11-3-r25, sección de TMM, fórmula y pesos. La página GEO directa presentó un desafío, por lo que no se atribuye cotejo nuevo de esa página. Cotejo integral de biblioteca y referencias aún pendiente.
- Figuras l02–l06 inspeccionadas: relaciones anidadas de fragmentos, salto intrónico, reparto, unidades de escalas y ajuste proporcional. Los ejemplos nuevos son sintéticos y las aplicaciones no son inferencias clínicas.

## Validaciones y continuidad

Fuente, seguridad, navegación: aprobadas. 100 tests locales: 98 aprobados, dos omitidos por dependencias M06. Celdas Python M10 ejecutadas secuencialmente en espacio limpio, no kernel Jupyter. Herramientas profesionales no ejecutadas localmente. Render preliminar Pandoc no equivale a Quarto o navegador. Pendiente CI del lote y revisión científica integral; el proyecto curricular R se conserva sin cambios.

33/142 lecciones con ampliación registrada (109 pendientes); seis de doce lecciones de M10 reforzadas. Próximo: M10.U04–U06, M11–M12, M01–M07, cotejo complementarios y validación global. M13/M14 no iniciados.
