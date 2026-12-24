"""M05 educational functions, Python standard library; synthetic data only."""
import math
import random
import statistics as st
from itertools import combinations

def dot(x,y):
    if len(x)!=len(y): raise ValueError("dimensions")
    return math.fsum(a*b for a,b in zip(x,y))

def projection(x,v):
    norm=dot(v,v)
    if norm<=0: raise ValueError("zero direction")
    a=dot(x,v)/norm
    return [a*z for z in v]

def covariance(x,y):
    if len(x)!=len(y) or len(x)<2: raise ValueError("length")
    a,b=st.mean(x),st.mean(y)
    return math.fsum((u-a)*(v-b) for u,v in zip(x,y))/(len(x)-1)

def bayes(prior,sensitivity,false_positive):
    if not all(0<=x<=1 for x in (prior,sensitivity,false_positive)): raise ValueError("probability")
    num=prior*sensitivity
    den=num+(1-prior)*false_positive
    if not den: raise ValueError("conditioning on impossible event")
    return num/den

def binomial(n,k,p):
    if not isinstance(n,int) or n<0 or not 0<=p<=1: raise ValueError("parameters")
    if not isinstance(k,int) or not 0<=k<=n: return 0.
    return math.comb(n,k)*p**k*(1-p)**(n-k)

def poisson(k,lam):
    if not math.isfinite(lam) or lam<0: raise ValueError("rate")
    if not isinstance(k,int) or k<0: return 0.
    if lam==0: return float(k==0)
    return math.exp(k*math.log(lam)-lam-math.lgamma(k+1))

def negbin(k,mu,r):
    if not math.isfinite(mu) or not math.isfinite(r) or mu<0 or r<=0: raise ValueError("parameters")
    if not isinstance(k,int) or k<0: return 0.
    if mu==0: return float(k==0)
    p=r/(r+mu)
    return math.exp(math.lgamma(k+r)-math.lgamma(r)-math.lgamma(k+1)+r*math.log(p)+k*math.log(mu/(r+mu)))

def normal_cdf(z): return .5*math.erfc(-z/math.sqrt(2))
def normal_p(z): return math.erfc(abs(z)/math.sqrt(2))

def z_interval(mean,sigma,n,z=1.959963984540054):
    if sigma<=0 or n<=0 or z<0: raise ValueError("parameters")
    margin=z*sigma/math.sqrt(n)
    return mean-margin,mean+margin

def wilson(k,n,z=1.959963984540054):
    if not isinstance(n,int) or not isinstance(k,int) or not 0<=k<=n or n<=0 or z<0: raise ValueError("parameters")
    p=k/n; den=1+z*z/n
    center=(p+z*z/(2*n))/den
    margin=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return max(0,center-margin),min(1,center+margin)

def permutation_p(values,first):
    """Exact two-sided equal-label assignment test for small input."""
    n=len(values); k=len(first)
    if not 0<k<n or len(set(first))!=k or not all(0<=i<n for i in first): raise ValueError("groups")
    def diff(group):
        chosen=set(group)
        return abs(st.mean(values[i] for i in chosen)-st.mean(values[i] for i in range(n) if i not in chosen))
    obs=diff(first)
    perms=list(combinations(range(n),k))
    return sum(diff(c)>=obs-1e-12 for c in perms)/len(perms)

def ols(x,y):
    if len(x)!=len(y) or len(x)<2: raise ValueError("length")
    a,b=st.mean(x),st.mean(y)
    den=math.fsum((u-a)**2 for u in x)
    if den==0: raise ValueError("constant predictor")
    slope=math.fsum((u-a)*(v-b) for u,v in zip(x,y))/den
    intercept=b-slope*a
    e=[v-intercept-slope*u for u,v in zip(x,y)]
    return intercept,slope,e

