<!-- Copia pública de gobierno V1.0; archivos originales y catálogo privado no se publican. -->
# Arquitectura técnica — Mathematical Physics and Computational Biology
Versión 1.0 · 19-12-2026 · Especificación, no implementación.

## 1. Decisiones y restricciones

Sitio estático científico generado por Quarto CLI (gratuito, código abierto), alojado en GitHub Pages del repositorio público. Markdown/QMD + MathJax para matemáticas; CSL/BibTeX; Python y R para laboratorios; JS/Plotly local para interactividad ligera. Sin servidor de aplicaciones, cuentas de estudiante, API de pago, base de datos gestionada, telemetría propia ni dominio contratado. El chat no se incrusta como servicio de pago. Usuario usa WSL Ubuntu/Conda; local es referencia. Todo se mantiene en modo gratuito; compras o servicios de facturación requieren aprobación expresa.

| Componente | Decisión | Restricción |
|---|---|---|
| Sitio | Quarto website, español | Una fuente QMD por tema; no duplicar PDF |
| Publicación | GitHub Pages de proyecto | URL prevista https://jccabreralosada.github.io/mathematical-physics-computational-biology/ |
| CI público | GitHub Actions, runner estándar Linux | Prohibidos larger runners y servicios de pago |
| Progreso | Repositorio privado GitHub | Sin Pages, sin publicación; validación local/CI con cuota y bloqueo |
| Ejecución | Jupyter + R local, entornos fijados | Colab gratuito opcional Python, no requisito |
| Datos | Manifiestos y recursos pequeños permitidos | Externos por accesión, no PDFs privados ni controlados |
| Matemáticas | MathJax, SVG/HTML y figuras científicas | accesibilidad, LaTeX textual, no captura de ecuaciones |
| Recursos | CSS/JS local, enlaces a cursos/videos | No depender de CDN de pago ni capturar datos |
| Licencia | Inventario por recurso; propuesta CC BY 4.0 para contenido original, MIT para código propio | No aplicar a terceros; publicar licencias solo tras aceptación del usuario |

GitHub Free permite rulesets para repositorios públicos, no necesariamente para privados. La falta de protección nativa del privado se cubre con proceso y validaciones voluntarias, no se oculta ni se paga una mejora. Verificar cuenta, capacidades y reglas al iniciar. Pages tiene límite publicado de 1 GB; presupuesto interno de 750 MiB para sitio generado, alerta a 500 MiB, sin grandes datos. Cuota flexible de ancho de banda y tiempo de despliegue según documentación. GitHub Actions estándar público gratuito; en privado, la cuota incluida no debe sobrepasarse (bloqueo de gasto, no solo alerta). Si no se puede garantizar el bloqueo, validación privada exclusivamente local. No configurar pago ni ampliar cuotas.

## 2. Repositorios y separación

### 2.1 Repositorio público

```text
mathematical-physics-computational-biology/
  README.md
  LICENSE                       # código original, pendiente aceptación
  CONTENT-LICENSE.md              # contenido original, terceros excluidos
  THIRD_PARTY_NOTICES.md
  CHANGELOG.md
  docs/governance/                # copias públicas sanitizadas de normas
  _quarto.yml
  _metadata.yml
  index.qmd
  about.qmd
  curriculum.qmd                  # índice público, generado desde manifiesto
  study-guide.qmd
  bibliography.qmd
  glossary.qmd
  modules/
    M01/
      index.qmd
      module.yml
      U01/
        index.qmd
        L01.qmd
        practice.qmd
        lab.qmd
        resources.qmd
      review.qmd                  # resúmenes de unidades, formularios, glosario
      resources.qmd               # referencias y descargas del módulo
    ... M02–M20, A01–A15, B01–B05
  references/
    references.bib                # solo metadatos publicables
    citation.csl
    assets.yml                    # autor, licencia, fuente, archivo, texto alt
  labs/
    M01/U01/
      example.ipynb
      example.py
      README.md
      data.yml
    ...                           # .R, .Rmd o .qmd, notebooks cuando proceda
  environments/
    python/requirements.lock
    r/renv.lock
  assets/
    images/
    diagrams/
    plots/
    simulations/                 # JS autocontenido + pruebas
    styles/
  schemas/
  scripts/                        # lint, validación, manifest, tests
  tests/
  .github/workflows/
  .gitignore
  _freeze/                        # política de outputs pequeños curados
  _site/                          # ignorado; artefacto generado
```

