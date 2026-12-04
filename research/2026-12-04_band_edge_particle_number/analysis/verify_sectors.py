"""Triangular 3x3 torus at beta*t=4, mu/t=-3; diagonalize sectors up to N=4."""
import csv
from functools import cache
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path

import numpy as np


@cache
def one_flavor(n):
    # Sorting sites by sublattice gives the complete tripartite graph K_(3,3,3).
    basis = [tuple(np.bincount(sites, minlength=9))
             for sites in combinations_with_replacement(range(9), n)]
    index = {state: i for i, state in enumerate(basis)}
    kinetic = np.eye(len(basis)) * (3 * n)
    for column, state in enumerate(basis):
        for i in np.flatnonzero(state):
            for j in range(9):
                if i // 3 == j // 3:
                    continue
                target = list(state)
                target[i] -= 1
                target[j] += 1
                kinetic[index[tuple(target)], column] = np.sqrt(state[i] * (state[j] + 1))
    energy, vectors = np.linalg.eigh(kinetic)
    step = (vectors * np.exp(-0.01 * energy)) @ vectors.T
    return np.array(basis), kinetic, step


def sector_trace(n, u):
    continuum = discrete = 0.0
    dimension = 0
    for nb in range(n // 2 + 1):
        nc = n - nb
        a, ka, sa = one_flavor(nb)
        b, kb, sb = one_flavor(nc)
        multiplicity = 1 if nb == nc else 2
        dimension += multiplicity * len(a) * len(b)
        potential = u * np.sum((a[:, None] - b[None, :]) ** 2, axis=2).ravel()
        h = np.kron(ka, np.eye(len(b))) + np.kron(np.eye(len(a)), kb)
        h.flat[::len(h) + 1] += potential
        continuum += multiplicity * np.exp(-4 * np.linalg.eigvalsh(h)).sum()
        half = np.exp(-0.005 * potential)
        step = half[:, None] * np.kron(sa, sb) * half[None, :]
        discrete += multiplicity * np.sum(np.linalg.eigvalsh(step) ** 400)
    assert dimension == comb(n + 17, 17)
    return continuum, discrete


def main():
    path = Path(__file__).resolve().parents[1] / "tables" / "sector_check.csv"
    with path.open("w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["U_over_t", "n", "Z_n_continuum", "Z_n_dt_0p01",
                         "N_through_n_continuum", "N_through_n_dt_0p01"])
        for u in (0.5, 1.0, 2.0):
            traces = np.array([sector_trace(n, u) for n in range(5)])
            assert np.allclose(traces[0], 1)
            assert np.allclose(traces[1], 2*np.exp(-4*u)*(2+6*np.exp(-12)+np.exp(-36)))
            means = np.cumsum(np.arange(5)[:, None] * traces, axis=0) / traces.cumsum(axis=0)
            for n in range(5):
                writer.writerow([u, n, *traces[n], *means[n]])


if __name__ == "__main__":
    main()
