<!-- Copia pública de gobierno V1.0; archivos originales y catálogo privado no se publican. -->
# Flujo de desarrollo, Pull Requests y despliegue
Mathematical Physics and Computational Biology · V1.0 · 19-12-2026
Aplicable a repos público y privado previstos. Especificación, no reglas ya configuradas.

## 1. Autorización y responsabilidades
El usuario aprueba el alcance por chat del proyecto. Puede autorizar una fase, módulo, lote de PR o tarea con objetivos; una vez aprobado, el asistente puede desarrollar, verificar, abrir PR y fusionarlo dentro de alcance sin aprobación manual adicional en GitHub. No se requieren clics repetidos del usuario salvo bloqueo de permisos/configuración o decisión reservada. Documentar fecha y resumen de la autorización (no copiar mensajes personales/privados a PR público). No interpretar la aprobación general como autorización a cambiar currículo, visibilidad, licencias, costo, datos de progreso, reglas de protección o material protegido. Si el alcance cambia, pedir aprobación. No eliminar repo, historial, contenido aprobado, ramas protegidas ni recursos externos por conveniencia. Las reglas del English Learning Program quedan intactas.

GitHub no permite que el autor apruebe formalmente su propio PR. No simular revisión de otra persona ni usar credenciales ajenas. Usar PR obligatorio + 0 revisiones manuales obligatorias + checks requeridos en público. El asistente documenta su revisión técnica/académica, sin atribuirla a un revisor independiente. Si hay una revisión externa bloqueante o checks fallidos, detener y resolver sin bypass. Permisos deben confirmarse al configurar; no se prometen acciones que un conector no pueda realizar.

## 2. Inicialización (fase posterior)
1. Comprobar nombres disponibles y titularidad; crear repo público/privado con autorización, visibilidad correcta y sin contenido sensible. Inicializar main una vez, README y estructura.
2. Confirmar nivel GitHub Free, facturación y capacidades. Establecer presupuesto 0 con bloqueo de uso adicional si disponible; NO runner grande, API de pago, LFS facturable, Pages privado ni servicios. Si no se puede confirmar bloqueo, desactivar CI privado y validar localmente. No cambiar billing global que afecte otros proyectos sin aprobación específica.
3. Implementar workflows iniciales y ejecutar PR de prueba; confirmar checks con resultados reales. Configurar reglas después de que nombres de checks existan; verificar que un PR no puede fusionarse con checks fallidos. Publicar piloto técnico con aviso de desarrollo, no curso listo.
4. Registrar configuración real y diferencias en PR/ADR. Documentar procedimientos alternativos si permisos o plan no permiten una regla.

| Control | Público en Free (objetivo) | Privado en Free |
|---|---|---|
| PR previo a merge | Ruleset main | Obligatorio por procedimiento; enforcement nativo sólo si disponible |
| Aprobaciones humanas requeridas | 0 | 0; autorización chat |
| Checks obligatorios | content-quality, lab-tests, site-build, public-safety (nombres propuestos hasta prueba) | progress-schema-validation, snapshot-rebuild, privacy; local si sin CI gratuito |
| Direct push a main, force push, borrado | Bloquear por reglas, excepto inicialización autorizada; comprobar | Prohibición procedimental y validación, no afirmar bloqueo técnico si no existe |
| Métodos de merge | Squash; desactivar otros si posible | Squash y verificación de historial |
| Bypass | Ninguno en operación normal | No evitar controles de procedimiento |
| Deploy | Actions en merge main, alcance Pages | Desactivado |

Rulesets GitHub Free públicos; privados suelen requerir Pro/Team/Enterprise. No pagar para activar. El procedimiento privado no es protección de servidor; si la cuenta cambia, reevaluar. Documentar la restricción, verificar permisos y resultado, pedir intervención sólo si imprescindible. No exigir workflows costosos sin confirmar cuota.

## 3. Convenciones de ramas y commits
Ramas desde main actualizado: `infra/bootstrap`, `docs/governance-v1`, `content/M01-U01`, `fix/A04-U02-ito-example`, `research/B05-P-AUTO-01`, `progress/session-YYYYMMDD-01`. Un cambio coherente por PR; separar infraestructura/currículo/progreso/edición cuando posible. Commits cortos y descriptivos con prefijo docs/content/fix/test/infra/progress. IDs estables. No mezclar documentos de progreso con contenido público; no renombrar IDs sin migración autorizada. No rewrite de historial de main; no eliminar ramas no propias. Borrar sólo rama de trabajo fusionada si permitido y sin trabajo ajeno.

## 4. Ciclo de PR
1. Leer reglas, docs, últimos commits, estado del sitio y alcance aprobado; identificar riesgos, versiones y dependencia. No sobrescribir cambios del usuario.
2. Diseñar objetivos, fuentes/localizadores, pruebas, outputs, archivos afectados. Crear rama.
3. Implementar contenido y código, pruebas locales, render y revisión visual de páginas afectadas. Documentar resultados reales (no declarar checks no ejecutados); verificaciones científicas según estándar, derechos y privacidad. Si herramienta/fuente falta, marcar bloqueo y no publicar incompleto como validado.
4. Abrir PR con contexto, cambio, criterios de aceptación, referencias y verificación; no incluir texto privado, soluciones formales o rutas locales en público. Marcar draft si falta revisión.
5. Esperar checks reales, revisar diff completo, dependencias, resultados, screenshots si proceden y licencias. Si falla, corregir en misma rama y volver a realizar pruebas afectadas. No saltar, deshabilitar, renombrar check para aprobar. Asegurar head SHA comprobado y base actual; si conflicto o cambió base, actualizar rama y revalidar.
6. Cuando el alcance esté autorizado, PR no draft, checks requeridos concluyentes y revisión documentada: squash merge con mensaje significativo. Verificar SHA final y estado merged. No emitir aprobación formal propia. Si bloqueado, informar, no bypass.
7. Post-merge: verificar build/deploy, URL, versión, contenido, navegación, datos/soluciones no expuestos. Registrar enlace a PR, commit, estado de checks, URL y pendientes. No declarar publicación si sólo merge. Private: verificar snapshot derivado y datos de progreso sin exponerlos.
8. Cerrar tarea, changelog y actualización del roadmap. Si error posterior, abrir PR correctivo/revert de commit con explicación y revalidar, mantener historial. No borrar historial a menos que un incidente de secreto requiera remediación especial autorizada; revocar credenciales si expuestas y notificar.

