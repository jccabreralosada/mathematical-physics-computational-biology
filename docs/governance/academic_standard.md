<!-- Copia pública de gobierno V1.0; archivos originales y catálogo privado no se publican. -->
# Estándar académico y editorial
Mathematical Physics and Computational Biology · V1.0 · 19-12-2026
Norma de producción del contenido. Complementa currículo V3.1 y conserva íntegra la plantilla académica aprobada (anexo).

## 1. Criterio de autosuficiencia
Un estudiante sin conocimientos previos específicos, que haya superado los prerequisitos declarados, puede estudiar la lección, verificar su razonamiento, realizar una práctica y corregirla sin uso obligatorio del chat, libros comerciales, videos de terceros ni software de pago. La bibliografía es fundamentación y profundización, no sustituto de explicaciones. No publicar un resumen, conjunto de enlaces, código sin teoría o índice como lección terminada. Abarcar íntegramente currículo: matriz tema V3.1 → lección → objetivos → recursos → actividad/evaluación. Los complementos optativos se identifican; niveles avanzados centrales siguen obligatorios. Los requisitos de enfermedad no bloquean estudios de métodos abstractos con ejemplos normales/sintéticos.

## 2. Diseño del módulo y lección

- Módulo: título, objetivos medibles, requisitos/gates, unidades e IDs, horas estimadas, mapa de temas y fuentes; actividades y proyectos originales, inmunología transversal, aplicaciones pertinentes; entregables, criterios críticos, evaluación, bibliografía, resumen y formulario por unidad.
- Unidad: secuencia, objetivos, conceptos y notación, lecciones con conexión anterior/siguiente, práctica de transferencia, evaluación vinculada y síntesis.
- Lección: objetivos específicos (3–6 orientativo), nivel, requisitos, duración, vocabulario bilingüe, historia/motivación con contexto, contenido detallado, ejemplos variados, contraejemplos, demostraciones/derivaciones, modelos y limitaciones, actividades y recursos.
- Idioma de exposición español, términos técnicos también en inglés, código y documentación de implementación preferentemente inglés; fuentes originales. Glosario distingue sinónimos, siglas, notación y ambigüedad.
- Tres niveles accesibles (fundamental: intuición/definición/ejemplos; riguroso: hipótesis, pruebas completas y mecanismos; avanzado: generalización, métodos alternativos, literatura y retos). Profundizar sólo tras fundamentos; si requiere un teorema aún no visto, crear prerequisito o lección puente y enlazar. No inventar demostración de afirmación abierta. Etiquetar demostración completa, bosquejo orientativo o resultado citado; objetivos obligatorios con prueba cuando corresponda. Enunciar y usar resultados externos complejos con referencia, hipótesis, alcance y dependencia; si el currículo obliga a demostrar, desarrollar las herramientas y la demostración.
- Si una dimensión no aplica (p. ej. demostración formal de una observación histológica), explicar brevemente el motivo y ofrecer evidencia adecuada. No usar una justificación como excusa para omitir un contenido requerido.

## 3. Estándares según disciplina

| Área | Desarrollo exigido | Evidencia de control |
|---|---|---|
| Matemática | Motivación, definición formal con dominio, notación, ejemplos/no ejemplos, lemas y teoremas con condiciones, demostración paso a paso, caso límite, generalización | revisar cada implicación y dependencia; calcular ejemplo independiente, contraejemplo cuando falla hipótesis |
| Física | Sistema y escala, grados de libertad, unidades, leyes/hipótesis, derivación, aproximaciones, solución y régimen de validez; contrastar con experimento | dimensionalidad, simetrías/conservación si aplica, límites, relación observable-medición, error y evidencia |
| Estadística | Problema y estimando, diseño de muestreo/unidad, modelo, distribución/verosimilitud, derivación de estimadores y propiedades, inferencia, incertidumbre, hipótesis/diagnóstico | simulación calibrada, casos de fallo, sensibilidad, comparación de método, supuestos y generalización |
| Biología | Organización, estructura-función, procesos y regulación, normalidad/variabilidad, escala tisular/celular/molecular, evidencia experimental, figuras y ejemplos | comprobar flechas, temporalidad, nomenclatura, especie/contexto, controles; separar observación de inferencia |
| Fisiopatología/inmunología | Fisiología normal seguida de alteración, mecanismo y alternativas, fenotipo, medidas, heterogeneidad, datos y límites | puertas del currículo; distinguir actividad, daño, diagnóstico y mecanismo; no instruir tratamiento |
| Programación/ingeniería | problema, algoritmo, pseudocódigo, estructura/formatos de datos, complejidad/precisión cuando pertinente, implementación mínima y biblioteca, errores, tests | código ejecutado, entorno, inputs/outputs, casos borde, notebook y alternativa gratuita |
| Ómicas/aplicación | medición/tecnología, QC, selección/muestreo, análisis, interpretación y reproducibilidad; evitar fuga y confusión | control por muestra/donante, réplicas biológicas, batch, fondo, comparador y métricas; código y datos con licencia |
| Economía/social | contexto, variables, supuestos e interpretación comparativa | validar límites y evitar afirmar mecanismo biológico desde analogía; Ising/Schelling no equivalentes |

