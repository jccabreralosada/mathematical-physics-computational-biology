<!-- Copia pública de gobierno V1.0; archivos originales y catálogo privado no se publican. -->
# Hoja de ruta de construcción del programa
Mathematical Physics and Computational Biology · V1.0 · 19-12-2026
Currículo V3.1 aprobado — 40 módulos, 2.975 horas de estudio. No son horas de producción editorial ni plazo de entrega. No se ha desarrollado aún ninguna lección validada en estos repositorios. El usuario exige sitio íntegro antes del inicio formal de formación.

## 1. Estrategia
Desarrollar por lotes de unidades/módulos para mantener profundidad, consistencia y verificabilidad. El sitio puede desplegarse técnicamente como preview/en desarrollo para QA, sin estudiar oficialmente ni presentar contenidos incompletos como terminados. El paso a estudio se autoriza después de cierre de 40 módulos completos. Las dependencias de aprendizaje se modelan por objetivo/puerta (g); la producción puede avanzar en paralelo con enlaces previstos, pero no marcar validado sin dependencias resueltas. Elaboración propia con fuentes realmente consultadas; evitar prometer generación total rápida o volúmenes artificiales que reduzcan el rigor.

## 2. Hitos de infraestructura y contenido
| Hito | Entrega verificable | Estado inicial y criterio de salida |
|---|---|---|
| F0 Gobierno | Ocho documentos, currículo íntegro, fuentes V3.1 | documentos entregados para aprobación de arquitectura; no repos |
| F1 Inicialización | Dos repos, permisos, costo 0 verificado y reglas compatibles | pendiente; nombre/visibilidad comprobados, PR patrón, billing seguro, sin cambiar otros repos |
| F2 Base Quarto | Plantilla responsive, navegación, matemáticas, citas, descargas, simulator demo real, vista móvil | pendiente; CI/build/deploy piloto y revisión visual, no contenido académico final ficticio |
| F3 Manifiesto completo | 40 fichas, unidades, objetivos e IDs, horas, fuentes, grafo de puertas, trazabilidad 36/36 diplomado y 26 grupos UGR/UV | pendiente; resolver ciclos por unidad, asignar lecturas y materiales de V3.1 sin sustituirlos |
| F4 Protocolo y herramientas | Schemas, trackers editoriales, repos privado, pruebas de eventos/snapshots con fixtures, rúbricas y plantilla | pendiente; sin progreso real; validar con test positivo/negativo y publicación segura |
| F5 Piloto académico | M01.U01 completo con distintos niveles, prueba de cita, solución, laboratorio y controles | pendiente; aceptar estándar, corregir plantilla antes de escalar; no iniciar estudio |
| F6 Producción | Lotes L1–L7, 40 módulos, PR por unidad o grupo coherente | pendiente; cobertura de cada tema y cada proyecto, revisión por unidad y cierre de módulo |
| F7 Integración | Coherencia entre módulos, referencias, código, datos y bancos privados | pendiente; resolver prerequisitos y evaluaciones, pruebas completas y audit |
| F8 Release | Publicación estable 1.0, 40/40, informe de auditoría, URL, costo 0 verificado | pendiente; autorización del usuario para iniciar formación |
| F9 Estudio | Tutoría privada, evaluación y seguimiento | no iniciado; sólo tras F8 y autorización |

F0 no implica aprobación explícita de detalles técnicos aún: solicitar revisión de decisiones como licencia, costos y protección de rama. F1–F9 son work packages previstos, no resultados. F3/F4 pueden ejecutarse intercalados si se documentan dependencias. F6 no inicia evaluaciones reales.

## 3. Lotes de producción
El orden siguiente es editorial, no reemplaza la secuencia de estudio V3.1. Los módulos se asignan una vez a un lote responsable, pero un objetivo habilitante puede completarse antes en otro lote; el cierre espera sus dependencias. No crear ciclos de módulos completos cuando sólo se requiere una unidad. A11 básico GLM antes de M10; A05 MCMC para A11 avanzado; A13 PCA/clustering antes de M11; A08 discreto antes de M09; M20-g desde M06; M16/M17 antes de A10; M18 antes de A10 avanzado; B04.U03 después de M12-g; B04.U04 después de M15–M17/A10-g; B04.U05 después de A07; B04.U06 después de M18/A11–14; B04.U07 después de M19; B05 antes de A15 si usa sus resultados. No eliminar requisitos para acelerar.

