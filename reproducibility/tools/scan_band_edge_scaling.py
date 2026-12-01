"""Finite-size and temperature cuts at the triangular-lattice band edge.

From the repository root in Linux/WSL:
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 reproducibility/tools/scan_band_edge_scaling.py
"""
from concurrent.futures import ProcessPoolExecutor
import csv
import os
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/number_conserving"
US = (1/64, 1/32, 1/16, 1/8, 1/4, 1/2, 1.)
DT = .01
DELTA = 3e-7
BATCH = 16
# Total paths per (size, beta, U). The 3x3 beta=4 cut is already archived.
CUTS = ((9,4,1536), (6,4,6144), (3,8,24576), (3,2,24576))


def lattice(side):
    assert side % 3 == 0
    xy = np.indices((side,side)).reshape(2,-1).T
    h = 3*np.eye(side**2)
    for step in ((0,1),(1,0),(1,-1)):
        neighbors = (xy+step) % side
        j = side*neighbors[:,0]+neighbors[:,1]
        h[np.arange(side**2),j] += 1
        h[j,np.arange(side**2)] += 1
    energies, basis = np.linalg.eigh(h)
    k = 2*np.pi*xy/side
    exact = 3+2*(np.cos(k[:,0])+np.cos(k[:,1])+np.cos(k[:,0]-k[:,1]))
    np.testing.assert_allclose(energies,np.sort(exact),atol=1e-13)
    assert sum(abs(energies)<1e-12)==2
    return energies,basis


def measure(m,z,mean_trace):
    a = np.eye(m.shape[-1])-z*m
    w = np.abs(np.linalg.det(a))**-2
    n = 2*(np.linalg.inv(a).trace(axis1=1,axis2=2).real-m.shape[-1])
    # Each HS phase averages to exp(-U*dt), so the following control has zero mean.
    ctrl = 2*z*(m.trace(axis1=1,axis2=2).real-mean_trace)
    return [(w-ctrl).mean(),(w*n-ctrl).mean(),w.mean(),(w*w).mean()]


def run(job):
    side,beta,samples,u=job
    seed=20261202+100000*side+100*beta+US.index(u)
    energies,basis=lattice(side)
    make_k=lambda dt: ((basis*np.exp(-dt*energies))@basis.T).astype(complex)
    k,k2=make_k(DT),make_k(2*DT)
    tr0=np.exp(-beta*u)*np.exp(-beta*energies).sum()
    rng=np.random.default_rng(seed)
    volume=side**2
    blocks=samples//BATCH
    records=np.empty((blocks,3,4))
    for block in range(blocks):
        m=np.broadcast_to(np.eye(volume),(BATCH,volume,volume)).astype(complex).copy()
        c=m.copy()
        for _ in range(round(beta/(2*DT))):
            p=np.exp(1j*np.sqrt(2*u*DT)*rng.normal(size=(2,BATCH,volume,1)))
            m=k@(p[1]*(k@(p[0]*m)))
            c=k2@(p[1]*p[0]*c)
        records[block]=[measure(m,1,tr0),measure(c,1,tr0),measure(m,np.exp(-beta*DELTA),tr0)]
    avg=records.mean(axis=0)
    n=avg[:,1]/avg[:,0]
    influences=(records[:,:,1]-n*records[:,:,0])/avg[:,0]
    def se(x): return np.std(x,ddof=1)/np.sqrt(blocks)
    err=se(influences[:,0])
    result=dict(L=side,beta_t=beta,U_over_t=u,N=n[0],SE=err,rho=n[0]/volume,
                rho_SE=err/volume,fine_minus_coarse=n[0]-n[1],
                SE_fine_minus_coarse=se(influences[:,0]-influences[:,1]),
                edge_minus_interior=n[0]-n[2],SE_edge_minus_interior=se(influences[:,0]-influences[:,2]),
                weight_ESS_fraction=avg[0,2]**2/avg[0,3],dt_t=DT,delta_interior=DELTA,
                samples=samples,seed=seed)
    print(f"L={side}, beta={beta}, U={u}: N={n[0]:.6g} +/- {err:.2g}",flush=True)
    return result


def baseline():
    with (DATA/"band_edge_endpoint.csv").open() as f:
        for row in csv.DictReader(f):
            v={k:float(x) for k,x in row.items()}
            if v["delta_over_t"]==0 and v["U_over_t"] in US:
                yield dict(L=3,beta_t=4,U_over_t=v["U_over_t"],N=v["N"],SE=v["SE"],
                           rho=v["N"]/9,rho_SE=v["SE"]/9,fine_minus_coarse=v["fine_minus_coarse"],
                           SE_fine_minus_coarse=v["SE_fine_minus_coarse"],
                           edge_minus_interior=v["N_minus_closest"],SE_edge_minus_interior=v["SE_minus_closest"],
                           weight_ESS_fraction=v["weight_ESS_fraction"],dt_t=DT,delta_interior=DELTA,
                           samples=int(v["samples"]),seed=int(v["seed"]))


if __name__=="__main__":
    jobs=[(*cut,u) for cut in CUTS for u in US]
    with ProcessPoolExecutor(max_workers=min(10,os.cpu_count() or 1)) as pool:
        rows=list(pool.map(run,jobs))
    rows.extend(baseline())
    rows.sort(key=lambda row:(row["L"],row["beta_t"],row["U_over_t"]))
    with (DATA/"band_edge_scaling.csv").open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
