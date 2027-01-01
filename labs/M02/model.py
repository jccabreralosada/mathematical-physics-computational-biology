"""Synthetic models for M02; standard library, no clinical data."""
from math import pi, exp, expm1, log, log1p, sqrt, isfinite
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product
from random import Random

R=8.314462618
F=96485.33212
def _finite(*xs):
    try:
        valid=all(type(x) in (int,float) and isfinite(x) for x in xs)
    except OverflowError:
        valid=False
    if not valid: raise ValueError("finite real numbers required")

def _float(q, positive=False):
    try:
        x=float(q)
    except OverflowError as exc:
        raise ValueError("result outside floating-point range") from exc
    if not isfinite(x) or (positive and x<=0):
        raise ValueError("result outside floating-point range")
    return x

def _dec(q):
    return Decimal(q.numerator)/Decimal(q.denominator)

def _decay(exposure):
    # Return survival and first-exit fractions; use expm1 near zero.
    if exposure==0: return Fraction(1),Fraction(0)
    if exposure>1500: return Fraction(0),Fraction(1)
    x=float(exposure)
    if x<=0.5:
        lost=Fraction(-expm1(-x)) if x>=1e-300 else exposure
        return 1-lost,lost
    if x>700:
        with localcontext() as ctx:
            ctx.prec=80
            surv=Fraction((-_dec(exposure)).exp())
    else:
        surv=Fraction(exp(-x))
    return surv,1-surv

def _approach(initial, target, exposure):
    if exposure==0 or initial==target: return _float(initial)
    survival,lost=_decay(exposure)
    return _float(Fraction(initial)*survival+Fraction(target)*lost)

def _scaled_exp(initial, exponent):
    if initial==0: return 0.
    if exponent==0: return _float(initial)
    if exponent>1500: raise ValueError("result outside floating-point range")
    if exponent < -1500: return 0.
    with localcontext() as ctx:
        ctx.prec=80
        return _float(_dec(initial)*_dec(exponent).exp())

def _integral_factor(rate, t):
    # Integral exp(rate*s) from 0 to t, preserving small rate*time.
    if t==0: return Fraction(0)
    x=rate*t
    if x==0: return t
    if x < -1500: return -1/rate
    if x>1500: raise ValueError("result outside floating-point range")
    if abs(x)<Fraction(1,2):
        val=float(x)
        return Fraction(expm1(val))/rate if abs(val)>=1e-300 else t
    with localcontext() as ctx:
        ctx.prec=80
        return Fraction(_dec(x).exp()-1)/rate

def _log_ratio(a,b):
    # log(a/b) without overflowing or underflowing a/b; log1p near equality.
    if min(a,b)<=0: raise ValueError("positive concentrations required")
    q=(Fraction(a)-Fraction(b))/Fraction(b)
    if abs(q)<=Fraction(1,2):
        return log1p(float(q))
    return log(a)-log(b)

def sphere(radius):
    _finite(radius)
    if radius<=0: raise ValueError("radius must be positive")
    r=Fraction(radius)
    return _float(4*Fraction(pi)*r*r,True),_float(4*Fraction(pi)*r*r*r/3,True),_float(3/r,True)
def flux_capacity(radius, surface_flux, demand):
    """Spherical capacity per volume and dimensionless capacity/demand."""
    _finite(radius,surface_flux,demand)
    if radius<=0 or surface_flux<0 or demand<=0:
        raise ValueError("invalid domain")
    capacity=3*Fraction(surface_flux)/Fraction(radius)
    return _float(capacity, surface_flux>0), _float(capacity/Fraction(demand), surface_flux>0)

def mask_metrics(image, truth, threshold, pixel_size):
    """Rectangular synthetic intensity and binary reference matrices."""
    if not image or not image[0] or len(image)!=len(truth) or not isfinite(threshold) or not isfinite(pixel_size) or pixel_size<=0:
        raise ValueError("invalid input")
    cols=len(image[0])
    tp=fp=fn=tn=0
    for row,ref in zip(image,truth):
        if len(row)!=cols or len(ref)!=cols:
            raise ValueError("shape mismatch")
        for value,actual in zip(row,ref):
            if not isfinite(value) or actual not in (0,1):
                raise ValueError("invalid pixel or reference")
            predicted=value>=threshold
            if predicted and actual: tp+=1
            elif predicted: fp+=1
            elif actual: fn+=1
            else: tn+=1
    union=tp+fp+fn
    return (tp,fp,fn,tn),_float((tp+fp)*Fraction(pixel_size)**2,tp+fp>0),tp/union if union else None

def relaxation(t, radius, permeability, initial=0., external=1.):
    _finite(t,radius,permeability,initial,external)
    if t<0 or radius<=0 or permeability<0 or min(initial,external)<0:
        raise ValueError("invalid domain")
    return _approach(initial,external,3*Fraction(permeability)*Fraction(t)/Fraction(radius))
def closed_diffusion_step(concentrations, alpha):
    """Equal-volume finite cells with zero exterior flux."""
    if not concentrations or not all(isfinite(c) and c>=0 for c in concentrations) or not 0<=alpha<=.5:
        raise ValueError("invalid domain or unstable explicit step")
    out=list(concentrations)
    for i in range(len(out)-1):
        f=alpha*(concentrations[i]-concentrations[i+1])
        out[i]-=f
        out[i+1]+=f
    return out