En `_quarto.yml`, project type website, output-dir _site, navegación por índices y sidebar por eje/módulo/unidad, búsqueda local Quarto, idioma es, referencias y CSL por metadata. Usar rutas relativas compatibles con base /nombre-repo/. No publicar directorios por defecto: definir render/resources de forma explícita, validar manifest de salida; excluir docs internos, archivos ocultos, soluciones formales, pruebas privadas, cachés, envs y datos sin licencia. Las normas completas permanecen en la biblioteca o repositorio privado si contienen detalles internos. Las versiones públicas de normas deberán ser sanitizadas, no afectar los requisitos académicos.

### 2.2 Repositorio privado

```text
mathematical-physics-computational-biology-progress/
  README.md
  docs/governance/
  catalog/                        # metadatos privados si autorizados, no PDFs
  schemas/
  events/YYYY/MM/*.json            # append-only
  assessments/<module>/<attempt>/  # enunciados formales, rúbrica, respuesta
  evidence/<module>/<event_id>/    # manuscrito/código propio, versiones
  snapshots/progress.json          # derivación determinista de eventos
  projects/<project_id>/
  scripts/
  tests/
  .github/workflows/               # sólo si uso gratuito verificado
  CHANGELOG.md
```

No API entre repositorios ni PAT en el sitio. Chat (con acceso autorizado) lee/escribe evidencias mediante PR, nunca expone identificadores personales, datos clínicos o resultados al público. La biblioteca original queda separada, en almacenamiento privado autorizado; no duplicar volúmenes de libros en Git aunque sea privado. Nunca desarrollar con secretos ni subir .env, credenciales, datos de pacientes, dbGaP raw o notebooks con outputs sensibles. Mantener copias de seguridad locales autorizadas sin coste.

## 3. Identificadores y contratos de datos

- IDs inmutables: módulo `M01`, unidad `M01.U01`, lección `M01.U01.L01`, objetivos `M01.U01.L01.O01`, laboratorios `M01.U01.L01.LAB01`, ejercicio `...EX01`, evaluación `M01.E01`, proyectos existentes y P-AUTO-01–04. Slugs no sustituyen IDs.
- `module.yml`: id, title, axis, curriculum_version, study_hours, prerequisites[{id, gate, objective_ids}], units[{id, title, hours, lesson_ids}], required_objectives, source_ids, project_ids, status, content_version; mapa de cobertura de cada tema V3.1 con ID de lección. horas son de estudio, no autoría.
- Frontmatter lección (contrato conceptual; JSON Schema/YAML validator por crear):

```yaml
id: M01.U01.L01
title: "Título de ejemplo"
curriculum_version: "3.1"
content_version: "0.1.0"
status: draft
study_minutes: 90
levels: [fundamental, rigorous, advanced]
prerequisites: []
objectives:
  - id: M01.U01.L01.O01
    level: fundamental
    critical: true
    description: "..."
sources: []
assets: []
labs: []
disease_gates: []          # G-FIS/G-INM/G-PAT/G-DAT/G-MOD cuando aplica
review:
  academic: pending
  technical: pending
  accessibility: pending
```
Ejemplo de estructura; no es lección real ni permite publicar con campos vacíos cuando obligatorios. Metadata de diseño: planned, draft, in_review, validated, published; nunca confundir con estado del estudiante.

