# Auditoría reproducible de ejecución M01–M12 — lote 12a (29-12-2026)

**Fase 1 en revisión, sin cierre académico.** Base pública `c1edfc1ff3042b06ca2a4a1956cc40a25772f089` (PR #79), workflow main [52478676241](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52478676241), siete jobs satisfactorios. Se verificó el squash, main protegido, sin PR abierto previo y Pages HTTP 200 (inicio y M05.U04.L02; cita y advertencia sobre normal conjunta visibles). Manifiesto: 40 módulos, 2.975 horas, 12 en revisión. No se modifica el currículo ni se habilita estudio formal.

## Evidencia por laboratorio

Se inspeccionaron logs originales del workflow en la base, no sólo el resultado global. Para M01–M05 se recuperaron los notebooks y los modelos Python de ese mismo SHA y se ejecutaron localmente todas las celdas de código en un proceso Python 3.12.16 distinto por notebook, en orden, con código de salida 0. Primera celda coincide con model.py (ignorando espacios externos). No se trató de un kernel Jupyter local; los resultados de salida se contrastaron con las pruebas existentes y casos de control. Los 65 tests test_m01.py a test_m05.py pasaron. No se usan datos personales.

| Módulo | Ejecución y control observable |
|---|---|
| M01 | 9 celdas, salida 0; dilución 6,25 mL, 0,00125 mol; control energía Born con carga doble y equilibrio. |
| M02 | 6 celdas, salida 0; geometría esfera A/V 0,6 y 0,2; MSD simulada 97,8168 frente a 100 teórico. |
| M03 | 7 celdas, salida 0; longitud del intervalo HBB por convención semicerrada 1608, contraste calibrado 2,99077 frente a ideal 4. |
| M04 | 7 celdas, salida 0; Hardy-Weinberg (0,36; 0,48; 0,16), distribución exacta H condicionada (1/7, 6/7) y comparación de proteínas públicas ya incorporadas. |
| M05 | 10 celdas, salida 0; PCA espectro (5,6; 2,4), fracción 0,7, SSE residual 12; óptimo de partición SSE 4 sin escalar frente a 1 al cambiar escala. |
| M06 | Job [162347550254](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52478676241/job/162347550254): 13 tests científicos, notebook ejecutado y salida escrita (88529 bytes); informe Quarto ejecutable satisfactorio. Job R [162347549964](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52478676241/job/162347549964): R 4.3.3 y checks Bioconductor y proyecto sintético por donante satisfactorios, exactitud 11/12 frente a baseline 6/12; no evidencia clínica ni validación externa. |
| M07 | Job Python anterior, notebook escrito (12950 bytes), paso satisfactorio. |
| M08 | Job Python anterior, notebook escrito (6266 bytes), paso satisfactorio. |
| M09 | Job Python anterior, notebook escrito (8303 bytes), paso satisfactorio. |
| M10 | Job Python anterior, notebook escrito (10132 bytes). Job R: DESeq2 1.42.0, edgeR 4.0.16 y limma 3.58.1; diez rechazos por método al FDR 0,05 en fixture sintético, comprobaciones de signo y diseño incluidas en script; archivos contrastes, PCA, diagnóstico y sesión no vacíos. No equivale a exactitud en datos reales. |
| M11 | Job Python anterior: instalación AnnData 0.12.6, Scanpy 1.11.5, igraph 0.11.9; ejecución de todas las celdas incluidas construcción AnnData, contrastes de pseudobulk, control de conservación, sensibilidad, Leiden y UMAP; notebook escrito (185999 bytes). Corrige la limitación de ejecución local parcial documentada en 9f mediante evidencia del CI real, no mediante instalación simulada. |
| M12 | Job Python anterior, notebook escrito (67381 bytes), paso satisfactorio. |

El job bootstrap del mismo run ejecutó 147 tests, 11 omitidos en ese entorno. Los 13 tests científicos M06 se ejecutaron en el job de dependencias completas, no se atribuye cobertura completa a bootstrap. No se descargaron ni inspeccionaron los resultados gráficos o notebooks ejecutados del runner; los logs acreditan ejecución, no inspección visual ni exactitud de todas las salidas. Permanecen por consolidar evidencia de cada proyecto obligatorio, casos límite y correspondencia actividad/objetivo, fuentes, y revisión visual científica.

## Mejora de reproducibilidad

El workflow anterior ejecutaba en kernel limpio M06–M12, pero M01–M05 sólo tenían pruebas y ejecución local. Se incorpora un paso de CI que ejecuta M01–M05 mediante nbconvert, desde directorios individuales, sin escribir resultados en el repositorio, y exige notebook resultante no vacío; cualquier fallo detiene el paso. Se reutiliza el runner Python y dependencias existentes, sin relajar controles ni introducir servicio de pago. Validación del nuevo paso en GitHub pendiente del PR.

## Controles transversales

En log site-build [162347667217](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52478676241/job/162347667217) se recontaron 268 registros por cada ancho 360 / 390 / 768 / 1280 (1072 comprobaciones); el script de la base abre también los detalles de soluciones. Esto acredita controles automatizados de contención, navegación, matemática y contraste; no certifica todas las figuras visualmente. El job [deploy 162353411097](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52478676241/job/162353411097) reportó publicación exitosa del SHA exacto.

No se incorporan textos ni recibos de fuentes reservadas; sigue pendiente consolidar sus cotejos por canal autorizado, referencias científicas específicas y matriz de evidencias por lección/recurso. No se altera progreso personal, licencias, objetivos, horas, evaluación, puertas, módulos posteriores ni retos optativos. M13/M14 siguen sin iniciar; no hay cierre de M01–M12 ni aceptación global.
