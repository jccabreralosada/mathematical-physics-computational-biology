# Auditoría transversal — etapa 2, lote 2b (2026-12-23)

Base: a2efbfa72a545e63dc3be5f52dd30f54e25e349e, PR #26. M01 es referencia cualitativa de profundidad, no umbral de palabras ni módulo exento de revisión. Se mantiene alcance M01–M12 (142 lecciones, 119 páginas complementarias), sin iniciar M13/M14 ni estudio formal.

| Lección | Hallazgo | Intervención |
|---|---|---|
| M08.U03.L01 | QC superficial, denominadores y calidad no conectados | Medición vs representatividad, justificación de agregación, error esperado/calibración, comparación de bibliotecas y ejercicios |
| M08.U03.L02 | Recorte sin desarrollo suficiente de mecanismos y selección | Adaptadores y modelo nulo explícito, balance de bases/pares, Bayes, sensibilidad y caso de selección |
| M08.U04.L01 | Mapeo como enumeración de herramientas | Índice y candidatos, costo, exactitud de semillas, cadenas, orientación y MAPQ, región repetida |
| M08.U04.L02 | CIGAR y cobertura sin reconstrucción suficiente | Campos/operaciones, cursores, denominadores, conservación y caso comparativo con ceros |
| M08.U05.L01 | Diagrama confundía QC e input de mapeo | Separación de datos e informes, camino crítico, contratos y caso de reproducibilidad |
| M09.U01.L01 | Referencia, huecos, fase y sesgo demasiado breves | Representación vs genoma, coordenadas, fase no identificable, región inmunitaria simulada |
| M09.U01.L02 | Reconstrucción y límites insuficientemente explicados | Derivación de unión y costo, ambigüedad exacta, sesgo de referencia, ausencia aparente |

Además se corrige la desigualdad de avance estequiométrico de M01.U01.L01, sin atribuir revisión integral a M01. Se amplían laboratorio y formulario M08 y práctica U01 de M09. Se inspeccionaron las figuras M08 l05–l09 y M09 l01–l02; se regeneró el DAG M08 y se oscureció el hueco en l01 de M09 para mejorar contraste. Se conservan objetivos, horas, IDs, navegación y proyectos.

## Evidencia bibliográfica

Cotejo de documentación pertinente (no de cada página de cada recurso): FastQC, módulo Adapter Content y documentación de diagnósticos; MultiQC, reconocimiento y agregación de informes; fastp y Trimmomatic, opciones y tratamiento de lecturas; Bowtie 2, BWA-MEM2, Minimap2, descripción de búsqueda y modos; SAM v1, campos, CIGAR, bandera y MAPQ no disponible; SAMtools, documentación de comandos y coverage; Galaxy Training Network, QC. Para M09: HPRC, Nature 2023, DOI 10.1038/s41586-023-05896-x, resumen y contexto de referencia; SPAdes, secciones Command line options/Output y tutorial de ensamblaje De Bruijn de Galaxy; NCBI GFF3 y versionado de ensamblajes; descripción de métricas QUAST. Los casos y derivaciones son originales, no medición biológica. Se mantiene pendiente cotejo bibliográfico integral, incluidos libros privados según pertinencia y localizadores exactos.

## Pruebas

- Fuente, seguridad y navegación local correctas; 97 pruebas, 95 aprobadas y 2 omitidas por dependencias M06. Pandoc HTML5/MathJax sin delimitadores matemáticos literales en 11 páginas modificadas; no sustituye Quarto ni comprobación en navegador.
- M08: política longitud mínima 6 deja dos registros, 12 bases, 1 única, 1 sin coincidencia, 3 descartadas, amplitud 6/31. Caso palindrómico obtiene dos hebras en una posición. CIGAR 2S3M1I2M2N1M, POS 10, intervalo [9,17), 9 bases de lectura y 6 observadas. Q30 vacío no definido.
- M09: ATACA y ACATA tienen el mismo multiconjunto de 2-mers, pero distinto de 3-mers. Pruebas ejecutadas localmente. Herramientas profesionales opcionales no ejecutadas; no afirmar equivalencia del modelo docente.
- Pendiente CI de este PR, render Quarto, notebooks, accesibilidad/navegador a los cuatro anchos y despliegue posterior.

## Estado y continuidad

16 lecciones con ampliación registrada (5 lote 1, 4 lote 2a, 7 lote 2b); 126 todavía pendientes de ampliación o revisión cualitativa específica. M08 tiene sus diez lecciones ampliadas pero no certificadas; M09 tiene dos de catorce trabajadas en este lote. Todas las 142 lecciones y recursos quedan sujetas al cierre integral, cotejo de fuentes y validación técnica. M01 a M07 se revisarán igualmente, no basta la profundidad relativa de M01. Mantener estado in_review, continuar M09–M12 y M01–M07, sin declarar cierre hasta cumplir el estándar completo.
