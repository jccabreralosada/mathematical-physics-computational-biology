"""Original conceptual figures and synthetic numerical curves for M03."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle, FancyArrowPatch
OUT=Path(__file__).resolve().parents[1]/'assets/m03'
OUT.mkdir(parents=True,exist_ok=True)
TEAL='#166b73'; BLUE='#365f99'; RED='#b34b49'; GOLD='#a36c24'; INK='#173d4b'
plt.rcParams.update({'font.size':14,'text.color':INK,'axes.labelcolor':INK,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white'})
def finish(fig,name):
    fig.savefig(OUT/(name+'.png'),dpi=150,bbox_inches='tight',pad_inches=.22)
    plt.close(fig)
def canvas(w=10,h=5):
    fig,ax=plt.subplots(figsize=(w,h));ax.set_xlim(0,10);ax.set_ylim(0,5);ax.axis('off');return fig,ax
def box(ax,x,y,w,h,label,c=TEAL,fs=13):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.03,rounding_size=.09',fc='white',ec=c,lw=2,zorder=2))
    ax.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=fs,zorder=4)
def arrow(ax,a,b,c=INK,ls='-'):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=15,color=c,lw=1.8,linestyle=ls,shrinkA=0,shrinkB=0,zorder=3))
def chart(name,x,curves,xlab,ylab,title,logx=False,logy=False):
    fig,ax=plt.subplots(figsize=(7.4,4.4))
    for y,l,c in curves:ax.plot(x,y,label=l,color=c,lw=2.5)
    if logx:ax.set_xscale('log')
    if logy:ax.set_yscale('log')
    ax.set(xlabel=xlab,ylabel=ylab,title=title);ax.grid(alpha=.18);ax.legend(frameon=False,fontsize=11);fig.tight_layout();finish(fig,name)
# DNA antiparallel, explicitly connect bases to backbones.
fig,ax=canvas(6.2,4.1)
xs=[2.1,3.55,5,6.45,7.9]
ax.plot([1.45,8.55],[3.65,3.65],color=TEAL,lw=3);ax.plot([1.45,8.55],[1.35,1.35],color=BLUE,lw=3)
for x,a,b in zip(xs,'AGTCC','TCAGG'):
    ax.plot([x,x],[3.65,3.48],color=TEAL,lw=2)
    ax.plot([x,x],[1.35,1.52],color=BLUE,lw=2)
    box(ax,x-.36,2.93,.72,.55,a,TEAL,15)
    box(ax,x-.36,1.52,.72,.55,b,BLUE,15)
    for offset in ([-.10,.10] if a in "AT" else [-.16,0,.16]):
        ax.plot([x+offset,x+offset],[2.1,2.9],color=GOLD,lw=1.7,ls=':')
ax.text(.9,3.65,'5′',ha='center',fontsize=15);ax.text(9.1,3.65,'3′',ha='center',fontsize=15)
ax.text(.9,1.35,'3′',ha='center',fontsize=15);ax.text(9.1,1.35,'5′',ha='center',fontsize=15)
ax.text(5,4.45,'Esqueleto fosfato–azúcar',ha='center',weight='bold',fontsize=14)
ax.text(5,.68,'Punteado: 2 puentes A–T, 3 G–C',ha='center',fontsize=13)
ax.text(5,.18,'Esquema no a escala',ha='center',fontsize=12)
finish(fig,'dna')
# Chromatin: single nucleosome core and continuous linker, with separate
# schematic levels to avoid implying a compulsory regular fibre.
fig,ax=canvas(5.4,6.4)
ax.text(5,4.75,'Niveles de organización',ha='center',weight='bold',fontsize=14)
ax.plot([2.45,7.55],[4.36,4.36],color=TEAL,lw=2)
ax.plot([2.45,7.55],[4.22,4.22],color=BLUE,lw=2)
ax.text(5,4.02,'ADN dúplex',ha='center',fontsize=12)
arrow(ax,(5,3.88),(5,3.55))
ax.plot([1,2.45],[3.05,3.05],lw=2,color=TEAL)
ax.plot([7.55,9],[3.05,3.05],lw=2,color=TEAL)
for x in [3.15,5,6.85]:
    ax.add_patch(Circle((x,3.06),.55,ec=GOLD,fc='#f4e4c9',lw=2))
    t=np.linspace(-np.pi,2.4*np.pi,200)
    xx=x+.66*np.cos(t); yy=3.06+.47*np.sin(t)
    ax.plot(xx,yy,color=TEAL,lw=2)
ax.plot([3.81,4.34],[3.05,3.05],lw=2,color=TEAL)
ax.plot([5.66,6.19],[3.05,3.05],lw=2,color=TEAL)
ax.text(5,2.38,'Nucleosomas (≈147 bp de ADN central)',ha='center',fontsize=12)
arrow(ax,(5,2.18),(5,1.9))
t=np.linspace(0,5*np.pi,400)
ax.plot(5+2.2*np.cos(t)*(1+.16*np.sin(2*t)),1.47+.27*np.sin(1.5*t),lw=2.2,color=TEAL)
ax.text(5,.97,'Cromatina: plegamiento variable',ha='center',fontsize=12)
arrow(ax,(5,.82),(5,.54))
ax.plot([4.25,5.75],[.47,.17],lw=9,solid_capstyle='round',color=BLUE)
ax.plot([5.75,4.25],[.47,.17],lw=9,solid_capstyle='round',color=BLUE)
ax.text(8.1,.32,'Cromosoma\nduplicado',ha='center',va='center',fontsize=12)
ax.text(5,-.10,'Esquema no a escala; no implica una fibra regular.',ha='center',fontsize=11)
finish(fig,'chromatin')
# replication: explicit orientation of templates and each new strand.
fig,ax=canvas(6.3,4.0)
ax.plot([.85,6,9.1],[3.85,3.85,2.75],color=INK,lw=2.4)
ax.plot([.85,6,9.1],[1.15,1.15,2.25],color=INK,lw=2.4)
for x,y,t in [(.45,3.85,'3′'),(.45,1.15,'5′'),(9.6,2.75,'5′'),(9.6,2.25,'3′')]:
    ax.text(x,y,t,ha='center',va='center',fontsize=14)
arrow(ax,(1.1,3.12),(5.7,3.12),TEAL)
ax.text(.95,3.12,'5′',ha='right',va='center',color=TEAL)
ax.text(5.85,3.12,'3′',ha='left',va='center',color=TEAL)
for a,b in [(5.6,4.7),(3.95,3.05),(2.3,1.4)]:
    arrow(ax,(a,1.88),(b,1.88),BLUE)
    ax.text(a+.04,1.88,'5′',ha='left',va='center',color=BLUE,fontsize=11)
    ax.text(b-.04,1.88,'3′',ha='right',va='center',color=BLUE,fontsize=11)
ax.text(3.5,2.68,'Conductora',ha='center',color=TEAL,fontsize=13)
ax.text(3.5,2.3,'Retardada',ha='center',color=BLUE,fontsize=13)
arrow(ax,(6.15,4.35),(8.4,4.35));ax.text(7.25,4.7,'Avance',ha='center',fontsize=13)
ax.text(5,.55,'Oscuro: moldes',ha='center',fontsize=12)
ax.text(5,.16,'Color: cadenas nuevas · no a escala',ha='center',fontsize=12)
finish(fig,'replication')
# repair: short, stacked labels; arrows indicate association, not causation.
fig,ax=canvas(6.0,4.9)
rows=[('Base\nalterada','BER'),('Distorsión o\nbloqueo','NER'),('Mal\napareamiento','MMR'),('Rotura de\ndoble cadena','HR / NHEJ')]
for i,(a,b) in enumerate(rows):
    y=3.95-i*.99
    box(ax,.45,y,4.1,.81,a,BLUE,14)
    box(ax,6.15,y,3.4,.81,b,TEAL,14)
    arrow(ax,(4.6,y+.405),(6.1,y+.405))
ax.text(5,.51,'Asociaciones típicas, no exclusivas',ha='center',fontsize=12)
ax.text(5,.13,'Reparación no siempre exacta',ha='center',fontsize=12)
finish(fig,'repair')
# Independent binary synthetic truth and hypothetical measurement: theory and simulation.
from sys import path as syspath
syspath.insert(0,str(Path(__file__).resolve().parents[1]))
from labs.M03.model import positive_rate, synthetic_variant_calls
from math import sqrt
pvalues=[0,.001,.01,.05]
n=100000
theory=[positive_rate(p,.8,.01) for p in pvalues]
calls=[synthetic_variant_calls(n,p,.8,.01,20261226) for p in pvalues]
obs=[(c["TP"]+c["FP"])/n for c in calls]
fig,ax=plt.subplots(figsize=(5.7,4.5))
xx=np.linspace(0,.05,101)
ax.plot(xx*100,[100*positive_rate(p,.8,.01) for p in xx],color=TEAL,lw=2.3,label='Teoría')
ax.plot(xx*100,xx*100,color=INK,ls=':',lw=1.7,label='Sin error')
ax.errorbar(np.array(pvalues)*100,np.array(obs)*100,
            yerr=[200*sqrt(r*(1-r)/n) for r in theory],fmt='o',color=RED,
            capsize=3,label='Simulación ± 2 EE')
ax.set(xlabel='Posiciones diferentes (%)',ylabel='Llamados positivos (%)',xlim=(-.2,5.2),ylim=(0,5.6))
ax.legend(frameon=False,fontsize=11,loc='upper left');ax.grid(alpha=.16)
fig.tight_layout();finish(fig,'variant_calls')
# Transcription & alternative splicing, separate schematic rows.
fig,ax=canvas(6.1,6.0)
def exon_row(y,xs,labels,connected=False):
    if connected:
        ax.plot([xs[0],xs[-1]+1.18],[y+.26,y+.26],color=GOLD,lw=2.8)
    for x,l in zip(xs,labels):
        box(ax,x,y,1.18,.53,l,TEAL,14)
ax.text(5,4.82,'Región transcrita de ADN',ha='center',fontsize=13,weight='bold')
ax.plot([2.0,8.0],[4.07,4.07],color=INK,lw=1.7)
exon_row(4.12,[2.05,4.4,6.75],['E1','E2','E3'],True)
ax.text(1.65,4.38,'5′',ha='center');ax.text(8.36,4.38,'3′',ha='center')
ax.text(1.65,4.07,'3′',ha='center');ax.text(8.36,4.07,'5′',ha='center')
arrow(ax,(5,3.95),(5,3.63));ax.text(5.25,3.78,'Transcripción',fontsize=12,va='center')
ax.text(5,3.46,'Pre-ARN',ha='center',fontsize=13,weight='bold')
exon_row(2.86,[2.05,4.4,6.75],['E1','E2','E3'],True)
ax.text(1.65,3.12,'5′',ha='center');ax.text(8.36,3.12,'3′',ha='center')
arrow(ax,(4.7,2.71),(2.55,2.13));arrow(ax,(5.3,2.71),(7.45,2.13))
ax.text(5,2.29,'Procesamiento',ha='center',fontsize=11)
ax.text(2.5,1.92,'T1',ha='center',weight='bold')
ax.text(7.5,1.92,'T2',ha='center',weight='bold')
exon_row(1.22,[.75,1.93,3.11],['E1','E2','E3'])
exon_row(1.22,[6.32,7.50],['E1','E3'])
ax.text(2.5,.95,'Incluye E2',ha='center',fontsize=12)
ax.text(7.5,.95,'Omite E2',ha='center',fontsize=12)
ax.text(5,.53,'Ocres: intrones; recuadros: exones',ha='center',fontsize=12)
ax.text(5,.13,'Cap y poli(A) omitidos; no a escala',ha='center',fontsize=12)
finish(fig,'transcription')
# Translation: individual codons aligned to amino acids.
fig,ax=canvas(6.2,4.4)
for x,c,a in zip([.48,2.36,4.24,6.12,8],['AUG','GAA','UUU','GGC','UAA'],['Met\nM','Glu\nE','Phe\nF','Gly\nG','STOP']):
    box(ax,x,3.03,1.52,.78,c,BLUE,14)
    arrow(ax,(x+.76,2.96),(x+.76,2.08),TEAL if a!='STOP' else RED)
    box(ax,x,1.17,1.52,.85,a,TEAL if a!='STOP' else RED,14)
for i in range(3):
    ax.plot([2.0+1.88*i,2.36+1.88*i],[1.595,1.595],lw=2,color=TEAL)
arrow(ax,(.55,4.32),(9.45,4.32));ax.text(5,4.65,'Lectura del ARNm',ha='center',fontsize=13)
ax.text(.2,4.32,'5′',ha='center',va='center');ax.text(9.8,4.32,'3′',ha='center',va='center')
ax.text(5,.68,'STOP no añade un aminoácido',ha='center',fontsize=12)
ax.text(5,.19,'Cadena inicial: M–E–F–G',ha='center',fontsize=12)
finish(fig,'translation')
# Calculated step response in fraction of each equilibrium.
from labs.M03.model import coupled_step
ts=np.linspace(0,50,201)
r=[coupled_step(8,.2,.5,.1,float(t)) for t in ts]
fig,ax=plt.subplots(figsize=(5.8,4.5))
ax.plot(ts,[100*a/40 for a,b in r],color=TEAL,lw=2.5,label='ARN (equil. 40)')
ax.plot(ts,[100*b/200 for a,b in r],color=BLUE,lw=2.5,ls='--',label='Proteína (equil. 200)')
ax.axvline(10,color=GOLD,ls=':',lw=1.3)
ax.scatter([10,10],[100*coupled_step(8,.2,.5,.1,10)[0]/40,100*coupled_step(8,.2,.5,.1,10)[1]/200],color=[TEAL,BLUE],zorder=3)
ax.set(xlabel='Tiempo (min)',ylabel='Fracción del equilibrio (%)',ylim=(0,105),xlim=(0,50))
ax.legend(loc='lower right',frameon=False,fontsize=11);ax.grid(alpha=.17);fig.tight_layout();finish(fig,'expression_step')
x=np.logspace(-2,3,400)
fig,ax=plt.subplots(figsize=(5.8,4.4))
for kd,c,style in [(5,TEAL,'-'),(20,BLUE,'--')]:
    ax.plot(x,x/(kd+x),label=f'KD = {kd} nM',color=c,lw=2.4,ls=style)
    ax.scatter([kd],[.5],color=c,zorder=3)
ax.axhline(.5,color=INK,ls=':',lw=1)
ax.set(xlabel='Factor libre (nM)',ylabel='Fracción ocupada',xscale='log',ylim=(0,1.03))
ax.legend(frameon=False,loc='lower right',fontsize=12);ax.grid(alpha=.15)
fig.tight_layout();finish(fig,'regulation')
# Finite-site binding versus substituting total for free.
from labs.M03.model import finite_site_complex, methylation_dilution
rt=np.linspace(0,40,201)
fig,ax=plt.subplots(figsize=(5.8,4.4))
ax.plot(rt,[finite_site_complex(float(v),12,4)/12 for v in rt],color=TEAL,lw=2.5,label='Balance de factor')
ax.plot(rt,rt/(4+rt),color=BLUE,lw=2.3,ls='--',label='Total usado como libre')
ax.scatter([10,10],[.5,10/14],color=[TEAL,BLUE],zorder=3)
ax.axvline(10,color=INK,ls=':',lw=1)
ax.set(xlabel='Factor total (nM)',ylabel='Fracción ocupada',ylim=(0,1.03),xlim=(0,40))
ax.legend(frameon=False,fontsize=11,loc='lower right');ax.grid(alpha=.16)
fig.tight_layout();finish(fig,'finite_binding')
# Track both strand marks in one branch of semiconservative replication.
fig,ax=canvas(6.0,6.5)
def duplex(x,y,label,marks,w=3.6):
    box(ax,x,y,w,.66,'',TEAL,12)
    for i,yy in enumerate([y+.44,y+.21]):
        ax.plot([x+.35,x+w-.35],[yy,yy],color=INK,lw=1.9)
        if i in marks:ax.add_patch(Circle((x+w/2,yy+.08),.067,fc=RED,ec=RED,zorder=5))
    ax.text(x+w/2,y+.79,label,ha='center',fontsize=12,weight='bold')
duplex(3.2,4.02,'CpG simétrico',{0,1})
arrow(ax,(5,3.94),(5,3.67));ax.text(5.25,3.81,'Copia',fontsize=12,va='center')
duplex(3.2,2.68,'Una hija',{0})
ax.text(5,2.48,'Hemimarcada',ha='center',fontsize=11)
arrow(ax,(4.7,2.4),(2.25,1.80));arrow(ax,(5.3,2.4),(7.5,1.80))
ax.text(1.9,2.2,'Mantenimiento',ha='center',fontsize=11)
ax.text(8.5,2.25,'Otra copia sin\nmantenimiento',ha='center',fontsize=10)
duplex(.5,.69,'Restaurada',{0,1},w=3.4)
duplex(5.12,.69,'Hija 1',{0},w=2.15)
duplex(7.55,.69,'Hija 2',set(),w=2.15)
ax.text(5,.35,'Puntos: citosinas marcadas',ha='center',fontsize=12)
ax.text(5,.08,'Dos líneas: dos hebras · no a escala',ha='center',fontsize=11)
finish(fig,'epigenetics')
# Computed discrete maintenance model; no observed epigenomic data.
rounds=np.arange(0,9)
fig,ax=plt.subplots(figsize=(5.8,4.4))
for m,c,style in [(0,BLUE,':'),(.9,TEAL,'-'),(1,GOLD,'--')]:
    ax.plot(rounds,[methylation_dilution(.8,m,int(n)) for n in rounds],marker='o',ms=3.2,lw=2.2,color=c,ls=style,label=f'm = {str(m).replace(".",",")}')
ax.set(xlabel='Rondas de división',ylabel='Fracción marcada',xticks=rounds,ylim=(0,.86))
ax.legend(frameon=False,fontsize=12,loc='center right');ax.grid(alpha=.16)
fig.tight_layout();finish(fig,'methylation_dilution')
# Punnett
fig,ax=canvas(5.8,4.8)
for x,l in [(4,'A'),(6,'a')]:ax.text(x,4.22,l,ha='center',weight='bold')
for y,l in [(3.0,'A'),(1.65,'a')]:ax.text(2.25,y,l,ha='center',weight='bold')
for x,y,l,c in [(3.15,2.45,'AA',TEAL),(5.15,2.45,'Aa',BLUE),(3.15,1.1,'Aa',BLUE),(5.15,1.1,'aa',GOLD)]:
    box(ax,x,y,1.7,1.1,l+' · ¼',c)
ax.text(5,4.72,'Gametos de un progenitor',ha='center',fontsize=12)
ax.text(.8,2.35,'Gametos\ndel otro',ha='center',va='center',fontsize=11)
ax.text(5,.45,'Genotipos esperados: ¼ AA, ½ Aa, ¼ aa',ha='center',fontsize=12)
finish(fig,'mendel')
# pedigree no overlay labels
fig,ax=canvas(5.8,4.5)
def person(x,y,kind,fill=False):
    fc=TEAL if fill else 'white'
    if kind=='square':ax.add_patch(Rectangle((x-.32,y-.32),.64,.64,ec=INK,fc=fc,lw=2,zorder=2))
    else:ax.add_patch(Circle((x,y),.32,ec=INK,fc=fc,lw=2,zorder=2))
person(3.8,4,'square');person(6.2,4,'circle')
ax.plot([4.12,5.88],[4,4],color=INK,lw=1.8)
ax.plot([5,5],[4,2.85],color=INK,lw=1.8);ax.plot([2.1,7.9],[2.85,2.85],color=INK,lw=1.8)
for x,l,k,fill in [(2.1,'AA','square',False),(5,'Aa','circle',False),(7.9,'aa','square',True)]:
    ax.plot([x,x],[2.85,2.12],color=INK,lw=1.8);person(x,1.8,k,fill);ax.text(x,1.2,l,ha='center')
ax.text(3.8,4.55,'Aa',ha='center');ax.text(6.2,4.55,'Aa',ha='center')
ax.text(5,.55,'Relleno: fenotipo recesivo\nModelo ficticio',ha='center',fontsize=13)
finish(fig,'pedigree')
# Relative likelihood for 40 recombinants among 200 independent offspring.
r=np.linspace(.001,.5,500)
rel=np.exp(40*np.log(r/.2)+160*np.log((1-r)/.8))
fig,ax=plt.subplots(figsize=(5.2,4.2))
ax.plot(r,rel,color=TEAL,lw=2.6)
ax.scatter([.2],[1.0],color=BLUE,zorder=3)
ax.axvline(.2,color=BLUE,ls=':',lw=1.5)
ax.set(xlim=(0,.5),ylim=(0,1.06),xlabel='Fracción recombinante, r',ylabel='Verosimilitud relativa')
ax.set_xticks([0,.1,.2,.3,.4,.5])
ax.grid(alpha=.18);fig.tight_layout();finish(fig,'linkage_likelihood')
# qPCR model
x=np.linspace(0,18,200);fig,ax=plt.subplots(figsize=(5.4,4.5))
for n,c in [(10,TEAL),(100,BLUE)]:
    ax.plot(x,n*1.8**x,label=f'N₀ = {n}',color=c,lw=2.5,ls='-' if n==10 else '-.')
    cq=np.log(1e5/n)/np.log(1.8)
    ax.scatter(cq,1e5,color=c,zorder=4)
ax.axhline(1e5,ls='--',color=RED,label='Umbral sintético');ax.set(yscale='log',xlabel='Ciclo (modelo)',ylabel='Cantidad esperada',title='Modelo con E = 0,8');ax.legend(frameon=False,fontsize=10);ax.grid(alpha=.18);fig.tight_layout();finish(fig,'pcr')
# conceptual editing workflow (no operational details)
fig,ax=canvas(5.8,5.3)
box(ax,2.0,4.12,6,.60,'Reconocimiento molecular',BLUE,14)
box(ax,2.0,3.10,6,.60,'Perturbación conceptual',TEAL,14)
arrow(ax,(5,4.10),(5,3.76))
box(ax,.35,1.55,4.25,.85,'Secuencia\nconservada',TEAL,13)
box(ax,5.4,1.55,4.25,.85,'Secuencia\nmodificada',GOLD,13)
arrow(ax,(4,3.05),(2.48,2.48));arrow(ax,(6,3.05),(7.52,2.48))
ax.text(5,2.68,'Resultados',ha='center',fontsize=12)
ax.text(5,.82,'Verificar por separado:',ha='center',weight='bold',fontsize=14)
ax.text(5,.43,'Secuencia · estado celular · función',ha='center',fontsize=13)
finish(fig,'crispr')
