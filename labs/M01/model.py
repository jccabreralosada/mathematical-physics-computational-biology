"""M01: cálculos deterministas de datos sintéticos; biblioteca estándar."""
import math
from fractions import Fraction
from decimal import Decimal, localcontext

def checked(x, *, positive=False):
    try:
        result=float(x)
    except (OverflowError, ValueError) as exc:
        raise ValueError("result outside finite float range") from exc
    if not math.isfinite(result) or (positive and result <= 0):
        raise ValueError("result outside representable range")
    return result

def decay(rate):
    return 1.0 if rate > 746 else -math.expm1(-float(rate))

def finite(*values):
    try:
        valid=all(type(v) in (int,float) and math.isfinite(v) for v in values)
    except OverflowError:
        valid=False
    if not valid:
        raise ValueError('finite values required')

def moles(mass_g, molar_mass):
    finite(mass_g, molar_mass)
    if mass_g < 0 or molar_mass <= 0: raise ValueError('invalid mass')
    return checked(Fraction(mass_g) / Fraction(molar_mass), positive=mass_g>0)

def dilution(stock_molar, target_molar, final_ml):
    finite(stock_molar,target_molar,final_ml)
    if not 0 <= target_molar <= stock_molar or stock_molar <= 0 or final_ml <= 0:
        raise ValueError('invalid dilution')
    return checked(Fraction(target_molar)*Fraction(final_ml)/Fraction(stock_molar), positive=target_molar>0)

def fraction(pH,pKa):
    finite(pH,pKa)
    d = Fraction(pH)-Fraction(pKa)
    if d > 324: return 1.0
    if d < -324: return 0.0
    d=float(d)
    if d >= 0: return 1/(1+10**(-d))
    r = 10**d
    return r/(1+r)

def weak_acid(ka,c):
    finite(ka,c)
    if ka <= 0 or c <= 0: raise ValueError('positive Ka and concentration required')
    # Positive root, without cancellation; neglects water autoionization.
    with localcontext() as ctx:
        ctx.prec=60
        a,b=Decimal(ka),Decimal(c)
        return checked(2*b/(1+(1+4*b/a).sqrt()),positive=True)

def buffer(pka,acid,base):
    finite(pka,acid,base)
    if acid<=0 or base<=0: raise ValueError('buffer depleted')
    return checked(Fraction(pka)+Fraction(math.log10(base))-Fraction(math.log10(acid)))

def complement(seq):
    if not isinstance(seq,str): raise ValueError('canonical DNA string required')
    seq=seq.upper()
    if not seq or set(seq)-set('ACGT'): raise ValueError('canonical DNA required')
    return seq.translate(str.maketrans('ACGT','TGCA'))[::-1]

def velocity(s,km,vmax):
    finite(s,km,vmax)
    if s<0 or km<=0 or vmax<0: raise ValueError('invalid kinetic parameters')
    return checked(Fraction(vmax)*Fraction(s)/(Fraction(km)+Fraction(s)),positive=vmax>0 and s>0)

def fit_grid(ss,ys):
    # Exhaustive finite grid, not an uncertainty estimate.
    if not ss or len(ss)!=len(ys): raise ValueError('paired observations required')
    finite(*ss,*ys)
    if any(s<0 for s in ss): raise ValueError('nonnegative substrate required')
    def sse(km,vmax): return sum((Fraction(y)-Fraction(velocity(s,km,vmax)))**2 for s,y in zip(ss,ys))
    error,k,v=min((sse(k/10,v/10),k/10,v/10) for k in range(1,61) for v in range(1,201))
    return checked(error),k,v

def metabolic_balance(glucose):
    finite(glucose)
    if glucose<0: raise ValueError('negative amount')
    g=Fraction(glucose)
    return {key:checked(n*g) for key,n in dict(glucose=1,pyruvate=2,atp_invest=2,atp_gross=4,atp_glycolysis=2,nadh_cytosol=2,nadh_matrix=8,co2=6,fad_equiv=2,atp_substrate_net=4).items()}

