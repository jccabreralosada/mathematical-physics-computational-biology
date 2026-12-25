# Auditoría transversal — lote 5c, M04 U05 (2026-12-24)

Base main squash PR #48: 2d79515054b6126f404acdc631770026229ea2c6; workflow main 51675517010, siete jobs satisfactorios incluido despliegue; laboratorio M04 publicado HTTP 200 con controles U03/U04 y resultados 0,68256, 0,696, 0,0674 y 324,39. Clon exacto y sin PR abierto al comenzar. Se consultaron gobierno e informe transversal. No hay punto específico de M04 en issue #39.

## Evidencia por lección

| ID | Rigor, profundidad, aplicación y controles |
|---|---|
| M04.U05.L01 | Conserva definición de comunidad, composición, prueba de cota de Shannon, Bray–Curtis, mecanismos y ejercicios. Añade cota de Simpson por Cauchy, diversidades efectivas y probabilidad de no detección (0,90438 y 0,36603 con q=0,01, n=10 y 100). Desarrolla dos cantidades sintéticas 100/100 y 100/300, sesgo de eficiencias 1:3 (misma composición observada 0,25/0,75); corrección por calibración recupera composición, no carga absoluta. Contrasta HMP (4788 muestras, 242 participantes), unidad de replicación, controles independientes, composición frente a función y límites causales. |
| M04.U05.L02 | Conserva derivaciones de balance, control proporcional, estabilidad explícita, balance térmico, prueba de Lyapunov y ejercicios. Corrige exponentes decimales deformados. Deriva Euler implícito: en t=20, explícito 5,0625 e implícito 0,006664 frente a exacto 0,0000454. Caso de recambio con igual equilibrio 40, tasas 0,3 y 0,6 por h, estimación logarítmica con observación transitoria, más una unidad de error produce 0,3324 y 0,8214 por h; control estacionario no identifica tasa, sensibilidad, validación en tiempo independiente y limitaciones. Señal abstracta, no parámetro clínico. |

## Cotejo y materiales

- Fuentes privadas autorizadas: extracción y lectura focalizada de pasajes de un manual de estimación lineal para estabilidad continua/discreta y Euler, y de un texto de redes para entropía y máximo de entropía. No se localizó fuente privada específica sobre microbioma; no se atribuye a los textos privados lo que no cubren ni se publican localizadores, títulos adicionales ni texto privado. Cotejo focalizado, no lectura de ediciones completas.
- Fuentes públicas: publicación HMP 2012 en Nature (tamaño y diseño de referencia); resúmenes de Gloor, Vandeputte y Jost (composición, carga absoluta y número efectivo), no artículos completos de estos tres; notas UBC de estabilidad absoluta y OpenStax Biology 2e §33.3 (homeostasis y regulación). Referencias enlazadas en lecciones y bibliografía general conservada; revisión integral de recursos pendiente.
- Figuras originales composition y feedback reorganizadas en vertical, rótulos, leyendas, paneles y retorno contrarregulador; inspección aislada a 310 px legible. No equivale a revisión de todo el sitio. Notebook autocontenido, código, controles, formulario e índices actualizados.

## Controles y pendientes

- Las celdas de código del notebook se ejecutaron secuencialmente en Python, no kernel Jupyter. Outputs guardados. 123 pruebas locales: 121 satisfactorias y dos omitidas por dependencias ajenas al lote; fuente, seguridad, navegación, diff y conversión preliminar Pandoc HTML5/MathJax de seis páginas satisfactorios. CI se detalla en el PR; Quarto no disponible localmente, render de sitio a 360/390/768/1280 pendiente de CI.
- Tras publicación: 112/142 primeras ampliaciones, 30 restantes (M01–M03). No cierre académico; quedan cotejo integral, materiales complementarios, inspección visual y puntos aplicables de issue #39. Sin cambios de V3.1, horas, IDs, objetivos, puertas, proyectos, evaluación, progreso, licencias o M13/M14.
