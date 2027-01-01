"""Synthetic bulk RNA-seq teaching model; not DESeq2/edgeR/limma."""
from math import exp, log, log1p, log2, sqrt, isfinite
from numbers import Integral, Real
from fractions import Fraction
from statistics import median, mean
import random

def _real(v):
    try:
        return isinstance(v, Real) and not isinstance(v, bool) and isfinite(v)
    except (TypeError, OverflowError):
        return False

def _integer(v):
    return isinstance(v, Integral) and not isinstance(v, bool)

def _fraction(v):
    # Preserve the represented value (including binary floats), not an intended decimal.
    try:
        return Fraction(v)
    except TypeError:
        return Fraction(float(v))

def _as_float(v):
    try:
        f=float(v)
    except OverflowError as e:
        raise ValueError("result outside finite float range") from e
    if not isfinite(f) or (v != 0 and f == 0):
        raise ValueError("result outside finite nonzero float range")
    return f

def _counts(values):
    # Nonnegative measurements; abundance can include expected fractional assignments.
    if not values or any(not _real(v) or v<0 for v in values):
        raise ValueError("finite nonnegative values required")

def qc_rates(runs):
    """Aggregate strict nested integer fragment counts (eligible, mapped, assigned)."""
    runs=list(runs)  # one pass: retain records for aggregate denominators
    if not runs or any(not all(_integer(v) for v in (n,m,a)) or not 0<=a<=m<=n for n,m,a in runs):
        raise ValueError("nested nonnegative integer fragment counts required")
    n,m,a=(sum(map(int,col)) for col in zip(*runs))
    return (m/n if n else None,a/n if n else None,a/m if m else None)

def responsibilities(weights,emissions):
    """One conditional allocation; emissions refer to a single fragment."""
    if not weights or len(weights)!=len(emissions) or any(not _real(w) or w<0 for w in weights) or not abs(sum(weights)-1)<1e-10 or any(not _real(f) or not 0<=f<=1 for f in emissions):
        raise ValueError("invalid mixture weights or probabilities")
    products=[_fraction(w)*_fraction(f) for w,f in zip(weights,emissions)]
    total=sum(products)
    if total<=0: raise ValueError("fragment incompatible with model")
    return [_as_float(v/total) for v in products]

def abundance(counts,lengths):
    _counts(counts)
    if len(counts)!=len(lengths) or any(not _real(l) or l<=0 for l in lengths) or not any(counts):
        raise ValueError("positive finite lengths and library required")
    # Form ratios before the final float conversion; no overflowing intermediate library sum.
    counts=list(map(_fraction,counts))
    rpk=[1000*c/_fraction(l) for c,l in zip(counts,lengths)]
    n=sum(counts); total=sum(rpk)
    return dict(tpm=[_as_float(10**6*x/total) for x in rpk],
                fpkm=[_as_float(10**6*x/n) for x in rpk],
                cpm=[_as_float(10**6*c/n) for c in counts])

def _log2_ratio(ratio):
    """Log2 of a positive exact ratio without rounding it to a subnormal float."""
    if Fraction(1,2) <= ratio <= 2:
        # Retain small relative changes near unity before conversion.
        delta = ratio-1
        return _as_float(log1p(_as_float(delta))/log(2)) if delta else 0.0
    n,d=ratio.numerator,ratio.denominator
    shift=n.bit_length()-d.bit_length()
    scaled=Fraction(n,d<<shift) if shift>=0 else Fraction(n<<(-shift),d)
    return shift+log2(float(scaled))

