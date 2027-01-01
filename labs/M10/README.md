# M10 — synthetic bulk RNA-seq
Python 3.10+, standard library. Run `python model.py` and M10.ipynb from a clean Jupyter kernel. For the real R methods run `python model.py --export toy_input` and `Rscript analysis.R toy_input toy_results` with R, DESeq2, edgeR and limma already installed from Bioconductor. Output directories must not exist. All data are artificial, simulated using gamma-Poisson counts, seed 42. The descriptive Python estimation is not differential expression inference. R writes contrasts, PCA, diagnostics and versions. Check design rank, groups, filtering, assumptions and NA values; not a performance benchmark or clinical analysis.

Optional: python discovery_omics.py --seed 42 --reps 100 --out reto42 (new directory, standard library, synthetic, no inference). Shared M10/M11 batch and clustering challenge; CSV per replicate, summary and manifest.

Numerical domain: raw nested QC counts must be nonnegative integers; abundance and conditional allocations may be fractional. NaN/infinity and boolean inputs are not measurements. Exact represented rational arithmetic is used for small algebraic rank and permutation examples, not a numerical rank diagnostic or large-scale method; check scaling/conditioning with the R design. The toy waiting-time sampler deliberately limits its mean to 100,000.

The PCA plot has a separate legend strip and four distinct symbols for condition × batch cells; color is redundant. The MA-like plot labels log10(mean normalized count + 1) and log2 fold change explicitly.

QC accepts finite one-pass iterables. Positive rational ratios are scaled before log2, using log1p near one; final logarithms and size factors are floating-point approximations, not arbitrary-precision inference. Out-of-range nonzero conversions are rejected.
