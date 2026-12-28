"""Original didactic diagrams and model curves (no experimental data)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse, Circle, FancyArrowPatch
OUT=Path(__file__).resolve().parents[1]/'assets/m02'
OUT.mkdir(parents=True,exist_ok=True)
TEAL='#166b73'; BLUE='#365f99'; RED='#b34b49'; GOLD='#a36c24'; INK='#173d4b'
plt.rcParams.update({'font.size':12,'text.color':INK,'axes.labelcolor':INK,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white'})
def finish(fig,name):
    fig.savefig(OUT/(name+'.png'),dpi=150,bbox_inches='tight',pad_inches=.18)
    plt.close(fig)
def canvas(w=10,h=5):
    fig,ax=plt.subplots(figsize=(w,h)); ax.set_xlim(0,10);ax.set_ylim(0,5);ax.axis('off');return fig,ax
def box(ax,x,y,w,h,label,c=TEAL):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.05,rounding_size=.12',fc='white',ec=c,lw=2,zorder=2))
    ax.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=12,zorder=4)
def arrow(ax,a,b,c=INK,ls='-',rad=0):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=14,color=c,lw=1.8,linestyle=ls,connectionstyle=f'arc3,rad={rad}',zorder=1))
def ellipse(ax,x,y,w,h,label,c=TEAL):
    ax.add_patch(Ellipse((x,y),w,h,fc='white',ec=c,lw=2,zorder=2));ax.text(x,y,label,ha='center',va='center',fontsize=10,zorder=4)
def chart(name,x,curves,xlab,ylab,title,log=False):
    fig,ax=plt.subplots(figsize=(7,4.2))
    for i,(y,l,c) in enumerate(curves):ax.plot(x,y,label=l,color=c,lw=2.5,ls=('-', '--', ':')[i%3])
    if log:ax.set_xscale('log')
    ax.set(xlabel=xlab,ylabel=ylab,title=title); ax.grid(alpha=.18)
    if any(l for _,l,_ in curves):ax.legend(frameon=False)
    fig.tight_layout();finish(fig,name)
r=np.linspace(1,20,300)
chart('scale',r,[(3/r,'',TEAL)],'Radio (µm)','A/V (µm⁻¹)','Escala de una esfera')
# Capacity versus demand from the synthetic example, not observations.
fig,ax=plt.subplots(figsize=(5.2,4.1))
rr=np.linspace(2,15,300)
ax.plot(rr,36/rr,color=TEAL,lw=2.5,label='Capacidad máxima')
ax.axhline(6,color=GOLD,ls='--',lw=2,label='Demanda')
ax.scatter([6],[6],color=INK,zorder=4)
ax.set(xlabel='Radio (µm)',ylabel='Moléculas/(µm³·s)',xlim=(2,15),ylim=(0,19))
ax.legend(frameon=False,fontsize=11);ax.grid(alpha=.18);fig.tight_layout();finish(fig,'flux_capacity')
# Vertical composition for mobile, conceptual figures, not to scale.
fig,ax=canvas(5.3,7.1)
ax.text(5,4.77,'Bacteria',ha='center',weight='bold',fontsize=14)
ax.add_patch(FancyBboxPatch((1.2,3.15),7.6,1.35,boxstyle='round,pad=.05,rounding_size=.60',fc='#eff7f6',ec=TEAL,lw=2))
ellipse(ax,5,3.85,3.6,.72,'Nucleoide')
for x,y in [(2,3.55),(2.7,4.2),(7.8,3.55),(7.25,4.2),(3.7,3.35)]:ax.add_patch(Circle((x,y),.09,color=GOLD))
ax.text(5,2.90,'Puntos: ribosomas',ha='center',fontsize=12)
ax.text(5,2.48,'Célula animal',ha='center',weight='bold',fontsize=14)
ax.add_patch(Ellipse((5,1.30),8.2,1.98,fc='#eff7f6',ec=TEAL,lw=2))
ellipse(ax,3.5,1.65,2.5,.85,'Núcleo')
ellipse(ax,6.35,1.85,1.9,.42,'Retículo',BLUE)
ellipse(ax,6.65,1.32,2.2,.45,'Golgi',GOLD)
ellipse(ax,4.9,.72,2.8,.46,'Mitocondria',RED)
ax.text(5,.12,'Esquemas no a escala',ha='center',fontsize=12);finish(fig,'cell_types')
# Matrix and masks computed from the same fixture used in the lesson.
image=np.array([[1,1,2,1],[1,8,6,2],[2,5,7,1],[1,2,1,1]])
truth=np.array([[0,0,0,0],[0,1,1,0],[0,1,1,0],[0,0,0,0]])
fig,axs=plt.subplots(3,2,figsize=(5.4,7.7))
for ax,data,label in zip(axs.flat,[image,truth,image>=2,image>=5,image>=7],['Intensidad','Referencia','T = 2','T = 5','T = 7']):
    ax.imshow(data,cmap='Blues',vmin=0,vmax=8 if label=='Intensidad' else 1)
    ax.set_title(label,fontsize=13);ax.set_xticks([]);ax.set_yticks([])
    for i,j in np.ndindex(data.shape):
        ax.text(j,i,str(int(data[i,j])),ha='center',va='center',color='white' if data[i,j]>(4 if label=='Intensidad' else .5) else INK,fontsize=12)
axs.flat[-1].axis('off')
axs.flat[-1].text(.5,.5,'1: objeto\n0: fondo',ha='center',va='center',transform=axs.flat[-1].transAxes,fontsize=13)
fig.tight_layout();finish(fig,'segmentation')
fig,ax=canvas(10,4)
for x in np.linspace(.6,9.4,22):
    if 4.35<x<5.65:continue
    for y,sgn in [(3, -1),(1.55,1)]:
        ax.add_patch(Circle((x,y),.15,fc='#a9d9d9',ec=TEAL))
        for dx in [-.07,.07]:ax.plot([x+dx,x+dx],[y+sgn*.15,y+sgn*.58],color=GOLD,lw=1.4)
box(ax,4.45,1.25,1.1,2.05,'Canal');arrow(ax,(5,4.2),(5,.65),BLUE)
ax.text(5.75,4.1,'Soluto selectivo',color=BLUE)
ax.plot([8,8,8.3,8],[3.15,3.65,3.9,4.15],color=RED,lw=2);ax.text(8.3,4.35,'Glicano exterior',ha='center')
ax.text(.5,4.3,'Exterior acuoso');ax.text(.5,.5,'Citosol acuoso');finish(fig,'membrane')
t=np.linspace(0,120,300);chart('diffusion',t,[(1-np.exp(-3*.1*t/5),'r = 5 µm',TEAL),(1-np.exp(-3*.1*t/15),'r = 15 µm',BLUE)],'Tiempo (s)','c interior / c exterior','Relajación (P = 0,1 µm/s)')
# Conservative finite-cell diffusion, same case as lesson.
c=np.array([0.,0.,10.,0.,0.]); profiles={0:c.copy()}
for k in range(1,21):
    f=.4*(c[:-1]-c[1:])
    out=c.copy();out[:-1]-=f;out[1:]+=f;c=out
    if k in (1,2,20): profiles[k]=c.copy()
fig,ax=plt.subplots(figsize=(5.3,4.4))
for (k,c),color,marker in zip(profiles.items(),[INK,BLUE,GOLD,TEAL],['o','s','^','d']):
    ax.plot(np.arange(1,6),c,label=f'{k} '+('paso' if k==1 else 'pasos'),color=color,marker=marker,lw=1.8)
ax.set(xlabel='Celda',ylabel='Concentración (mol/m³)',xticks=range(1,6),ylim=(0,10.7))
ax.legend(frameon=False,fontsize=11);ax.grid(alpha=.18);fig.tight_layout();finish(fig,'diffusion_closed')
# Mobile-oriented conceptual comparison; all arrows cross the protein schematic.
fig,ax=plt.subplots(figsize=(5.3,7.2))
ax.set(xlim=(0,10),ylim=(0,9));ax.axis('off')
for y,title in [(7.4,'Canal pasivo'),(4.5,'Bomba Na⁺/K⁺'),(1.6,'Simporte Na⁺/glucosa')]:
    ax.text(5,y+1.25,title,ha='center',weight='bold',fontsize=14)
    for dy in (-.25,.25):ax.plot([1.7,8.3],[y+dy,y+dy],color=TEAL,lw=3,zorder=1)
    ax.add_patch(FancyBboxPatch((3.35,y-.48),3.3,.96,boxstyle='round,pad=.03',ec=INK,fc='white',lw=1.5,zorder=2))
    ax.text(.25,y+.55,'Fuera',fontsize=11);ax.text(.25,y-.72,'Dentro',fontsize=11)
def transport_arrow(x,y,direction,label,color):
    a,b=(y+.87,y-.87) if direction=='in' else (y-.87,y+.87)
    ax.add_patch(FancyArrowPatch((x,a),(x,b),arrowstyle='-|>',mutation_scale=14,color=color,lw=2,zorder=3))
    ax.text(x+.15,y+.64,label,color=color,ha='left',va='center',fontsize=11,zorder=4)
transport_arrow(5,7.4,'in','Ion',BLUE)
transport_arrow(4.1,4.5,'out','3 Na⁺',RED)
transport_arrow(5.85,4.5,'in','2 K⁺',BLUE)
ax.text(5,3.30,'ATP → ADP + Pi',ha='center',fontsize=11)
transport_arrow(4.1,1.6,'in','Na⁺',RED)
transport_arrow(5.85,1.6,'in','Glucosa',GOLD)
ax.text(5,.35,'Direcciones ilustrativas · no a escala',ha='center',fontsize=11)
finish(fig,'transport')
x=np.linspace(-2,2,200);chart('nernst',x,[(1000*8.314*310/96485*np.log(10)*x,'z = +1',TEAL),(-1000*8.314*310/96485*np.log(10)*x,'z = −1',RED)],'log₁₀(a exterior / a interior)','E (mV)','Nernst a 310 K')
t=np.linspace(0,30,301)
fig,ax=plt.subplots(figsize=(5.3,4.4))
for g,c in [(1,TEAL),(.5,BLUE)]:
    eq=(-270+60*g)/(3+g);tau=20/(3+g)
    ax.plot(t,eq+(-20-eq)*np.exp(-t/tau),label=f'gNa = {g:g} nS',color=c,lw=2.5,ls='-' if g==1 else '--')
    ax.axhline(eq,color=c,ls=':',lw=1.2)
ax.set(xlabel='Tiempo (ms)',ylabel='Potencial (mV)',ylim=(-75,-15));ax.legend(frameon=False,fontsize=11)
ax.grid(alpha=.18);fig.tight_layout();finish(fig,'parallel_rc')
fig,ax=canvas(5.4,5.0)
ax.add_patch(Ellipse((5,2.5),9.6,4.8,fc='#eff7f6',ec=TEAL,lw=2))
for x,y,w,h,l,c in [(3.3,2.8,3,1.45,'Núcleo',TEAL),(6.5,3.8,3.1,.65,'Retículo',BLUE),(7.1,2.8,2.4,.64,'Golgi',GOLD),(6.65,1.15,3.1,.61,'Mitocondria',RED),(2.65,1.6,3.1,.64,'Endosoma',BLUE),(7.1,1.9,2.8,.64,'Lisosoma',TEAL),(3.8,.87,2.4,.51,'Peroxisoma',GOLD)]:
    ax.add_patch(Ellipse((x,y),w,h,fc='white',ec=c,lw=2,zorder=2))
    ax.text(x,y,l,ha='center',va='center',fontsize=11,zorder=4)
finish(fig,'organelles')
# Vertical secretory route and endosomal branch to keep labels readable on narrow screens.
fig,ax=canvas(5.7,6.7)
ax.set_ylim(0,7.5)
for x,y,w,l in [(3.5,6.45,3,'RE'),(3.5,4.92,3,'Golgi'),(3.5,3.38,3,'Membrana'),(3.5,1.85,3,'Exterior'),(.25,3.38,2.65,'Endosoma'),(.25,1.85,2.65,'Lisosoma')]:
    box(ax,x,y,w,.65,l)
arrow(ax,(4.25,6.37),(4.25,5.65))
arrow(ax,(5.75,5.65),(5.75,6.37),BLUE,'--')
ax.text(3.98,6,'COPII',ha='right',fontsize=10)
ax.text(6,6,'COPI',ha='left',fontsize=10,color=BLUE)
arrow(ax,(5,4.84),(5,4.11))
arrow(ax,(5,3.3),(5,2.58))
arrow(ax,(3.43,3.88),(2.97,3.88),BLUE,'--')
arrow(ax,(2.97,3.53),(3.43,3.53),BLUE,'--')
arrow(ax,(1.58,4.11),(3.43,5.1),BLUE,'--')
arrow(ax,(1.58,3.3),(1.58,2.58),BLUE,'--')
ax.text(5.0,1.30,'Sólidas: vía secretora',ha='center',fontsize=11)
ax.text(5.0,.85,'Discontinuas: tráfico endocítico',ha='center',fontsize=11,color=BLUE)
ax.text(5.0,.5,'y recuperación',ha='center',fontsize=11,color=BLUE)
finish(fig,'traffic')
fig,ax=canvas(5.1,6.3);ax.set_ylim(0,7)
for y,l in [(6.07,'Ligando'),(4.91,'Receptor'),(3.75,'Mensajero'),(2.59,'Efector'),(1.43,'Respuesta')]:
    box(ax,2.05,y,4,.66,l)
for y in [6.07,4.91,3.75,2.59]:arrow(ax,(4.05,y-.07),(4.05,y-.43))
ax.plot([6.13,7.5,7.5,6.25],[1.76,1.76,5.24,5.24],color=RED,lw=2)
ax.plot([6.25,6.25],[5.04,5.44],color=RED,lw=2)
ax.text(5,.62,'Retroalimentación negativa',ha='center',color=RED,fontsize=12)
ax.text(5,.24,'Ejemplo de regulación',ha='center',fontsize=11)
finish(fig,'signaling')
x=np.logspace(-2,3,300);fig,ax=plt.subplots(figsize=(5.4,4.4))
for k,c in [(1,TEAL),(10,BLUE)]:
    ax.plot(x,x/(k+x),label=f'KD = {k} nM',color=c,lw=2.5,ls='-' if k==1 else '--');ax.vlines(k,0,.5,color=c,linestyle='--')
ax.axhline(.5,color=INK,alpha=.4,ls=':');ax.set(xscale='log',xlabel='Ligando libre (nM)',ylabel='Fracción ocupada',title='Ocupación de receptor');ax.legend(frameon=False);fig.tight_layout();finish(fig,'occupancy')
# Vertical cycle schematic: checkpoints at their transitions, not time scale.
fig,ax=canvas(5.2,6.0);ax.set_ylim(0,7)
for y,l in [(5.95,'G1'),(4.40,'S'),(2.85,'G2'),(1.30,'M')]:box(ax,2.0,y,4.0,.67,l)
for top in [5.95,4.4,2.85]:arrow(ax,(4,top-.06),(4,top-.80))
ax.text(4.2,5.55,'Control G1/S',va='center',fontsize=11,color=RED)
ax.text(4.2,2.47,'Control G2/M',va='center',fontsize=11,color=RED)
ax.text(4,.95,'M: control del huso antes de anafase',ha='center',fontsize=10,color=RED)
ax.plot([6.05,8.1,8.1],[1.64,1.64,6.29],color=INK,lw=1.7)
arrow(ax,(8.1,6.29),(6.1,6.29))
ax.text(8.6,3.95,'División',rotation=90,ha='center',va='center',fontsize=11)
finish(fig,'cycle')
x=np.linspace(1,5,400);fig,ax=plt.subplots(figsize=(5.2,4.1))
y=1.4*np.exp(-((x-2)/.13)**2)+.65*np.exp(-((x-4)/.18)**2)+.19*((x>2)&(x<4))
ax.fill_between(x,y,color='#b6d9d9');ax.plot(x,y,color=TEAL)
ax.set(xlabel='Contenido relativo de ADN',ylabel='Densidad ilustrativa',xticks=[2,3,4],xticklabels=['2C','S','4C']);fig.tight_layout();finish(fig,'dna_content')
# Meiosis arranged vertically; chromosome counts refer to separate nuclei.
fig,ax=canvas(5.5,6.8);ax.set_ylim(0,7)
def chrom(x,y,c,dup=True):
    ax.plot([x-.14,x+.14] if dup else [x,x],[y-.25,y+.25],lw=3.5,color=c,solid_capstyle='round')
    if dup:ax.plot([x+.14,x-.14],[y-.25,y+.25],lw=3.5,color=c,solid_capstyle='round')
for x,y,w in [(5,5.8,2.8),(2.8,3.6,2.1),(7.2,3.6,2.1),(1.3,1.3,1.7),(3.9,1.3,1.7),(6.1,1.3,1.7),(8.7,1.3,1.7)]:
    ax.add_patch(Ellipse((x,y),w,.95,fc='white',ec=TEAL,lw=1.8,zorder=0))
chrom(4.55,5.8,BLUE);chrom(5.45,5.8,RED);chrom(2.8,3.6,BLUE);chrom(7.2,3.6,RED)
for x,c in [(1.3,BLUE),(3.9,BLUE),(6.1,RED),(8.7,RED)]:chrom(x,1.3,c,False)
for a,b in [((4.55,5.25),(2.8,4.15)),((5.45,5.25),(7.2,4.15)),((2.5,3.05),(1.3,1.85)),((3.1,3.05),(3.9,1.85)),((6.9,3.05),(6.1,1.85)),((7.5,3.05),(8.7,1.85))]:arrow(ax,a,b)
ax.text(5,6.65,'Tras S: 2n, 4C',ha='center',fontsize=12)
ax.text(5,4.65,'Meiosis I',ha='center',fontsize=11)
ax.text(5,3.55,'n, 2C',ha='center',fontsize=11)
ax.text(5,2.5,'Meiosis II',ha='center',fontsize=11)
ax.text(5,.65,'n, 1C (cada núcleo)',ha='center',fontsize=11)
ax.text(5,.13,'Un par · sin recombinación',ha='center',fontsize=10)
finish(fig,'meiosis')
# Daughter-cell outcomes: each arrow is an alternative, not a temporal chain.
fig,ax=canvas(5.6,6.0);ax.set_ylim(0,7)
box(ax,.3,3.1,2.4,.8,'1 madre (S)')
for y,c,lab,prob,change in [(5.4,TEAL,'2 S','p₂','ΔS = +1; ΔD = 0'),(3.1,BLUE,'1 S + 1 D','p₁','ΔS = 0; ΔD = +1'),(.8,GOLD,'2 D','p₀','ΔS = −1; ΔD = +2')]:
    box(ax,6.0,y,3.6,.8,lab,c)
    arrow(ax,(2.77,3.5),(5.93,y+.4),c)
    ax.text(4.1,(3.5+y+.4)/2+.38,prob,ha='center',color=c,fontsize=13,weight='bold')
    ax.text(7.8,y-.30,change,ha='center',fontsize=10)
ax.text(5,6.7,'Resultados alternativos de una división',ha='center',fontsize=12)
ax.text(5,.15,'S: madre · D: diferenciada · p₂ + p₁ + p₀ = 1',ha='center',fontsize=10)
finish(fig,'differentiation')
fig,ax=canvas(5.8,6.7);ax.set_ylim(0,7.5)
ax.text(2.5,7.2,'Intrínseca',ha='center',weight='bold',fontsize=13,color=TEAL)
ax.text(7.5,7.2,'Extrínseca',ha='center',weight='bold',fontsize=13,color=BLUE)
for x,y,w,l,c in [(.2,6,4.6,'Daño / pérdida\n de soporte',TEAL),(5.2,6,4.6,'Receptor\nde muerte',BLUE),(.2,4.5,4.6,'BAX/BAK · MOMP',TEAL),(5.2,4.5,4.6,'FADD · caspasa 8',BLUE),(.2,3,4.6,'Citocromo c\nApoptosoma',TEAL),(.2,1.5,4.6,'Caspasa 9',TEAL),(5.2,1.5,4.6,'Caspasas\nefectoras 3/7',RED)]:
    box(ax,x,y,w,.85,l,c)
for a,b in [((2.5,5.92),(2.5,5.43)),((2.5,4.42),(2.5,3.93)),((2.5,2.92),(2.5,2.43)),((7.5,5.92),(7.5,5.43)),((7.5,4.42),(7.5,2.43)),((4.88,1.93),(5.12,1.93))]:arrow(ax,a,b)
ax.text(5,.66,'Convergencia simplificada',ha='center',fontsize=11)
ax.text(5,.30,'No se muestran todas las conexiones',ha='center',fontsize=10)
finish(fig,'apoptosis')
t=np.linspace(0,10,250);fig,ax=plt.subplots(figsize=(5.3,4.2))
for y,label,c,ls in [(np.exp(.1*t),'b−d = 0,1/día',TEAL,'-'),(np.ones_like(t),'b−d = 0',BLUE,'--'),(np.exp(-.1*t),'b−d = −0,1/día',RED,':')]:
    ax.plot(t,y,label=label,color=c,ls=ls,lw=2.5)
ax.set(xlabel='Días',ylabel='N/N₀');ax.legend(frameon=False,fontsize=11);ax.grid(alpha=.18);fig.tight_layout();finish(fig,'growth')
# Synthetic first-exit cohort and association/washout; not measurements.
t=np.linspace(0,30,301)
e=1000*np.exp(-.2*t)
fig,ax=plt.subplots(figsize=(5.4,4.4))
ax.plot(t,e,color=INK,lw=2.4,label='Endosoma')
ax.plot(t,.6*(1000-e),color=TEAL,lw=2.4,ls='--',label='Reciclaje acumulado')
ax.plot(t,.4*(1000-e),color=GOLD,lw=2.4,ls=':',label='Degradación acumulada')
ax.set(xlabel='Tiempo (min)',ylabel='Moléculas (media)',ylim=(0,1050))
ax.legend(frameon=False,fontsize=10);ax.grid(alpha=.18)
fig.tight_layout();finish(fig,'endosomal_fates')
t=np.linspace(0,12,301)
fig,ax=plt.subplots(figsize=(5.4,4.4))
for kon,koff,c,lab,ls in [(.1,.2,TEAL,'A','-'),(.02,.04,BLUE,'B','--')]:
    y=np.where(t<=2,.5*(1-np.exp(-(2*kon+koff)*t)),.5*(1-np.exp(-(2*kon+koff)*2))*np.exp(-koff*(t-2)))
    ax.plot(t,y,color=c,lw=2.5,ls=ls,label=lab)
ax.axvline(2,color=INK,ls=':',label='Lavado')
ax.set(xlabel='Tiempo (min)',ylabel='Ocupación',ylim=(0,.32))
ax.legend(frameon=False,fontsize=11);ax.grid(alpha=.18)
fig.tight_layout();finish(fig,'binding_pulse')

# Age density and two complete tetrad outcomes from analytical models.
T=24;rate=np.log(2)/T
xx=np.linspace(0,T,301);aa=-np.log(1-.6/2)/rate;bb=-np.log(1-.85/2)/rate
fig,ax=plt.subplots(figsize=(5.3,4.2))
for lo,hi,c,lab in [(0,aa,TEAL,'G1: 60 %'),(aa,bb,BLUE,'S: 25 %'),(bb,T,GOLD,'G2/M: 15 %')]:
    v=np.linspace(lo,hi,100)
    ax.fill_between(v,2*rate*np.exp(-rate*v),color=c,alpha=.5,label=lab)
ax.plot(xx,2*rate*np.exp(-rate*xx),color=INK,lw=2)
ax.axhline(1/T,color=RED,ls='--',label='Uniforme')
for v in [aa,bb]:ax.axvline(v,color=INK,ls=':',lw=1)
ax.set(xlabel='Edad celular (h)',ylabel='Densidad (h⁻¹)',xlim=(0,T),ylim=(0,.064))
ax.legend(frameon=True,facecolor='white',framealpha=.95,fontsize=10);ax.grid(alpha=.15);fig.tight_layout();finish(fig,'cycle_age')
fig,ax=canvas(5.4,4.0)
for y,title,haps in [(3.0,'Sin intercambio',['AB','AB','ab','ab']),(0.8,'Un intercambio',['AB','ab','Ab','aB'])]:
    ax.text(5,y+1.25,title,ha='center',fontsize=13,weight='bold')
    for i,h in enumerate(haps):
        x=.5+i*2.35
        box(ax,x,y,1.95,.9,h,RED if h in ('Ab','aB') else TEAL)
        if h in ('Ab','aB'):ax.text(x+.975,y-.34,'Recomb.',ha='center',fontsize=10,color=RED)
ax.text(5,.08,'Cuatro productos de cada meiosis',ha='center',fontsize=11)
finish(fig,'tetrads')

# Discrete independent clone branching, analytic extinction recursion.
g=np.arange(0,11);e=[0.]
for _ in g[1:]:e.append(.25+.5*e[-1]+.25*e[-1]**2)
fig,ax=plt.subplots(figsize=(5.3,4.2))
ax.plot(g,e,color=TEAL,marker='o',label='p₀ = p₂ = 0,25',lw=2)
ax.plot(g,np.zeros_like(g),color=BLUE,marker='s',ls='--',label='p₁ = 1')
ax.set(xlabel='Generaciones',ylabel='Probabilidad de extinción',ylim=(-.04,1),xticks=range(0,11,2))
ax.legend(frameon=False,fontsize=11);ax.grid(alpha=.18);fig.tight_layout();finish(fig,'clone_extinction')
# Same net growth, distinct cumulative birth/death fluxes.
t=np.linspace(0,4,201);h=1000*np.expm1(.1*t)/.1
fig,(ax1,ax2)=plt.subplots(2,1,figsize=(5.3,6.6),sharex=True)
ax1.plot(t,1000*np.exp(.1*t),color=INK,lw=2.4,label='A y B (coinciden)')
ax1.set(ylabel='Viables (media)',ylim=(950,1550));ax1.legend(frameon=False,fontsize=10)
for b,d,c,l in [(.4,.3,TEAL,'A'),(.15,.05,BLUE,'B')]:
    ax2.plot(t,b*h,color=c,lw=2.3,label=f'{l}: divisiones')
    ax2.plot(t,d*h,color=c,lw=2.3,ls='--',label=f'{l}: pérdidas')
ax2.set(xlabel='Tiempo (días)',ylabel='Eventos acumulados');ax2.legend(frameon=False,fontsize=10)
for ax in (ax1,ax2):ax.grid(alpha=.18)
fig.tight_layout();finish(fig,'turnover_events')