### Notación matemática y conexiones entre distribuciones y modelos (21-12-2026)

- En teoría, ejemplos, demostraciones, ejercicios y soluciones, representar matrices y vectores explícitos con filas, columnas y delimitadores LaTeX (pmatrix, bmatrix); indicar dimensiones, orientación, transpuesta e índices en su primera aparición. Las listas anidadas se reservan para código y estructuras de datos, no para exponer álgebra. Distinguir escalares, vectores y matrices de forma consistente.
- Usar fracciones tipográficas (\frac) para cocientes matemáticos; separar definiciones, identidades centrales, límites, derivaciones, integrales, sumatorias y cocientes largos del párrafo. Alinear pasos de demostración en renglones sucesivos, explicar el paso no trivial y sus hipótesis. No comprimir fórmulas para reducir extensión; usar notación en línea solo cuando sea breve y legible. Dividir expresiones largas en líneas y comprobar móvil sin desbordamiento global ni reducción drástica del texto.
- Para cada distribución relevante: motivación y mecanismo generador, soporte, parámetros y unidades, masa/densidad, CDF (funciones especiales cuando corresponda), normalización, momentos, derivaciones, transformaciones, límites, relaciones con otras distribuciones y cálculo numérico estable. Explicar qué se modela condicionalmente, relación media-varianza, verosimilitud, estimación, hipótesis, diagnóstico y límites; formular ejemplos que conecten con física, biología y datos médicos u ómicos. Diferenciar variable observada, error aleatorio, residuo, incertidumbre y función especial de error.
- No imponer normalidad ni independencia por conveniencia; distinguir distribución marginal, condicional y de estimadores. Desarrollar conexiones con regresión, GLM, modelos jerárquicos, procesos estocásticos y otras aplicaciones cuando los prerrequisitos permitan demostrarlas; si una relación requiere teoría posterior, precisar la dependencia y enlazar la ruta.
- Mantener el criterio en módulos futuros y en revisiones de material anterior. Verificar LaTeX renderizado, legibilidad y coherencia científica además de pruebas numéricas.

### Ejemplo de esquema riguroso (no contenido final)
Tema OU: definir Wiener, adaptación e integral Itô (A03/A04); ecuación SDE, hipótesis de existencia, factor integrante, derivar solución, esperanza, varianza, estacionariedad con condiciones; contrastar Euler-Maruyama con transición exacta, unidades, parámetros, errores de discretización; aplicaciones reales/sintéticas, validar antes de interpretación. No confundir trayectoria con media. Incluir vínculo a fundamentos A01–A03 y fuente precisa. En aplicación a enfermedad, aprobar G-FIS/G-INM/G-PAT/G-DAT/G-MOD pertinentes antes de interpretarla.

## 4. Laboratorios, visualizaciones y prácticas

