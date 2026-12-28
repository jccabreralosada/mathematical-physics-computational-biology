# Auditoría de páginas raíz — lote 9c (28-12-2026)

Base publicada: PR #66, squash 022e1c8f63d7b024b1f0c50a9f2e31582f594f68, [workflow main 52229113028](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52229113028), siete jobs satisfactorios incluido deploy. Pages HTTP 200: encabezados de retos nuevos de M10/M11 y descarga discovery_omics.py verificados. Se registró publicación en issue #39; sin PR abierto y main actualizado. Los retos A/B/posteriores siguen diferidos.

## Revisión de las siete páginas generales

| Página | Hallazgo, intervención y evidencia |
|---|---|
| Inicio | Conserva los 12 enlaces y 142 lecciones en revisión, diferencia aprobación académica de disponibilidad; enlace de consulta al glosario. |
| About | Conserva los tres principios; explicita alcance curricular y estado, contexto sintético, distinción entre asociación y evidencia causal, privacidad y actividades optativas. Cotejo con project_instructions, academic_standard, development_workflow. |
| Curriculum | Texto “0 módulos publicados” era ambiguo: 12 disponibles técnicamente en revisión, 28 planificados, ninguno validado para inicio formal. No modifica ninguna fila, hora o estado del manifest. |
| Study guide | Lista previa sólo hasta M06. Ahora rutas índice/laboratorio/repaso de M01–M12, pasos de lectura, prerrequisitos, reproducibilidad y puertas, condiciones de evaluación vigentes, separación entre práctica formativa y formal y privacidad. Cotejo con assessment_protocol, curriculum y academic_standard. |
| Bibliography | Conserva 12 enlaces, aclara referencia identificada vs capítulo cotejado, edición/localizador, acceso, derechos y fuentes privadas pendientes de recotejo. Cotejo con bibliography_protocol; no sustituye auditoría de fuentes científicas. |
| Glossary | Antes sin entradas: 26 entradas/pares conceptuales bilingües, enlazadas a sus fundamentos en lecciones M01–M12 y ejemplos complementarios. Revisa distinciones actividad vs velocidad, homología vs similitud, unidad experimental vs unidad técnica, FDR vs probabilidad individual, profundidad vs amplitud, TPM vs conteo, pLDDT vs función y contexto ex vivo/in vitro/in vivo (M06.U02.L01). Síntesis original de fundamentos ya desarrollados, no nuevas afirmaciones de lectura de bibliotecas privadas ni acreditación académica. |
| Template preview | En HTML publicado previo se observó fórmula de identidad como texto con exponentes mal agrupados, y las dos igualdades de solución como texto con paréntesis; sólo una de cuatro ecuaciones tenía clase matemática. Se cambiaron delimitadores a sintaxis Pandoc/Quarto. Conversión local Pandoc HTML5/MathJax produce cuatro spans (dos display y dos inline). Respeta contenido, no convierte la muestra en lección. |

## Cobertura técnica

En el log site-build 161512787778 del main anterior se recontaron 1044 resultados positivos: 261 páginas de módulo distintas a cada ancho (360, 390, 768 y 1280). No incluía páginas raíz. Se amplió check_viewports.mjs para exigir además las siete páginas generales y cuatro ecuaciones authored en la plantilla. No se rebajan checks de módulo; las páginas raíz no tienen nav de estudio ni jerarquía módulo/lección, pero mantienen barra lateral, controles, MathJax, contención y contraste. Cobertura esperada: 268 × 4 = 1072 verificaciones, pendiente del workflow del nuevo head.

Las siete páginas anteriores se recuperaron por HTTP 200 y se inspeccionó HTML de plantilla, no se declara revisión visual manual del sitio completo. Chromium local no pudo iniciar porque el ejecutable real no está instalado; Quarto local tampoco disponible. Pandoc convirtió las siete páginas, cuatro fórmulas confirmadas. Node syntax check, rutas QMD existentes, source/safety, navegación y diff check satisfactorios. 147 tests: 145 satisfactorios, 2 omitidos por dependencias; pruebas de rutas raíz y estructura de delimitadores añadidas. Render completo, navegador del CI, publicación y verificación post-merge pendientes.

No se considera cierre académico global: auditoría complementaria de índices, repaso, recursos y laboratorios por módulo, cotejo de bibliografía privada/fiable, revisión visual y evaluación global continúan pendientes. Se conservan V3.1, IDs, objetivos, horas, puertas, proyectos, evaluación, licencias y progreso. M13/M14 no iniciados.
