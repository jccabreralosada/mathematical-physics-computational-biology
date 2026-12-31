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
universe <- rownames(cts)
truth <- universe %in% sprintf("g%03d",0:9)
write.csv(data.frame(gene=universe, eligible=keep, condition_effect=truth),
          file.path(args[2],"eligibility.csv"),row.names=FALSE)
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
# Separate the prefilter universe, availability, and rejected genes.
truth_summary <- function(gene, pv, fdr, truth_all, method) {
  stopifnot(!anyDuplicated(gene), length(gene)==length(pv), length(pv)==length(fdr),
            all(is.na(pv) | (is.finite(pv) & pv>=0 & pv<=1)),
            all(is.na(fdr) | (is.finite(fdr) & fdr>=0 & fdr<=1)),
            all(is.na(fdr) | !is.na(pv)))
  available <- !is.na(pv) & !is.na(fdr)
  rejected <- available & fdr<=.05
  is_truth <- gene %in% truth_all
  tp <- sum(rejected & is_truth)
  fp <- sum(rejected & !is_truth)
  stopifnot(tp+fp==sum(rejected))
  data.frame(method=method, eligible=length(gene), available=sum(available),
             unavailable=sum(!available), rejected=sum(rejected), tp=tp, fp=fp,
             truth_total=length(truth_all), truth_eligible=sum(is_truth),
             truth_available=sum(is_truth & available),
             fn_eligible=sum(is_truth)-tp, fdp=fp/max(sum(rejected),1),
             sensitivity_eligible=if(sum(is_truth)) tp/sum(is_truth) else NA_real_,
             sensitivity_available=if(sum(is_truth & available)) tp/sum(is_truth & available) else NA_real_)
}
# Boundary: one unavailable true gene and one true gene outside eligibility.
toy <- truth_summary(c("a","b","c"),c(.01,NA,.9),c(.03,NA,.9),c("a","b","d"),"toy")
stopifnot(toy$tp==1,toy$fp==0,toy$unavailable==1,toy$truth_total==3,
          toy$truth_eligible==2,toy$truth_available==1,toy$fn_eligible==1,
          toy$sensitivity_eligible==.5,toy$sensitivity_available==1)
empty <- truth_summary("a",1,1,character(0),"empty")
stopifnot(empty$fdp==0,is.na(empty$sensitivity_eligible))
summaries <- list()
for (method in c("DESeq2","edgeR","voom")) {
  effect <- out[[paste0(method,"_logFC")]]
  fdr <- out[[paste0(method,"_FDR")]]
  stopifnot(median(effect[out$gene %in% sprintf("g%03d",0:4)])>0,
            median(effect[out$gene %in% sprintf("g%03d",5:9)])<0,
            all(fdr[!is.na(fdr)]>=0 & fdr[!is.na(fdr)]<=1))
  summaries[[method]] <- truth_summary(out$gene,out[[paste0(method,"_p")]],fdr,universe[truth],method)
  print(c(method=method, rejected=sum(fdr<=.05,na.rm=TRUE)))
}
diagnostic <- do.call(rbind,summaries)
print(diagnostic,row.names=FALSE)
write.csv(diagnostic,file.path(args[2],"truth_summary.csv"),row.names=FALSE)
cat("M10 truth accounting checks passed\n")
write.csv(out,file.path(args[2],"contrasts.csv"),row.names=FALSE)
pca <- prcomp(t(assay(varianceStabilizingTransformation(dds,blind=FALSE))),center=TRUE)
write.csv(pca$x,file.path(args[2],"pca.csv"))
png(file.path(args[2],"diagnostics.png"),width=1000,height=600)
# A dedicated legend strip prevents data points from being covered. Four distinct
# symbols encode the condition × batch cells, so color is redundant.
layout(matrix(c(1,2,3,3),nrow=2,byrow=TRUE),heights=c(5,1))
par(mar=c(5,4,4,2)+.1,cex=1,cex.axis=.9,cex.lab=1,cex.main=1.1)
variance_pct <- 100 * pca$sdev^2 / sum(pca$sdev^2)
cell <- 2L*(as.integer(meta$condition)-1L)+as.integer(meta$batch)
cell_pch <- c(16,17,15,18)
cell_col <- rep(c("#176d80","#b36b1d"),each=2)
plot(pca$x[,1:2], col=cell_col[cell], pch=cell_pch[cell],cex=1.25,
     xlab=sprintf("PC1 (%.1f%%)",variance_pct[1]),
     ylab=sprintf("PC2 (%.1f%%)",variance_pct[2]),main="Synthetic samples")
plot(log10(rowMeans(counts(dds,normalized=TRUE))+1),out$DESeq2_logFC,
     xlab=expression(log[10](mean~normalized~count+1)),
     ylab=expression(log[2]~fold~change),main="MA-like effect plot")
abline(h=0,lty=2)
par(mar=c(0,0,0,0))
plot.new()
legend("center",legend=as.vector(t(outer(levels(meta$condition),levels(meta$batch),
                                        function(c,b) paste(c,"batch",b)))),
       col=cell_col,pch=cell_pch,ncol=2,bty="n",cex=1.05)
dev.off()
capture.output(sessionInfo(),file=file.path(args[2],"session.txt"))
