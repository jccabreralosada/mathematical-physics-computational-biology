# Reproducible synthetic count analysis; run after python model.py --export toy_input.
suppressPackageStartupMessages({
  library(DESeq2)
  library(edgeR)
  library(limma)
})
args <- commandArgs(trailingOnly=TRUE)
stopifnot(length(args)==2, dir.exists(args[1]), !file.exists(args[2]))
dir.create(args[2])
cts <- as.matrix(read.csv(file.path(args[1],"counts.csv"), row.names=1, check.names=FALSE))
meta <- read.csv(file.path(args[1],"samples.csv"), row.names=1)
stopifnot(identical(colnames(cts), rownames(meta)), all(cts>=0), all(cts==round(cts)),
          !anyDuplicated(rownames(cts)), !anyDuplicated(rownames(meta)))
meta$condition <- factor(meta$condition, levels=c(0,1), labels=c("control","case"))
meta$batch <- factor(meta$batch)
design <- model.matrix(~batch+condition,meta)
stopifnot(qr(design)$rank==ncol(design), all(table(meta$condition,meta$batch)==3))
bad <- model.matrix(~batch+condition, transform(meta, batch=condition))
stopifnot(qr(bad)$rank<ncol(bad))
# Same prefilter universe: count >= 10 in at least 3 samples. Keep declared denominator.
keep <- rowSums(cts>=10)>=3
cts <- cts[keep,,drop=FALSE]
stopifnot(nrow(cts)>10)
dds <- DESeqDataSetFromMatrix(cts,meta,~batch+condition)
dds <- DESeq(dds,quiet=TRUE)
dr <- as.data.frame(results(dds,contrast=c("condition","case","control"),
                            independentFiltering=FALSE, cooksCutoff=FALSE))
# Small fixture; no Cook-based exclusions, so compare the same explicit universe.
dge <- DGEList(cts)
dge <- calcNormFactors(dge, method="TMM")
dge <- estimateDisp(dge,design)
efit <- glmQLFit(dge,design)
er <- topTags(glmQLFTest(efit,coef="conditioncase"),n=Inf,sort.by="none")$table
# Use same design and coefficient, not DESeq2-normalized counts.
v <- voom(dge,design,plot=FALSE)
lf <- eBayes(lmFit(v,design))
lr <- topTable(lf,coef="conditioncase",number=Inf,sort.by="none")
out <- data.frame(gene=rownames(cts), DESeq2_logFC=dr[rownames(cts),"log2FoldChange"],
                  DESeq2_p=dr[rownames(cts),"pvalue"], DESeq2_FDR=dr[rownames(cts),"padj"],
                  edgeR_logFC=er[rownames(cts),"logFC"], edgeR_p=er[rownames(cts),"PValue"],
                  edgeR_FDR=er[rownames(cts),"FDR"],
                  voom_logFC=lr[rownames(cts),"logFC"], voom_p=lr[rownames(cts),"P.Value"],
                  voom_FDR=lr[rownames(cts),"adj.P.Val"])
stopifnot(nrow(out)==nrow(cts), all(is.finite(out$DESeq2_logFC)), all(is.finite(out$edgeR_logFC)),
          all(is.finite(out$voom_logFC)))
for (method in c("DESeq2","edgeR","voom")) {
  effect <- out[[paste0(method,"_logFC")]]
  fdr <- out[[paste0(method,"_FDR")]]
  stopifnot(median(effect[out$gene %in% sprintf("g%03d",0:4)])>0,
            median(effect[out$gene %in% sprintf("g%03d",5:9)])<0,
            all(fdr[!is.na(fdr)]>=0 & fdr[!is.na(fdr)]<=1))
  print(c(method=method, rejected=sum(fdr<=.05,na.rm=TRUE)))
}
write.csv(out,file.path(args[2],"contrasts.csv"),row.names=FALSE)
pca <- prcomp(t(assay(varianceStabilizingTransformation(dds,blind=FALSE))),center=TRUE)
write.csv(pca$x,file.path(args[2],"pca.csv"))
png(file.path(args[2],"diagnostics.png"),width=1000,height=500)
par(mfrow=c(1,2))
variance_pct <- 100 * pca$sdev^2 / sum(pca$sdev^2)
plot(pca$x[,1:2], col=c("#176d80","#b36b1d")[as.integer(meta$condition)],
     pch=c(16,17)[as.integer(meta$batch)],
     xlab=sprintf("PC1 (%.1f%%)",variance_pct[1]),
     ylab=sprintf("PC2 (%.1f%%)",variance_pct[2]),main="Synthetic samples")
legend("topright", legend=c("control","case"),col=c("#176d80","#b36b1d"),pch=16,bty="n")
legend("bottomright",legend=paste("batch",levels(meta$batch)),pch=c(16,17),bty="n")
plot(log10(rowMeans(counts(dds,normalized=TRUE))+1),out$DESeq2_logFC,
     xlab="log10 mean normalized count + 1 inside log",ylab="log2 fold change",main="MA-like effect plot")
abline(h=0,lty=2); dev.off()
capture.output(sessionInfo(),file=file.path(args[2],"session.txt"))
