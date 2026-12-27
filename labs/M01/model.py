"""M01: cálculos deterministas de datos sintéticos; biblioteca estándar."""
import math

def finite(*values):
    if not all(math.isfinite(v) for v in values):
        raise ValueError('finite values required')

def moles(mass_g, molar_mass):
    finite(mass_g, molar_mass)
    if mass_g < 0 or molar_mass <= 0: raise ValueError('invalid mass')
    return mass_g / molar_mass

def dilution(stock_molar, target_molar, final_ml):
    finite(stock_molar,target_molar,final_ml)
    if not 0 <= target_molar <= stock_molar or stock_molar <= 0 or final_ml <= 0:
        raise ValueError('invalid dilution')
    return target_molar * final_ml / stock_molar

def fraction(pH,pKa):
    finite(pH,pKa)
    d = pH-pKa
    if d >= 0: return 1/(1+10**(-d))
    r = 10**d
    return r/(1+r)

def weak_acid(ka,c):
    finite(ka,c)
    if ka <= 0 or c <= 0: raise ValueError('positive Ka and concentration required')
    # Positive root, without cancellation; neglects water autoionization.
    return 2*c/(1+math.sqrt(1+4*c/ka))

def buffer(pka,acid,base):
    finite(pka,acid,base)
    if acid<=0 or base<=0: raise ValueError('buffer depleted')
    return pka+math.log10(base)-math.log10(acid)

def complement(seq):
    seq=seq.upper()
    if not seq or set(seq)-set('ACGT'): raise ValueError('canonical DNA required')
    return seq.translate(str.maketrans('ACGT','TGCA'))[::-1]

def velocity(s,km,vmax):
    finite(s,km,vmax)
    if s<0 or km<=0 or vmax<0: raise ValueError('invalid kinetic parameters')
    return vmax*s/(km+s)

def fit_grid(ss,ys):
    # Exhaustive finite grid, not an uncertainty estimate.
    if not ss or len(ss)!=len(ys): raise ValueError('paired observations required')
    finite(*ss,*ys)
    if any(s<0 for s in ss): raise ValueError('nonnegative substrate required')
    def sse(km,vmax): return sum((y-velocity(s,km,vmax))**2 for s,y in zip(ss,ys))
    return min((sse(k/10,v/10),k/10,v/10) for k in range(1,61) for v in range(1,201))

def metabolic_balance(glucose):
    finite(glucose)
    if glucose<0: raise ValueError('negative amount')
    return dict(glucose=glucose,pyruvate=2*glucose,atp_invest=2*glucose,atp_gross=4*glucose,atp_glycolysis=2*glucose,nadh_cytosol=2*glucose,nadh_matrix=8*glucose,co2=6*glucose,fad_equiv=2*glucose,atp_substrate_net=4*glucose)

def atp_estimate(g,shuttle):
    b=metabolic_balance(g)
    factor={'malate_aspartate':2.5,'glycerol_phosphate':1.5}[shuttle]
    return b['atp_substrate_net']+2.5*b['nadh_matrix']+1.5*b['fad_equiv']+factor*b['nadh_cytosol']

def proton_energy(temp_k,delta_ph,delta_psi):
    finite(temp_k,delta_ph,delta_psi)
    if temp_k<=0: raise ValueError('temperature must be positive')
    return (-8.314462618*temp_k*math.log(10)*delta_ph+96485.33212*delta_psi)/1000

def steady_state(inp,k):
    finite(inp,k)
    if inp<0 or k<=0: raise ValueError('invalid flow parameters')
    return inp/k,inp

def buffer_capacity(total_molar, pH, pKa):
    """Contribution of ideal monoprotic pair, mol/L per pH unit."""
    finite(total_molar,pH,pKa)
    if total_molar <= 0: raise ValueError('positive concentration required')
    f=fraction(pH,pKa)
    return total_molar*math.log(10)*f*(1-f)

def amino_fractions(pH,pKa1,pKa2):
    """Fractions C+, zwitterion, A-; log-weight scaling avoids overflow."""
    finite(pH,pKa1,pKa2)
    if pKa1>pKa2: raise ValueError('ordered dissociation constants required')
    exponents=(0,pH-pKa1,2*pH-pKa1-pKa2)
    finite(*exponents)
    shift=max(exponents)
    weights=[10**(a-shift) for a in exponents]
    total=sum(weights)
    return tuple(w/total for w in weights)

def complex_fraction(t,k1,kback,kcat,s):
    """Fraction ES/Etotal from zero ES with substrate fixed."""
    finite(t,k1,kback,kcat,s)
    if t<0 or k1<=0 or min(kback,kcat,s)<0 or kcat+kback<=0:
        raise ValueError('invalid kinetics')
    rate=k1*s+kback+kcat
    return k1*s/rate*(-math.expm1(-rate*t))

def gibbs_reaction(standard_kj,temp_k,quotient):
    finite(standard_kj,temp_k,quotient)
    if temp_k<=0 or quotient<=0: raise ValueError('positive T and Q required')
    return standard_kj+8.314462618*temp_k*math.log(quotient)/1000

def approach_steady_state(t,inp,k,x0):
    finite(t,inp,k,x0)
    if t<0 or inp<0 or k<=0 or x0<0: raise ValueError('invalid flow parameters')
    x,_=steady_state(inp,k)
    return x+(x0-x)*math.exp(-k*t)

def standard_addition(added, unspiked, spiked, blank, sample_fraction):
    """Two-point linear standard addition at matched final volume."""
    finite(added,unspiked,spiked,blank,sample_fraction)
    if added<=0 or not 0<sample_fraction<=1 or unspiked<blank or spiked<=unspiked:
        raise ValueError('invalid calibration observations')
    slope=(spiked-unspiked)/added
    return slope,(unspiked-blank)/(slope*sample_fraction)

def born_transfer(z,radius_nm,eps_from,eps_to):
    """Electrostatic continuum transfer contribution, kJ/mol."""
    finite(z,radius_nm,eps_from,eps_to)
    if min(radius_nm,eps_from,eps_to)<=0:
        raise ValueError('positive radius and permittivities required')
    k=8.9875517923e9
    e=1.602176634e-19
    avogadro=6.02214076e23
    return k*(z*e)**2*avogadro/(2*radius_nm*1e-9*1000)*(1/eps_to-1/eps_from)