- Una práctica guiada con solución visible explica cada decisión; una independiente exige transferencia, no repetir exactamente datos; solución paso a paso en bloque desplegable. No incluir soluciones de evaluación formal en QMD, HTML, JS, archivos descargables o commits públicos.
- Ejercicios propios o adaptados lícitamente de referencias, citar libro/edición/número/página. No publicar largas colecciones o soluciones protegidas; remitir al libro cuando posea acceso y dar alternativa original autocontenida. Distinguir problema guiado, independiente, autoevaluación sin nota y examen formal privado.
- Laboratorio autónomo: objetivo, precondiciones, datos, entorno y pasos, código mínimo, resultado cuantitativo esperado, comparación de solución o baseline, tests, errores comunes, interpretación. Renderizar resultados y explicarlos en QMD. Archivo descargable; Colab opcional y sólo datos permitidos. Para pesado, fixture pequeño y extensión avanzada no obligatoria de cómputo masivo.
- Visuales: finalidad específica (estructura-función, mecanismo, comparación, modelo); etiquetas, escalas/unidades, leyenda y alt descriptivo. Diagramas científicos preferentemente originales/vectoriales o generados por código, no ornamental. Figuras realistas/licenciadas cuando pertinente; no fabricar imagen histológica como evidencia observada. Si IA ilustra, marcar ilustración sintética, revisar anatomía/etiquetas/relaciones, fuentes que fundamentan; no usar como datos empíricos. Fuentes y licencias por activo según protocolo.
- Simulación real con ecuación, parámetros y semilla; prueba extrema y comparación; diferenciar visualización ilustrativa de simulación calculada. No mostrar curva inventada como resultado. Accesibilidad teclado, valores textuales o alternativa estática equivalente.

## 5. Criterio de aceptación editorial (por lección)
**Bloqueante:** cobertura verificable de objetivos; prerequisitos existentes; rigor y evidencia; hipótesis y unidades; fuentes localizadas y licencia de activos; ejemplos y ejercicios suficientes con soluciones independientes paso a paso; evaluación formal vinculada pero privada; laboratorio ejecutado cuando aplica, unidades/figuras coherentes; controles de privacidad/ética; revisión técnica y visual de página renderizada; texto alternativo y navegación. Aplicar especialmente puertas biomédicas, datos, distinción causal. No publicar como validado si faltan fuentes de capítulo, evaluación crítica o prueba matemática relevante. Una lección sin simulación puede cumplir si hay justificación.

Revisión académica documentar autoría asistida por IA, método de cotejo, fuentes y páginas verificadas, cálculos/pruebas concretas, cambios y limitaciones. No equivale a peer review humano de expertos. CI sólo verifica contratos/ejecución y no demuestra corrección científica por sí solo. Al detectar errata, registrar impacto en dependencias, corregir por PR y versionar. Si error crítico tras despliegue, retirar etiqueta de validado, corregir y verificar re-publicación. No cambiar objetivos de evaluación sin versionado.

## 6. Entrega de cada módulo
40 módulos íntegros: índice, todas las unidades/lecciones, cobertura, resúmenes por unidad reunidos al final, formulario si aplica, glosario, bibliografía por tema con localizadores, descargas, al menos actividades independientes y evaluación de módulo aplicable, proyecto/laboratorio original según currículo. Control de cierre por unidad y módulo, coherencia con dependencias. No generar PDF de lecciones. Histórico de correcciones. Revisar accesibilidad y coherencia visual, render completo y comprobación de enlaces y activos. Los 40 módulos deben llegar al estado validado/publicado antes de iniciar oficialmente aprendizaje.

## Anexo A. Plantilla académica V3.1 (texto conservado)
Esta plantilla aprobada mantiene lecciones, rúbrica, laboratorio, seguimiento y puertas. Las reglas de publicación y costo de los documentos 1.0 complementan, no reducen, el texto histórico.
# Plantilla académica V3.1 — Bioinformatics, Statistical Physics & Computational Biology
Fecha: 18 de diciembre de 2026
## 1. Norma pedagógica
Ningún modelo matemático se estudiará exclusivamente desde su formalismo ni ninguna herramienta computacional exclusivamente desde su implementación. La enseñanza comienza desde fundamentos, progresa a demostraciones, derivaciones y simulaciones, y termina en aplicación, validación e interpretación crítica. El contexto prioritario es biológico/biomédico; economía, humanidades y ciencias sociales son dominios comparativos cuando el modelo lo justifica. No introducir analogías forzadas ni confundir correlación, mecanismo, causalidad y predicción.

**Segundo principio:** Ningún modelo matemático de una enfermedad se estudiará sin comprender previamente la fisiología normal del sistema biológico que representa, los mecanismos fisiopatológicos implicados y las limitaciones de los datos empleados para modelarlo.

La inmunología es eje transversal. En cada módulo, marcar si involucra sistema inmune, qué nivel de escala y si utiliza datos de enfermedad. Si no es pertinente justificarlo sin forzar un caso. Para metodología general o social, conserva principio I y no exige fisiopatología artificial.

