"""Optional synthetic mutation, alignment and coverage experiment (M07–M09)."""
import csv
import math
import random
import sys
from pathlib import Path
if __package__:
    from .model import align
else:
    from model import align

def mutate(ref, p, rng):
    if not ref or set(ref)-set("ACGT") or not 0 <= p <= 1:
        raise ValueError("canonical DNA and probability required")
    return ''.join(rng.choice([b for b in "ACGT" if b != a])
                   if rng.random() < p else a for a in ref)

def coverage(g, n, length, rng):
    if not 0 < length <= g or n < 0:
        raise ValueError("invalid dimensions")
    depth = [0]*g
    for _ in range(n):
        start = rng.randrange(g)
        for j in range(length):
            depth[(start+j)%g] += 1
    assert sum(depth) == n*length
    return sum(d > 0 for d in depth)/g

def experiment(seed=42, reps=200):
    if reps < 2:
        raise ValueError("at least two independent replicates")
    rng = random.Random(seed)
    ref = "ACGTTGCAAGTC"
    rows = []
    for p in (0, .1, .3, .6, 1):
        for _ in range(reps):
            query = mutate(ref, p, rng)
            d = sum(a!=b for a,b in zip(ref,query))/len(ref)
            a = align(ref, query)
            # Ungapped homologous position is the known simulated history.
            assert a.score >= 2*len(ref)-3*d*len(ref)-1e-9
            rows.append(("mutation", p, d, p, a.score))
    for n in (0, 10, 30, 60):
        for _ in range(reps):
            b = coverage(100, n, 10, rng)
            rows.append(("coverage", n/10, b, 1-.9**n, ""))
    return rows

def summarize(rows):
    from statistics import mean, stdev
    groups = {}
    for kind,x,y,truth,score in rows:
        groups.setdefault((kind,x,truth),[]).append(y)
    return [(kind,x,mean(ys),stdev(ys)/math.sqrt(len(ys)),truth)
            for (kind,x,truth),ys in groups.items()]

def main():
    rows = experiment()
    summary = summarize(rows)
    with Path("discovery.csv").open("w",newline="") as f:
        w = csv.writer(f)
        w.writerow(("experiment","x","estimate","standard_error","theory"))
        w.writerows(summary)
    with Path("discovery-replicates.csv").open("w",newline="") as f:
        w = csv.writer(f)
        w.writerow(("experiment","x","observed","theory","score"))
        w.writerows(rows)
    print("seed=42; replicates=200; Python",sys.version.split()[0])
    for row in summary:
        print(row[0], *(f"{v:.4f}" for v in row[1:]))

if __name__ == "__main__":
    main()
