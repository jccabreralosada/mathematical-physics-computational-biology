"""Original plots from the shared synthetic omics experiment."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from labs.M10.discovery_omics import run, summary
import matplotlib.pyplot as plt

rows=summary(run())
r=[x for x in rows if x[:3]==("bulk",5,15)]
fig,ax=plt.subplots(figsize=(4.6,3.5),layout="constrained")
for i,x in enumerate(r):
    ax.errorbar(i-.1,x[5],yerr=1.96*x[6],fmt="o",color="#963b18",
                label="Sin estratificar" if i==0 else None)
    if x[7]:
        ax.errorbar(i+.1,x[8],yerr=1.96*x[9],fmt="s",color="#146a8a",
                    label="Dentro de lote" if i==0 else None)
ax.axhline(5,ls="--",color="#444444",label="Efecto verdadero")
ax.set(xticks=range(3),xticklabels=["Balanceado","Desbalanceado","Confundido"],
       ylabel="Diferencia media (conteos)",ylim=(0,23))
ax.legend(fontsize=8,loc="upper left");ax.grid(axis="y",alpha=.2)
fig.savefig("assets/m10/discovery_batch.png",dpi=160);plt.close(fig)
r=[x for x in rows if x[:3]==("cells",0,15)]
fig,ax=plt.subplots(figsize=(4.3,3.4),layout="constrained")
for col,color,label,marker,ls in [(5,"#146a8a","Tipo verdadero","o","-"),(8,"#963b18","Lote","s","--")]:
    ax.errorbar([float(x[3]) for x in r],[x[col] for x in r],
                yerr=[1.96*x[col+1] for x in r],marker=marker,ls=ls,capsize=3,
                color=color,label=label)
ax.set(xlabel="Peso del gen técnico",ylabel="Concordancia (fracción)",ylim=(.45,1.03))
ax.legend(fontsize=8);ax.grid(alpha=.2)
fig.savefig("assets/m11/discovery_clusters.png",dpi=160);plt.close(fig)