### 2. Unidades de planificación
Nivel → módulo estable (M01–M20/A01–A15/B01–B05) → unidad → lección → actividad/evidencia. No cambiar el ID de un módulo existente. Al dividir un tema, usar p. ej. A04.U02.L03. Un objetivo debe ser observable y evaluable. Distinguir práctica guiada, práctica independiente y evaluación formal.

### 3. Ficha de módulo (copiar y completar)
- ID, título, versión, estado de diseño, horas estimadas y nivel de entrada/salida.
- Prerrequisitos obligatorios con IDs y objetivos; prueba de recuperación; conocimientos previos recomendados.
- Pregunta científica conductora y competencias (conceptual, matemática, física/biológica, estadística, computacional e interdisciplinaria).
- Secuencia de unidades con ID, dependencias, horas teoría/práctica/proyecto y productos.
- Fuentes: referencia bibliográfica completa y edición, ruta exacta ZIP y PDF, capítulo y página impresa/PDF diferenciadas, enlace o DOI, fecha de verificación, prioridad, disponibilidad/licencia, estado de revisión. No dar páginas sin cotejar.
- Laboratorios: datos y accesos, formato, tamaño, unidad experimental, propósito, controles, software/versiones, presupuesto computacional, criterios de reproducibilidad.
- Evaluación, rúbrica, criterios críticos, recuperación, prueba acumulativa y proyecto integrador.
- Alcance explícito (obligatorio/optativo), limitaciones, responsables y registro de cambios. No confundir lección diseñada con lección impartida.

- **Mapa de fisiología y enfermedad (obligatorio si aplica):** B01/B02/B03 y objetivos habilitantes, comparador normal, mecanismo, fenotipo, medición, alternativas y alcance. Identificar G-FIS/G-INM/G-PAT/G-DAT/G-MOD y evidencia de aprobación; no iniciar aplicación clínica si falta una puerta.

### 4. Plantilla de lección
**Título e identificación:** ID, módulo, unidad, prerequisitos, duración estimada, versión.
**Objetivos:** 3–6 objetivos medibles. Ejemplo: demostrar una propiedad bajo hipótesis; derivar un estimador; contrastar simulación con solución; evaluar interpretación científica.

1. **Motivación histórica y pregunta científica.** Problema original, fecha/contexto, sistemas a estudiar y por qué el método importa. Referencias verificadas.
2. **Fundamentos iniciales.** Definiciones con términos en español e inglés, unidades, variables, convenciones, diagramas útiles. Diagnóstico de conceptos previos.
3. **Formulación matemática.** Notación coherente; hipótesis y dominio; teoremas y pruebas paso a paso, distinguiendo demostraciones completas de esquemas. Identificar condiciones de existencia, unicidad, estabilidad, límites y casos especiales. No exigir formalismo avanzado en química/biología inicial donde no aporta.
4. **Interpretación física/biológica.** Correspondencia variable-medición, mecanismo, escala, unidades, parámetros y observables; separar analogía de mecanismo. En temas estrictamente biológicos, explicar evidencia experimental y relación estructura-función.
5. **Soluciones analíticas y aproximaciones.** Resolver ejemplo mínimo, límites y casos de control; derivar aproximaciones, errores y condiciones de validez. Para métodos estadísticos: estimando, verosimilitud, supuestos, incertidumbre.
6. **Métodos numéricos.** Algoritmo/pseudocódigo, discretización, estabilidad, complejidad, convergencia y pruebas numéricas. Indicar cuando no aplica.
7. **Implementación computacional.** Ejemplo mínimo desde cero cuando aporta aprendizaje; después biblioteca estándar. Comparación cuantitativa con solución conocida y herramientas probadas, semillas, versiones y pruebas. No usar herramientas de investigación clínica como diagnóstico real.
8. **Aplicación biológica y médica.** Antes del análisis de enfermedad, completar la ficha obligatoria de la sección 9 y comprobar el mecanismo normal frente al alterado. Datos o experimento publicado; pregunta, unidad experimental, controles, procesamiento, análisis, significado científico y limitaciones. Si no existen datos adecuados, usar simulación etiquetada, sin fingir evidencia empírica.
9. **Aplicación interdisciplinaria.** Cuando pertinente, estudio comparativo físico/económico/social; definir correspondencias y diferencias de supuestos, escala, parámetros y validación. Si no aplica, justificar en una línea.
10. **Lecturas y recursos.** Principal obligatoria con capítulo/páginas revisadas, complementaria, profundización, consulta; artículos fundacionales/revisiones/aplicaciones; video con tema/tramo cuando disponible. Priorizar fuentes locales adecuadas, sin redistribución de material protegido.
11. **Práctica guiada.** Enunciado, datos, pasos, comprobaciones; una variante no resuelta para transferencia.
12. **Práctica independiente.** Preguntas teóricas, derivaciones, errores deliberados para diagnóstico, problemas numéricos, interpretación y crítica. Soluciones separadas; consultar solo después de entrega.
13. **Laboratorio.** Protocolo detallado según sección 5, resultado esperado y criterio de revisión.
14. **Evaluación.** Evidencias formales, rúbrica, umbral, condiciones críticas y retroalimentación. No declarar dominio sin evidencias.
15. **Cierre y continuidad.** Síntesis, glosario, errores comunes, preguntas abiertas, vínculo con otras lecciones, repaso espaciado (orientativo 1, 7, 21 y 60 días).

