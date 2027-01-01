"""M04 reproducible mathematical models; no biological experiments."""
from math import exp, expm1, log, log1p, sqrt, isfinite
from random import Random
from fractions import Fraction
from decimal import Decimal, localcontext

def _finite(*xs):
    try:
        ok=all(type(x) in (int,float) and isfinite(x) for x in xs)
    except OverflowError:
        ok=False
    if not ok: raise ValueError("Finite real inputs required")

def _float(q):
    try:
        y=float(q)
    except OverflowError as exc:
        raise ValueError("Result outside floating-point range") from exc
    if not isfinite(y): raise ValueError("Result outside floating-point range")
    return y

def _dec(q):
    return Decimal(q.numerator)/Decimal(q.denominator)

def _decay(q):
    """Complementary survival and exit weights for nonnegative exact exposure."""
    if q==0: return Fraction(1),Fraction(0)
    if q>1500: return Fraction(0),Fraction(1)
    x=float(q)
    if x<=.5:
        lost=Fraction(-expm1(-x)) if x>=1e-300 else q
        return 1-lost,lost
    if x>700:
        with localcontext() as ctx:
            ctx.prec=80
            survive=Fraction((-_dec(q)).exp())
    else:
        survive=Fraction(exp(-x))
    return survive,1-survive

def _log_ratio(a,b):
    q=(a-b)/b
    if abs(q)<=Fraction(1,2):
        return log1p(float(q))
    # Compute on exact quotient to avoid overflow/underflow in the ratio.
    ratio=a/b
    return log(ratio.numerator)-log(ratio.denominator)


def prob(p):
    if not 0 <= p <= 1:
        raise ValueError("Probability outside [0,1]")
    return p

def allele_frequency(aa_major, hetero, aa_minor):
    counts = (aa_major, hetero, aa_minor)
    if any(type(x) != int or x < 0 for x in counts) or not sum(counts):
        raise ValueError("Nonnegative integer counts, positive total")
    return (2*aa_major + hetero)/(2*sum(counts))

def hardy(p):
    q = 1-prob(p)
    return p*p, 2*p*q, q*q

def selection(p, wAA, wAa, waa):
    _finite(p,wAA,wAa,waa)
    prob(p)
    if min(wAA,wAa,waa)<0: raise ValueError("Negative fitness")
    p=Fraction(p);q=1-p
    a=p*p*Fraction(wAA);b=2*p*q*Fraction(wAa);c=q*q*Fraction(waa)
    total=a+b+c
    if not total: raise ValueError("Zero mean fitness")
    return _float((a+b/2)/total)

def mutation(p,u,v):
    return prob(p)*(1-prob(u))+(1-p)*prob(v)

def migration(p,source,m):
    return (1-prob(m))*prob(p)+m*prob(source)

def drift(p,N,steps,seed):
    if type(N)!=int or N<=0 or type(steps)!=int or steps<0:
        raise ValueError("Positive integer N and nonnegative steps")
    rng=Random(seed); out=[prob(p)]
    for _ in range(steps):
        p=sum(rng.random()<p for _ in range(2*N))/(2*N)
        out.append(p)
    return out

def expected_heterozygosity(p,N,t):
    if N<=0 or t<0:
        raise ValueError("N and time")
    return 2*prob(p)*(1-p)*(1-1/(2*N))**t

def fst(ps):
    if not ps: raise ValueError("Empty groups")
    _finite(*ps)
    values=[Fraction(prob(p)) for p in ps]
    mean=sum(values)/len(values)
    ht=2*mean*(1-mean)
    if ht==0: raise ValueError("No total diversity")
    variance=sum((p-mean)**2 for p in values)/len(values)
    return _float(2*variance/ht)

def hamming(a,b):
    if not a or len(a)!=len(b):
        raise ValueError("Equal, positive lengths required")
    return sum(x!=y for x,y in zip(a,b))

def jc(p):
    _finite(p)
    if not 0<=p<.75: raise ValueError("Jukes-Cantor domain [0,.75)")
    q=Fraction(p)*4/3
    return -.75*log1p(-float(q)) if q<=Fraction(1,2) else -.75*_log_ratio(1-q,Fraction(1))