def bh(pvalues,q=.05):
    if not 0<=q<=1 or not all(math.isfinite(p) and 0<=p<=1 for p in pvalues): raise ValueError("p values")
    m=len(pvalues)
    order=sorted(range(m),key=lambda i:pvalues[i])
    adjusted=[0.]*m; bound=1.
    for j in range(m,0,-1):
        i=order[j-1];bound=min(bound,m*pvalues[i]/j);adjusted[i]=bound
    return adjusted,[v<=q for v in adjusted]

def eig2(a,b,d):
    """Symmetric [[a,b],[b,d]], ordered eigenvalues and orthonormal axes."""
    gap=math.hypot(a-d,2*b)
    l1=(a+d+gap)/2;l2=(a+d-gap)/2
    theta=.5*math.atan2(2*b,a-d) if gap else 0.
    c,s=math.cos(theta),math.sin(theta)
    return (l1,l2),((c,s),(-s,c))

def pca2(rows):
    if len(rows)<2 or any(len(r)!=2 for r in rows):raise ValueError("shape")
    x,y=zip(*rows);means=(st.mean(x),st.mean(y))
    vals,axes=eig2(covariance(x,x),covariance(x,y),covariance(y,y))
    scores=[tuple(dot((r[0]-means[0],r[1]-means[1]),v) for v in axes) for r in rows]
    return means,vals,axes,scores

def kmeans(points,centroids,max_iter=100):
    """Lloyd with explicit empty-cluster failure, deterministic tie resolution."""
    if not points or not centroids or max_iter<1 or any(len(x)!=len(points[0]) for x in list(points)+list(centroids)):raise ValueError("shape")
    centers=[tuple(c) for c in centroids];history=[];old=None
    def dist(x,y):return math.fsum((a-b)**2 for a,b in zip(x,y))
    for _ in range(max_iter):
        labs=[min(range(len(centers)),key=lambda j:dist(p,centers[j])) for p in points]
        groups=[[p for p,l in zip(points,labs) if l==j] for j in range(len(centers))]
        if any(not g for g in groups):raise ValueError("empty cluster; change initialization")
        centers=[tuple(st.mean(v) for v in zip(*g)) for g in groups]
        history.append(math.fsum(dist(p,centers[l]) for p,l in zip(points,labs)))
        if labs==old:return labs,centers,history
        old=labs
    raise RuntimeError("iteration limit")

def power(n,delta,sigma=1.,critical=1.959963984540054):
    if n<=0 or sigma<=0:raise ValueError("parameters")
    shift=delta/(sigma*math.sqrt(2/n))
    return normal_cdf(-critical-shift)+normal_cdf(shift-critical)

def realization(n=16,delta=1.,gamma=.5,confounded=False,seed=5):
    """One explicit balanced or confounded synthetic two-group study, one feature."""
    if n<2 or n%2:raise ValueError("even n")
    rng=random.Random(seed)
    rows=[]
    for t in (0,1):
        for i in range(n):
            b=t if confounded else i%2
            rows.append((t,b,delta*t+gamma*b+rng.gauss(0,1)))
    return rows

def simulate(n=16,m=100,m1=20,delta=1.,sigma=1.,q=.05,reps=500,rho=0.,gamma=0.,confounded=False,seed=2026):
    """Difference-level equivalent Gaussian contrasts; known sigma, two groups.
    gamma is a common additive batch effect; ignored in balanced design (cancels).
    Under confounding, the null about delta is not the null of total difference.
    """
    if n<2 or n%2 or not 0<m or not 0<=m1<=m or sigma<=0 or not 0<=rho<=1 or reps<2 or not 0<q<1:raise ValueError("scenario")
    rng=random.Random(seed); se=sigma*math.sqrt(2/n)
    output={k:{"fdp":[],"fwer":[],"power":[],"r":[]} for k in ("raw","bonferroni","bh")}
    for _ in range(reps):
        shared=rng.gauss(0,1)
        z=[((delta if i<m1 else 0)+(gamma if confounded else 0))/se+math.sqrt(rho)*shared+math.sqrt(1-rho)*rng.gauss(0,1) for i in range(m)]
        ps=[normal_p(v) for v in z]; _,br=bh(ps,q)
        for name,reject in (("raw",[p<=q for p in ps]),("bonferroni",[p<=q/m for p in ps]),("bh",br)):
            r=sum(reject); s=sum(reject[:m1]);v=r-s
            out=output[name];out["fdp"].append(v/max(r,1));out["fwer"].append(float(v>0));out["r"].append(r)
            if m1:out["power"].append(s/m1)
    return {method:{key:(st.mean(vals),st.stdev(vals)/math.sqrt(reps)) if vals else None for key,vals in out.items()} for method,out in output.items()}

