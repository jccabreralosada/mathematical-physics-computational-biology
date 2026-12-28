"""Original M04 schematic and calculated figures."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from labs.M04.model import *
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch, Ellipse
OUT=Path(__file__).resolve().parents[1]/"assets/m04"
OUT.mkdir(exist_ok=True)
C="#216b72"; B="#24465b"; O="#ad6436"; G="#8b969f"
plt.rcParams.update({"font.size":11,"axes.labelcolor":B,"text.color":B,"axes.spines.top":False,"axes.spines.right":False,"figure.facecolor":"white"})
def save(fig,name):
    fig.savefig(OUT/(name+".png"),dpi=110,bbox_inches="tight",pad_inches=.16)
    plt.close(fig)
def plot(title,xlab,ylab):
    f,a=plt.subplots(figsize=(7.0,3.3),layout="constrained");a.set(title=title,xlabel=xlab,ylabel=ylab);a.grid(alpha=.2);return f,a
def canvas(title):
    f,a=plt.subplots(figsize=(7.4,3.5));a.set(xlim=(0,10),ylim=(0,5));a.axis("off");a.set_title(title,weight="bold",pad=12);return f,a
def box(a,x,y,w,h,t,c=C):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.06",fc="white",ec=c,lw=1.8))
    a.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=11)
def arrow(a,x1,y1,x2,y2,c=B,style="-"):
    a.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=14,color=c,lw=1.5,linestyle=style,shrinkA=0,shrinkB=0))
p=np.linspace(0,1,101)
f,a=plt.subplots(figsize=(4.7,3.6),layout="constrained");a.set(title="Hardy–Weinberg",xlabel="Frecuencia A (p)",ylabel="Frecuencia genotípica");a.grid(alpha=.2)
for y,t,c,ls in [(p*p,"AA",C,"-"),(2*p*(1-p),"Aa",O,"--"),((1-p)**2,"aa",B,":")]:a.plot(p,y,label=t,color=c,ls=ls,lw=2.5)
a.legend();save(f,"hardy")
f,a=plt.subplots(figsize=(4.7,3.6),layout="constrained");a.set(title="Ventaja del heterocigoto",xlabel="Generación",ylabel="Frecuencia A");a.grid(alpha=.2)
for start,c in [(.1,C),(.9,O)]:
    vals=[start]
    for _ in range(35): vals.append(selection(vals[-1],.9,1,.7))
    a.plot(vals,label=f"p inicial={start}",color=c,lw=2,ls="-" if start==.1 else "-.")
a.axhline(.75,color=B,ls="--",label="Equilibrio 0,75");a.set_ylim(0,1);a.legend();save(f,"selection")
f,axes=plt.subplots(2,1,figsize=(4.7,6.2),sharey=True,layout="constrained")
for ax,N in zip(axes,(20,200)):
    for i in range(6):ax.plot(drift(.5,N,35,20+i),lw=1.2,alpha=.85)
    ax.set(title=f"N={N} diploides",xlabel="Generación",ylim=(0,1));ax.grid(alpha=.15)
for ax in axes: ax.set_ylabel("Frecuencia A")
save(f,"drift")
f,a=plt.subplots(figsize=(4.6,5.1));a.set(xlim=(0,6),ylim=(0,7));a.axis("off");a.set_title("Aislamiento y divergencia",weight="bold")
box(a,1.6,5.7,2.8,.8,"Población ancestral")
box(a,.15,3.5,2.35,.8,"Población A");box(a,3.5,3.5,2.35,.8,"Población B")
arrow(a,2.35,5.65,1.35,4.35);arrow(a,3.65,5.65,4.65,4.35)
a.plot([3,3],[1.25,4.35],color=G,ls="--")
a.text(3,2.66,"Barrera",ha="center",va="center",rotation=90,backgroundcolor="white",fontsize=10)
box(a,.15,1.05,2.35,.8,"Linaje A");box(a,3.5,1.05,2.35,.8,"Linaje B")
arrow(a,1.33,3.45,1.33,1.91);arrow(a,4.67,3.45,4.67,1.91)
a.text(3,.33,"Divergencia ≠ especiación",ha="center",fontsize=11)
save(f,"speciation")
f,a=plt.subplots(figsize=(4.8,4.3),layout="constrained");a.set(xlim=(0,6),ylim=(0,5.6));a.axis("off")
a.set_title("Duplicación y especiación",weight="bold")
a.plot([.3,1.4],[2.8,2.8],color=B,lw=2);a.plot([1.4,1.4],[1.2,4.4],color=B,lw=2)
for y,tag in [(4.4,"X"),(1.2,"Y")]:
    a.plot([1.4,3.2],[y,y],color=B,lw=2);a.plot([3.2,3.2],[y-.55,y+.55],color=C,lw=2)
    for dy,species in [(.55,"A"),(-.55,"B")]:
        a.plot([3.2,4.35],[y+dy,y+dy],color=C,lw=2)
        a.text(4.48,y+dy,f"Gen {tag} · {species}",va="center")
a.text(.85,3.1,"Duplicación",ha="center",fontsize=10);a.text(3.2,2.8,"Especiación\nen cada copia",ha="center",va="center",fontsize=10)
save(f,"homology")
f,a=plt.subplots(figsize=(4.7,3.7),layout="constrained")
a.set(title="UPGMA: ejemplo AB/CD",xlabel="Distancia desde la raíz",xlim=(-.15,4.5),ylim=(-.6,3.6),yticks=[0,1,2,3],yticklabels=["D","C","B","A"])
a.grid(axis="x",alpha=.2)
for y,x in [(3,3),(2,3),(1,2),(0,2)]:
    a.plot([x,4],[y,y],color=C,lw=2)
    a.text((x+4)/2,y+.12,str(4-x),ha="center",fontsize=10)
for x,y0,y1 in [(3,2,3),(2,0,1),(0,.5,2.5)]:a.plot([x,x],[y0,y1],color=B,lw=2)
a.plot([0,3],[2.5,2.5],color=B,lw=2);a.plot([0,2],[.5,.5],color=B,lw=2)
a.text(1.5,2.63,"3",ha="center",fontsize=10);a.text(1,.63,"2",ha="center",fontsize=10)
save(f,"tree")
f,axs=plt.subplots(2,1,figsize=(4.7,5.8),layout="constrained")
for a,gram in zip(axs,["Grampositiva típica","Gramnegativa típica"]):
    a.set(xlim=(0,8),ylim=(0,4));a.axis("off");a.set_title(gram,weight="bold")
    a.text(4,3.7,"Exterior",ha="center")
    a.text(4,.28,"Citoplasma",ha="center")
    a.add_patch(plt.Rectangle((.5,.7),7,.48,fc=C))
    a.text(4,.94,"Membrana citoplasmática",ha="center",va="center",color="white",fontsize=10)
    if gram.startswith("Grampositiva"):
        a.add_patch(plt.Rectangle((.5,1.65),7,1.45,fc=O))
        a.text(4,2.37,"Peptidoglucano grueso",ha="center",va="center",color="white",fontsize=10)
    else:
        a.add_patch(plt.Rectangle((.5,1.25),7,1.35,fc="#e6edf1",ec="none"))
        a.add_patch(plt.Rectangle((.5,2.6),7,.48,fc=B))
        a.text(4,2.84,"Membrana externa",ha="center",va="center",color="white",fontsize=10)
        a.add_patch(plt.Rectangle((.5,1.84),7,.25,fc=O))
        a.text(4,2.22,"Peptidoglucano fino",ha="center",fontsize=10)
        a.text(4,1.43,"Periplasma",ha="center",fontsize=9)
save(f,"microbes")
f,axs=plt.subplots(2,1,figsize=(4.5,6.4),layout="constrained")
for a,env in zip(axs,[False,True]):
    a.set(xlim=(-3.5,3.5),ylim=(-1.9,1.9),aspect="equal");a.axis("off")
    a.set_title("Con envoltura" if env else "Sin envoltura",weight="bold")
    if env:a.add_patch(Circle((-1.3,0),1.5,fc="#d9e8ec",ec=B,lw=2))
    a.add_patch(Circle((-1.3,0),1.05,fc="#d9eeee",ec=C,lw=2))
    t=np.linspace(-.7,.7,80);a.plot(-1.3+t,.28*np.sin(t*10),color=O,lw=2.8)
    for y,label,xy,col in [(0.8,"Envoltura",(0.04,.7),B),(.12,"Cápside",(-.27,.23),C),(-.65,"Genoma",(-.9,-.2),O)]:
        if label=="Envoltura" and not env:continue
        a.annotate(label,xy=xy,xytext=(.55,y),fontsize=10,ha="left",va="center",arrowprops=dict(arrowstyle="-",color=col,lw=1.5))
save(f,"virus")
f,axs=plt.subplots(2,1,figsize=(4.7,5.9),layout="constrained")
for ax,ys,title,ylab in [(axs[0],[[100,100],[100,300]],"Cantidades absolutas","Unidades"),(axs[1],[[.5,.5],[.25,.75]],"Composición","Fracción")]:
    first=[y[0] for y in ys];second=[y[1] for y in ys]
    ax.bar(["A","B"],first,color=C,label="Taxón 1",width=.55)
    ax.bar(["A","B"],second,bottom=first,color=O,label="Taxón 2",width=.55,hatch="//",edgecolor="#71401f",linewidth=.4)
    for j,(x,y) in enumerate(ys):
        ax.text(j,x/2,f"{x:g}".replace(".",","),color="white",ha="center",va="center",weight="bold")
        ax.text(j,x+y/2,f"{y:g}".replace(".",","),color="white",ha="center",va="center",weight="bold")
    ax.set(title=title,ylabel=ylab)
axs[0].legend(loc="upper left",fontsize=10)
save(f,"composition")
f,a=plt.subplots(figsize=(4.8,5.1),layout="constrained");a.set(xlim=(0,7),ylim=(0,7));a.axis("off")
a.set_title("Realimentación negativa",weight="bold")
box(a,2.0,5.3,2.8,.8,"Variable x")
box(a,2.0,3.3,2.8,.9,"Sensor y control")
box(a,2.0,1.3,2.8,.8,"Efector")
arrow(a,3.4,5.25,3.4,4.25);arrow(a,3.4,3.25,3.4,2.15)
a.plot([1.94,0.9,.9],[1.7,1.7,5.7],color=C,lw=1.8)
arrow(a,.9,5.7,1.93,5.7,C)
a.text(.58,3.7,"Contrarresta desvío",rotation=90,ha="center",va="center",fontsize=10)
arrow(a,6.6,5.7,4.87,5.7,O);a.text(5.72,5.98,"Perturbación",ha="center",fontsize=10)
arrow(a,6.6,3.75,4.87,3.75,O);a.text(5.72,4.05,"Referencia",ha="center",fontsize=10)
a.text(3.5,.52,"Flechas: influencias o señales",ha="center",fontsize=11)
save(f,"feedback")
