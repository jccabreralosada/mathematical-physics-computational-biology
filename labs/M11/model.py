"""Synthetic PBMC teaching model. No real cell data or clinical inference."""
from collections import defaultdict
from math import exp, expm1, log1p, sqrt, isfinite, fsum
from fractions import Fraction
from random import Random
from statistics import mean
from heapq import heappush, heappop
from itertools import count

GENES=('CD3D','CD3E','MS4A1','CD79A','LST1','S100A8','SIM_EFFECT','HOUSE1','HOUSE2','MT-SIM')
MARKERS={'T':(0,1),'B':(2,3),'Mono':(4,5)}
TYPES=tuple(MARKERS)

def finite_number(x):
    """Real int/float inputs, excluding boolean measurements."""
    try:
        return type(x) in (int,float) and isfinite(x)
    except OverflowError:
        return False

def checked_float(x):
    try:
        y=float(x)
    except OverflowError as e:
        raise ValueError('result outside finite float range') from e
    if not isfinite(y) or (x != 0 and y == 0):
        raise ValueError('result outside finite nonzero float range')
    return y

def multiplet(lam):
    if not finite_number(lam) or lam<=0: raise ValueError('positive finite rate required')
    # Series of 1 - lambda/expm1(lambda), avoiding subtracting nearly equal values.
    if lam<1e-3: return lam*(.5-lam/12+lam**3/720)
    return 1-lam/expm1(lam) if lam<700 else 1.

def umi_distinct(m,b):
    if type(m) is not int or type(b) is not int or m<0 or b<1: raise ValueError('invalid counts')
    if not m: return 0.
    if b==1: return 1.
    mf,bf=checked_float(m),checked_float(b)
    return -bf*expm1(mf*log1p(-1/bf))

def captured_proportions(proportions, capture):
    """Conditional type probabilities in an ideal capture model."""
    if not proportions or len(proportions)!=len(capture) or any(not finite_number(x) or not 0<=x<=1 for x in (*proportions,*capture)) or abs(fsum(proportions)-1)>1e-10:
        raise ValueError('valid proportions and capture probabilities required')
    weights=[Fraction(p)*Fraction(q) for p,q in zip(proportions,capture)]
    total=sum(weights)
    if total==0: raise ValueError('no captured population')
    return [float(w/total) for w in weights]

def collision_probability(m,b):
    """Probability of any collision for iid uniform UMI assignment (small fixture)."""
    if type(m) is not int or type(b) is not int or m<0 or b<1:
        raise ValueError('invalid counts')
    if m>b: return 1.
    if m<2: return 0.
    # P(no collision) <= exp(-m(m-1)/(2b)); at exponent >=40
    # the difference from 1 is below half a float ulp at 1.
    if m*(m-1)>=80*b: return 1.
    # For extremely rare collisions, the union bound S exceeds the exact
    # probability by at most S**2/2 (Bonferroni for pair collisions).
    # At S <= 2^-53 this approximation is within float relative resolution.
    rare=Fraction(m*(m-1),2*b)
    if rare<=Fraction(1,2**53): return float(rare)
    if m>1_000_000: raise ValueError('collision teaching calculation exceeds 1000000 draws')
    return -expm1(fsum(log1p(-k/b) for k in range(m)))

def csr_arrays(matrix):
    """Canonical row-wise representation for a small dense count matrix."""
    if not matrix or not matrix[0] or any(len(r)!=len(matrix[0]) for r in matrix):
        raise ValueError('nonempty rectangular matrix required')
    values=[];indices=[];indptr=[0]
    for row in matrix:
        qc(row,())
        for j,x in enumerate(row):
            if x:
                indices.append(j);values.append(x)
        indptr.append(len(values))
    return values,indices,indptr

def ambient_profile(observed,ambient,rho):
    """Exact inversion under a known mixture; rejects impossible profiles."""
    if not observed or len(observed)!=len(ambient) or not finite_number(rho) or not 0<=rho<1 or any(not finite_number(x) or not 0<=x<=1 for x in (*observed,*ambient)) or any(abs(fsum(x)-1)>1e-10 for x in (observed,ambient)):
        raise ValueError('valid distributions and fraction required')
    result=[(p-rho*a)/(1-rho) for p,a in zip(observed,ambient)]
    if any(x< -1e-12 or x>1+1e-12 for x in result):
        raise ValueError('incompatible mixture')
    # Only floating point roundoff at the boundaries is removed.
    return [min(1,max(0,x)) for x in result]

