"""3x3 triangular lattice, beta*t=4, Delta=0. Run from the repository root.

OPENBLAS_NUM_THREADS=1 python3 reproducibility/tools/scan_band_edge.py
Writes the scan table next to this script's data under reproducibility/data/.
Rows at different chemical potentials share fields; different U use independent seeds.
"""
import argparse
import csv
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

BETA = 4.
SLICES = 400
BLOCKS = 768
BATCH = 96
OFFSETS = np.array([.03, .003, .0003, .00003, .000003, .0000003])
COUPLINGS = [1/64, 1/32, 1/16, 1/8, 1/4, .5, .75, 1., 1.5, 2.]
TABLE = Path(__file__).resolve().parents[1] / "data/number_conserving/band_edge_scan.csv"
I = np.eye(9)


def kinetic(slices):
    # On the 3x3 torus, sorting sites by their three sublattices makes the
    # graph K_(3,3,3). The low-energy projector is uniform on each sublattice,
    # with the uniform-on-all-sites mode removed.
    uniform = np.ones((9, 9)) / 9
    bottom = np.kron(np.eye(3), np.ones((3, 3)) / 3) - uniform
    q = np.exp(-3 * BETA / slices)
    return (q * I + (1 - q) * bottom + (q**3 - q) * uniform).astype(complex)


def measure(matrix, coupling, z):
    a = I - z * matrix
    w = abs(np.linalg.det(a))**-2
    number = 2 * (np.linalg.inv(a).trace(axis1=-2, axis2=-1).real - 9)
    # Exact zero-mean control variate: the Gaussian mean of each HS phase
    # is exp(-U*dt). Subtract the known leading one-particle fluctuation.
    mean_trace = np.exp(-BETA * coupling) * (2 + 6*np.exp(-3*BETA) + np.exp(-9*BETA))
    control = 2*z*(matrix.trace(axis1=-2, axis2=-1).real - mean_trace)
    return (w-control).mean(), (w*number-control).mean(), w.sum(), (w*w).sum()


def run(item):
    index, u = item
    seed = 20261201 + index
    rng = np.random.default_rng(seed)
    fine_k, coarse_k = kinetic(SLICES), kinetic(SLICES//2)
    records = np.empty((BLOCKS, 2, len(OFFSETS), 4))
    for b in range(BLOCKS):
        fine = np.broadcast_to(I,(BATCH,9,9)).astype(complex).copy()
        coarse = fine.copy()
        for _ in range(SLICES//2):
            phases = np.exp(1j*np.sqrt(2*BETA*u/SLICES)*rng.normal(size=(2,BATCH,9,1)))
            fine = fine_k @ (phases[1] * (fine_k @ (phases[0] * fine)))
            coarse = coarse_k @ (phases[1] * phases[0] * coarse)
        for j, delta in enumerate(OFFSETS):
            z = np.exp(-BETA * delta)
            for level, matrix in enumerate((fine,coarse)):
                records[b,level,j] = measure(matrix,u,z)
    means = records.mean(axis=0)
    n = means[:,:,1] / means[:,:,0]
    influence = (records[:,:,:,1] - n*records[:,:,:,0]) / means[:,:,0]
    def se(values):
        return values.std(axis=0,ddof=1)/np.sqrt(BLOCKS)
    rows = []
    for j,delta in enumerate(OFFSETS):
        rows.append(dict(U_over_t=u,delta_over_t=delta,mu_over_t=-3-delta,
            N=n[0,j],SE=se(influence[:,0,j]),N_dt_0p02=n[1,j],
            fine_minus_coarse=n[0,j]-n[1,j],SE_fine_minus_coarse=se(influence[:,0,j]-influence[:,1,j]),
            N_minus_closest=n[0,j]-n[0,-1],SE_minus_closest=se(influence[:,0,j]-influence[:,0,-1]),
            weight_ESS_fraction=means[0,j,2]**2/(BATCH*means[0,j,3]),
            samples=BATCH*BLOCKS,seed=seed))
    print(f"U={u:g}  closest N={n[0,-1]:.7g}",flush=True)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--endpoint", action="store_true",
                        help="Compare the exact band edge with the closest interior point.")
    if parser.parse_args().endpoint:
        OFFSETS = np.array([0., OFFSETS[-1]])
        TABLE = TABLE.with_name("band_edge_endpoint.csv")
    for d in OFFSETS[OFFSETS > 0]:
        z=np.exp(-BETA*d)
        free=4/np.expm1(BETA*d)+12/np.expm1(BETA*(3+d))+2/np.expm1(BETA*(9+d))
        a,b,*_=measure(np.linalg.matrix_power(kinetic(SLICES),SLICES)[None,:,:],0.,z)
        assert np.isclose(b/a,free,rtol=3e-7)
    with ProcessPoolExecutor(max_workers=min(len(COUPLINGS),os.cpu_count() or 1)) as pool:
        groups=list(pool.map(run,enumerate(COUPLINGS)))
    with TABLE.open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=groups[0][0],lineterminator="\n")
        writer.writeheader()
        for rows in groups:
            writer.writerows(rows)
