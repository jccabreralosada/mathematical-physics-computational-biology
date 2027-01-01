"""Small synthetic, offline models; not a production genome analysis pipeline."""
from collections import Counter
from itertools import combinations, permutations
from math import log, log1p, sqrt, isfinite
from numbers import Integral, Real
from fractions import Fraction

def _integer(x):
    return isinstance(x, Integral) and not isinstance(x, bool)

def _finite_real(x):
    try:
        return isinstance(x, Real) and not isinstance(x, bool) and isfinite(x)
    except (TypeError, OverflowError):
        return False

def _dna(x):
    return isinstance(x,str) and bool(x) and not set(x)-set("ACGT")

def kmers(seq,k):
    if not _integer(k) or not _dna(seq) or not 2 <= k <= len(seq):
        raise ValueError("invalid DNA or k")
    return [seq[i:i+k] for i in range(len(seq)-k+1)]

def edges(reads,k):
    return Counter((w[:-1],w[1:]) for r in reads for w in kmers(r,k))

def spell(words):
    if not words or any(not _dna(w) or len(w)<2 or len(w)!=len(words[0]) for w in words) or any(a[1:] != b[:-1] for a,b in zip(words,words[1:])):
        raise ValueError("non-overlapping path")
    return words[0]+''.join(w[-1] for w in words[1:])

def euler_spell(graph,start):
    """Hierholzer on a *known* multiset of edge multiplicities, not raw read counts."""
    if not graph or not _dna(start) or any(
            not _integer(n) or n<=0 or not _dna(u) or not _dna(v)
            or len(u)!=len(start) or len(v)!=len(start) or u[1:]!=v[:-1]
            for (u,v),n in graph.items()):
        raise ValueError("invalid graph")
    counts=Counter({edge:int(n) for edge,n in graph.items()}); stack=[start]; out=[]
    while stack:
        u=stack[-1]
        choices=sorted(v for (a,v),n in counts.items() if a==u and n>0)
        if choices:
            v=choices[0]; counts[u,v]-=1; stack.append(v)
        else: out.append(stack.pop())
    path=out[::-1]
    if Counter(zip(path,path[1:]))!=Counter(graph): raise ValueError("not an Euler trail from start")
    return path[0]+''.join(x[-1] for x in path[1:])

def nx(lengths, fraction=.5, genome_size=None):
    if not lengths or any(not _integer(x) or x<=0 for x in lengths) or not _finite_real(fraction) or not 0<fraction<=1:
        raise ValueError("invalid lengths/fraction")
    total=sum(int(x) for x in lengths) if genome_size is None else genome_size
    if not _integer(total) or total<=0: raise ValueError("invalid genome size")
    # Compare the represented fraction exactly, without rounding the base count.
    try:
        threshold=Fraction(fraction)
    except TypeError:
        threshold=Fraction(float(fraction))
    acc=0
    for length in sorted(lengths,reverse=True):
        acc+=int(length)
        if acc*threshold.denominator>=threshold.numerator*int(total): return int(length)
    return None

def gff_to_bed(start,end):
    if not _integer(start) or not _integer(end) or not 1<=start<=end: raise ValueError("invalid closed interval")
    return int(start)-1,int(end)

def pan(genomes):
    if not genomes or any(not isinstance(g,set) for g in genomes):
        raise ValueError("need sets of gene families")
    total=set.union(*genomes); core=set.intersection(*genomes)
    return dict(core=core,accessory=total-core,total=total,
                prevalence={g:sum(g in x for x in genomes) for g in sorted(total)})

def accumulation(genomes):
    return [len(set.union(*genomes[:i])) for i in range(1,len(genomes)+1)]

def jaccard(a,b):
    if not a|b: raise ValueError("empty union")
    return len(a&b)/len(a|b)

def genotype_likelihood(ref,alt,error):
    if not all(_integer(x) and x>=0 for x in (ref,alt)) or not _finite_real(error) or not 0<error<.5: raise ValueError("invalid counts/error")
    # Binary observation simplification; symmetric error between two alleles.
    # Avoid rounding (1-error) to 1 and then taking log(0) for 1/1.
    ref,alt=int(ref),int(alt)
    le,lc=log(error),log1p(-error)
    try:
        result = {'0/0':ref*lc+alt*le, '0/1':(ref+alt)*log(.5), '1/1':ref*le+alt*lc}
    except OverflowError as exc:
        raise ValueError("counts exceed finite log-likelihood range") from exc
    if not all(isfinite(v) for v in result.values()):
        raise ValueError("counts exceed finite log-likelihood range")
    return result

