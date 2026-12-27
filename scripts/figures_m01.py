"""Original educational schematics and computed plots; no empirical images."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, FancyArrowPatch
P=Path(__file__).resolve().parents[1]/'assets/m01'
P.mkdir(exist_ok=True,parents=True)
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white','text.color':'#173746','axes.labelcolor':'#173746'})
TEAL='#176d73'; GOLD='#b77b20'; RED='#bb493e'; BLUE='#3176af'; INK='#173746'
def save(fig,name):
    fig.savefig(P/(name+'.png'),dpi=145,bbox_inches='tight',facecolor='white');plt.close(fig)
def diagram(name,figsize=(8,3.6)):
    f,a=plt.subplots(figsize=figsize);a.set_xlim(0,10);a.set_ylim(0,5);a.axis('off');return f,a
def box(a,x,y,w,h,label,color=TEAL,fs=11):
    # Foreground patches and labels always occlude connectors; no line through text.
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=.08',facecolor='white',edgecolor=color,linewidth=2,zorder=3))
    a.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=fs,zorder=4)
def arrow(a,x1,y1,x2,y2,color=INK):
    a.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=13,color=color,linewidth=1.5,zorder=2))
def atom(a,x,y,label,color,r=.29):
    a.add_patch(Circle((x,y),r,facecolor=color,edgecolor='white',linewidth=1.4,zorder=3))
    a.text(x,y,label,color='white',weight='bold',ha='center',va='center',zorder=4)
def circle_link(a,p,q,rp,rq,offset=0,linewidth=2.5):
    """Connect circle boundaries, including parallel offset bonds."""
    p,q=np.asarray(p,dtype=float),np.asarray(q,dtype=float)
    direction=(q-p)/np.linalg.norm(q-p)
    normal=np.array([-direction[1],direction[0]])
    if abs(offset)>=min(rp,rq): raise ValueError('bond offset exceeds radius')
    start=p+normal*offset+direction*np.sqrt(rp*rp-offset*offset)
    end=q+normal*offset-direction*np.sqrt(rq*rq-offset*offset)
    a.plot([start[0],end[0]],[start[1],end[1]],color=INK,lw=linewidth,zorder=2,solid_capstyle='butt')

f,a=diagram('polarity',(5.4,6.5));a.set_aspect('equal');a.set_ylim(-.4,12)
o=(5,9.5);theta=np.deg2rad(104.5/2);length=2.0
hs=[(o[0]+sign*length*np.sin(theta),o[1]-length*np.cos(theta)) for sign in [-1,1]]
for h in hs: circle_link(a,o,h,.55,.45);atom(a,*h,'H',BLUE,.45)
atom(a,*o,'O',RED,.55)
a.text(5,11.1,'H₂O: angular',ha='center',weight='bold',fontsize=14)
a.text(5,6.8,'Dipolo neto no nulo',ha='center',fontsize=12)
arrow(a,5,8.92,5,7.65,GOLD)
c=(5,4.3)
for x in [2.8,7.2]:
    oxy=(x,4.3)
    for offset in [-.13,.13]:circle_link(a,c,oxy,.45,.55,offset,2.2)
    atom(a,*oxy,'O',RED,.55)
atom(a,*c,'C',TEAL,.45)
a.text(5,5.8,'CO₂: lineal',ha='center',weight='bold',fontsize=14)
arrow(a,3.2,3.1,4.85,3.1,GOLD);arrow(a,6.8,3.1,5.15,3.1,GOLD)
a.text(5,2.15,'Contribuciones opuestas · suma cero',ha='center',fontsize=11)
a.text(5,.85,'Flechas: dipolos físicos',ha='center',fontsize=11)
a.text(5,.25,'Desde carga negativa hacia positiva',ha='center',fontsize=11)
save(f,'polarity')
f,a=plt.subplots(figsize=(7,3.6));x=np.linspace(-3,3,301);a.plot(x,1/(1+10**(-x)),color=TEAL,lw=3);a.axvline(0,color=GOLD,ls='--');a.axhline(.5,color=GOLD,ls='--');a.scatter([0],[.5],color=INK,zorder=3);a.annotate('pH = pKa; fracción = 0,5',(0,.5),xytext=(.4,.27),arrowprops={'arrowstyle':'->','color':INK},fontsize=10);a.set(xlabel='pH − pKa',ylabel='Fracción desprotonada',ylim=(0,1.04));a.grid(alpha=.18);save(f,'buffer')
f,a=diagram('bilayer',(8,4.3));a.set_ylim(-.65,5);a.text(5,4.65,'Medio acuoso',ha='center');a.text(5,.4,'Medio acuoso',ha='center')
# Put the interior label beside the tails rather than painting a white box over them.
for x in np.linspace(.85,7.8,14):
    for y,sign in [(3.65,-1),(1.35,1)]:
        a.plot([x-.07,x-.16,x-.1],[y+sign*.14,y+sign*.55,y+sign*1.02],color=GOLD,lw=2,zorder=2)
        a.plot([x+.07,x+.15,x+.1],[y+sign*.14,y+sign*.55,y+sign*1.02],color=GOLD,lw=2,zorder=2)
        a.add_patch(Circle((x,y),.19,color=TEAL,zorder=3))
a.text(9,2.5,'Interior\napolar',ha='center',va='center',fontsize=11,zorder=4)
a.add_patch(Circle((2.0,-.15),.15,color=TEAL));a.text(2.25,-.15,'Cabezas polares',va='center',fontsize=11)
a.plot([6.0,6.13,6.02],[.04,-.15,-.34],color=GOLD,lw=2);a.text(6.3,-.15,'Colas apolares',va='center',fontsize=11);save(f,'bilayer')
# Stacked panels, with larger labels for narrow study pages.
f,(a,b)=plt.subplots(2,1,figsize=(4.6,5.4))
for ax in (a,b):
    ax.set_xlim(0,5);ax.set_ylim(0,4.4);ax.set_aspect('equal');ax.axis('off')
center=np.array([2.5,2.1]);radius=.39;w=1.15;h=.68
for x,y,label in [(2.5,3.5,'H'),(.85,2.1,'H₃N⁺'),(4.15,2.1,'COO⁻'),(2.5,.7,'R')]:
    target=np.array([x,y]);direction=(target-center)/np.linalg.norm(target-center)
    start=center+radius*direction
    end=target-direction*(w/2 if direction[0] else h/2)
    a.plot([start[0],end[0]],[start[1],end[1]],color=INK,lw=2,zorder=2,solid_capstyle='butt')
    box(a,x-w/2,y-h/2,w,h,label,fs=12)
atom(a,*center,'Cα',TEAL,radius)
a.text(2.5,4.15,'Aminoácido (zwitterión)',ha='center',fontsize=13,weight='bold')
b.text(2.5,4.15,'Nucleótido (esquema)',ha='center',fontsize=13,weight='bold')
box(b,.55,1.1,1.55,.95,'Fosfato',fs=12);box(b,2.8,1.1,1.55,.95,'Pentosa',fs=12);box(b,2.8,2.75,1.55,.95,'Base',GOLD,12)
b.plot([2.1,2.8],[1.575,1.575],lw=2,color=INK,zorder=2)
b.plot([3.575,3.575],[2.05,2.75],lw=2,color=INK,zorder=2)
f.tight_layout(pad=.3);save(f,'building_blocks')
f,a=plt.subplots(figsize=(5.1,4.1));s=np.linspace(0,16,300);a.plot(s,12*s/(2+s),lw=2.8,color=TEAL,label='Basal: Km = 2 mM');a.plot(s,12*s/(4+s),lw=2.2,color=GOLD,ls='--',label='Competitiva: Km ap. = 4');a.axhline(12,lw=1,ls=':',color=INK,label='Vmax = 12 µM/min');a.scatter([2],[6],color=INK,zorder=4);a.annotate('Km, Vmax/2',(2,6),xytext=(4,4.5),arrowprops={'arrowstyle':'->'});a.set(xlabel='[S] (mM)',ylabel='v (µM/min)',ylim=(0,13));a.legend(fontsize=10,loc='lower right',frameon=False);a.grid(alpha=.18);save(f,'kinetics')
f,a=diagram('glycolysis',(9,3.6));box(a,.35,2,2,1,'Glucosa\n6 C');box(a,3.8,2,2.4,1,'2 × triosa\n3 C cada una');box(a,7.65,2,2,1,'2 × piruvato\n3 C cada uno');arrow(a,2.4,2.5,3.7,2.5);arrow(a,6.25,2.5,7.55,2.5);a.text(3.1,3.55,'−2 ATP',ha='center',color=RED,weight='bold');a.text(6.9,3.65,'+4 ATP\n+2 NADH',ha='center',color=TEAL,weight='bold');a.text(5,.7,'Balance neto: 2 ATP + 2 NADH; no libera CO₂',ha='center');save(f,'glycolysis')
f,a=diagram('respiration',(10,6.1));a.set_ylim(-1.6,5)
a.axhspan(2.0,3.0,color='#dce9e8',zorder=0);a.text(5,4.8,'Espacio intermembrana (+ H⁺)',ha='center')
a.text(5,.2,'Matriz',ha='center');xs=[.55,2.25,4.7,6.9,8.55]
for x,l in zip(xs,['I','II','III','IV','ATP\nsintasa']):
    box(a,x,1.8,1.05,1.4,l,TEAL if l!='II' else GOLD,10)
for x in [1.075,5.225,7.425]:arrow(a,x,3.2,x,4.2,RED)
# H+ passes through ATP synthase; two arrow segments explicitly stop at its borders.
arrow(a,9.075,4.2,9.075,3.2,TEAL);arrow(a,9.075,1.8,9.075,1.15,TEAL)
a.text(9.075,.85,'ADP + Pi → ATP',ha='center',fontsize=9)
a.text(1.075,1.15,'NADH',ha='center',fontsize=9);a.text(2.775,1.15,'Succinato',ha='center',fontsize=9)
a.text(3.95,2.55,'Q',ha='center',va='center',weight='bold',zorder=4)
a.text(6.32,2.85,'c',ha='center',weight='bold',zorder=4)
# I and II both donate to Q; route I above II rather than across its label.
a.plot([1.6,1.85,3.7],[2.85,3.55,3.55],color=INK,lw=1.5,zorder=2)
arrow(a,3.7,3.55,3.88,2.75)
arrow(a,3.3,2.35,3.75,2.48);arrow(a,4.15,2.55,4.7,2.55)
arrow(a,5.75,2.55,6.05,2.55);arrow(a,6.55,2.55,6.9,2.55)
a.text(7.425,1.05,'O₂ → H₂O',ha='center',fontsize=9)
# Explicit arrow key, also readable without the color distinction (direction and labels).
for y,color,label in [(-.28,RED,'H⁺ hacia espacio intermembrana (I, III y IV)'),(-.76,INK,'Transferencia de electrones (Q: ubiquinona; c: citocromo c)'),(-1.24,TEAL,'Retorno de H⁺ a matriz por ATP sintasa')]:
    if color==RED: arrow(a,.925,y-.17,.925,y+.17,color)
    elif color==TEAL: arrow(a,.925,y+.17,.925,y-.17,color)
    else: arrow(a,.6,y,1.25,y,color)
    a.text(1.42,y,label,va='center',fontsize=11)
save(f,'respiration')