def align(a,b,match=1,mismatch=-1,gap=-2):
    """Global alignment; tie order diagonal, up, left. Linear gap cost."""
    if '-' in a or '-' in b: raise ValueError("Unaligned strings expected")
    m,n=len(a),len(b)
    f=[[0]*(n+1) for _ in range(m+1)]
    for i in range(m+1): f[i][0]=i*gap
    for j in range(n+1): f[0][j]=j*gap
    for i in range(1,m+1):
        for j in range(1,n+1):
            f[i][j]=max(f[i-1][j-1]+(match if a[i-1]==b[j-1] else mismatch),f[i-1][j]+gap,f[i][j-1]+gap)
    x=[];y=[];i=m;j=n
    while i or j:
        if i and j and f[i][j]==f[i-1][j-1]+(match if a[i-1]==b[j-1] else mismatch):
            x.append(a[i-1]); y.append(b[j-1]); i-=1;j-=1
        elif i and f[i][j]==f[i-1][j]+gap:
            x.append(a[i-1]);y.append('-');i-=1
        else:
            x.append('-');y.append(b[j-1]);j-=1
    return f[m][n],''.join(reversed(x)),''.join(reversed(y))

def upgma(labels, matrix):
    """Return Newick tree and joins; matrix should describe pair distances."""
    n=len(labels)
    if not n or len(set(labels))!=n or any(not s.isalnum() for s in labels):
        raise ValueError("Unique alphanumeric labels")
    if len(matrix)!=n or any(len(row)!=n for row in matrix):
        raise ValueError("Matrix shape")
    if any(not isfinite(matrix[i][j]) or matrix[i][j]<0 or matrix[i][j]!=matrix[j][i] for i in range(n) for j in range(n)) or any(matrix[i][i]!=0 for i in range(n)):
        raise ValueError("Symmetric finite distance matrix with zero diagonal")
    groups={i:([i],labels[i],0.) for i in range(n)}
    joins=[]; next_id=n
    while len(groups)>1:
        candidates=[]
        for i in groups:
            for j in groups:
                if i<j:
                    a,b=groups[i][0],groups[j][0]
                    d=_float(sum(Fraction(matrix[u][v]) for u in a for v in b)/(len(a)*len(b)))
                    candidates.append((d,i,j))
        d,i,j=min(candidates)
        a,sa,ha=groups.pop(i);b,sb,hb=groups.pop(j);h=d/2
        joins.append((a,b,h))
        groups[next_id]=(a+b,f"({sa}:{h-ha:.8g},{sb}:{h-hb:.8g})",h)
        next_id+=1
    return next(iter(groups.values()))[1]+';', joins

def exponential(n0,r,t):
    _finite(n0,r,t)
    if n0<0 or t<0: raise ValueError("Nonnegative N and time")
    if n0==0 or t==0 or r==0: return n0
    q=Fraction(r)*Fraction(t)
    if q>1500: raise ValueError("Result outside floating-point range")
    if q < -1500: return 0.
    with localcontext() as ctx:
        ctx.prec=80
        return _float(_dec(Fraction(n0))*_dec(q).exp())

def logistic(n0,r,K,t):
    _finite(n0,r,K,t)
    if n0<0 or r<=0 or K<=0 or t<0: raise ValueError("Invalid parameters")
    if n0==0 or t==0 or n0==K: return n0
    survival,exit_weight=_decay(Fraction(r)*Fraction(t))
    n,k=Fraction(n0),Fraction(K)
    return _float(k*n/(k*survival+n*exit_weight))

def marker_fraction(r,u,v):
    prob(r);prob(u);prob(v)
    if u==v: raise ValueError("Not identifiable")
    return (r-v)/(u-v)  # intentionally not clipped

def _composition_exact(xs):
    if not xs or any(x<0 for x in xs) or sum(xs)<=0: raise ValueError("Nonempty nonnegative vector")
    total=sum(xs)
    return [_float(x/total) for x in xs]

def composition(xs):
    _finite(*xs)
    return _composition_exact([Fraction(x) for x in xs])

def shannon(xs):
    return -sum(p*log(p) for p in composition(xs) if p)

def simpson(xs):
    return sum(p*p for p in composition(xs))

def bray(x,y):
    _finite(*x,*y)
    if len(x)!=len(y) or any(v<0 for v in [*x,*y]):
        raise ValueError("Comparable nonnegative vectors")
    a,b=list(map(Fraction,x)),list(map(Fraction,y))
    total=sum(a)+sum(b)
    if total==0: raise ValueError("Positive total required")
    return _float(sum(abs(u-v) for u,v in zip(a,b))/total)