### 5. Protocolo de laboratorio
1. Pregunta, hipótesis o estimando, evidencia previa y criterio de éxito.
2. Fuente de datos/identificador/licencia, criterios de inclusión, unidad de análisis y medidas; parámetros, unidades y metadatos.
3. Plan de análisis antes de resultados. Para pacientes, aclarar definición de fenotipo y estimando, actividad/daño/recurrencia, tejido, temporalidad, exposición a tratamiento, selección de muestra, comparador y unidad de análisis. No inferir diagnóstico o tratamiento. Si datos sintéticos, explicar generador y verdad conocida. Si reales, controles de calidad, missingness, confusión, lotes, réplicas y potencial fuga de información. Partición por paciente/donante, estudio, espacio o tiempo según estructura.
4. Entorno reproducible: versión de R/Python, dependencias fijadas, semilla, comandos, archivo README, estructura de carpetas, verificación automatizada. Datos de acceso controlado nunca en repo público.
5. Implementación mínima y versión especializada; baseline simple, comparación, pruebas de convergencia o calibración cuando apliquen.
6. Resultados: gráficos con unidades y denominadores, incertidumbre, contrastes, validación independiente si disponible; no selección retrospectiva de mejor resultado sin decirlo.
7. Interpretación: alcance biológico, diferencia entre predicción/asociación/mecanismo, limitaciones y falsabilidad.
8. Entrega: notebook o script ejecutable, informe Quarto/Markdown, pruebas y registro de decisiones. No redistribuir libros ni soluciones de terceros.

### 6. Evaluación y seguimiento (conservar pesos originales)
| Dimensión | Peso | Evidencia |
|---|---:|---|
| Comprensión conceptual | 25% | explicar, distinguir, argumentar, demostrar cuando corresponda |
| Ejercicios teóricos | 15% | cálculo y derivaciones independientes |
| Ejercicios prácticos | 25% | código verificable, laboratorio, solución de problemas |
| Interpretación científica | 20% | significado, límites, incertidumbre y transferencia |
| Reproducibilidad/documentación | 15% | datos, entorno, parámetros, resultados y pruebas |
| Total | 100% | mínimo 90/100 para dominio del módulo |

Un 90 no compensa una brecha crítica: deben aprobarse objetivos obligatorios, supuestos/validez, y controles de reproducibilidad y ética; en tareas clínicas, no emitir diagnóstico/recomendación; en predicción, no permitir fuga; en matemáticas, una premisa falsa invalida una derivación relevante. Calificación inicial, recuperación y nueva evidencia se registran por separado. Repetir revisión tras periodo de retención. No inferir dominio de una sola actividad guiada.

Estados: pendiente → estudiado → practicado → evaluado → dominado. 'Estudiado' requiere lectura/explicación; 'practicado' evidencia de ejercicio; 'evaluado' resultado de examen formal; 'dominado' umbral y criterios críticos satisfechos. Registrar fecha, ID, intentos, puntuación, evidencia, errores/próximos pasos y revisión de retención. Una evaluación diagnóstica puede acortar repaso si acredita objetivos, no eliminar contenidos.

