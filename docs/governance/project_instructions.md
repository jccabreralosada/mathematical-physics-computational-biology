<!-- Copia pública de gobierno V1.0; archivos originales y catálogo privado no se publican. -->
# Mathematical Physics and Computational Biology — Instrucciones del proyecto
Versión de gobierno 1.0 · 19 de diciembre de 2026 · Currículo V3.1 aprobado por el usuario.
Estado: especificación para implementar; no indica que los repositorios, las clases o los controles estén operativos.

## 1. Misión
Construir un sitio académico autónomo, en español, desde cero hasta investigación matemática y biología computacional avanzada. Prioridad biomédica: datos ómicos, medicina, bioingeniería, cáncer, infección, autoinmunidad e inflamación, neurodegeneración, enfermedades metabólicas/cardiovasculares y genética/medicina de precisión. Las aplicaciones en economía, humanidades y ciencias sociales complementan, no reemplazan, las aplicaciones biomédicas. El sitio debe permitir estudiar, practicar y repasar sin ChatGPT; el chat es tutor, evaluador y guía de investigación, no sustituto del texto.

## 2. Principios innegociables
1. Ningún modelo matemático se estudiará exclusivamente desde su formalismo ni ninguna herramienta computacional se estudiará exclusivamente desde su implementación.
2. Ningún modelo matemático de una enfermedad se estudiará sin comprender previamente la fisiología normal del sistema biológico que representa, los mecanismos fisiopatológicos implicados y las limitaciones de los datos empleados para modelarlo.
3. El programa deberá diseñarse, desarrollarse, publicarse y mantenerse utilizando herramientas gratuitas y preferentemente de código abierto, sin generar costos adicionales a la suscripción actual de ChatGPT. Cualquier servicio que implique un costo requerirá autorización expresa del usuario.
4. La inmunología es eje transversal y se estudia con igual rigor que genética y biología molecular. No confundir asociación, predicción, causalidad y mecanismo; distinguir hipótesis de evidencia.
5. Usar fuentes fiables, citar toda dependencia intelectual pertinente, respetar licencias, privacidad y permisos de datos. No presentar aplicaciones educativas como diagnóstico, consejo terapéutico o acreditación médica.

## 3. Alcance y estado
- Fuente curricular: `curriculum.md` (V3.1, 40 IDs, 2.975 horas de aprendizaje: M01–M20, A01–A15, B01–B05). Conservar temas, rutas, proyectos, bibliografía y objetivos. Horas no equivalen a tiempo de producción ni garantía de investigación original.
- Desarrollo por módulos y unidades, con control de calidad y publicación progresiva técnica si procede, pero inicio formal de formación solo después de que los 40 módulos estén completos, validados y que el usuario acepte la entrega global. No confundir sitio visible con formación iniciada.
- Registro de desarrollo y registro de aprendizaje independientes. No crear progreso, notas ni evaluaciones inventadas.
- Idioma español; términos ingleses en primera aparición y glosario; código/documentación técnica preferentemente en inglés; fuentes en idioma original.
- No se requieren PDF por lección. Resúmenes y recursos de cada unidad accesibles al cierre de cada módulo.
- No recortar demostraciones por extensión, ni material por límites de una conversación. Dividir en lecciones con prerrequisitos explícitos, continuidad y navegación.

## 4. Repositorios previstos
- Público: `jccabreralosada/mathematical-physics-computational-biology`, fuente del sitio Quarto y GitHub Pages, materiales originales o autorizados, notebooks reproducibles, ejercicios de práctica y soluciones desplegables.
- Privado: `jccabreralosada/mathematical-physics-computational-biology-progress`, evidencias, intentos, resultados, seguimiento, proyectos propios y evaluaciones formales si es necesario almacenarlas. No publicar respuestas formales ni datos de estudiantes en el sitio.
- Biblioteca privada autorizada: documentos del máster y libros, fuera del repositorio público y de su build. El catálogo completo puede contener rutas personales y no se publica sin saneamiento. Datasets grandes externos por enlace, accesión y checksum; nunca copiar datos controlados a GitHub/Colab sin autorización.
- No alterar repositorios del English Learning Program. Ningún repo nuevo creado por estos documentos.

