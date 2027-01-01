# M11 — recotejo focalizado y controles de dominio

Fecha: 1 de enero de 2027. Estado: en revisión; no constituye cierre integral.

| Lección | Localizador público consultado | Alcance contrastado |
|---|---|---|
| U01.L01 | OSCA Intro 3.20 §3.2 | unidad donante frente a célula |
| U01.L02 | OSCA Intro 3.20 §§3.1–3.3 | lecturas, UMI y contexto de deduplicación |
| U02.L02 | OSCA Advanced 3.22 §§8.1–8.2 | dobletes e intermediarios aparentes |
| U03.L01 | OSCA Basic 3.22 §3.2 | tendencia media-varianza, residual no prueba |
| U04.L01 | Traag et al. 2019, resumen e introducción | conectividad de comunidades, no identidad celular |
| U04.L02 | OSCA Basic 3.18 §7.2.1 | referencia incompleta y etiqueta desconocida |
| U05.L02 | OSCA Multisample 3.22 §§6.1–6.2 | abundancia por muestra y exposición total |
| U06.L01 | OSCA Multisample 3.21 §§1.2 y 1.4 | QC por lote, límites de mezcla |
| U06.L02 | OSCA Advanced 3.23 §10.2.1 | orden relativo y ramificaciones |
| U07.L01 | Dimitrov et al. 2022, resumen | incertidumbre dependiente de recurso y método |

Se consultaron los extractos pertinentes, no se acredita lectura íntegra de cada obra. Localizadores, citas y ejemplos originales están en las lecciones y recursos del módulo.

## Reproducibilidad y límites

- Antes de corregir: iteradores de proporciones y pares agotados con error estadístico, iterador de índices QC con TypeError, tasa exacta no nula redondeada a cero. Ahora se consume cada iterable una vez y se rechaza el subdesbordamiento de conversiones racionales exactas; se preserva el cero exacto. 21 pruebas M11/M12 superadas, incluidos casos límite nuevos.
- Ejecución secuencial en proceso Python nuevo: AnnData 0.12.6, 756 células sintéticas iniciales, 732 retenidas, 12 donantes, 48 grupos pseudobulk; conservación de conteos y 12 etiquetas desconocidas. Las 11 celdas de código concluyeron con éxito, incluidos PCA/kNN/Leiden/UMAP, identidad de observaciones y variables tras guardar y recargar H5AD y el nuevo control de dominio. El intento de kernel Jupyter limpio falló por restricción del entorno; no se acredita ejecución mediante kernel limpio. No se guardan salidas del cuaderno.
- Reto optativo compartido #39: 100 réplicas semilla 42; gamma=15, peso=0 concordancia media con tipo 0,976958 y lote 0,506875; peso=2 tipo 0,506458 y lote 0,984542; 100 válidas en ambas configuraciones. Una réplica fallida en gamma=0, peso=0 se contabiliza, no se oculta. Es simulación, no validación biológica ni corrección de lote.
- Pendiente auditoría de objetivos y recursos completos, nueva revisión visual Quarto a cuatro anchuras, verificación de publicación y consolidación científica. No se alteran currículo, puertas, evaluación ni reto optativo.