def osmotic_volume_ratio(initial, external, inactive=0):
    """Ideal relative volume, fixed impermeant solute in active volume."""
    if not all(isfinite(x) for x in (initial,external,inactive)) or min(initial,external)<=0 or not 0<=inactive<1:
        raise ValueError("invalid domain")
    return _float(Fraction(inactive)+(1-Fraction(inactive))*Fraction(initial)/Fraction(external),True)

def parallel_rc(t, initial, capacitance, conductances, reversals):
    """Fixed reversal potentials, no imposed current, units consistent."""
    _finite(t,initial,capacitance,*conductances,*reversals)
    if not conductances or len(conductances)!=len(reversals) or t<0 or capacitance<=0 or min(conductances)<0:
        raise ValueError("invalid domain")
    gs=list(map(Fraction,conductances))
    total=sum(gs)
    if total==0:
        return initial,None,None
    equilibrium=_float(sum(g*Fraction(e) for g,e in zip(gs,reversals))/total)
    tau_q=Fraction(capacitance)/total
    tau=_float(tau_q,True)
    return _approach(initial,equilibrium,Fraction(t)/tau_q),equilibrium,tau

def rc_euler(initial, equilibrium, tau, dt, steps):
    """Linear RC Euler demonstrator; unstable inputs allowed for comparison."""
    if not all(isfinite(x) for x in (initial,equilibrium,tau,dt)) or tau<=0 or dt<=0 or type(steps) is not int or steps<0:
        raise ValueError("invalid domain")
    v=initial
    ratio=Fraction(dt)/Fraction(tau)
    for _ in range(steps):
        v=_float(Fraction(v)-ratio*(Fraction(v)-Fraction(equilibrium)))
    return v

def nernst(outside, inside, z, temperature=310.):
    _finite(outside,inside,z,temperature)
    if min(outside,inside,temperature)<=0 or not z: raise ValueError("invalid domain")
    return _float(Fraction(R)*Fraction(temperature)*Fraction(_log_ratio(outside,inside))/(Fraction(z)*Fraction(F)))
def electrochemical(outside, inside, z, voltage, temperature=310.):
    """Free energy J/mol for outside -> inside; voltage inside minus outside."""
    _finite(outside,inside,z,voltage,temperature)
    if min(outside,inside,temperature)<=0: raise ValueError("invalid domain")
    return _float(-Fraction(R)*Fraction(temperature)*Fraction(_log_ratio(outside,inside))+Fraction(z)*Fraction(F)*Fraction(voltage))
def osmotic_pressure(delta_concentration, temperature=310.):
    """Pa; concentration difference mol/m³."""
    _finite(delta_concentration,temperature)
    if temperature<=0: raise ValueError("invalid domain")
    return _float(Fraction(R)*Fraction(temperature)*Fraction(delta_concentration))
def diffusion_time(distance, diffusivity):
    _finite(distance,diffusivity)
    if distance<0 or diffusivity<=0: raise ValueError("invalid domain")
    return _float(Fraction(distance)**2/(2*Fraction(diffusivity)),distance>0)
def walk_msd(steps, walks, step_length=1., seed=42):
    _finite(step_length)
    if type(steps) is not int or type(walks) is not int or steps<0 or walks<=0 or step_length<0: raise ValueError("invalid domain")
    rng=Random(seed)
    squared=sum(sum(rng.choice((-1,1)) for _ in range(steps))**2 for _ in range(walks))
    return _float(Fraction(step_length)**2*squared/walks)
def occupancy(ligand,kd):
    _finite(ligand,kd)
    if ligand<0 or kd<=0: raise ValueError("invalid domain")
    return _float(Fraction(ligand)/(Fraction(kd)+Fraction(ligand)))
def signal(t, activation, decay, initial=0.):
    _finite(t,activation,decay,initial)
    if min(t,activation,initial)<0 or decay<=0: raise ValueError("invalid domain")
    steady=Fraction(activation)/Fraction(decay)
    return _approach(initial,steady,Fraction(decay)*Fraction(t))
def growth(t,initial,birth,death):
    _finite(t,initial,birth,death)
    if min(t,initial,birth,death)<0: raise ValueError("invalid domain")
    return _scaled_exp(Fraction(initial),(Fraction(birth)-Fraction(death))*Fraction(t))
def orientations(n):
    if type(n) is not int or not 0<=n<=16: raise ValueError("n must be 0..16")
    return list(product((0,1),repeat=n))
def renewal(t,initial,production,loss):
    return signal(t,production,loss,initial)

def endosomal_fates(t, initial, recycling, degradation):
    """Closed labeled cohort; accumulated first-exit destinations."""
    if not all(isfinite(x) and x>=0 for x in (t,initial,recycling,degradation)):
        raise ValueError("invalid domain")
    total=Fraction(recycling)+Fraction(degradation)
    if total==0:
        return initial,0.,0.
    survival,fraction_lost=_decay(total*Fraction(t))
    lost=Fraction(initial)*fraction_lost
    return _float(Fraction(initial)*survival),_float(lost*Fraction(recycling)/total),_float(lost*Fraction(degradation)/total)

