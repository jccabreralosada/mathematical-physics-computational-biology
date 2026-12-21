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
f,a=plot();x=np.linspace(.65,2.15,300);u=(1-np.exp(-3*(x-1)))**2-1
a.plot(x,u,color="#176d73",lw=2.6,label="Potencial con disociación")
xlocal=np.linspace(.78,1.23,70);a.plot(xlocal,-1+9*(xlocal-1)**2,"--",color="#b77b20",lw=2.4,label="Aproximación local")
a.scatter([1],[-1],color="#173746",zorder=4);a.set(xlabel="Separación relativa r/r₀", ylabel="Energía relativa U/D",ylim=(-1.15,2.3));a.axhline(0,color="#999",ls=":");a.legend(fontsize=10)
save(f,"energy_well")
# Diprotic fractions with pKa 2 and 10.
f,a=plot();p=np.linspace(0,14,400);h=10**(-p);k1=1e-2;k2=1e-10;d=h*h+k1*h+k1*k2
for y,c,l,ls in [(h*h/d,"#bb493e","C⁺","-"),(k1*h/d,"#176d73","Z (neto 0)","--"),(k1*k2/d,"#3176af","A⁻",":")]: a.plot(p,y,color=c,label=l,ls=ls,lw=2.5)
a.axvline(6,color="#777",ls=":");a.text(6.2,.48,"pI = 6",fontsize=11);a.set(xlabel="pH",ylabel="Fracción de moléculas",ylim=(-.03,1.05));a.legend(loc="center right",fontsize=10)
save(f,"amino_speciation")
# Kinetic identifiability
f,a=plot();s=np.linspace(0,18,300)
a.plot(s,10*s/(2+s),color="#176d73",lw=2.5,label="V = 10, Km = 2")
a.plot(s,20*s/(4+s),color="#bb493e",ls="--",lw=2.5,label="V = 20, Km = 4")
a.set(xlabel="Sustrato (mM)",ylabel="Velocidad (μM/min)");a.legend(loc="lower right",fontsize=10);a.axvspan(0,.5,color="#b77b20",alpha=.14)
save(f,"identifiability")
# Electrochemical axes: matrix minus outside, protons inward.
f,a=plot();psi=np.linspace(-.18,.08,250);T=310;R=8.314462618;F=96485.33212
for ph,c,ls in [(0,"#3176af","--"),(.5,"#176d73","-"),(1,"#bb493e",":")]:
    a.plot(1000*psi,(-R*T*np.log(10)*ph+F*psi)/1000,color=c,lw=2.4,ls=ls,label=f"ΔpH = {ph:g}")
a.axhline(0,color="#666",lw=1);a.set(xlabel="Δψ matriz − exterior (mV)",ylabel="Δμ H⁺ (kJ/mol)");a.legend(fontsize=10,loc="upper left")
save(f,"proton_energy")
