"""Synthetic bulk RNA-seq teaching model; not DESeq2/edgeR/limma."""
from math import exp, log, log2, sqrt
from statistics import median, mean
import random

def _counts(values):
    if not values or any(v<0 for v in values): raise ValueError("nonnegative counts required")

def qc_rates(runs):
    """Aggregate strict nested fragment counts (eligible, mapped, assigned)."""
    if not runs or any(not 0<=a<=m<=n for n,m,a in runs):
        raise ValueError("nested fragment counts required")
    n,m,a=map(sum,zip(*runs))
    return (m/n if n else None,a/n if n else None,a/m if m else None)

def responsibilities(weights,emissions):
    """One conditional allocation; emissions refer to a single fragment."""
    if not weights or len(weights)!=len(emissions) or any(w<0 for w in weights) or not abs(sum(weights)-1)<1e-10 or any(not 0<=f<=1 for f in emissions):
        raise ValueError("invalid mixture weights or probabilities")
    products=[w*f for w,f in zip(weights,emissions)]
    total=sum(products)
    if total<=0: raise ValueError("fragment incompatible with model")
    return [v/total for v in products]

def abundance(counts,lengths):
    _counts(counts)
    if len(counts)!=len(lengths) or any(l<=0 for l in lengths) or not sum(counts):
        raise ValueError("positive lengths and library required")
    rpk=[c/(l/1000) for c,l in zip(counts,lengths)]
    n=sum(counts)
    return dict(tpm=[1e6*x/sum(rpk) for x in rpk],fpkm=[1e6*x/n for x in rpk],cpm=[1e6*c/n for c in counts])

def size_factors(matrix):
    """Rows genes, columns samples; classic median-ratio on positive rows."""
    if not matrix or not matrix[0] or any(len(r)!=len(matrix[0]) for r in matrix):
        raise ValueError("rectangular gene by sample matrix required")
    for row in matrix: _counts(row)
    ratios=[[] for _ in matrix[0]]
    for row in matrix:
        if min(row)>0:
            geo=exp(mean(map(log,row)))
            for j,c in enumerate(row): ratios[j].append(c/geo)
    if not ratios[0]: raise ValueError("no all-positive genes")
    return [median(r) for r in ratios]

def normalized(matrix,factors):
    if not factors or any(f<=0 for f in factors) or any(len(row)!=len(factors) for row in matrix):
        raise ValueError("invalid size factors")
    return [[v/f for v,f in zip(r,factors)] for r in matrix]

def fold(a,b):
    if not a or not b or min(a+b)<0 or min(mean(a),mean(b))<=0:
        raise ValueError("positive group means required")
    return log2(mean(b)/mean(a))

def full_rank(matrix):
    if not matrix or not matrix[0] or any(len(r)!=len(matrix[0]) for r in matrix):
        raise ValueError("rectangular design required")
    a=[list(map(float,r)) for r in matrix]; rank=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(rank,len(a)) if abs(a[i][j])>1e-10),None)
        if pivot is None: continue
        a[rank],a[pivot]=a[pivot],a[rank]
        v=a[rank][j]; a[rank]=[x/v for x in a[rank]]
        for i in range(rank+1,len(a)):
            v=a[i][j]; a[i]=[x-v*y for x,y in zip(a[i],a[rank])]
        rank+=1
    return rank==len(a[0])

def nb_variance(mu,alpha):
    if mu<0 or alpha<0: raise ValueError("nonnegative parameters required")
    return mu+alpha*mu**2

def bh(p):
    if not p or any(not 0<=x<=1 for x in p): raise ValueError("invalid p values")
    m=len(p); ranked=sorted(range(m),key=p.__getitem__); out=[0]*m; last=1
    for i in range(m-1,-1,-1):
        j=ranked[i]; last=min(last,p[j]*m/(i+1)); out[j]=last
    return out