def collision_probability(n, m=365):
    """Probability of any repeated code, iid discrete uniform, stable complement."""
    if type(n) is not int or type(m) is not int or n < 0 or m < 1:
        raise ValueError("nonnegative integer n, positive integer m")
    if n <= 1:
        return 0.0
    if n > m:
        return 1.0
    return -math.expm1(math.fsum(math.log1p(-k/m) for k in range(1,n)))

def collision_trial(n, m, rng):
    """One independent trial; stop at first duplicate, not a count of pairs."""
    seen = set()
    for _ in range(n):
        code = rng.randrange(m)
        if code in seen:
            return 1
        seen.add(code)
    return 0

def collision_mc(n, m=365, reps=10000, seed=2026, batch=1000):
    """Accumulate hits in batches; retain neither trials nor draws."""
    exact = collision_probability(n,m)
    if type(reps) is not int or type(batch) is not int or reps < 1 or batch < 1:
        raise ValueError("positive integer reps and batch")
    rng = random.Random(seed)
    hits = 0
    for start in range(0,reps,batch):
        b = min(batch,reps-start)
        if n <= 1:
            continue
        if n > m:
            hits += b
        else:
            hits += sum(collision_trial(n,m,rng) for _ in range(b))
    p = hits/reps
    return {"n":n,"m":m,"reps":reps,"hits":hits,"estimate":p,"exact":exact,
            "se":math.sqrt(p*(1-p)/reps),"lo":wilson(hits,reps)[0],
            "hi":wilson(hits,reps)[1],"seed":seed,"batch":batch}

def collision_curve(sizes=(0,5,10,15,20,23,30,40,50,60), m=365, reps=10000, seed=2026, batch=1000):
    """Each point uses a separate deterministic seed; not a simultaneous band."""
    return [collision_mc(n,m,reps,seed+i,batch) for i,n in enumerate(sizes)]

def poisson_rate(counts, exposures):
    """MLE and plug-in SE for independent Poisson(s_i * rate), known s_i > 0."""
    if not counts or len(counts) != len(exposures):
        raise ValueError("length")
    if any(type(k) is not int or k < 0 for k in counts):
        raise ValueError("nonnegative integer counts")
    if any(not math.isfinite(s) or s <= 0 for s in exposures):
        raise ValueError("positive finite exposures")
    exposure = math.fsum(exposures)
    rate = sum(counts)/exposure
    return rate, math.sqrt(rate/exposure)

def binomial_interval_coverage(n, p, method="wilson", z=1.959963984540054):
    """Exact repeated-sample coverage of a nominal Wilson or Wald procedure."""
    if type(n) is not int or n < 1 or not 0 <= p <= 1 or not math.isfinite(z) or z <= 0:
        raise ValueError("parameters")
    if method not in ("wilson", "wald"):
        raise ValueError("method")
    masses = []
    for k in range(n+1):
        phat = k/n
        if method == "wilson":
            lo,hi = wilson(k,n,z)
        else:
            margin = z*math.sqrt(phat*(1-phat)/n)
            lo,hi = phat-margin,phat+margin
        if lo <= p <= hi:
            masses.append(binomial(n,k,p))
    return math.fsum(masses)

