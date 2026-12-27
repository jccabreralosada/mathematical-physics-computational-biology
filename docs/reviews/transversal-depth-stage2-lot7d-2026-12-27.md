# Auditoría transversal — lote 7d, M02 U04 (2026-12-27)

Base main: PR #58 squash 634a341b0342e08f800c5903817408c5f3a323dd; workflow 52106148398 siete jobs satisfactorios incluido deploy. Pages HTTP 200 en laboratorio M02, encabezado Controles cuantitativos U03, 0,2753 y endosomal_fates verificados. Sin PR abierto al inicio. Criterios de gobierno y revisión transversal; issue #39 no asigna reto adicional a esta unidad.

## Evidencia individual

| ID | Revisión, aplicación y controles |
|---|---|
| M02.U04.L01 | Conserva fases, puntos de control, segregación, contabilidad de cromosomas y crecimiento. Precisa CDK4/6 y APC/C, tasa efectiva no frecuencia de división individual. Deriva densidad normalizada de edades en ciclo determinista y su inversa; 60/25/15 % de eventos, T=24 h, fronteras 12,35/19,16 h y duraciones 12,35/6,81/4,84 h, comparación con regla uniforme; reconstrucción de fracciones, límites de edad cero y T. Caso normal sintético de cultivo epitelial, artefacto 50 dobles y efecto sobre denominador 100/950, controles citometría, singletes, EdU, marcadores, seguimiento y réplicas; no inferir duraciones de perfil arbitrario. Curva calculada, esquemas de ciclo y perfil ADN redimensionados. |
| M02.U04.L02 | Conserva fases I/II, conteo de ADN, demostración 2^n, haplotipos ligados y no disyunción. Aclara fase AB/ab, diferencia fracción recombinante de frecuencia de meiosis con intercambio. Caso de tetradas completas cero/un intercambio: tabla 180/180/20/20, r=0,10, q=0,20; deriva varianza por meiosis frente a independencia incorrecta, SD 0,02 frente a 0,015; controles extremos y simulación reproducible de 2000 repeticiones (media 0,10049, SD 0,02040); límites por conversión, intercambios múltiples, selección, genotipado y agrupamiento. Esquema meiótico vertical y figura original de tetradas. |

## Materiales y fuentes

- Índices, formulario, laboratorio, README, notebook, código, pruebas, tracker y registro de activos (dos nuevas figuras originales, tres regeneradas, idéntica convención de licencia pendiente de definición). Inspección aislada de figuras a 310 px, ajuste de etiquetas, contraste y dirección de flechas; no equivale a revisión visual de sitio.
- Cotejo focalizado OpenStax Biology 2e §§10.2/10.3/11.1/13.1 (extractos de fases, regulación, meiosis y ligamiento); Guidelines for the use of flow cytometry and cell sorting in immunological studies (PMC7350392, extracto de contenido de ADN), A novel, rapid and sensitive flow cytometry method reveals degradation of promoter proximal paused RNAPII in response to UV (PMC9410883, extracto método EdU/ADN y marcador mitótico). No se afirma lectura íntegra ni recuperación de capítulos privados de Klug. Derivaciones, conteos, simulaciones originales, no datos biológicos reales.
- 133 pruebas locales, 131 satisfactorias, dos omitidas por dependencias ajenas al lote. Seis celdas ejecutadas secuencialmente (no kernel Jupyter). Validación de fuente, seguridad, navegación, diff y Pandoc HTML5/MathJax de siete páginas sin delimitadores literales. Quarto y navegador 360/390/768/1280 pendientes de CI.
- Tras publicación: 132/142 primeras ampliaciones, diez restantes (dos M02, ocho M01). No es cierre académico global ni revisión independiente. V3.1, IDs, horas, objetivos, puertas, evaluación, proyectos, licencias y progreso intactos; M13/M14 no iniciados.
