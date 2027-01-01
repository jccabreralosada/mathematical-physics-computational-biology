# M02 – Laboratorio reproducible
Python 3, biblioteca estándar, sin datos clínicos, costes ni credenciales. Descarga el notebook y ábrelo en Jupyter o importa el archivo en Colab gratuito; el notebook incorpora el modelo completo. Alternativamente ejecuta `model.py` importando sus funciones. Las salidas guardadas corresponden a ejemplos sintéticos. No es una evaluación formal.

U01: spherical maximum influx versus volumetric demand; synthetic 4×4 segmentation with known binary reference, area and IoU, including undefined IoU for empty union. No external image or biological measurement.

U02: conservative finite-cell diffusion with reflecting boundaries, osmotic active-volume correction, parallel RC and Euler versus exact relaxation. Synthetic values, not clinical measurements.

U03: conservative endosomal first-exit cohort, exact binding kinetics for a pulse and washout, and finite-total equilibrium checked against mass action. All values synthetic.

U04: inverse age distribution of a balanced deterministic cell cycle; complete tetrad counts and grouped-versus-independent uncertainty, with seeded simulation. Synthetic examples only.

U05: discrete stem-daughter fate variance, clone extinction recursion and seeded simulation; integrated viable-cell exposure, event counts and ideal detection-window ratio. Synthetic models; not calibrated to tissues or patients.

Numéricamente, los controles focalizados U01–U02 incluyen datos artificiales extremos: rechazo de NaN y resultados no representables, cocientes calculados sin desbordamiento intermedio y relajación con escalas muy pequeñas o grandes. No se interpretan como valores fisiológicos. Los controles U03/U05 incluyen ocupación con sumas o productos intermedios fuera de rango, balances de cohorte, cambios pequeños de señal y exposición acumulada estable. Se preservan condiciones iniciales y se rechazan resultados que desbordan. El resto de dominios se audita por separado.
