"""Synthetic models for M02; standard library, no clinical data."""
from math import pi, exp, log, sqrt, isfinite
from itertools import product
from random import Random

R=8.314462618
F=96485.33212
def sphere(radius):
    if radius<=0: raise ValueError("radius must be positive")
    return 4*pi*radius**2, 4*pi*radius**3/3, 3/radius
def flux_capacity(radius, surface_flux, demand):
    """Spherical capacity per volume and dimensionless capacity/demand."""
    if not all(isfinite(x) for x in (radius,surface_flux,demand)) or radius<=0 or surface_flux<0 or demand<=0:
        raise ValueError("invalid domain")
    capacity=3*surface_flux/radius
    return capacity, capacity/demand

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
    return (tp,fp,fn,tn),(tp+fp)*pixel_size**2,tp/union if union else None

def relaxation(t, radius, permeability, initial=0., external=1.):
    if t<0 or radius<=0 or permeability<0: raise ValueError("invalid domain")
    return external+(initial-external)*exp(-3*permeability*t/radius)
def nernst(outside, inside, z, temperature=310.):
    if min(outside,inside,temperature)<=0 or not z: raise ValueError("invalid domain")
    return R*temperature/(z*F)*log(outside/inside)
def electrochemical(outside, inside, z, voltage, temperature=310.):
    """Free energy J/mol for outside -> inside; voltage inside minus outside."""
    if min(outside,inside,temperature)<=0: raise ValueError("invalid domain")
    return R*temperature*log(inside/outside)+z*F*voltage
def osmotic_pressure(delta_concentration, temperature=310.):
    """Pa; concentration difference mol/m³."""
    return R*temperature*delta_concentration
def diffusion_time(distance, diffusivity):
    if distance<0 or diffusivity<=0: raise ValueError("invalid domain")
    return distance**2/(2*diffusivity)
def walk_msd(steps, walks, step_length=1., seed=42):
    if steps<0 or walks<=0: raise ValueError("invalid domain")
    rng=Random(seed)
    return sum((step_length*sum(rng.choice((-1,1)) for _ in range(steps)))**2 for _ in range(walks))/walks
def occupancy(ligand,kd):
    if ligand<0 or kd<=0: raise ValueError("invalid domain")
    return ligand/(kd+ligand)
def signal(t, activation, decay, initial=0.):
    if t<0 or activation<0 or decay<=0: raise ValueError("invalid domain")
    steady=activation/decay
    return steady+(initial-steady)*exp(-decay*t)
def growth(t,initial,birth,death):
    if min(t,initial,birth,death)<0: raise ValueError("invalid domain")
    return initial*exp((birth-death)*t)
def orientations(n):
    if type(n) is not int or not 0<=n<=16: raise ValueError("n must be 0..16")
    return list(product((0,1),repeat=n))
def renewal(t,initial,production,loss):
    return signal(t,production,loss,initial)
