# M11 — synthetic PBMC
Use Python 3.12 and M06 requirements; run `python model.py` or execute M11.ipynb in a clean Jupyter kernel from this directory. Install additional dependencies with `python -m pip install scanpy==1.11.5 igraph==0.11.9`. The notebook uses NumPy, SciPy, scikit-learn, Matplotlib and AnnData. Original artificial data, seed 42; no download. A marker score does not replace validated annotation. Baseline PCA/kNN are distinct from the real Scanpy Leiden/UMAP workflow; pseudobulk is descriptive, not a hypothesis test. Do not use for clinical analysis. See module lab for steps and limitations.

Optional shared synthetic clustering challenge: download discovery_omics.py from M10 and follow M11 laboratory. It does not use Scanpy or replace the notebook.
