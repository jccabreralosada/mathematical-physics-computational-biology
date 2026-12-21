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
# DNA antiparallel
fig,ax=canvas(9,4)
xs=[2.2,3.6,5,6.4,7.8]
ax.plot([1.65,8.35],[3.55,3.55],color=TEAL,lw=3);ax.plot([1.65,8.35],[1.45,1.45],color=BLUE,lw=3)
for x,a,b in zip(xs,'AGTCC','TCAGG'):
    box(ax,x-.27,2.9,.54,.55,a,TEAL)
    box(ax,x-.27,1.55,.54,.55,b,BLUE)
    ax.plot([x,x],[2.15,2.85],color=GOLD,lw=2,ls=':')
ax.text(1.15,3.55,'5′',ha='center');ax.text(8.85,3.55,'3′',ha='center')
ax.text(1.15,1.45,'3′',ha='center');ax.text(8.85,1.45,'5′',ha='center')
ax.text(5,4.2,'Esqueleto fosfato–azúcar',ha='center');ax.text(5,.65,'Pares complementarios · los enlaces punteados no son fosfodiéster',ha='center',fontsize=11)
finish(fig,'dna')
# chromatin levels
fig,ax=canvas(10,4)
labels=['ADN dúplex','Nucleosomas','Cromatina','Cromosoma']
for x,l in zip([.15,2.75,5.35,7.95],labels):
    box(ax,x,1.85,1.9,1.0,l,TEAL,12)
for a,b in [(2.1,2.7),(4.7,5.3),(7.3,7.9)]:arrow(ax,(a,2.35),(b,2.35))
ax.text(5,3.5,'Niveles de organización, no una ruta única',ha='center',weight='bold')
ax.text(5,1,'≈147 bp por núcleo de nucleosoma · plegamiento variable',ha='center',fontsize=12)
finish(fig,'chromatin')
# replication: fork right, strands behind separate. labels outside, new arrows distinct
fig,ax=canvas(10,5)
ax.plot([.8,6,9.25],[3.85,3.85,2.75],color=INK,lw=2.4)
ax.plot([.8,6,9.25],[1.15,1.15,2.25],color=INK,lw=2.4)
for x,y,t in [(.45,3.85,'3′'),(.45,1.15,'5′'),(9.65,2.75,'5′'),(9.65,2.25,'3′')]:ax.text(x,y,t,ha='center',va='center')
arrow(ax,(1.25,3.37),(5.7,3.37),TEAL)
for a,b in [(5.65,4.2),(3.85,2.5),(2.15,.9)]:arrow(ax,(a,1.65),(b,1.65),BLUE)
ax.text(3.5,3.05,'Conductora 5′ → 3′',ha='center',color=TEAL)
ax.text(3.4,1.99,'Retardada 3′ ← 5′ (fragmentos)',ha='center',color=BLUE)
arrow(ax,(6.15,4.35),(8.4,4.35));ax.text(7.25,4.65,'Avance de horquilla',ha='center',fontsize=12)
ax.text(4.8,.4,'Oscuro: moldes  ·  verde/azul: cadenas nuevas',ha='center',fontsize=12)
finish(fig,'replication')
# repair
fig,ax=canvas(10,5.5)
rows=[('Base alterada','BER'),('Distorsión local','NER'),('Mal apareamiento','MMR'),('Rotura de doble cadena','HR / NHEJ')]
for i,(a,b) in enumerate(rows):
    y=4.05-i*1.03
    box(ax,.4,y,3.7,.69,a,BLUE,12);box(ax,5.8,y,3.6,.69,b,TEAL,12);arrow(ax,(4.17,y+.345),(5.73,y+.345))
ax.text(5,.2,'Asociaciones típicas, no exclusivas · reparación no siempre exacta',ha='center',fontsize=11)
finish(fig,'repair')
# transcription
fig,ax=canvas(10,5)
def gene(ax,y,spliced=False):
    if spliced:
        for x,label in [(3.2,'E1'),(4.4,'E2'),(5.6,'E3')]:
            box(ax,x,y,1.15,.65,label,TEAL)
    else:
        ax.plot([2.1,7.8],[y+.325,y+.325],color=GOLD,lw=3)
        for x,l in [(2.1,'E1'),(4.4,'E2'),(6.65,'E3')]:box(ax,x,y,1.15,.65,l,TEAL)
for y,t in [(3.95,'ADN'),(2.5,'pre-ARN'),(.85,'ARN maduro')]:
    ax.text(.55,y+.33,t,ha='left',va='center',fontsize=12)
    gene(ax,y,y<1)
arrow(ax,(8.3,3.93),(8.3,3.2));ax.text(8.45,3.56,'Transcripción',ha='left',va='center',fontsize=10)
arrow(ax,(8.3,2.47),(8.3,1.56));ax.text(8.45,2.03,'Splicing',ha='left',va='center',fontsize=10)
ax.text(5.1,.3,'E: exón · segmentos ocres: intrones · cap y poli(A) omitidos',ha='center',fontsize=11)
finish(fig,'transcription')
# translation
fig,ax=canvas(10,4.2)
for x,c,a in zip([.4,2.3,4.2,6.1,8],['AUG','GAA','UUU','GGC','UAA'],['Met (M)','Glu (E)','Phe (F)','Gly (G)','STOP']):
    box(ax,x,2.9,1.55,.72,c,BLUE)
    arrow(ax,(x+.775,2.82),(x+.775,1.85),TEAL if a!='STOP' else RED)
    box(ax,x,1.05,1.55,.72,a,TEAL if a!='STOP' else RED,12)