def atp_estimate(g,shuttle):
    b=metabolic_balance(g)
    factors={'malate_aspartate':2.5,'glycerol_phosphate':1.5}
    if not isinstance(shuttle,str) or shuttle not in factors: raise ValueError('unknown shuttle')
    factor=factors[shuttle]
    return checked(Fraction(b['atp_substrate_net'])+Fraction(2.5)*Fraction(b['nadh_matrix'])+Fraction(1.5)*Fraction(b['fad_equiv'])+Fraction(factor)*Fraction(b['nadh_cytosol']))

def proton_energy(temp_k,delta_ph,delta_psi):
    finite(temp_k,delta_ph,delta_psi)
    if temp_k<=0: raise ValueError('temperature must be positive')
    q=Fraction
    return checked((-q(8.314462618)*q(temp_k)*q(math.log(10))*q(delta_ph)+q(96485.33212)*q(delta_psi))/1000)

def steady_state(inp,k):
    finite(inp,k)
    if inp<0 or k<=0: raise ValueError('invalid flow parameters')
    return checked(Fraction(inp)/Fraction(k),positive=inp>0),inp

def buffer_capacity(total_molar, pH, pKa):
    """Contribution of ideal monoprotic pair, mol/L per pH unit."""
    finite(total_molar,pH,pKa)
    if total_molar <= 0: raise ValueError('positive concentration required')
    with localcontext() as ctx:
        ctx.prec=60
        d=abs(Decimal(pH)-Decimal(pKa))
        # Beyond this exponent even the largest accepted total cannot
        # yield a nonzero binary64 result.
        if d > 650: return 0.0
        r=Decimal(10)**(-d)
        return checked(Decimal(total_molar)*Decimal(10).ln()*r/(1+r)**2)

def amino_fractions(pH,pKa1,pKa2):
    """Fractions C+, zwitterion, A-; log-weight scaling avoids overflow."""
    finite(pH,pKa1,pKa2)
    if pKa1>pKa2: raise ValueError('ordered dissociation constants required')
    h,k1,k2=map(Fraction,(pH,pKa1,pKa2))
    exponents=(0,h-k1,2*h-k1-k2)
    shift=max(exponents)
    weights=[0.0 if a-shift < -324 else 10**float(a-shift) for a in exponents]
    total=sum(weights)
    return tuple(w/total for w in weights)

def complex_fraction(t,k1,kback,kcat,s):
    """Fraction ES/Etotal from zero ES with substrate fixed."""
    finite(t,k1,kback,kcat,s)
    if t<0 or k1<=0 or min(kback,kcat,s)<0 or kcat+kback<=0:
        raise ValueError('invalid kinetics')
    binding=Fraction(k1)*Fraction(s)
    rate=binding+Fraction(kback)+Fraction(kcat)
    return float(binding/rate)*decay(rate*Fraction(t))

def gibbs_reaction(standard_kj,temp_k,quotient):
    finite(standard_kj,temp_k,quotient)
    if temp_k<=0 or quotient<=0: raise ValueError('positive T and Q required')
    return checked(Fraction(standard_kj)+Fraction(8.314462618)*Fraction(temp_k)*Fraction(math.log(quotient))/1000)

def approach_steady_state(t,inp,k,x0):
    finite(t,inp,k,x0)
    if t<0 or inp<0 or k<=0 or x0<0: raise ValueError('invalid flow parameters')
    r=Fraction(k)*Fraction(t)
    if r==0: return checked(x0)
    if r< Fraction(1,10**20):
        # For tiny r, 1-exp(-r) ~ r; keep the ratio before rounding.
        alpha=r-r*r/2
        return checked(Fraction(x0)*(1-alpha)+Fraction(inp)*alpha/Fraction(k))
    with localcontext() as ctx:
        ctx.prec=80
        # Evaluate survival independently: 1-alpha would cancel for large r.
        survival=Decimal(0) if r>1500 else (-Decimal(r.numerator)/Decimal(r.denominator)).exp()
        return checked(Decimal(x0)*survival+Decimal(inp)/Decimal(k)*(1-survival))

