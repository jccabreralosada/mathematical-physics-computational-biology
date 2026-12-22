"""Synthetic PBMC teaching model. No real cell data or clinical inference."""
from collections import defaultdict
from math import exp, expm1, log1p, sqrt, isfinite
from random import Random
from statistics import mean
from heapq import heappush, heappop

GENES=('CD3D','CD3E','MS4A1','CD79A','LST1','S100A8','SIM_EFFECT','HOUSE1','HOUSE2','MT-SIM')
MARKERS={'T':(0,1),'B':(2,3),'Mono':(4,5)}
TYPES=tuple(MARKERS)

def multiplet(lam):
    if not isfinite(lam) or lam<=0: raise ValueError('positive rate required')
    return 1-lam/expm1(lam) if lam<700 else 1.

def umi_distinct(m,b):
    if type(m) is not int or type(b) is not int or m<0 or b<1: raise ValueError('invalid counts')
    return b*(1-(1-1/b)**m)

def qc(row,mito=(9,)):
    if not row or any(type(x) is not int or x<0 for x in row): raise ValueError('nonnegative counts required')
    if len(set(mito))!=len(mito) or any(not 0<=i<len(row) for i in mito): raise ValueError('mito indexes')
    total=sum(row)
    return total,sum(x>0 for x in row),sum(row[i] for i in mito)/total if total else None

def normalize(row,scale=10000):
    total,_,_=qc(row,())
    if total==0 or not isfinite(scale) or scale<=0: raise ValueError('positive total and scale required')
    return [log1p(scale*x/total) for x in row]

def annotate(row,margin=0.6):
    if len(row)!=len(GENES) or margin<0: raise ValueError('invalid profile')
    values=normalize(row)
    scores=sorted(((mean(values[i] for i in inds),t) for t,inds in MARKERS.items()),reverse=True)
    gap=scores[0][0]-scores[1][0]
    return (scores[0][1] if gap>=margin and gap>0 else 'unknown'),gap

def poisson(rng,lam):
    p=1.; n=0; limit=exp(-lam)
    while p>limit:
        n+=1; p*=rng.random()
    return n-1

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
    degree=defaultdict(int); edges=[tuple(e) for e in edges]
    if not edges or len({frozenset(e) for e in edges})!=len(edges) or any(a==b or a not in labels or b not in labels for a,b in edges): raise ValueError('simple graph required')
    for a,b in edges: degree[a]+=1; degree[b]+=1
    m=len(edges)
    internal=defaultdict(int); volumes=defaultdict(int)
    for a,b in edges:
        if labels[a]==labels[b]:internal[labels[a]]+=1
    for node,k in degree.items():volumes[labels[node]]+=k
    return sum(internal[c]/m-gamma*(v/(2*m))**2 for c,v in volumes.items())

def distances(edges,root):
    graph=defaultdict(list)
    for a,b,w in edges:
        if not isfinite(w) or w<0:raise ValueError('nonnegative distances required')
        graph[a].append((b,w));graph[b].append((a,w))
    if root not in graph: raise ValueError('root missing')
    d={a:float('inf') for a in graph};d[root]=0;h=[(0,root)]
    while h:
        x,a=heappop(h)
        if x!=d[a]:continue
        for b,w in graph[a]:
            if x+w<d[b]:d[b]=x+w;heappush(h,(x+w,b))
    return d

def project(seed=42,min_total=12,max_mito=.25,margin=.6):
    all_rows=fixture(seed); rows=[]
    for r in all_rows:
        if retain(r['counts'],min_total,max_mito):
            label,gap=annotate(r['counts'],margin)
            rows.append(dict(r,label=label,margin=gap))
    pb=pseudobulk(rows)
    before=[sum(r['counts'][i] for r in rows) for i in range(len(GENES))]
    after=[sum(v[i] for v in pb.values()) for i in range(len(GENES))]
    assert before==after
    proportions={d:{c:sum(r['label']==c for r in rows if r['donor']==d)/sum(r['donor']==d for r in rows) for c in (*TYPES,'unknown')} for d in sorted({r['donor'] for r in rows})}
    summary={'raw':len(all_rows),'retained':len(rows),'donors':len(proportions),'unknown':sum(r['label']=='unknown' for r in rows),
             'normal_accuracy':mean(r['label']==r['truth'] for r in rows if r['artifact']=='none'),
             'pseudobulk_groups':len(pb),'conserved':before==after}
    effects={}
    for c in TYPES:
        vals={g:[v[6]/sum(v) for (d,t),v in pb.items() if d.startswith('D'+str(g)) and t==c] for g in (0,1)}
        effects[c]=mean(vals[1])-mean(vals[0]) if all(vals.values()) else None
    return summary,rows,pb,proportions,effects

def scientific(rows):
    """Actual PCA and kNN; no claim to Leiden, UMAP or an integration algorithm."""
    import numpy as np
    from scipy.sparse import csr_matrix
    from sklearn.decomposition import PCA
    from sklearn.neighbors import NearestNeighbors
    x=csr_matrix([r['counts'] for r in rows],dtype=np.int64)
    y=np.array([normalize(r['counts']) for r in rows])
    coords=PCA(n_components=3,svd_solver='full').fit_transform(y)
    inds=NearestNeighbors(n_neighbors=11).fit(coords).kneighbors(coords,return_distance=False)
    edges={tuple(sorted((i,int(j)))) for i,lst in enumerate(inds) for j in lst if i!=j}
    assert x.shape==(len(rows),len(GENES))
    return x,y,coords,edges
if __name__=='__main__':
    summary,_,_,_,effects=project()
    print(summary);print(effects)
