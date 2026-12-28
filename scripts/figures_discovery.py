"""Original synthetic graph; Python + Matplotlib, from repo root."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from labs.M07.discovery import experiment, summarize
import matplotlib.pyplot as plt

for kind, xlabel, ylabel, target in [
    ("mutation","Probabilidad de sustitución","Fracción de diferencias","assets/m07/discovery_mutation.png"),
    ("coverage","Profundidad media (×)","Fracción de bases cubiertas","assets/m08/discovery_coverage.png"),
]:
    rows=[r for r in summarize(experiment()) if r[0]==kind]
    _,x,y,se,t=zip(*rows)
    fig,ax=plt.subplots(figsize=(4.2,3.5),layout="constrained")
    ax.plot(x,t,"--",color="#444444",label="Esperanza exacta")
    ax.errorbar(x,y,yerr=[1.96*a for a in se],fmt="o",color="#146a8a",
                capsize=3,label="Media ± 1,96 EE")
    ax.set(xlabel=xlabel,ylabel=ylabel,ylim=(-.05,1.05))
    ax.legend(loc="lower right",fontsize=8)
    ax.grid(alpha=.25)
    fig.savefig(target,dpi=150)
    plt.close(fig)