def gaussian_affinities(distances,sigma):
    """One normalized row of t-SNE high-dimensional affinities, no self."""
    if not distances or not finite_number(sigma) or sigma<=0 or any(not finite_number(x) or x<0 for x in distances):
        raise ValueError('finite nonnegative distances and positive scale required')
    # Subtract the smallest squared distance before dividing. Exact represented
    # rationals avoid squared overflow and preserve exact ties in this small row.
    q=[Fraction(x) for x in distances]
    low=min(q); den=2*Fraction(sigma)**2
    gaps=[(x-low)*(x+low)/den for x in q]
    weights=[0. if g>746 else exp(-float(g)) for g in gaps]
    total=fsum(weights)
    return [w/total for w in weights]

def fuzzy_union(u,v):
    if not (finite_number(u) and finite_number(v) and 0<=u<=1 and 0<=v<=1): raise ValueError('memberships must be in [0,1]')
    return u+(1-u)*v

def qc(row,mito=(9,)):
    mito=tuple(mito)  # one pass over finite index iterable
    if not row or any(type(x) is not int or x<0 for x in row): raise ValueError('nonnegative counts required')
    if len(set(mito))!=len(mito) or any(type(i) is not int or not 0<=i<len(row) for i in mito): raise ValueError('mito indexes')
    total=sum(row)
    return total,sum(x>0 for x in row),sum(row[i] for i in mito)/total if total else None

def normalize(row,scale=10000):
    total,_,_=qc(row,())
    if total==0 or not finite_number(scale) or scale<=0: raise ValueError('positive total and scale required')
    return [log1p(float(Fraction(scale)*x/total)) for x in row]

def annotate(row,margin=0.6):
    if len(row)!=len(GENES) or not finite_number(margin) or margin<0: raise ValueError('invalid profile')
    values=normalize(row)
    scores=sorted(((mean(values[i] for i in inds),t) for t,inds in MARKERS.items()),reverse=True)
    gap=scores[0][0]-scores[1][0]
    return (scores[0][1] if gap>=margin and gap>0 else 'unknown'),gap

def poisson(rng,lam):
    if not finite_number(lam) or lam<0 or lam>700:
        raise ValueError('Poisson product sampler requires 0 <= rate <= 700')
    if lam==0: return 0
    p=1.; n=0; limit=exp(-lam)
    while True:
        n+=1; p*=rng.random()
        if p<=limit: return n-1

def fixture(seed=42):
    rng=Random(seed); rows=[]
    for condition in range(2):
        for batch in range(2):
            for replicate in range(3):
                donor=f'D{condition}{batch}{replicate}'
                for typ in TYPES:
                    for cell in range(20):
                        lam=[0.5]*6+[2.,6.,5.,1.]
                        for j in MARKERS[typ]:lam[j]=12.
                        if typ=='T' and condition:lam[6]=8.
                        if batch:lam[8]+=3.
                        counts=[poisson(rng,x) for x in lam]
                        rows.append(dict(donor=donor,condition=condition,batch=batch,truth=typ,
                                         cell=f'{donor}_{typ}_{cell}',counts=counts,artifact='none'))
                for cell in range(2):
                    counts=[1,0,1,0,0,0,0,1,1,18]
                    rows.append(dict(donor=donor,condition=condition,batch=batch,truth='unknown',
                                     cell=f'{donor}_damaged_{cell}',counts=counts,artifact='damaged'))
                counts=[9,9,9,9,0,0,2,5,5,1]
                rows.append(dict(donor=donor,condition=condition,batch=batch,truth='unknown',
                                 cell=f'{donor}_mixed',counts=counts,artifact='mixed'))
    return rows

