# Auditoría transversal — etapa 2, lote 2c (2026-12-23)

Base pública: b6bb0d9da9eb96195db52df6ef063b87b3b12dbb (PR #27, fusionado). Alcance autorizado: continuación M09–M12, revisión posterior M01–M07, cierre de recursos y auditoría integral M01–M12. No iniciar M13/M14. No cambia objetivos, horas, prerrequisitos, IDs, proyectos ni estados.

| Lección | Brecha | Intervención |
|---|---|---|
| M09.U02.L01 | Correspondencia y suficiencia euleriana resumidas; aplicación solo mencionada | Prueba inductiva, balance y conectividad, construcción por circuitos, ventanas afectadas, multiplicidades, burbuja de variantes y errores; lazos repetidos |
| M09.U02.L02 | Calidad explicada sin interpretación suficiente | N50 como cuantil por longitud, NG50 y ausencia, métricas de bloques, denominadores BUSCO, comparación con métricas conflictivas |
| M09.U03.L01 | Estructura, fase y evidencia poco desarrolladas | Predicción y evidencia, exones vs CDS/UTR, unión de intervalos, fase, dos isoformas, límites de traducción y función |
| M09.U03.L02 | Relaciones y contexto insuficientes | Evento ancestral, no transitividad, pérdida diferencial, prevalencia vs copias; comparación de proteínas con coberturas diferentes |

## Fuentes y recursos

- Consulta real de Xiong, *Essential Bioinformatics* (Cambridge University Press, 2006), cap. 17, pp. 250–251 impresas, subtítulo Genome Annotation (predicción y asignación funcional, vocabulario controlado); apoyo histórico, no recomendación de sus herramientas antiguas. No se distribuye el libro ni se atribuye lectura integral.
- Compeau/Pevzner/Tesler (2011), DOI 10.1038/nbt.2023: discusión de grafos y recorridos eulerianos y Box 1, recuperados en copias académicas accesibles; derivaciones originales en la lección.
- QUAST 5.3.0: N50/NG50 y métricas de bloques alineados; BUSCO v6.1.0, Interpreting the results; NCBI Datasets GFF3, Columns 4–9 y Attribute Specifications; OrthoFinder, Output files; MAFFT v7, Usage. Cotejo de secciones pertinentes, no revisión exhaustiva de manuales/versiones. Se añade clave NCBI para la documentación detallada y Xiong (ya existente) a la ficha del módulo.
- Inspección de las cuatro figuras existentes l03–l06: nodos, aristas y etiquetas, umbrales y ejes, intervalos y árbol; no se alteran. Las aplicaciones son situaciones sintéticas originales, no observaciones clínicas.

## Pruebas locales

Fuente, navegación y seguridad aprobadas; 98 tests, 96 aprobados y 2 omitidos por dependencias locales M06. Añadido test que verifica lazos paralelos, inicio incorrecto, tamaño externo no alcanzado y duplicación, división de una unión e intervalos solapados. Laboratorio y formulario actualizados; sin instalaciones nuevas. Render Pandoc HTML5/MathJax de las siete páginas editadas como control preliminar, sin sustituir Quarto/Chromium. Pendiente checks del PR (incluidos notebooks y navegador) y publicación; herramientas profesionales externas no ejecutadas. La revisión académica global permanece abierta.

## Continuidad

20 lecciones con ampliación registrada (5 lote 1, 4 lote 2a, 7 lote 2b, 4 lote 2c), 122 pendientes de revisión cualitativa o ampliación específica. M09 tiene seis de catorce lecciones reforzadas en lotes 2b/2c. Próximo trabajo: M09.U04–U07, M10–M12, M01–M07, cierre de laboratorios/proyectos/formularios/fuentes/recursos y validación integral. No confundir la aprobación de CI con certificación académica.