### 7. Ejemplo de ficha aplicada: A06.U04.L01 — Ising unidimensional
- **Prerrequisitos:** A01 álgebra lineal/eigenvalores, A02 probabilidad, A06 ensamble canónico; A05 Monte Carlo para extensión.
- **Objetivos:** escribir Hamiltoniano con campo; derivar matriz de transferencia 2×2 y función de partición con frontera periódica; obtener energía libre termodinámica para T>0; razonar por qué no hay transición a T finita en Ising 1D de corto alcance; comparar cálculo exacto y simulación; distinguir un modelo de segregación de Ising.
- **Fundamentación:** interacción entre espines, energía/unidades, distribución de Boltzmann; solución por eigenvalores, correlaciones, límite termodinámico. Campo nulo y finito; no generalizar a redes o interacciones de largo alcance.
- **Laboratorio:** enumerar 2^N configuraciones para N pequeño, contrastar con matriz de transferencia y luego Metropolis. Reportar error, equilibration y autocorrelación; repetir para varias semillas y N. Mostrar caso J=0.
- **Aplicación:** comparar modelos Ising inverso de dependencias discretas neuronales/proteicas con correlación empírica, sin afirmar mecanismo; preparar un caso Schelling con vacantes y reglas de movilidad (no equivalente general).
- **Lectura:** Pathria, 3ª ed., apartados de Ising y transición de fase; Sethna, capítulos computacionales y de criticidad; tesis sobre Monte Carlo e Ising (referencia pendiente de verificación pública); material del curso MIT 8.334; Castellano et al. (2009) y Schelling (1971). Confirmar páginas desde catálogo/edición antes de asignar.
- **Evaluación:** derivación sin ayuda, explicación de límites, comparación numérica reproducible, crítica de transferencia social. No se ha impartido ni evaluado esta lección.

### 8. Control editorial antes de publicar una lección
- ¿Objetivos y prerequisitos verificables?
- ¿Fuente principal leída en el intervalo asignado y edición confirmada?
- ¿Demostraciones revisadas y condiciones explícitas?
- ¿Ejemplos y código ejecutados, resultados reproducibles?
- ¿Aplicación real o simulada etiquetada y científicamente correcta?
- ¿Referencias con DOI/enlace revisado, licencias y atribución?
- ¿Se preserva la prioridad biomédica y se contextualiza transferencia externa?
- ¿Ejercicios independientes, soluciones separadas y evaluación con criterios medibles?
- ¿No se presentan datos identificables ni diagnosis clínica?
- ¿La lección se vincula a objetivos del currículo y no duplica contenidos sin motivo?

Este archivo define la metodología, no genera lecciones completas ni repositorios. Se preservan contenidos y evaluación de V2/V3.


### 9. Ficha obligatoria de aplicación a enfermedad (Principio II)
Completar antes de estudiar un modelo de enfermedad; en la lección general se puede utilizar un ejemplo normal/sintético y diferir esta sección al caso.

| Campo | Evidencia exigida |
|---|---|
| Fisiología normal G-FIS | diagrama órgano/tejido, homeostasis, variables, unidades y rango contextual, referencias verificadas |
| Respuesta inmunitaria normal G-INM (si aplica) | células, mediadores, señalización, regulación y tolerancia; evidencia experimental |
| Fisiopatología G-PAT | qué cambia, mecanismos aceptados/hipotéticos, escalas, heterogeneidad y mecanismos alternativos |
| Datos G-DAT | pregunta y estimando, población/selección, comparador, unidad experimental, tiempo y modalidad, medicación/confusores/lote, faltantes, acceso y ética |
| Modelo G-MOD | correspondencia variable/observable, hipótesis, escalas, identificabilidad, estabilidad, calibración, sensibilidad, baseline y validación |
| Interpretación | qué distingue asociación, predicción y causalidad; qué conclusión no puede extraerse; plan de réplica |

La evidencia de cada puerta se registra con IDs de objetivos, actividad independiente, fecha, calificación y estado. Una nota alta no compensa fallos críticos: sin evidencia de fisiología/mecanismo/medición o con fuga de donantes, datos controlados no autorizados, error de escala o causalidad no demostrada, se aplaza el caso hasta corregirlo. No sustituir la rúbrica 25/15/25/20/15 ni el mínimo 90/100.