def allele_frequency(genotypes):
    called=[g for g in genotypes if g is not None]
    if not called or any(not _integer(g) or g not in (0,1,2) for g in called): raise ValueError("invalid diploid dosage")
    return sum(int(g) for g in called)/(2*len(called))

def ld(haps):
    if len(haps)!=4 or any(not _integer(n) or n<0 for n in haps) or not any(haps):
        raise ValueError("integer counts AB,Ab,aB,ab required")
    AB,Ab,aB,ab=map(int,haps)
    n=AB+Ab+aB+ab; na=AB+Ab; nb=AB+aB
    # Form D and r^2 from exact integer products before converting to float.
    numerator=AB*n-na*nb
    den=na*(n-na)*nb*(n-nb)
    return numerator/(n*n),numerator*numerator/den if den else None

def _rational(v):
    try:
        return Fraction(v)
    except TypeError:
        return Fraction(float(v))

def _center(values):
    # Exact arithmetic on represented inputs for small synthetic examples.
    values = [_rational(v) for v in values]
    mean = sum(values) / len(values)
    return [v - mean for v in values]

def _centered_slope(dx, dy, message):
    den = sum(v*v for v in dx)
    if not den:
        raise ValueError(message)
    exact = sum(a*b for a,b in zip(dx,dy)) / den
    try:
        result = float(exact)
    except OverflowError as exc:
        raise ValueError("slope outside representable range") from exc
    if not isfinite(result) or (exact and not result):
        raise ValueError("slope outside representable range")
    return result

def slope(x,y):
    if len(x)!=len(y) or len(x)<2 or any(not _finite_real(v) for v in (*x,*y)):
        raise ValueError("paired values required")
    return _centered_slope(_center(x), _center(y), "constant predictor")

def p_distance(a,b):
    if not isinstance(a,str) or not isinstance(b,str) or len(a)!=len(b) or set(a+b)-set("ACGTRYSWKMBDHVN-"): raise ValueError("aligned DNA/IUPAC symbols required")
    pairs=[(x,y) for x,y in zip(a,b) if x in "ACGT" and y in "ACGT"]
    if not pairs: raise ValueError("no comparable sites")
    return sum(x!=y for x,y in pairs)/len(pairs)

def allele_frequency_bounds(genotypes):
    """Worst-case ALT bounds, assuming diploidy even for missing calls."""
    if not genotypes or any(g is not None and (not _integer(g) or g not in (0,1,2)) for g in genotypes):
        raise ValueError("invalid diploid dosage")
    alt=sum(int(g) for g in genotypes if g is not None)
    missing=genotypes.count(None)
    return alt/(2*len(genotypes)), (alt+2*missing)/(2*len(genotypes))

def within_group_slope(x,y,groups):
    """Slope after removing group means; no inferential p-values."""
    if len(x)!=len(y) or len(x)!=len(groups) or len(x)<2 or any(not _finite_real(v) for v in (*x,*y)):
        raise ValueError("paired group data required")
    if any(not ((isinstance(g,str) and g.strip()) or _finite_real(g)) for g in groups):
        raise ValueError("group labels must be nonempty strings or finite real numbers")
    dx=[]; dy=[]
    for group in dict.fromkeys(groups):
        indices=[i for i,g in enumerate(groups) if g==group]
        dx.extend(_center([x[i] for i in indices]))
        dy.extend(_center([y[i] for i in indices]))
    return _centered_slope(dx, dy, "no within-group variation")


def jc69_distance(p):
    """Corrected substitutions/site under JC69; no finite estimate at saturation."""
    if not _finite_real(p) or not 0<=p<=1: raise ValueError("invalid mismatch proportion")
    return -.75*log1p(-4*p/3) if p<.75 else None

GENOMES=[set("ABCD"),set("ABCE"),set("ABEF"),set("ABFG")]
def project():
    p=pan(GENOMES)
    return dict(n50=nx([8,5,3]),ng50=nx([8,5,3],genome_size=20),
                core=sorted(p["core"]),accessory=sorted(p["accessory"]),
                accumulation=accumulation(GENOMES),jaccard=jaccard(*GENOMES[:2]),
                graph=euler_spell(edges(["ACGTA"],3),"AC"),
                ld=ld([40,10,10,40]),frequency=allele_frequency([0,1,2,None]),
                genotype=max(genotype_likelihood(5,5,.01),key=genotype_likelihood(5,5,.01).get),
                distance=p_distance("ACGT","ACGA"))

if __name__=="__main__":
    print(project())
