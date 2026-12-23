# Auditoría transversal — etapa 2, lote 2d (2026-12-23)

Base: 5b4b8054f9bda46beb7724a5b431a6000f0c54ec (PR #28, fusionado tras checks). Alcance: M09.U04–U07, sin alterar currículo, objetivos, horas, dependencias, proyectos, estado ni evaluación. M13/M14 no iniciados.

| Lección | Intervención académica y aplicada |
|---|---|
| M09.U04.L01 | Matriz presencia/ausencia/desconocido, monotonía, probabilidad de detección; potencial metabólico bacteriano y errores de anotación |
| M09.U04.L02 | Rutas, fase y orientación, combinaciones no observadas; inserción simulada en locus inmunitario y sesgo de referencia |
| M09.U05.L01 | Verosimilitud binaria y posterior condicional, semántica VCF, profundidad y sesgo; ejemplo 18 REF y 2 ALT |
| M09.U05.L02 | Hardy–Weinberg, varianza de muestreo y efecto Wahlund; representatividad y cotas ante faltantes |
| M09.U06.L01 | Cotas D, Cauchy–Schwarz, recombinación ideal; marcador frente a variante funcional |
| M09.U06.L02 | Derivación de mínimos cuadrados, odds y probabilidad, Bonferroni; rasgo inflamatorio sintético y confusión por estratos |
| M09.U07.L01 | Propiedades métricas y contraejemplo, derivación JC69, verosimilitud de columna; discordancia de árboles y límites del soporte |
| M09.U07.L02 | Proyecto original conservado con controles de sensibilidad, trazabilidad, interpretación y restricciones de alcance |

## Fuentes y visuales

- Consulta directa de Klug et al., *Conceptos de genética*, 8.ª ed. (2006), sección 25.2, pp. 727–728 impresas (Hardy–Weinberg), y Xiong, *Essential Bioinformatics* (2006), cap. 11, pp. 158–159 y 163–164 impresas (verosimilitud y bootstrap). No atribuir lectura completa ni recomendar herramientas obsoletas.
- Panaroo (2020, DOI 10.1186/s13059-020-02090-4), resumen y figura 1: corrección de errores de anotación/contexto; HPRC (2022, DOI 10.1038/s41586-022-04601-8), figura 3; BCFtools variant calling how-to; VCF 4.3 sección 1.6; documentación PLINK 2 LD y asociación (distinción entre LD con y sin fase); IQ-TREE tutorial. Cotejo parcial de secciones pertinentes; se añaden Panaroo y Klug a la ficha y localizadores de fuentes. No se publican libros privados.
- Inspección visual de figuras l07–l14 existentes: matriz binaria, rutas, log-verosimilitud, frecuencias esperadas, haplotipos, dispersión estratificada, distancias y acumulación. Las figuras y nuevos casos son ilustrativos/sintéticos; no constituyen evidencia clínica. La dispersión existente ilustra el fenómeno con valores distintos del nuevo ejemplo numérico.

## Validación local

- Validación de estructura curricular, notación, seguridad y navegación: aprobadas. 99 pruebas (97 aprobadas, dos omitidas por dependencias locales M06).
- Ejecución secuencial de todas las celdas Python de M09 en espacio de nombres limpio (no mediante kernel Jupyter). Se añadieron cotas de frecuencia, regresión intraestrato y distancia JC69, con controles de dominio, degeneración, saturación y desigualdad triangular.
- Render preliminar Pandoc HTML5/MathJax de once páginas; no equivale a render Quarto ni revisión de navegador. Pendientes CI, notebook bajo kernel, cuatro viewports y despliegue. Herramientas profesionales externas no ejecutadas.
- Aún falta cotejo global de laboratorios, proyectos, formulario, bibliografía, recursos y fuentes originales, incluido Lesk/Pevsner. No se declara certificado académico.

## Continuidad

28 de 142 lecciones con ampliación registrada: M09 tiene las 14 reforzadas. 114 pendientes de revisión cualitativa o ampliación específica. Siguiente: M10–M12, M01–M07, auditoría de materiales M01–M12 y validación integral. Mantener M13/M14 planificados.