def size_factors(matrix):
    """Rows genes, columns samples; classic median-ratio on positive rows."""
    if not matrix or not matrix[0] or any(len(r)!=len(matrix[0]) for r in matrix):
        raise ValueError("rectangular gene by sample matrix required")
    for row in matrix: _counts(row)
    ratios=[[] for _ in matrix[0]]
    for row in matrix:
        if min(row)>0:
            # Relative to one sample: the shared log reference cancels on centering.
            exact=list(map(_fraction,row)); logs=[_log2_ratio(v/exact[0]) for v in exact]
            center=mean(logs)
            for j,value in enumerate(logs):
                try:
                    ratio=2.0**(value-center)
                except OverflowError as e:
                    raise ValueError("size factor outside float range") from e
                if ratio==0: raise ValueError("size factor outside float range")
                ratios[j].append(ratio)
    if not ratios[0]: raise ValueError("no all-positive genes")
    return [_as_float(median(map(_fraction,r))) for r in ratios]

def normalized(matrix,factors):
    if not matrix or not factors or any(not _real(f) or f<=0 for f in factors) or any(len(row)!=len(factors) for row in matrix):
        raise ValueError("invalid size factors")
    for row in matrix: _counts(row)
    return [[_as_float(_fraction(v)/_fraction(f)) for v,f in zip(r,factors)] for r in matrix]

def fold(a,b):
    _counts(a); _counts(b)
    ma=mean(map(_fraction,a)); mb=mean(map(_fraction,b))
    if min(ma,mb)<=0: raise ValueError("positive group means required")
    return _log2_ratio(mb/ma)

def full_rank(matrix):
    """Algebraic full column rank of a small finite, represented rational design."""
    if not matrix or not matrix[0] or any(len(r)!=len(matrix[0]) for r in matrix) or any(not _real(x) for r in matrix for x in r):
        raise ValueError("rectangular finite design required")
    a=[list(map(_fraction,r)) for r in matrix]; rank=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(rank,len(a)) if a[i][j]!=0),None)
        if pivot is None: continue
        a[rank],a[pivot]=a[pivot],a[rank]
        v=a[rank][j]; a[rank]=[x/v for x in a[rank]]
        for i in range(rank+1,len(a)):
            v=a[i][j]; a[i]=[x-v*y for x,y in zip(a[i],a[rank])]
        rank+=1
    return rank==len(a[0])

def nb_variance(mu,alpha):
    if not _real(mu) or not _real(alpha) or mu<0 or alpha<0:
        raise ValueError("finite nonnegative parameters required")
    u,a=_fraction(mu),_fraction(alpha)
    return _as_float(u+a*u*u)

def bh(p):
    if not p or any(not _real(x) or not 0<=x<=1 for x in p):
        raise ValueError("invalid p values")
    m=len(p); ranked=sorted(range(m),key=p.__getitem__); out=[0]*m; last=1
    for i in range(m-1,-1,-1):
        j=ranked[i]; last=min(last,_as_float(_fraction(p[j])*m/(i+1))); out[j]=last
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
    if not a or not b or len(a)+len(b)>18 or any(not _real(v) for v in (*a,*b)):
        raise ValueError("small nonempty finite groups only")
    # For fixed group sizes, compare the absolute difference using exact rational
    # sums. No arbitrary absolute tolerance (which breaks scale invariance).
    a,b=list(map(_fraction,a)),list(map(_fraction,b))
    allv=a+b; total=sum(allv); na,nb=len(a),len(b)
    obs=abs((na+nb)*sum(a)-na*total); n=0; extreme=0
    for idx in combinations(range(len(allv)),na):
        lhs=sum(allv[i] for i in idx)
        n+=1; extreme+=abs((na+nb)*lhs-na*total)>=obs
    return extreme/n

# 12 fictional independent donors, balanced condition x batch, 3 per cell.
SAMPLES=[(f"D{i+1:02}",i//6,(i//3)%2) for i in range(12)]
def poisson(rng,mu):
    # Exponential waiting times for a unit-rate Poisson process on [0,mu].
    # Bound work for this simple educational sampler, not a distribution limit.
    if not _real(mu) or not 0<=mu<=100000:
        raise ValueError("finite Poisson mean in [0, 100000] required by toy sampler")
    if mu==0: return 0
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
