"""Modelos didácticos, secuencias ficticias y anotación pública; no protocolos."""
from math import log, exp, expm1, log1p, comb, isclose, sqrt, isfinite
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


def dna(s):
    s = s.upper()
    if not s or set(s) - set("ACGT"):
        raise ValueError("Se requiere ADN sin bases ambiguas")
    return s

def reverse_complement(s):
    return dna(s).translate(str.maketrans("ACGT", "TGCA"))[::-1]

def gc(s):
    s = dna(s)
    return (s.count("G") + s.count("C")) / len(s)

def transcript(s, template=False):
    return (reverse_complement(s) if template else dna(s)).replace("T", "U")

def interval(a,b):
    if type(a) is not int or type(b) is not int or a<1 or b<a:
        raise ValueError("Intervalo cerrado entero inválido")
    return a-1,b

def overlap(x, y):
    return max(0, min(x[1], y[1])-max(x[0], y[0]))

_CODE = dict(zip((a+b+c for a in "TCAG" for b in "TCAG" for c in "TCAG"),
                 "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"))

def duplex_fraction(association, concentration):
    """Equimolar distinct strands, ideal association, M^-1 and M."""
    if not (isfinite(association) and isfinite(concentration)) or association < 0 or concentration <= 0:
        raise ValueError("Parámetros inválidos")
    q = association * concentration
    if not isfinite(q):
        raise ValueError("Producto fuera del rango numérico")
    # Divide by q for large products to avoid overflowing 2*q or 4*q.
    if q > 1:
        inv = 1/q
        return 2 / (inv + 2 + sqrt(inv*inv + 4*inv))
    return 2*q / (1 + 2*q + sqrt(1 + 4*q))

def calibrated_concentration(signal, blank, slope, interference=0):
    """Synthetic additive detector; slope per concentration unit."""
    if not all(isfinite(v) for v in (signal, blank, slope, interference)):
        raise ValueError("Parámetros no finitos")
    if slope <= 0 or min(signal, blank, interference) < 0 or signal < blank + interference:
        raise ValueError("Señal o calibración inválida")
    return (signal - blank - interference) / slope

def exonic_overlap(exons, query):
    """Disjoint, ordered, half-open exons of one isoform on a common reference."""
    if not (0 <= query[0] <= query[1]) or any(not 0 <= a < b for a, b in exons):
        raise ValueError("Intervalo inválido")
    if any(left[1] > right[0] for left, right in zip(exons, exons[1:])):
        raise ValueError("Exones solapados o desordenados")
    return sum(overlap(e, query) for e in exons)

def counts_per_million(count,total):
    _finite(count,total)
    if total<=0 or not 0<=count<=total: raise ValueError("Conteos inválidos")
    return _float(1000000*Fraction(count)/Fraction(total))

def translate(s, frame=0):
    """Traducción de marco dado, código estándar; termina en primer stop."""
    s = dna(s.replace("U","T").replace("u","t"))
    if frame not in (0,1,2) or len(s[frame:]) % 3:
        raise ValueError("Marco o longitud incompleta")
    return "".join(_CODE[s[i:i+3]] for i in range(frame, len(s), 3)).split("*")[0]

def hybrid(n):
    if n < 1 or int(n) != n:
        raise ValueError("Generaciones enteras positivas")
    return 2**(1-n)

def error_probability(n, p):
    if n < 0 or int(n) != n or not 0 <= p <= 1:
        raise ValueError("Parámetros inválidos")
    return 0.0 if n == 0 else 1.0 if p == 1 else -expm1(n*log1p(-p))

def positive_rate(p, sensitivity, false_positive):
    """Probability of a positive call in an abstract binary measurement model."""
    if not all(0 <= v <= 1 for v in (p, sensitivity, false_positive)):
        raise ValueError("Probabilidades inválidas")
    return sensitivity*p + false_positive*(1-p)

def recover_rate(observed, sensitivity, false_positive):
    """Invert the expected rate only for an informative calibrated detector."""
    positive_rate(observed, sensitivity, false_positive)
    if sensitivity <= false_positive or not false_positive <= observed <= sensitivity:
        raise ValueError("Tasa no identificable o fuera del modelo")
    return (observed-false_positive)/(sensitivity-false_positive)

def synthetic_variant_calls(n, p, sensitivity, false_positive, seed):
    """Independent symbolic sites; no real sequence, fixed seed, constant memory."""
    positive_rate(p, sensitivity, false_positive)
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Número de sitios entero positivo")
    rng = Random(seed)
    tp = fn = fp = tn = 0
    for _ in range(n):
        truth = rng.random() < p
        called = rng.random() < (sensitivity if truth else false_positive)
        if truth:
            if called:
                tp += 1
            else:
                fn += 1
        elif called:
            fp += 1
        else:
            tn += 1
    return {"TP": tp, "FN": fn, "FP": fp, "TN": tn}

