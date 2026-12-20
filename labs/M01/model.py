"""M01 deterministic calculations; all data synthetic, no external dependencies."""
import math
def moles(mass_g,molar_mass): return mass_g/molar_mass
def dilution(stock_molar,target_molar,final_ml): return target_molar*final_ml/stock_molar
def fraction(pH,pKa): return 1/(1+10**(pKa-pH))
def weak_acid(ka,c):
    # Rationalize quadratic root to avoid cancellation.
    return 2*ka*c/(ka+math.sqrt(ka**2+4*ka*c))
def buffer(pka,acid,base):
    if acid<=0 or base<=0: raise ValueError('buffer depleted')
    return pka+math.log10(base/acid)
def complement(seq): return seq.translate(str.maketrans('ACGT','TGCA'))[::-1]
def velocity(s,km,vmax):
    if s<0 or km<=0 or vmax<0: raise ValueError('invalid kinetic parameters')
    return vmax*s/(km+s)
def fit_grid(ss,ys):
    # transparent exhaustive grid, not an uncertainty estimate
    if not ss or len(ss)!=len(ys): raise ValueError('paired observations required')
    def sse(km,vmax): return sum((y-velocity(s,km,vmax))**2 for s,y in zip(ss,ys))
    return min((sse(k/10,v/10),k/10,v/10) for k in range(1,61) for v in range(1,201))
def metabolic_balance(glucose):
    if glucose<0: raise ValueError('negative amount')
    return dict(glucose=glucose,pyruvate=2*glucose,atp_invest=2*glucose,atp_gross=4*glucose,atp_glycolysis=2*glucose,nadh_cytosol=2*glucose,nadh_matrix=8*glucose,co2=6*glucose,fad_equiv=2*glucose,atp_substrate_net=4*glucose)
def atp_estimate(g,shuttle):
    b=metabolic_balance(g)
    factor={'malate_aspartate':2.5,'glycerol_phosphate':1.5}[shuttle]
    return b['atp_substrate_net']+2.5*b['nadh_matrix']+1.5*b['fad_equiv']+factor*b['nadh_cytosol']
def proton_energy(temp_k,delta_ph,delta_psi):
    return (-8.314462618*temp_k*math.log(10)*delta_ph+96485.33212*delta_psi)/1000
def steady_state(inp,k): return inp/k,inp
