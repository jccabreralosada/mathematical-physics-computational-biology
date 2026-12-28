"""Original schemes and plots for M08; artificial data."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from labs.M08 import model as m
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, FancyBboxPatch
P=Path(__file__).resolve().parents[1]/'assets/m08';P.mkdir(exist_ok=True)
T='#16757b';B='#345e87';G='#b17b21';K='#173d4b';GRAY='#dfe9eb'
plt.rcParams.update({'font.size':11,'axes.labelcolor':K,'text.color':K,'axes.spines.top':False,'axes.spines.right':False})
def fig():return plt.subplots(figsize=(8,3.7))
def save(f,n):f.tight_layout();f.savefig(P/f'l{n:02}.png',dpi=130,bbox_inches='tight',facecolor='white');plt.close(f)
def scheme(ax):ax.set(xlim=(0,10),ylim=(0,4));ax.axis('off')
def box(ax,x,y,w,h,t):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.04',fc='white',ec=T,lw=1.6));ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=10)
def arrow(ax,a,b):ax.annotate('',b,a,arrowprops=dict(arrowstyle='->',color=B,lw=1.4))
f,ax=fig();scheme(ax)
for i,t in enumerate(['Muestra','Extracción','Biblioteca','Señal','FASTQ']):
 x=.2+2*i;box(ax,x,1.6,1.6,.9,t)
 if i<4:arrow(ax,(x+1.6,2.05),(x+2,2.05))
ax.text(3,2.95,'Selección de moléculas',ha='center');ax.text(7.2,.8,'Ruido y asignación',ha='center');save(f,1)
f,ax=fig();x=np.linspace(0,.5,100);ax.plot(x,[m.majority_error(p) for p in x],label='Mayoría de tres, independiente',color=T,lw=2);ax.plot(x,x,label='Error perfectamente correlacionado',color=G,ls='--');ax.scatter([.1],[m.majority_error(.1)],color=B);ax.set(xlabel='Probabilidad de error individual',ylabel='Probabilidad de error del consenso',title='Modelo binario idealizado');ax.legend();ax.grid(alpha=.2);save(f,2)
f,ax=fig();ax.set(xlim=(-10,260),ylim=(0,3.6),xlabel='Posición dentro del fragmento (bases)',yticks=[]);ax.add_patch(Rectangle((0,2.5),250,.35,color=GRAY));ax.add_patch(Rectangle((0,1.6),150,.42,color=T));ax.add_patch(Rectangle((100,.85),150,.42,color=B));ax.axvspan(100,150,color=G,alpha=.2);ax.text(75,1.82,'R1 →',ha='center',color='white');ax.text(175,1.05,'← R2',ha='center',color='white');ax.text(125,.25,'Solapamiento: 50 bases',ha='center');save(f,3)
f,ax=fig();c=np.linspace(0,8,100)
for k,col,ls in [(1,T,"-"),(2,B,"--"),(3,G,"-.")]:ax.plot(c,[m.poisson_breadth(x,k) for x in c],label=f'Profundidad ≥ {k}',color=col,ls=ls,lw=2)
ax.set(xlabel='Profundidad media ideal',ylabel='Amplitud esperada',ylim=(0,1.04),title='Modelo Poisson');ax.legend();ax.grid(alpha=.2);save(f,4)
f,ax=fig();q=m.qc(m.READS);x=[d['position'] for d in q['positions']];ax.plot(x,[d['mean_q'] for d in q['positions']],marker='o',color=T,label='Q medio por posición');ax.set(xlabel='Posición',ylabel='Q medio',ylim=(0,40));ax2=ax.twinx();ax2.bar(x,[d['n'] for d in q['positions']],color=B,alpha=.2,label='Lecturas con base');ax2.set(ylabel='Número de lecturas',ylim=(0,6));ax.legend(loc='lower left');ax2.legend(loc='lower right');save(f,5)
r=m.project();f,ax=fig();v=[r[z]['qc']['reads'] for z in ['before','after']];w=[r[z]['qc']['bases'] for z in ['before','after']];x=np.arange(2);ax.bar(x-.2,v,.4,label='Lecturas',color=B);ax.bar(x+.2,w,.4,label='Bases',color=T);ax.set(xticks=x,xticklabels=['Original','Recortado'],ylabel='Conteo');ax.legend();save(f,6)
f,ax=fig();ax.set(xlim=(-1,len(m.REF)+1),ylim=(0,3),xlabel='Índice de referencia (base cero)',yticks=[]);ax.add_patch(Rectangle((0,1.7),len(m.REF),.5,fc=GRAY))
for i,s in m.hits(m.REF,'AGGCT'):
 ax.add_patch(Rectangle((i,1.7),5,.5,color=T));ax.text(i+2.5,1.95,'AGGCT',color='white',ha='center',va='center');ax.annotate('',(i+2.5,1.6),(15,.7),arrowprops=dict(arrowstyle='->',color=G))
ax.text(15,.45,'Lectura con dos posiciones exactas',ha='center');save(f,7)
f,ax=fig();d=m.cigar_positions(3,'2M1D2M');ax.set(xlim=(0,9),ylim=(0,2.7),xlabel='Índice de referencia (base cero)',yticks=[])
for i in range(9):ax.add_patch(Rectangle((i,1.4),1,.55,fc=GRAY,ec='white'));ax.text(i+.5,1.67,str(i),ha='center')
for i in d['observed']:ax.add_patch(Rectangle((i,.55),1,.5,fc=T,ec='white'))
ax.text(4.5,.8,'D',ha='center');ax.text(4.5,2.25,'CIGAR 2M1D2M, POS=3',ha='center');save(f,8)
f,ax=fig();scheme(ax)
for x,y,w,t in [(.2,1.65,1.55,'FASTQ'),(2.3,1.65,1.55,'Recorte'),(4.5,1.65,1.6,'FASTQ\nprocesado'),(6.8,1.65,1.35,'Mapeo'),(8.65,1.65,1.15,'Métricas'),(.2,3,1.55,'QC inicial'),(4.5,3,1.6,'QC final'),(2.3,3,1.55,'MultiQC'),(6.8,.25,1.35,'Referencia\ne índice')]:box(ax,x,y,w,.68,t)
for a,b in [((1.75,1.99),(2.3,1.99)),((3.85,1.99),(4.5,1.99)),((6.1,1.99),(6.8,1.99)),((8.15,1.99),(8.65,1.99)),((.98,2.33),(.98,3)),((5.3,2.33),(5.3,3)),((1.75,3.34),(2.3,3.34)),((4.5,3.34),(3.85,3.34)),((7.48,.93),(7.48,1.65))]:arrow(ax,a,b)
save(f,9)
f,axs=plt.subplots(1,2,figsize=(9,3.7));cats=['unique','multiple','unmapped'];x=np.arange(3)
for j,k in enumerate(['before','after']):
 a=r[k];axs[0].bar(x+(j-.5)*.35,[a['counts'].get(c,0) for c in cats],.35,label=['Original','Recortado'][j],color=[B,T][j],hatch=["","//"][j],edgecolor="white");axs[1].bar(np.arange(2)+(j-.5)*.35,[a['coverage']['breadth1'],a['coverage']['breadth2']],.35,color=[B,T][j],hatch=["","//"][j],edgecolor="white")
axs[0].set(xticks=x,xticklabels=['Única','Múltiple','Sin match'],ylabel='Lecturas');axs[0].legend();axs[1].set(xticks=[0,1],xticklabels=['≥1','≥2'],ylabel='Amplitud',ylim=(0,1));save(f,10)
