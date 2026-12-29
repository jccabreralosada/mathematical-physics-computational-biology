# Cotejo bibliográfico focalizado — lote 11c (28-12-2026)

Base main `2f985fb941399daf4094a54d0e5ce8ed1d1ab50b`, PR #75; [workflow 52414175028](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52414175028), seis controles y deploy satisfactorios. Pages M04.U02.L02 HTTP 200 con la nueva cita de barreras reproductivas. No había PR abierto.

Se recuperó el libro autorizado de Jin Xiong, *Essential Bioinformatics* (Cambridge University Press, 2006). Se contrastaron pasajes de los contenidos, no sólo índices, con la exposición del curso; páginas impresas verificadas (no se publican rutas ni archivos privados). Se añadieron citas de alcance explícito a once lecciones. No se atribuye lectura completa de capítulos ni validación de herramientas actuales por un libro de 2006; se conservan las fuentes actuales y las derivaciones y ejemplos originales.

| ID | Páginas impresas | Evidencia y decisión |
|---|---|---|
| M04.U03.L01 | 32–34, cap. 3 | Homología por ascendencia e identidad/similitud de secuencias; evidencia dependiente de longitud y contexto, no porcentaje de homología. Se conserva distancia de Hamming y análisis de faltantes propios. |
| M04.U03.L02 | 143–144, cap. 11 | UPGMA: unión de distancia mínima y promedio sobre todos los elementos; nodo a mitad de distancia y reloj molecular. La derivación ponderada del curso y su ejemplo se conservan. |
| M07.U01.L02 | 17–18, cap. 2 | Duplicación de registros y propagación de errores de anotación. No usar políticas históricas como descripción de APIs actuales. |
| M07.U04.L01 | 37–39, cap. 3 | Matriz acumulativa, recorrido de traceback, tres predecesores y huecos; conservar recurrencia y prueba propias. |
| M07.U04.L02 | 34, cap. 3 | Comparación local frente a global. La p. 40 describe Smith–Waterman de forma simplificada sin scores negativos; no avala la recurrencia general. La lección conserva penalizaciones negativas y reinicio en cero, con referencia a Smith–Waterman original. |
| M07.U05.L01 | 52–53, cap. 4 | Semillas de palabras cortas y búsqueda heurística. La p. 55 confunde esperanza E con probabilidad; se preserva la distinción E frente a P(N≥1), la aproximación Poisson y el límite de inferencia de función, sustentados en referencias de BLAST y Karlin–Altschul ya citadas. |
| M07.U05.L02 | 63–65, cap. 5 | Alineamiento múltiple, suma de scores de pares, enfoque progresivo. El ejemplo manual del curso es original y no valida automáticamente homología posicional. |
| M07.U06.L01 | 75–77, 85, 88, caps. 6–7 | Frecuencias por columna, cociente respecto a fondo y log-score, motivo y perfil. La formulación de p. 77 no debe interpretarse como probabilidad posterior de pertenencia a familia. Suavizado, ejemplos y modelo de fondo propios. |
| M07.U06.L02 | 79–82, cap. 6 | Cadena de estados latentes, transición/emisión, estados M/I/D y Viterbi. No equiparar HMM de perfil con HMM emisor en cada paso; forward/Viterbi del curso se conservan como derivaciones del modelo sencillo. |
| M07.U07.L01 | 190–191, cap. 13 | Superposición estructural por reducción de distancias de posiciones correspondientes; RMSD y modelo docente se conservan. No atribuir predicción moderna ni confianza AlphaFold al libro. |
| M07.U07.L02 | 34–35, cap. 3 | Distinción de alcance global/local. El proyecto, controles y secuencias son sintéticos y originales, no datos del manual. |

Se mantienen los 17 cotejos focalizados publicados en 11a–11b; con 11c se documentan 28 adicionales respecto a las revisiones anteriores al lote 11a. El cotejo de Xiong continúa para M09 y otros capítulos pertinentes; siguen pendientes fuentes de estructura y estadística del plan. No se declara cierre bibliográfico global. Sin cambios de currículo, IDs, horas, evaluación, puertas, licencias, progreso ni alcance; M13/M14 no iniciados.

Validación local: 147 pruebas (145 satisfactorias, dos omitidas), validadores fuente, seguridad y navegación, diff sin errores; once conversiones Pandoc HTML5/MathJax/citeproc sin citas no resueltas. Render Quarto y cuatro anchuras pendientes de CI.
