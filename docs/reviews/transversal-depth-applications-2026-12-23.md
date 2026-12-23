# Auditoría editorial transversal y ampliación inicial (2026-12-23)

## Alcance y diagnóstico

Revisión del fuente QMD de 142 lecciones M01–M12 en main, commit 72436443. Se contaron tokens separados por espacios en los niveles fundamental, riguroso y avanzado, sin práctica/cierre. La detección de aplicación busca encabezados explícitos con aplicación/caso aplicado/caso biomédico; no mide aplicaciones con encabezados distintos ni suficiencia científica. El umbral de 40 palabras es una señal de cribado, no un requisito mecánico. La revisión completa exige lectura cualitativa de ejemplos, fuentes, mecanismos, ecuaciones y transferencia.

| Módulo | Lecciones | Mediana aproximada de palabras teóricas | Aplicaciones con encabezado explícito | De ellas <40 palabras |
|---|---:|---:|---:|---:|
| M01 | 8 | 2209 | 8 | 0 |
| M02 | 10 | 1404.5 | 10 | 0 |
| M03 | 12 | 1095.5 | 5 | 0 |
| M04 | 10 | 859 | 3 | 0 |
| M05 | 16 | 758.5 | 16 | 4 |
| M06 | 12 | 758 | 11 | 1 |
| M07 | 14 | 536 | 14 | 8 |
| M08 | 10 | 433 | 10 | 10 |
| M09 | 14 | 362 | 14 | 14 |
| M10 | 12 | 386.5 | 12 | 12 |
| M11 | 14 | 306 | 14 | 14 |
| M12 | 10 | 310.5 | 10 | 10 |

Las 60 lecciones M08–M12 tienen aplicaciones explícitas de menos de 40 palabras. M03/M04 también incluyen casos bajo otros nombres; no inferir ausencia sólo por encabezado. La caída comienza antes de M08 y obliga a revisar todos los módulos, no a imponer una cuota de palabras.

## Corrección inicial

| Lección | Corrección |
|---|---|
| M08.U05.L02 | Cardinalidad y universo de tasa única, calidad Phred, cobertura, invariantes y caso de pérdida de evidencia. |
| M10.U01.L01 | Normalización explícita de pesos, derivación de mezcla y diseño con réplicas, caso composición vs regulación. |
| M11.U06.L01 | Artefacto técnico, identificabilidad, representación latente, ELBO ilustrativo y caso de población rara. |
| M12.U01.L01 | Dominios, ligandos, fundamentos geométricos, RMSD y comparación de estados de receptor. |
| M12.U04.L01 | Señal, normalización, mecanismos de faltantes, ejemplo multiómico, corridas C01–C12, condición y lote por color/trama. |

La figura M12 l07 se regeneró con el fixture y semilla originales, sin modificar datos ni modelo; se inspeccionó la imagen local. Se verificó la estructura 15 secciones y el detector de notación del repo en las cinco lecciones. El render completo y el control navegador corresponden al CI. Se consultaron Galaxy Training Network (Mapping y Quality Control), HBC (Experimental planning considerations), OSCA (Correcting batch effects), documentación scVI (Generative process) y EMBL-EBI (What is proteomics). Se cotejaron Xiong (2006), pp. 173–178, 190–192, y Vega Castro/Reyes Montaño (2020), pp. 247–248 y 114; las fuentes privadas no se publican. No se atribuye revisión independiente. Las otras fuentes del catálogo y la auditoría no se dan por cotejadas íntegramente.

## Trabajo pendiente transversal

- M08–M12: 55 lecciones restantes requieren ampliación fundamental, rigurosa y avanzada, fuentes verificadas, aplicaciones y prácticas razonadas. Las cinco revisadas aún requieren cierre académico global.
- M01–M07: 82 lecciones requieren revisión cualitativa de aplicaciones y autonomía; priorizar textos más condensados (M05–M07) y casos con encabezados no uniformes.
- No declarar ningún módulo validado por extensión ni por CI. No iniciar producción M13/M14 con la pauta de resumen: utilizar la norma de capítulo autocontenido y dejar registro de la auditoría todavía pendiente.
- Cada aplicación debe describir pregunta, sistema, datos/variables, procedimiento, ejemplo desarrollado, interpretación, controles y límites; usar escenarios originales y etiquetar simulaciones. Si no hay aplicación biomédica pertinente, usar un ejemplo legítimo de la disciplina y explicitar relación futura. Los términos y símbolos se definen al introducirlos.
- Conservar currículo, objetivos, horas, identificadores y puertas. Continuar por lotes coherentes con PR y validaciones; no confundir revisión de cribado con revisión integral.
