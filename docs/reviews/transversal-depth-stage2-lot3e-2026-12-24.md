# Auditoría transversal — etapa 2, lote 3e (2026-12-24)

Base: PR #41, squash 98ba585eaf8cda67518e482d9a977212b2341300. Workflow main 51514944702: siete trabajos satisfactorios incluido deploy. Acceso HTTP 200 a Pages M06/lab.html y contenido nuevo verificado: 507690, 0,50769 y 782000. Sin PR abierto al inicio. Gobierno e informe inicial consultados. Comentario de publicación en issue #39 (M06).

## Evidencia por lección

| Lección | Revisión científica y corrección |
|---|---|
| M06.U05.L01 | Conserva representación, FASTA/FASTQ, complemento y prueba metamórfica. Deriva intervalo agregado ponderado por bases: 10 bases, 5 GC, 2 N, [0,50;0,70]; condicional 0,625, media por fragmento 0,75. Controles de extremos, ID parseado duplicado y alfabeto; límite lógica de composición, no función ni IC. |
| M06.U05.L02 | Conserva coordenadas explícitas X y X transpuesta, capas, memoria y persistencia. Deriva identidad de transposición con permutaciones P,Q. Caso G1 estímulo-control 3 frente a -3 por desalineación, G3 5 frente a -5; forma y total 12 no detectan corrupción. Control de IDs y permutación, selección 5,4, persistencia. Límites: tamaño de biblioteca y dos muestras, no inferencia. |
| M06.U06.L01 | Conserva separación, baseline, métricas y pipeline. Deriva dependencia de la media global de train/test y pérdida Bernoulli; caso normalización 1 frente a 6; cuatro donantes sintéticos demuestran fuga 4/4 por réplica, 0/2 por donante y 1/2 baseline. Modelo de vecino más cercano deliberadamente construido, no estima fuga en población. Control de lote y denominadores. |
| M06.U06.L02 | Conserva grafo, entornos, pruebas y hashes; precisa tolerancias, serialización, cache/freeze y ejecución explícita. Caso integrado 120 mediciones, 40 donantes, 28/12, dos ausentes, baseline 6/12, aciertos 12/12. Digest de tabla y código, mutación negativa, escenario/semilla y límites de replicabilidad. |

Índices, repaso, laboratorio, recursos, notebook, R, informe ejecutable y pruebas actualizados. Originales u11, u05, u06 y u12 regeneradas desde código con diseño vertical o compacto, valores y ejes conservados, inspección individual en montaje a ancho aproximado 250 px (imágenes aisladas, no HTML completo). Sin cambios en currículo, horas, objetivos, puertas, licencias, proyecto, evaluación, progreso o M13/M14.

## Fuentes y límites

- Biopython Sequence Input/Output, Parsing or Reading Sequences y parsers de bajo nivel: SeqRecord, parse/read, iteración. Primer token FASTA se comprobará adicionalmente con el test de duplicado en CI; no afirmamos cotejo de todos los formatos.
- AnnData API Notes y Attributes: subsetting sincronizado, views/copy, forma de layers; SummarizedExperiment viñeta sección 5.1, selección de ejes sincronizada y colData. Ejemplos de inversión de signo y permutaciones son originales.
- scikit-learn Common pitfalls, Data leakage; GroupKFold, no solapamiento de grupos; deducciones propias de Bernoulli y medias.
- Quarto Managing Execution, Freeze; Using Python, Workflow/Caching (ejecución explícita ipynb, kernel) y Python hashlib, Hash algorithms. Fuentes web consultadas en esas secciones; no verificación integral de toda API ni de los libros Handbook, R4DS, R Intro o colección UV.
- Búsqueda autorizada en Library por títulos Python Data Science Handbook, Biopython y R for Data Science sin resultados; búsqueda temática alternativa no resolvió una fuente pertinente. No se acredita cotejo privado de este lote; no se publica material privado. 
- Issue #39: M06 ya publicado (PR #41) y se conserva práctica de colisiones. M05.U03/U07 pendiente durante M05, A/B y módulos posteriores fuera del alcance actual.

## Controles locales y pendientes

- 115 pruebas locales (113 satisfactorias, 2 omitidas por falta de Bio/AnnData). Source, seguridad, navegación y diff check. Pandoc HTML5/MathJax preliminar de nueve páginas. Quarto, notebook íntegro y Rscript no disponibles localmente; control remoto obligatorio.
- Ejecución de bloques Python del informe en nuevo proceso: semilla 42, Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0; matriz [[6,0],[0,6]], exactitud 1, baseline 0,5; hash derivado cb017a019729bbe0b14bc8b9a55ab439212b4205738f32f95133883150fd1ab3. Control de fuga 1/0/0,5 y GC correcto; mutación cambia digest. Se ejecutaron semillas 42 y 43 con diseño balanceado y confundido; exactitud 1 en los cuatro casos, sin interpretar como garantía. Maquinaria de render Quarto, ejecución completa de notebook y cuatro viewports en CI; inspección integral de páginas y bibliografía pendiente. 
- Publicado este lote: 86/142 primeras ampliaciones, 56 pendientes M01–M05. M06 termina primera pasada, no cierre académico definitivo. Revisión integral de 142 y complementos aún pendiente.