### L1 — Fundamentos y entorno
Fichas normalidad, inmunidad y bases computacionales; empezar M20-g reproducibilidad, no aún cierre M20.

| ID | Módulo | h estudio | Prerrequisitos/puertas | Evidencia mínima de salida (no exhaustiva) |
|---|---|---:|---|---|
| M01 | Química y bioquímica | 25 | ninguno | biomoléculas, enlaces, pH, energía |
| M02 | Biología celular | 25 | M01-g química de la célula | estructuras y ciclo |
| M03 | Biología molecular y genética | 40 | M02-g ciclo y estructura; M01 | dogma central, herencia |
| M04 | Evolución, microbiología y sistemas | 20 | M03-g genética | evolución y microbiota |
| M05 | Matemáticas, probabilidad y bioestadística | 45 | ninguno; paralelo a M01–04 | estadística elemental |
| M06 | R y Python científico | 30 | M05-g matrices/descriptiva | código R/Python reproducible |
| B01 | Anatomía, histología y fisiología humana | 90 | M01/M02, M03-g para molecular; M05/M06 paralelo | Atlas, balances y homeostasis, flujo/riñón |
| B02 | Inmunología fundamental, celular y molecular | 110 | M01–M03 y B01-g tejidos/sangre/linfa | Reconocimiento, tolerancia, citometría, controles |

Total del lote: 8 módulos; 385 horas de estudio. Estado editorial inicial: planned.

### L2 — Lenguaje formal y medición
Medida/probabilidad/Markov, grafos discretos y alineamiento, QC, base para modelos y genomas.

| ID | Módulo | h estudio | Prerrequisitos/puertas | Evidencia mínima de salida (no exhaustiva) |
|---|---|---:|---|---|
| A01 | Análisis, álgebra lineal y matemática aplicada | 145 | M05-g álgebra/funciones | prueba matemática y numérica |
| A02 | Probabilidad rigurosa e inferencia estadística | 110 | A01-g medida/álgebra | inferencia y convergencia |
| A03 | Procesos estocásticos discretos y continuos | 120 | A02-g probabilidad | Markov y martingalas |
| A08 | Teoría matemática y espectral de grafos | 115 | A01-g álgebra y matemática discreta | pruebas y espectro |
| M07 | Fundamentos bioinformáticos | 35 | M03, M06 | secuencias, algoritmos y formatos |
| M08 | Secuenciación y procesamiento | 25 | M07 | QC, mapeo y calidad |

Total del lote: 6 módulos; 550 horas de estudio. Estado editorial inicial: planned.

### L3 — Dinámica y estadística habilitante
EDE/Monte Carlo, GLM, diseño, PCA, fisiopatología con puertas; ramas avanzadas intercaladas.

| ID | Módulo | h estudio | Prerrequisitos/puertas | Evidencia mínima de salida (no exhaustiva) |
|---|---|---:|---|---|
| A04 | Cálculo estocástico, difusión e inferencia | 155 | A01, A03-g Wiener/martingalas | Itô, EDE y primer paso |
| A05 | Simulación numérica y Monte Carlo | 110 | A02-g simulación; A03-g Markov; A04-g EDE para fase avanzada; M06 | simulación validada |
| A11 | Modelos estadísticos y bayesianos jerárquicos | 110 | A02, M06, A05-g MCMC solo para rama bayesiana | GLM, mixtos y Bayes |
| A12 | Bioestadística clínica, diseño, supervivencia y causalidad | 100 | A02-g inferencia, A11-g regresión para fase avanzada, M04-g biología | diseño, diagnóstico, supervivencia |
| A13 | Métodos multivariados, datos funcionales y composicionales | 95 | A01-g álgebra, A02-g inferencia, M06; A11-g regresión para FDA avanzada | PCA/MDS/FPCA |
| B03 | Fisiopatología, patología molecular y medicina de sistemas | 100 | B01/B02-g según tejido y M03–M04; A12-g para prácticas | Normalidad→mecanismo→observable→dato; fichas por enfermedad |