def standard_addition(added, unspiked, spiked, blank, sample_fraction):
    """Two-point linear standard addition at matched final volume."""
    finite(added,unspiked,spiked,blank,sample_fraction)
    if added<=0 or not 0<sample_fraction<=1 or unspiked<blank or spiked<=unspiked:
        raise ValueError('invalid calibration observations')
    slope=(Fraction(spiked)-Fraction(unspiked))/Fraction(added)
    concentration=(Fraction(unspiked)-Fraction(blank))/(slope*Fraction(sample_fraction))
    return checked(slope,positive=True),checked(concentration,positive=unspiked>blank)

def born_transfer(z,radius_nm,eps_from,eps_to):
    """Electrostatic continuum transfer contribution, kJ/mol."""
    finite(z,radius_nm,eps_from,eps_to)
    if min(radius_nm,eps_from,eps_to)<=0:
        raise ValueError('positive radius and permittivities required')
    k=8.9875517923e9
    e=1.602176634e-19
    avogadro=6.02214076e23
    q=Fraction
    return checked(q(k)*(q(z)*q(e))**2*q(avogadro)/(2*q(radius_nm)*q(1e-9)*1000)*(1/q(eps_to)-1/q(eps_from)))

def weak_acid_with_water(ka,c,kw=1e-14):
    """Ideal monoprotic acid in pure water, concentrations in mol/L."""
    finite(ka,c,kw)
    if ka<=0 or c<0 or kw<=0: raise ValueError('invalid equilibrium parameters')
    with localcontext() as ctx:
        ctx.prec=60
        a,b,w=map(Decimal,(ka,c,kw))
        lo=w.sqrt(); hi=lo+b
        # Geometric bisection maintains relative scale even for extreme
        # synthetic parameters. Charge-balance residual is increasing.
        for _ in range(220):
            h=(lo*hi).sqrt()
            if h==lo or h==hi: break
            g=h-w/h-b*a/(a+h)
            if g>0: hi=h
            else: lo=h
        return checked((lo*hi).sqrt(),positive=True)

def pc_chain_pairs(total_c,total_db,chain_lengths=(14,16,18,20)):
    """Unordered candidate acyl pairs in a deliberately restricted search space."""
    if not all(type(x) is int for x in (total_c,total_db,*chain_lengths)) or total_c<4 or total_db<0 or any(x<2 for x in chain_lengths):
        raise ValueError('invalid chain counts')
    pairs=set()
    for a in set(chain_lengths):
        b=total_c-a
        if b not in chain_lengths: continue
        # Only enumerate feasible unsaturation counts for both chains.
        for d in range(max(0,total_db-(b-2)),min(total_db,a-2)+1):
            e=total_db-d
            if d<=a-2 and e<=b-2: pairs.add(tuple(sorted(((a,d),(b,e)))))
    return sorted(pairs)

def pc_mass(total_c,total_db):
    """Neutral diacyl PC monoisotopic mass and protonated m/z (no ethers/rings)."""
    if type(total_c) is not int or type(total_db) is not int or total_c<4 or not 0<=total_db<=total_c-4:
        raise ValueError('invalid acyl counts')
    h=16+2*total_c-2*total_db
    neutral=12*(total_c+8)+Fraction(1.00782503223)*h+Fraction(14.00307400443)+8*Fraction(15.99491461957)+Fraction(30.97376199842)
    return checked(neutral,positive=True),checked(neutral+Fraction(1.00727646662),positive=True)

def peptide_charge(pH, basic_pka, acidic_pka):
    """Mean charge (elementary units) of independent, monovalent sites."""
    finite(pH,*basic_pka,*acidic_pka)
    return sum(fraction(k,pH) for k in basic_pka)-sum(fraction(pH,k) for k in acidic_pka)

