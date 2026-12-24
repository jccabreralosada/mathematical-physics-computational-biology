# Auditoría transversal — etapa 2, lote 3b (2026-12-23)

Base publicada: PR #37, squash 6ad232032ff2b500d6d95421ea71b200c9edff92, árbol reproducido b38b99708cf991ff9c397d797eb76d8c8ec5776f. Workflow main 51460170224: siete jobs exitosos, incluido despliegue. Pages M07.U03.L01 inspeccionada: tabla de CIGAR, FLAG, MAPQ 255 y fracciones 1/2 y 2/3 visibles; tabla de contenido con nivel avanzado. Sin otros PR abiertos antes del lote.

Alcance: ocho lecciones M07.U04–U07, índices, laboratorio, notebook, formulario, biblioteca de código, dos figuras adaptadas, bibliografía y controles. Conservación de lecciones previas, V3.1, IDs, horas, objetivos, puertas, fixture y estados in_review. Ningún dato clínico ni servicio de búsqueda externo ejecutado.

| Lección | Evidencia académica y decisión |
|---|---|
| M07.U04.L01 | Conserva demostración inductiva y ejemplo matricial; explicita tres estados, recurrencias y bordes afines como variante teórica, costos de bloques, amplicones artificiales 6 y 14, traducción y marco, simetría y control idéntico. No implementa óptimo afín. Figura l07 enmarca celdas en vez de superponer línea a números. |
| M07.U04.L02 | Conserva demostración local; diferencia denominadores y cobertura, score local ≥ global condicionado a mismo sistema; control de fragmento repetido 8 y candidato completo 13, empate y límite funcional. Figura l08 enmarca celdas y reinicio. |
| M07.U05.L01 | Condiciones del modelo clásico, distinción E/probabilidad, multiplicidad de consultas, tamaño de base y ejemplo E 9,54/0,00931/0,00000909, sensibilidad de semilla frente al exacto. Figura l09 interpretada por décadas, no salida BLAST. |
| M07.U05.L02 | Deriva costo de estados/movimientos y pares, interpreta entropía/cobertura; distancias p con 3/4/3 sitios, política de huecos, duplicación y sesgo. Figura l10 interpretada con cobertura. |
| M07.U06.L01 | PSSM y fondo explícito, cambio de composición, score de ACT 2,748, enumera 64 ventanas (1 a 2,5 bits, 3 a 2), explica entrenamiento versus test, calibración y hebra. Figura l11 interpretada por posición. |
| M07.U06.L02 | Derivación forward escalado con factores e imposibilidad, matriz de transición en bloque, ejemplo AG: posterior camino RR 0,364, P final 0,591, evidencia relativa 0,825 frente a fondo; prueba 2000 símbolos. Figura l12 distingue emisiones y transiciones. |
| M07.U07.L01 | Demuestra traslación óptima con rotación fija, RMSD 0,707 y 0,5 Å; cobertura 5/5 vs 4/5 y RMSD 1,897 vs 0,707 Å, pLDDT/PAE y límites. Figura l13 mantiene coordenadas. |
| M07.U07.L02 | Proyecto integra controles y evaluación por criterio score (no verdad biológica), sensibilidad 3/3 frente a 1/3 a distintas semillas, umbral 2 da 3/4, preserva evidencia de descartados e interpretación de cobertura/identidad. Figura l14 continúa comparando scores del fixture. |

## Fuentes cotejadas, localizadores y límites

- Xiong (2006), *Essential Bioinformatics*, consultas a secciones pertinentes del archivo privado autorizado: cap. 3 pp. 34–40 impresas/PDF 48–54; cap. 4 pp. 52–56/PDF 66–70; cap. 5 pp. 63–68/PDF 77–82; cap. 6 pp. 75–82/PDF 89–96; cap. 7 pp. 86–88/PDF 100–102; cap. 12 pp. 173–177/PDF 187–191 y pp. 181–183/PDF 195–197. Lectura de secciones y extractos pertinentes (no texto íntegro de todos los capítulos). No se redistribuyen libros ni ejemplos protegidos, ni se trasladan afirmaciones históricas de velocidad de búsqueda a herramientas actuales.
- EMBL-EBI Pairwise sequence alignment: distinción local/global; Needleman–Wunsch (1970), DOI 10.1016/0022-2836(70)90057-4 y Smith–Waterman (1981), DOI 10.1016/0022-2836(81)90087-5: localización de trabajos originales y extractos iniciales de copias académicas; no cotejo completo de artículos.
- NCBI BLAST FAQ, entrada Expect value, dependencia de tamaño y cadenas cortas. Glosario NCBI devolvió verificación web, no se declara leído íntegro. Karlin/Altschul DOI 10.1073/pnas.87.6.2264: resumen, extracto inicial y documentación NCBI del cálculo de parámetros (score esperado negativo y posibles positivos). No es calibración de BLAST de los ejemplos.
- EMBL-EBI Multiple sequence alignment (definición y relación evolutiva); PHYLIP Newick (representación). EMBL-EBI Protein classification, What are HMMs? (MSA, inserciones/deleciones y perfiles); no se asume que las transiciones ocultas sean transiciones de aminoácidos. PDB-101 Introduction, referencias a formato, coordenadas faltantes y ensamblaje; EMBL-EBI For AlphaFold models y módulos pLDDT/PAE (confianza local y orientación, no ajuste experimental). FAQ AlphaFold devolvió índice dinámico, no contenido completo. Se añaden localizadores explícitos, sin validación empírica de modelos.
- Figuras l07–l14 inspeccionadas como montaje; l07/l08 regeneradas con borde ocre en celdas de traceback, contraste de cifras y texto explicativo, vistas como imágenes a 360 px. Las otras seis siguen originales. Sin cambio de licencia. Render visual de páginas a cuatro anchos requiere CI y revisión completa, no se afirma aquí realizada.

## Validación y pendientes

- 111 pruebas locales, 109 aprobadas, 2 omitidas por dependencias M06. Nuevos controles exactos de amplicones, orden de secuencias, cobertura/semillas, distancia p, enumeración de fondo, forward escalado y traslación; se conserva fixture. Source, seguridad, navegación y diff check satisfactorios.
- Todas las celdas notebook ejecutadas secuencialmente con Python: E 9,536743/0,009313/0,000009095; distancias (0,3), (1,4), (1,3); perfil ACT vs ACT/AGT/CCT, log-verosimilitud −1,578666 y posterior (0,409091,0,590909), sensibilidad 3/3 y 1/3. Kernel limpio remoto pendiente.
- Pandoc HTML5/MathJax preliminar en 16 páginas (8 lecciones, 4 índices de unidad y 4 complementos); ocho encabezados de nivel avanzado separados. Quarto, checks navegador 360/390/768/1280, deploy y Pages de este lote pendientes. CI no demuestra rigor científico independiente.
- Cuando se publique: 74/142 primeras ampliaciones registradas, todo M07–M12. Quedan 68 lecciones M01–M06 para primera pasada, más cierre académico, revisión visual/bibliográfica integral y complementos. No iniciar M13/M14 ni cambiar progreso.
