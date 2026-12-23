# Auditoría transversal — etapa 2, lote 3a (2026-12-23)

Base publicada: PR #36, squash 75abea23ab6525f29d0783629f70b89c6494381c, árbol 20d47b94c842265726ebd7106bf238bfb9407832. Workflow main 51438352380: siete jobs satisfactorios, incluidos notebook M12, sitio, responsive y deploy. Verificación efectiva de Pages en M12.U05.L02: 0,00833, señuelo 101, gráfico reorganizado, nivel avanzado separado en tabla de contenido. No se inicia otro lote antes de publicar 3a.

Alcance: seis lecciones M07.U01–U03, complementos, notebook, modelo y pruebas. Conservación de contenidos anteriores: definiciones, derivaciones, ejemplos, ejercicios y navegación, salvo correcciones explícitas; mismo currículo V3.1, IDs, horas, objetivos, puertas, estado in_review y proyecto.

| Lección | Evidencia de profundidad, aplicación y controles |
|---|---|
| M07.U01.L01 | Separa memoria de parser por registro de implementación que almacena todo; carpeta temporal, huellas, estados de grep y pipefail, conteos por donante vs por lectura (3/4 vs 1/2), entrada corrupta y faltante. Figura l01 vertical. |
| M07.U01.L02 | Conserva clasificación de bases, cardinalidad y procedencia; unión sin versión que duplica conteos, claves de entidad, cobertura y ambigüedad de catálogo ficticio (2/3, 1/3, 1/3), sin atribuir función ni alelo. Figura l02 conserva relaciones gen-transcrito-proteína. |
| M07.U02.L01 | Phred+33 y caracteres de calidad, límites del parser, expectativa y probabilidad independiente (0,101 y 0,1009), media Q no equivalente a media p, bibliotecas de 100 bases (0,1 vs 5,05 errores esperados), retención y calibración. Figura l03 eje logarítmico interpretado. |
| M07.U02.L02 | Conversión de región y sitio de longitud cero, fase CDS por hebra, ejemplo de unión exónica (6 bases, no 8), control de intervalo adyacente, referencia y bloques de CIGAR. Figura l04 mantiene límites visibles. |
| M07.U03.L01 | Desglose de CIGAR por eje, bits combinados, anclaje y genotipo multialélico, registros sintéticos 4/5 antes de filtros y 1/2 vs 2/3 después, calidad no disponible y duplicados. Figura l05 preserva huecos. |
| M07.U03.L02 | Intensidades normalizadas a máximo y suma, mzML y almacenamiento, AnnData con clave y capas, Newick sin escala, integración ficticia por donante con D3 faltante y permutación de ejes; ninguna inferencia clínica o correlación poblacional. Figura l06 reordenada verticalmente y rotulada sin escala de árbol. |

## Bibliografía cotejada y limitaciones

- Xiong (2006), *Essential Bioinformatics*, cap. 2 pp. 14–18 (PDF 28–32), lectura real de archivos primarios, anotaciones, curación, enlaces y propagación de errores. Se contrasta con referencias actuales; no se reproduce texto ni se publica archivo privado autorizado.
- U01: Bash local ejecutado con pipefail y archivos artificiales; manual GNU web no accesible en esta ejecución. RefSeq About (colección y curación), Ensembl release 116 (Stable IDs, Versioning, cambio de anotación no implica cambio de versión), EMBL-EBI About UniProt (Swiss-Prot y TrEMBL); la página de UniProtKB devolvió fallback JS. No se consultan registros HLA reales.
- U02: Cock et al. DOI 10.1093/nar/gkp1137, tabla de variantes ASCII y offset; Biopython SeqIO (formatos), BED v1 §1.3, GFF3 columnas 4–5 y 8–9 (sitios, fase y atributos), página Ensembl GFF/GTF localizada. La aplicación numérica es original.
- U03: SAM v1.6, §1.4 (bit 0x4, 0x10), VCF v4.5 §1.6 (REF y base de anclaje); AnnData API (obs, obsm, raw, layers), Newick PHYLIP (ramas y topología), Martens et al. DOI 10.1074/mcp.R110.000133 (resumen y esquema de XML/arreglos binarios del artículo). Se mantienen localizadores a las especificaciones; no se ejecutan lectores completos de formatos binarios ni se declara validación de datos reales.
- Las seis figuras se inspeccionaron como montaje de archivos reales; l01 y l06 se adaptaron a una columna, generadas por el script original y vistas a 360 px de ancho de imagen. No hay activos externos ni cambios de licencia. Esto no equivale a render integral de las páginas, especialmente a 390/768/1280 px, pendiente de CI y revisión visual.

## Controles y pendientes

- Ejecutado Bash: 3 y 1 encabezados, 7 y 2 líneas, originales con SHA-256 intactos, archivo ausente estado 2, pipeline fallido estado 1.
- 110 pruebas locales: 108 aprobadas, 2 omitidas por dependencias M06. Nuevas comprobaciones de caracteres de calidad, expectativa, independencia, unión de intervalos y casos límites, filtrado por bits y calidad, identidad de ejes y rechazo de faltantes/duplicados. Source, seguridad, navegación y diff check satisfactorios.
- Todas las celdas del notebook M07 ejecutadas secuencialmente con Python: filtros 1/2 y 2/3, error por IDs detectado, proyecto preservado. Kernel limpio CI pendiente.
- Pandoc HTML5/MathJax preliminar de 13 páginas (seis lecciones, tres índices de unidad, cuatro complementos); seis títulos de nivel avanzado presentes. Quarto, controles navegador 360/390/768/1280 y publicación efectiva del lote pendientes; CI no es revisión científica independiente.
- Una vez publicado: 66/142 primeras ampliaciones registradas; quedan 76 M01–M07 en primera pasada, más cotejo integral de fuentes, revisión científica/visual global y materiales asociados. No se cambia progreso ni se desarrolla M13/M14.