def peptide_pi(basic_pka,acidic_pka):
    """Zero of the independent-site charge; requires both types of site."""
    if not basic_pka or not acidic_pka: raise ValueError('both site types required')
    finite(*basic_pka,*acidic_pka)
    # The narrow educational solver uses a documented numerical domain;
    # its high precision preserves tiny residuals through charge plateaux.
    if any(abs(k)>100 for k in (*basic_pka,*acidic_pka)):
        raise ValueError('pI solver supports pKa in [-100, 100]')
    with localcontext() as ctx:
        ctx.prec=256
        basic=list(map(Decimal,basic_pka)); acidic=list(map(Decimal,acidic_pka))
        margin=Decimal(2+math.ceil(math.log10(len(basic)+len(acidic))))
        lo=min(*basic,*acidic)-margin; hi=max(*basic,*acidic)+margin
        def charge(h):
            return sum(1/(1+Decimal(10)**(h-k)) for k in basic)-sum(1/(1+Decimal(10)**(k-h)) for k in acidic)
        for _ in range(150):
            mid=(lo+hi)/2
            q=charge(mid)
            if q==0: return float(mid)
            if q>0: lo=mid
            else: hi=mid
        return float((lo+hi)/2)

def assay_rate(times,signal,blank,calibration):
    """OLS slope of paired blank-subtracted signal, in concentration/time."""
    if not len(times)==len(signal)==len(blank) or len(times)<2:
        raise ValueError('paired time series required')
    finite(*times,*signal,*blank,calibration)
    if calibration<=0 or any(b<=a for a,b in zip(times,times[1:])):
        raise ValueError('positive calibration and increasing time required')
    tt=list(map(Fraction,times))
    mean=sum(tt)/len(tt)
    net=[Fraction(s)-Fraction(b) for s,b in zip(signal,blank)]
    slope=sum((t-mean)*y for t,y in zip(tt,net))/sum((t-mean)**2 for t in tt)
    intercept=sum(net)/len(net)-slope*mean
    residual=max(abs(y-(intercept+slope*t)) for t,y in zip(tt,net))
    return checked(slope/Fraction(calibration)),checked(residual)

def tracer_fraction(t,pool,flux,enrichment,initial=0):
    """One well-mixed constant pool with one source and isotope-neutral loss."""
    finite(t,pool,flux,enrichment,initial)
    if t<0 or pool<=0 or flux<0 or not 0<=enrichment<=1 or not 0<=initial<=1:
        raise ValueError('invalid tracer model')
    r=Fraction(flux)*Fraction(t)/Fraction(pool)
    if r< Fraction(1,10**20):
        alpha=r-r*r/2
        return checked(Fraction(initial)*(1-alpha)+Fraction(enrichment)*alpha)
    with localcontext() as ctx:
        ctx.prec=80
        survival=Decimal(0) if r>1500 else (-Decimal(r.numerator)/Decimal(r.denominator)).exp()
        return checked(Decimal(initial)*survival+Decimal(enrichment)*(1-survival))

def tracer_flux(t,pool,enrichment,observed):
    """Invert one-pool tracer fraction from initially unlabeled material."""
    finite(t,pool,enrichment,observed)
    if t<=0 or pool<=0 or not 0<=observed<enrichment<=1:
        raise ValueError('need positive time, pool and unsaturated enrichment')
    if observed==0: return 0.0
    with localcontext() as ctx:
        ctx.prec=80
        o,e,p,dt=map(Decimal,(observed,enrichment,pool,t))
        # Compute -log(1-r) by series for tiny r to avoid cancellation.
        r=o/e
        if r < Decimal("1e-25"):
            log_term=r+r*r/2
        else:
            log_term=(e/(e-o)).ln()
        return checked(p/dt*log_term,positive=True)

def respiration_metrics(basal,atp_block,uncoupled,residual):
    """Operational OCR differences, not direct ATP or proton flux measurements."""
    finite(basal,atp_block,uncoupled,residual)
    if not 0<=residual<=atp_block<=basal or basal<=residual or uncoupled<residual:
        raise ValueError('invalid ideal OCR sequence')
    b,a,u,r=map(Fraction,(basal,atp_block,uncoupled,residual))
    mito=b-r; linked=b-a; leak=a-r; maximum=u-r
    return {key:checked(x) for key,x in dict(mito_basal=mito,atp_linked=linked,leak=leak,maximum=maximum,reserve=u-b,coupling=linked/mito).items()}