Total del lote: 6 módulos; 670 horas de estudio. Estado editorial inicial: planned.

### L4 — Fundamentos ómicos y físicos
Ómicas, Ising/termodinámica, biofísica, señales; B04.U01–U03 y U05 podrán prepararse cuando corresponda.

| ID | Módulo | h estudio | Prerrequisitos/puertas | Evidencia mínima de salida (no exhaustiva) |
|---|---|---:|---|---|
| M09 | Genómica y pangenómica | 40 | M04, M08, A08-g grafos discretos, A11-g asociación | ensamblaje y genotipado |
| M10 | Bulk RNA-seq | 30 | M08, A11-g GLM/conteos, A12-g diseño, A13-g PCA | RNA-seq bulk |
| M11 | scRNA-seq | 40 | M10, A13-g clustering, A12-g replicación | scRNA-seq |
| M12 | Proteómica y biología estructural | 25 | M01, M03, M07, A12-g diseño | proteómica |
| M13 | Metabolómica | 35 | M01, M06, A13-g multivariada, A12-g diseño | metabolómica |
| M14 | Metagenómica y microbioma | 40 | M04, M08, A13-g composicionalidad | metagenómica |
| M15 | Epigenómica y transcriptómica espacial | 20 | M08, M11, A14-g espacio | epigenómica/espacial |
| A06 | Mecánica estadística, Ising y fenómenos críticos | 170 | A01-g cálculo, A02-g probabilidad, A03-g Markov, A05-g Monte Carlo | Ising y escalamiento |
| A07 | Biofísica, no equilibrio, sistemas dinámicos y bioingeniería | 135 | M01–M04, A04, A06-g equilibrio | modelo biofísico |
| A14 | Series temporales, procesos espacio-temporales y estimación de señales | 95 | A03-g procesos, A04-g difusión, A11-g regresión, A13-g FDA | señales y geoestadística |

Total del lote: 10 módulos; 630 horas de estudio. Estado editorial inicial: planned.

### L5 — Redes e inferencia
Enriquecimiento, redes, ML y grafos; completar A10 tras M17/M18, B04.U04/U06 cuando habilitados.

| ID | Módulo | h estudio | Prerrequisitos/puertas | Evidencia mínima de salida (no exhaustiva) |
|---|---|---:|---|---|
| M16 | Enriquecimiento funcional | 25 | M10, M13-g anotación | enriquecimiento |
| M17 | Redes biológicas | 30 | M10, A08-g grafos, A13-g correlación | redes biológicas |
| M18 | Machine learning biológico | 35 | M06, A11-g modelización, A12-g validación, A13-g reducción | ML sin fuga |
| A09 | Física estadística de redes y dinámica colectiva | 130 | A03, A06, A08 | dinámica sobre grafos |
| A10 | Inferencia estadística de redes, modelos gráficos y aprendizaje sobre grafos | 115 | A08, A09, A11-g estadística, M17, M18 | inferencia/grafo ML |

Total del lote: 5 módulos; 335 horas de estudio. Estado editorial inicial: planned.

### L6 — Integración biomédica
Integración multiómica, inmunogenómica, cuatro proyectos autoinmunes; M20-g prepara pipelines.

| ID | Módulo | h estudio | Prerrequisitos/puertas | Evidencia mínima de salida (no exhaustiva) |
|---|---|---:|---|---|
| M19 | Integración multiómica | 35 | M16, M17, M18, M11–M15-g según modalidades, A10-g redes, A13-g CCA/PLS | integración |
| B04 | Inmunología computacional, biofísica inmunitaria e inmunogenómica | 120 | B01–B03-g, M06–M11; requisitos adicionales por U01–U07 en V3.1 | AIRR, pseudobulk, redes, SSA/SDE, jerarquía y multiómica |
| B05 | Laboratorios y proyectos integradores de enfermedad | 80 | B01–B04 pertinentes, A11–A13, M16–M19; A04/A05/A07 mecanicista; M20-g | P-AUTO-01–04, análisis reproducible y defensa |

