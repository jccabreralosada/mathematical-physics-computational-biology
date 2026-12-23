"""Small synthetic, offline models; not a production genome analysis pipeline."""
from collections import Counter
from itertools import combinations, permutations
from math import log, log1p, sqrt

def kmers(seq,k):
    if not 2 <= k <= len(seq) or set(seq)-set("ACGT"):
        raise ValueError("invalid DNA or k")
    return [seq[i:i+k] for i in range(len(seq)-k+1)]

def edges(reads,k):
    return Counter((w[:-1],w[1:]) for r in reads for w in kmers(r,k))

def spell(words):
    if not words or any(a[1:] != b[:-1] for a,b in zip(words,words[1:])):
        raise ValueError("non-overlapping path")
    return words[0]+''.join(w[-1] for w in words[1:])

def euler_spell(graph,start):
    """Hierholzer on a *known* multiset of edge multiplicities, not raw read counts."""
    if not graph or any(n<=0 or len(u)!=len(v) or u[1:]!=v[:-1] for (u,v),n in graph.items()):
        raise ValueError("invalid graph")
    counts=Counter(graph); stack=[start]; out=[]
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
    if not lengths or any(x<=0 for x in lengths) or not 0<fraction<=1:
        raise ValueError("invalid lengths/fraction")
    total=sum(lengths) if genome_size is None else genome_size
    if total<=0: raise ValueError("invalid genome size")
    acc=0
    for length in sorted(lengths,reverse=True):
        acc+=length
        if acc>=fraction*total: return length
    return None

def gff_to_bed(start,end):
    if not 1<=start<=end: raise ValueError("invalid closed interval")
    return start-1,end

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
    if min(ref,alt)<0 or not 0<error<.5: raise ValueError("invalid counts/error")
    # Binary observation simplification; symmetric error between two alleles.
    return {g:ref*log(1-p)+alt*log(p) for g,p in [('0/0',error),('0/1',.5),('1/1',1-error)]}

def allele_frequency(genotypes):
    called=[g for g in genotypes if g is not None]
    if not called or any(g not in (0,1,2) for g in called): raise ValueError("invalid diploid dosage")
    return sum(called)/(2*len(called))

def ld(haps):
    if len(haps)!=4 or any(n<0 for n in haps) or not sum(haps):
        raise ValueError("counts AB,Ab,aB,ab required")
    ab,Ab,aB,small=haps; n=sum(haps)
    pa=(ab+Ab)/n; pb=(ab+aB)/n; d=ab/n-pa*pb
    den=pa*(1-pa)*pb*(1-pb)
    return d,d*d/den if den else None

def slope(x,y):
    if len(x)!=len(y) or len(x)<2: raise ValueError("paired values required")
    mx=sum(x)/len(x); my=sum(y)/len(y)
    den=sum((v-mx)**2 for v in x)
    if not den: raise ValueError("constant predictor")
    return sum((a-mx)*(b-my) for a,b in zip(x,y))/den

def p_distance(a,b):
    if len(a)!=len(b): raise ValueError("aligned sequences required")
    pairs=[(x,y) for x,y in zip(a,b) if x in "ACGT" and y in "ACGT"]
    if not pairs: raise ValueError("no comparable sites")
    return sum(x!=y for x,y in pairs)/len(pairs)

def allele_frequency_bounds(genotypes):
    """Worst-case ALT bounds, assuming diploidy even for missing calls."""
    if not genotypes or any(g not in (0,1,2,None) for g in genotypes):
        raise ValueError("invalid diploid dosage")
    alt=sum(g for g in genotypes if g is not None)
    missing=genotypes.count(None)
    return alt/(2*len(genotypes)), (alt+2*missing)/(2*len(genotypes))

def within_group_slope(x,y,groups):
    """Slope after removing group means; no inferential p-values."""
    if len(x)!=len(y) or len(x)!=len(groups) or len(x)<2:
        raise ValueError("paired group data required")
    dx=[]; dy=[]
    for group in dict.fromkeys(groups):
        indices=[i for i,g in enumerate(groups) if g==group]
        mx=sum(x[i] for i in indices)/len(indices)
        my=sum(y[i] for i in indices)/len(indices)
        dx.extend(x[i]-mx for i in indices)
        dy.extend(y[i]-my for i in indices)
    den=sum(a*a for a in dx)
    if not den: raise ValueError("no within-group variation")
    return sum(a*b for a,b in zip(dx,dy))/den

def jc69_distance(p):
    """Corrected substitutions/site under JC69; no finite estimate at saturation."""
    if not 0<=p<=1: raise ValueError("invalid mismatch proportion")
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
