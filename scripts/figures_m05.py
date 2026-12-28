"""Original mathematical diagrams generated from explicit synthetic quantities."""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
OUT=Path(__file__).resolve().parents[1]/"assets/m05"
OUT.mkdir(exist_ok=True)
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,"axes.labelsize":11,"legend.fontsize":9,"figure.dpi":120})
teal="#16717a"; gold="#a46c18"; blue="#406da0"; red="#ae4a43"
def make():
    return plt.subplots(figsize=(6.6,3.5),layout="constrained")
def save(fig,name):
    fig.savefig(OUT/(name+".png"),dpi=145,facecolor="white"); plt.close(fig)
def linevec(ax,v,color,label,origin=(0,0)):
    ax.quiver(*origin,*v,angles="xy",scale_units="xy",scale=1,color=color,label=label,width=.013)
fig,ax=plt.subplots(figsize=(4.8,3.7),layout='constrained'); x=np.linspace(0,18,160); ax.plot(x,12*x/(3+x),color=teal,label="Saturación"); ax.axhline(12,color=gold,ls="--",label="Límite V=12");ax.scatter([6],[8],color=red,label="c=6, señal=8");ax.set(xlabel="Concentración (u. relativas)",ylabel="Señal (u. relativas)",ylim=(0,13));ax.legend();save(fig,"functions")
fig,ax=plt.subplots(figsize=(4.3,4.3),layout='constrained');linevec(ax,(3,1),blue,"Vector x");linevec(ax,(1,2),teal,"Proyección");linevec(ax,(2,-1),gold,"Residuo",origin=(1,2));ax.plot([-0.4,1.6],[-.8,3.2],ls=":",color="gray");ax.set(xlim=(-.5,3.6),ylim=(-.3,3.2),aspect="equal",xlabel="Coordenada 1",ylabel="Coordenada 2");ax.legend(loc="upper right");save(fig,"projection")
fig,ax=plt.subplots(figsize=(4.4,4.4),layout='constrained');t=np.linspace(0,2*np.pi,300);ax.plot(np.cos(t),np.sin(t),color=blue,label="Círculo original");ax.plot(2*np.cos(t)+np.sin(t),np.cos(t)+2*np.sin(t),color=teal,label="Imagen por A");linevec(ax,(3/2**.5,3/2**.5),red,"λ=3");linevec(ax,(1/2**.5,-1/2**.5),gold,"λ=1");ax.set(xlim=(-3,3),ylim=(-3,3),aspect="equal",xlabel="x",ylabel="y");ax.legend(loc="lower right");save(fig,"eigen")
fig,ax=plt.subplots(figsize=(4.6,3.3),layout='constrained');vals=[1,2,2,4,11];ax.scatter(vals,[0,.04,-.04,0,0],color=teal,s=55,label="Observaciones");ax.axvline(4,color=gold,label="Media=4");ax.axvline(2,color=blue,ls="--",label="Mediana=2");ax.set(xlim=(0,12),ylim=(-.45,.45),xlabel="Valor",yticks=[]);ax.legend(loc="upper right");save(fig,"descriptive")
fig,ax=plt.subplots(figsize=(4.8,3),layout="constrained");ax.set_xlim(0,6);ax.set_ylim(0,3);ax.add_patch(Circle((2.4,1.4),1.05,color=teal,alpha=.28));ax.add_patch(Circle((3.55,1.4),1.05,color=gold,alpha=.30));ax.text(1.85,1.4,"A solo",ha="center");ax.text(2.98,1.4,"A ∩ B",ha="center");ax.text(4.15,1.4,"B solo",ha="center");ax.text(.2,2.65,"Ω: espacio muestral");ax.set_aspect("equal");ax.axis("off");save(fig,"events")
fig,ax=plt.subplots(figsize=(5,4.1),layout="constrained");ax.step([-1,0,1,2,3],[0,.25,.75,1,1],where="post",color=teal,label="CDF discreta");xx=np.linspace(-1,3,200);ax.plot(xx,np.clip(xx/2,0,1),ls="--",color=gold,label="CDF uniforme [0,2]");ax.set(xlabel="x",ylabel="P(X ≤ x)",ylim=(-.04,1.07));ax.legend();save(fig,"cdf")
fig,ax=plt.subplots(figsize=(4.9,4.2),layout='constrained');k=np.arange(0,31);b=[math.comb(20,int(i))*.5**20 if i<=20 else 0 for i in k];p=[math.exp(-10)*10.**int(i)/math.factorial(int(i)) for i in k];nb=[(int(i)+1)*(1/6)**2*(5/6)**int(i) for i in k];ax.plot(k,b,"o-",ms=2,color=blue,label="Binomial (var=5)");ax.plot(k,p,"s-",ms=2,color=teal,label="Poisson (var=10)");ax.plot(k,nb,"^-",ms=2,color=gold,label="Bin. negativa (var=60)");ax.set(xlabel="Conteo k (0–30)",ylabel="Masa de probabilidad");ax.legend();save(fig,"counts")
fig,ax=plt.subplots(figsize=(4.7,3.7),layout='constrained');z=np.linspace(-4,4,400);phi=np.exp(-z*z/2)/np.sqrt(2*np.pi);ax.plot(z,phi,color=teal);ax.fill_between(z,0,phi,where=np.abs(z)<=1.96,color=teal,alpha=.22,label="Área ≈ 95%");ax.axvline(-1.96,color=gold,ls="--");ax.axvline(1.96,color=gold,ls="--");ax.set(xlabel="z (desviaciones estándar)",ylabel="Densidad");ax.legend();save(fig,"normal")
fig,ax=plt.subplots(figsize=(4.7,3.7),layout='constrained');n=np.arange(1,101);ax.plot(n,4/np.sqrt(n),color=teal,label="SE=4/√n");ax.scatter([16,64],[1,.5],color=gold,label="n=16 y 64");ax.set(xlabel="Tamaño muestral n",ylabel="Error estándar de la media");ax.legend();save(fig,"se")
fig,ax=plt.subplots(figsize=(4.7,3.7),layout='constrained');z=np.linspace(-4,4,500);phi=np.exp(-z*z/2)/np.sqrt(2*np.pi);ax.plot(z,phi,color=teal);ax.fill_between(z,0,phi,where=np.abs(z)>=1.96,color=red,alpha=.45,label="Rechazo α≈0,05");ax.set(xlabel="Estadístico z bajo H₀",ylabel="Densidad");ax.legend();save(fig,"testing")
fig,ax=plt.subplots(figsize=(4.7,3.7),layout="constrained");x=np.array([0,1,2]);y=np.array([1,2,4]);yh=5/6+1.5*x;ax.scatter(x,y,color=teal,label="Datos");ax.plot(x,yh,color=blue,label="OLS");ax.vlines(x,yh,y,ls="--",color=gold,label="Residuos");ax.set(xlabel="Predictor x",ylabel="Respuesta y");ax.legend();save(fig,"regression")
fig,ax=plt.subplots(figsize=(4.7,3.7),layout="constrained");r=np.arange(1,6);p=[.001,.012,.028,.04,.2];ax.plot(r,p,"o-",color=teal,label="p ordenado");ax.plot(r,.05*r/5,"s--",color=gold,label="Umbral BH");ax.axvline(4,color=red,ls=":",label="k=4");ax.set(xlabel="Rango i",ylabel="p",xticks=r);ax.legend();save(fig,"bh")
fig,axs=plt.subplots(2,1,figsize=(4.2,6.2),layout="constrained");
for ax,data,title in zip(axs,[[[4,4],[4,4]],[[8,0],[0,8]]],["Balanceado","Confundido"]):
    im=ax.imshow(data,cmap="GnBu",vmin=0,vmax=8);ax.set(xticks=[0,1],xticklabels=["Control","Condición"],yticks=[0,1],yticklabels=["Lote A","Lote B"],title=title)
    for i in range(2):
        for j in range(2):ax.text(j,i,str(data[i][j]),ha="center",va="center",color="white" if data[i][j]>4 else "black")
