# M08 — recotejo focalizado U01–U05 e identidad de registros (01-01-2027)

Incremento de Fase 1, en revisión. Contraste acotado de extractos públicos; no equivale a cobertura integral de objetivos.

| Lección | Localizador | Contraste |
|---|---|---|
| M08.U01.L01 | Galaxy QC, Sequence Duplication Levels | La fracción de secuencias repetidas no identifica moléculas originales. |
| M08.U02.L01 | iSeq, especificaciones, nota de longitud de lectura | Dos mates por fragmento no son dos unidades biológicas independientes. |
| M08.U03.L01 | FastQC, Per Base Sequence Quality, Summary y Warning | Soporte por posición, resúmenes y criterios de alerta no intercambiables. |
| M08.U03.L02 | fastp, input and output | Balance de pares completos, huérfanos y descartes; comprobar productos y denominadores. |
| M08.U04.L01 | SAM v1 §1.4, MAPQ, campo 5 | Valor 255 reservado para ausencia, no probabilidad estimada. |
| M08.U05.L01 | Galaxy, Running a workflow y Viewing a workflow report | Definición, invocación, reporte y reutilización; no confundir historial con reproducibilidad independiente. |

Localizadores y claves bibliográficas en las lecciones y recursos. Se reprodujeron dos fallos del modelo docente: QC de un iterador no materializado y doble contabilización de una pareja repetida. QC materializa una vez y rechaza IDs duplicados; el filtrado de pares rechaza repeticiones aun si ambos mates se descartan. Preserva IDs distintos con secuencia idéntica. El laboratorio y el README explican los contratos.

Pruebas locales: 10/10 (nueve previas, una nueva con subcasos); proyecto original con 5 y 16 bases asignadas únicas antes/después, reconciliación de cobertura, sensibilidad a longitud, cero denominador y determinismo. Seis celdas de código del notebook se ejecutaron secuencialmente en un proceso Python nuevo; el intento de kernel Jupyter no pudo arrancar en el entorno local y no se declara ejecución en kernel limpio ni regeneración de salidas. Ocho QMD pasaron Pandoc MathJax/citeproc; no es render Quarto ni inspección visual. Pendientes PR, CI, publicación, auditoría completa por objetivo y recursos, revisión visual a cuatro anchuras. No se han ejecutado herramientas externas optativas, ni se modifican evaluación, horas, requisitos o reto optativo.