def paired_randomization_p(differences):
    """Exact two-sided absolute sum under independently randomized pair labels."""
    from itertools import product
    n = len(differences)
    if not 1 <= n <= 20 or any(not math.isfinite(x) for x in differences):
        raise ValueError("1 to 20 finite pair differences")
    obs = abs(math.fsum(differences))
    extreme = sum(abs(math.fsum(s*d for s,d in zip(signs,differences))) >= obs
                  for signs in product((-1,1), repeat=n))
    return extreme, 2**n, extreme/2**n

def binary_adjusted_ols(y, treatment, batch):
    """Two binary predictors + intercept, via residualization within batch."""
    if not y or len(y)!=len(treatment) or len(y)!=len(batch):
        raise ValueError("dimensions")
    if not all(math.isfinite(v) for v in y) or set(treatment)!={0,1} or set(batch)!={0,1}:
        raise ValueError("finite response, both levels required")
    ymean={b:st.mean(v for v,w in zip(y,batch) if w==b) for b in (0,1)}
    tmean={b:st.mean(v for v,w in zip(treatment,batch) if w==b) for b in (0,1)}
    yt=[v-ymean[b] for v,b in zip(y,batch)]
    tt=[v-tmean[b] for v,b in zip(treatment,batch)]
    denom=dot(tt,tt)
    if denom==0:
        raise ValueError("confounded design")
    slope=dot(tt,yt)/denom
    intercept=ymean[0]-slope*tmean[0]
    bcoef=ymean[1]-slope*tmean[1]-intercept
    errors=[v-intercept-slope*t-bcoef*b for v,t,b in zip(y,treatment,batch)]
    sse=dot(errors,errors)
    se=math.sqrt(sse/(len(y)-3)/denom) if len(y)>3 else None
    return intercept,slope,bcoef,sse,se

def multiplicity(pvalues, alpha=.05):
    """Indices of rejections for four procedures, given valid p-values."""
    adj,bhrej=bh(pvalues,alpha)
    m=len(pvalues)
    if m==0:
        return {name:[] for name in ("bonferroni","holm","bh","by")}
    bonf=[i for i,p in enumerate(pvalues) if p<=alpha/m]
    order=sorted(range(m),key=lambda i:pvalues[i])
    holm=[]
    for j,i in enumerate(order):
        if pvalues[i]>alpha/(m-j):
            break
        holm.append(i)
    harmonic=math.fsum(1/j for j in range(1,m+1))
    _,byrej=bh(pvalues,alpha/harmonic)
    return {"bonferroni":bonf,"holm":sorted(holm),
            "bh":[i for i,v in enumerate(bhrej) if v],
            "by":[i for i,v in enumerate(byrej) if v]}

def partition_sse(rows, labels):
    """Within-group sum of squared Euclidean distances, nonempty groups."""
    if not rows or not rows[0] or len(rows)!=len(labels):
        raise ValueError("dimensions")
    d=len(rows[0])
    if any(len(row)!=d or not all(math.isfinite(v) for v in row) for row in rows):
        raise ValueError("finite rectangular data")
    groups={}
    for row,label in zip(rows,labels):
        groups.setdefault(label,[]).append(row)
    total=0.
    for group in groups.values():
        centroid=[st.mean(col) for col in zip(*group)]
        total+=math.fsum((v-c)**2 for row in group for v,c in zip(row,centroid))
    return total

def bipartition_optimum(rows):
    """Exact tiny-data control; first row assigned group 0, no empty groups."""
    from itertools import product
    if not 2<=len(rows)<=16:
        raise ValueError("2 to 16 observations")
    candidates=[(partition_sse(rows,(0,)+rest),(0,)+rest)
                for rest in product((0,1),repeat=len(rows)-1) if any(rest)]
    return min(candidates)