def relaxation(e0,rate,t,d=0):
    _finite(e0,rate,t,d)
    if rate<=0 or t<0: raise ValueError("Positive rate, nonnegative time")
    survival,exit_weight=_decay(Fraction(rate)*Fraction(t))
    return _float(Fraction(e0)*survival+Fraction(d)*exit_weight/Fraction(rate))

def euler(e0,rate,h,steps):
    _finite(e0,rate,h)
    if rate<=0 or h<=0 or type(steps) is not int or steps<0: raise ValueError("Invalid parameters")
    factor=1-Fraction(rate)*Fraction(h)
    vals=[e0]
    for _ in range(steps): vals.append(_float(factor*Fraction(vals[-1])))
    return vals

# Reference canonical protein sequences; UniProt P04406, P16858 (UniRef100_P16858).
# Accessed 2026-12-21, terms https://www.uniprot.org/help/license .
HUMAN = "MGKVKVGVNG FGRIGRLVTR AAFNSGKVDI VAINDPFIDL NYMVYMFQYD STHGKFHGTV KAENGKLVIN GNPITIFQER DPSKIKWGDA GAEYVVESTG VFTTMEKAGA HLQGGAKRVI ISAPSADAPM FVMGVNHEKY DNSLKIISNA SCTTNCLAPL AKVIHDNFGI VEGLMTTVHA ITATQKTVDG PSGKLWRDGR GALQNIIPAS TGAAKAVGKV IPELNGKLTG MAFRVPTANV SVVDLTCRLE KPAKYDDIKK VVKQASEGPL KGILGYTEHQ VVSSDFNSDT HSSTFDAGAG IALNDHFVKL ISWYDNEFGY SNRVVDLMAH MASKE".replace(" ","")
MOUSE = "MVKVGVNGFG RIGRLVTRAA ICSGKVEIVA INDPFIDLNY MVYMFQYDST HGKFNGTVKA ENGKLVINGK PITIFQERDP TNIKWGEAGA EYVVESTGVF TTMEKAGAHL KGGAKRVIIS APSADAPMFV MGVNHEKYDN SLKIVSNASC TTNCLAPLAK VIHDNFGIVE GLMTTVHAIT ATQKTVDGPS GKLWRDGRGA AQNIIPASTG AAKAVGKVIP ELNGKLTGMA FRVPTPNVSV VDLTCRLEKP AKYDDIKKVV KQASEGPLKG ILGYTEDQVV SCDFNSNSHS STFDAGAGIA LNDNFVKLIS WYDNEYGYSN RVVDLMAYMA SKE".replace(" ","")

