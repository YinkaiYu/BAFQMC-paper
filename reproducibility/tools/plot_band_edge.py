"""Plot the CSV produced by scan_band_edge.py."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parents[2]
data = np.genfromtxt(root/"reproducibility/data/number_conserving/band_edge_scan.csv",
                     delimiter=",",names=True)
fig, (main,detail) = plt.subplots(1,2,figsize=(10.2,4.3),gridspec_kw={"width_ratios":[1.3,1]})
fig.subplots_adjust(left=.09,right=.98,bottom=.19,top=.81,wspace=.27)
fig.suptitle("Boson number near the band minimum",x=.09,ha="left",fontsize=17,fontweight="bold")
fig.text(.09,.87,r"$3\times3$ triangular lattice     $\beta t=4$     $\Delta=0$     $\delta=(-3t-\mu)/t$",fontsize=10)
for ax in (main,detail):
    ax.spines[["right","top"]].set_visible(False)
    ax.grid(which="major",alpha=.19)
for delta,color,marker in [(3e-7,"#174e75","o"),(.003,"#bb552a","^"),(.03,"#54988b","s")]:
    d=data[data["delta_over_t"]==delta]
    main.errorbar(d["U_over_t"],d["N"],yerr=d["SE"],color=color,marker=marker,
                  ms=5,mfc="white",lw=1.4,capsize=2,label=(r"$\delta=3\times10^{-7}$" if delta==3e-7 else fr"$\delta={delta:g}$"))
main.set(xscale="log",yscale="log",xlabel="$U/t$",ylabel=r"Total boson number $\langle N\rangle$")
main.set_xticks([1/64,1/16,.25,1,2],["1/64","1/16","1/4","1","2"])
main.legend(frameon=False,fontsize=9)
for u,color,marker in [(1/64,"#174e75","o"),(.125,"#97547c","s"),(1.,"#b77b20","^")]:
    d=data[data["U_over_t"]==u]
    closest=d["N"][-1]
    detail.plot(d["delta_over_t"][:-1],-100*d["N_minus_closest"][:-1]/closest,
                color=color,marker=marker,ms=4.5,lw=1.4,label=fr"$U/t={u:g}$")
detail.set(xscale="log",yscale="log",xlabel=r"Distance below band minimum $\delta$",
           ylabel="Decrease from closest point (%)")
detail.legend(frameon=False,fontsize=9)
fig.text(.09,.035,"Left: independent Gaussian HS sampling; bars show one standard error.   Right: reference at δ = 3 × 10⁻⁷.",fontsize=8,color="#374151")
dest=root/"pdf"
dest.mkdir(exist_ok=True)
for ext in ("png","pdf"):
    fig.savefig(dest/f"band_edge_boson_number.{ext}",dpi=180,bbox_inches="tight")