def synthetic_discovery_summary(rejected, eligible, truth):
    """One realization only: counts, FDP, sensitivity within declared universe."""
    r, e, t = set(rejected), set(eligible), set(truth)
    if not r <= e or not t <= e:
        raise ValueError("rejections and truth must belong to the tested universe")
    tp, fp = len(r & t), len(r - t)
    return dict(tp=tp, fp=fp, fn=len(t-r),
                fdp=fp/max(len(r),1), sensitivity=tp/len(t) if t else None)

def jaccard(a,b):
    """Set overlap; empty union is undefined."""
    a,b=set(a),set(b)
    return len(a&b)/len(a|b) if a|b else None

def permutation_p(a,b):
    """Two-sided exact randomization under exchangeable labels, no batch."""
    from itertools import combinations
    if not a or not b or len(a)+len(b)>18: raise ValueError("small nonempty groups only")
    allv=a+b; obs=abs(mean(a)-mean(b)); n=0; extreme=0
    for idx in combinations(range(len(allv)),len(a)):
        s=set(idx); lhs=[v for i,v in enumerate(allv) if i in s]; rhs=[v for i,v in enumerate(allv) if i not in s]
        n+=1; extreme+=abs(mean(lhs)-mean(rhs))>=obs-1e-12
    return extreme/n

# 12 fictional independent donors, balanced condition x batch, 3 per cell.
SAMPLES=[(f"D{i+1:02}",i//6,(i//3)%2) for i in range(12)]
def poisson(rng,mu):
    # Exponential waiting times for a unit-rate Poisson process on [0,mu].
    t=0; n=0
    while True:
        t+=rng.expovariate(1)
        if t>mu: return n
        n+=1

def fixture():
    """Gamma-Poisson counts; fixed factors, known effects, no clinical data."""
    rng=random.Random(42); names=["g%03d"%i for i in range(60)]
    sizes=[1,2,1,2,1,2,2,1,2,1,2,1]
    matrix=[]
    for i in range(60):
        base=40+i
        row=[]
        for j,(_,cond,batch) in enumerate(SAMPLES):
            effect=2 if i<5 and cond else .5 if 5<=i<10 and cond else 1
            lot=1.5 if 10<=i<15 and batch else 1
            mu=base*sizes[j]*effect*lot
            alpha=.025+.005*(i%5)
            row.append(poisson(rng,rng.gammavariate(1/alpha,mu*alpha)))
        matrix.append(row)
    return names,matrix

def project():
    names,mat=fixture(); sf=size_factors(mat); norm=normalized(mat,sf)
    lfc=[fold(r[:6],r[6:]) for r in norm]
    # descriptive scores only; exact permutation example is a separate unblocked design.
    ranking=sorted(zip(names,lfc),key=lambda x:abs(x[1]),reverse=True)
    design=[[1,c,b] for _,c,b in SAMPLES]
    return dict(samples=len(SAMPLES),genes=len(names),rank_ok=full_rank(design),
                confounded_ok=full_rank([[1,c,c] for _,c,_ in SAMPLES]),
                median_up=median(lfc[:5]),median_down=median(lfc[5:10]),
                median_null=median(lfc[15:]),top10=ranking[:10],
                factors=sf,exact_p=permutation_p([1,2,3],[7,8,9]),adjusted=bh([.01,.04,.03,.8]))

def export(directory):
    import csv
    from pathlib import Path
    d=Path(directory); d.mkdir(parents=True,exist_ok=False)
    names,mat=fixture()
    with (d/"counts.csv").open("w",newline="") as f:
        w=csv.writer(f); w.writerow(["gene"]+[s[0] for s in SAMPLES]); w.writerows([[g]+r for g,r in zip(names,mat)])
    with (d/"samples.csv").open("w",newline="") as f:
        w=csv.writer(f); w.writerow(["sample","condition","batch"]); w.writerows(SAMPLES)

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(); p.add_argument("--export"); a=p.parse_args()
    if a.export: export(a.export)
    else: print(project())
