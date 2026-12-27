# Auditoría transversal — lote 7b, M02 U02 (2026-12-27)

Base main: PR #56 squash 0e831536ca0acef5fdc156f5121de5e68f6c562f; workflow 52079212261 siete jobs satisfactorios, incluido deploy. Pages HTTP 200 en laboratorio M02, encabezado Controles cuantitativos U01, 0,125 y flux_capacity verificados. Sin PR abierto al inicio. Se aplican criterios del gobierno y revisión transversal; issue #39 no asigna reto adicional a esta unidad.

## Evidencia individual

| ID | Revisión, aplicación y controles |
|---|---|
| M02.U02.L01 | Conserva bicapa, transporte pasivo, caminata/Fick, continuidad y solución estacionaria, permeabilidad, relajación y derivación osmótica. Completa el esquema conservativo anunciado pero antes no implementado, flujos por pares y paredes impermeables, suma conservada y positividad con alfa 0,4. Pulso 0/0/10/0/0, perfiles de uno y dos pasos, aproximación al uniforme; alfa 0,8 conserva suma pero crea −6, control uniforme y paso cero. Deriva volumen inactivo fijo b y razón 0,80 frente a 0,75; distingue volumen activo y total, límites y medición. Figura calculada original, ejercicio y funciones reproducibles. |
| M02.U02.L02 | Conserva mecanismos, Nernst, energía de entrada, aniones, capacitancia, acoplamiento y Euler; corrige puntuación dentro de dos fracciones y electroneutralidad. Deriva punto fijo ponderado por conductancias y tiempo característico en paralelo; −52,5 mV, 5 ms y corrientes ±112,5 pA, −40,54 mV tras 5 ms; cambio de gNa a 0,5 da −68,57 mV y 5,714 ms; duplicación simultánea conserva punto fijo y reduce el tiempo a la mitad, G=0 conserva V. Euler fino frente a exacto, paso 15 ms diverge; límites de conductancias y gradientes constantes, no extrapolar a potenciales de acción ni clínica. Figura calculada original y esquema vertical de canales/bomba/simporte que hace cruzar flechas por proteína. |

## Materiales y fuentes

- Índices, formulario, laboratorio, README, notebook, código, pruebas, tracker y registro de activos (dos nuevas figuras originales y una regenerada, misma convención de licencia). Inspección aislada a 310 px de seis imágenes de U02 y esquema vertical corregido; no equivale a revisión visual de sitio.
- Cotejo focalizado OpenStax Biology 2e §§5.1/5.2/5.3/5.4 (bicapa, transporte, tonicidad, vesículas); revisión Live cell imaging and systems biology, apartado FRAP (extracto indexado, difusión y unión); notas Oxford de métodos numéricos, esquema explícito y estabilidad; guía de Cornell de circuitos de membrana, suma de conductancias paralelas (extractos indexados, no lectura íntegra). No se recuperaron capítulos privados de Essential Cell Biology. Derivaciones/casos originales, sin datos clínicos ni medidas experimentales.
- 131 pruebas locales: 129 satisfactorias, dos omitidas por dependencias ajenas al lote. Se detectó y corrigió un delimitador en prueba de notación. Fuente, seguridad, navegación, diff, Pandoc HTML5/MathJax de siete páginas sin delimitadores literales. Seis celdas ejecutadas secuencialmente (no kernel Jupyter). Quarto y navegador 360/390/768/1280 pendientes de CI.
- Después de publicación: 128/142 primeras ampliaciones, catorce restantes (seis M02 y ocho M01). No es cierre académico global. V3.1, IDs, horas, objetivos, puertas, evaluación, proyectos, licencias y progreso intactos; M13/M14 no iniciados.
