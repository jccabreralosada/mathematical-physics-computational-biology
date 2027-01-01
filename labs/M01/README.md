# Laboratorio M01 — balances y modelos elementales
Datos sintéticos, no pacientes. Python 3.11+; model.py depende sólo de biblioteca estándar. Descargar carpeta o notebook autocontenido. Para ejecutar notebook con Jupyter local, instalar Jupyter en un entorno gratuito, abrir M01.ipynb y Run All. Colab gratuito opcional con carga del archivo; no requiere cuentas de pago. 

U01 controls: synthetic standard addition with matched dilution and known background; ideal Born electrostatic transfer across uniform media. No instrument or real biology data needed.

U02 controls: ideal monoprotic acid charge balance including water; enumerate candidate diacyl phosphatidylcholines and calculate neutral monoisotopic mass and protonated m/z. Synthetic examples only.

U03 controls: independent titratable-site charge/pI and blank-corrected optical initial rate with residuals. Synthetic peptides and assay; do not interpret as actual purification or enzyme measurements.

U04 controls: ideal one-pool isotope tracer dynamics and inverse flux; operational OCR partition with background, ATP-synthase block and apparent reserve. All generated examples; no measurements or wet-lab protocol.

Numerical domain controls use exact rational arithmetic on represented inputs for selected products, ratios and regression, and bounded local decimal precision for the ideal weak-acid and buffer calculations. Extreme finite examples test arithmetic, not biological applicability. Results outside representable range are errors where a positive finite output is required. Saturated fractions may round to zero or one. The notebook repeats the model and includes arithmetic controls.

The educational pI root solver accepts pKa in [-100, 100] as a numerical contract only; it evaluates the charge residual with higher precision to avoid artificial plateaux caused by rounding. No pKa predictions are made.