- Manifiesto de datos: id, accession, URL, versión/fecha, licencia y acceso, checksum si archivo fijo, procedencia, tipo/escala/unidad experimental, tamaño, recurso de descarga, uso esperado y alternativa sintética etiquetada.
- Manifiesto de activos: asset_id, path, source/citation_key, license, attribution, modifications, alt, verified_at, reviewer/evidence, synthetic flag, source_url cuando aplicable.
- Eventos privados: id UUID, schema_version, timestamp ISO8601 con offset, curriculum_version, module/unit/lesson/objective IDs, event_type, attempt_id, evidence_refs, rubric y status derivado. Contrato exacto en assessment_protocol.md. Los schemas se implementarán antes de registrar progreso real.

## 4. Experiencia académica y accesibilidad

Inicio: propósito, mapa curricular, ruta integrada, búsqueda y navegación. Índice de cada módulo: objetivos, prerequisitos y puertas, horas, unidades, proyectos, resúmenes, glosario, formulario, referencias y archivos. Cada lección tiene enlaces anterior/siguiente, TOC, breadcrumbs, notas de notación, niveles; los tres niveles se pueden leer completos y no se esconde el avanzado en recursos externos. Diseño responsive, jerarquía consistente, lenguaje español, contraste, teclado, etiquetas y textos alternativos, tablas adaptables, matemáticas accesibles, modo claro/oscuro cuando resulte útil. Referencia WCAG; pruebas desktop/mobile, lector/teclado representativas. No barra de progreso personal pública: seguimiento privado; un check local opcional nunca equivale a dominio oficial.

## 5. Laboratorios, cómputo y simulación

Quarto renderiza explicaciones, celdas, gráficos y tablas ya calculados; el sitio es estático. No ejecuta Python/R en servidor al visitarlo. Descargar .ipynb/.py/.R, manifiesto, instrucciones, dependencias y archivos pequeños autorizados. Jupyter local en WSL como referencia; R/renv y Bioconductor local; Colab gratuito sólo para notebooks compatibles con dependencias y datos públicos, enlazando versión/commit del repo cuando se pueda. Si Colab no abre, permanece descarga local. No se requiere Colab Pro ni GPU; separar CPU/pequeño fixture de extensión intensiva. Nunca subir información privada o controlada. Explicar instalación, comandos, semilla, versiones, tiempos/memoria medidos, resultados esperados y pruebas, unidad de medida y límites. Verificar tanto entorno fijado como modo limpio.

Simuladores ligeros JS en navegador: algoritmo explícito, parámetros, reset, semilla, valores extremos, unidades, errores y validación contra solución analítica o baseline. Para cálculo pesado, usar notebook descargable y resultados reproducibles del sitio; no fingir simulación con imágenes decorativas. Figuras vectoriales cuando sean diagramas científicos; gráficos generados con código reproducible; imágenes de terceros sólo licencia compatible. Notebooks no se renderizan con datos controlados; outputs curados sin información sensible.

## 6. Build, calidad y entrega

En local (al implementar): instalación Quarto CLI y entorno fijado; `quarto check`, `quarto preview`, `quarto render`. Configurar versiones pinneadas tras comprobar compatibilidad. CI ejecutará `content-quality` (estructura, cobertura, prerequisitos, cita, licencias, identidad), `lab-tests` (fixtures y pruebas CPU acotadas), `site-build` (render limpio o freeze verificado) y `public-safety` (manifest, archivos prohibidos, secretos, respuestas formales). Son nombres propuestos hasta implementar. Visual review de páginas representativas/afectadas con evidencia; auditoría completa antes de release. Verificar enlaces internos, anclas y activos; externos offline/reintentos y revisión periódica sin bloquear por caída transitoria sin triage.

Se pueden congelar outputs computacionales revisados para optimizar build; freeze no sustituye ejecución del laboratorio en su entorno, hash de entrada/código, versión, fecha y resultado. Reejecutar labs cambiados, ejemplo pequeño determinista y comprobaciones científicas. Prohibido dar tests verdes omitidos como ejecutados. CI falla si resultado esperado no coincide, referencia no resuelve, ID duplicado, objetivo crítico sin evidencia o archivo privado en build. Workflow Pages: PR build sin deploy; merge a main ejecuta deploy único de artefacto aprobado, permisos mínimos, concurrency, sin secrets en fork ni `pull_request_target` ejecutando código no confiable. Verificar URL real, hash/commit, navegación, ausencia de material privado; si fallo, revertir por PR o arreglar con rollback registrado. No automatizar despliegue prematuro como curso completo.