arrow(ax,(.3,4.15),(9.7,4.15));ax.text(5,4.55,'Lectura del ARNm de 5′ a 3′',ha='center')
ax.text(5,.4,'STOP termina: no representa ningún aminoácido',ha='center',fontsize=12)
finish(fig,'translation')
x=np.logspace(-2,3,400)
chart('regulation',x,[(x/(5+x),'KD = 5 nM',TEAL),(x/(20+x),'KD = 20 nM',BLUE)],'Factor libre (nM)','Ocupación θ','Ocupación ideal de un sitio',logx=True)
# Epigenetic marks inside each card, no overlaps, both strands explicitly stacked.
fig,ax=canvas(10,5.5)
def methyl_card(x,y,w,label,marks,c):
    box(ax,x,y,w,1.02,'',c)
    ax.text(x+w/2,y+.79,label,ha='center',va='center',fontsize=12)
    for i,yrow in enumerate([y+.42,y+.18]):
        ax.plot([x+.4,x+w-.4],[yrow,yrow],color=INK,lw=2,zorder=4)
        if i in marks:ax.add_patch(Circle((x+w/2,yrow+.08),.068,fc=RED,ec=RED,zorder=5))
methyl_card(3.25,3.88,3.5,'ADN marcado',{0,1},TEAL)
methyl_card(3.25,2.25,3.5,'Hemimetilado',{0},BLUE)
arrow(ax,(5,3.82),(5,3.34));ax.text(5.2,3.56,'Replicación',fontsize=11)
methyl_card(.35,.55,3.6,'Mantenimiento',{0,1},TEAL)
methyl_card(6.05,.55,3.6,'Pérdida pasiva',{0},GOLD)
arrow(ax,(4.1,2.19),(2.15,1.64),TEAL);arrow(ax,(5.9,2.19),(7.85,1.64),GOLD)
ax.text(5,.16,'Puntos rojos: marcas · dos líneas: dos hebras',ha='center',fontsize=11)
finish(fig,'epigenetics')
# Punnett
fig,ax=canvas(7,5)
for x,l in [(4,'A'),(6,'a')]:ax.text(x,4.22,l,ha='center',weight='bold')
for y,l in [(3.0,'A'),(1.65,'a')]:ax.text(2.25,y,l,ha='center',weight='bold')
for x,y,l,c in [(3.15,2.45,'AA',TEAL),(5.15,2.45,'Aa',BLUE),(3.15,1.1,'Aa',BLUE),(5.15,1.1,'aa',GOLD)]:
    box(ax,x,y,1.7,1.1,l+' · ¼',c)
ax.text(5,4.72,'Gametos de un progenitor',ha='center',fontsize=12)
ax.text(.8,2.35,'Gametos\ndel otro',ha='center',va='center',fontsize=11)
ax.text(5,.45,'Genotipos esperados: ¼ AA, ½ Aa, ¼ aa',ha='center',fontsize=12)
finish(fig,'mendel')
# pedigree no overlay labels
fig,ax=canvas(9,4.6)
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
ax.text(5,.55,'Relleno: fenotipo recesivo en este modelo ficticio',ha='center',fontsize=12)
finish(fig,'pedigree')
# qPCR model
x=np.arange(0,19);fig,ax=plt.subplots(figsize=(7.4,4.4))
for n,c in [(10,TEAL),(100,BLUE)]:ax.plot(x,n*1.8**x,label=f'N₀ = {n}',color=c,lw=2.5)
ax.axhline(1e5,ls='--',color=RED,label='Umbral sintético');ax.set(yscale='log',xlabel='Ciclo (modelo)',ylabel='Cantidad esperada',title='Amplificación idealizada (E = 0,8)');ax.legend(frameon=False,fontsize=10);ax.grid(alpha=.18);fig.tight_layout();finish(fig,'pcr')
# conceptual editing workflow (no operational details)
fig,ax=canvas(10,5)
box(ax,3.1,4,3.8,.7,'Reconocimiento molecular',BLUE,12)
box(ax,3.1,2.9,3.8,.7,'Perturbación conceptual',TEAL,12)
arrow(ax,(5,3.95),(5,3.68))
box(ax,.4,1.45,3.8,.75,'Secuencia conservada',TEAL,12);box(ax,5.8,1.45,3.8,.75,'Secuencia modificada',GOLD,12)
arrow(ax,(4.3,2.83),(2.3,2.27));arrow(ax,(5.7,2.83),(7.7,2.27))
ax.text(5,2.35,'Resultados posibles',ha='center',fontsize=11)
ax.text(5,.85,'Verificar secuencia, estado celular y función por separado.',ha='center',weight='bold',fontsize=12)
ax.text(5,.3,'Esquema conceptual · sin parámetros, guías ni protocolo.',ha='center',fontsize=11)
finish(fig,'crispr')
