"""Synthetic proteomics and structure teaching model; not a search engine."""
from math import sqrt,log2,isfinite,exp,ceil,fsum
from fractions import Fraction
from statistics import mean
from random import Random
from collections import defaultdict

RESIDUES=dict(A=71.037114,R=156.101111,N=114.042927,D=115.026943,C=103.009185,E=129.042593,Q=128.058578,G=57.021464,H=137.058912,I=113.084064,L=113.084064,K=128.094963,M=131.040485,F=147.068414,P=97.052764,S=87.032028,T=101.047679,W=186.079313,Y=163.063329,V=99.068414)
PROTON=1.007276; WATER=18.010565

def finite_number(x):
    """Finite builtin real number, excluding boolean measurements."""
    try:
        return type(x) in (int,float) and isfinite(x)
    except OverflowError:
        return False


def checked_float(x, *, positive=False):
    """Reject unrepresentable outputs rather than returning infinities."""
    try:
        y=float(x)
    except OverflowError as e:
        raise ValueError('result outside finite float range') from e
    if not isfinite(y) or (positive and y<=0):
        raise ValueError('result outside positive finite float range' if positive else 'result outside finite float range')
    return y


def neutral_mass(seq):
    if not isinstance(seq,str) or not seq or any(a not in RESIDUES for a in seq):
        raise ValueError('unmodified canonical peptide required')
    return fsum([WATER]+[RESIDUES[a] for a in seq])


def mz(mass,z):
    if not finite_number(mass) or mass<=0 or type(z) is not int or z<1:
        raise ValueError('mass and charge required')
    result=checked_float(Fraction(mass)/z+Fraction(PROTON))
    if result<=PROTON:
        raise ValueError('positive neutral mass not resolvable at this charge')
    return result


def folded_fraction(delta_g,temperature):
    """Ideal two-state folding; delta_g in J/mol, temperature in kelvin."""
    if not finite_number(delta_g) or not finite_number(temperature) or temperature<=0:
        raise ValueError('finite energy and positive temperature required')
    # Exact represented operands prevent overflow in R*T or delta_g/(R*T).
    x=Fraction(delta_g)/(Fraction(8.314)*Fraction(temperature))
    y=0. if abs(x)>746 else exp(-float(abs(x)))
    return y/(1+y) if x>=0 else 1/(1+y)


def folding_kinetics(kf,ku):
    """Equilibrium fraction and relaxation time for two nonnegative rates."""
    if any(not finite_number(k) or k<0 for k in (kf,ku)) or not (kf or ku):
        raise ValueError('nonnegative finite rates with positive sum required')
    total=Fraction(kf)+Fraction(ku)
    return float(Fraction(kf)/total),checked_float(1/total,positive=True)


def modified_mass(seq,shifts):
    """Ideal additive mass shifts only; no site localization is inferred."""
    shifts=tuple(shifts)
    if any(not finite_number(x) for x in shifts):raise ValueError('finite shifts required')
    total=Fraction(neutral_mass(seq))+sum(Fraction(x) for x in shifts)
    if total<=0:raise ValueError('positive modified mass required')
    return checked_float(total,positive=True)


def neutral_from_mz(value,z):
    if not finite_number(value) or value<=PROTON or type(z) is not int or z<1:
        raise ValueError('valid positive protonated ion required')
    return checked_float(z*(Fraction(value)-Fraction(PROTON)),positive=True)


def dia_cycle(width,window,t_ms1,t_ms2,extra=0):
    """Ideal contiguous non-overlapping equal windows, sequential time in seconds."""
    if any(not finite_number(x) for x in (width,window,t_ms1,t_ms2,extra)) or width<=0 or window<=0 or t_ms1<0 or t_ms2<=0 or extra<0:
        raise ValueError('positive range, window and MS2 time required; other times nonnegative')
    # Interpret the input decimal representations as the declared nominal widths.
    # No arbitrary tolerance or float division at an integer boundary.
    n=ceil(Fraction(str(width))/Fraction(str(window)))
    cycle=Fraction(t_ms1)+n*Fraction(t_ms2)+Fraction(extra)
    return n,checked_float(cycle,positive=True)

def fragments(seq):
    neutral_mass(seq)
    return [(i,sum(RESIDUES[a] for a in seq[:i])+PROTON,neutral_mass(seq[-i:])+PROTON) for i in range(1,len(seq))]

def ppm(obs,theory):
    if not all(finite_number(x) and x>0 for x in [obs,theory]):raise ValueError('positive m/z required')
    return checked_float(10**6*(Fraction(obs)-Fraction(theory))/Fraction(theory))