Total del lote: 3 módulos; 235 horas de estudio. Estado editorial inicial: planned.

### L7 — Investigación final e ingeniería
Cierre de ingeniería y proyecto original final, defensa y auditoría acumulativa.

| ID | Módulo | h estudio | Prerrequisitos/puertas | Evidencia mínima de salida (no exhaustiva) |
|---|---|---:|---|---|
| M20 | Ingeniería e investigación | 80 | M06-g reproducibilidad desde inicio; cierre M19 | pipeline e informe |
| A15 | Seminario y proyecto de investigación matemática/computacional | 90 | módulos relevantes completos, M20 | investigación reproducible final |

Total del lote: 2 módulos; 170 horas de estudio. Estado editorial inicial: planned.

**Total de lotes: 40 módulos, 2.975 h.** Los títulos, horas y puertas M/A se toman del currículo aprobado; B se resume sin sustituir sus unidades y prerrequisitos detallados.

## 4. Protocolo de producción de cada módulo
1. Leer fila curricular y refuerzos normativos; convertir temas/listas del contenido original en objetivos de aprendizaje y unidades con hora total conservada. Asignar IDs y prerrequisitos de objetivo. Registrar temas exactos en coverage_map, incluidos 36 del diplomado y correspondencia 26 UGR/UV con auditoría; no confundir horas con dificultad. Determinar núcleo/optativo y diferenciar método general/caso biomédico.
2. Recuperar materiales locales canónicos, revisar contenido pertinente completo, cotejar página impresa/PDF; elegir referencias externas abiertas si hay brecha. Registrar estado, localizador, derechos y fuente prioritaria. Consultar ejercicios pertinentes y diseñar problemas propios/legítimos, no publicar bancos protegidos.
3. Escribir índice, lecciones con nivel fundamental/riguroso/avanzado, ejemplos, pruebas, derivaciones y explicaciones, ilustraciones científicas con licencia/verificación, historia y conexión a conceptos previos. No publicar esquema como final.
4. Implementar laboratorios desde cero cuando pedagógico, comparar bibliotecas, entorno fijo, datos permitidos, pruebas, outputs y resultados explicados. Simuladores navegador científicamente válidos; Colab si compatible, nunca obligatorio. Mantener cálculos en local/fixtures gratuitos.
5. Diseñar actividades guiadas, independientes, soluciones detalladas desplegables, autoevaluaciones; examen formal y criterios críticos privados, sin claves en sitio. Crear resumen, formulario si aplica, glosario y bibliografía por unidad al cierre del módulo; sin PDF de lecciones.
6. Revisión científica: cotejo de fuentes, prueba de demostraciones, hipótesis y unidades, reproducibilidad, comprobación de figuras, interpretación, gates, analogías y ética. Revisión técnica: CI, links, render, móviles, accesibilidad, licencias, privacidad. Registrar evidencia y limitaciones. Corregir, volver a probar; no afirmar revisión humana independiente.
7. PR documentado dentro de alcance autorizado, squash merge sin autoaprobación formal, verificación de deploy. Marcar validado/publicado únicamente acorde a evidencia. Si módulo depende de otro pendiente, mantener draft/in_review o preview explícito hasta resolver.
8. Cierre: verificar todos temas, objetivos, lecciones, actividades, fuentes y proyectos; actualizar manifiesto, estados y changelog; no progreso personal.

