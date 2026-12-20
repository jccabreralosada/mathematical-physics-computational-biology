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
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.08',facecolor='white',edgecolor=color,linewidth=2))
    a.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=fs)
def arrow(a,x1,y1,x2,y2,color=INK):
    a.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=13,color=color,linewidth=1.5))
def atom(a,x,y,label,color,r=.29):
    a.add_patch(Circle((x,y),r,facecolor=color,edgecolor='white',linewidth=1.4));a.text(x,y,label,color='white',weight='bold',ha='center',va='center')
f,a=diagram('polarity')
for x,y in [(1.3,1.7),(3.7,1.7)]:
    a.plot([2.5,x],[3.2,y],color=INK,lw=3);atom(a,x,y,'H',BLUE)
atom(a,2.5,3.2,'O',RED,.36);a.text(2.5,.85,'H₂O: angular, dipolo neto no nulo',ha='center')
for x in [6.3,8.9]:
    a.plot([7.6,x],[3.2,3.2],color=INK,lw=3);atom(a,x,3.2,'O',RED,.36)
atom(a,7.6,3.2,'C',TEAL);a.text(7.6,.85,'CO₂: lineal, dipolo neto nulo',ha='center')
arrow(a,2.5,2.9,2.5,1.5,GOLD);arrow(a,7.55,2.6,6.6,2.6,GOLD);arrow(a,7.65,2.6,8.6,2.6,GOLD)
a.text(5,4.6,'Geometría y cancelación de contribuciones',ha='center',weight='bold',fontsize=14)
save(f,'polarity')
f,a=plt.subplots(figsize=(7,3.6));x=np.linspace(-3,3,301);a.plot(x,1/(1+10**(-x)),color=TEAL,lw=3);a.axvline(0,color=GOLD,ls='--');a.axhline(.5,color=GOLD,ls='--');a.scatter([0],[.5],color=INK,zorder=3);a.set(xlabel='pH − pKa',ylabel='Fracción desprotonada',ylim=(0,1.04));a.grid(alpha=.18);save(f,'buffer')
f,a=diagram('bilayer');a.text(5,4.65,'Medio acuoso',ha='center');a.text(5,.4,'Medio acuoso',ha='center')
for x in np.linspace(1,9,15):
    for y,sign in [(3.6,-1),(1.4,1)]:
        a.plot([x-.07,x-.16,x-.1],[y,y+sign*.55,y+sign*.96],color=GOLD,lw=2);a.plot([x+.07,x+.15,x+.1],[y,y+sign*.55,y+sign*.96],color=GOLD,lw=2);a.add_patch(Circle((x,y),.19,color=TEAL))
a.text(5,2.5,'Interior apolar',ha='center',bbox={'facecolor':'white','edgecolor':'none','pad':3});save(f,'bilayer')
f,a=diagram('building_blocks')
atom(a,2.4,2.65,'Cα',TEAL,.39)
for x,y,label in [(2.4,4.0,'H'),(.85,2.65,'H₃N⁺'),(4.0,2.65,'COO⁻'),(2.4,1.3,'R')]:
    a.plot([2.4,x],[2.65,y],color=INK,lw=2);box(a,x-.46,y-.28,.92,.56,label,fs=10)
a.text(2.4,.5,'Aminoácido (forma zwitteriónica)',ha='center',fontsize=10)
box(a,5.25,2.35,1.3,.8,'Fosfato');box(a,7,2.35,1.3,.8,'Pentosa');box(a,7,3.7,1.3,.8,'Base',GOLD);a.plot([6.55,7],[2.75,2.75],lw=2,color=INK);a.plot([7.65,7.65],[3.15,3.7],lw=2,color=INK)
a.text(7.1,.5,'Nucleótido (esquema no estructural)',ha='center',fontsize=10);save(f,'building_blocks')
f,a=plt.subplots(figsize=(7,3.6));s=np.linspace(0,16,300);a.plot(s,12*s/(2+s),lw=3,color=TEAL,label='Modelo Km=2 mM');a.plot(s,12*s/(4+s),lw=2,color=GOLD,ls='--',label='Competitivo ideal, Km aparente=4');a.axhline(12,lw=1,ls=':',color=INK);a.scatter([2],[6],color=INK,zorder=4);a.annotate('Km, Vmax/2',(2,6),xytext=(4,4.5),arrowprops={'arrowstyle':'->'});a.set(xlabel='[S] (mM)',ylabel='v (µM/min)',ylim=(0,13));a.legend(fontsize=9);a.grid(alpha=.18);save(f,'kinetics')
f,a=diagram('glycolysis',(9,3.6));box(a,.35,2,2,1,'Glucosa\n6 C');box(a,3.8,2,2.4,1,'2 × triosa\n3 C cada una');box(a,7.65,2,2,1,'2 × piruvato\n3 C cada uno');arrow(a,2.4,2.5,3.7,2.5);arrow(a,6.25,2.5,7.55,2.5);a.text(3.1,3.55,'−2 ATP',ha='center',color=RED,weight='bold');a.text(6.9,3.65,'+4 ATP\n+2 NADH',ha='center',color=TEAL,weight='bold');a.text(5,.7,'Balance neto: 2 ATP + 2 NADH; no libera CO₂',ha='center');save(f,'glycolysis')
f,a=diagram('respiration',(10,4.3));a.axhspan(2.0,3.0,color='#dce9e8');a.text(5,4.65,'Espacio intermembrana (+ H⁺)',ha='center');a.text(5,.3,'Matriz',ha='center');xs=[.8,2.4,4.7,6.9,8.5]
for x,l in zip(xs,['I','II','III','IV','ATP\nsintasa']):box(a,x,1.8,1.05,1.4,l,TEAL if l!='II' else GOLD,10)
for x in [1.3,5.2,7.4]:arrow(a,x,3.25,x,4.05,RED)
arrow(a,9.02,4.1,9.02,1.25,TEAL);a.text(9,.7,'ADP + Pi → ATP',ha='center',fontsize=9)
a.text(.95,1.15,'NADH',ha='center',fontsize=9);a.text(2.8,1.15,'Succinato',ha='center',fontsize=9);a.text(4,2.55,'Q',ha='center',weight='bold');a.text(6.3,2.55,'c',ha='center',weight='bold')
arrow(a,1.9,2.85,3.85,2.85);arrow(a,3.5,2.15,3.9,2.43);arrow(a,4.15,2.5,4.65,2.5);arrow(a,5.8,2.5,6.8,2.5);a.text(7.4,1.05,'O₂ → H₂O',ha='center',fontsize=9);save(f,'respiration')