## 7. Costo cero y capacidad

Configurar presupuesto de gasto $0/bloqueo si disponible, no sólo alertas. Verificar en cuenta GitHub antes de habilitar CI privado; usar local si no se confirma. No LFS facturable, servicios cloud, API OpenAI, Copilot pago, Colab pago ni runners grandes. Usar archivos pequeños, compresión de imágenes, SVG, evitar duplicación HTML/recursos, limitar retención artefactos y caché. Objetivos de capacidad internos: aviso 500 MiB, bloquear >750 MiB de _site; medir repo y build, reservar margen respecto al límite 1 GB; si supera, reducir outputs redundantes, enlazar datos autorizados, dividir materias sin ocultar contenidos; no comprar infraestructura. Cuotas pueden cambiar: comprobar docs en implementación y cada revisión de capacidad. No afirmar cero costo ejecutado hasta verificar billing y configuración; electricidad/conexión/hardware propios no son nuevas suscripciones del programa. Dependencia disponible de ChatGPT según sus límites de uso.

## 8. Fuentes técnicas (consulta 19-12-2026)
- Quarto licencia y FAQ: https://quarto.org/license.html ; https://quarto.org/docs/faq/index.html
- Quarto Pages: https://quarto.org/docs/publishing/github-pages.html
- Pages límites: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
- GitHub rulesets: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
- Facturación: https://docs.github.com/en/billing/concepts/product-billing/github-actions ; https://docs.github.com/en/billing/how-tos/set-up-budgets
- Colab: https://research.google.com/colaboratory/faq.html
- Versiones concretas de Quarto, motores, Actions, paquetes y plantillas se verificarán al implementar, no se fijan arbitrariamente en un diseño aún no ejecutado.

## 9. Navegación y diseño adaptable (20-12-2026)

Quarto mantiene una barra lateral jerárquica global, plegable, con búsqueda, rama activa y ruta de ubicación. En escritorio se muestra junto al texto; en pantallas estrechas se accede desde el control de menú de Quarto. Orden académico: bloque, módulo, unidad, lecciones, laboratorio/proyecto, repaso y recursos. Los 39 módulos planificados no tienen páginas ficticias; el programa completo permite consultarlos. El generador `scripts/navigation.py` deriva los enlaces de los manifiestos, comprueba la existencia de contenidos reales y crea enlaces anterior/siguiente e índice al final de cada página de estudio. La última página disponible vuelve al programa; una transición posterior se incorpora cuando exista contenido. No confundir navegación con progreso ni autorización.

Todas las ecuaciones de bloque, tablas, código y figuras deben ajustarse al ancho de lectura. En pantalla estrecha, una expresión extensa se dividirá en líneas matemáticamente válidas o tendrá desplazamiento horizontal local; no se reducirá el tamaño de todo el documento ni se ocultarán símbolos. Verificar dimensiones intrínsecas de MathJax y elementos de cuadrícula, textos alternativos, foco, controles táctiles y ramas del menú. Comprobar 360, 390, 768 y 1280 px como anchos representativos; registrar la prueba real de navegador y lo no comprobado. Verificar también que la bibliografía se renderice una única vez y que la navegación quede después de las referencias.

**Barra superior compacta:** utilizar el control de menú y búsqueda de Quarto y desactivar las migas de pan nativas redundantes (`bread-crumbs: false`). Conservar la ruta enlazada `study-location` debajo del título. En teléfonos, validar tipografía de lectura de al menos 16 px, ancho de contenido sin desbordamiento global y controles táctiles visibles; no impedir el zoom del navegador. En el resto de dispositivos conservar la navegación lateral y el índice contextual donde corresponda.