def binding_kinetics(t, ligand, kon, koff, initial=0.):
    """Exact single-site occupancy with constant free ligand."""
    _finite(t,ligand,kon,koff,initial)
    if min(t,ligand,kon,koff,initial)<0 or initial>1:
        raise ValueError("invalid domain")
    association=Fraction(kon)*Fraction(ligand)
    rate=association+Fraction(koff)
    if rate==0:
        return initial
    return _approach(initial,association/rate,rate*Fraction(t))

def finite_binding(receptor, ligand, kd):
    """Reversible one-site complex concentration for finite totals."""
    if not all(isfinite(x) and x>=0 for x in (receptor,ligand,kd)) or kd==0:
        raise ValueError("invalid domain")
    # Scale to avoid unnecessary overflow; stable discriminant near equality.
    scale=max(receptor,ligand,kd)
    r,l,k=receptor/scale,ligand/scale,kd/scale
    b=r+l+k
    return min(receptor,ligand)*(2*max(r,l)/(b+sqrt((r-l)**2+2*k*(r+l)+k*k)))

def cycle_age_boundary(fraction, period):
    """Deterministic cycle, balanced exponential population."""
    if not isfinite(period) or period<=0 or not 0<=fraction<=1:
        raise ValueError("invalid domain")
    q=Fraction(fraction)/2
    x=float(q)
    logpart=Fraction(-log1p(-x)) if x>=1e-300 else q
    return _float(Fraction(period)*logpart/Fraction(log(2)))

def cycle_age_fraction(age, period):
    if not isfinite(period) or period<=0 or not 0<=age<=period:
        raise ValueError("invalid domain")
    x=Fraction(log(2))*Fraction(age)/Fraction(period)
    return _float(2*_decay(x)[1])

def tetrad_counts(no_exchange, single_exchange):
    """AB, ab, Ab, aB: zero or one reciprocal exchange."""
    if any(type(n) is not int or n<0 for n in (no_exchange,single_exchange)):
        raise ValueError("invalid counts")
    p=2*no_exchange+single_exchange
    return p,p,single_exchange,single_exchange

def tetrad_uncertainty(m, q):
    """Model SD of mean recombinant fraction; naive independent SD comparator."""
    if type(m) is not int or m<=0 or not 0<=q<=1:
        raise ValueError("invalid domain")
    r=q/2
    return sqrt(q*(1-q)/(4*m)),sqrt(r*(1-r)/(4*m))

def simulate_tetrads(m,q,repeats=2000,seed=42):
    if type(repeats) is not int or repeats<2:
        raise ValueError("invalid repeats")
    tetrad_uncertainty(m,q)
    rng=Random(seed)
    return [sum(rng.random()<q for _ in range(m))/(2*m) for _ in range(repeats)]

def stem_offspring(p0,p1,p2):
    """Mean and variance of number of stem daughters."""
    if not all(0<=p<=1 for p in (p0,p1,p2)) or abs(p0+p1+p2-1)>1e-12:
        raise ValueError("invalid probabilities")
    expectation=p1+2*p2
    return expectation,max(0.,p1+4*p2-expectation**2)

def clone_extinction(generations,p0,p1,p2):
    stem_offspring(p0,p1,p2)
    if type(generations) is not int or generations<0:
        raise ValueError("invalid generations")
    e=0.
    for _ in range(generations):
        e=p0+p1*e+p2*e**2
    return e

def simulate_clone_extinction(generations,p0,p1,p2,repeats=10000,seed=42):
    stem_offspring(p0,p1,p2)
    if type(generations) is not int or not 0<=generations<=15 or type(repeats) is not int or repeats<=0:
        raise ValueError("invalid simulation size")
    rng=Random(seed)
    extinct=0
    for _ in range(repeats):
        size=1
        for _ in range(generations):
            draws=(rng.random() for _ in range(size))
            size=sum(0 if x<p0 else 1 if x<p0+p1 else 2 for x in draws)
        extinct+=size==0
    return extinct/repeats

def turnover_events(t,initial,birth,death):
    """Viable expectation, exposure, cumulative divisions and losses."""
    if not all(isfinite(x) and x>=0 for x in (t,initial,birth,death)):
        raise ValueError("invalid domain")
    if initial==0: return 0.,0.,0.,0.
    r=Fraction(birth)-Fraction(death)
    exposure=Fraction(initial)*_integral_factor(r,Fraction(t))
    return (_scaled_exp(Fraction(initial),r*Fraction(t)),_float(exposure),
            _float(Fraction(birth)*exposure),_float(Fraction(death)*exposure))

def marker_ratio(death,net,window):
    """Ideal marked/viable ratio for a fixed full detection window."""
    _finite(death,net,window)
    if min(death,window)<0 or Fraction(net)+Fraction(death)<0:
        raise ValueError("invalid domain")
    if death==0: return 0.
    return _float(Fraction(death)*_integral_factor(-Fraction(net),Fraction(window)))
