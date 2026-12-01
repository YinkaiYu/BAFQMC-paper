"""Plot the parameter cuts from scan_band_edge_scaling.py."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parents[2]
data = np.genfromtxt(root/"reproducibility/data/number_conserving/band_edge_scaling.csv",
                     delimiter=",", names=True)
fig, axes = plt.subplots(1,3,figsize=(12,4.1),layout="constrained")
fig.suptitle(r"Boson number at the triangular-lattice band edge  $\mu=-3t$", fontsize=15)
colors = ["#00746e","#1f4f88","#ae572d"]
markers = ["o","s","^"]


def plot_cut(ax, mask, quantity, label, i):
    rows=data[mask]
    error=rows["SE" if quantity=="N" else "rho_SE"]
    ax.errorbar(rows["U_over_t"],rows[quantity],yerr=error,fmt=markers[i]+"-",ms=4.5,
                lw=1.2,mfc="white",capsize=2,color=colors[i],label=label,zorder=4-i)


for i,beta in enumerate([2,4,8]):
    plot_cut(axes[0],(data["L"]==3)&(data["beta_t"]==beta),"rho",fr"$\beta t={beta}$",i)
for i,side in enumerate([3,6,9]):
    subset=(data["L"]==side)&(data["beta_t"]==4)
    for ax,quantity in zip(axes[1:],["rho","N"]):
        plot_cut(ax,subset,quantity,f"{side}×{side}",i)
for ax,title,y in zip(axes,["Temperature dependence  ·  3×3",
                             r"Size dependence  ·  $\beta t=4$",r"Total occupation  ·  $\beta t=4$"],
                      [r"Density $\langle N\rangle/L^2$",r"Density $\langle N\rangle/L^2$",r"Total $\langle N\rangle$"]):
    ax.set(xscale="log",yscale="log",xlabel=r"$U/t$",ylabel=y,title=title)
    ax.set_xticks([1/64,1/16,1/4,1],["1/64","1/16","1/4","1"])
    ax.grid(which="major",alpha=.2)
    ax.spines[["right","top"]].set_visible(False)
    ax.legend(frameon=False,fontsize=9)
dest=root/"pdf"
dest.mkdir(exist_ok=True)
for ext in ("pdf","png"):
    fig.savefig(dest/f"band_edge_scaling.{ext}",dpi=180)
