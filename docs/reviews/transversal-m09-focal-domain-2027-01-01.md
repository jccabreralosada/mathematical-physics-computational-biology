# M09 — recotejo focalizado y dominio numérico (01-01-2027)

Incremento de Fase 1, en revisión; no acredita cierre de módulo ni de objetivos completos. Se contrastaron secciones públicas específicas, no la totalidad de los documentos.

| Lección | Localizador | Resultado y control |
|---|---|---|
| M09.U02.L01 | Pevzner, Tang y Waterman (2001), resumen e introducción, DOI 10.1073/pnas.171285098 | Reconstrucción compatible no necesariamente única; AACA y ACAA comparten aristas para k=2. |
| M09.U02.L02 | QUAST 5.3.0 §3.1.1; BUSCO v6.1.0, Interpreting the results | NG50 indefinido si no se alcanza el umbral; marcador no detectado no prueba pérdida genética. |
| M09.U04.L02 | HPRC (2023), Discussion, DOI 10.1038/s41586-023-05896-x | Cobertura de rutas no equivale a exactitud de haplotipos observados. |
| M09.U05.L01 | VCF 4.5 §2.1 y FORMAT GL, PL, GP | Separación entre verosimilitud y posterior; ejemplo de escala Phred y prior uniforme. |
| M09.U06.L01 | PLINK 2, LD statistic reports | Diferenciar LD haplotípico y correlación de dosis; esta última indefinida con varianza nula. |
| M09.U06.L02 | PLINK 2, Association analysis y Population stratification | Tamaño por variante y patrones de componentes principales; ajuste no implica causalidad. |

Se añadieron cuatro entradas bibliográficas específicas, sin alterar horas, objetivos, dependencias, puertas ni evaluación. Se conservaron las referencias anteriores.

Modelo sintético: centrado racional exacto y conversión final controlada para pendientes, validación de etiquetas de grupo, rechazo de log-verosimilitudes no representables. Se ejecutaron 18 pruebas del conjunto M09/M10, incluidas regresiones de casos extremos (11 M09, 7 M10), y las diez celdas de código M09 en secuencia en un proceso Python con salidas regeneradas; no se acreditó un kernel Jupyter limpio. Ocho QMD pasaron conversión Pandoc con MathJax/citeproc sin avisos. La aritmética racional se limita a muestras pequeñas y valores representados; no es un método de inferencia ni una implementación escalable.

Pendientes: cotejo y cobertura de todos los objetivos y recursos, revisión científica y visual a 360/390/768/1280 px con soluciones desplegadas, render Quarto, evaluación y demás obligaciones de la auditoría. Los controles de CI y el despliegue posterior no constituyen aprobación científica.
