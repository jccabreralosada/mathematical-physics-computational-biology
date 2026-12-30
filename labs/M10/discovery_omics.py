"""Optional, original synthetic count experiments for M10/M11; Python stdlib."""
import argparse
import csv
import json
import sys
import math
import random
import statistics as st
from pathlib import Path

def poisson(rng, mu):
    if mu < 0 or not math.isfinite(mu):
        raise ValueError("nonnegative finite mean required")
    # Split large means into independent Poisson increments.
    if mu > 20:
        n = math.ceil(mu / 20)
        return sum(poisson(rng, mu/n) for _ in range(n))
    if not mu:
        return 0
    limit = math.exp(-mu)
    k, product = 0, 1.
    # Always draw at least once: exp(-mu) may round to 1 for tiny positive mu.
    # For all ordinary positive means this is the same sequence of draws.
    while True:
        product *= rng.random()
        k += 1
        if product <= limit:
            break
    return k-1

def contrasts(rows):
    """Rows (condition, batch, count); equal-weight within-batch contrast."""
    groups = {(c,b): [] for c in (0,1) for b in (0,1)}
    for c,b,y in rows:
        groups[c,b].append(y)
    pooled = [groups[c,0]+groups[c,1] for c in (0,1)]
    if not all(pooled):
        raise ValueError("both conditions required")
    naive = st.mean(pooled[1])-st.mean(pooled[0])
    adjusted = (st.mean([st.mean(groups[1,b])-st.mean(groups[0,b])
                         for b in (0,1)]) if all(groups.values()) else None)
    return naive, adjusted

def bulk(rng, beta, batch_effect, design):
    if design not in ("balanced","imbalanced","confounded"):
        raise ValueError("unknown design")
    sizes = {"balanced": (3,3,3,3), "imbalanced": (4,2,2,4),
             "confounded": (6,0,0,6)}[design]
    rows = [(c,b,poisson(rng,20+beta*c+batch_effect*b))
            for (c,b),n in zip(((0,0),(0,1),(1,0),(1,1)),sizes)
            for _ in range(n)]
    return contrasts(rows)

def two_means(points, rng):
    """Lloyd iterations; labels arbitrary. Degenerate empty cluster is invalid."""
    if len(points) < 2 or any(len(p)!=len(points[0]) for p in points):
        raise ValueError("invalid points")
    centers = rng.sample(points,2)
    for _ in range(100):
        labels = [min(range(2), key=lambda k: sum((a-b)**2 for a,b in
                  zip(p,centers[k]))) for p in points]
        groups = [[p for p,l in zip(points,labels) if l==k] for k in (0,1)]
        if not all(groups):
            return None
        updated = [tuple(st.mean(v) for v in zip(*g)) for g in groups]
        if updated == centers:
            return labels
        centers = updated
    return None

def agreement(labels, truth):
    if labels is None:
        return None
    if len(labels)!=len(truth) or not truth or set(labels)-{0,1} or set(truth)-{0,1}:
        raise ValueError("binary equal-length labels required")
    same = sum(a==b for a,b in zip(labels,truth))/len(truth)
    return max(same,1-same)

def cells(rng, batch_effect, weight):
    """12 donors, balanced two types; nuisance gene changes only by batch."""
    points, types, batches = [], [], []
    for donor in range(12):
        batch = donor // 6
        # Independent donor-specific shared count shifts on markers.
        shift = rng.choice((-1.,0.,1.))
        for typ in (0,1):
            for _ in range(10):
                a = poisson(rng, 2+6*(typ==0)+shift)
                b = poisson(rng, 2+6*(typ==1)+shift)
                nuisance = poisson(rng, 3+batch_effect*batch)
                points.append((a,b,weight*nuisance))
                types.append(typ)
                batches.append(batch)
    labels = two_means(points,rng)
    return agreement(labels,types), agreement(labels,batches)

def run(seed=42,reps=100):
    if reps < 2:
        raise ValueError("need at least two independent replicates")
    rng=random.Random(seed)
    rows=[]
    for beta in (0,5):
        for batch in (0,15):
            for design in ("balanced","imbalanced","confounded"):
                for i in range(reps):
                    naive,adjusted=bulk(rng,beta,batch,design)
                    rows.append(("bulk",beta,batch,design,i,naive,adjusted))
    for batch in (0,15):
        for weight in (0.,.5,1.,2.):
            for i in range(reps):
                typ,bat=cells(rng,batch,weight)
                rows.append(("cells",0,batch,str(weight),i,typ,bat))
    return rows

def summary(rows):
    groups={}
    for kind,beta,batch,setting,i,a,b in rows:
        groups.setdefault((kind,beta,batch,setting),[]).append((a,b))
    result=[]
    for key,values in groups.items():
        metrics=[]
        for col in zip(*values):
            valid=[x for x in col if x is not None]
            metrics.extend((len(valid),st.mean(valid) if valid else None,
                            st.stdev(valid)/math.sqrt(len(valid)) if len(valid)>1 else None))
        result.append((*key,*metrics))
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed",type=int,default=42)
    parser.add_argument("--reps",type=int,default=100)
    parser.add_argument("--out",type=Path,default=Path("omics-discovery"))
    args=parser.parse_args()
    rows=run(args.seed,args.reps)
    args.out.mkdir()
    (args.out/"manifest.json").write_text(json.dumps(
        {"seed":args.seed,"replicates":args.reps,"python":sys.version,
         "synthetic":True},indent=2)+"\n")
    for name,header,data in (
        ("omics-replicates.csv",("experiment","beta","batch_effect","setting","replicate","metric1","metric2"),rows),
        ("omics-summary.csv",("experiment","beta","batch_effect","setting","n1","mean1","se1","n2","mean2","se2"),summary(rows))):
        with (args.out/name).open("w",newline="") as f:
            w=csv.writer(f); w.writerow(header);w.writerows(data)

if __name__=="__main__":
    main()