### 10. Ejemplo de ficha (no lección impartida): B05.P-AUTO-01 — heterogeneidad en lupus
- Pre-requisitos B01-g sangre/linfa, B02-g tolerancia, B03.U02, M11, A12-g diseño, A11/A13-g conteo y dimensión, B04.U03. Evaluar las cinco puertas.
- Antes: explicar homeostasis de poblaciones y regulación inmune, actividad del interferón en respuesta normal y asociación en enfermedad; heterogeneidad y alternativas. No identificar firma de interferón como prueba diagnóstica.
- Fuente: Nehar-Belaid et al. 2020, DOI 10.1038/s41590-020-0743-0; GSE135779, registro público y crudos controlados. Consultar metadatos y condiciones; utilizar procesados si autorizados. 
- Pregunta: estimar diferencias por donante en firma y composición en cohortes de LES frente a comparadores. Describir medidas; preparar pseudo-bulk por donante y tipo celular, FDR, edad/tratamiento si disponibles, partición y validación por cohorte. No imputar variables clínicas inexistentes.
- Baseline: promedio por donante frente a hipótesis simulada; comparar método jerárquico; pruebas de sensibilidad sobre anotación y batch. Si faltan variables de donante, limitar a análisis descriptivo o utilizar datos sintéticos explícitos.
- Producto: notebook reproducible, informe de 4–6 páginas, contraste cuantitativo y mecanismos alternativos, limitación de la generalización y evaluación independiente. No emitir diagnóstico ni recomendación terapéutica.
- Transferencia: contrastar con nefritis renal (diferentes muestras y diseños), no fusionar tejidos ni atribuir causalidad a un grafo. En comparación económica/social, principio I exige correspondencia y límites; no se requiere analogía para LES.

### 11. Control editorial adicional
- ¿La lección normal se estudia antes de la patológica? ¿Se verificaron G-FIS/G-INM/G-PAT según caso?
- ¿La actividad molecular/estadística se distingue de actividad clínica y daño? ¿Están presentes los denominadores y unidad experimental/donante?
- ¿Datos reales accesibles con consentimiento y permisos adecuados? ¿Se evita redistribuir información protegida?
- ¿El modelo explica, predice o es una hipótesis? ¿Se evalúa incertidumbre, identificabilidad, validez externa y explicaciones alternativas?
- ¿Se conservaron los contenidos matemáticos/físicos y la prioridad biomédica originales?

### 12. Principio complementario de apoyo gráfico (aprobado 20-12-2026)

Toda explicación científica incorporará, cuando aporte valor pedagógico, representaciones gráficas, esquemas, simulaciones o visualizaciones que faciliten la comprensión intuitiva, complementen el rigor formal y permitan interpretar los fenómenos estudiados. Las ayudas visuales nunca sustituirán la fundamentación teórica, matemática o experimental correspondiente.

Aplicación: seleccionar una figura por su objetivo de aprendizaje (no por decoración); introducirla y explicarla en el texto; verificar estructura, flechas, escalas, unidades, ejes, leyendas, colores y limitaciones; diferenciar datos observados, simulados e ilustraciones conceptuales. En biología, medicina e inmunología, verificar mecanismos y estructuras frente a fuentes; no inferir causalidad de una representación. En matemáticas/física/estadística, conectar intuición visual con hipótesis, derivación y resultados. Toda figura tendrá descripción alternativa, pie interpretativo, fuente y licencia verificable o identificación original; los gráficos computacionales conservarán código, datos autorizados, parámetros y semilla cuando proceda. No redistribuir figuras sin permiso; si falta licencia, crear alternativa original. Revisar legibilidad y navegación móvil/desktop antes de la validación de la lección. No exigir una imagen para conceptos que no se benefician de ella; justificar su pertinencia.

**Control visual de figuras:** las conexiones, flechas, curvas y enlaces no atravesarán etiquetas, símbolos químicos o palabras; las líneas terminarán en los bordes de nodos cuando corresponda. Ajustar capas, contraste, separación y rutas; revisar todas las figuras nuevas y afectadas a escala de lectura móvil y de escritorio. En diagramas de rutas, evitar que una flecha cruce un nodo no participante o sugiera una conexión inexistente.

**Convenciones y leyendas:** cuando un color, tipo de línea, flecha, símbolo, abreviatura, patrón o marcador codifique información no evidente, incluir una leyenda o etiqueta directa que explique su significado, dirección y, si aplica, unidades y convención de signo. Cada figura debe poder interpretarse con su pie y texto alternativo; no depender sólo del color. Distinguir flujos, relaciones, causas, fuerzas y magnitudes, así como curvas observadas, calculadas y referencias. Evitar leyendas redundantes si los elementos ya están definidos inequívocamente; comprobar legibilidad móvil y coherencia científica.

### 13. Profundidad y autosuficiencia (20-12-2026)