def vaf(weights, alternatives, copies):
    if not (len(weights)==len(alternatives)==len(copies)) or not isclose(sum(weights),1):
        raise ValueError("Pesos o dimensiones inválidos")
    if any(w<0 or not 0<=a<=c for w,a,c in zip(weights,alternatives,copies)):
        raise ValueError("Copias o pesos inválidos")
    total = sum(w*c for w,c in zip(weights,copies))
    if total<=0:
        raise ValueError("Sin copias")
    return sum(w*a for w,a in zip(weights,alternatives))/total

def relaxation(x0,production,decay,t):
    _finite(x0,production,decay,t)
    if min(x0,production,t)<0 or decay<=0: raise ValueError("Parámetros inválidos")
    survival,exit_weight=_decay(Fraction(decay)*Fraction(t))
    return _float(Fraction(x0)*survival+Fraction(production)*exit_weight/Fraction(decay))

def processing_equilibrium(alpha,k,loss_pre,loss_mature):
    """Steady precursor, mature count and fluxes; rates per unit time."""
    _finite(alpha,k,loss_pre,loss_mature)
    if min(alpha,k,loss_pre)<0 or loss_mature<=0:
        raise ValueError("Parámetros inválidos")
    a,k,l,d=map(Fraction,(alpha,k,loss_pre,loss_mature))
    if k+l==0: raise ValueError("No hay equilibrio único con estos parámetros")
    pre=a/(k+l);flux=k*pre
    return _float(pre),_float(flux/d),_float(flux),_float(l*pre)

def calibrated_isoforms(shared, unique):
    """Two isoforms and unit calibrated response; reject incompatible data."""
    if not (isfinite(shared) and isfinite(unique) and 0 <= unique <= shared):
        raise ValueError("Medidas incompatibles con el modelo")
    return unique, shared-unique

def coupled_step(alpha,gamma,k,delta,t):
    """RNA and protein after a constant input, both initially zero."""
    if not all(isfinite(v) for v in (alpha,gamma,k,delta,t)) or min(alpha,k,t)<0 or min(gamma,delta)<=0:
        raise ValueError("Parámetros inválidos")
    if t==0 or alpha==0: return 0.,0.
    rna=alpha/gamma*(-expm1(-gamma*t))
    # Series avoids loss of precision when both rate*time products are small.
    if max(gamma,delta)*t < 1e-4:
        g,d=gamma*t,delta*t
        protein=k*alpha*t*t*(.5-(g+d)/6+(g*g+g*d+d*d)/24)
    else:
        gap=abs(delta-gamma)
        cross=t*exp(-delta*t) if gap==0 else exp(-min(delta,gamma)*t)*(-expm1(-gap*t))/gap
        protein=k*alpha/gamma*((-expm1(-delta*t))/delta-cross)
    return rna,protein

def completed_flux(occupancy,residence):
    """Steady ideal flux, no aborted chains, residence in time units."""
    if not (isfinite(occupancy) and isfinite(residence) and occupancy >= 0 and residence > 0):
        raise ValueError("Parámetros inválidos")
    return occupancy/residence

def hill(L,K,h=1):
    _finite(L,K,h)
    if L<0 or K<=0 or h<=0: raise ValueError("Parámetros inválidos")
    if L==0: return 0.
    x=Fraction(h)*Fraction(_log_ratio(Fraction(L),Fraction(K)))
    if x>=0:
        return 1/(1+(_float(_decay(x)[0])))
    e=_float(_decay(-x)[0])
    return e/(1+e)

def finite_site_complex(total_factor,total_sites,kd):
    """Concentration of 1:1 complex; all values in the same concentration units."""
    if not all(isfinite(v) for v in (total_factor,total_sites,kd)) or min(total_factor,total_sites)<0 or kd<=0:
        raise ValueError("Concentraciones inválidas")
    # Scaling and the rationalized root avoid cancellation in the weak-binding limit.
    scale=max(total_factor,total_sites,kd)
    r,d,k=total_factor/scale,total_sites/scale,kd/scale
    disc=(r-d)**2+k*(2*(r+d)+k)
    return min(total_factor,total_sites)*(2*max(r,d)/(r+d+k+sqrt(disc)))

def competitive_states(a,r):
    """Empty, activator-bound, repressor-bound; weights are nonnegative ratios."""
    if not all(isfinite(v) and v>=0 for v in (a,r)):
        raise ValueError("Pesos inválidos")
    scale=max(1,a,r)
    z=1/scale+a/scale+r/scale
    return (1/scale/z,a/scale/z,r/scale/z)