fig.colorbar(im,ax=axs,label="Unidades experimentales");save(fig,"design")
fig,ax=plt.subplots(figsize=(5,4.1),layout="constrained");n=np.arange(2,101);Phi=lambda x: .5*math.erfc(-x/math.sqrt(2))
for delta,c,ls in [(.25,blue,"-"),(.5,gold,"--"),(1,teal,"-.")]:ax.plot(n,[Phi(-1.96-delta*math.sqrt(i/2))+Phi(delta*math.sqrt(i/2)-1.96) for i in n],color=c,ls=ls,label=f"δ/σ={delta}")
ax.axhline(.8,color="gray",ls=":");ax.set(xlabel="n por grupo",ylabel="Potencia bilateral",ylim=(0,1.03));ax.legend();save(fig,"power")
fig,ax=plt.subplots(figsize=(4.7,4.2),layout="constrained");x=np.array([-2,0,2]);y=x/2;ax.scatter(x,y,color=teal,s=60,label="Datos centrados");ax.plot([-2.6,2.6],[-1.3,1.3],color=blue,label="PC1");ax.plot([-1,1],[2,-2],ls="--",color=gold,label="PC2");ax.set(xlim=(-3,3),ylim=(-2.3,2.3),aspect="equal",xlabel="Variable 1",ylabel="Variable 2");ax.legend(loc="lower right");save(fig,"pca")
fig,ax=plt.subplots(figsize=(4.7,3.3),layout="constrained");x=[0,1,5,6];ax.scatter(x[:2],[0]*2,color=teal,s=60,label="Grupo 1");ax.scatter(x[2:],[0]*2,color=gold,s=60,label="Grupo 2");ax.scatter([.5,5.5],[0,0],marker="x",s=120,color=red,label="Centroides");ax.axvline(3,color="gray",ls="--",label="Frontera");ax.set(xlim=(-.5,6.5),ylim=(-.5,.5),yticks=[],xlabel="Coordenada");ax.legend(loc="upper center",ncol=2);save(fig,"cluster")
# Optional collision challenge: exact curve and genuine independent simulation points.
import sys
sys.path.insert(0,str(OUT.parents[1]))
from labs.M05.model import collision_probability, collision_curve
table=collision_curve()
fig,ax=plt.subplots(figsize=(5,4.4),layout="constrained")
sizes=np.arange(0,61)
ax.plot(sizes,[collision_probability(int(n)) for n in sizes],color=blue,label="Teoría exacta")
x=[r["n"] for r in table];y=[r["estimate"] for r in table]
err=[[max(0,r["estimate"]-r["lo"]) for r in table],
     [max(0,r["hi"]-r["estimate"]) for r in table]]
ax.errorbar(x,y,yerr=err,fmt="o",ms=4,color=gold,capsize=3,label="MC (Wilson 95 %)")
ax.axhline(.5,color="gray",ls=":",lw=1)
ax.set(xlabel="Número de etiquetas por ensayo",ylabel="Probabilidad de ≥1 colisión",
       ylim=(-.025,1.025),xlim=(-1,61),title="365 identificadores equiprobables")
ax.legend(loc="lower right");ax.grid(alpha=.18);save(fig,"collisions")
