# Laboratorio M03
Python 3, biblioteca estándar. Abre M03.ipynb en Jupyter local o súbelo manualmente a Google Colab gratuito. Ejecuta de arriba abajo. Contiene las funciones de model.py y seis bloques de ejercicios reproducibles. Los datos son sintéticos, excepto las coordenadas públicas de referencia de HBB (NCBI Gene 3043, GRCh38.p14); no se obtienen muestras clínicas ni secuencias reales. No es un protocolo experimental. El proyecto y las soluciones se encuentran en el sitio del módulo.

U01: ideal equimolar duplex association, synthetic calibrated measurement with interference, isoform overlap, reference coordinate conversion and counts per million. Reconstruct balances, check zero and boundary cases, and distinguish observation from mechanism. No experimental protocol.

U02: synthetic binary variant calls with ground truth, calibrated detector, four confusion counts and Monte Carlo standard error. Optional challenge, Python standard library, constant memory and explicit seed. No biological sequence or clinical prediction.

U03: processing equilibrium and flux conservation, two-isoform calibrated signals, coupled RNA–protein response with equal/near-equal rates, independent quadrature test, and ideal completed translation flux. All numerical inputs are synthetic.

U04: finite-factor 1:1 binding balance, exclusive states, passive dilution, zero-rate memory control, synthetic C/T calibration and molecular mixture. No biological measurements or clinical interpretation.

U05: independent testcross likelihood, differential recovery, three-genotype posterior and binary observation calibration; all examples synthetic, no clinical interpretation.

U06: abstract efficiency-calibrated relative contrast and finite-set classification bounds; compare exact controls and missing categories without biological sequences or intervention design.

Control de dominio numérico: En los controles aritméticos, CPM con numerador igual al total debe ser un millón; la ocupación de Hill con ligando igual a la constante debe ser 0,5; las razones extremas no deben anular una evidencia positiva por subdesbordamiento intermedio. Se rechazan coordenadas no enteras. Se usan fracciones exactas y exponenciales/logaritmos estables en los casos seleccionados; el resultado final se expresa en coma flotante. Los valores extremos son artificiales, no observaciones biológicas. La respuesta acoplada se comprueba en el instante inicial y en tasas cercanas; no se garantiza precisión para todas las combinaciones extremas.
