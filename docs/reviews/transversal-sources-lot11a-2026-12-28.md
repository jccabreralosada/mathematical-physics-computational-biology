# Cotejo bibliográfico focalizado — lote 11a (28-12-2026)

Base: main `7594d56a393bab590edbde0e8e2edfdef72d460b`, PR #73, [workflow 52365120942](https://github.com/jccabreralosada/mathematical-physics-computational-biology/actions/runs/52365120942) satisfactorio, incluido deploy; Pages HTTP 200 con nuevas precisiones en M09.U05.L02 y M12.U03.L02. No había PR abierto.

## Acceso y alcance

Se recuperó acceso efectivo a tres referencias privadas de biología y bioinformática. Se inspeccionaron portadas, edición e índices de los tres libros. En este lote se cotejaron fragmentos específicos de páginas del texto de **Klug, Cummings y Spencer, Conceptos de genética, 8.ª edición (2006), Pearson Educación, ISBN 978-84-2055-014-5**, comparando con las secciones fundamentales de ocho lecciones ya revisadas. Se añadieron citas locales con páginas impresas; no se cambia la exposición ni se incorporan materiales del libro. Los localizadores PDF se contrastaron con las páginas impresas. No se afirma lectura completa de los capítulos ni validación de las aplicaciones cuantitativas, que son desarrollos del curso y tienen evidencias propias.

| ID | Página impresa / capítulo | Afirmaciones cotejadas y decisión |
|---|---|---|
| M02.U04.L01 | 25–26, cap. 2 | Interfase y separación de cromosomas en división nuclear, seguida de citocinesis; consistente con descripción y conteo de cromosomas/ADN. Ciclinas y modelo de crecimiento no cotejados con estas páginas. |
| M02.U04.L02 | 30–31, cap. 2 | Meiosis I separa homólogos, reduce dotación; sinapsis y recombinación aumentan diversidad. El conteo de juegos y ejemplos probabilísticos del curso son propios; conservar. |
| M03.U01.L01 | 269–271 y 277, cap. 10 | Transformación, evidencia de ADN de Avery y colaboradores; componentes químicos del nucleótido, bases y distinción ADN/ARN. No atribuir al manual la derivación de equilibrio con concentración finita. |
| M03.U01.L02 | 337, cap. 12 | Histonas H2A/H2B/H3/H4 en nucleosoma, evidencia de protección de 147 pares de bases en digestión. No interpretar como fibra regular universal ni usar esquemas históricos como evidencia de organización única. |
| M03.U02.L01 | 307, 311–312, cap. 11 | Mecanismo semiconservativo; dirección 5′→3′, cebador y actividad correctora 3′→5′ descrita para polimerasas con esa función. No extrapolar polimerasa bacteriana a todos los complejos eucariotas. |
| M03.U02.L02 | 437, cap. 15 | Distinción BER/NER; eliminación y restitución a partir de hebra intacta. Los modelos de fracción alélica y número de copias no proceden de ese fragmento. |
| M03.U03.L01 | 365, 371, cap. 13 | Incorporación de NTP, liberación de pirofosfato y procesamiento por eliminación intrones/unión de exones. No deducir que todos los exones sean codificantes ni que todos los ARN tengan cola poli(A). |
| M03.U03.L02 | 385–386, 389–390, cap. 14 | ARNt, anticodón, elongación y translocación ribosomal. La descripción bacteriana del libro no valida inicio eucariota; no trasladar su terminología a esa fase. |

## Pendientes

El índice de evidencias de 142 lecciones, la revisión de 126 páginas complementarias y los tres lotes de 180 figuras permanecen publicados; todavía no se declara el cierre bibliográfico global. Continuar con el resto de secciones pertinentes de Klug, los capítulos de Xiong y Vega Castro/Reyes Montaño, y recuperar los materiales estadísticos de UV/UGR y otros del plan para los módulos correspondientes. Distinguir cotejo focalizado, consulta pública previa, índices y fuentes pendientes. No publicar archivos, rutas, hashes, datos privados ni reproducciones. El plan y catálogo no constituyen lectura de contenido. M13/M14, currículo, evaluación, horas, progreso y licencias intactos. No modificar el tracker global hasta consolidación.

Validación local: 147 pruebas (145 satisfactorias, dos omitidas); validadores fuente, seguridad y navegación, diff sin espacios erróneos; ocho conversiones Pandoc HTML5/MathJax/citeproc sin referencias no resueltas. Quarto y las cuatro anchuras quedan pendientes de CI; no equiparar conversión local a render del sitio.
