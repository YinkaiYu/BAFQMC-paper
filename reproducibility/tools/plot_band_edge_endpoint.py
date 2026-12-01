"""Plot the sampled endpoint and the analytic bounds in band_edge_bounds.md."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parents[2]
folder = root / "reproducibility/data/number_conserving"
data = np.genfromtxt(folder / "band_edge_endpoint.csv", delimiter=",", names=True)
edge = data[data["delta_over_t"] == 0]
beta, p, eta = 4., 7/9, .75   # t=1 throughout
log_c = -12*np.log1p(-np.exp(-3*(1-eta)*beta))-2*np.log1p(-np.exp(-9*(1-eta)*beta))
def threshold(r):
    x = (log_c+6*np.log1p(r))/(eta*beta)
    return 4*(x+p)**2/(p*p*r)

def upper(u):
    lo, hi = 16., 16.
    while threshold(hi)>u:
        hi *= 2
    for _ in range(64):
        mid = (lo+hi)/2
        if threshold(mid)>u:
            lo = mid
        else:
            hi = mid
    return hi+1

def one_particle(u):
    z1 = 2*np.exp(-beta*u)*(2+6*np.exp(-3*beta)+np.exp(-9*beta))
    return z1/(1+z1)

def bogoliubov(u):
    return np.maximum(0,(np.sqrt(49+144/(beta*u))-11)/2)

u=np.geomspace(edge["U_over_t"].min(),edge["U_over_t"].max(),241)
cap=np.array([upper(v) for v in u])
low=np.maximum(one_particle(u),bogoliubov(u))
with (folder/"band_edge_bounds.csv").open("w",newline="") as f:
    out=csv.writer(f,lineterminator="\n")
    out.writerow(("U_over_t","upper_bound","lower_bound","N_at_most_one"))
    out.writerows(zip(u,cap,low,one_particle(u)))

fig,axes=plt.subplots(1,2,figsize=(10,4.5),layout="constrained")
fig.suptitle(r"Boson number at the band edge   $\mu=-3t$",fontsize=16)
for ax in axes:
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel(r"$U/t$")
    ax.set_xticks([1/64,1/16,.25,1,2],["1/64","1/16","1/4","1","2"])
    ax.grid(which="major",alpha=.2); ax.spines[["right","top"]].set_visible(False)
    ax.errorbar(edge["U_over_t"],edge["N"],yerr=edge["SE"],label=r"BAFQMC, $\delta=0$",
                fmt="o-",lw=1.3,ms=4.5,capsize=2,color="#194d73")
axes[0].set_title(r"$3\times3$ triangular lattice, $\beta t=4$",fontsize=11)
axes[0].plot(u,one_particle(u),ls="--",lw=1.5,color="#ba552c",label=r"Theory, $N=0,1$ sectors")
axes[0].set_ylabel(r"Total $\langle N\rangle$")
axes[1].set_title("Full range of rigorous bounds",fontsize=11)
axes[1].plot(u,cap,color="#963f40",label="Rigorous upper bound")
axes[1].plot(u,low,color="#548474",ls="--",label="Rigorous lower bound")
for ax in axes: ax.legend(frameon=False,fontsize=9)
dest=root/"pdf"
dest.mkdir(exist_ok=True)
for ext in ("png","pdf"):
    fig.savefig(dest/f"band_edge_endpoint_theory.{ext}",dpi=180)
