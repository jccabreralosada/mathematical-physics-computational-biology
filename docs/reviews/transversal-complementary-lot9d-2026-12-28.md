# Auditoría complementaria M01–M04 — lote 9d (28-12-2026, Bogotá)

Base: PR #67 publicado, squash `146f21ba7935a33397127532d4450ab295f6086d`; [workflow main 52245152523](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52245152523), siete jobs satisfactorios (incluido deploy). Se comprobaron las siete páginas raíz en Pages (HTTP 200), plantilla con cuatro expresiones matemáticas renderizadas, glosario con Pseudobulk y ex vivo, y ruta M12 en guía. Log de site-build 161563498308: 268 páginas por cada ancho 360, 390, 768 y 1280 (1072 registros), no sólo resultados del PR. Sin PR abierto al comprobar antes de preparar el lote.

## Material complementario

Se revisaron los 20 índices de unidad y cuatro índices de módulo, cuatro formularios, cuatro laboratorios y cuatro páginas de recursos; las ampliaciones previas de lecciones y sus evidencias individuales se conservan. Se contrasta contenido, no longitud; los formularios incorporan transferencia con resolución posterior a una pregunta independiente, sin alterar evaluación formal.

| Página o conjunto | Evidencia y decisión |
|---|---|
| M01 índice y U01–U04 índices | Ruta de química fundamental a bioenergética, páginas de unidad con objetivos y vínculos a capítulos. Conservados; las 25 h y objetivos no cambian. |
| M01 formulario | Conserva balances, convenciones, cinética y límites. Caso nuevo de tampón 20/100 mM y ácido 2 mM: pH 5,824/5,965; variación de energía −1,00/−0,20 kJ/mol para reacción que consume protón. Control sin adición, agotamiento y distinción dirección/velocidad. |
| M01 laboratorio | Conserva dilución (6,25 mL), controles de matriz, transferencia de Born, especiación, cinética, marcaje/OCR y proyecto de estructuras/rutas; 9 celdas de código ejecutadas. |
| M01 recursos | Conserva localizadores históricos y extractos abiertos por unidad; recotejo puntual de Henderson–Hasselbalch; no nuevo acceso a Lehninger ni capítulos privados. |
| M02 índice; U01–U02 índices | Ruta de geometría, microscopía, membrana y potencial; conservados. |
| M02 U03–U05 índices | Se sustituyen cierres genéricos por verificaciones específicas: cinética de receptor/lavado, estados cromosómicos y diferencias entre división y muerte. |
| M02 formulario | Caso esferas 4/12 µm, permeabilidad fija: tiempos 6,67/20 s, concentración a 20 s 9,60/7,06 mM; controles de gradiente nulo y permeabilidad cero, geometría y límites. |
| M02 laboratorio | Conserva A/V, difusión, Nernst, señal, segregación y recambio, segmentación, tetradas y proyecto celular con procedencia de imágenes. 6 celdas ejecutadas. |
| M02 recursos | Cotejos históricos por unidad sobre microscopía, transporte, circuito, receptores, ciclo y muerte; no se recotejaron libros privados. |
| M03 índice; U01–U06 índices | Reordena los párrafos U04–U06 para seguir ruta; conserva índices de unidad, anotación, regulación, herencia y medición. |
| M03 formulario | Aclara orientación de cociente normalizado A/B; caso con eficiencias distintas, cálculo 1,662, inversión 0,602, ideal incorrecto 2. Controles, estabilidad de referencia y producción/degradación no identificables por una medición. |
| M03 laboratorio | Preserva ejercicios de coordenadas, mezcla, isoformas, expresión, ligamiento, qPCR y proyecto HBB; reto optativo #39 se mantiene. 7 celdas ejecutadas. |
| M03 recursos | Se incorpora evidencia focalizada de ecuación 1 y definición control menos muestra de Pfaffl, ya citado en U06. Se conservan referencias históricas sin afirmar acceso nuevo a capítulos privados. |
| M04 índice; U01–U05 índices | Conserva cinco unidades y amplía orientación del índice con selección/medición, deriva/estructura, árboles y calibración, coherente con las lecciones. |
| M04 formulario | Añade mezcla de poblaciones en equilibrio: 68/64/68, H=0,32 frente a 0,5 y déficit 0,36; derivación por varianza ponderada, control de frecuencias iguales, alternativas. Precisa dominio de mutación, Jukes–Cantor, ultrametricidad y diversidad. |
| M04 laboratorio | Conserva simulación Wright–Fisher, árbol, saturación, composición, Euler y proyecto GAPDH con secuencias anotadas, atribución y controles; 7 celdas ejecutadas. |
| M04 recursos | Corrige encabezado que clasificaba textos abiertos como privados; añade dos extractos académicos sobre efecto Wahlund; localizadores históricos Klug y Xiong conservados, no recotejados. |

## Cotejo y validación

Consultas focalizadas reales: [OpenStax Chemistry 2e 14.6](https://openstax.org/books/chemistry-2e/pages/14-6-buffers), extracto de ecuación y supuesto de concentraciones; [OpenStax Concepts of Biology 3.5](https://openstax.org/books/concepts-biology/pages/3-5-passive-transport), extracto de transporte pasivo y selectividad; [Pfaffl, NAR 29 e45](https://pmc.ncbi.nlm.nih.gov/articles/PMC55695/), resumen e introducción, y [ecuación 1 y definiciones](https://www.gene-quantification.eu/pfaffl-nar-2001.pdf#page=3); [UniBS Evolutionary Genetics, diap. 24](https://www.gdc-docs.ethz.ch/UniBS/HS2020/PopGen/handouts/UniBS20_PopGen_08_PopulationSubdivision_Fstatistics.pdf#page=20) y [Auckland, p. 128](https://www.math.auckland.ac.nz/class786/lectures/Fel_pop_gen.pdf#page=138), estructura y mezcla de poblaciones. No son lecturas íntegras. Los casos son originales; no se publican libros ni datos privados.

Se ejecutaron las 29 celdas de código de los cuatro notebooks en cuatro procesos Python limpios (código extraído de los JSON, no Jupyter: dependencias de kernel no instaladas). Salida 0 en cada proceso. Navegación, validadores fuente y seguridad y diff check satisfactorios; 147 tests: 145 satisfactorios y dos omitidos. El render local Quarto no está disponible; CI del nuevo head, squash y publicación todavía pendientes.

Falta revisar material complementario M05–M12, figuras (registro y evaluación visual integral), recotejo privado autorizado y validación final. No se afirma cierre académico por CI ni por conteo. V3.1, IDs, objetivos, horas, proyectos, puertas, licencias y progreso intactos; ningún módulo M13/M14 iniciado.
