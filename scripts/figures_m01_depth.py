"""Original M01 conceptual/calculated graphics; no experimental data."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parents[1]/"assets/m01"
plt.rcParams.update({"font.size":12,"axes.spines.top":False,"axes.spines.right":False,"figure.facecolor":"white","text.color":"#173746","axes.labelcolor":"#173746"})
def save(fig,name):
    fig.tight_layout()
    fig.savefig(P/(name+".png"),dpi=115,facecolor="white")
    plt.close(fig)
def plot():
    fig,ax=plt.subplots(figsize=(6.5,3.5));ax.grid(alpha=.18);return fig,ax
# Dimensionless harmonic and Morse model, not data; r/r0.
f,a=plt.subplots(figsize=(5.3,4.1));a.grid(alpha=.18);x=np.linspace(.65,2.15,300);u=(1-np.exp(-3*(x-1)))**2-1
a.plot(x,u,color="#176d73",lw=2.6,label="Potencial con disociación")
xlocal=np.linspace(.78,1.23,70);a.plot(xlocal,-1+9*(xlocal-1)**2,"--",color="#b77b20",lw=2.4,label="Aproximación local")
a.scatter([1],[-1],color="#173746",zorder=4);a.set(xlabel="Separación relativa r/r₀", ylabel="Energía relativa U/D",ylim=(-1.15,2.3));a.axhline(0,color="#999",ls=":");a.legend(fontsize=10)
save(f,"energy_well")
# Diprotic fractions with pKa 2 and 10.
f,a=plt.subplots(figsize=(5.1,4.1));a.grid(alpha=.18);p=np.linspace(0,14,400);h=10**(-p);k1=1e-2;k2=1e-10;d=h*h+k1*h+k1*k2
for y,c,l,ls in [(h*h/d,"#bb493e","C⁺","-"),(k1*h/d,"#176d73","Z (neto 0)","--"),(k1*k2/d,"#3176af","A⁻",":")]: a.plot(p,y,color=c,label=l,ls=ls,lw=2.5)
a.axvline(6,color="#777",ls=":");a.text(6.2,.48,"pI = 6",fontsize=11);a.set(xlabel="pH",ylabel="Fracción de moléculas",ylim=(-.03,1.05));a.legend(loc="center right",fontsize=10)
save(f,"amino_speciation")
# Kinetic identifiability
f,a=plt.subplots(figsize=(5.1,4.1));a.grid(alpha=.18);s=np.linspace(0,18,300)
a.plot(s,10*s/(2+s),color="#176d73",lw=2.5,label="V = 10, Km = 2")
a.plot(s,20*s/(4+s),color="#bb493e",ls="--",lw=2.5,label="V = 20, Km = 4")
a.set(xlabel="Sustrato (mM)",ylabel="Velocidad (μM/min)");a.legend(loc="lower right",fontsize=10);a.axvspan(0,.5,color="#b77b20",alpha=.14)
save(f,"identifiability")
# Electrochemical axes: matrix minus outside, protons inward.
f,a=plt.subplots(figsize=(5.1,4.1));a.grid(alpha=.18);psi=np.linspace(-.18,.08,250);T=310;R=8.314462618;F=96485.33212
for ph,c,ls in [(0,"#3176af","--"),(.5,"#176d73","-"),(1,"#bb493e",":")]:
    a.plot(1000*psi,(-R*T*np.log(10)*ph+F*psi)/1000,color=c,lw=2.4,ls=ls,label=f"ΔpH = {ph:g}")
a.axhline(0,color="#666",lw=1);a.set(xlabel="Δψ matriz − exterior (mV)",ylabel="Δμ H⁺ (kJ/mol)");a.legend(fontsize=10,loc="upper left")
save(f,"proton_energy")

# Standard additions at matched matrix and dilution (synthetic).
f,a=plt.subplots(figsize=(5.4,4.2))
x=np.linspace(-1,0,100)
a.plot(x,120*(1+x),color="#176d73",lw=2,ls=":",label="Extrapolación")
x=np.linspace(0,1.05,100)
a.plot(x,120*(1+x),color="#176d73",lw=2.3,label="Adición estándar")
a.scatter([0,.5,1],[120,180,240],color="#176d73",zorder=3)
x=np.linspace(0,1.05,100)
a.plot(x,200*x,color="#3176af",ls="--",lw=2.1,label="Externa (referencia)")
a.axhline(0,color="#555",lw=1)
a.axvline(0,color="#555",lw=1,ls=":")
a.scatter([-1],[0],color="#173746",zorder=4)
a.set(xlabel="Estándar añadido (mM)",ylabel="Señal corregida (u. a.)",xlim=(-1.12,1.1),ylim=(-12,260))
a.legend(frameon=False,fontsize=10);a.grid(alpha=.15);save(f,"standard_addition")
# Ideal Born contribution for illustrative radii, not measured ion data.
f,a=plt.subplots(figsize=(5.4,4.2))
r=np.linspace(.075,.25,200)
factor=8.9875517923e9*1.602176634e-19**2*6.02214076e23/(2*r*1e-9*1000)
for eps,color,ls in [(4,"#176d73","-"),(20,"#3176af","--")]:
    a.plot(r,factor*(1/eps-1/80),color=color,ls=ls,lw=2.4,label=f"Destino: εᵣ = {eps}")
a.scatter([.1,.14],[164.98585595341632,117.84703996672594],color="#173746",zorder=3)
a.set(xlabel="Radio efectivo (nm)",ylabel="Contribución (kJ/mol)",ylim=(0,240))
a.legend(frameon=False,fontsize=10);a.grid(alpha=.15);save(f,"born_transfer")

# Complete acid equilibria in pure water, same ideal model as the lab.
import sys
sys.path.insert(0,str(P.parents[1]/"labs/M01"))
from model import weak_acid_with_water, weak_acid, pc_chain_pairs, pc_mass
f,a=plt.subplots(figsize=(5.1,4.0))
c=np.logspace(-10,-2,220);ka=1e-5
a.semilogx(c,[-np.log10(weak_acid_with_water(ka,v)) for v in c],color="#176d73",lw=2.6,label="Con agua")
a.semilogx(c,[-np.log10(weak_acid(ka,v)) for v in c],color="#bb493e",ls="--",lw=2.3,label="Sin agua")
a.axhline(7,color="#555",ls=":",label="Neutralidad (25 °C)")
a.set(xlabel="Concentración formal (mol/L)",ylabel="pH ideal",ylim=(3,10.4))
a.legend(fontsize=10,frameon=False);a.grid(alpha=.17);save(f,"acid_water")
# Equal masses, independent structural candidates; schematic, not spectra.
f,a=plt.subplots(figsize=(4.5,4.0));a.set(xlim=(0,1),ylim=(0,1));a.axis("off")
for i,pair in enumerate(pc_chain_pairs(34,1)):
    y=.88-i*.18
    a.text(.06,y," + ".join(f"{n}:{d}" for n,d in pair),ha="left",va="center",fontsize=13,color="#173746")
    a.annotate("",xy=(.58,.61),xytext=(.43,y),arrowprops={"arrowstyle":"->","color":"#176d73","lw":1.5})
a.text(.77,.61,f"PC 34:1\n{pc_mass(34,1)[1]:.4f}\nm/z (+1)",ha="center",va="center",fontsize=13,bbox={"boxstyle":"round,pad=.45","fc":"#e8f5f4","ec":"#176d73"})
a.text(.5,.12,"Misma masa, distinta composición de cadenas",ha="center",fontsize=11)
save(f,"pc_ambiguity")

# Independent-site mean charge, not measured electrophoretic mobility.
from model import peptide_charge
f,a=plt.subplots(figsize=(5.1,4.1));ph=np.linspace(1,13,300)
for label,b,c,col,ls in [('DDA',(8,),(3.1,3.9,3.9),'#bb493e','-'),('KKA',(8,10.5,10.5),(3.1,),'#176d73','--'),('AAA',(8,),(3.1,),'#3176af',':')]:
    a.plot(ph,[peptide_charge(v,b,c) for v in ph],color=col,ls=ls,lw=2.5,label=label)
a.axhline(0,color='#555',lw=1);a.axvline(7,color='#777',ls=':',lw=1)
a.set(xlabel='pH',ylabel='Carga media (unidades e)',ylim=(-3.2,3.2))
a.grid(alpha=.15);a.legend(frameon=False,fontsize=10);save(f,'peptide_charge')
# Synthetic measured signals and paired blank subtraction.
f,a=plt.subplots(figsize=(5.1,4.1));t=np.array([0,1,2]);sample=.2+.025*t;blank=.1+.005*t
for y,col,ls,m,label in [(sample,'#176d73','-','o','Muestra'),(blank,'#bb493e','--','s','Blanco'),(sample-blank,'#3176af',':','^','Neta')]:
    a.plot(t,y,color=col,ls=ls,lw=2.2,marker=m,label=label)
a.set(xlabel='Tiempo (min)',ylabel='Absorbancia (u. a.)',xticks=t,ylim=(.085,.275))
a.grid(alpha=.15);a.legend(frameon=False,fontsize=10);save(f,'assay_progress')

# Isotope step labeling of one well-mixed pool, calculated, no empirical data.
from model import tracer_fraction, respiration_metrics
f,a=plt.subplots(figsize=(5.1,4.1));ts=np.linspace(0,20,240)
for J,col,ls in [(1,'#176d73','-'),(5,'#bb493e','--')]:
    a.plot(ts,[tracer_fraction(t,10,J,.8) for t in ts],color=col,ls=ls,lw=2.5,label=f'J = {J} μmol/min')
    a.scatter([2],[tracer_fraction(2,10,J,.8)],color=col,zorder=5)
a.axhline(.8,color='#555',ls=':',label='Enriquecimiento 0,8')
a.set(xlabel='Tiempo (min)',ylabel='Fracción marcada',ylim=(0,.86))
a.grid(alpha=.15);a.legend(frameon=False,fontsize=10,loc='lower right');save(f,'tracer_turnover')
# Operational OCR decomposition; hatched bars are residual, not ATP.
f,a=plt.subplots(figsize=(5.1,4.2));data=[respiration_metrics(100,40,150,15),respiration_metrics(100,70,120,15)]
x=np.arange(2);bas=np.zeros(2)
for vals,c,h,label in [([d['atp_linked'] for d in data],'#176d73','','Asociado a ATP'),([d['leak'] for d in data],'#d9ad55','//','Asociado a fuga'),([15,15],'#bfcad0','..','Residual')]:
    a.bar(x-.18,vals,bottom=bas,width=.33,color=c,edgecolor='#173746',hatch=h,label=label);bas+=vals
a.bar(x+.18,[150,120],width=.28,facecolor='none',edgecolor='#bb493e',lw=2,label='Máximo total')
a.set(xticks=x,xticklabels=['A','B'],ylabel='OCR (pmol O₂/min/u.)',ylim=(0,180))
a.legend(frameon=False,fontsize=9,loc='upper center',ncol=2);a.grid(axis='y',alpha=.15);save(f,'ocr_partition')