def methylation_dilution(initial,maintenance,rounds):
    """Expected marked fraction, with divisions but no gain outside maintenance."""
    if not (0<=initial<=1 and 0<=maintenance<=1 and isinstance(rounds,int) and rounds>=0):
        raise ValueError("Parámetros inválidos")
    return initial*((1+maintenance)/2)**rounds

def methylation(x0,gain,loss,t):
    _finite(x0,gain,loss,t)
    if not 0<=x0<=1 or min(gain,loss,t)<0: raise ValueError("Parámetros inválidos")
    gain,loss=Fraction(gain),Fraction(loss)
    if gain+loss==0: return x0
    survival,exit_weight=_decay((gain+loss)*Fraction(t))
    return _float(Fraction(x0)*survival+gain/(gain+loss)*exit_weight)

def methylation_mixture(weight, first, second):
    """Molecular contribution weight, not necessarily cell fraction."""
    if not all(0<=v<=1 for v in (weight,first,second)):
        raise ValueError("Fracciones inválidas")
    return weight*first+(1-weight)*second

def cross(a,b):
    if len(a)!=2 or len(b)!=2 or set(a+b)-set("Aa"):
        raise ValueError("Genotipos diploides A/a")
    out = {"AA":0.0,"Aa":0.0,"aa":0.0}
    for x in a:
        for y in b:
            out["".join(sorted(x+y))]+=0.25
    return out

def linkage(r, coupling=True):
    if not 0<=r<=0.5:
        raise ValueError("Fracción inválida")
    return {k: (1-r)/2 if ((k in ("AB","ab"))==coupling) else r/2
            for k in ("AB","Ab","aB","ab")}

def linkage_loglik(recombinants, total, r):
    """Log likelihood up to an additive constant, independent testcross."""
    if not isinstance(total,int) or not isinstance(recombinants,int) or not 0 <= recombinants <= total or total <= 0 or not 0 <= r <= .5:
        raise ValueError("Conteos o fracción inválidos")
    if r == 0 and recombinants:
        return -float("inf")
    return (recombinants*log(r) if recombinants else 0) + (total-recombinants)*log1p(-r)

def observed_recombination(r, recombinant_recovery, parental_recovery):
    """Expected recombinant fraction conditional on recovery."""
    linkage(r)
    if not all(0 <= x <= 1 for x in (recombinant_recovery,parental_recovery)):
        raise ValueError("Recuperación inválida")
    a,b=r*recombinant_recovery,(1-r)*parental_recovery
    if a+b == 0:
        raise ValueError("Sin observaciones")
    return a/(a+b)

def phenotype_posterior(priors,penetrances,present=True):
    """Posterior over an exhaustive mutually exclusive genotype partition."""
    _finite(*priors,*penetrances)
    if not priors or len(priors)!=len(penetrances) or not isclose(sum(priors),1) or not all(0<=x<=1 for x in (*priors,*penetrances)):
        raise ValueError("Probabilidades inválidas")
    weights=[Fraction(p)*(Fraction(s) if present else 1-Fraction(s)) for p,s in zip(priors,penetrances)]
    total=sum(weights)
    if total==0: raise ValueError("Evidencia imposible")
    return [_float(w/total) for w in weights]

def bayes(prior,likelihood,other):
    _finite(prior,likelihood,other)
    if any(not 0<=x<=1 for x in (prior,likelihood,other)): raise ValueError("Probabilidad inválida")
    p,l,o=map(Fraction,(prior,likelihood,other))
    a=p*l;b=(1-p)*o
    if a+b==0: raise ValueError("Evento de probabilidad cero")
    return _float(a/(a+b))

def binomial(n,k,p):
    if not 0<=k<=n or not 0<=p<=1:
        raise ValueError("Parámetros inválidos")
    return comb(n,k)*p**k*(1-p)**(n-k)

def amplification(initial, efficiency, cycles):
    if initial<0 or not 0<=efficiency<=1 or cycles<0:
        raise ValueError("Parámetros inválidos")
    return initial*(1+efficiency)**cycles

def relative_cq(delta_delta):
    return 2**(-delta_delta)

def relative_cq_calibrated(dt, dr, et, er):
    """Abstract normalized ratio with constant calibrated efficiencies."""
    if not all(isfinite(v) for v in (dt,dr,et,er)) or not (0 < et <= 1 and 0 < er <= 1):
        raise ValueError("Contrastes o eficiencias inválidos")
    return exp(dt*log1p(et)-dr*log1p(er))

def classification_bounds(b, uncertain, total):
    """Finite-set bounds assuming classifications outside uncertain are correct."""
    if not all(isinstance(v,int) for v in (b,uncertain,total)) or total <= 0 or min(b,uncertain)<0 or b+uncertain>total:
        raise ValueError("Conteos inválidos")
    return b/total, (b+uncertain)/total