def hardy_conditional(n, k):
    """Exact H distribution conditional on k copies of A in n diploids."""
    from math import comb
    from fractions import Fraction
    if type(n) is not int or type(k) is not int or n <= 0 or not 0 <= k <= 2*n:
        raise ValueError("Positive integer n and 0 <= k <= 2*n")
    return {
        h: Fraction(comb(n, h)*comb(n-h, (k-h)//2)*2**h, comb(2*n, k))
        for h in range(k % 2, min(k, 2*n-k)+1, 2)
    }

def drift_distribution(p, N, steps):
    """Finite neutral transition distribution, for tiny teaching populations."""
    from math import comb
    if type(N) is not int or N <= 0 or type(steps) is not int or steps < 0:
        raise ValueError("Positive integer N and nonnegative integer steps")
    copies = 2*N
    p = prob(p)
    if p*copies != round(p*copies):
        raise ValueError("Initial p must lie on the finite state grid")
    distribution = [0.]*(copies+1)
    distribution[round(p*copies)] = 1.
    for _ in range(steps):
        distribution = [
            sum(w*comb(copies, k)*(i/copies)**k*(1-i/copies)**(copies-k)
                for i, w in enumerate(distribution) if w)
            for k in range(copies+1)
        ]
    return distribution

def flower_overlap(a, b):
    """Overlap of two probability vectors on the same time bins."""
    if not a or len(a) != len(b):
        raise ValueError("Equal nonempty vectors")
    for x in (a, b):
        if any(not isfinite(v) or not 0 <= v <= 1 for v in x) or abs(sum(x)-1) > 1e-10:
            raise ValueError("Normalized probabilities required")
    return sum(min(x, y) for x, y in zip(a, b))

def jc_standard_error(p, n):
    """First-order binomial standard error of JC distance; assumes iid sites."""
    jc(p)
    if type(n) is not int or n <= 0:
        raise ValueError("Positive integer site count required")
    return sqrt(p*(1-p)/n)/(1-4*p/3)

def bootstrap_clade(seqs, target, reps, seed):
    """Bootstrap a UPGMA clade using fixed taxa and aligned ungapped columns."""
    labels = list(seqs)
    if len(labels) < 3 or not set(target) < set(labels) or len(set(target)) < 2:
        raise ValueError("Nontrivial proper subset of labels required")
    L = len(seqs[labels[0]])
    if not L or any(len(s) != L or '-' in s or '?' in s for s in seqs.values()):
        raise ValueError("Aligned equal-length complete sequences required")
    if type(reps) != int or reps <= 0:
        raise ValueError("Positive integer repetitions")
    rng = Random(seed)
    successes = 0
    wanted = {labels.index(t) for t in target}
    for _ in range(reps):
        cols = [rng.randrange(L) for _ in range(L)]
        matrix = [[sum(seqs[a][i] != seqs[b][i] for i in cols) for b in labels] for a in labels]
        _, joins = upgma(labels, matrix)
        successes += any(set(a+b) == wanted for a,b,_ in joins)
    return successes/reps

def marker_standard_error(r, u, v, n, n_u=None, n_v=None):
    """Delta-method EE, independent binomial measurements and calibration."""
    f = marker_fraction(r,u,v)
    if not 0 <= f <= 1:
        raise ValueError("Incompatible fraction for approximate variance")
    if type(n) is not int or n <= 0:
        raise ValueError("Positive integer sample size")
    variance = r*(1-r)/n
    for m, weight, p in [(n_u,f,u),(n_v,1-f,v)]:
        if m is not None:
            if type(m) is not int or m <= 0:
                raise ValueError("Positive integer calibration size")
            variance += weight**2*p*(1-p)/m
    return sqrt(variance)/abs(u-v)

def detector_ceiling(value, ceiling):
    """Ideal saturation of an abstract counter, not a population dynamic."""
    if not isfinite(value) or not isfinite(ceiling) or value < 0 or ceiling <= 0:
        raise ValueError("Nonnegative input and positive finite ceiling")
    return min(value, ceiling)

def weighted_composition(counts, efficiencies):
    """Ideal relative readings with positive, taxon-specific response."""
    if not counts or len(counts) != len(efficiencies):
        raise ValueError("Comparable nonempty vectors required")
    if any(not isfinite(x) or x < 0 for x in counts) or any(not isfinite(b) or b <= 0 for b in efficiencies):
        raise ValueError("Finite nonnegative counts, positive efficiencies")
    return _composition_exact([Fraction(x)*Fraction(b) for x,b in zip(counts,efficiencies)])

def corrected_composition(readings, efficiencies):
    """Known-response correction; not an estimate of absolute total."""
    if not readings or len(readings) != len(efficiencies):
        raise ValueError("Comparable nonempty vectors required")
    if any(not isfinite(x) or x < 0 for x in readings) or any(not isfinite(b) or b <= 0 for b in efficiencies):
        raise ValueError("Finite nonnegative readings, positive efficiencies")
    return _composition_exact([Fraction(x)/Fraction(b) for x,b in zip(readings,efficiencies)])

def zero_detection(q,n):
    """Probability of no hits under independent constant-probability draws."""
    prob(q)
    if type(n) is not int or n <= 0:
        raise ValueError("Positive integer number of draws")
    if q==1: return 0.
    exposure=-Fraction(log1p(-q))*n
    return _float(_decay(exposure)[0])

def inferred_relaxation_rate(x0,xt,xstar,t):
    """Exact scalar model inversion when the stationary reference is known."""
    _finite(x0,xt,xstar,t)
    if t<=0 or x0==xstar: raise ValueError("Finite nonstationary initial state and positive time")
    ratio=(Fraction(xt)-Fraction(xstar))/(Fraction(x0)-Fraction(xstar))
    if not 0<ratio<1: raise ValueError("Not consistent with strict finite-time relaxation")
    return _float(-Fraction(_log_ratio(ratio,Fraction(1)))/Fraction(t))

def backward_euler(e0,rate,h,steps):
    _finite(e0,rate,h)
    if rate<=0 or h<=0 or type(steps) is not int or steps<0: raise ValueError("Invalid parameters")
    factor=1+Fraction(rate)*Fraction(h)
    vals=[e0]
    for _ in range(steps): vals.append(_float(Fraction(vals[-1])/factor))
    return vals
