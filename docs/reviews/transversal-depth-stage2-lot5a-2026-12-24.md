# Auditoría transversal — lote 5a, M04 U01–U02 (2026-12-24)

Base main, squash PR #46 17254eacffa16eb16afa298dbfb90d444d14cdfd; workflow 51631205959 con los siete jobs satisfactorios; HTTP 200 del laboratorio M05 publicado y comprobación de anclas/contenidos U06/U08 (0,075, 0,7303, 0,802). Sin PR abierto al comenzar. Leídos documentos de gobierno e informe transversal; se preservan los retos optativos ya publicados del issue #39, sin nuevos objetivos obligatorios. M04 no tiene un punto específico asignado en dicho issue.

## Evidencia por lección

| ID | Rigor, autosuficiencia, aplicación y controles |
|---|---|
| M04.U01.L01 | Conserva conteo de alelos, demostración del equilibrio, Wahlund, Pearson y exceso de homocigosis. Deriva ley exacta de heterocigotos condicionada al total de copias A y soporte/paridad. N=4, K=2: masas 1/7 y 6/7; contraste exacto por orden de probabilidad. Genotipos sintéticos 25/50/25 y 30/40/30: p=0,5, H=0,4 y F=0,2, Pearson=4; exclusión diferencial y ejemplo de lecturas agregadas 0,875 frente a p=0,5. Controles de cobertura, referencia y parentesco; no inferencia causal. |
| M04.U01.L02 | Conserva derivación diploide y equilibrio interior estable, solución haploide y mutación reversible. Aclara fases de selección y unión aleatoria, aptitud relativa y supervivencia/fecundidad. 200 plantas sintéticas, supervivientes 40/90/30: p=0,53125, H observada 0,5625 vs H esperada 0,49805, control igual 0,5 y mutación posterior 0,5353125. Cociente crudo por oportunidad no sinónima/sinónima 0,5, límite de denominador cero y advertencia sobre modelos/saturación. |
| M04.U02.L01 | Conserva derivación binomial, decaimiento de H, absorción eventual y mezcla. Deriva varianza entre réplicas; absorción exacta en N=2 tras dos pasos 0,33203125. Simula 200 réplicas en N=20 y 200, semillas 0–199, H observado 0,31210 y 0,47502, EE 0,01349 y 0,00241, contraste con H teórico. Controles extremos, tiempo cero y migración; limita inferencias del tamaño efectivo y fragmentación real. |
| M04.U02.L02 | Conserva aislamiento y modelos de migración/forzamiento, estructura y reloj; corrige región físicamente admisible a media fija y régimen m=1. Define y deriva solapamiento fenológico, campo sintético 0,2 vs ambiente común 0,9, controles 0 y 1. FST ideal en dos loci 0,04 y 0,64, sin umbral de especie; reloj con dos tasas alternativas da 2 y 1 millones de años, no datación real. Contrastes de ambiente, compatibilidad, viabilidad y marcadores independientes. |

Se mantienen ejercicios, demostraciones válidas, objetivos, horas y prerrequisitos. Actualizados índices U01/U02, laboratorio, notebook, formulario y funciones/tests; aplicaciones sintéticas originales, no experimentos ni datos de pacientes.

## Cotejo de fuentes y figuras

- Fuentes públicas focalizadas: OpenStax Biology 2e §§19.1 (Hardy–Weinberg), 19.3 (modalidades de selección), 18.2 (barreras y divergencia); Wigginton et al. 2005, pasaje sobre la distribución condicional de H y los límites del test asintótico accesible en el PDF de autores; Coop cap. 5, tasas de sustitución y reloj; MIT OCW HST.508 lecture 1, modelo de deriva binomial y heterocigosis; Holsinger y Weir 2009, distinción entre parámetro, estimación e interpretación de estructura. Enlaces en las lecciones, no afirmación de lectura completa de todas las ediciones.
- Cotejo focalizado de material docente privado autorizado consultando pasajes específicos de equilibrio y pruebas genotípicas, selección, mutación, migración, deriva (probabilidad de fijación), especiación, flujo y reloj molecular. No se importan texto, gráficos ni casos del libro. Sin divulgar títulos, identificadores ni localizadores privados; resto del catálogo y comprobación académica integral pendientes.
- Figuras originales hardy, selection, drift y speciation regeneradas; gráficas compactas, paneles de deriva apilados, esquema de divergencia vertical. Inspección aislada a 310 px con rótulos, ejes, flechas y leyendas visibles. No equivale a inspección de toda la página en navegador.

## Controles y pendientes

- 121 pruebas locales: 119 satisfactorias y 2 omitidas por dependencias externas al lote. Todas las celdas del notebook M04 ejecutadas secuencialmente en Python (no kernel Jupyter); outputs registrados. Validación de fuente, seguridad, navegación y diff satisfactorias; conversión preliminar Pandoc HTML5/MathJax de ocho páginas. Quarto no disponible localmente; CI y navegador 360/390/768/1280 px pendientes.
- Tras publicación: 106/142 primeras ampliaciones, 36 restantes (seis M04 y treinta M01–M03). No equivale a cierre académico. Pendientes revisión integral de fuentes, evaluación científica y visual de todas las páginas (incluidos complementos), y trazabilidad de los puntos del issue #39 en módulos pertinentes. No se modifican V3.1, horas, objetivos, puertas, evaluación, licencias, proyectos obligatorios, estados, progreso ni M13/M14.

### Corrección del control remoto PR #47

El workflow 51642074096 falló en bootstrap-tests por dos comprobaciones de notación: el paréntesis literal de la URL de Coop cerraba prematuramente la máscara de destinos Markdown, haciendo que ocho fragmentos de la URL se reconocieran como subíndices sin tipografiar. Se codifican los paréntesis como %28/%29 y se comprueba el destino (redirección al capítulo 5 correcto). No se cambia la prueba ni se altera el contenido científico. Se reprodujo el fallo en un clon del head y se vuelven a ejecutar todas las pruebas sobre la corrección; los checks del nuevo SHA y publicación deberán verificarse por separado.
