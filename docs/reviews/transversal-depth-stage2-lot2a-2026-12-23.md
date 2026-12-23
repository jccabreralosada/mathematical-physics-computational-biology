# Auditoría transversal — etapa 2, lote 2a (2026-12-23)

Alcance autorizado: M01–M12, 142 lecciones, laboratorios, proyectos, formularios, bibliografía y recursos. Se mantiene M13/M14 sin desarrollo hasta resolver la auditoría. Este lote no cierra la etapa ni certifica validez académica. Base main: 10f5e7143a90d04daef3ea53500a0c389a69e0ca (PR #25).

## Inventario y cribado de los 12 módulos

| Módulo | Lecciones | Páginas complementarias (incluye índices) | Situación de revisión de profundidad |
|---|---:|---:|---|
| M01 | 8 | 8 | 8 por revisar |
| M02 | 10 | 9 | 10 por revisar |
| M03 | 12 | 10 | 12 por revisar |
| M04 | 10 | 9 | 10 por revisar |
| M05 | 16 | 12 | 16 por revisar |
| M06 | 12 | 10 | 12 por revisar |
| M07 | 14 | 11 | 14 por revisar |
| M08 | 10 | 9 | 5 ampliadas; 5 por revisar |
| M09 | 14 | 11 | 14 por revisar |
| M10 | 12 | 10 | 1 ampliada; 11 por revisar |
| M11 | 14 | 11 | 1 ampliada; 13 por revisar |
| M12 | 10 | 9 | 2 ampliadas; 8 por revisar |
| **Total** | **142** | **119** | **9 ampliadas; 133 por revisión cualitativa** |

Se ejecutó un cribado del fuente de las 261 páginas: las 142 lecciones presentan los tres niveles, los quince encabezados exigidos y soluciones desplegables. El detector de matemáticas sin tipografía no detectó incidencias en esas páginas. Los checks de fuente y navegación verifican manifiestos, horas, objetivos, activos referenciados y descargas existentes. **Son indicadores estructurales; no prueban que las explicaciones, soluciones, citas o figuras sean suficientes, correctas o accesibles.** Se registran por ID en transversal-audit-tracker-2026-12-23.csv los casos ampliados y los pendientes. Una lección que pase la revisión cualitativa sin cambios se conservará y su evidencia se documentará; no se exige ampliarla artificialmente.

## Revisión cualitativa y corrección (M08.U01–U02)

| Lección | Deficiencia identificada | Mejora aplicada |
|---|---|---|
| M08.U01.L01 | Cadena de medición y selección demasiado condensadas, ejemplo insuficiente | Entidades y trazabilidad, variable indicadora, derivación por Bayes, casos límite, duplicados/UMI, manifiesto y caso aplicado con dos bibliotecas |
| M08.U01.L02 | Tecnología enumerada sin explicación suficiente, consenso sin demostración | Principios físicos, modelo de observación y Bayes, demostración de mayoría, dependencia, casos límite, repetición y comparación razonada |
| M08.U02.L01 | Solapamiento y N50 sin derivación; aplicación breve | Intervalos semiabiertos, inclusión-exclusión, algoritmo de N50, distinción mediana, pares y huérfanos, caso de observabilidad |
| M08.U02.L02 | Derivación probabilística incompleta; error de base, cobertura y heterogeneidad demasiado breves | Inversión Phred, agregado no lineal, Binomial → Poisson y linealidad, umbrales, ejemplo de Jensen con límites y caso de cobertura desigual |

Se conservaron IDs, horas, objetivos, evaluación, navegación, proyecto y figuras. Se ampliaron las síntesis U01/U02, el formulario, las prácticas guiadas y los ejemplos del laboratorio. Se inspeccionaron visualmente las figuras l01–l04 (cadena, consenso, geometría, Poisson): se mantienen porque representan las relaciones descritas; se mejoraron pies o texto alternativo. No se atribuye inspección visual a otras figuras.

### Fuentes cotejadas

- Xiong, *Essential Bioinformatics* (2006), cap. 17, pp. impresas 245–249 (PDF pp. 259–263): contexto histórico de secuenciación, restricciones de extremos y ensamblaje, incertidumbre de base. Se cotejaron estos pasajes del libro privado; no se redistribuye el libro ni sus imágenes.
- Sanger et al. (1977), PNAS 74(12), 5463–5467, DOI 10.1073/pnas.74.12.5463: resumen del artículo (terminación de cadena); texto completo no cotejado en esta sesión.
- Illumina, «How SBS chemistry works»; PacBio, «How it works» (CCS); Oxford Nanopore, «How are the bases identified?». Se cotejaron principios tecnológicos y no se adoptan métricas comerciales.
- Cock et al. (2010), DOI 10.1093/nar/gkp1137, secciones «PHRED scores and the QUAL format» y «Sanger FASTQ format»; Galaxy Training Network, «Quality Control» y «Mapping» (paired-end FASTQ files); SAMtools coverage, manual, DESCRIPTION y opciones de filtrado.
- Los modelos probabilísticos, demostraciones y escenarios numéricos son desarrollos originales didácticos; no observaciones instrumentales ni pacientes. Resta el cotejo integral de las demás fuentes del módulo y del programa.

### Evidencias técnicas y numéricas

- Validación local de fuente, navegación y seguridad: sin errores. 97 tests del repositorio, 95 aprobados y 2 omitidos por dependencias M06. Pandoc HTML5/MathJax: 19 páginas M08 sin delimitadores matemáticos detectados en texto renderizado (no sustituye Quarto ni navegador).
- Python: selección 0,8 y 0,5; consenso independiente 0,104 con error 0,2. Solapamiento 50 y hueco central 50; N50 7. Referencia circular: semillas 42/43, suma exacta 3000, amplitudes a uno 0,963/0,959, a dos 0,786/0,831, a tres 0,608/0,578. Predicciones ideales 0,9502/0,8009/0,5768. Se ejecutó el modelo M08 y se conservan los resultados del proyecto.
- El notebook completo y Quarto (más revisión de los anchos 360/390/768/1280 y soluciones desplegadas) se verifican mediante CI. Herramientas externas profesionales permanecen optativas; no se ejecutaron localmente en este lote.
- No se inicia estudio, no se cambia estado in_review ni se declara una revisión humana independiente.

## Continuidad

Siguiente lote: M08.U03, U04 y U05.L01 y cierre de revisión de todos sus recursos. Después M09, M10, M11 y M12 y revisión cualitativa M01–M07, incluyendo los recursos de cada uno. Cierre global de los 12 módulos exige cotejar las 142 lecciones y 119 páginas complementarias, comprobar los proyectos y laboratorios por módulo, resolver hallazgos y verificar despliegues; las nueve primeras ampliaciones también están sujetas a ese cierre. No equiparar publicación progresiva a validación científica.
