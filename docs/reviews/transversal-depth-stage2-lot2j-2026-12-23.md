# Auditoría transversal — etapa 2, lote 2j (2026-12-23)

Base publicada: PR #34, squash 0daa9202489ef15928af4fb694aed9f1fbb7e99a, árbol bf52384f7a6cbcfb3119449bc01b9e148ca742ae. Workflow main 51390210342: siete jobs satisfactorios, incluidos deploy, Quarto y Responsive browser checks; en Pages se comprobó contenido nuevo de M11.U07.L02 (0,1169, 0,1184 y 827). Se comprobó main idéntica y ausencia de PR abiertos y de rama de este lote antes de abrirlo.

Alcance: M12.U01–U02, tres nuevas ampliaciones y revisión/refuerzo de la lección U01.L01 ya ampliada. Se conservan V3.1, IDs, horas, objetivos, puertas, estados in_review, fixture y proyecto. Sin cambios de progreso ni M13/M14.

| Lección | Evidencia y criterios |
|---|---|
| M12.U01.L01 | Conserva desarrollo de estructura y aplicación cuantitativa; distingue RMSD para pares ya alineados de optimización rígida sin reflexión; advierte que la figura de coordenadas es abstracta, no geometría física de C-alfa. Conserva fuentes y ejercicios. |
| M12.U01.L02 | Equilibrio de potenciales químicos, conservación, derivada de sensibilidad, signo de energía de plegamiento, cinética reversible y escalas; ejemplo a 298 K, PTM de masa definida, ambigüedad de sitio, aplicación de ocupación con eficiencias de respuesta distintas y controles de proteína total, localización y función; ejercicios razonados. |
| M12.U02.L01 | Desarrolla etapas de LC-MS/MS, residuos, agua, protón, masas de iones b/y y complementariedad, isóbaros/orden de secuencia, ejemplo AGK y reconstrucción de precursor; aplicación de respuesta diferencial e interpretación de señal, controles de digestión, estándares y matriz; ejercicios y código verificable. |
| M12.U02.L02 | Top-N, ventanas programadas, ciclo ideal y condición de muestreo; ejemplo de tres anchuras y 11 s, mezcla no identificable, cobertura por condición y CV muestral con dos perfiles, criterios de QC y límites, ejercicios; no equivale a instrucción de adquisición profesional. |

## Fuentes y activos

- Xiong (2006), *Essential Bioinformatics*, p. impresa 284 (PDF p. 298), consulta real del texto privado autorizado, huellas de masas, digestión parcial y fragmentación/MS/MS. Texto histórico: no implica que cualquier equipo actual use dos analizadores físicos o deflexión magnética. Se preservan referencias de estructura previamente cotejadas Xiong pp. 190–192 y Vega pp. 247–248. No se redistribuyen archivos privados.
- Robic (2010), DOI 10.1187/cbe.10-03-0018, resumen y sección 2 indexada; acceso a texto completo bloqueado, no se afirma lectura completa. Smith, Kelleher y Consortium for Top Down Proteomics (2013), DOI 10.1038/nmeth.2369, definición suplementaria de proteoforma y metadatos. Unimod entradas 21, 35, contrastados incrementos monoisotópicos.
- Matrix Science, documentación de fragmentación peptídica (fórmulas y CID de baja energía); Pino et al. (2020), DOI 10.1074/mcp.P119.001913, resumen y sección de estrategia equilibrada de adquisición DIA. Documentación DIA-NN (inicio rápido) y FragPipe (workflow DIA), para modalidades de biblioteca y límites. No se declara ejecución de motores ni hardware. Los modelos, datos y ejercicios son originales.
- Se inspeccionaron las cuatro figuras l01–l04 originales en conjunto; se conservaron las imágenes y se aclararon pies y alternativas textuales, incluyendo carácter no físico de coordenadas l01 y límites del esquema de adquisición. No se introducen activos externos; procedencia original y licencias sin cambio. Pendiente inspección completa a los cuatro anchos.
- Bibliografía integral, inspección visual global y revisión independiente todavía pendientes; tampoco se afirma cotejo de todos los capítulos de los textos privados.

## Validación

- 107 pruebas locales: 105 aprobadas, 2 omitidas por dependencias M06; incluye dos pruebas nuevas de cinética, masa y ciclo. Source, seguridad, navegación y diff check satisfactorios.
- Ejecutadas todas las celdas del notebook M12 secuencialmente en proceso Python, después de corregir colisión de nombre de variable de tiempo con distribución t importada. Se comprobaron 120 objetivos, 24 contrastes, 6 efectos del fixture, 9 grados de libertad; ciclos 2,1/1,1/0,6 s y CV 1,581/45,415 %. Jupyter no está instalado localmente; ejecución desde kernel limpio pendiente CI.
- Pandoc HTML5/MathJax preliminar de nueve páginas, no es render Quarto ni inspección navegador. CI y cuatro anchos del nuevo lote pendientes; verificar Pages tras squash.
- Tras publicación, 55/142 tendrán ampliación registrada (87 pendientes de intervención específica); no equivale a cierre académico. Próximo lote M12.U03–U05 sólo después del despliegue acreditado. Continúan M01–M07, complementos y revisión integral.