La unidad de contenido es un capítulo de estudio autocontenido, no una ficha de repaso. Para cada concepto central explicar de dónde surge, qué significa, qué hipótesis lo sostienen, cómo se relaciona con otros conceptos y qué permite o no inferir de una medición. Una clasificación biológica debe acompañarse de estructura, mecanismo, regulación, evidencia y contraejemplos apropiados. Un modelo cuantitativo debe incluir notación, justificación de cada paso algebraico o físico, unidades y casos límite; las fórmulas no sustituyen la explicación. Si el fundamento requiere herramientas aún no estudiadas, identificar explícitamente qué resultado se usa y dónde se demostrará, sin presentarlo como demostrado.

Añadir varios tipos de problemas: comprensión y contraste, cálculo guiado con comprobación, transferencia independiente con solución razonada desplegable, e interpretación de datos. Conectar laboratorio y teoría con resultados de control y fuentes precisas. La extensión no es un criterio mecánico: se prioriza completitud, corrección y secuencia didáctica; si el tiempo estimado no basta, documentarlo sin recortar contenido ni cambiar unilateralmente el currículo. Revisar los módulos ya elaborados con este mismo estándar antes de utilizarlos como modelo. Los resúmenes breves pertenecen al repaso, no a la explicación principal.

### Notación matemática y revisión de renderizado

Toda expresión matemática compuesta en prosa (índices, potencias, operadores,
sumatorias, límites, integrales y fracciones) se escribe entre delimitadores
matemáticos de Quarto: `$...$` para notación breve y `$$...$$` para desarrollos
independientes. Los cocientes importantes usan `\frac`, las matrices y vectores
usan entornos matriciales y las cadenas largas de igualdades se separan en líneas
alineadas. No se deja sintaxis TeX visible fuera de bloques de código.

La revisión comprueba el contenido fuente y el HTML con MathJax en Chromium a
360, 390, 768 y 1280 px. Las fórmulas cortas en línea no deben mostrar barras de
desplazamiento; solo se permite desplazamiento local cuando una fórmula
realmente supera su contenedor. La detección de notación sin delimitadores es
obligatoria para M01–M05 y los módulos siguientes.

#### Cobertura de la validación transversal

El control editorial se aplica a todos los módulos desarrollados del manifiesto,
incluidos índices, unidades, lecciones, laboratorios, formularios y bibliografías.
El análisis fuente incluye encabezados, etiquetas de enlace y pies de figura;
excluye código, metadatos e identificadores explícitamente marcados como código.
Se prefieren fracciones apiladas en cocientes matemáticos inequívocos; las barras
en unidades, código y razones compactas donde aclaren la lectura no son errores
por sí mismas. Debe conservarse la precedencia algebraica al reformatear.

Las pruebas de Chromium recorren todas las páginas de cada módulo desarrollado
en 360, 390, 768 y 1280 px, incluidas las soluciones de ejercicios desplegadas.
Comprueban que las expresiones se rendericen, que no haya errores MathJax,
desbordamiento del documento ni barras innecesarias en las fórmulas breves.
La comprobación automática no sustituye la revisión científica y visual de
cada argumento, ecuación o figura.


### Desarrollo explícito de aplicaciones y control de profundidad (23-12-2026)

Una aplicación no se acepta como una afirmación aislada ni como una lista de usos. Desarrollar un caso original suficientemente explicado: pregunta científica o de ingeniería, contexto, variables y datos (observados o sintéticos identificados), hipótesis, procedimiento, ejemplo trabajado con cálculos o razonamiento cuando corresponda, interpretación, controles, alternativas y límites. Conectar la aplicación con el tema de la lección y con los prerrequisitos; no realizar inferencias biomédicas que requieran puertas aún no superadas. Definir términos técnicos y notación cuando se introduzcan. Una única aplicación bien desarrollada es preferible a una lista de menciones. No imponer longitud mecánica: revisar si un estudiante con los prerrequisitos puede comprender y reproducir el razonamiento sin consultar una fuente externa obligatoria. Verificar esta condición en los tres niveles y en las aplicaciones de todos los módulos existentes y futuros. La bibliografía complementa y fundamenta, no sustituye la explicación. La auditoría de 142 lecciones y la ampliación inicial de cinco casos se registran en docs/reviews/transversal-depth-applications-2026-12-23.md; no equivale a cierre de la revisión transversal.