def retain(row,min_total=12,max_mito=.25):
    if type(min_total) is not int or min_total<0 or not finite_number(max_mito) or not 0<=max_mito<=1:
        raise ValueError('invalid QC thresholds')
    total,_,mito=qc(row)
    return total>=min_total and mito is not None and mito<=max_mito

def pseudobulk(rows):
    acc=defaultdict(lambda:[0]*len(GENES)); cells=set()
    for r in rows:
        if r['cell'] in cells: raise ValueError('duplicate cell')
        cells.add(r['cell']); x=r['counts']; qc(x)
        if len(x)!=len(GENES): raise ValueError('gene dimension')
        key=(r['donor'],r['label'])
        for j,v in enumerate(x): acc[key][j]+=v
    return dict(acc)

def modularity(edges,labels,gamma=1):
    if not finite_number(gamma) or gamma<0: raise ValueError('nonnegative finite resolution required')
    degree=defaultdict(int); edges=[tuple(e) for e in edges]
    if not edges or len({frozenset(e) for e in edges})!=len(edges) or any(a==b or a not in labels or b not in labels for a,b in edges): raise ValueError('simple graph required')
    for a,b in edges: degree[a]+=1; degree[b]+=1
    m=len(edges)
    internal=defaultdict(int); volumes=defaultdict(int)
    for a,b in edges:
        if labels[a]==labels[b]:internal[labels[a]]+=1
    for node,k in degree.items():volumes[labels[node]]+=k
    return sum(internal[c]/m-gamma*(v/(2*m))**2 for c,v in volumes.items())

def proportion_summary(counts):
    """Donor-macro and cell-pool proportions; undefined donors are rejected."""
    counts=list(counts)
    if not counts or any(type(k) is not int or type(n) is not int or not 0<=k<=n or n==0 for k,n in counts):
        raise ValueError('positive donor totals and compatible integer counts required')
    return mean(k/n for k,n in counts),sum(k for k,n in counts)/sum(n for k,n in counts)

def design_effect(m,rho):
    """Equal cluster sizes and nonnegative exchangeable intraclass correlation."""
    if type(m) is not int or m<1 or not finite_number(rho) or not 0<=rho<=1: raise ValueError('invalid size or correlation')
    return checked_float(1+(m-1)*Fraction(rho))

def annotation_metrics(total,accepted,correct):
    """Coverage, conditional accuracy (undefined if no labels), overall correct."""
    if any(type(x) is not int for x in (total,accepted,correct)) or not 0<=correct<=accepted<=total or total<1:
        raise ValueError('invalid evaluation counts')
    return accepted/total,correct/accepted if accepted else None,correct/total

def distances(edges,root,nodes=()):
    """Nonnegative undirected path costs, with optional explicit isolated nodes."""
    graph=defaultdict(list,{node:[] for node in nodes})
    for a,b,w in edges:
        if not finite_number(w) or w<0:raise ValueError('nonnegative finite distances required')
        w=Fraction(w)
        graph[a].append((b,w));graph[b].append((a,w))
    if root not in graph: raise ValueError('root missing')
    d={a:float('inf') for a in graph};d[root]=0;counter=count();h=[(0,next(counter),root)]
    while h:
        x,_,a=heappop(h)
        if x!=d[a]:continue
        for b,w in graph[a]:
            if x+w<d[b]:d[b]=x+w;heappush(h,(x+w,next(counter),b))
    return {a:checked_float(v) if v!=float('inf') else v for a,v in d.items()}

def velocity_spliced(unspliced,spliced,beta,gamma):
    """One-gene ideal kinetic rate, not a fitted RNA velocity algorithm."""
    if any(not finite_number(x) or x<0 for x in (unspliced,spliced,beta,gamma)):
        raise ValueError('nonnegative finite amounts and rates required')
    return checked_float(Fraction(beta)*Fraction(unspliced)-Fraction(gamma)*Fraction(spliced))

def bound_fraction(ligand,kd):
    """Ideal one-to-one occupancy for free ligand and positive dissociation constant."""
    if not finite_number(ligand) or ligand<0 or not finite_number(kd) or kd<=0:
        raise ValueError('nonnegative free ligand and positive Kd required')
    return float(Fraction(ligand)/(Fraction(ligand)+Fraction(kd)))