## 5. Plantilla de PR (copiar al implementar)
```markdown
## Alcance autorizado
Fecha y resumen de autorización de chat; ID de tarea, módulo/unidad o fase.
## Objetivo y cambios
- Objetivo(s), archivos, cambios visibles, IDs, currículo y versión.
- Exclusiones, dependencias, cambios de configuración y límites.
## Sustento académico
- Fuentes/ediciones/localizadores revisados y licencias (sin rutas privadas).
- Matriz tema→objetivo→lección; demostraciones y evidencia; limitaciones.
## Validación
| Control | Resultado real | Evidencia/commit |
|---|---|---|
| Revisión académica | pendiente/satisfactoria/fallo/N-A justificado | ... |
| CI contenido | ... | ... |
| Tests laboratorio | ... | ... |
| Render/enlaces | ... | ... |
| Visual/accesibilidad | ... | ... |
| Privacidad/licencias/costo | ... | ... |
## Riesgos y decisiones
Errores conocidos, datos controlados, alternativas, impacto de costo (0), estimación/validación.
## Criterios para fusionar
Alcance, revisión y checks satisfactorios; pendiente explícito bloquea.
## Post-merge
SHA, estado despliegue, URL verificada, changelog, siguiente paso.
```

## 6. Checks y calidad (a construir, no ejecutados)
- content-quality: esquema de manifest y QMD, IDs y referencias, horas y cobertura por temas, anclas/prerrequisitos sin ciclos a nivel de objetivo/puerta, rubros y niveles, citas con localizadores, metadata de imagen, licencia, texto alternativo, ninguna unidad sin ficha; no exigir todas completas en PR inicial (reportar count), pero bloqueo release final hasta 40/40. Distinción entre planned y validated.
- lab-tests: smoke fixtures CPU gratuitos, resultados analíticos/baseline y tolerancias, versiones, semillas; pruebas ampliadas sólo de los afectados, pruebas reproducibles registradas; freeze auditable; nunca enviar datos controlados.
- site-build: Quarto render, enlaces internos, assets y tamaño, mobile/desktop inspección, salida validada. PR sin deploy; main deploy después de controles.
- public-safety: allowlist de rutas, detección secretos, pdfs privados, datos clínicos, PII, outputs y bancos de evaluación formal; licencias, datos y archivos grandes. No subir logs sensibles.
- progress-schema-validation: eventos únicos y append-only, ID, timestamps, criterios y puntos; snapshot-rebuild determinista y comparación, cambios válidos permitidos; pruebas que impiden registros no autorizados, no bloqueo indiscriminado de toda modificación snapshot. Privacy: ningún registro se despliega.
- Ejecución local documentada si no existe CI privado gratis; no presentarla como check remoto. Si CI público falla por cuota/servicio, reintentar seguro sin pago o esperar, no fusionar hasta cumplir.

## 7. Publicación y entrega
Versión de contenido por módulo y release (propuesta semver; sitio inicial 0.x en desarrollo, 1.0 al aprobar totalidad). Diferenciar versión curricular 3.1 de gobierno 1.0 y versión de sitio. Registro de cambios por PR; etiqueta de preview o in-development, no declarar preparado para iniciar curso con módulos incompletos. Deploy automático gratuito de main después de checks; sin servidor, sin acceso privado. Página de estado con módulos reales y versión; no exponer borradores de evaluaciones formales. En aceptación global 40/40, todos requisitos editoriales, render y QA, navegación y recursos, evidencia de validación, licencias, costo, dependencias y evaluación. Solicitar aprobación final para iniciar aprendizaje.

## 8. Referencias operativas
- Reglas de PR, autor no puede autoaprobar: https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request
- Rulesets: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
- Costos y presupuestos: https://docs.github.com/en/billing/concepts/product-billing/github-actions ; https://docs.github.com/en/billing/how-tos/set-up-budgets
- Quarto deploy: https://quarto.org/docs/publishing/github-pages.html
Verificar documentación y capacidades de cuenta en fecha de implementación. Ningún PR, runner, presupuesto o repo ha sido creado por este documento.

## Control de navegación y ayudas gráficas (20-12-2026)
Al incorporar o cambiar módulos ejecutar `python scripts/navigation.py` y verificar `python scripts/navigation.py --check`. Revisar la secuencia a través de unidades, laboratorio, repaso y recursos; los enlaces deben apuntar al contenido existente. Probar encabezados, referencias, navegación y enlaces en HTML renderizado. Revisar diseño en teléfono, tableta y escritorio (anchos representativos 360/390/768/1280 px), incluyendo ecuaciones largas, tablas, imágenes, foco de controles y menú jerárquico. Verificar pertinencia, precisión, procedencia y texto alternativo de gráficos según el estándar académico. Registrar limitaciones de pruebas y no dar por realizada una revisión visual no ejecutada.
