# M05 · Laboratorio autocontenido

Python 3 estándar, sin instalaciones extra, sin datos externos. Descargar M05.ipynb y abrir en Jupyter local o subir manualmente a Colab gratuito. Ejecutar todas las celdas en orden. El notebook contiene el código completo de model.py; model.py también puede importarse por separado si está en el directorio actual. Los resultados son simulaciones con semilla fija, no datos ni conclusiones clínicas. Cambiar parámetros conforme al laboratorio del sitio.

Reto optativo de colisiones (U03/U07): funciones collision_probability, collision_mc y collision_curve; la celda ejecuta 10000 ensayos por punto y permite ampliar manualmente hasta un millón. Los intervalos son Wilson puntuales; no son bandas simultáneas.

Controles U04/U05: colas de conteos, lognormal sintética, tasa Poisson con exposición conocida, cobertura binomial exacta de intervalos y prueba de aleatorización por pares pequeños. Las funciones requieren los supuestos documentados en el laboratorio; ningún resultado es clínico.

Controles U06/U08: ajuste por lote y confusión, comparación BH/Holm/Bonferroni/BY, espectro y pérdida de contraste, enumeración exacta de biparticiones pequeñas y sensibilidad a escala. Las aplicaciones son sintéticas y usan sólo biblioteca estándar.