def donor_lr_scores(pairs):
    """Scores within donor; product of across-donor means is a comparison, not inference."""
    pairs=list(pairs)
    if not pairs or any(len(pair)!=2 for pair in pairs):raise ValueError('paired donors required')
    if any(not finite_number(x) or x<0 for pair in pairs for x in pair):
        raise ValueError('nonnegative finite expression required')
    pairs=[(Fraction(a),Fraction(b)) for a,b in pairs]
    scores=[a*b for a,b in pairs]
    return [checked_float(s) for s in scores],checked_float(mean(scores)),checked_float(mean(a for a,b in pairs)*mean(b for a,b in pairs))

def project(seed=42,min_total=12,max_mito=.25,margin=.6):
    if type(min_total) is not int or min_total<0 or not finite_number(max_mito) or not 0<=max_mito<=1 or not finite_number(margin) or margin<0:
        raise ValueError('invalid QC or annotation thresholds')
    all_rows=fixture(seed); rows=[]
    donor_qc={d:{'input':0,'retained':0} for d in sorted({r['donor'] for r in all_rows})}
    for r in all_rows: donor_qc[r['donor']]['input']+=1
    for r in all_rows:
        if retain(r['counts'],min_total,max_mito):
            label,gap=annotate(r['counts'],margin)
            rows.append(dict(r,label=label,margin=gap))
            donor_qc[r['donor']]['retained']+=1
    pb=pseudobulk(rows)
    before=[sum(r['counts'][i] for r in rows) for i in range(len(GENES))]
    after=[sum(v[i] for v in pb.values()) for i in range(len(GENES))]
    assert before==after
    proportions={d:{c:sum(r['label']==c for r in rows if r['donor']==d)/sum(r['donor']==d for r in rows) for c in (*TYPES,'unknown')} for d in sorted({r['donor'] for r in rows})}
    normal=[r['label']==r['truth'] for r in rows if r['artifact']=='none']
    summary={'raw':len(all_rows),'retained':len(rows),'donors':len(proportions),'unknown':sum(r['label']=='unknown' for r in rows),
             'input_donors':len(donor_qc),'zero_retained_donors':[d for d,v in donor_qc.items() if not v['retained']],
             'donor_qc':donor_qc,'normal_accuracy':mean(normal) if normal else None,
             'pseudobulk_groups':len(pb),'conserved':before==after}
    effects={}
    for c in TYPES:
        vals={g:[v[6]/sum(v) for (d,t),v in pb.items() if d.startswith('D'+str(g)) and t==c] for g in (0,1)}
        effects[c]=mean(vals[1])-mean(vals[0]) if all(vals.values()) else None
    return summary,rows,pb,proportions,effects

def scientific(rows):
    """Actual PCA and kNN; no claim to Leiden, UMAP or an integration algorithm."""
    if len(rows)<11: raise ValueError('PCA/kNN fixture requires at least 11 retained cells')
    if any(len(r['counts'])!=len(GENES) for r in rows): raise ValueError('gene dimension')
    for r in rows:
        qc(r['counts'])
    # A nonnegative grand total bounds all row/column/subset sums used by
    # CSR and the notebook; per-element checks alone miss accumulator overflow.
    if sum(sum(r['counts']) for r in rows)>2**63-1: raise ValueError('CSR int64 sum range exceeded')
    import numpy as np
    from scipy.sparse import csr_matrix
    from sklearn.decomposition import PCA
    from sklearn.neighbors import NearestNeighbors
    x=csr_matrix([r['counts'] for r in rows],dtype=np.int64)
    y=np.array([normalize(r['counts']) for r in rows])
    coords=PCA(n_components=3,svd_solver='full').fit_transform(y)
    inds=NearestNeighbors(n_neighbors=11).fit(coords).kneighbors(coords,return_distance=False)
    edges={tuple(sorted((i,j))) for i,lst in enumerate(inds) for j in [int(v) for v in lst if i!=v][:10]}
    assert x.shape==(len(rows),len(GENES))
    return x,y,coords,edges
if __name__=='__main__':
    summary,_,_,_,effects=project()
    print(summary);print(effects)
