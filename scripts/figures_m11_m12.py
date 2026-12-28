"""Original diagrams and calculated plots on synthetic data; no external assets."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from math import log
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from labs.M11 import model as s
from labs.M12 import model as p
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#173d4b','text.color':'#173d4b'})
T='#197681';B='#426993';G='#b67827';R='#ad5360';C='#d0d6d8'
def fig(): return plt.subplots(figsize=(8,3.8),layout='constrained')
def save(f,m,i):
    d=ROOT/'assets'/m;d.mkdir(exist_ok=True,parents=True);f.savefig(d/f'l{i:02}.png',dpi=150,facecolor='white');plt.close(f)
def flow(labels,title):
    f,a=fig();a.axis('off');a.set(xlim=(0,len(labels)),ylim=(0,3));a.set_title(title)
    for i,l in enumerate(labels):
        a.text(i+.5,1.5,l,ha='center',va='center',bbox=dict(boxstyle='round,pad=.55',fc='#e5f1f1',ec=T),fontsize=10)
        if i<len(labels)-1:a.annotate('',(i+1.23,1.5),(i+.79,1.5),arrowprops={'arrowstyle':'->','color':B,'lw':2})
    return f
def flow_mobile(labels,title):
    """Four-step serpentine diagram with large labels for narrow displays."""
    f,a=plt.subplots(figsize=(5.8,4.3),layout='constrained')
    a.axis('off');a.set(xlim=(0,4),ylim=(0,3));a.set_title(title,fontsize=12,wrap=True)
    xy=[(1,2.2),(3,2.2),(3,.8),(1,.8)]
    for i,((x,y),label) in enumerate(zip(xy,labels),1):
        a.text(x,y,f'{i}. {label}',ha='center',va='center',fontsize=12,
               bbox=dict(boxstyle='round,pad=.55',fc='#e5f1f1',ec=T))
    for start,end in [((1.62,2.2),(2.38,2.2)),((3,1.82),(3,1.18)),((2.38,.8),(1.62,.8))]:
        a.annotate('',end,start,arrowprops={'arrowstyle':'->','color':B,'lw':2})
    return f
def graph(a,xy,edges,labels=None):
    a.axis('off')
    for i,j in edges:a.plot([xy[i][0],xy[j][0]],[xy[i][1],xy[j][1]],color=C,lw=3,zorder=0)
    for i,(x,y) in enumerate(xy):a.scatter(x,y,s=480,c=T if i<3 else G,zorder=2);a.text(x,y,str(i+1) if labels is None else labels[i],ha='center',va='center',color='white',weight='bold')
summary,rows,pb,props,effects=s.project()
f,a=fig();a.bar(['25% tipo 2','75% tipo 2'],[.75*2,.25*2],label='Tipo 1',color=T);a.bar(['25% tipo 2','75% tipo 2'],[.25*10,.75*10],bottom=[1.5,.5],label='Tipo 2',color=G,hatch='//',edgecolor='white');a.set(ylabel='Media ponderada');a.legend();save(f,'m11',1)
f,a=fig();x=np.arange(1,25);a.plot(x,[s.umi_distinct(int(i),8) for i in x],color=T,label='Códigos esperados (8 posibles)');a.plot(x,x,'--',color=C,label='Sin colisiones');a.set(xlabel='Moléculas',ylabel='Códigos distintos');a.legend();save(f,'m11',2)
f,a=fig();mat=np.array([[0,4,0,0],[2,0,0,7],[0,0,0,3]]);a.imshow(mat,cmap='Blues',vmin=0,vmax=7);a.set(xticks=range(4),xticklabels=['G1','G2','G3','G4'],yticks=range(3),yticklabels=['C1','C2','C3'])
for i,j in np.ndindex(mat.shape):a.text(j,i,str(mat[i,j]),ha='center',va='center',color='white' if mat[i,j]>3 else '#173d4b')
a.set_title('CSR: sólo cuatro valores no nulos y sus posiciones');save(f,'m11',3)
f,a=fig()
for typ,col,marker in [('none',T,'o'),('damaged',R,'x'),('mixed',G,'s')]:
    vals=[s.qc(r['counts']) for r in s.fixture() if r['artifact']==typ];a.scatter([v[0] for v in vals],[v[2] for v in vals],marker=marker,s=25 if typ!='none' else 13,alpha=.75 if typ!='none' else .55,label={'none':'Normal','damaged':'Dañado','mixed':'Mixto'}[typ],color=col)
a.axhline(.25,color=R,ls='--');a.axvline(12,color=B,ls='--');a.set(xlabel='Conteos totales',ylabel='Fracción mitocondrial');a.legend(title='Verdad artificial');save(f,'m11',4)
f,a=fig();a.bar(['Antes','Después'],[.5,.1],label='Gen A',color=T);a.bar(['Antes','Después'],[.5,.9],bottom=[.5,.1],label='Gen B',color=G,hatch='//',edgecolor='white');a.set(ylabel='Fracción de conteos');a.legend();save(f,'m11',5)
f,a=fig();_,_,pcs,_=s.scientific(rows)
for typ,col,marker in [('T',T,'o'),('B',B,'s'),('Mono',G,'^'),('unknown','#59636b','x')]:
    mask=[r['truth']==typ for r in rows];a.scatter(pcs[mask,0],pcs[mask,1],marker=marker,s=16,alpha=.75,label=typ,color=col)
a.set(xlabel='PC1',ylabel='PC2');a.legend();save(f,'m11',6)
f,a=fig();graph(a,[(0,0),(1,1),(2,0),(4,0),(5,1),(6,0)],[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(2,3)]);a.set(xlim=(-.6,6.6),ylim=(-.5,1.5),title='Vecindad: puente entre dos triángulos');save(f,'m11',7)
f,a=fig();x=np.arange(3);a.bar(x-.18,[5,1,.5],.36,color=T,label='Perfil 1');a.bar(x+.18,[2.2,2.1,.5],.36,color=G,hatch='//',edgecolor='white',label='Perfil 2');a.set(xticks=x,xticklabels=['T','B','Monocito'],ylabel='Puntuación docente');a.legend();save(f,'m11',8)
f,a=fig();x=np.arange(1,101);a.plot(x,4+9/x,color=T,label='Varianza real');a.plot(x,13/x,'--',color=G,label='Supuesto independiente');a.set(xlabel='Células por donante',ylabel='Varianza de media');a.legend();save(f,'m11',9)
f,a=fig();a.bar(['Donante A','Donante B','Media','Agrupadas'],[.5,.1,.3,20/120],color=[T,T,B,G]);a.set(ylabel='Fracción del tipo',ylim=(0,.6));save(f,'m11',10)
f,a=plt.subplots(1,2,figsize=(8,3.8),layout='constrained')
for aa,m,title in zip(a,[np.array([[3,3],[3,3]]),np.array([[6,0],[0,6]])],['Balanceado','Confundido']):
    aa.imshow(m,cmap='Blues',vmin=0,vmax=6);aa.set(xticks=[0,1],xticklabels=['Lote 0','Lote 1'],yticks=[0,1],yticklabels=['Control','Condición'],title=title)
    for i,j in np.ndindex(m.shape):aa.text(j,i,str(m[i,j]),ha='center',va='center',color='white' if m[i,j]>3 else '#173d4b')
save(f,'m11',11)
f,a=fig();graph(a,[(0,0),(2,0),(4,1),(4,-1)],[(0,1),(1,2),(1,3)],['A','B','C','D']);a.plot([0,4],[0,1],ls='--',color=B,zorder=0);a.text(2,.72,'5',color=B);a.text(1,.12,'1');a.text(3,.65,'2');a.text(3,-.65,'1');a.set(xlim=(-.5,4.5),ylim=(-1.6,1.6),title='Raíz A: distancias 0, 1, 3 y 2');save(f,'m11',12)
f=flow_mobile(['Emisor\nARN ligando','Proteína\nsecretada','Receptor\nproteico','Respuesta\nfuncional'],'Expresión no equivale a interacción');save(f,'m11',13)
f=flow_mobile(['756\nperfiles','732 tras\nQC','12 donantes\n+ etiquetas','48 grupos\npseudobulk'],'Ejemplo artificial: agregación');save(f,'m11',14)
coords=[(0,0,0),(2,1,0),(3,3,0),(1,4,0),(0,2,0),(2,0,0)]
f,a=plt.subplots(1,2,figsize=(8,3.8),layout='constrained');a[0].plot([x[0] for x in coords],[x[1] for x in coords],'-o',color=T)
for i,(x,y,z) in enumerate(coords):a[0].text(x+.1,y+.1,str(i+1))
a[0].set(xlabel='Å',ylabel='Å',title='Cadena esquemática',aspect='equal');mat=np.zeros((6,6))
for i,j in p.contacts(coords,2.5):mat[i,j]=mat[j,i]=1
a[1].imshow(mat,cmap='Blues',vmin=0,vmax=1);a[1].set(title='Contacto ≤ 2,5 Å',xlabel='Residuo',ylabel='Residuo',xticks=range(6),xticklabels=range(1,7),yticks=range(6),yticklabels=range(1,7));save(f,'m12',1)
f,a=fig();x=np.linspace(-6,6,150);a.plot(x,1/(1+np.exp(x)),color=T);a.axhline(.5,ls='--',color=C);a.set(xlabel='ΔG / RT',ylabel='Fracción plegada',ylim=(0,1));save(f,'m12',2)
f,a=fig();fr=p.fragments('AGK');m=[v for row in fr for v in row[1:]];a.vlines(m,0,[1,.65,.8,.7],color=[T,G,T,G],lw=3)
for i,(n,b,y) in enumerate(fr):a.text(b,1.02 if i==0 else .82,f'b{n}',ha='center');a.text(y,.67 if i==0 else .72,f'y{n}',ha='center')
a.set(xlabel='m/z (carga +1)',ylabel='Intensidad ilustrativa',ylim=(0,1.15));save(f,'m12',3)
f,a=fig();masses=[420,465,520,560,620,700,760];a.vlines(masses,0,[.55,.8,.4,.9,.3,.7,.45],color=T);a.axvspan(450,480,color=G,alpha=.2,label='Ejemplo DDA');a.axvspan(550,600,color=G,alpha=.2)
for i in range(400,801,50):a.axvline(i,color=B,ls='--',alpha=.65)
a.plot([],[],color=B,ls='--',label='Límites DIA ilustrativos');a.set(xlabel='m/z',ylabel='Intensidad',ylim=(0,1.05));a.legend();save(f,'m12',4)
f,a=fig();xy=[(0,1),(0,-1),(3,2),(3,0),(3,-2)]
for i,j in [(0,2),(0,3),(1,3),(1,4)]:a.plot([xy[i][0],xy[j][0]],[xy[i][1],xy[j][1]],c=C,lw=3)
for i,(x,y) in enumerate(xy):a.scatter(x,y,s=600,c=T if i<2 else G,zorder=3);a.text(x,y,['P1','P2','a','b','c'][i],color='white',ha='center',va='center',weight='bold',zorder=4)
a.axis('off');a.set(xlim=(-1,4),ylim=(-2.7,2.7));save(f,'m12',5)
f,axs=plt.subplots(1,2,figsize=(8,4.1),layout='constrained')
_,table=p.qvalues(p.fixture()[0])
for a in axs:
    a.plot([t[0] for t in table],[t[3] for t in table],color=G,label='FDR estimada')
    a.plot([t[0] for t in table],[t[4] for t in table],color=T,ls='--',label='q-value')
    a.axhline(.01,color=B,ls=':',label='1 %')
    a.invert_xaxis();a.set(xlabel='Score mínimo')
axs[0].set(title='Escala completa',ylabel='Fracción estimada',ylim=(0,1.03))
axs[1].set(title='Detalle cerca de 1 %',ylim=(0,.05))
axs[0].legend(fontsize=9)
save(f,'m12',6)
f,a=fig();_,samples,data=p.fixture();mat=np.array(list(data.values()))
from matplotlib.patches import Patch
bp=a.boxplot([mat[:,i] for i in range(len(samples))],tick_labels=[f'C{i+1:02}' for i in range(len(samples))],patch_artist=True)
for i,box in enumerate(bp['boxes']):
    _,condition,batch=samples[i]
    box.set(facecolor=T if batch==0 else G,alpha=.36,edgecolor=T if batch==0 else G,hatch='' if batch==0 else '//')
    bp['medians'][i].set(color='#173d4b',linewidth=1.5)
a.axvline(6.5,color=C,linestyle='--')
a.text(.25,.98,'Condición 0',transform=a.transAxes,ha='center',va='top',fontsize=9)
a.text(.75,.98,'Condición 1',transform=a.transAxes,ha='center',va='top',fontsize=9)
a.set(xlabel='Corrida (C01–C12)',ylabel='Log2 intensidad',ylim=(8.3,12.9))
a.legend(handles=[Patch(facecolor=T,alpha=.36,label='Lote 0'),Patch(facecolor=G,alpha=.36,hatch='//',label='Lote 1')],loc='upper center',bbox_to_anchor=(.5,1.18),ncol=2,fontsize=9)
save(f,'m12',7)
f,a=fig();_,out,_=p.analyze();y=np.arange(24);effect=np.array([r['effect'] for r in out]);se=np.array([r['se'] for r in out]);from scipy.stats import t as td
a.errorbar(effect,y,xerr=td.ppf(.975,9)*se,fmt='o',color=T,ms=4);a.axvline(0,color=G,ls='--');a.set(xlabel='Efecto log2 (IC 95% sin ajustar)',ylabel='Proteína artificial',yticks=[0,5,11,17,23]);save(f,'m12',8)
f,a=fig();pae=np.full((10,10),22.);pae[:5,:5]=3.;pae[5:,5:]=3.;np.fill_diagonal(pae,0);im=a.imshow(pae,cmap='viridis',vmin=0,vmax=25);f.colorbar(im,ax=a,label='PAE ilustrativa (Å)');a.set(xlabel='Residuo de alineación',ylabel='Residuo evaluado',title='Dos dominios sintéticos');save(f,'m12',9)
f=flow_mobile(['Espectros\nartificiales','PSM +\nFDR','Intensidad\n+ modelo','Estructura\n+ confianza'],'Evidencias distintas, no mecanismo');save(f,'m12',10)
