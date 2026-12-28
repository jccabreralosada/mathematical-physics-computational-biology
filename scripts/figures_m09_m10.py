"""Original scientific teaching diagrams and computed figures (synthetic)."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from labs.M09 import model as g
from labs.M10 import model as r
plt.rcParams.update({"font.size":12,"axes.spines.top":False,"axes.spines.right":False,"axes.labelcolor":"#173d4b","text.color":"#173d4b","axes.titlecolor":"#173d4b"})
TEAL="#197681"; GOLD="#b67827"; BLUE="#426993"; GRAY="#a6adb2"; RED="#ad5360"
def fig():return plt.subplots(figsize=(8,3.8),layout="constrained")
def save(f,m,i):
    p=ROOT/'assets'/m/f'l{i:02}.png';p.parent.mkdir(exist_ok=True,parents=True)
    f.savefig(p,dpi=150,facecolor='white');plt.close(f)
def diagram(ax,lim=(0,10,0,4)):
    ax.set(xlim=lim[:2],ylim=lim[2:]);ax.axis("off")
def segment(ax,x,y,w,label,col=TEAL):
    ax.add_patch(Rectangle((x,y-.18),w,.36,color=col));ax.text(x+w/2,y,label,ha='center',va='center',color='white',fontsize=10,weight='bold')
def arrow(ax,a,b):
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='->',color=BLUE,lw=2))
def node(ax,xy,label):
    ax.text(*xy,label,ha='center',va='center',bbox=dict(boxstyle='round,pad=.45',fc='#e5f1f1',ec=TEAL),weight='bold')
def bars(ax,x,y,colors=None):
    ax.bar(x,y,color=colors or TEAL)
# M09
f,a=fig();diagram(a,(0,17,0,4));segment(a,.5,2,8,'8 resueltas');segment(a,8.5,2,3,'3 N','#59636b');segment(a,11.5,2,5,'5 resueltas');a.text(8.5,.9,'16 posiciones; 13 resueltas',ha='center');save(f,'m09',1)
f,a=fig();diagram(a,(0,10,0,4));segment(a,1,3,4,'AGTC');segment(a,3,2.2,4,'TCAA',BLUE);segment(a,5,1.4,4,'AAGG',GOLD);segment(a,1,.5,8,'AGTCAAGG');save(f,'m09',2)
f,a=fig();diagram(a);points=[(1,2),(3.6,2),(6.3,2),(9,2)]
for p,l in zip(points,['AC','CG','GT','TA']):node(a,p,l)
for i,l in enumerate(['ACG','CGT','GTA']):arrow(a,(points[i][0]+.43,2),(points[i+1][0]-.43,2));a.text((points[i][0]+points[i+1][0])/2,2.45,l,ha='center')
a.text(5,.7,'Cada arista añade una letra: ACGTA',ha='center');save(f,'m09',3)
f,a=fig();a.bar([1,2,3],np.cumsum([8,5,3]),color=TEAL);a.axhline(8,color=GOLD,label='Mitad de ensamblaje (8)');a.axhline(10,color=BLUE,ls='--',label='Mitad de referencia (10)');a.set(xticks=[1,2,3],xticklabels=['8','5','3'],xlabel='Longitud del contig incorporado',ylabel='Longitud acumulada');a.legend(loc='upper left');save(f,'m09',4)
f,a=fig();diagram(a,(0,14,0,4));a.plot([8,10],[2,2],color=GRAY,lw=3,zorder=0);segment(a,3,2,5,'Exón 3–7');segment(a,10,2,3,'10–12');a.text(9,2.6,'Intrón',ha='center');a.text(7.5,.9,'8 bases exónicas; intervalo 3–12 de 10 bases',ha='center');save(f,'m09',5)
f,a=fig();diagram(a);node(a,(5,3.5),'Gen ancestral');node(a,(2.5,2.3),'X');node(a,(7.5,2.3),'Y')
for x in [2.5,7.5]:arrow(a,(5,3.25),(x,2.65))
for x,l in [(2.5,'X'),(7.5,'Y')]:
 for dx,sp in [(-1,'A'),(1,'B')]:arrow(a,(x,2.05),(x+dx,1));node(a,(x+dx,.65),sp+'-'+l)
a.text(5,2.7,'Duplicación',ha='center');a.text(5,1.35,'Especiación',ha='center');save(f,'m09',6)
f,a=fig();mat=[[int(k in s) for s in g.GENOMES] for k in 'ABCDEFG'];a.imshow(mat,cmap=matplotlib.colors.ListedColormap(['#f1f3f3',TEAL]),vmin=0,vmax=1,aspect='auto');a.set(xticks=range(4),xticklabels=['G1','G2','G3','G4'],yticks=range(7),yticklabels=list('ABCDEFG'),xlabel='Genoma artificial',ylabel='Familia')
for i,row in enumerate(mat):
 for j,v in enumerate(row):a.text(j,i,str(v),ha='center',va='center',color='white' if v else '#173d4b')
save(f,'m09',7)
f,a=fig();diagram(a)
for p,l in [((1,2),'A'),((5,3),'C'),((5,1),'T'),((9,2),'GT')]:node(a,p,l)
for y in [1,3]:arrow(a,(1.4,2),(4.6,y));arrow(a,(5.4,y),(8.5,2))
a.text(5,.3,'Rutas observadas: ACGT y ATGT',ha='center');save(f,'m09',8)
f,a=fig();lik=g.genotype_likelihood(5,5,.01);bars(a,list(lik),list(lik.values()),[GRAY,TEAL,GRAY]);a.set(ylabel='Log-verosimilitud',xlabel='Genotipo');save(f,'m09',9)
f,a=fig();p=np.linspace(0,1,101);a.plot(p,(1-p)**2,label='0/0',color=BLUE);a.plot(p,2*p*(1-p),label='0/1',color=TEAL,ls='--');a.plot(p,p*p,label='1/1',color=GOLD,ls='-.');a.set(xlabel='Frecuencia ALT',ylabel='Proporción esperada',ylim=(0,1.02));a.legend();save(f,'m09',10)
f,a=fig();mat=np.array([[.4,.1],[.1,.4]]);a.imshow(mat,vmin=0,vmax=.5,cmap='Blues');a.set(xticks=[0,1],xticklabels=['B','b'],yticks=[0,1],yticklabels=['A','a'])
for i in range(2):
 for j in range(2):a.text(j,i,f'{mat[i,j]:.2f}',ha='center',va='center',color='white' if mat[i,j]>.3 else '#173d4b',fontsize=16)
a.set_title('Frecuencias de haplotipos; D = 0,15');save(f,'m09',11)
f,a=fig();a.scatter([0,0,1],[1,2,1.5],color=TEAL,label='Grupo A');a.scatter([1,2,2],[6,5.5,6.5],color=GOLD,label='Grupo B',marker='s');a.set(xlabel='Dosis ALT',ylabel='Rasgo artificial',xticks=[0,1,2]);a.legend();save(f,'m09',12)
f,a=fig();seq=['ACGT','ACGA','TTGA'];mat=np.array([[g.p_distance(x,y) for y in seq] for x in seq]);a.imshow(mat,cmap='Blues',vmin=0,vmax=1);a.set(xticks=range(3),xticklabels=['A','B','C'],yticks=range(3),yticklabels=['A','B','C'])
for i in range(3):
 for j in range(3):a.text(j,i,f'{mat[i,j]:.2f}',ha='center',va='center',color='white' if mat[i,j]>.5 else '#173d4b')
save(f,'m09',13)
f,a=fig();a.plot(range(1,5),g.accumulation(g.GENOMES),'o-',color=TEAL,label='Unión');a.plot(range(1,5),[len(set.intersection(*g.GENOMES[:i])) for i in range(1,5)],'s--',color=GOLD,label='Núcleo');a.set(xlabel='Genomas incorporados',ylabel='Familias',xticks=range(1,5));a.legend();save(f,'m09',14)
# M10
f,a=fig();bars(a,['20 % tipo A','60 % tipo A'],[.2*10+.8*2,.6*10+.4*2]);a.set(ylabel='Expresión agregada (unidades relativas)',ylim=(0,8));a.text(0,3.8,'3,6',ha='center');a.text(1,7,'6,8',ha='center');save(f,'m10',1)
f,a=fig();bars(a,['Entrada','Mapeados','Asignados'],[1000,900,720],[GRAY,BLUE,TEAL]);a.set(ylabel='Fragmentos',ylim=(0,1100));save(f,'m10',2)
f,a=fig();diagram(a,(0,16,0,4));segment(a,2,1.5,4,'4M');segment(a,6,1.5,6,'6N',GRAY);segment(a,12,1.5,3,'3M');segment(a,2,3,4,'4 bases',BLUE);segment(a,6,3,3,'3 bases',BLUE);arrow(a,(7.5,2.8),(13.5,1.8));arrow(a,(4,2.8),(4,1.8));a.text(8,.7,'7 bases observadas; 13 posiciones de referencia',ha='center');save(f,'m10',3)
f,a=fig();a.bar(['Transcrito 1','Transcrito 2'],[30,10],color=TEAL,label='Inequívocos');a.bar(['Transcrito 1','Transcrito 2'],[15,5],bottom=[30,10],color=GOLD,hatch='//',edgecolor='white',label='Reparto supuesto');a.set(ylabel='Fragmentos equivalentes');a.legend();save(f,'m10',4)
f,a=fig();v=r.abundance([100,100],[1000,2000]);x=np.arange(3);a.bar(x-.18,[v[k][0]/1e6 for k in ['cpm','fpkm','tpm']],.36,label='Gen 1',color=TEAL);a.bar(x+.18,[v[k][1]/1e6 for k in ['cpm','fpkm','tpm']],.36,label='Gen 2',color=GOLD,hatch='//',edgecolor='white');a.set(xticks=x,xticklabels=['CPM','FPKM','TPM'],ylabel='Valor (millones de unidades de cada métrica)');a.legend();save(f,'m10',5)
f,a=fig();matrix=[[10,20],[20,40],[40,80]];norm=r.normalized(matrix,r.size_factors(matrix));x=np.arange(3);a.bar(x-.25,[z[0] for z in matrix],.23,color=BLUE,label='Muestra 1 cruda');a.bar(x,[z[1] for z in matrix],.23,color=GOLD,hatch='//',edgecolor='white',label='Muestra 2 cruda');a.bar(x+.25,[z[0] for z in norm],.23,color=TEAL,hatch='..',edgecolor='white',label='Ambas ajustadas');a.set(xticks=x,xticklabels=['Gen 1','Gen 2','Gen 3'],ylabel='Conteo / valor ajustado');a.legend(fontsize=9);save(f,'m10',6)
f,axs=plt.subplots(1,2,figsize=(8,3.8),layout='constrained')
for a,mat,t in zip(axs,[[[1,0,0],[1,1,0],[1,0,1],[1,1,1]],[[1,0,0],[1,0,0],[1,1,1],[1,1,1]]],['Balanceado: rango 3','Confundido: rango 2']):
 a.imshow(mat,cmap=matplotlib.colors.ListedColormap(['#edf1f1',TEAL]),vmin=0,vmax=1,aspect='auto');a.set(xticks=range(3),xticklabels=['Intercepto','Condición','Lote'],yticks=range(4),yticklabels=['1','2','3','4'],title=t)
 for i,row in enumerate(mat):
  for j,v in enumerate(row):a.text(j,i,str(v),ha='center',va='center',color='white' if v else '#173d4b')
save(f,'m10',7)
f,a=fig();a.scatter([-np.sqrt(2),0,np.sqrt(2)],[0,0,0],s=100,color=TEAL);a.axhline(0,color=GRAY);a.set(xlabel='PC1 (100 % de varianza)',ylabel='PC2 (0 %)',ylim=(-.5,.5));save(f,'m10',8)
f,a=fig();mu=np.linspace(0,100,101)
for alpha,col,ls in [(0,BLUE,'-'),(.02,TEAL,'--'),(.1,GOLD,'-.')]:a.plot(mu,mu+alpha*mu**2,color=col,ls=ls,label=f'Dispersión {alpha:g}')
a.set(xlabel='Media de conteos',ylabel='Varianza');a.legend();save(f,'m10',9)
f,a=fig();p=[.01,.03,.04,.8];q=r.bh(p);x=np.arange(1,5);a.bar(x-.18,p,.36,color=BLUE,label='p original');a.bar(x+.18,q,.36,color=TEAL,hatch='//',edgecolor='white',label='p ajustado BH');a.axhline(.05,color=RED,ls='--',label='Umbral 0,05');a.set(xticks=x,xlabel='Prueba ordenada',ylabel='Valor p');a.legend(fontsize=9);save(f,'m10',10)
f,a=fig();a.scatter([5,4,3,5.5,6,2.5],[2,-2,0,.5,-.3,.9],color=TEAL);a.axhline(0,color=GRAY);a.set(xlabel='A: promedio de log2 medias',ylabel='M: log2 cambio',title='Medias ilustrativas, sin inferencia');save(f,'m10',11)
f,a=fig();names,mat=r.fixture();norm=r.normalized(mat,r.size_factors(mat));lfc=[r.fold(z[:6],z[6:]) for z in norm];a.scatter(range(15,60),lfc[15:],color=GRAY,label='Sin efecto sistemático');a.scatter(range(10,15),lfc[10:15],color=BLUE,marker='s',label='Solo lote');a.scatter(range(0,5),lfc[:5],color=TEAL,marker='^',label='Aumento');a.scatter(range(5,10),lfc[5:10],color=GOLD,marker='v',label='Reducción');a.axhline(0,color=GRAY,ls='--');a.set(xlabel='Índice de gen artificial',ylabel='log2 cambio descriptivo');a.legend(ncol=2,fontsize=9);save(f,'m10',12)
