# M06 · Scientific R/Python

All inputs are synthetic. Download the six files into one folder. Python 3.11–3.13 with an isolated venv: `python -m pip install -r requirements.txt`; run `python -m jupyter lab` and open M06.ipynb. Restart kernel and run all. The notebook imports model.py from the same directory. Alternatively use the script directly. For report: install free Quarto and run `quarto render report.qmd` in this folder (Jupyter kernel in the environment).

For R, install R and optionally RStudio Desktop (free). In R: `install.packages(c("dplyr","tidyr","ggplot2","BiocManager"))` then `BiocManager::install("SummarizedExperiment")`. Use versions compatible with R; dplyr >= 1.1.1. Run `Rscript analysis.R`; it tests small examples, runs a parallel donor-level ridge logistic project, and writes a reproducible PNG. R RNG differs from Python, so scores are not expected to match. Bioconductor and AnnData orientation differ. Use sessionInfo() to record versions; requirements pins direct scientific Python packages, not all transitive dependencies. Neither Colab nor external data is required.

Project: verify table keys, donor aggregation, split, training-only median/scaling, condition/batch, baseline, score and snapshot hash. Change seed, compare confounded design, preserve inputs and discuss limitations. The artificial condition is not a disease.

Domain controls: an unrepresentable input or sum is rejected in the mean contract, rather than inferred as a finite value. Empty count matrices and zero libraries are rejected in Python and R. Python donor aggregation rejects missing replicate or metadata keys and infinite or nonnumeric markers; intentionally missing marker values remain missing. Group split checks distinguish replicate rows from independent donors.