## 5. Proyectos y líneas de investigación (conservación obligatoria)
V3.1 conserva gen humano/flujo de principio a fin, comparación de secuencias, PBMC, microbioma y metabolómica con muestras correspondientes, descubrimiento multiómico y proyecto final reproducible. Preservar oncología, infecciones y todas líneas académicas, con casos guiados en módulos pertinentes (M03, M09–M19, B03/B04, A07/A12/A15); además neurodegeneración, cardiometabólicas, genética. No sustituir por proyectos de autoinmunidad ni prometer proyecto completo para cada enfermedad dentro de 80 h. Aplicaciones sociales/económicas y comparación Ising/Schelling (A06/A09), redes, teorías de cooperación, sin equivalencias mecanicistas.

| Proyecto nuevo (B05) | h | Entregable mínimo | Acceso |
|---|---:|---|---|
| P-AUTO-01 LES | 20 | GSE135779, QC y pseudobulk/composición por donante, FDR, comparación de cohortes | Procesados autorizados; crudos controlados |
| P-AUTO-02 nefritis | 20 | SDY997/Arazi, fisiología renal, subpoblaciones, comparación tejido/orina con límites | Metadatos y acceso comprobados; sin crudos no autorizados |
| P-AUTO-03 vasculitis ANCA | 20 | GSE108113 y subseries, microarray limma, compartimentos, dependencia donantes | Registro verificado en V3.1; confirmar datos y permisos |
| P-AUTO-04 modelo | 20 | Modelo ODE/SSA/SDE, estabilidad, unidades, sensibilidad e identificabilidad | Parámetros sintéticos explícitos si no hay estimación válida |

Los proyectos originales y nuevos están comprendidos en horas de V3.1. No duplicar tiempo de investigación integradora A15: usa evidencias B05 si procede pero tiene objetivos propios. No afirmar resultados clínicos ni análisis ejecutados antes de práctica.

## 6. Tracker de producción y criterios de cierre
Registro editorial por módulo/unidad/lección: id, currículo, versión, lote, plan_hours, topics_total, topics_mapped, objectives, sources_verified/required, lesson_count, draft_count, validated_count, published_count, lab IDs y resultados, assets, exercise_ids, assessment_design (privado status), project_ids, critical_gates, dependency_status, PR/head SHA, review_date, deploy_SHA, limitations, next_action. Todos 40 módulos inicial planned; no se crean filas de progreso personal. Estados editoriales planned→draft→in_review→validated→published; una errata crítica vuelve a revisión con versión nueva. Un módulo se considera completo cuando 100% temas requeridos mapeados y desarrollados, todas lecciones requeridas validadas, recursos, ejercicios y pruebas, referencias cotejadas, proyectos y evaluación diseñados, links y prerequisitos funcionales, revisión científica/técnica y publicación verificadas. No usar porcentaje de archivos como criterio de cobertura. La cantidad de lecciones se determina en F3, no se inventa antes de desglosar.

## 7. Auditoría de entrega global
- 40/40 módulos completos y publicados; exactamente 2.975 h de estudio en manifiestos sin contar dos veces puertas/proyectos; 36/36 sesiones del diplomado y las correspondencias 26 grupos de UGR/UV conservadas; sin brechas en temas V3.1.
- Revisar rigor, pruebas, figuras, simulaciones y código, citas por localizadores, niveles, biomedicina/inmunología, casos de enfermedad y metodología. Evaluar consistencia de dependencias con ejemplos y rutas alternativas. Mantener contenido de investigación avanzada; no reducir por tiempo.
- Verificar los proyectos originales, 4 B05 y A15, fichas de ética y datos; evaluaciones no expuestas, repos privado vacío de progreso ficticio (fixtures fuera del registro real).
- Render limpio completo, verificar enlaces/descargas, desktop/móvil, accesibilidad, presupuestos de tamaño, deploy y URL con SHA. Confirmar acceso gratuito y ausencia de pagos, configuración de cuotas; no prometer servicio externo perpetuo. Si una capacidad no disponible gratis, diseñar alternativa local.
- Entregar acta de release con matriz de cobertura, limitaciones y evidencias; sin fallos críticos pendientes. Si queda contenido obligatorio pendiente, no aprobar inicio. Una vez el usuario acepta, iniciar estudio (ruta original y puertas, no necesariamente orden editorial), con seguimiento privado y PR correctivos sólo donde haga falta.