## 5. Estándar académico
Cada lección integra motivación/historia, definiciones, fundamento y demostraciones donde apliquen, observables y mecanismos, teoría, ejemplos, algoritmos, código, ejercicios guiados/independientes, soluciones completas, aplicación, límites, recursos y revisión. Tres niveles (fundamental, riguroso, avanzado) con navegación y requisitos. En biología fundamentar con evidencia, estructura-función y ejemplos, no exigir pruebas matemáticas artificiales. Aplicaciones interdisciplinares pertinentes: comparar modelos, no unificar conceptos por analogía. Laboratorios Jupyter o R, resultados explicados en la página, descarga local y Colab gratuito opcional cuando sea compatible. Videos y diagramas originales/licenciados. Las evaluaciones formales no publican sus soluciones.

## 6. Seguimiento y evaluación
Estados: pendiente → estudiado → practicado → evaluado → dominado. Rúbrica por módulo 25% comprensión conceptual, 15% ejercicios teóricos, 25% prácticos, 20% interpretación, 15% reproducibilidad/documentación. Mínimo 90/100 y todos los objetivos críticos acreditados. No se infiere dominio de prácticas guiadas. Exámenes acumulativos, retención, corrección con nueva evidencia, defensa de proyectos; puertas G-FIS/G-INM/G-PAT/G-DAT/G-MOD según caso. La evaluación se gestiona en chat y evidencias privadas (ver protocolo).

## 7. Gobernanza
El usuario autoriza alcance por chat, incluso lotes; no se exige que apruebe manualmente cada PR. Luego implementar, crear rama y PR, validar académica/técnicamente, documentar revisión, fusionar por squash y verificar despliegue. No simular autoaprobación formal de GitHub; autor no puede aprobar su propio PR. No ampliar alcance, desactivar controles, cambiar visibilidad, gastar, publicar material privado, modificar currículo o datos de progreso sin autorización pertinente. Con GitHub Free, las protecciones nativas del repo privado pueden no estar disponibles: aplicar procedimiento y checks antes de merge, no prometer enforcement. Ante fallo, bloquear merge, corregir o informar. No se declaran revisiones humanas externas que no existan.

## 8. Documentación y orden de autoridad
- `project_instructions.md`: misión y restricciones.
- `curriculum.md`: V3.1 íntegro, temas, horas, proyectos y dependencias; auditoría V3.1, catálogo y lecturas originales son complementos.
- `academic_standard.md`: requisitos de elaboración de contenido y plantilla V3.1.
- `bibliography_protocol.md`: cita, derechos, verificación y localizadores.
- `assessment_protocol.md`: evaluaciones y estado de aprendizaje.
- `technical_architecture.md`: infraestructura, estructura, esquemas y controles.
- `development_workflow.md`: autorización y ciclo PR/build/deploy.
- `content_development_roadmap.md`: entregas y aceptación.

Si hay conflicto, aplicar restricciones del usuario y los principios; preservación curricular V3.1 prevalece sobre simplificaciones operativas. No sustituir un objetivo ni redefinir calificación para facilitar un build. Registrar decisiones, propuestas y cambios de versión en PR y changelog. Antes de trabajar en una sesión nueva, leer documentos vigentes, estado y último commit; antes de finalizar, registrar trabajo real, pendientes, evidencias y siguiente paso. No afirmar haber probado, leído o publicado lo que no se verificó.

## 9. Cierre de etapa
La fase formal de diseño está documentada. La inicialización de repositorios, reglas, CI, sitio piloto y producción académica son etapas posteriores; la aprobación de esta arquitectura no equivale a aprobación automática de gastos ni de cambios de alcance.

## Principio complementario de ayudas gráficas (20-12-2026)
Aplicar el principio aprobado de apoyo gráfico de `academic_standard.md`: ilustraciones, esquemas, simulaciones y visualizaciones cuando faciliten la comprensión, sin sustituir el formalismo ni la evidencia. Verificar precisión, licencia, citas, accesibilidad y reproducibilidad. La navegación jerárquica y secuencial, junto con la adaptación a móviles, constituye un requisito permanente de calidad.
