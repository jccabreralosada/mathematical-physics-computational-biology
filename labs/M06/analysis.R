# Original small synthetic examples. From labs/M06: Rscript analysis.R
library(dplyr)
library(tidyr)
library(ggplot2)
library(SummarizedExperiment)
mean_signal <- function(x) {
  stopifnot(is.numeric(x), length(x)>0, all(is.finite(x)))
  total <- sum(x)
  stopifnot(is.finite(total))
  total/length(x)
}
stopifnot(mean_signal(c(2,4,6))==4,
          inherits(try(mean_signal(c(1e308,1e308)), silent=TRUE),"try-error"))
x_contract <- c(0,NA_real_,NaN,Inf)
stopifnot(identical(which(is.na(x_contract)),c(2L,3L)),
          identical(which(is.nan(x_contract)),3L),
          identical(which(is.finite(x_contract)),1L))
d <- tibble(sample=rep(c("S1","S2"),each=2),
            gene=rep(c("G1","G2"),2),value=c(10,20,30,40))
summary <- d |> group_by(gene) |> summarise(avg=mean(value))
stopifnot(all(summary$avg == c(20,30)))
wide <- d |> pivot_wider(names_from=gene,values_from=value)
stopifnot(nrow(wide)==2L)
meta <- tibble(sample=c("S1","S2"),batch=c("B1","B2"))
stopifnot(!anyDuplicated(meta$sample),nrow(anti_join(d,meta,by="sample"))==0)
joined <- left_join(d,meta,by="sample",relationship="many-to-one")
stopifnot(nrow(joined)==4L)
A <- matrix(c(2,1,1,3),nrow=2)
stopifnot(isTRUE(all.equal(as.vector(solve(A,c(5,5))),c(2,1))))
stopifnot(abs(integrate(function(t)t^2,0,1)$value-1/3)<1e-10)
normalize_counts <- function(x) {
  stopifnot(is.matrix(x), is.numeric(x), all(dim(x)>0), all(is.finite(x)), all(x>=0))
  totals <- rowSums(x)
  stopifnot(all(is.finite(totals)), all(totals>0))
  sweep(x,1,totals,"/")*1e6
}
stopifnot(inherits(try(normalize_counts(matrix(numeric(0),nrow=0,ncol=2)),silent=TRUE),"try-error"))
counts <- matrix(c(10,20,30,60),nrow=2)
q <- normalize_counts(counts)
stopifnot(all(abs(rowSums(q)-1e6)<1e-8))
large <- normalize_counts(matrix(c(2e302,1e302),nrow=1))
stopifnot(all(is.finite(large)),
          isTRUE(all.equal(as.vector(large),c(2e6/3,1e6/3))),
          abs(sum(large)-1e6)<1e-8)
for (bad in list(c(0,0),c(1,-1),c(NA_real_,1),c(Inf,1),c(1.2e308,1.2e308))) {
  stopifnot(inherits(try(normalize_counts(matrix(bad,nrow=1)),silent=TRUE),"try-error"))
}
stopifnot(mean(c(2,4,NA),na.rm=TRUE)==3)
S <- Matrix::Matrix(matrix(c(0,3,2,0,0,0),nrow=2),sparse=TRUE)
stopifnot(all(Matrix::rowSums(S)==c(2,3)))
A <- matrix(c(1,2,0,4,0,5),nrow=3,
            dimnames=list(c("G1","G2","G3"),c("S1","S2")))
se <- SummarizedExperiment(assays=list(counts=A),
      colData=S4Vectors::DataFrame(batch=c("B1","B2"),row.names=c("S1","S2")))
stopifnot(identical(dim(se),c(3L,2L)))
stopifnot(assay(se[c("G3","G1"),"S2"],"counts")[1,1]==5)
p <- ggplot(d,aes(sample,value,shape=gene)) + geom_point() +
  labs(x="Sample",y="Synthetic signal (a.u.)") + theme_minimal()
ggsave("r_synthetic.png",p,width=5,height=3,dpi=120)
print(summary)
print(sessionInfo())
cat("R and Bioconductor checks passed\n")
# Parallel donor-level synthetic project: R RNG differs from Python.
set.seed(42)
donors <- data.frame(donor=sprintf("D%02d",0:39),
                     condition=rep(0:1,20),batch=rep(c(0,0,1,1),10))
measurements <- do.call(rbind,lapply(seq_len(nrow(donors)),function(i) {
  shift <- rnorm(1,0,.7)
  condition <- donors$condition[i]
  batch <- donors$batch[i]
  data.frame(donor=donors$donor[i],replicate=1:3,
             marker_a=2+1.5*condition+.25*batch+shift+rnorm(3,0,.25),
             marker_b=5-.5*condition+.4*batch+shift+rnorm(3,0,.3))
}))
measurements$marker_b[measurements$donor %in% c("D03","D12")] <- NA
stopifnot(!anyDuplicated(donors$donor),
          !anyDuplicated(measurements[c("donor","replicate")]))
joined <- left_join(measurements,donors,by="donor",relationship="many-to-one")
stopifnot(nrow(joined)==120L,!anyNA(joined$condition))
avg <- function(x) if(all(is.na(x))) NA_real_ else mean(x,na.rm=TRUE)
d <- joined |> group_by(donor,condition,batch) |>
  summarise(across(c(marker_a,marker_b),avg),.groups="drop")
