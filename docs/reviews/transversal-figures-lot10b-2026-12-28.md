# Auditoría transversal de figuras M05–M08 — lote 10b (28-12-2026)

Base main: PR #71 squash `1f92d1456d85948a02b56e91d85550d664542350`. [Workflow main 52322367070](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52322367070): siete jobs satisfactorios, incluido deploy. Pages: M02/U04/L01 y M04/U05/L01 HTTP 200, nuevos textos visibles (curva de densidad ilustrativa y ocre tramado). Sin PR abierto al iniciar.

Inspección visual de 56 PNG mediante láminas por módulo, cotejo con pies, alt, registro de activos y generadores. Se reinspeccionaron las seis imágenes regeneradas. Revisión científica/editorial asistida de figuras sintéticas y esquemas originales, no peer review ni verificación de cada fuente externa. Sin licencias nuevas; el registro conserva «pendiente de definición».

| Activo | Lección declarada y página de inserción | Generador | Evidencia y decisión |
|---|---|---|---|
| `assets/m05/bh.png` | M05.U06.L02; `modules/M05/U06/L02.qmd` | `scripts/figures_m05.py` | Rangos 1–4 cumplen umbral 0,05i/5; k=4, quinto p=0,2. PNG conservado. |
| `assets/m05/cdf.png` | M05.U03.L02; `modules/M05/U03/L02.qmd` | `scripts/figures_m05.py` | Saltos 0,25/0,5/0,25; uniforme lineal en [0,2]; pie y alt distinguen masa puntual y diferencia de alturas, no área bajo CDF. PNG conservado. |
| `assets/m05/cluster.png` | M05.U08.L02; `modules/M05/U08/L02.qmd` | `scripts/figures_m05.py` | Grupos {0,1} y {5,6}, centros 0,5 y 5,5; frontera 3. PNG conservado. |
| `assets/m05/collisions.png` | M05.U07.L02; `modules/M05/lab.qmd` | `scripts/figures_m05.py` | 365 claves, teoría y MC Wilson; cruce 0,5 cerca de n=23; miniproyecto #39. PNG conservado. |
| `assets/m05/counts.png` | M05.U04.L01; `modules/M05/U04/L01.qmd` | `scripts/figures_m05.py` | Media común 10, varianzas 5,10,60; marcas diferentes; cola fuera de rango explícita. PNG conservado. |
| `assets/m05/descriptive.png` | M05.U02.L02; `modules/M05/U02/L02.qmd` | `scripts/figures_m05.py` | Datos 1,2,2,4,11; media 4 y mediana 2; separación vertical sólo gráfica. PNG conservado. |
| `assets/m05/design.png` | M05.U07.L01; `modules/M05/U07/L01.qmd` | `scripts/figures_m05.py` | Balance 4 por celda frente a diagonal de 8; valores y escala permiten lectura sin color. PNG conservado. |
| `assets/m05/eigen.png` | M05.U02.L01; `modules/M05/U02/L01.qmd` | `scripts/figures_m05.py` | Círculo transformado por matriz simétrica; semiejes 3 y 1, vectores ortogonales. PNG conservado. |
| `assets/m05/events.png` | M05.U03.L01; `modules/M05/U03/L01.qmd` | `scripts/figures_m05.py` | Intersección indicada; áreas ilustrativas no representan probabilidades. PNG conservado. |
| `assets/m05/functions.png` | M05.U01.L01; `modules/M05/U01/L01.qmd` | `scripts/figures_m05.py` | Saturación 12c/(3+c), punto (6,8) y asíntota 12. PNG conservado. |
| `assets/m05/normal.png` | M05.U04.L02; `modules/M05/U04/L02.qmd` | `scripts/figures_m05.py` | Normal estándar y zona central ±1,96, área aproximada 95 %. PNG conservado. |
| `assets/m05/pca.png` | M05.U08.L01; `modules/M05/U08/L01.qmd` | `scripts/figures_m05.py` | Puntos en y=x/2; ejes ortogonales, PC2 sin variación. PNG conservado. |
| `assets/m05/power.png` | M05.U07.L02; `modules/M05/U07/L02.qmd` | `scripts/figures_m05.py` | Curvas crecen con n y efecto; umbral 0,8; tres trazos identificables sin color y alt ampliado. PNG regenerado. |
| `assets/m05/projection.png` | M05.U01.L02; `modules/M05/U01/L02.qmd` | `scripts/figures_m05.py` | x=(3,1), proyección (1,2), residuo (2,−1), producto escalar cero. PNG conservado. |
| `assets/m05/regression.png` | M05.U06.L01; `modules/M05/U06/L01.qmd` | `scripts/figures_m05.py` | OLS intercepto 5/6, pendiente 1,5; residuos verticales con signos. PNG conservado. |
| `assets/m05/se.png` | M05.U05.L01; `modules/M05/U05/L01.qmd` | `scripts/figures_m05.py` | 4/√n; puntos n=16,64 y SE=1,0,5. PNG conservado. |
| `assets/m05/testing.png` | M05.U05.L02; `modules/M05/U05/L02.qmd` | `scripts/figures_m05.py` | Dos colas de normal nula, área total aproximada 0,05. PNG conservado. |
| `assets/m06/u01.png` | M06.U01.L01; `modules/M06/U01/L01.qmd` | `scripts/figures_m06.py` | Secuencia código/entorno/kernel/pruebas; reinicio detecta estado oculto. PNG conservado. |
| `assets/m06/u02.png` | M06.U02.L02; `modules/M06/U02/L02.qmd` | `scripts/figures_m06.py` | Tres filas antes y después; metadatos únicos S1→B1 y S2→B2. PNG conservado. |
| `assets/m06/u03.png` | M06.U03.L01; `modules/M06/U03/L01.qmd` | `scripts/figures_m06.py` | Densa 1600 MB; CSR 12nnz+4(n+1) bytes, log-log; estimación no medición. PNG conservado. |
| `assets/m06/u04.png` | M06.U04.L02; `modules/M06/U04/L02.qmd` | `scripts/figures_m06.py` | Conteos 10/30 y 20/60; proporción 1/4,3/4 invariable; trama preexistente. PNG conservado. |
| `assets/m06/u05.png` | M06.U05.L02; `modules/M06/U05/L02.qmd` | `scripts/figures_m06.py` | Matriz y transpuesta; contraste blanco en celda 5. PNG regenerado. |
| `assets/m06/u06.png` | M06.U06.L01; `modules/M06/U06/L01.qmd` | `scripts/figures_m06.py` | Separación por donante antes de ajustar; evaluación fija. PNG conservado. |
| `assets/m06/u07.png` | M06.U01.L02; `modules/M06/U01/L02.qmd` | `scripts/figures_m06.py` | Dos filas y tres columnas; índices R y Python desplazados en uno; contraste blanco en celdas 5 y 6. PNG regenerado. |
| `assets/m06/u08.png` | M06.U02.L01; `modules/M06/U02/L01.qmd` | `scripts/figures_m06.py` | Cuatro pares distintos; pivote conserva valores 10/20/30/40; máscara explícita. PNG conservado. |
| `assets/m06/u09.png` | M06.U03.L02; `modules/M06/U03/L02.qmd` | `scripts/figures_m06.py` | Para t² integral 1/3, trapecios 1/2 y 3/8; refinamiento reduce error. PNG conservado. |
| `assets/m06/u10.png` | M06.U04.L01; `modules/M06/U04/L01.qmd` | `scripts/figures_m06.py` | Alturas 0,125 y 0,25, anchuras 2 y 3: áreas 0,25 y 0,75. PNG conservado. |
| `assets/m06/u11.png` | M06.U05.L01; `modules/M06/U05/L01.qmd` | `scripts/figures_m06.py` | ACGTAC complementaria TGCATG antiparalela; reverso GTACGT. PNG conservado. |
| `assets/m06/u12.png` | M06.U06.L02; `modules/M06/U06/L02.qmd` | `scripts/figures_m06.py` | Entradas hash, versión, pruebas y Quarto; regeneración de informe. PNG conservado. |
| `assets/m06/u13.png` | M06.U06.L02; `modules/M06/lab.qmd` | `labs/M06/model.py (plot_collision_curve)` | Claves equiprobables, teoría y Wilson MC; cruce cerca de 23; reto reproducible #39. PNG conservado. |
| `assets/m07/discovery_mutation.png` | M07.U04.L01; `modules/M07/lab.qmd` | `scripts/figures_discovery.py` | Esperanza diagonal; medias simuladas con 1,96 EE, extremos 0 y 1; reto #39. PNG conservado. |
| `assets/m07/l01.png` | M07.U01.L01; `modules/M07/U01/L01.qmd` | `scripts/figures_m07.py` | FASTA intacto→parser→validación→resultado/procedencia; detener ante fallo. PNG conservado. |
| `assets/m07/l02.png` | M07.U01.L02; `modules/M07/U01/L02.qmd` | `scripts/figures_m07.py` | Gen con dos transcritos y dos proteínas ilustrativas; requiere accesión y evidencia. PNG conservado. |
| `assets/m07/l03.png` | M07.U02.L01; `modules/M07/U02/L01.qmd` | `scripts/figures_m07.py` | Phred Q10/20/30/40 implica error 10⁻¹/10⁻²/10⁻³/10⁻⁴. PNG conservado. |
| `assets/m07/l04.png` | M07.U02.L02; `modules/M07/U02/L02.qmd` | `scripts/figures_m07.py` | GFF 3–5 inclusivo = BED [2,5), tres bases. PNG conservado. |
| `assets/m07/l05.png` | M07.U03.L01; `modules/M07/U03/L01.qmd` | `scripts/figures_m07.py` | 3M1I2M1D2M consume 8 bases de lectura y referencia, huecos distintos. PNG conservado. |
| `assets/m07/l06.png` | M07.U03.L02; `modules/M07/U03/L02.qmd` | `scripts/figures_m07.py` | Espectro tres picos, matriz 2×3 y árbol (A,B),C; topología sin escala. PNG conservado. |
| `assets/m07/l07.png` | M07.U04.L01; `modules/M07/U04/L01.qmd` | `scripts/figures_m07.py` | NW AC/AG, bordes −2,−4, óptimo 1; marco ocre diagonal. PNG conservado. |
| `assets/m07/l08.png` | M07.U04.L02; `modules/M07/U04/L02.qmd` | `scripts/figures_m07.py` | SW TAC/ACG, reinicio 0 y máximo 4 en AC; marco ocre. PNG conservado. |
| `assets/m07/l09.png` | M07.U05.L01; `modules/M07/U05/L01.qmd` | `scripts/figures_m07.py` | E≈100n·2⁻ˢ; base diez veces mayor desplaza una década; trazo discontinuo y alt. PNG regenerado. |
| `assets/m07/l10.png` | M07.U05.L02; `modules/M07/U05/L02.qmd` | `scripts/figures_m07.py` | ACGT/AC-T/ATGT, cobertura 1/1/2/3/1; pie y alt corregidos: cobertura no identidad. PNG conservado. |
| `assets/m07/l11.png` | M07.U06.L01; `modules/M07/U06/L01.qmd` | `scripts/figures_m07.py` | Pesos log-odds en bits; signos y números visibles, no sólo color. PNG conservado. |
| `assets/m07/l12.png` | M07.U06.L02; `modules/M07/U06/L02.qmd` | `scripts/figures_m07.py` | HMM filas de transición suman 1; emisiones A/G y prior 0,5. PNG conservado. |
| `assets/m07/l13.png` | M07.U07.L01; `modules/M07/U07/L01.qmd` | `scripts/figures_m07.py` | Pares 0→0 y 2→3 Å; distancia 1 Å en segundo par. PNG conservado. |
| `assets/m07/l14.png` | M07.U07.L02; `modules/M07/U07/L02.qmd` | `scripts/figures_m07.py` | Scores global/local 12/12,8/8,2/8,−3/2; comparación sintética. PNG conservado. |
| `assets/m08/discovery_coverage.png` | M08.U02.L02; `modules/M08/lab.qmd` | `scripts/figures_discovery.py` | Esperanza 1−exp(−c), puntos c=0,1,3,6 y medias con 1,96 EE; reto #39. PNG conservado. |
| `assets/m08/l01.png` | M08.U01.L01; `modules/M08/U01/L01.qmd` | `scripts/figures_m08.py` | Muestra→extracción→biblioteca→señal→FASTQ; selección y ruido. PNG conservado. |
| `assets/m08/l02.png` | M08.U01.L02; `modules/M08/U01/L02.qmd` | `scripts/figures_m08.py` | Mayoría de tres 3p²−2p³ frente a p correlacionado; p=0,1 da 0,028. PNG conservado. |
| `assets/m08/l03.png` | M08.U02.L01; `modules/M08/U02/L01.qmd` | `scripts/figures_m08.py` | Fragmento 250, dos lecturas 150; solapamiento 50, direcciones opuestas. PNG conservado. |
| `assets/m08/l04.png` | M08.U02.L02; `modules/M08/U02/L02.qmd` | `scripts/figures_m08.py` | Colas Poisson P(D≥k), k=1,2,3; orden correcto; trazos distintos y alt. PNG regenerado. |
| `assets/m08/l05.png` | M08.U03.L01; `modules/M08/U03/L01.qmd` | `scripts/figures_m08.py` | Q medio baja a posiciones 6–7, número de lecturas disminuye; doble eje rotulado. PNG conservado. |
| `assets/m08/l06.png` | M08.U03.L02; `modules/M08/U03/L02.qmd` | `scripts/figures_m08.py` | Cinco lecturas antes/después; 32→27 bases; categorías explícitas. PNG conservado. |
| `assets/m08/l07.png` | M08.U04.L01; `modules/M08/U04/L01.qmd` | `scripts/figures_m08.py` | AGGCT en índices 5 y 20; ambigüedad de mapeo exacto. PNG conservado. |
| `assets/m08/l08.png` | M08.U04.L02; `modules/M08/U04/L02.qmd` | `scripts/figures_m08.py` | POS 3 base uno, observado índices 2,3,5,6; D en 4. PNG conservado. |
| `assets/m08/l09.png` | M08.U05.L01; `modules/M08/U05/L01.qmd` | `scripts/figures_m08.py` | QC inicial/final→MultiQC, FASTQ procesado→mapeo con referencia e índice→métricas. PNG conservado. |
| `assets/m08/l10.png` | M08.U05.L02; `modules/M08/U05/L02.qmd` | `scripts/figures_m08.py` | Original/recortado: mapeo único 1→3, sin coincidencia 3→1; amplitud ≥1 ≈0,16→0,48; trama y alt. PNG regenerado. |

## Alcance y límites

Se conservan modelos, datos sintéticos y semillas. Se corrigieron contrastes, trazos y tramas que dependían del color, y dos pies que confundían la CDF con áreas y la cobertura del alineamiento con conservación. Se detectaron 13 activos M06 ausentes del registro: se documentaron las doce figuras de lecciones y el gráfico u13 del laboratorio (asociado a reproducibilidad M06.U06.L02); la licencia permanece pendiente. Los retos de descubrimiento correspondientes a #39 permanecen optativos. No cambia V3.1, horas, objetivos, progreso, puertas, evaluación ni licencia.

Pruebas locales: generadores M05–M08 ejecutados con Matplotlib 3.10.8; fuente, seguridad, navegación y diff satisfactorios; 147 tests, 145 satisfactorios y dos omitidos. Inspección de imágenes no equivale a revisión de página renderizada. CI y render a 360/390/768/1280 px pendientes para este head. Restan figuras M09–M12, consolidación de evidencia y limitaciones bibliográficas privadas.