def match_peaks(theory,observed,tolerance):
    """Maximum count of disjoint pairs for a fixed absolute tolerance."""
    theory,observed=list(theory),list(observed)
    if not finite_number(tolerance) or tolerance<=0 or any(not finite_number(v) or v<=0 for v in theory+observed):
        raise ValueError('positive finite masses and tolerance required')
    theory.sort();observed.sort();tol=Fraction(tolerance)
    i=j=0; pairs=[]
    while i<len(theory) and j<len(observed):
        diff=Fraction(theory[i])-Fraction(observed[j])
        if abs(diff)<=tol:
            pairs.append((theory[i],observed[j]));i+=1;j+=1
        elif diff<0:i+=1
        else:j+=1
    return pairs

def qvalues(psms):
    """(score, is_decoy) rows, equal opportunity T/D assumption, +1; tie groups."""
    psms = list(psms)
    groups=defaultdict(list)
    for i,(s,decoy) in enumerate(psms):
        if not finite_number(s) or type(decoy) is not bool:raise ValueError('invalid PSM')
        groups[s].append((i,decoy))
    T=D=0; stats=[]
    for s,group in sorted(groups.items(),reverse=True):
        D+=sum(d for _,d in group);T+=sum(not d for _,d in group)
        stats.append((s,T,D,min(1,(D+1)/max(T,1))))
    q=1; out=[None]*len(psms);table=[]
    for s,t,d,fdr in reversed(stats):
        q=min(q,fdr)
        for i,_ in groups[s]:out[i]=q
        table.append((s,t,d,fdr,q))
    return out,table[::-1]

def bh(p):
    p = list(p)
    if any(not finite_number(x) or not 0<=x<=1 for x in p):raise ValueError('invalid p')
    q=1; n=len(p);out=[None]*n
    for k,i in reversed(list(enumerate(sorted(range(n),key=lambda i:p[i]),1))):
        q=min(q,p[i]*n/k);out[i]=q
    return out

def _coords(a):
    if len(a)!=3 or not all(finite_number(x) for x in a):
        raise ValueError('3D finite coordinates required')
    return tuple(Fraction(x) for x in a)


def _scaled_norm(gaps, n=1):
    # Scale before squaring; n is the number of matched points for RMSD.
    largest=max(map(abs,gaps),default=0)
    if not largest:return 0.
    scale=sqrt(float(sum((x/largest)**2 for x in gaps)/n))
    return checked_float(largest*Fraction(scale),positive=True)


def distance(a,b):
    return _scaled_norm([x-y for x,y in zip(_coords(a),_coords(b))])


def rmsd_aligned(a,b):
    if not a or len(a)!=len(b):raise ValueError('corresponding coordinates required')
    gaps=[x-y for aa,bb in zip(a,b) for x,y in zip(_coords(aa),_coords(bb))]
    return _scaled_norm(gaps,len(a))


def contacts(coords,cutoff):
    if not finite_number(cutoff) or cutoff<=0:raise ValueError('positive cutoff required')
    coords=[_coords(a) for a in coords];bound=Fraction(cutoff)**2
    return {(i,j) for i in range(len(coords)) for j in range(i+1,len(coords))
            if sum((x-y)**2 for x,y in zip(coords[i],coords[j]))<=bound}

def fixture(seed=42):
    rng=Random(seed)
    psms=[(100-i*.1,False) for i in range(120)]+[(88.,True),(87.9,False),(87.8,True),(87.7,False),(87.6,True)]
    samples=[(f'D{t}{b}{i}',t,b) for t in (0,1) for b in (0,1) for i in range(3)]
    data={}
    for g in range(24):
        effect=1.4 if g<3 else -1.4 if g<6 else 0
        data[f'P{g:02}']=[10+g*.05+effect*t+.7*b+rng.gauss(0,.20) for _,t,b in samples]
    return psms,samples,data

def analyze(seed=42):
    import numpy as np
    from scipy.stats import t as tdist
    psms,samples,data=fixture(seed);q,table=qvalues(psms)
    X=np.array([[1,t,b] for _,t,b in samples],float)
    if np.linalg.matrix_rank(X)!=3:raise ValueError('rank-deficient design')
    inv=np.linalg.inv(X.T@X);df=len(samples)-3;out=[]
    for protein,y in data.items():
        y=np.array(y);coef=np.linalg.lstsq(X,y,rcond=None)[0];res=y-X@coef
        se=sqrt((res@res/df)*inv[1,1]);pv=float(2*tdist.sf(abs(coef[1]/se),df))
        out.append(dict(protein=protein,effect=float(coef[1]),se=se,p=pv))
    for row,adj in zip(out,bh([r['p'] for r in out])):
        row['q']=adj
    selected=[r['protein'] for r in out if r['q']<=.05]
    return {'targets_q01':sum(not d and v<=.01 for (_,d),v in zip(psms,q)),'tests':len(out),'selected':selected,'df':df},out,table
if __name__=='__main__':
    print(analyze()[0])
