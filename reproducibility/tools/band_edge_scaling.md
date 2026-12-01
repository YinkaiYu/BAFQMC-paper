# Triangular-lattice endpoint versus temperature and size

This scan measures the total occupation of both flavors at μ/t = −3 and the
per-site density N/L² on periodic triangular lattices. The hopping is positive,
Δ = 0, and the interaction is U times the squared on-site flavor imbalance.
The two cuts are L = 3 at βt = 2, 4, 8, and βt = 4 at L = 3, 6, 9.
All lengths are multiples of three so that both band minima are present.
The axes share the archived L = 3, βt = 4 data from band_edge_endpoint.csv.

From the repository root on Linux/WSL, run:

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 reproducibility/tools/scan_band_edge_scaling.py
python3 reproducibility/tools/plot_band_edge_scaling.py
~~~

The calculation propagates the full one-particle matrix, samples independent
Gaussian Hubbard–Stratonovich fields, and reweights by the two-flavor
determinant weight. The control variate and number estimator follow
scan_band_edge.py. Each row includes the sample count and seed. The reported
statistical error is based on independent blocks and includes covariance of
the numerator and denominator of the reweighted average.

The main estimates use Δτ t = 0.01. Each row also gives the paired differences
to Δτ t = 0.02 and to μ/t = −3.0000003, with standard errors. Finite-sample,
finite-step measurements at μ/t = −3 are checked against the interior point
because the zero-field configuration is singular at the endpoint.
The CSV is saved under reproducibility/data/number_conserving/ and the PNG/PDF
figure under pdf/.
