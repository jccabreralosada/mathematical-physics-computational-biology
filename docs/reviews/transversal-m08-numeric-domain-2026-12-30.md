# M08 — corrección de dominio y estabilidad numérica (30-12-2026)

Fase 1 en revisión; base pública 813ce6def077ac4a9aef37a72b50f4e0fec7c3ff. Auditoría directa del modelo público y de sus ejercicios, con entradas artificiales nuevas. No es aprobación académica independiente ni evaluación del estudiante.

| Recurso | Hallazgo reproducido en model.py base 9027c1a819e41ad8c38c1fefea0d86e9d98fe33c | Resolución y regresión pública |
|---|---|---|
| U01–U03, LAB01–03 | Longitudes de fragmento fraccionarias producían solapamientos fraccionarios; booleanos admitidos como códigos Phred; longitudes mínimas fraccionarias aceptadas; N50 podía terminar sin retorno válido con NaN. | Validación explícita de tipos enteros (sin booleanos), rangos y finitud para probabilidades. N50 sólo para longitudes positivas. |
| U02.L02, LAB02 | Profundidad fraccionaria/no finita aceptada; media NaN y amplitud espuria. En Poisson, NaN devolvía 1 y media 1000/umbral 1001 desbordaba por potencia/factorial. | Media de Poisson real finita ≥0, umbral entero positivo; profundidad observada y dimensiones discretas. Recurrencia de la cola desde masa inicial exp(j log(c) − c − lgamma(j+1)); si k ≤ c, complementar la cola inferior, que está alejada de uno; para cola superior, sumar directamente, y k=1 usar expm1. Casos representativos 0, c pequeño, c=1000; no prometer precisión arbitraria/extremos de máquina ni sustituir librerías científicas. |
| U04.L02, LAB04, P01 | POS fraccionario generaba TypeError durante cálculo de cursores; alineamiento de sólo inserción generaba tramo vacío. | POS de intervalo mapeado entero positivo y consumo de referencia no vacío; ValueError explícito, no redondeo. No validación completa de SAM. |

Cotejo documental público: [SAM v1.6, §1.4, campos POS y CIGAR](https://samtools.github.io/hts-specs/SAMv1.pdf), edición 12-08-2025 b5341fb, especificación de POS basado en uno y consumo de referencia; [SciPy, scipy.stats.poisson, tabla Methods/Notes](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.poisson.html) (funciones pmf, cdf y sf); [Python math](https://docs.python.org/3/library/math.html), expm1, lgamma, isfinite. Algoritmo docente original, no código copiado de bibliotecas externas.

Validación local: nueve pruebas del módulo (siete anteriores y dos nuevas, con subcasos), incluidas cuentas y estados del proyecto sin cambios, controles de dominio y masas de Poisson de referencia. CI, render y publicación pendientes. No se modifica el currículo, evaluación, IDs, horas, proyecto obligatorio ni reto optativo; otras dimensiones de M08 y Fase 1 permanecen abiertas. Los comandos de herramientas externas siguen siendo optativos y no equivalen a pruebas ejecutadas de cada herramienta.

Contraste numérico adicional local (SciPy 1.17.0 sólo como oráculo opcional, modelo sin dependencias): 129 comparaciones, error absoluto máximo 5,493×10⁻¹⁰, todas dentro de 10⁻⁸. Reproducción desde raíz del repositorio en entorno que ya tenga SciPy:

~~~python
from labs.M08.model import poisson_breadth
from scipy.stats import poisson
from math import sqrt
errors = []
for c in [0, 1e-12, 1e-6, .01, .1, 1, 5, 10, 50, 100, 1000, 10000, 100000, 1000000]:
    ks = {1, 2, 3, 10, max(1, int(c)), max(1, int(c)+1)}
    ks |= {max(1, int(c+z*sqrt(c))) for z in [-8,-4,-2,-1,0,1,2,4,8]}
    errors += [abs(poisson_breadth(c,k)-poisson.sf(k-1,c)) for k in ks]
assert len(errors)==129 and max(errors)<1e-8
print(max(errors))
~~~

No se afirma exactitud relativa de colas subnormales o de medias y umbrales arbitrariamente grandes; el control cubre el intervalo y la malla indicados.
