# M05 — revisión de construcción (2026-12-21)

Estado in_review. 45 h orientativas, ocho unidades, 16 lecciones, 48 objetivos, 16 figuras originales y un laboratorio/proyecto integrado. Prerrequisito formal ninguno. Las horas no restringen profundidad. Se cubre íntegramente la fila V3.1: funciones, logaritmos, matrices, autovalores, probabilidad, Bayes, distribución normal/binomial/Poisson/NB, inferencia, tests, regresión, FDR, diseño, PCA y clustering. Se agregan fundamentos de medida, rango, proyección, covarianza, LGN, MLE, t, Wilson, potencia, dependencia, pseudorreplicación, Fisher, Holm y error Monte Carlo. Se explicitan teoremas auxiliares no demostrados (unicidad y convergencia de generadoras, regularidad bajo integral) y se reservan sus tratamientos exhaustivos a A01–A03. No se altera el currículo.
 
Fuentes verificadas en línea: MIT 18.06, OpenIntro, MSMB, ISL, DOI BH; Ross 8.ª edición se cotejó con el índice previamente auditado. Material privado Aranda, UNAL, UV y UGR está mapeado mediante catálogo V3.1; no se ha reabierto cada PDF ni certificado lectura completa en esta fase. Se registra como revisión pendiente, no como consulta directa. No se redistribuyen materiales de máster ni exámenes. 

Se implementaron pruebas unitarias que comprueban normalización y momentos de conteos, Bayes, proyección, covarianza, Wilson, permutación, OLS, BH, PCA, k-means y simulación con semilla. Notebook ejecutado por celdas en Python estándar y resultados recogidos. El proyecto usa exclusivamente modelo gaussiano sintético, σ conocida y verdad de simulación; contempla lote y dependencia. En confusión p no calibrado para efecto biológico; no se afirma violación de BH ni inferencia clínica. Se conservan puertas B01–B03 y evaluación formal privada por chat. La validación técnica no equivale a evaluación científica externa. Pendiente revisión integral y autorización del programa.

## Revisión de notación y conexiones estadísticas — 21-12-2026

- Matrices explícitas y vectores columna/fila en U01, U02, U08 y ejemplos del laboratorio; solución de sistemas y autovalores en pasos.
- Derivada por límite, logaritmos, sensibilidad y calibración con fracciones y desarrollo separado.
- U04: CDF normal derivada mediante erf, cola complementaria erfc; conexión gamma–Poisson, varianza total y modelos condicionales.
- U06: distribución normal condicional, error/residuo, MCO/MV y grados de libertad, homocedasticidad/heterocedasticidad, enlace y verosimilitud de GLM.
- Fuente adicional NIST DLMF §7.2; se conserva el plan y estado in_review. No equivale a revisión integral de fuentes privadas o certificación académica.

### Auditoría de notación y presentación

Revisión de las 16 lecciones y materiales complementarios: conversión de
notación plana con índices, potencias y operadores a LaTeX delimitado;
desarrollos de estadística descriptiva, integral gaussiana, inferencia,
regresión, multiplicidad, diseño experimental, PCA y agrupamiento en bloques
legibles. Prueba automatizada en fuente para detectar notación sin delimitadores
y validación Chromium de ecuaciones y barras de desplazamiento en línea.