stopifnot(nrow(d)==40, sum(is.na(d$marker_b))==2)
idx <- unlist(lapply(split(seq_len(nrow(d)),d$condition),sample,size=14))
tr <- d[idx,]; te <- d[-idx,]
stopifnot(length(intersect(tr$donor,te$donor))==0)
features <- c("marker_a","marker_b")
for(n in features) {
  med <- median(tr[[n]],na.rm=TRUE)
  stopifnot(is.finite(med))
  tr[[n]][is.na(tr[[n]])] <- med
  te[[n]][is.na(te[[n]])] <- med
  mu <- mean(tr[[n]]); scale <- sqrt(mean((tr[[n]]-mu)^2))
  stopifnot(scale>0)
  tr[[n]] <- (tr[[n]]-mu)/scale
  te[[n]] <- (te[[n]]-mu)/scale
}
# Quasi-separation could make unregularized GLM unstable.
# Explicit ridge logistic objective; exclude intercept from penalty.
X <- model.matrix(~marker_a+marker_b,data=tr)
Z <- model.matrix(~marker_a+marker_b,data=te)
objective <- function(beta) {
  a <- as.vector(X %*% beta)
  # stable log(1+exp(a))
  sum(pmax(a,0)+log1p(exp(-abs(a)))-tr$condition*a) + sum(beta[-1]^2)/2
}
fit <- optim(rep(0,ncol(X)),objective,method="BFGS")
stopifnot(fit$convergence==0)
pred <- as.integer(plogis(Z %*% fit$par)>=.5)
baseline <- as.integer(names(which.max(table(tr$condition))))
print(table(actual=factor(te$condition,levels=0:1),pred=factor(pred,levels=0:1)))
print(c(accuracy=mean(pred==te$condition),baseline=mean(te$condition==baseline)))
cat("R donor-level project checks passed\n")

# U01/U02 additional quantitative checks (synthetic).
g <- factor(c("control","control","experimental","experimental"),
            levels=c("control","experimental"))
y <- c(8,12,12,16)
fit <- lm(y ~ g)
stopifnot(isTRUE(all.equal(unname(coef(fit)),c(10,4))))
g2 <- relevel(g,ref="experimental")
stopifnot(isTRUE(all.equal(unname(coef(lm(y ~ g2))),c(14,-4))))
stopifnot(isTRUE(all.equal(fitted(fit),fitted(lm(y ~ g2)))))
cells <- data.frame(donor=c(rep("D01",2),rep("D02",4)), value=c(1,3,4,4,6,6))
stopifnot(mean(cells$value)==4, mean(tapply(cells$value,cells$donor,mean))==3.5)

# Optional independent simulation: same model, not identical random streams to Python.
collision_prob <- function(n, m=365) {
  stopifnot(length(n)==1, length(m)==1, is.finite(n), is.finite(m),
            n>=0, m>=1, n==floor(n), m==floor(m))
  if (n<2) return(0)
  if (n>m) return(1)
  -expm1(sum(log1p(-(seq_len(n)-1)/m)))
}
collision_mc <- function(n,m=365,reps=10000,batch=1000,seed=42) {
  stopifnot(reps>=1, batch>=1, reps==floor(reps), batch==floor(batch))
  p <- collision_prob(n,m)
  if (n<2 || n>m) return(p)
  set.seed(seed)
  k <- 0L
  for (start in seq(1,reps,by=batch)) {
    r <- min(batch,reps-start+1)
    draws <- matrix(sample.int(m,r*n,replace=TRUE),nrow=r,byrow=TRUE)
    k <- k + sum(apply(draws,1,function(x) anyDuplicated(x)>0))
  }
  k/reps
}
stopifnot(collision_prob(0,3)==0, collision_prob(4,3)==1,
          abs(collision_prob(2,3)-1/3)<1e-12)
print(collision_mc(23))

# U05/U06 quantitative comparisons (synthetic).
meta_order <- data.frame(condition=c(1,0),row.names=c("S2","S1"))
stopifnot(!anyDuplicated(rownames(meta_order)),
          setequal(colnames(A),rownames(meta_order)))
aligned <- meta_order[colnames(A),,drop=FALSE]
# A was the labelled gene-by-sample assay above.
stopifnot(identical(rownames(aligned),colnames(A)),
          identical(aligned$condition,c(0,1)))
stopifnot(A["G1","S2"]-A["G1","S1"]==3)
x <- c(0,1,10,11); y <- c(0,1,0,1)
predict_nearest <- function(train,test) {
  vapply(test,function(i) y[train[which.min(abs(x[train]-x[i]))]],numeric(1))
}
stopifnot(mean(predict_nearest(1:4,1:4)==y)==1,
          mean(predict_nearest(c(1,4),c(2,3))==y[c(2,3)])==0)

# Project transfer: rank of the generator design, not predictive accuracy.
design_balanced <- model.matrix(~ condition + batch, data=donors)
design_confounded <- transform(donors, batch=condition)
stopifnot(qr(design_balanced)$rank==3L,
          qr(model.matrix(~ condition + batch, data=design_confounded))$rank==2L)
cat("R project design rank checks passed\n")
