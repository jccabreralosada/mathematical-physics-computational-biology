"""Original M06 figures; matplotlib and numpy; all values synthetic."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
OUT=Path(__file__).resolve().parents[1]/"assets/m06"
OUT.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({"font.size":12,"axes.spines.top":False,"axes.spines.right":False})
teal="#176d78"; navy="#254d77"; gold="#b47c23"
def save(fig,n):
    fig.savefig(OUT/f"u{n:02}.png",dpi=135,bbox_inches="tight",facecolor="white")
    plt.close(fig)
def boxes(ax, items, xs, y=.5, ws=.22):
    for i,(x,label) in enumerate(zip(xs,items)):
        ax.add_patch(FancyBboxPatch((x-ws/2,y-.13),ws,.26,boxstyle="round,pad=.02",fc="#eef5f5",ec=teal,lw=1.8))
        ax.text(x,y,label,ha="center",va="center",fontsize=12)
        if i<len(items)-1:
            ax.annotate("",xy=(xs[i+1]-ws/2-.023,y),xytext=(x+ws/2+.023,y),arrowprops={"arrowstyle":"->","lw":1.8,"color":navy})
    ax.set(xlim=(0,1),ylim=(0,1));ax.axis("off")
fig,ax=plt.subplots(figsize=(4.2,5))
labels=["Código y versión","Entorno y dependencias","Kernel y ejecución","Resultado y pruebas"]
ys=[.86,.65,.44,.23]
for i,(label,y) in enumerate(zip(labels,ys)):
    ax.add_patch(FancyBboxPatch((.12,y-.062),.76,.124,boxstyle="round,pad=.015",fc="#eef5f5",ec=teal,lw=1.8))
    ax.text(.5,y,label,ha="center",va="center",fontsize=13)
    if i<len(labels)-1:
        ax.annotate("",xy=(.5,ys[i+1]+.082),xytext=(.5,y-.082),arrowprops={"arrowstyle":"->","lw":1.8,"color":navy})
ax.text(.5,.055,"Reiniciar y ejecutar todo\npara detectar estado oculto",ha="center",va="center",fontsize=12)
ax.set(xlim=(0,1),ylim=(0,1));ax.axis("off");save(fig,1)
fig,axs=plt.subplots(2,1,figsize=(4.5,5.1))
for ax,title,data,col in [(axs[0],"Mediciones (3 filas)",[["S1",2],["S1",3],["S2",5]],["Muestra","Señal"]),(axs[1],"Unión izquierda (3 filas)",[["S1",2,"B1"],["S1",3,"B1"],["S2",5,"B2"]],["Muestra","Señal","Lote"])]:
    ax.axis("off");ax.set_title(title,pad=5)
    tab=ax.table(cellText=data,colLabels=col,loc="center",cellLoc="center")
    tab.auto_set_font_size(False);tab.set_fontsize(13);tab.scale(1,1.7)
    for (r,c),cell in tab.get_celld().items():
        cell.set_edgecolor("#a5b6b8");cell.set_facecolor("#e6f2f3" if r==0 else "white")
fig.text(.5,.045,"Metadatos únicos: S1 → B1, S2 → B2.\nNo se multiplican las mediciones.",ha="center",fontsize=12)
fig.subplots_adjust(hspace=.12,bottom=.12,top=.93);save(fig,2)
fig,ax=plt.subplots(figsize=(8,3.7))
density=np.logspace(-4,0,100); n,p=10000,20000
ax.loglog(density, np.full_like(density,8*n*p/1e6),label="Densa float64",lw=2,color=navy)
ax.loglog(density,(12*n*p*density+4*(n+1))/1e6,label="CSR (estimación)",lw=2,color=teal)
ax.scatter([.005],[(12*n*p*.005+4*(n+1))/1e6],color=gold,zorder=5)
ax.set(xlabel="Fracción de entradas almacenadas",ylabel="Memoria estimada (MB)",title="10 000 × 20 000: costo según dispersión")
ax.grid(alpha=.2,which="both");ax.legend();fig.tight_layout();save(fig,3)
fig,axs=plt.subplots(1,2,figsize=(8.4,3.6))
values=np.array([[10,30],[20,60]])
for ax,data,title,ylab in [(axs[0],values,"Conteos originales","Conteos"),(axs[1],values/values.sum(1,keepdims=True),"Proporciones","Fracción")]:
    x=np.arange(2)
    ax.bar(x,data[:,0],label="Rasgo G1",color=teal)
    ax.bar(x,data[:,1],bottom=data[:,0],label="Rasgo G2",color=gold,hatch="//")
    ax.set(xticks=x,xticklabels=["S1","S2"],title=title,ylabel=ylab)
axs[0].legend(loc="upper left");fig.tight_layout();save(fig,4)
fig,axs=plt.subplots(2,1,figsize=(4.2,6.4))
X=np.array([[1,2,0],[4,0,5]])
for ax,data,rows,cols,title in [(axs[0],X,["S1","S2"],["G1","G2","G3"],"AnnData: obs × var"),(axs[1],X.T,["G1","G2","G3"],["S1","S2"],"SummarizedExperiment:\nrasgos × muestras")]:
    ax.imshow(data,cmap="Blues",vmin=0,vmax=7)
    ax.set(xticks=np.arange(len(cols)),xticklabels=cols,yticks=np.arange(len(rows)),yticklabels=rows,title=title)
    ax.title.set_fontsize(12)
    for i,j in np.ndindex(data.shape):ax.text(j,i,str(data[i,j]),ha="center",va="center",fontsize=14,color="white" if data[i,j]>=5 else "black")
fig.tight_layout(pad=1.2);save(fig,5)
def vertical_flow(items,title,footer,n):
    fig,ax=plt.subplots(figsize=(4.2,5.4))
    ys=[.79,.60,.41,.22]
    for i,(label,y) in enumerate(zip(items,ys)):
        ax.add_patch(FancyBboxPatch((.12,y-.06),.76,.12,boxstyle="round,pad=.015",fc="#eef5f5",ec=teal,lw=1.8))
        ax.text(.5,y,label,ha="center",va="center",fontsize=12)
        if i<len(items)-1:
            ax.annotate("",xy=(.5,ys[i+1]+.08),xytext=(.5,y-.08),arrowprops={"arrowstyle":"->","lw":1.8,"color":navy})
    ax.text(.5,.96,title,ha="center",va="top",weight="bold",fontsize=12)
    ax.text(.5,.045,footer,ha="center",va="center",fontsize=11)
    ax.set(xlim=(0,1),ylim=(0,1));ax.axis("off");save(fig,n)
vertical_flow(["Validar donantes","Separar train / test","Ajustar sólo train","Evaluar test fijo"],
              "Pipeline sin fuga","Imputación, escalado y modelo:\nla prueba no modifica parámetros.",6)
# Lesson-specific additional figures.
fig,ax=plt.subplots(figsize=(7,3))
ax.imshow(np.array([[2,4,6],[1,3,5]]),cmap="Blues",vmin=0,vmax=8)
ax.set(xticks=[0,1,2],xticklabels=["R: 1 / Py: 0","R: 2 / Py: 1","R: 3 / Py: 2"],yticks=[0,1],yticklabels=["S1","S2"],title="Matriz: muestra en fila, rasgo en columna")
for i,j in np.ndindex((2,3)):ax.text(j,i,[[2,4,6],[1,3,5]][i][j],ha="center",va="center",color="white" if [[2,4,6],[1,3,5]][i][j]>=5 else "black")
fig.tight_layout();save(fig,7)
fig,axs=plt.subplots(2,1,figsize=(4.5,5.4))
for ax,title,data,col in [(axs[0],"Formato largo",[["S1","G1",10],["S1","G2",20],["S2","G1",30],["S2","G2",40]],["Muestra","Rasgo","Señal"]),(axs[1],"Formato ancho",[["S1",10,20],["S2",30,40]],["Muestra","G1","G2"])]:
    ax.axis("off");ax.set_title(title,pad=5)
    tab=ax.table(cellText=data,colLabels=col,loc="center",cellLoc="center")
    tab.auto_set_font_size(False);tab.set_fontsize(13);tab.scale(1,1.6)
    for (r,c),cell in tab.get_celld().items():cell.set_edgecolor("#a5b6b8");cell.set_facecolor("#e6f2f3" if r==0 else "white")
fig.text(.5,.04,"La pareja muestra–rasgo debe ser única.\nConservar máscara si hay ausencias implícitas.",ha="center",fontsize=12)
fig.subplots_adjust(hspace=.12,bottom=.12,top=.93);save(fig,8)
fig,ax=plt.subplots(figsize=(7,3.7))
t=np.linspace(0,1,200);ax.plot(t,t*t,color=navy,label="f(t) = t²",lw=2)
ax.plot([0,1],[0,1],color=gold,ls="--",label="Un trapecio")
ax.plot([0,.5,1],[0,.25,1],color=teal,marker="o",label="Dos trapecios")
ax.fill_between([0,.5,1],[0,.25,1],alpha=.12,color=teal)
ax.set(xlabel="t",ylabel="f(t)",title="Refinar la cuadratura reduce error en este ejemplo");ax.legend();fig.tight_layout();save(fig,9)
fig,ax=plt.subplots(figsize=(7,3.7))
ax.bar([0,2],[.125,.25],width=[2,3],align="edge",color=[teal,gold],edgecolor="black")
ax.text(1,.06,"Área 0,25",ha="center",color="white",weight="bold")
ax.text(3.5,.12,"Área 0,75",ha="center",weight="bold")
ax.set(xticks=[0,2,5],xlabel="Valor",ylabel="Densidad",title="Histograma con intervalos de diferente anchura",ylim=(0,.29))
fig.tight_layout();save(fig,10)
fig,ax=plt.subplots(figsize=(4.5,3.6));ax.axis("off")
ax.text(.5,.90,"Secuencia 5′ → 3′",ha="center",color=navy,weight="bold")
ax.text(.5,.38,"Complementaria 3′ → 5′",ha="center",color=teal,weight="bold")
for j,(a,b) in enumerate(zip("ACGTAC","TGCATG")):
    x=.16+j*.136
    ax.text(x,.73,a,ha="center",fontsize=15);ax.text(x,.52,b,ha="center",fontsize=15)
    ax.plot([x,x],[.58,.68],color="#829ba2",ls=":")
ax.text(.5,.16,"Reverso complementario 5′ → 3′",ha="center",fontsize=12)
ax.text(.5,.05,"GTACGT",ha="center",fontsize=15,weight="bold")
ax.set(xlim=(0,1),ylim=(0,1));save(fig,11)
vertical_flow(["Entradas + hash","Código + versión","Pruebas + salida","Quarto: informe"],
              "Dependencias del informe","Regenerar entradas identificadas;\nno editar resultados manualmente.",12)
