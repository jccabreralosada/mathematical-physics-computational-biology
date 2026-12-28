"""Original scientific diagrams and computed plots, using artificial examples."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from labs.M07 import model as m
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch, Circle
import numpy as np
P=Path(__file__).resolve().parents[1]/'assets/m07';P.mkdir(exist_ok=True)
TEAL='#16757b';BLUE='#345e87';GOLD='#b17b21';INK='#173d4b';GRAY='#dfe9eb'
plt.rcParams.update({'font.size':11,'axes.labelcolor':INK,'text.color':INK,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white','savefig.facecolor':'white'})
def fig(n,w=8,h=3.6):
    return plt.subplots(figsize=(w,h))
def save(f,n):
    f.tight_layout();f.savefig(P/f'l{n:02}.png',dpi=130,bbox_inches='tight');plt.close(f)
def setup(ax,x=10,y=4):
    ax.set(xlim=(0,x),ylim=(0,y));ax.axis('off')
def box(ax,x,y,w,h,t,c=TEAL):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.06',fc='white',ec=c,lw=1.7))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=10)
def arrow(ax,x1,y1,x2,y2,c=BLUE):
    ax.annotate('',(x2,y2),(x1,y1),arrowprops=dict(arrowstyle='->',lw=1.5,color=c))
f,ax=fig(1,5,6);setup(ax,6,7)
for y,t in [(5.6,'1. Entrada FASTA'),(4.0,'2. Analizador de registros'),(2.4,'3. Validación de IDs y letras'),(.8,'4. Resultado y procedencia')]:
    box(ax,.5,y,4.9,.9,t)
for y in [5.6,4.0,2.4]:arrow(ax,3,y,3,y-.65)
ax.text(3,6.75,'Original intacto',ha='center')
ax.text(3,.3,'Si falla la validación: detener',ha='center');save(f,1)
f,ax=fig(2);setup(ax)
box(ax,.5,1.5,1.6,1,'Gen G1');box(ax,3.5,2.5,1.6,.8,'Transcrito T1');box(ax,3.5,.6,1.6,.8,'Transcrito T2');box(ax,6.7,2.5,2,.8,'Proteína P1');box(ax,6.7,.6,2,.8,'Proteína P2')
for y in [2.9,1.0]:arrow(ax,2.1,2,3.5,y);arrow(ax,5.1,y,6.7,y)
ax.text(5,3.7,'Registrar especie, accesión, versión y evidencia',ha='center');save(f,2)
f,ax=fig(3);q=np.arange(0,51);ax.semilogy(q,10.**(-q/10),color=TEAL,lw=2)
for a in [10,20,30,40]:ax.scatter(a,10**(-a/10),color=GOLD);ax.annotate(f'Q{a}',(a,10**(-a/10)),xytext=(4,7),textcoords='offset points')
ax.set(xlabel='Puntaje Phred Q',ylabel='Probabilidad de error estimada',title='Calidad por base');ax.grid(alpha=.2);save(f,3)
f,ax=fig(4);setup(ax,10,3.6)
for i in range(1,9):
    ax.add_patch(Rectangle((i,.95),1,.65,fc=TEAL if 3<=i<=5 else GRAY,ec='white'));ax.text(i+.5,1.28,str(i),ha='center',va='center',color='white' if 3<=i<=5 else INK)
for i in range(1,10):ax.text(i,.68,str(i-1),ha='center',fontsize=10)
ax.text(.3,1.3,'Base',ha='left');ax.text(.3,.68,'Límite',ha='left')
ax.plot([3,6],[2.0,2.0],lw=4,color=GOLD);ax.text(4.5,2.2,'BED [2,5)',ha='center');ax.text(4.5,2.8,'GFF 3–5 (incluye extremos)',ha='center');save(f,4)
f,ax=fig(5);setup(ax,10,3.5)
ops=list('MMMIMM DMM'.replace(' ',''))
for i,o in enumerate(ops):
    c=TEAL if o=='M' else GOLD
    ax.text(i+.7,2.8,o,ha='center',weight='bold',color=c)
    for y,consumes in [(1.8,o in 'MI'),(.8,o in 'MD')]:
        if consumes:ax.add_patch(Rectangle((i+.35,y),.7,.45,fc=c,alpha=.75))
        else:ax.text(i+.7,y+.2,'—',ha='center')
ax.text(.2,2.35,'Lectura',ha='left');ax.text(.2,1.35,'Referencia',ha='left');ax.text(5,.15,'3M 1I 2M 1D 2M → 8 bases en cada eje',ha='center');save(f,5)
f,axs=plt.subplots(3,1,figsize=(5,9))
axs[0].vlines([100,150,200],0,[10,30,20],color=TEAL,lw=3)
axs[0].set(xlabel='m/z',ylabel='Intensidad',title='1. mzML: espectro')
axs[1].imshow([[1,2,0],[4,0,5]],cmap='Blues')
axs[1].set(xticks=[0,1,2],xticklabels=['G1','G2','G3'],yticks=[0,1],yticklabels=['S1','S2'],title='2. H5AD: matriz')
for i,row in enumerate([[1,2,0],[4,0,5]]):
 for j,v in enumerate(row):axs[1].text(j,i,str(v),ha='center',va='center',color='white' if v>3 else INK)
ax=axs[2];setup(ax,5,4);ax.set_title('3. Newick: topología sin escala')
ax.plot([.5,2,2,4],[2,2,3.4,3.4],color=TEAL)
ax.plot([2,4],[2.5,2.5],color=TEAL)
ax.plot([.5,.5,4],[2,1,1],color=TEAL)
for y,l in [(3.4,'A'),(2.5,'B'),(1,'C')]:ax.text(4.1,y,l,va='center')
save(f,6)
for n,x,y,local in [(7,'AC','AG',False),(8,'TAC','ACG',True)]:
    a=m.align(x,y,local);f,ax=fig(n,6,4.5);F=np.array(a.matrix)
    ax.imshow(F,cmap='Blues',aspect='equal')
    for i,j in np.ndindex(F.shape):ax.text(j,i,str(F[i,j]),ha='center',va='center',color='white' if (F[i,j]-F.min())/(F.max()-F.min())>.55 else INK,weight='bold' if F[i,j]==F.max() else 'normal')
    ax.set(xticks=range(len(y)+1),xticklabels=['∅',*y],yticks=range(len(x)+1),yticklabels=['∅',*x],xlabel='Prefijo de y',ylabel='Prefijo de x',title=('Local' if local else 'Global')+f': score óptimo {a.score}')
    # traceback path including endpoints
    i,j=a.x_span[0],a.y_span[0];px=[j];py=[i]
    for aa,bb in zip(a.x,a.y):
        i+=aa!='-';j+=bb!='-';px.append(j);py.append(i)
    for col,row in zip(px,py):
        ax.add_patch(Rectangle((col-.43,row-.43),.86,.86,fill=False,ec=GOLD,lw=2.6))
    ax.text(.5,-.17,'Celdas del traceback en marco ocre',transform=ax.transAxes,ha='center',fontsize=10)
    save(f,n)
f,ax=fig(9);b=np.arange(10,61)
for n,c,ls in [(1e6,TEAL,"-"),(1e7,BLUE,"--")]:ax.semilogy(b,100*n*2.**(-b),label=f'Base efectiva {n:,.0f}',color=c,ls=ls)
ax.set(xlabel='Bit score',ylabel='E-value aproximado',title='Consulta efectiva de 100 residuos');ax.legend();ax.grid(alpha=.2);save(f,9)
f,ax=fig(10);setup(ax,6,4.5)
msa=['ACGT','AC-T','ATGT']
for i,s in enumerate(msa):
 ax.text(.3,3.7-i*.8,f'S{i+1}',va='center')
 for j,c in enumerate(s):
    ax.add_patch(Rectangle((1+j,3.4-i*.8),.8,.65,fc={'A':TEAL,'C':BLUE,'G':GOLD,'T':'#80749b','-':GRAY}[c],ec='white'));ax.text(1.4+j,3.73-i*.8,c,ha='center',va='center',color='white' if c!='-' else INK)
for j,v in enumerate([1,1,2/3,1]):ax.text(j+1.4,.7,f'{v:.2f}',ha='center')
ax.text(.25,.7,'Cobertura',ha='left',fontsize=9);save(f,10)
f,ax=fig(11);w=m.pssm(['ACT','AGT','CCT']);a=np.array([[r[b] for b in 'ACGT'] for r in w]).T
im=ax.imshow(a,cmap='RdBu_r',vmin=-1.3,vmax=1.3,aspect='auto')
for i,j in np.ndindex(a.shape):ax.text(j,i,f'{a[i,j]:.2f}',ha='center',va='center',fontsize=10,color='white' if abs(a[i,j])>.65 else INK)
ax.set(xticks=range(3),xticklabels=[1,2,3],yticks=range(4),yticklabels=list('ACGT'),xlabel='Posición',title='Pesos log-odds (bits)');f.colorbar(im,ax=ax);save(f,11)
f,ax=fig(12);setup(ax,10,4)
for x,t in [(2,'R\nA: 0,75\nG: 0,25'),(8,'P\nA: 0,25\nG: 0,75')]:
 ax.add_patch(Circle((x,1.9),.85,fc=GRAY,ec=TEAL,lw=2));ax.text(x,1.9,t,ha='center',va='center')
for a,b,y,r,t in [(2.8,7.2,2.2,-.2,'0,2'),(7.2,2.8,1.6,-.2,'0,3')]:
 ax.add_patch(FancyArrowPatch((a,y),(b,y),arrowstyle='->',connectionstyle=f'arc3,rad={r}',mutation_scale=12,color=BLUE));ax.text(5,y+(.45 if y>2 else -.45),t,ha='center')
ax.text(2,3.35,'R → R: 0,8',ha='center');ax.text(8,3.35,'P → P: 0,7',ha='center');ax.text(5,.25,'Inicial: R = 0,5; P = 0,5',ha='center');save(f,12)
f,ax=fig(13);ax.scatter([0,2],[0,0],facecolors='none',edgecolors=TEAL,s=100,label='Modelo A');ax.scatter([0,3],[0,0],color=GOLD,marker='x',s=90,label='Modelo B')
ax.annotate('',xy=(3,.13),xytext=(2,.13),arrowprops=dict(arrowstyle='<->',color=INK));ax.text(2.5,.23,'1 Å en x',ha='center');ax.set(xlim=(-.5,3.8),ylim=(-.5,.8),xlabel='Coordenada x (Å)',yticks=[],title='Pares correspondientes, esquema');ax.legend(loc='lower center',fontsize=9);save(f,13)
f,ax=fig(14);r=m.project()['results'];ix=np.arange(len(r));ax.bar(ix-.2,[x['global_score'] for x in r],.4,label='Global',color=BLUE);ax.bar(ix+.2,[x['local_score'] for x in r],.4,label='Local',color=TEAL)
ax.set(xticks=ix,xticklabels=['Idéntica','Deleción','Segmento','Control'],ylabel='Puntuación',title='Comparación sintética: +2 / −1 / −2');ax.axhline(0,color=INK,lw=.8);ax.legend();save(f,14)
