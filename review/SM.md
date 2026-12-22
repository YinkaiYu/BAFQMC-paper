# Supplemental Material: Sign-problem-free Bosonic Auxiliary Field Quantum Monte Carlo

*Synchronized KaTeX review mirror of [`SM.tex`](../SM.tex) with diff highlights against `main` (`2415e76`). Highlight any sentence or formula to leave inline comments; canonical edits are applied to `SM.tex`, compiled to `pdf/main.pdf`, `pdf/main-diff-round.pdf`, and `pdf/main-diff-main.pdf`, and refreshed via `scripts/sync-review.py` (see [`review/README.md`](README.md)).*

**Authors:** Yin-Kai Yu, Zhong-Chao Wei, and Zi-Xiang Li

**Diff highlight baseline:** `main` (`2415e76`) — 35 modified $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$, 153 new $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$, 204 unchanged blocks.
- **Plain text**: unchanged relative to `main`.
- **Amber alert box** ($\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$): modified relative to `main`.
- **Green alert box** ($\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$): newly added or substantially rewritten relative to `main`.
- **Blue alert box** ($\colorbox{#DBEAFE}{\textcolor{#1E40AF}{\textsf{\small UPDATED}}}$): contiguous section containing both modified and new blocks.

---

## Review Map

- I. Hubbard-Stratonovich transformation $\colorbox{#DBEAFE}{\textcolor{#1E40AF}{\textsf{\small UPDATED}}}$
- II. Number-conserving Gaussian formalism
  - II.A. Trace formula $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$
  - II.B. Equal-time Green function
  - II.C. Local updates and Metropolis ratio $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$
  - II.D. Numerical stabilization
- III. Nambu Gaussian formalism
  - III.A. Nambu algebra
  - III.B. Trace formula $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$
  - III.C. Equal-time Nambu Green function
  - III.D. Local updates and Metropolis ratio $\colorbox{#DBEAFE}{\textcolor{#1E40AF}{\textsf{\small UPDATED}}}$
  - III.E. Numerical stabilization
- IV. Proof of the trace-convergence criterion $\colorbox{#DBEAFE}{\textcolor{#1E40AF}{\textsf{\small UPDATED}}}$
  - IV.A. Sufficiency and zero-field necessity $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$
  - IV.B. Single-channel Hermiticity eliminates mixed quadratic operators $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$
  - IV.C. Divergence of any non-scalar Hermitian channel $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$
- V. Proof of the sign-problem-free criterion $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$
  - V.A. Number-conserving case $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$
  - V.B. General paired (Nambu) case $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$
  - V.C. Necessity of TRS, comparison with fermionic AFQMC, and special cases $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$
- VI. Unified contraction-semigroup formulation $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$
  - VI.A. Physical metric and contraction semigroup $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$
  - VI.B. Strict contraction implies trace convergence $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$
  - VI.C. Unified sufficient condition for trace convergence and positivity $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$
- VII. Benchmark models and numerical details $\colorbox{#DBEAFE}{\textcolor{#1E40AF}{\textsf{\small UPDATED}}}$
- VIII. More sign-problem-free models as examples and applications $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$
  - VIII.A. Opposite-flux Hofstadter–Bose–Hubbard model $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$
  - VIII.B. Pairing-induced chiral bands $\colorbox{#DBEAFE}{\textcolor{#1E40AF}{\textsf{\small UPDATED}}}$
  - VIII.C. Flavor-singlet odd-parity pairing on the triangular lattice $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$

---

## I. Hubbard-Stratonovich transformation

The HS transformation expresses the interacting Boltzmann factor as an integral over quadratic bosonic propagators coupled to auxiliary fields. Consider

> [!WARNING]
> $$
> \hat H=\hat H_0+\hat H_{\mathrm{int}},\qquad
>     \hat H_{\mathrm{int}}=\sum_\gamma g_\gamma\hat O_\gamma^2, \tag{S1}
> $$

where $\hat H_0$ is quadratic and the Hermitian one-body operator $\hat O_\gamma$ specifies interaction channel $\gamma$. Divide the imaginary-time interval into $L_\tau$ slices of width $\Delta\tau=\beta/L_\tau$, indexed by $\ell$. A first-order Trotter-Suzuki decomposition gives

> [!NOTE]
> $$
> Z=\operatorname{Tr}\,\mathrm{e}^{-\beta\hat H}
>     =\operatorname{Tr}\left[\prod_{\ell=1}^{L_\tau}\mathrm{e}^{-\Delta\tau\hat H_0}
>     \prod_\gamma\mathrm{e}^{-\Delta\tau g_\gamma\hat O_\gamma^2}\right]+O(\Delta\tau). \tag{S2}
> $$
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ Each interaction factor can now be decoupled exactly. For an attractive channel, $g_\gamma<0$, the Gaussian identity gives
>
> $$
> \mathrm{e}^{-\Delta\tau g_\gamma\hat O_\gamma^2}
>     =
>     \int\frac{\mathrm{d}\phi_{\gamma\ell}}{\sqrt{2\pi}}\,
>     \mathrm{e}^{-\phi_{\gamma\ell}^{2}/2
>     +\sqrt{-2\Delta\tau g_\gamma}\,\phi_{\gamma\ell}\hat O_\gamma}. \tag{S3}
> $$
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ For a repulsive channel, $g_\gamma>0$, a real Gaussian field instead couples to $\hat O_\gamma$ with an imaginary coefficient,
>
> $$
> \mathrm{e}^{-\Delta\tau g_\gamma\hat O_\gamma^2}
>     =
>     \int\frac{\mathrm{d}\phi_{\gamma\ell}}{\sqrt{2\pi}}\,
>     \mathrm{e}^{-\phi_{\gamma\ell}^{2}/2
>     +\mathrm{i}\sqrt{2\Delta\tau g_\gamma}\,\phi_{\gamma\ell}\hat O_\gamma}. \tag{S4}
> $$
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ In both channels, the interaction is replaced by a one-body coupling to the real field $\phi_{\gamma\ell}$. At fixed fields, the decoupled interaction factors and $\mathrm{e}^{-\Delta\tau\hat H_0}$ form the quadratic evolution whose bosonic trace is $W(\phi)$. Integrating this weight over all fields with the product Gaussian measure $P_{\mathrm{HS}}(\phi)$ gives the partition function in Eq. (3). Here $\phi$ denotes the complete auxiliary-field configuration. In Sec. IV, we prove that for such single-channel Hermitian HS decompositions, a thermally stable $\hat H_0$ together with repulsive channels ($g_\gamma\ge0$, yielding anti-Hermitian auxiliary-field couplings) is both necessary and sufficient for absolute trace convergence across all real field configurations.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ For the two-flavor model in Eq. (7), the repulsive relative-density interaction $U(\hat n_{b,i}-\hat n_{c,i})^2$, with $U\ge0$, is decoupled using a real field $\varphi_{i\ell}$. Equation (S4) gives
>
> $$
> \mathrm{e}^{-\Delta\tau U(\hat n_{b,i}-\hat n_{c,i})^2}
>     =
>     \int \frac{\mathrm{d}\varphi_{i\ell}}{\sqrt{2\pi}}\,
>     \mathrm{e}^{-\varphi_{i\ell}^2/2+\mathrm{i}\alpha_1\varphi_{i\ell}(\hat n_{b,i}-\hat n_{c,i})},
>     \qquad
>     \alpha_1=\sqrt{2\Delta\tau U}. \tag{S5}
> $$

At fixed fields, the onsite potentials are

> [!WARNING]
> $$
> v_{b,i\ell}=\mathrm{i}\alpha_1\varphi_{i\ell},\qquad
>     v_{c,i\ell}=-\mathrm{i}\alpha_1\varphi_{i\ell}. \tag{S6}
> $$
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ These coefficients enter the dimensionless onsite generator $\sum_i(v_{b,i\ell}\hat n_{b,i}+v_{c,i\ell}\hat n_{c,i})$. The relative-density field gives opposite imaginary shifts, ensuring $v_{c,i\ell}=\overline{v_{b,i\ell}}$. For grand-canonical sampling with $\hat H-\mu\hat N$, the chemical potential adds $+\Delta\tau\mu\sum_i(\hat n_{b,i}+\hat n_{c,i})$ to the generator.

---

## II. Number-conserving Gaussian formalism

For a fixed auxiliary-field configuration, the HS transformation reduces the interacting problem to bosons propagating in an external field. When this propagation conserves particle number, the sum over all boson occupations and the equal-time correlations can both be evaluated from an $N\times N$ single-particle matrix. These two quantities determine the configuration weight, the observable estimators, and the acceptance of local field updates.

### II.A. Trace formula

Let $\hat{\boldsymbol{a}}=(\hat a_1,\ldots,\hat a_N)^\mathsf{T}$ collect the annihilation operators of the $N$ bosonic modes. At fixed auxiliary fields, the many-body propagator and its single-particle matrix are

$$
\hat U=\prod_{\ell=1}^{L}\exp[\hat{\boldsymbol{a}}^+B_\ell(\phi_\ell)\hat{\boldsymbol{a}}],
    \qquad
    \mathcal{B}=\mathrm{e}^{B_1(\phi_1)}\cdots\mathrm{e}^{B_L(\phi_L)}. \tag{S7}
$$

> [!WARNING]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ Here $B_\ell$ is the coefficient matrix of the quadratic generator, $\mathrm{e}^{B_\ell}$ propagates a single particle through that factor, and $\mathcal{B}$ describes the complete imaginary-time evolution. We consider configurations for which the full Fock-space trace $\operatorname{Tr}\hat U$ is finite, and suppress the field dependence below.

The bosonic trace sums over every occupation of the single-particle modes. If $\mathcal{B}$ is diagonal with eigenvalues $r_1,\ldots,r_N$, a state with $n_i$ bosons in mode $i$ acquires the factor $r_i^{n_i}$. Summing these factors gives

$$
\operatorname{Tr}\,\hat U
    =
    \sum_{n_1,\ldots,n_N\ge0}\prod_{i=1}^{N}r_i^{n_i}
    =
    \prod_{i=1}^{N}\frac{1}{1-r_i}=\det(I_N-\mathcal{B})^{-1},
    \qquad |r_i|<1. \tag{S8}
$$

Thus the inverse determinant arises from the unrestricted bosonic occupations, with each mode contributing a geometric series [123].

In general, successive imaginary-time slices mix the single-particle modes, so their evolution need not be diagonal in the chosen basis. Coherent states provide a direct way to evaluate the trace in this case because a number-conserving quadratic propagator maps a coherent state to another coherent state, with linearly transformed amplitudes. We use the unnormalized states $|z\rangle=\exp(\hat{\boldsymbol{a}}^+z)|0\rangle$, where $z$ is a vector of complex amplitudes. Their overlap and resolution of the identity are

$$
\langle z|w\rangle=\mathrm{e}^{z^\dagger w},
    \qquad
    I=\int\frac{\mathrm{d}^{2N}z}{\pi^N}\,\mathrm{e}^{-z^\dagger z}\,|z\rangle\langle z|. \tag{S9}
$$

Each quadratic factor acts linearly on the creation operators,

$$
[\hat{\boldsymbol{a}}^+B_\ell\hat{\boldsymbol{a}},\hat a_i^+]
    =\sum_j\hat a_j^+(B_\ell)_{ji},
    \qquad
    \mathrm{e}^{\hat{\boldsymbol{a}}^+B_\ell\hat{\boldsymbol{a}}}\hat{\boldsymbol{a}}^+
    \mathrm{e}^{-\hat{\boldsymbol{a}}^+B_\ell\hat{\boldsymbol{a}}}
    =\hat{\boldsymbol{a}}^+\mathrm{e}^{B_\ell}. \tag{S10}
$$

Since the vacuum is invariant, each factor sends $|z\rangle$ to $|\mathrm{e}^{B_\ell}z\rangle$, and the full evolution gives $\hat U|z\rangle=|\mathcal{B} z\rangle$. The Fock-space trace therefore becomes an integral over the coherent-state amplitudes,

$$
\operatorname{Tr}\,\hat U
    =
    \int\frac{\mathrm{d}^{2N}z}{\pi^N}\,\mathrm{e}^{-z^\dagger z}
    \langle z|\hat U|z\rangle
    =
    \int\frac{\mathrm{d}^{2N}z}{\pi^N}
    \exp[-z^\dagger(I_N-\mathcal{B})z]. \tag{S11}
$$

When the Hermitian part of $I_N-\mathcal{B}$ is positive definite, this Gaussian integral converges. The standard complex Gaussian integral then gives

$$
\operatorname{Tr}\,\hat U=\det(I_N-\mathcal{B})^{-1}. \tag{S12}
$$

> [!WARNING]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ Thus the sum over bosonic occupations becomes a Gaussian integral over coherent-state amplitudes, giving the same inverse determinant for a general propagation matrix. This is Eq. (4).

### II.B. Equal-time Green function

The same propagation matrix determines the particle density and equal-time correlations in each auxiliary-field configuration. Define

$$
G_{ij}=\langle\hat a_i\hat a_j^+\rangle_\phi, \tag{S13}
$$

where $\langle\hat O\rangle_\phi=\operatorname{Tr}(\hat O\hat U)/\operatorname{Tr}\hat U$. The bosonic commutator gives $\langle\hat a_j^+\hat a_i\rangle_\phi=G_{ij}-\delta_{ij}$. Thus $G_{ii}-1$ is the occupation of mode $i$ at fixed fields, while the off-diagonal elements describe one-body coherence.

The two operator orderings differ by the bosonic commutator. They are also related by moving an annihilation operator through the full imaginary-time evolution and using cyclicity of the trace. These two relations determine the Green function. To obtain the propagation relation, the commutator $[\hat{\boldsymbol{a}}^+B_\ell\hat{\boldsymbol{a}},\hat a_i]=-\sum_j(B_\ell)_{ij}\hat a_j$ implies

$$
\hat{\boldsymbol{a}}\,\mathrm{e}^{\hat{\boldsymbol{a}}^+B_\ell\hat{\boldsymbol{a}}}
    =\mathrm{e}^{\hat{\boldsymbol{a}}^+B_\ell\hat{\boldsymbol{a}}}\mathrm{e}^{B_\ell}\hat{\boldsymbol{a}},
    \qquad
    \hat{\boldsymbol{a}}\hat U=\hat U\,\mathcal{B}\hat{\boldsymbol{a}}. \tag{S14}
$$

Cyclicity of the trace then relates the two operator orderings,

$$
\langle\hat a_j^+\hat a_i\rangle_\phi
    =\frac{\operatorname{Tr}(\hat a_j^+\hat a_i\hat U)}{\operatorname{Tr}\hat U}
    =\frac{\operatorname{Tr}(\hat a_i\hat U\hat a_j^+)}{\operatorname{Tr}\hat U}
    =\sum_k\mathcal{B}_{ik}G_{kj}. \tag{S15}
$$

Equating this result with $G_{ij}-\delta_{ij}$ gives $G-I_N=\mathcal{B} G$. Solving for $G$ yields

$$
G=(I_N-\mathcal{B})^{-1},
    \qquad
    \langle\hat a_j^+\hat a_i\rangle_\phi=[\mathcal{B}(I_N-\mathcal{B})^{-1}]_{ij}=G_{ij}-\delta_{ij}, \tag{S16}
$$

This is the number-conserving Green function used in the updates below. In the diagonal case, $\langle\hat n_i\rangle_\phi=r_i/(1-r_i)$ is the mean occupation obtained from the geometric series above. Higher equal-time correlators follow from Wick's theorem because $\hat U$ is Gaussian. The Green function also determines how the configuration weight changes under a local auxiliary-field update.

### II.C. Local updates and Metropolis ratio

A Monte Carlo sweep proposes local changes of the auxiliary fields. Each proposal requires a weight ratio to decide acceptance and, if accepted, an updated Green function for subsequent proposals and measurements. Consider a local proposal $\phi_{i\ell}\to\phi_{i\ell}'$ that changes the onsite potential of mode $i$ at slice $\ell$. This multiplies the single-particle propagation amplitude on that mode by a factor $1+\delta$, whose dependence on the field change is specified by the HS transformation. In single-particle space, the change is therefore $I_N+\Delta_\ell$, with $\Delta_\ell=\delta|i\rangle\langle i|$ and $|i\rangle$ the basis vector for that mode.

Cyclicity of the trace allows the changed onsite factor to be placed at the left end of the full product without changing the weight. With the slice boundaries chosen so that this factor is leftmost in $\mathrm{e}^{B_\ell}$, define

$$
\mathcal{B}_\ell=\mathrm{e}^{B_\ell}\mathrm{e}^{B_{\ell+1}}\cdots\mathrm{e}^{B_L}\mathrm{e}^{B_1}\cdots\mathrm{e}^{B_{\ell-1}},
    \qquad
    G_\ell=(I_N-\mathcal{B}_\ell)^{-1}. \tag{S17}
$$

The matrix $\mathcal{B}_\ell$ contains the full imaginary-time evolution, ordered from slice $\ell$. The corresponding $G_\ell$ measures correlations at the imaginary-time position where this product begins, called the equal-time cut. All cyclic orderings give the same configuration weight.

*Weight ratio.* At this cut, the onsite change gives $\mathrm{e}^{B_\ell'}=(I_N+\Delta_\ell)\mathrm{e}^{B_\ell}$ and hence $\mathcal{B}_\ell'=(I_N+\Delta_\ell)\mathcal{B}_\ell$. A field acting on several local modes has the same form, with nonzero matrix elements of $\Delta_\ell$ confined to those modes. Using $G_\ell\mathcal{B}_\ell=G_\ell-I_N$ gives

$$
I_N-\mathcal{B}_\ell'
    =\left[I_N+\Delta_\ell(I_N-G_\ell)\right](I_N-\mathcal{B}_\ell). \tag{S18}
$$

Taking determinants yields the ratio of the bosonic weights,

$$
\frac{W'}{W}
    =\det\!\left[I_N+\Delta_\ell(I_N-G_\ell)\right]^{-1}. \tag{S19}
$$

For the single-mode change $\Delta_\ell=\delta|i\rangle\langle i|$, the matrix determinant lemma reduces the weight ratio to $W'/W=[1+\delta(1-(G_\ell)_{ii})]^{-1}$, which requires only the diagonal element $(G_\ell)_{ii}=\langle i|G_\ell|i\rangle$ at the updated mode.

The acceptance probability includes the Gaussian HS measure as well as the bosonic weight. For a symmetric proposal $\phi_{i\ell}\to\phi_{i\ell}'$ in a sign-problem-free calculation,

$$
R=\exp\left[-\frac{1}{2}(\phi_{i\ell}'^{\,2}-\phi_{i\ell}^{2})\right]
    \det\!\left[I_N+\Delta_\ell(I_N-G_\ell)\right]^{-1},
    \qquad
    p(\phi_{i\ell}\to\phi_{i\ell}')=\min(1,R). \tag{S20}
$$

The exponential is the ratio of the Gaussian weights for the field being updated. When a field acts on several flavors, $W'/W$ includes all of their contributions.

*Green-function update.* Once a proposal is accepted, the preceding factorization also determines the new correlations. Defining $C_\ell=I_N+\Delta_\ell(I_N-G_\ell)$ gives

$$
G_\ell'=(I_N-\mathcal{B}_\ell')^{-1}=G_\ell C_\ell^{-1}. \tag{S21}
$$

For the onsite change, $C_\ell=I_N+\delta|i\rangle\langle i|(I_N-G_\ell)$. The Sherman-Morrison identity yields

$$
C_\ell^{-1}
    =I_N-\frac{\delta|i\rangle(\langle i|-\langle i|G_\ell)}
                    {1+\delta(1-(G_\ell)_{ii})}, \tag{S22}
$$

and hence

$$
G_\ell'
    =G_\ell-\frac{\delta\,G_\ell|i\rangle(\langle i|-\langle i|G_\ell)}
                       {1+\delta(1-(G_\ell)_{ii})}. \tag{S23}
$$

The local potential change modifies correlations throughout the system through the column $G_\ell|i\rangle$ and the row $\langle i|(I_N-G_\ell)$, which connect the other modes to the updated mode $i$. Their outer product gives a rank-one correction to the full Green function. For a change acting on several local modes, the determinant lemma and the Woodbury identity reduce the calculation to that local subspace and its correlations with the rest of the system.

> [!WARNING]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ *Two-flavor realization.* The two-flavor algorithm [143] uses the relative-density channel of Sec. I. The number-conserving main-text model sets $\Delta=0$. The two flavors experience complex-conjugate HS potentials, and the quadratic terms entering each slice are

$$
\begin{aligned}
    \hat h_\ell^{(0)}
    ={}&\sum_{ij}\hat b_i^+K_{ij}\hat b_j
       +\sum_i v_{b,i\ell}\hat n_{b,i}\\
       &+\sum_{ij}\hat c_i^+K_{ij}\hat c_j
       +\sum_i v_{c,i\ell}\hat n_{c,i},
\end{aligned} \tag{S24}
$$

> [!WARNING]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ where the real matrix $K$ contains the hopping and chemical-potential contributions, including their imaginary-time step. The potentials $v_{b,i\ell}=\mathrm{i}\alpha_1\varphi_{i\ell}$ and $v_{c,i\ell}=\overline{v_{b,i\ell}}$ follow from Eq. (S5).

On a lattice of $N_s$ sites, the two flavors contain $N=2N_s$ modes, and each flavor propagates in an $N_s$-dimensional single-particle space. Let $\mathrm{e}^{B_{b,\ell}}$ and $\mathrm{e}^{B_{c,\ell}}$ denote the ordered products of kinetic and onsite propagators on one slice. For local updates, choose the equal-time cut immediately before the onsite factor, so that its change acts by left multiplication. The cyclic products are

$$
\mathcal{B}_{\sigma,\ell}
    =\mathrm{e}^{B_{\sigma,\ell}}\mathrm{e}^{B_{\sigma,\ell+1}}\cdots\mathrm{e}^{B_{\sigma,L}}\mathrm{e}^{B_{\sigma,1}}\cdots\mathrm{e}^{B_{\sigma,\ell-1}},
    \qquad \sigma=b,c, \tag{S25}
$$

with Green functions

$$
G_{b,\ell}=(I_{N_s}-\mathcal{B}_{b,\ell})^{-1},
    \qquad
    G_{c,\ell}=(I_{N_s}-\mathcal{B}_{c,\ell})^{-1}. \tag{S26}
$$

The real hopping and conjugate onsite potentials imply $\mathrm{e}^{B_{c,\ell}}=\overline{\mathrm{e}^{B_{b,\ell}}}$ at every slice. Consequently,

$$
\mathcal{B}_{c,\ell}=\overline{\mathcal{B}_{b,\ell}},
    \qquad
    G_{c,\ell}=\overline{G_{b,\ell}}. \tag{S27}
$$

It is therefore sufficient to evaluate and stabilize the $b$-flavor propagation matrix and Green function. The corresponding $c$-flavor quantities follow by complex conjugation.

> [!WARNING]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ A local field proposal $\varphi_{i\ell}\to\varphi_{i\ell}'$ multiplies the $b$-flavor onsite propagator by $1+\delta_b$, with $\delta_b=\mathrm{e}^{\mathrm{i}\alpha_1(\varphi_{i\ell}'-\varphi_{i\ell})}-1$. The resulting single-flavor weight ratio is

$$
r_b=\left[1+\delta_b(1-(G_{b,\ell})_{ii})\right]^{-1}. \tag{S28}
$$

Since $r_c=\overline{r_b}$, the full two-flavor ratio is $W'/W=r_b r_c=|r_b|^2$. Combining it with the Gaussian HS ratio gives the Metropolis ratio and acceptance probability used for the $\Delta=0$ benchmark,

> [!WARNING]
> $$
> R=\exp\left[-\frac{1}{2}(\varphi_{i\ell}'^{\,2}-\varphi_{i\ell}^{2})\right]|r_b|^2,
>     \qquad
>     p(\varphi_{i\ell}\to \varphi_{i\ell}')=\min(1,R), \tag{S29}
> $$
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ After acceptance, the Green function becomes

$$
G_{b,\ell}'=G_{b,\ell}
    -\delta_b r_b\,G_{b,\ell}|i\rangle
    \left(\langle i|-\langle i|G_{b,\ell}\right). \tag{S30}
$$

The $c$-flavor update is the complex conjugate of Eq. (S30).

### II.D. Numerical stabilization

Different single-particle components grow or decay at different rates under imaginary-time evolution. At low temperature, the long propagation can make their amplitudes differ by many orders of magnitude. Direct matrix multiplication then loses information about the smaller components through roundoff error, compromising the Green function $(I_{N_s}-\mathcal{B}_{b,\ell})^{-1}$. We retain this information by periodically factorizing the propagation matrix and storing its large and small scales separately, following the stabilization strategy used in determinantal QMC [87].

During a sweep, accepted proposals update $G_{b,\ell}$ through Eq. (S30). Advancing the equal-time cut to slice $\ell+1$ cyclically permutes the product in Eq. (S25),

$$
\mathcal{B}_{b,\ell+1}=\mathrm{e}^{-B_{b,\ell}}\mathcal{B}_{b,\ell}\mathrm{e}^{B_{b,\ell}}. \tag{S31}
$$

The Green function transforms accordingly,

$$
G_{b,\ell+1}=\mathrm{e}^{-B_{b,\ell}}G_{b,\ell}\mathrm{e}^{B_{b,\ell}}. \tag{S32}
$$

These updates propagate the correlations between nearby slices. To control accumulated roundoff error, the sweep is divided into windows of $N_{\mathrm{wrap}}$ slices, with $N_{\mathrm{wrap}}=10$ in the reported benchmarks. At each window boundary, $G_{b,\ell}$ is recomputed from the stabilized full cyclic product.

The factorization records the scales accumulated during propagation in a diagonal matrix $D$, while the remaining factors describe the mixing of single-particle components. To construct it, consider a short window beginning at slice $j$, with the same ordering as Eq. (S25),

$$
X_j=\mathrm{e}^{B_{b,j}}\mathrm{e}^{B_{b,j+1}}\cdots\mathrm{e}^{B_{b,j+N_{\mathrm{wrap}}-1}}, \tag{S33}
$$

with indices understood modulo $L$. A column-pivoted QR factorization, $X_jP_j=Q_jR_j$, gives a unitary $Q_j$, an upper-triangular $R_j$, and a permutation matrix $P_j$. Extracting the diagonal magnitudes $(D_j)_{ii}=|(R_j)_{ii}|$ gives

$$
X_j=U_jD_jV_j,
    \qquad U_j=Q_j,
    \qquad V_j=D_j^{-1}R_jP_j^\mathsf{T}. \tag{S34}
$$

Here $U_j$ is unitary, while $V_j$ is a normalized upper-triangular factor followed by a permutation. To accumulate a new window on the left of a stored product $UDV$, first multiply the window into $U$ and scale the resulting columns by $D$. Factor this matrix by pivoted QR and extract its diagonal magnitudes to obtain the new $U$ and $D$. Absorb the remaining triangular factor and permutation into the stored $V$. Repeating this procedure after each window keeps the propagation scales explicit throughout the accumulation.

To reconstruct the Green function at slice $\ell$, combine the two intervals that make up its cyclic product: slices $\ell,\ldots,L$ and slices $1,\ldots,\ell-1$. Their factorizations are

$$
\mathrm{e}^{B_{b,\ell}}\cdots\mathrm{e}^{B_{b,L}}=U_RD_RV_R,
    \qquad
    \mathrm{e}^{B_{b,1}}\cdots\mathrm{e}^{B_{b,\ell-1}}=V_LD_LU_L. \tag{S35}
$$

The second ordering follows by factorizing the Hermitian conjugate of that interval's product and then taking the Hermitian conjugate back. Both $U_R$ and $U_L$ are unitary. With this choice, the complete propagation has unitary factors at its outer ends,

$$
\mathcal{B}_{b,\ell}=U_RD_RV_RV_LD_LU_L. \tag{S36}
$$

The outer unitary factors can be removed by their Hermitian conjugates, leaving a middle matrix formed directly from the stored $V_R$, $V_L$, and diagonal scales. Explicitly,

$$
I_{N_s}-\mathcal{B}_{b,\ell}
    =U_R\left[U_R^\dagger U_L^\dagger-D_RV_RV_LD_L\right]U_L. \tag{S37}
$$

Define the matrix between the two unitary factors by

$$
M_{\mathrm{stab}}=U_R^\dagger U_L^\dagger-D_RV_RV_LD_L. \tag{S38}
$$

The reconstructed Green function is therefore

$$
G_{b,\ell}=U_L^\dagger M_{\mathrm{stab}}^{-1}U_R^\dagger. \tag{S39}
$$

The interval factorizations preserve the information in the long propagation. The remaining task is to solve the linear equations involving $M_{\mathrm{stab}}$ that enter Eq. (S39). We form its propagation term by multiplying $V_RV_L$ and rescaling its rows and columns with $D_R$ and $D_L$, respectively. A further pivoted QR factorization gives $M_{\mathrm{stab}}=U_MD_MV_M$, so that

$$
M_{\mathrm{stab}}^{-1}U_R^\dagger
    =V_M^{-1}D_M^{-1}U_M^\dagger U_R^\dagger. \tag{S40}
$$

To apply this expression, first form the product $U_M^\dagger U_R^\dagger$, then divide each row by the corresponding entry of $D_M$. The final action of $V_M^{-1}$ is evaluated by solving the triangular equations from the QR factorization and applying the permutation. Multiplication by $U_L^\dagger$ completes the reconstruction of $G_{b,\ell}$. These operations evaluate the same Green function as the full cyclic product, with the propagation scales stored separately during accumulation. The second flavor follows from $G_{c,\ell}=\overline{G_{b,\ell}}$.

---

## III. Nambu Gaussian formalism

Pair creation and annihilation mix the operators $\hat a_i$ and $\hat a_i^+$ during imaginary-time evolution. The Gaussian construction of Sec. II therefore extends to a Nambu space containing both sets of operators. We first obtain their propagation matrix, then derive the trace and equal-time correlations, and finally use these results to construct local Monte Carlo updates and their numerical stabilization. The paired implementation and benchmark scripts are available in Ref. [143].

### III.A. Nambu algebra

For $N$ bosonic modes, collect the annihilation and creation operators into $\hat\chi=(\hat{\boldsymbol{a}},\hat{\boldsymbol{a}}^+)^\mathsf{T}$. Their canonical commutators take the matrix form

$$
[\hat\chi_\mu,\hat\chi_\nu]=\Omega_{\mu\nu},
    \qquad
    \Omega=
    \begin{pmatrix}
        0&I_N\\
        -I_N&0
    \end{pmatrix}. \tag{S41}
$$

As in the number-conserving calculation, each imaginary-time factor is the exponential of a dimensionless quadratic generator. Including pairing, this generator can be written as

$$
\hat h(A,\xi)=-\frac{1}{2}\hat\chi^\mathsf{T}\Omega A\hat\chi+\xi,
    \qquad
    \Omega A+A^\mathsf{T}\Omega=0. \tag{S42}
$$

The condition on $A$ makes $\Omega A$ symmetric and ensures that the induced evolution preserves the bosonic commutators. To identify the physical terms, write

$$
A=
    \begin{pmatrix}
        K&\Delta\\
        -\overline{\Delta'}&-K^\mathsf{T}
    \end{pmatrix},
    \qquad
    \Delta^\mathsf{T}=\Delta,
    \qquad
    \Delta'^\mathsf{T}=\Delta'. \tag{S43}
$$

Here $K$ describes number-conserving propagation, while $\Delta$ and $\overline{\Delta'}$ describe pair creation and annihilation. The two pairing matrices are independent for a general auxiliary-field generator. Each is symmetric because the two bosons in a pair obey Bose exchange symmetry. Expanding Eq. (S42) gives

$$
\hat h(A,\xi)=\hat{\boldsymbol{a}}^+K\hat{\boldsymbol{a}}
    +\frac{1}{2}\hat{\boldsymbol{a}}^+\Delta(\hat{\boldsymbol{a}}^+)^\mathsf{T}
    +\frac{1}{2}\hat{\boldsymbol{a}}^\mathsf{T}\overline{\Delta'}\hat{\boldsymbol{a}}
    +\xi+\frac{1}{2}\operatorname{Tr} K. \tag{S44}
$$

The term $\frac{1}{2}\operatorname{Tr} K$ arises when the annihilation and creation operators are put in normal order. Thus a quadratic generator with no scalar term in normal order has $\xi=-\frac{1}{2}\operatorname{Tr} K$. Keeping $\xi$ explicitly retains the scalar contribution to the Monte Carlo weight.

Under quadratic evolution, each creation or annihilation operator becomes a linear combination of these same $2N$ operators. Using $[XY,Z]=X[Y,Z]+[X,Z]Y$ in Eq. (S42) gives

$$
[\hat h(A,\xi),\hat\chi]=-A\hat\chi. \tag{S45}
$$

Repeated commutation therefore exponentiates the matrix $A$,

$$
\mathrm{e}^{\hat h(A,\xi)}\hat\chi\,\mathrm{e}^{-\hat h(A,\xi)}=\mathrm{e}^{-A}\hat\chi,
    \qquad
    \hat\chi\,\mathrm{e}^{\hat h(A,\xi)}=\mathrm{e}^{\hat h(A,\xi)}\mathrm{e}^A\hat\chi. \tag{S46}
$$

Passing the operators through successive slices yields

$$
\hat\chi\,\prod_{\ell=1}^{L}\mathrm{e}^{\hat h(A_\ell,\xi_\ell)}
    =
    \left(\prod_{\ell=1}^{L}\mathrm{e}^{\hat h(A_\ell,\xi_\ell)}\right)
    \left(\prod_{\ell=1}^{L}\mathrm{e}^{A_\ell}\right)\hat\chi. \tag{S47}
$$

Thus the full imaginary-time evolution is encoded by an ordered product of $2N\times2N$ matrices. Each slice satisfies $(\mathrm{e}^A)^\mathsf{T}\Omega\mathrm{e}^A=\Omega$, expressing preservation of the canonical commutators.

### III.B. Trace formula

For a fixed auxiliary-field configuration, define

$$
\hat U=\prod_{\ell=1}^{L}\mathrm{e}^{\hat h(A_\ell,\xi_\ell)},
    \qquad
    \mathcal{M}=\mathrm{e}^{A_1}\cdots\mathrm{e}^{A_L}. \tag{S48}
$$

First consider one stable quasiparticle mode $\hat\beta$, including its zero-point contribution, with generator $\hat h=\varepsilon(\hat\beta^+\hat\beta+\frac{1}{2})$. The dimensionless exponent $\varepsilon$ is the change in the Boltzmann exponent on adding one quasiparticle, so occupation $n$ contributes $\mathrm{e}^{(n+1/2)\varepsilon}$. For an oscillator of excitation energy $E>0$, $\varepsilon=-\beta E$. The occupation sum converges for $\operatorname{Re}\varepsilon<0$ and gives

$$
\operatorname{Tr}\,\mathrm{e}^{\hat h}
    =\sum_{n=0}^{\infty}\mathrm{e}^{(n+1/2)\varepsilon}
    =\frac{\mathrm{e}^{\varepsilon/2}}{1-\mathrm{e}^\varepsilon}. \tag{S49}
$$

In the Nambu basis $(\hat\beta,\hat\beta^+)^\mathsf{T}$, the same generator is represented by

$$
A=\begin{pmatrix}\varepsilon&0\\0&-\varepsilon\end{pmatrix},
    \qquad \xi=0. \tag{S50}
$$

The annihilation and creation components have reciprocal propagation factors,

$$
\mathcal{M}=\begin{pmatrix}\mathrm{e}^\varepsilon&0\\0&\mathrm{e}^{-\varepsilon}\end{pmatrix}. \tag{S51}
$$

Thus one physical mode contributes two Nambu eigenvalues. The determinant gives

$$
-\det(I_2-\mathcal{M})
    =\mathrm{e}^{-\varepsilon}(1-\mathrm{e}^\varepsilon)^2. \tag{S52}
$$

The square root removes this doubling. Choosing it to reproduce the occupation sum gives

$$
[-\det(I_2-\mathcal{M})]^{1/2}
    =\mathrm{e}^{-\varepsilon/2}(1-\mathrm{e}^\varepsilon),
    \qquad
    [-\det(I_2-\mathcal{M})]^{-1/2}
    =\frac{\mathrm{e}^{\varepsilon/2}}{1-\mathrm{e}^\varepsilon}. \tag{S53}
$$

This fixes both the magnitude and the sign of the square root from the bosonic trace.

For $N$ independent stable quasiparticle modes, the occupation sums multiply,

$$
\operatorname{Tr}\,\mathrm{e}^{\sum_j\varepsilon_j(\hat\beta_j^+\hat\beta_j+1/2)}
    =\prod_{j=1}^{N}\frac{\mathrm{e}^{\varepsilon_j/2}}{1-\mathrm{e}^{\varepsilon_j}}. \tag{S54}
$$

A canonical change to the quasiparticle basis brings the Nambu propagation matrix to

$$
\mathcal{M}=\operatorname{diag}\!\left(
        \mathrm{e}^{\varepsilon_1},\ldots,\mathrm{e}^{\varepsilon_N},
        \mathrm{e}^{-\varepsilon_1},\ldots,\mathrm{e}^{-\varepsilon_N}
    \right). \tag{S55}
$$

Each physical mode again supplies one reciprocal pair. Multiplying the one-mode identities therefore yields

$$
\left[(-1)^N\det(I_{2N}-\mathcal{M})\right]^{1/2}
    =\exp\!\left(-\frac{1}{2}\sum_j\varepsilon_j\right)
    \prod_{j=1}^{N}(1-\mathrm{e}^{\varepsilon_j}). \tag{S56}
$$

Its inverse reproduces the quasiparticle occupation sum, including the zero-point contribution of every mode.

Successive quadratic evolution steps compose into another Gaussian operator, whose Nambu propagation matrix is the ordered product in Eq. (S47). The Gaussian trace identity therefore applies to the full evolution, including mixing between modes. For a stable, trace-convergent product, including the scalar factors $\mathrm{e}^{\xi_\ell}$ from the original generators gives [144]

$$
\operatorname{Tr}\,\hat U
    =\exp\!\left(\sum_\ell\xi_\ell\right)
    \left[(-1)^N\det(I_{2N}-\mathcal{M})\right]^{-1/2}. \tag{S57}
$$

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ The scalar contributions multiply across the slices, and the ordered operator product fixes the square-root sign. Together with the scalar prefactor, the determinant specifies the squared weight. The trace-convergence and sign-problem-free criteria established in Secs. IV and V determine both the finiteness and the positive square-root branch of Eq. (S57) continuously from the zero-field thermal weight.

### III.C. Equal-time Nambu Green function

Pairing introduces correlations such as $\langle\hat a_i\hat a_j\rangle_\phi$ alongside the number-conserving correlations $\langle\hat a_i^+\hat a_j\rangle_\phi$. The Nambu Green function collects all of them in one matrix,

$$
G_{\mu\nu}
    =\langle\hat\chi_\mu\hat\chi_\nu\rangle_\phi
    =\frac{\operatorname{Tr}(\hat\chi_\mu\hat\chi_\nu\hat U)}{\operatorname{Tr}\,\hat U}. \tag{S58}
$$

Its four $N\times N$ blocks have entries

$$
G=
    \begin{pmatrix}
        [\langle\hat a_i\hat a_j\rangle_\phi]_{ij}&[\langle\hat a_i\hat a_j^+\rangle_\phi]_{ij}\\
        [\langle\hat a_i^+\hat a_j\rangle_\phi]_{ij}&[\langle\hat a_i^+\hat a_j^+\rangle_\phi]_{ij}
    \end{pmatrix}. \tag{S59}
$$

The upper-right block contains the correlations $\langle\hat a_i\hat a_j^+\rangle_\phi$ used to define the Green function in Sec. II B, and the lower-left block contains $\langle\hat a_i^+\hat a_j\rangle_\phi$. The diagonal blocks describe pair annihilation and creation. To determine them, use Eq. (S47) to pass a Nambu operator through the full imaginary-time evolution,

$$
\hat\chi\hat U=\hat U\mathcal{M}\hat\chi. \tag{S60}
$$

Multiplying component $\mu$ by $\hat\chi_\nu$ on the right and taking the trace gives

$$
\frac{\operatorname{Tr}(\hat\chi_\mu\hat U\hat\chi_\nu)}{\operatorname{Tr}\hat U}
    =(\mathcal{M} G)_{\mu\nu}. \tag{S61}
$$

Cyclicity places the two Nambu operators next to each other. Exchanging their order then introduces the canonical commutator,

$$
\frac{\operatorname{Tr}(\hat U\hat\chi_\nu\hat\chi_\mu)}{\operatorname{Tr}\hat U}
    =G_{\mu\nu}-\Omega_{\mu\nu}, \tag{S62}
$$

where we used $[\hat\chi_\mu,\hat\chi_\nu]=\Omega_{\mu\nu}$. Hence $\mathcal{M} G=G-\Omega$, or

$$
(I_{2N}-\mathcal{M})G=\Omega,
    \qquad
    G=(I_{2N}-\mathcal{M})^{-1}\Omega. \tag{S63}
$$

Thus the full set of normal and pair correlations follows from the same propagation matrix that determines the weight. Higher-order observables follow by Wick contraction, including the pair correlations.

### III.D. Local updates and Metropolis ratio

*Weight ratio.* A local auxiliary-field proposal changes both the Nambu propagation and, when present, the scalar term $\xi_\ell$. As in Sec. II C, choose the equal-time cut immediately before the onsite factor being updated, so that its change multiplies the propagation from the left. Write

$$
\mathrm{e}^{A_\ell'}=(I_{2N}+\Delta_\ell)\mathrm{e}^{A_\ell},\qquad
    \delta\xi_\ell=\xi_\ell'-\xi_\ell. \tag{S64}
$$

The propagation beginning at this cut is the cyclic product

$$
\mathcal{M}_\ell=\mathrm{e}^{A_\ell}\mathrm{e}^{A_{\ell+1}}\cdots\mathrm{e}^{A_L}\mathrm{e}^{A_1}\cdots\mathrm{e}^{A_{\ell-1}}. \tag{S65}
$$

The updated cyclic product is $\mathcal{M}_\ell'=(I_{2N}+\Delta_\ell)\mathcal{M}_\ell$. Therefore

$$
\frac{W'}{W}
    =
    \mathrm{e}^{\delta\xi_\ell}
    \left[
    \frac{\det(I_{2N}-\mathcal{M}_\ell')}
         {\det(I_{2N}-\mathcal{M}_\ell)}
    \right]^{-1/2}. \tag{S66}
$$

Now factor the matrix in the numerator:

$$
\begin{aligned}
    I_{2N}-\mathcal{M}_\ell'
    &= I_{2N}-(I_{2N}+\Delta_\ell)\mathcal{M}_\ell \\
    &= I_{2N}-\mathcal{M}_\ell-\Delta_\ell\mathcal{M}_\ell \\
    &=
    \left[
    I_{2N}
    +\Delta_\ell\left(I_{2N}-(I_{2N}-\mathcal{M}_\ell)^{-1}\right)
    \right]
    (I_{2N}-\mathcal{M}_\ell).
\end{aligned} \tag{S67}
$$

The last line follows from $[I_{2N}-(I_{2N}-\mathcal{M}_\ell)^{-1}](I_{2N}-\mathcal{M}_\ell)=-\mathcal{M}_\ell$. Substituting Eq. (S67) into Eq. (S66) gives

$$
\frac{W'}{W}
    =
    \mathrm{e}^{\delta\xi_\ell}
    \det\left[
    I_{2N}
    +\Delta_\ell\left(I_{2N}-(I_{2N}-\mathcal{M}_\ell)^{-1}\right)
    \right]^{-1/2}. \tag{S68}
$$

> [!NOTE]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ The square root inherits the sign fixed for each full weight in Sec. III B. In the paired benchmarks, the trace-convergence and sign-problem-free criteria established in Secs. IV–VII ensure that $W$ and $W'$ are strictly positive, fixing the positive ratio. The identity update, $\Delta_\ell=0$ and $\delta\xi_\ell=0$, gives $W'/W=1$.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ *Onsite density updates.* A local proposal for the relative-density field acts on the four onsite Nambu components $\hat\chi_i=(\hat b_i,\hat c_i,\hat b_i^+,\hat c_i^+)^\mathsf{T}$, even when the propagation between updates includes pairing. With $\lambda_{1,i\ell}=\mathrm{i}\alpha_1\varphi_{i\ell}$ from Eq. (S5), the onsite potentials are $v_{b,i\ell}=\lambda_{1,i\ell}$ and $v_{c,i\ell}=-\lambda_{1,i\ell}$. In the Nambu representation, a density coefficient multiplies $\hat n+\frac{1}{2}$, as in Eq. (S44). Here the two normal-ordering constants cancel,
>
> $$
> \lambda_{1,i\ell}(\hat n_{b,i}-\hat n_{c,i})
>     =
>     \lambda_{1,i\ell}\left(\hat n_{b,i}+\frac{1}{2}\right)
>     -\lambda_{1,i\ell}\left(\hat n_{c,i}+\frac{1}{2}\right). \tag{S69}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ A local field proposal therefore has $\delta\xi_\ell=0$.

The determinant ratio can also be evaluated using only these four onsite components. For this calculation it is convenient to store

$$
\widetilde G_\ell=(I_{2N}-\mathcal{M}_\ell)^{-1},
    \qquad G_\ell=\widetilde G_\ell\Omega. \tag{S70}
$$

The matrix $\widetilde G_\ell$ plays the same role in the local-update formulas as $(I_N-\mathcal{B}_\ell)^{-1}$ in Sec. II C. Multiplication by $\Omega$ gives the Nambu correlations. Let $|i,\rho\rangle$ be the basis vector for site $i$ and component $\rho\in\mathcal I=\{b,c,b^+,c^+\}$ in the $2N$-dimensional Nambu space. Collecting these four basis vectors gives

$$
S_i=(|i,b\rangle,|i,c\rangle,|i,b^+\rangle,|i,c^+\rangle). \tag{S71}
$$

The columns of $S_i$ insert the onsite components into the full system, and $S_i^\dagger$ extracts them. Since the proposal changes only these components, its update matrix is

$$
\Delta_\ell=S_iD_iS_i^\dagger
    =\sum_{\rho,\sigma\in\mathcal I}|i,\rho\rangle(D_i)_{\rho\sigma}\langle i,\sigma|, \tag{S72}
$$

where $D_i$ is a $4\times4$ matrix in the onsite Nambu basis. The determinant matrix in Eq. (S68) is

$$
C_\ell=I_{2N}+\Delta_\ell(I_{2N}-\widetilde G_\ell)
    =
    I_{2N}+S_iD_i S_i^\dagger(I_{2N}-\widetilde G_\ell). \tag{S73}
$$

The matrix determinant lemma then reduces the full determinant to a $4\times4$ determinant,

$$
\det C_\ell
    =
    \det\!\left[
    I_4+D_i S_i^\dagger(I_{2N}-\widetilde G_\ell)S_i
    \right]
    \equiv \det P_i. \tag{S74}
$$

In components,

$$
(P_i)_{\rho\sigma}
    =
    \delta_{\rho\sigma}
    +\sum_{\tau\in\mathcal I}
    (D_i)_{\rho\tau}
    \left[
    \delta_{\tau\sigma}
    -\langle i,\tau|\widetilde G_\ell|i,\sigma\rangle
    \right],
    \qquad
    \rho,\sigma\in\mathcal I. \tag{S75}
$$

> [!NOTE]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ A density field rescales each onsite operator, with inverse factors for creation and annihilation. Thus $D_i$ is diagonal in this basis. For a local $U$ update $\varphi_{i\ell}\to\varphi_{i\ell}'$ with $\delta\lambda_1=\mathrm{i}\alpha_1(\varphi_{i\ell}'-\varphi_{i\ell})$,
>
> $$
> D_i=
>     \begin{pmatrix}
>         \mathrm{e}^{\delta\lambda_1}-1&0&0&0\\
>         0&\mathrm{e}^{-\delta\lambda_1}-1&0&0\\
>         0&0&\mathrm{e}^{-\delta\lambda_1}-1&0\\
>         0&0&0&\mathrm{e}^{\delta\lambda_1}-1
>     \end{pmatrix}. \tag{S76}
> $$
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ The determinant contribution to a local proposal is $(\det P_i)^{-1/2}$, with the positive square root fixed by the sign-problem-free criterion. Combining it with the Gaussian HS measure gives the full local Metropolis ratio
>
> $$
> R=
>     \exp\left[-\frac{1}{2}(\varphi_{i\ell}'^{\,2}-\varphi_{i\ell}^{2})\right]
>     (\det P_i)^{-1/2},
>     \qquad
>     p(\varphi_{i\ell}\to \varphi_{i\ell}')=\min(1,R), \tag{S77}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ where the proposal distribution is symmetric as in Sec. II C.

*Green-function update.* Once the proposal is accepted, the correlations throughout the system must be updated. The same onsite matrix $P_i$ determines this change. From Eq. (S67),

$$
\widetilde G_\ell'
    =
    \widetilde G_\ell C_\ell^{-1}. \tag{S78}
$$

Applying the Woodbury identity to $C_\ell=I_{2N}+S_iD_i S_i^\dagger(I_{2N}-\widetilde G_\ell)$ gives

$$
C_\ell^{-1}
    =
    I_{2N}
    -
    S_i P_i^{-1}D_i S_i^\dagger(I_{2N}-\widetilde G_\ell). \tag{S79}
$$

Multiplying by $\widetilde G_\ell$ gives the rank-four correction

$$
\widetilde G_\ell'
    =\widetilde G_\ell
    -\widetilde G_\ell S_i P_i^{-1}D_i S_i^\dagger(I_{2N}-\widetilde G_\ell). \tag{S80}
$$

The columns of $\widetilde G_\ell S_i$ connect the updated site to the rest of the system, while $S_i^\dagger(I_{2N}-\widetilde G_\ell)$ supplies the corresponding rows. Their product spreads the local change to all matrix elements. In components,

$$
\widetilde G_\ell'
    =
    \widetilde G_\ell
    -
    \sum_{\rho,\sigma,\tau\in\mathcal I}
    \widetilde G_\ell|i,\rho\rangle
    (P_i^{-1})_{\rho\sigma}(D_i)_{\sigma\tau}
    \left(\langle i,\tau|-\langle i,\tau|\widetilde G_\ell\right). \tag{S81}
$$

Each proposal therefore requires a four-dimensional determinant for the acceptance probability. On acceptance, Eq. (S81) updates the full resolvent through the same local block, and $G_\ell'=\widetilde G_\ell'\Omega$ gives the updated physical correlations.

### III.E. Numerical stabilization

The local updates require an accurate equal-time resolvent $\widetilde G_\ell=(I_{2N}-\mathcal{M}_\ell)^{-1}$. Pairing mixes creation and annihilation components, whose propagation can develop widely separated scales over long imaginary times. As in Sec. II D, these scales are stored separately during matrix multiplication, and the resolvent is periodically reconstructed from the full propagation.

The cyclic propagation matrix is

$$
\mathcal{M}_\ell=\mathrm{e}^{A_\ell}\mathrm{e}^{A_{\ell+1}}\cdots\mathrm{e}^{A_L}\mathrm{e}^{A_1}\cdots\mathrm{e}^{A_{\ell-1}}. \tag{S82}
$$

For two flavors on $N_s$ sites, $N=2N_s$ and these matrices have dimension $4N_s$. Accepted field proposals update $\widetilde G_\ell$ through Eq. (S81). Moving the equal-time cut to the next slice moves $\mathrm{e}^{A_\ell}$ from the beginning to the end of the product, giving

$$
\mathcal{M}_{\ell+1}=\mathrm{e}^{-A_\ell}\mathcal{M}_\ell\mathrm{e}^{A_\ell},
    \qquad
    \widetilde G_{\ell+1}=\mathrm{e}^{-A_\ell}\widetilde G_\ell\mathrm{e}^{A_\ell}. \tag{S83}
$$

These local updates and propagations accumulate roundoff error. We therefore reconstruct the resolvent after each window of $N_{\mathrm{wrap}}$ slices, with $N_{\mathrm{wrap}}=10$ in the reported paired benchmarks.

For a window beginning at slice $j$, form

$$
X_j=\mathrm{e}^{A_j}\mathrm{e}^{A_{j+1}}\cdots\mathrm{e}^{A_{j+N_{\mathrm{wrap}}-1}}, \tag{S84}
$$

with indices understood modulo $L$. The column-pivoted QR factorization $X_jP_j=Q_jR_j$ separates the unitary mixing $Q_j$ from the triangular factor $R_j$. Extracting $(D_j)_{ii}=|(R_j)_{ii}|$ gives

$$
X_j=U_jD_jV_j,
    \qquad U_j=Q_j,
    \qquad V_j=D_j^{-1}R_jP_j^\mathsf{T}. \tag{S85}
$$

The positive diagonal matrix $D_j$ stores the propagation scales, while $V_j$ contains the normalized triangular factor and the column permutation. Longer intervals are accumulated by the repeated factorization described in Sec. II D: each new window is multiplied into the stored unitary factor, its columns are rescaled by the stored $D$, and a new QR factorization extracts the updated scales.

At a window boundary, reconstruct the two intervals that meet at the equal-time cut,

$$
\mathrm{e}^{A_\ell}\cdots\mathrm{e}^{A_L}=U_RD_RV_R,
    \qquad
    \mathrm{e}^{A_1}\cdots\mathrm{e}^{A_{\ell-1}}=V_LD_LU_L. \tag{S86}
$$

The second factorization is obtained through the Hermitian-conjugate product, as in Sec. II D. This places the unitary factors at the outer ends of the full cyclic product,

$$
\mathcal{M}_\ell=U_RD_RV_RV_LD_LU_L. \tag{S87}
$$

Removing these outer factors from $I_{2N}-\mathcal{M}_\ell$ leaves the matrix needed for the Green-function solve,

$$
I_{2N}-\mathcal{M}_\ell=U_R M_{\mathrm{stab}}U_L,
    \qquad
    M_{\mathrm{stab}}=U_R^\dagger U_L^\dagger-D_RV_RV_LD_L. \tag{S88}
$$

Here $M_{\mathrm{stab}}$ is the $2N$-dimensional counterpart of Eq. (S38). The reconstructed resolvent is

$$
\widetilde G_\ell=U_L^\dagger M_{\mathrm{stab}}^{-1}U_R^\dagger. \tag{S89}
$$

To evaluate it, first form $V_RV_L$ and rescale its rows and columns by $D_R$ and $D_L$. A further scaled QR factorization, $M_{\mathrm{stab}}=U_MD_MV_M$, gives

$$
M_{\mathrm{stab}}^{-1}U_R^\dagger
    =V_M^{-1}D_M^{-1}U_M^\dagger U_R^\dagger. \tag{S90}
$$

The solve starts from $U_M^\dagger U_R^\dagger$, divides each row by the corresponding entry of $D_M$, and applies $V_M^{-1}$ through triangular equations and the stored permutation. Multiplication by $U_L^\dagger$ completes the reconstruction. This periodically replaces the locally propagated resolvent with one evaluated from the full factorized product. The same reconstructed matrix supplies both the local acceptance ratios and the physical correlations $G_\ell=\widetilde G_\ell\Omega$.

---

## IV. Proof of the trace-convergence criterion

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ This section proves Theorem 1 of the main text. We consider a finite number of bosonic modes ($N<\infty$) and a standard single-channel Hermitian HS decomposition of $\hat H=\hat H_0+\sum_\gamma\hat H_{{\mathrm{int}},\gamma}$, where the quadratic free Hamiltonian $\hat H_0=\hat H_0^\dagger$ includes chemical-potential and normal-ordering one-body terms, and each interaction channel $\hat H_{{\mathrm{int}},\gamma}$ is Hermitian ($\hat H_{{\mathrm{int}},\gamma}^\dagger=\hat H_{{\mathrm{int}},\gamma}$) without linear source terms. Dividing $\beta>0$ into $L_\tau\ge1$ imaginary-time slices of width $\Delta\tau=\beta/L_\tau$, each channel on slice $\ell$ is decoupled by an independent real Gaussian auxiliary field $\phi_{\gamma\ell}\in\mathbb{R}$,
>
> $$
> \mathrm{e}^{-\Delta\tau\hat H_{{\mathrm{int}},\gamma}}
>     =\int_{-\infty}^{\infty}\frac{\mathrm{d}\phi_{\gamma\ell}}{\sqrt{2\pi}}\,
>       \mathrm{e}^{-\frac{1}{2}\phi_{\gamma\ell}^2+\phi_{\gamma\ell}\hat V_\gamma},
>     \qquad
>     \hat H_{{\mathrm{int}},\gamma}=-\frac{1}{2\Delta\tau}\hat V_\gamma^2, \tag{S91}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ where $\hat V_\gamma$ is a bosonic quadratic operator. For a fixed auxiliary-field configuration $\phi=\{\phi_{\gamma\ell}\}$, the full many-body propagator is
>
> $$
> \hat U(\phi)=\prod_{\ell=1}^{L_\tau}
>     \left(\mathrm{e}^{-\Delta\tau\hat H_0}\prod_\gamma\mathrm{e}^{\phi_{\gamma\ell}\hat V_\gamma}\right). \tag{S92}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Throughout, absolute trace convergence means that $\hat U(\phi)$ is trace-class, $\operatorname{Tr}|\hat U(\phi)|<\infty$ (equivalently, the sum of its many-body singular values is finite), which guarantees that $\operatorname{Tr}\,\hat U(\phi)$ is finite and independent of the chosen basis. We prove that $\operatorname{Tr}|\hat U(\phi)|<\infty$ for every real configuration $\phi$ if and only if (i) $\hat H_0$ is thermally stable with strictly positive free (or Bogoliubov) excitation energies ($\operatorname{Tr}\,\mathrm{e}^{-\beta\hat H_0}<\infty$, necessary already at zero field) and (ii) every non-scalar interaction channel is repulsive ($\hat H_{{\mathrm{int}},\gamma}=g_\gamma\hat O_\gamma^2$ with $\hat O_\gamma^\dagger=\hat O_\gamma$ and $g_\gamma>0$, equivalently anti-Hermitian $\hat V_\gamma^\dagger=-\hat V_\gamma$). Thus, given a thermally stable $\hat H_0$, universal trace convergence holds if and only if every non-scalar channel satisfies $g_\gamma>0$.

### IV.A. Sufficiency and zero-field necessity

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Setting all auxiliary fields to zero ($\phi=0$) reduces Eq. (S92) to the positive self-adjoint operator $\hat U(0)=\mathrm{e}^{-\beta\hat H_0}$. Hence $\operatorname{Tr}|\hat U(0)|=\operatorname{Tr}\,\mathrm{e}^{-\beta\hat H_0}<\infty$ is immediately necessary. In the canonical coherent-state basis $|z\rangle$ (with resolution of the identity $I=\int\frac{\mathrm{d}^{2N}z}{\pi^N}\mathrm{e}^{-z^\dagger z}|z\rangle\langle z|$, or normalized states $|\psi_z\rangle=\mathrm{e}^{-z^\dagger z/2}|z\rangle$), convexity of the real exponential gives
>
> $$
> \operatorname{Tr}\,\mathrm{e}^{-\beta\hat H_0}
>     =\int\frac{\mathrm{d}^{2N}z}{\pi^N}\langle \psi_z|\mathrm{e}^{-\beta\hat H_0}|\psi_z\rangle
>     \ge\int\frac{\mathrm{d}^{2N}z}{\pi^N}\mathrm{e}^{-\beta\langle \psi_z|\hat H_0|\psi_z\rangle}. \tag{S93}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Writing $\hat H_0$ in normal order makes $\langle \psi_z|\hat H_0|\psi_z\rangle$ a real quadratic form in $(\operatorname{Re}z,\operatorname{Im}z)$ plus a constant. If that quadratic form has a zero or negative eigenvalue, the Gaussian integral in Eq. (S93) diverges along the corresponding direction. A finite zero-field trace therefore requires the quadratic form of $\hat H_0$ to be strictly positive definite, which ensures that $\hat H_0$ can be diagonalized by a unitary (or bosonic Bogoliubov) transformation into $N$ independent normal modes with strictly positive excitation energies $\epsilon_j>0$:
>
> $$
> \hat H_0=E_0+\sum_{j=1}^{N}\epsilon_j\hat\beta_j^+\hat\beta_j,
>     \qquad \epsilon_j>0. \tag{S94}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Conversely, assume that conditions (i) and (ii) hold. By Eq. (S94), the single-slice free propagator $T=\mathrm{e}^{-\Delta\tau\hat H_0}$ is positive definite with strictly positive eigenvalues $t_a>0$ in a complete orthonormal many-body eigenbasis $T|a\rangle=t_a|a\rangle$, and its trace is finite for every $\Delta\tau>0$,
>
> $$
> \operatorname{Tr} T=\sum_a t_a=\mathrm{e}^{-\Delta\tau E_0}\prod_{j=1}^{N}\frac{1}{1-\mathrm{e}^{-\Delta\tau\epsilon_j}}<\infty. \tag{S95}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ When every non-scalar $\hat V_\gamma$ is anti-Hermitian ($\hat V_\gamma^\dagger=-\hat V_\gamma$), each factor $\mathrm{e}^{\phi_{\gamma\ell}\hat V_\gamma}$ is unitary on Fock space (purely imaginary scalar constants only contribute unit-modulus phases), so the slice product $V_\ell=\prod_\gamma\mathrm{e}^{\phi_{\gamma\ell}\hat V_\gamma}$ is unitary. Unitarity implies $\|V_\ell\|=1$ and $\sum_a|(V_\ell)_{ab}|^2=\langle b|V_\ell^\dagger V_\ell|b\rangle=1$, hence $|(V_\ell)_{ab}|\le1$ for $(V_\ell)_{ab}=\langle a|V_\ell|b\rangle$. Inserting the eigenbasis of $T$ between successive factors in $\hat U(\phi)=TV_1\cdots TV_{L_\tau}$ gives the field-independent bound
>
> $$
> \begin{aligned}
>     \left|\operatorname{Tr}\,\hat U(\phi)\right|
>     &\le\sum_{a_1,\ldots,a_{L_\tau}}t_{a_1}\cdots t_{a_{L_\tau}}
>       \left|(V_1)_{a_1a_2}\cdots(V_{L_\tau})_{a_{L_\tau}a_1}\right|\\
>     &\le\sum_{a_1,\ldots,a_{L_\tau}}t_{a_1}\cdots t_{a_{L_\tau}}
>      =\left(\sum_a t_a\right)^{L_\tau}=(\operatorname{Tr} T)^{L_\tau}<\infty.
> \end{aligned} \tag{S96}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Moreover, using the trace-norm inequality $\|\hat X\hat Y\|_1\le\|\hat X\|_1\|\hat Y\|$ with $\|T\|_1=\operatorname{Tr} T$, $\|T\|=t_{\max}$, and $\|V_\ell\|=1$, we obtain a uniform trace-norm bound across all configurations,
>
> $$
> \operatorname{Tr}|\hat U(\phi)|
>     =\|TV_1TV_2\cdots TV_{L_\tau}\|_1
>     \le(\operatorname{Tr} T)\,t_{\max}^{L_\tau-1}\equiv W_{\max}<\infty. \tag{S97}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ This establishes sufficiency.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ *Absence of determinant poles and finite observable variance.* The field-independent bound (S97) directly excludes determinant poles across the entire auxiliary-field space and guarantees finite sampling variance for all polynomial observables [123, 137–139]. Absorbing any trivial real scalar channel into the Gaussian factor leaves only anti-Hermitian couplings $\hat V_\gamma^\dagger=-\hat V_\gamma$. In the particle-number-conserving case, each free factor has spectral norm $\|\mathrm{e}^{-\Delta\tau K_0}\|_2=\mathrm{e}^{-\Delta\tau\epsilon_{\min}}<1$ and each field factor is unitary ($\|U_\ell\|_2=1$), so $\|\mathcal{B}(\phi)\|_2\le\mathrm{e}^{-\beta\epsilon_{\min}}<1$ uniformly for all real $\phi$; hence $|\det[I_N-\mathcal{B}(\phi)]|\ge(1-\mathrm{e}^{-\beta\epsilon_{\min}})^N>0$ and $\|(I_N-\mathcal{B}(\phi))^{-1}\|_2\le(1-\mathrm{e}^{-\beta\epsilon_{\min}})^{-1}$ uniformly across all configurations. In the general paired (Nambu) case, each anti-Hermitian coupling $\hat V_\gamma=-\frac{1}{2}\hat\chi^\mathsf{T} S_\gamma\hat\chi+\xi_\gamma$ (with symmetric $S_\gamma=\Omega A_\gamma$) obeys $\hat V_\gamma^\dagger=-\hat V_\gamma$, forcing $\xi_\gamma\in\mathrm{i}\mathbb{R}$ so that $\operatorname{Re}\sum_\ell\xi_\ell(\phi_\ell)=L_\tau\xi_0$ is independent of $\phi$. Taking the modulus of the squared trace identity $W(\phi)^2(-1)^N\det[I_{2N}-\mathcal{M}(\phi)]=\exp[2\sum_\ell\xi_\ell(\phi_\ell)]$ together with $|W(\phi)|\le W_{\max}$ gives the uniform lower bound
>
> $$
> \left|\det\bigl[I_{2N}-\mathcal{M}(\phi)\bigr]\right|
>     =\frac{\mathrm{e}^{2L_\tau\xi_0}}{|W(\phi)|^2}
>     \ge\frac{\mathrm{e}^{2L_\tau\xi_0}}{W_{\max}^2}>0
>     \qquad (\forall\phi). \tag{S98}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ By cyclicity of the trace, the same uniform lower bound holds for $\det[I_{2N}-\mathcal{M}_\ell(\phi)]$ at every slice $\ell$. Meanwhile, submultiplicativity bounds the propagation matrix at most exponentially in the fields, $\|\mathcal{M}_\ell(\phi)\|_2\le\exp\!\left(L_\tau\|A_0\|_2+\sum_{\gamma,\ell'}|\phi_{\gamma\ell'}|\|A_\gamma\|_2\right)$. Applying Cramer's rule, $G_\ell(\phi)=(I_{2N}-\mathcal{M}_\ell(\phi))^{-1}\Omega=\operatorname{adj}[I_{2N}-\mathcal{M}_\ell(\phi)]\Omega/\det[I_{2N}-\mathcal{M}_\ell(\phi)]$, and using Eq. (S98) shows that every Green-function entry—and hence every fixed-order Wick-contracted observable estimator $\mathcal{O}(\phi)$—grows at most exponentially in $\sum_{\gamma,\ell'}|\phi_{\gamma\ell'}|$. Because $|W(\phi)|\le W_{\max}$ while $P_{\mathrm{HS}}(\phi)=\prod_{\gamma,\ell'}(2\pi)^{-1/2}\mathrm{e}^{-\phi_{\gamma\ell'}^2/2}$ decays as a Gaussian, the second moment satisfies
>
> $$
> \int\mathcal{D}\phi\,P_{\mathrm{HS}}(\phi)\,|W(\phi)|\,|\mathcal{O}(\phi)|^2<\infty, \tag{S99}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ eliminating both determinant-pole divergences and the infinite-variance problem for all polynomial observables.

### IV.B. Single-channel Hermiticity eliminates mixed quadratic operators

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ We now show that whenever a single channel $\hat H_{{\mathrm{int}},\gamma}=-\frac{1}{2\Delta\tau}\hat V_\gamma^2$ is Hermitian, the quadratic operator $\hat V_\gamma$ cannot mix non-scalar Hermitian and anti-Hermitian parts. Decompose any $\hat V_\gamma$ uniquely into its Hermitian and anti-Hermitian parts,
>
> $$
> \hat V_\gamma=\hat A+\mathrm{i}\hat B,
>     \qquad
>     \hat A=\frac{\hat V_\gamma+\hat V_\gamma^\dagger}{2},
>     \qquad
>     \hat B=\frac{\hat V_\gamma-\hat V_\gamma^\dagger}{2\mathrm{i}}, \tag{S100}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ where $\hat A^\dagger=\hat A$ and $\hat B^\dagger=\hat B$ are both Hermitian quadratic operators. Squaring $\hat V_\gamma$ yields
>
> $$
> \hat V_\gamma^2=(\hat A^2-\hat B^2)+\mathrm{i}(\hat A\hat B+\hat B\hat A),
>     \qquad
>     (\hat V_\gamma^2)^\dagger=(\hat A^2-\hat B^2)-\mathrm{i}(\hat A\hat B+\hat B\hat A). \tag{S101}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Hence $(\hat V_\gamma^2)^\dagger=\hat V_\gamma^2$ is equivalent to
>
> $$
> \hat A\hat B+\hat B\hat A=0. \tag{S102}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Evaluate Eq. (S102) in normalized coherent states $|\psi_{Rz}\rangle$ ($\hat a_j|\psi_{Rz}\rangle=Rz_j|\psi_{Rz}\rangle$, with $z\in\mathbb{C}^N$ and $R>0$). Putting $\hat A$ and $\hat B$ into normal order gives $\langle \psi_z|\hat A|\psi_z\rangle=A_2(z)+c_A$ and $\langle \psi_z|\hat B|\psi_z\rangle=B_2(z)+c_B$, where $A_2(z)$ and $B_2(z)$ are real homogeneous quadratic functions of $(z,\overline z)$ and $c_A,c_B\in\mathbb{R}$. When the product $\hat A\hat B$ is brought to normal order, the quartic term is simply the normal-ordered product of the quadratic parts of $\hat A$ and $\hat B$, whose expectation in $|\psi_{Rz}\rangle$ is $R^4A_2(z)B_2(z)$; all terms generated by commuting $\hat a_i$ past $\hat a_j^+$ contain at most two operators and grow at most as $O(R^2)$. Equation (S102) therefore gives
>
> $$
> 0=\langle \psi_{Rz}|(\hat A\hat B+\hat B\hat A)|\psi_{Rz}\rangle
>      =2R^4A_2(z)B_2(z)+O(R^2). \tag{S103}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Dividing by $2R^4$ and taking $R\to\infty$ yields
>
> $$
> A_2(z)\,B_2(z)=0
>     \qquad (\forall z\in\mathbb{C}^N). \tag{S104}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ If the quadratic part of $\hat A$ is nonzero ($A_2\not\equiv0$), there exists $z_0\in\mathbb{C}^N$ with $A_2(z_0)\ne0$. By continuity, $A_2(z)\ne0$ throughout an open neighborhood of $z_0$, which forces $B_2(z)=0$ on that entire open neighborhood. A quadratic polynomial vanishing on a nonempty open set must vanish identically, so $B_2\equiv0$ and $\hat B=c_B$ is a real scalar. Substituting $\hat B=c_B$ back into Eq. (S102) gives $2c_B\hat A=0$; since $\hat A\ne0$, we must have $c_B=0$ and hence $\hat B=0$, so $\hat V_\gamma=\hat A$ is strictly Hermitian. By symmetry, if $B_2\not\equiv0$, then $\hat A=0$ and $\hat V_\gamma=\mathrm{i}\hat B$ is strictly anti-Hermitian.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Consequently, every non-scalar Hermitian channel takes the square form $\hat H_{{\mathrm{int}},\gamma}=g_\gamma\hat O_\gamma^2$ with a Hermitian quadratic operator $\hat O_\gamma=\hat O_\gamma^\dagger$: repulsive channels ($g_\gamma>0$) give strictly anti-Hermitian $\hat V_\gamma=\mathrm{i}\sqrt{2\Delta\tau g_\gamma}\,\hat O_\gamma$, whereas attractive channels ($g_\gamma<0$) give strictly Hermitian $\hat V_\gamma=\sqrt{-2\Delta\tau g_\gamma}\,\hat O_\gamma$.

### IV.C. Divergence of any non-scalar Hermitian channel

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ To complete the necessity proof of Theorem 1, assume condition (i) holds and suppose one non-scalar channel has a Hermitian operator $\hat V=\hat V^\dagger$ (corresponding to $g_\gamma<0$). Because the real Gaussian fields $\phi_{\gamma\ell}\in\mathbb{R}$ are independent across channels and slices, we choose the configuration in which every auxiliary field vanishes except the field $\phi\in\mathbb{R}$ of this Hermitian channel on the last slice $\ell=L_\tau$. All other HS factors reduce to the identity, and the $L_\tau$ free factors combine into $\mathrm{e}^{-\beta\hat H_0}$, leaving
>
> $$
> \hat U(\phi)=\mathrm{e}^{-\beta\hat H_0}\mathrm{e}^{\phi\hat V}. \tag{S105}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ *Number-conserving case.* Write $\hat H_0=\hat{\boldsymbol{a}}^+K_0\hat{\boldsymbol{a}}+c_0$ with positive-definite $K_0=K_0^\dagger\succ0$, and $\hat V=\hat{\boldsymbol{a}}^+V\hat{\boldsymbol{a}}+c_1$ with nonzero Hermitian $V=V^\dagger\ne0$ (real scalars only contribute positive prefactors). The single-particle propagation matrix is $\mathcal{B}(\phi)=\mathrm{e}^{-\beta K_0}\mathrm{e}^{\phi V}$, which is similar to the positive-definite Hermitian matrix
>
> $$
> H(\phi)=\mathrm{e}^{\beta K_0/2}\mathcal{B}(\phi)\mathrm{e}^{-\beta K_0/2}
>            =\mathrm{e}^{-\beta K_0/2}\mathrm{e}^{\phi V}\mathrm{e}^{-\beta K_0/2}. \tag{S106}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Thus all eigenvalues of $\mathcal{B}(\phi)$ are positive real numbers. Because $V=V^\dagger\ne0$, it has a nonzero real eigenvalue $\nu\ne0$ with unit eigenvector $u$ ($Vu=\nu u$). Testing $H(\phi)$ on the vector $w=\mathrm{e}^{\beta K_0/2}u$ cancels the factors $\mathrm{e}^{\pm\beta K_0/2}$ in the numerator and gives
>
> $$
> \lambda_{\max}\bigl(\mathcal{B}(\phi)\bigr)
>     =\lambda_{\max}\bigl(H(\phi)\bigr)
>     \ge\frac{w^\dagger H(\phi)w}{w^\dagger w}
>     =\frac{u^\dagger\mathrm{e}^{\phi V}u}{u^\dagger\mathrm{e}^{\beta K_0}u}
>     =\frac{\mathrm{e}^{\phi\nu}}{u^\dagger\mathrm{e}^{\beta K_0}u}. \tag{S107}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Because $u^\dagger\mathrm{e}^{\beta K_0}u>0$ is independent of $\phi$, choosing the sign of $\phi$ so that $\phi\nu>0$ and taking $|\phi|$ sufficiently large yields $\lambda_{\max}(\mathcal{B}(\phi))>1$, causing the bosonic occupation sum to diverge.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ *General paired case.* Diagonalize $\hat H_0$ as in Eq. (S94) with $\epsilon_j>0$. If $\hat U(\phi)=\mathrm{e}^{-\beta\hat H_0}\mathrm{e}^{\phi\hat V}$ were trace-class, its diagonal sum in the orthonormal energy eigenbasis $\{|a\rangle\}$ of $\hat H_0$ ($\hat H_0|a\rangle=E_a|a\rangle$) would be finite. Each diagonal element is positive and equals the corresponding diagonal element of the positive Hermitian operator $\hat T(\phi)=\mathrm{e}^{-\beta\hat H_0/2}\mathrm{e}^{\phi\hat V}\mathrm{e}^{-\beta\hat H_0/2}$,
>
> $$
> \sum_a\langle a|\mathrm{e}^{-\beta\hat H_0}\mathrm{e}^{\phi\hat V}|a\rangle
>     =\sum_a\mathrm{e}^{-\beta E_a}\langle a|\mathrm{e}^{\phi\hat V}|a\rangle
>     =\operatorname{Tr}\,\hat T(\phi). \tag{S108}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ The trace of a positive operator bounds its expectation value in any normalized state $|\Phi\rangle/\|\Phi\|$. Take a normalized coherent state $|\psi_z\rangle$ of the normal modes $\hat\beta_j$ ($\hat\beta_j|\psi_z\rangle=z_j|\psi_z\rangle$) and choose $|\Phi\rangle=\mathrm{e}^{\beta\hat H_0/2}|\psi_z\rangle$. Expanding $|\psi_z\rangle$ in the normal-mode occupation basis shows that $|\Phi\rangle$ has finite norm squared for every $z\in\mathbb{C}^N$,
>
> $$
> \begin{aligned}
>     \langle\Phi|\Phi\rangle
>     &=\langle \psi_z|\mathrm{e}^{\beta\hat H_0}|\psi_z\rangle
>      =\mathrm{e}^{\beta E_0}\prod_{j=1}^{N}
>       \left(\mathrm{e}^{-|z_j|^2}\sum_{n=0}^{\infty}\frac{(\mathrm{e}^{\beta\epsilon_j}|z_j|^2)^n}{n!}\right)\\
>     &=\mathrm{e}^{\beta E_0}\exp\!\left[\sum_{j=1}^{N}(\mathrm{e}^{\beta\epsilon_j}-1)|z_j|^2\right]<\infty.
> \end{aligned} \tag{S109}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Substituting $|\Phi\rangle=\mathrm{e}^{\beta\hat H_0/2}|\psi_z\rangle$ into $\operatorname{Tr}\,\hat T(\phi)\ge\langle \Phi|\hat T(\phi)|\Phi\rangle/\langle\Phi|\Phi\rangle$ cancels the factors $\mathrm{e}^{\pm\beta\hat H_0/2}$ in the numerator, and convexity of the real exponential $x\mapsto\mathrm{e}^{\phi x}$ for the Hermitian operator $\hat V$ yields $\langle \psi_z|\mathrm{e}^{\phi\hat V}|\psi_z\rangle\ge\exp(\phi\langle \psi_z|\hat V|\psi_z\rangle)$. Combining these inequalities gives
>
> $$
> \operatorname{Tr}\,\hat T(\phi)
>     \ge\frac{\langle \psi_z|\mathrm{e}^{\phi\hat V}|\psi_z\rangle}{\langle \psi_z|\mathrm{e}^{\beta\hat H_0}|\psi_z\rangle}
>     \ge\mathrm{e}^{-\beta E_0+\phi c'}
>       \exp\!\left[\phi V_2(z)-\sum_{j=1}^{N}(\mathrm{e}^{\beta\epsilon_j}-1)|z_j|^2\right], \tag{S110}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ where $\langle \psi_z|\hat V|\psi_z\rangle=V_2(z)+c'$ after normal ordering $\hat V$ in the $\hat\beta_j$ basis. Because $\hat V$ is a non-scalar quadratic operator, the real homogeneous quadratic function $V_2(z)$ does not vanish identically. Choose a fixed vector $w\in\mathbb{C}^N$ with $V_2(w)\ne0$, set $z=Rw$ ($R>0$), and fix a finite real field $\phi$ such that
>
> $$
> \phi V_2(w)>\sum_{j=1}^{N}(\mathrm{e}^{\beta\epsilon_j}-1)|w_j|^2. \tag{S111}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Letting $R\to\infty$ sends the right-hand side of Eq. (S110) to $+\infty$, proving that $\hat U(\phi)$ is not trace-class. Thus every non-scalar channel must satisfy $\hat V_\gamma^\dagger=-\hat V_\gamma$, completing the proof of Theorem 1.

---

## V. Proof of the sign-problem-free criterion

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ We now prove Theorem 2 of the main text: when $\hat H$ in Eq. (1) satisfies $g_\gamma>0$ for all channels (so Theorem 1 guarantees trace convergence) and all slices $\hat h_\ell(\phi_\ell)$ share a physical antiunitary time-reversal symmetry $\Theta$ with $\Theta^2=\pm I$, the configuration weight $W(\phi)$ is real and strictly positive for every real auxiliary-field configuration, making the BAFQMC simulation sign-problem-free. More generally, the same proof applies to any continuous HS family whose bosonic trace converges absolutely along the scaled path $s\phi$ ($0\le s\le1$) from a positive zero-field weight $W(0)>0$.

### V.A. Number-conserving case

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ For particle-number-conserving slices $\hat h_\ell(\phi_\ell)=\hat{\boldsymbol{a}}^+B_\ell(\phi_\ell)\hat{\boldsymbol{a}}$, the propagation matrix and weight are $\mathcal{B}(\phi)=\mathrm{e}^{B_1(\phi_1)}\cdots\mathrm{e}^{B_L(\phi_L)}$ and $W(\phi)=\det[I_N-\mathcal{B}(\phi)]^{-1}$ (omitting real scalar terms allowed by TRS, which contribute positive exponential factors).
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ First, absolute convergence of the bosonic trace requires every eigenvalue $\lambda$ of $\mathcal{B}(\phi)$ to satisfy $|\lambda|<1$, so that the geometric series $\sum_{n=0}^{\infty}\lambda^n=(1-\lambda)^{-1}$ converges for each mode. Every real eigenvalue of $\mathcal{B}(\phi)$ therefore obeys
>
> $$
> -1<\lambda<1,
>     \qquad 1-\lambda>0. \tag{S112}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Next, let $\Theta(\hat{\boldsymbol{a}})=U\hat{\boldsymbol{a}}$ with unitary $U$ be a shared TRS of all slices, with $\Theta^2=\pm I$ (i.e., $\overline UU=\pm I_N$). Slice invariance $U^\dagger\overline{B_\ell}U=B_\ell$ passes directly to the ordered product,
>
> $$
> U^\dagger\overline{\mathcal{B}(\phi)}U=\mathcal{B}(\phi), \tag{S113}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ because complex conjugation preserves the order of matrix multiplication. Thus $\mathcal{B}(\phi)$ and $\overline{\mathcal{B}(\phi)}$ are similar and share the same spectrum with the same algebraic multiplicities. Every nonreal eigenvalue $\lambda$ is therefore paired with its complex conjugate $\overline\lambda$, contributing
>
> $$
> (1-\lambda)(1-\overline\lambda)=|1-\lambda|^2>0. \tag{S114}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Collecting the real eigenvalues and nonreal conjugate pairs gives
>
> $$
> \det[I_N-\mathcal{B}(\phi)]
>     =\prod_{\lambda\in\mathbb{R}}(1-\lambda)
>      \prod_{\operatorname{Im}\lambda>0}|1-\lambda|^2>0,
>     \qquad
>     W(\phi)=\det[I_N-\mathcal{B}(\phi)]^{-1}>0, \tag{S115}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ with eigenvalues counted according to algebraic multiplicity. Because trace convergence already makes $1-\lambda>0$ for every real eigenvalue, Kramers degeneracy is unnecessary, and both $\Theta^2=+I$ and $\Theta^2=-I$ establish strict positivity for every convergent configuration.

### V.B. General paired (Nambu) case

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ When pairing terms are present, each slice is written in the Nambu representation of Sec. III A,
>
> $$
> \hat h_\ell(\phi_\ell)=-\frac{1}{2}\hat\chi^\mathsf{T}\Omega A_\ell(\phi_\ell)\hat\chi+\xi_\ell(\phi_\ell),
>     \qquad
>     \mathcal{M}(\phi)=\mathrm{e}^{A_1(\phi_1)}\cdots\mathrm{e}^{A_L(\phi_L)}, \tag{S116}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ and the convergent Gaussian trace is given by Eq. (S57),
>
> $$
> W(\phi)=\exp\!\left[\sum_{\ell=1}^{L}\xi_\ell(\phi_\ell)\right]
>             \bigl[(-1)^N\det(I_{2N}-\mathcal{M}(\phi))\bigr]^{-1/2}. \tag{S117}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Given a target real auxiliary-field configuration $\phi$, scale all auxiliary fields continuously from zero along
>
> $$
> \phi\longmapsto s\phi,
>     \qquad 0\le s\le1, \tag{S118}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ where $s=0$ is the zero-field free thermal partition function $W(0)=\operatorname{Tr}\,\mathrm{e}^{-\beta\hat H_0}>0$. Under Theorem 1, the bosonic trace converges absolutely for every real configuration and thus at every point along Eq. (S118).
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ A physical antiunitary TRS $\Theta(\hat\chi)=U\hat\chi$ complex-conjugates numerical coefficients, preserves the bosonic commutators and Hermitian-conjugation relation, and leaves every slice invariant along the path:
>
> $$
> U^\mathsf{T}\Omega U=\Omega,\qquad
>     C\overline U C=U,\qquad
>     U^{-1}\overline{A_\ell(s\phi_\ell)}U=A_\ell(s\phi_\ell),\qquad
>     \xi_\ell(s\phi_\ell)\in\mathbb{R},
>     \qquad
>     C=\begin{pmatrix}0&I_N\\I_N&0\end{pmatrix}, \tag{S119}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ with $\overline UU=\pm I_{2N}$ corresponding to $\Theta^2=\pm I$. The proof proceeds in three steps, none of which depends on the sign of $\Theta^2$.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ *1. Reality of the determinant.* Applying Eq. (S119) to each matrix exponential cancels adjacent factors of $U$ and $U^{-1}$, yielding
>
> $$
> U^{-1}\overline{\mathcal{M}(s\phi)}U=\mathcal{M}(s\phi). \tag{S120}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Similarity preserves determinants, so
>
> $$
> \overline{\det[I_{2N}-\mathcal{M}(s\phi)]}
>     =\det[I_{2N}-\overline{\mathcal{M}(s\phi)}]
>     =\det[I_{2N}-U^{-1}\overline{\mathcal{M}(s\phi)}U]
>     =\det[I_{2N}-\mathcal{M}(s\phi)]. \tag{S121}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Thus $(-1)^N\det[I_{2N}-\mathcal{M}(s\phi)]$ is real throughout $0\le s\le1$, while $\xi_\ell(s\phi_\ell)\in\mathbb{R}$ ensures $\exp\!\left[\sum_{\ell=1}^{L}\xi_\ell(s\phi_\ell)\right]>0$.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ *2. Exclusion of zeros.* Squaring Eq. (S117) and rearranging gives
>
> $$
> W(s\phi)^2\,(-1)^N\det[I_{2N}-\mathcal{M}(s\phi)]
>     =\exp\!\left[2\sum_{\ell=1}^{L}\xi_\ell(s\phi_\ell)\right]>0. \tag{S122}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ The right-hand side is finite and strictly positive. Because trace convergence guarantees that $W(s\phi)$ is finite at every $s\in[0,1]$, the determinant cannot vanish anywhere on the path,
>
> $$
> \det[I_{2N}-\mathcal{M}(s\phi)]\ne0
>     \qquad (0\le s\le1). \tag{S123}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ At the starting point $s=0$, $W(0)>0$ together with Eq. (S122) implies $(-1)^N\det[I_{2N}-\mathcal{M}(0)]>0$. Since $A_\ell(s\phi_\ell)$ depends continuously on $s$, the real function $(-1)^N\det[I_{2N}-\mathcal{M}(s\phi)]$ is continuous and never crosses zero, so it stays strictly positive along the entire path:
>
> $$
> (-1)^N\det[I_{2N}-\mathcal{M}(s\phi)]>0
>     \qquad (0\le s\le1). \tag{S124}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ *3. Continuity fixes the positive square-root branch.* A convergent bosonic Gaussian trace depends continuously on the evolution parameters because the positive-definite quadratic form controlling decay in its Gaussian integral remains uniformly bounded below in a neighborhood of any convergent point, providing a common integrable dominating function. By Eq. (S124), the two square-root branches of Eq. (S117) remain a strictly positive real number and a strictly negative real number that never meet along $0\le s\le1$. The reference condition $W(0)>0$ selects the positive branch at $s=0$, so continuity forces $W(s\phi)$ to remain on the positive branch up to $s=1$:
>
> $$
> W(\phi)
>     =\frac{\exp\!\left[\sum_{\ell=1}^{L}\xi_\ell(\phi_\ell)\right]}
>           {\sqrt{(-1)^N\det[I_{2N}-\mathcal{M}(\phi)]}}
>     \gt 0, \tag{S125}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ with the positive square root. This completes the proof of Theorem 2.

### V.C. Necessity of TRS, comparison with fermionic AFQMC, and special cases

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Time-reversal symmetry cannot be omitted: without TRS, trace convergence alone allows complex weights even when $W(0)>0$. A single number-conserving mode with
>
> $$
> \mathcal{B}(\phi)=\mathrm{e}^{-\epsilon+\mathrm{i}\phi},
>     \qquad \epsilon>0,\quad \phi\in\mathbb{R},
>     \qquad
>     W(\phi)=\frac{1}{1-\mathrm{e}^{-\epsilon+\mathrm{i}\phi}}, \tag{S126}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ satisfies $|\mathcal{B}(\phi)|=\mathrm{e}^{-\epsilon}<1$ for all $\phi\in\mathbb{R}$ (so the occupation sum converges absolutely everywhere) and $W(0)=(1-\mathrm{e}^{-\epsilon})^{-1}>0$, yet at $\phi=\pi/2$ yields $W(\pi/2)=(1+\mathrm{i}\mathrm{e}^{-\epsilon})/(1+\mathrm{e}^{-2\epsilon})$, which has a nonzero imaginary part.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ It is illuminating to contrast Theorem 2 with the TRS classification of sign-problem-free fermionic AFQMC in the general paired (Majorana/Nambu) representation [27], as summarized in Table S1. For fermions, the Gaussian trace yields a determinant $\det[I_N+\mathcal{B}(\phi)]$ (or a Pfaffian when pairing is present), which can vanish continuously and change sign as the auxiliary fields vary. Guaranteeing sign-problem-free weights in general paired fermionic systems therefore requires at least two pairwise anticommuting TRSs, selecting the Kramers class $\{-,-\}$ (where the product $Q=\Theta_1\Theta_2$ enforces particle-number conservation, recovering the single-$\Theta^2=-I$ Kramers criterion [25]) and the Majorana class $\{+,-\}$, while $\{+\}$, $\{-\}$, $\{+,+\}$, and $\{+,+,+\}$ remain sign-problematic [27]. For bosons, once trace convergence (Theorem 1) holds, the Gaussian trace involves the *inverse* determinant, so the determinant cannot vanish without the trace diverging. Consequently, any single shared TRS of either sign ($\{+\}$ or $\{-\}$, i.e., $\Theta^2=\pm I$) already suffices to enforce strictly positive weights, making every symmetry class with $n\ge1$ TRSs sign-problem-free.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ **TABLE S1. Comparison of time-reversal symmetry classes for sign-problem-free bosonic and fermionic AFQMC in the general paired (Nambu/Majorana) representation.** Each sign denotes $\Theta_a^2=\pm I$ for pairwise anticommuting TRSs shared by all imaginary-time slices. In trace-convergent BAFQMC (Theorems 1 and 2), a single TRS of either sign ($\{+\}$ or $\{-\}$) already guarantees strictly positive weights, rendering all classes with $n\ge1$ TRSs sign-problem-free. By contrast, in general paired fermionic AFQMC [27], guaranteeing sign-problem-free weights requires at least two anticommuting TRSs (the Kramers class $\{-,-\}$ or the Majorana class $\{+,-\}$); unlisted fermionic classes admit negative weights.

| No. of TRS | Bosonic sign-free classes (convergent) | Fermionic sign-free classes |
| :---: | :---: | :---: |
| 0 | None | None |
| 1 | **All: $\{+\}$, $\{-\}$ (Theorem 2)** | None |
| 2 | All: $\{+,+\}$, $\{+,-\}$, $\{-,-\}$ | **$\{-,-\}$ = Kramers class**<br>**$\{+,-\}$ = Majorana class** |
| 3 | All | $\{+,+,-\}$, $\{+,-,-\}$, $\{-,-,-\}$ |
| $\ge 4$ | All | All |

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ We note that when additional symmetries are present, positivity can also be read off directly at a fixed convergent configuration without invoking the zero-field path (S118). Two notable examples occur in our models below: (i) in a particle-number-conserving system with a Kramers TRS ($\Theta^2=-I$), every real eigenvalue is Kramers-degenerate, so $W(\phi)=\prod_{\mathrm{pairs}}|1-\lambda|^{-2}>0$ directly [25]; and (ii) when a conserved unitary involution $P$ ($P^2=I$) splits the system into two decoupled bosonic sectors exchanged by an anticommuting TRS $\Theta_1$ ($P\Theta_1=-\Theta_1P$, realized by two anticommuting TRSs with $\Theta_1^2=+I,\ \Theta_2^2=-I$ and $P=\Theta_1\Theta_2$), the two sector weights satisfy $W_-=\overline{W_+}$, yielding $W(\phi)=W_+W_-=|W_+|^2>0$ directly [27]. Theorem 2 unifies and generalizes these cases by showing that, under trace convergence, a shared TRS of either sign ($\Theta^2=\pm I$) already suffices even when pairing couples the modes without leaving a decoupled sector or Kramers degeneracy.

---

## VI. Unified contraction-semigroup formulation

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ The trace-convergence condition (Theorem 1) and the time-reversal sign-problem-free condition (Theorem 2) admit a compact unified formulation in the language of contraction semigroups [90]. In this section we show that requiring the slice propagators to lie inside a TRS-invariant bosonic contraction semigroup furnishes a single sufficient condition guaranteeing both absolute trace convergence and strictly positive weights.

### VI.A. Physical metric and contraction semigroup

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ In the Nambu basis $\hat\chi=(\hat{\boldsymbol{a}},\hat{\boldsymbol{a}}^+)^\mathsf{T}$ of Sec. III A, the commutators between $\hat\chi$ and its Hermitian conjugate define the Hermitian *physical metric*
>
> $$
> [\hat\chi_\mu,\hat\chi_\nu^\dagger]=\eta_{\mu\nu},
>     \qquad
>     \eta=\begin{pmatrix}I_N & 0\\ 0 & -I_N\end{pmatrix},
>     \qquad
>     \eta^\dagger=\eta,\quad \eta^2=I_{2N}. \tag{S127}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Using $\Omega=\left(\begin{smallmatrix}0&I_N\\-I_N&0\end{smallmatrix}\right)$ and the conjugation matrix $C=\left(\begin{smallmatrix}0&I_N\\I_N&0\end{smallmatrix}\right)$ satisfying $(\hat\chi_\mu)^\dagger=(C\hat\chi)_\mu$, direct multiplication gives $\Omega C=\eta$ and $C\Omega=-\eta$.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ A $2N\times2N$ symplectic propagation matrix $M$ ($M^\mathsf{T}\Omega M=\Omega$) belongs to the *contraction semigroup* of $\eta$ if
>
> $$
> M^\dagger\eta M\preceq\eta, \tag{S128}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ and to its *strict interior* if $M^\dagger\eta M\prec\eta$. This condition is closed under matrix multiplication: for any two matrices $M_1,M_2$ satisfying Eq. (S128),
>
> $$
> (M_1M_2)^\dagger\eta(M_1M_2)-\eta
>     =M_2^\dagger(M_1^\dagger\eta M_1-\eta)M_2+(M_2^\dagger\eta M_2-\eta)\preceq0. \tag{S129}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Because every symplectic matrix is invertible, if all slice factors satisfy $M_\ell^\dagger\eta M_\ell\preceq\eta$ and at least one slice is strictly contracting ($M_\ell^\dagger\eta M_\ell\prec\eta$), the full ordered product $\mathcal{M}(\phi)=\mathrm{e}^{A_1(\phi_1)}\cdots\mathrm{e}^{A_L(\phi_L)}$ lies in the strict interior, $\mathcal{M}(\phi)^\dagger\eta\mathcal{M}(\phi)\prec\eta$. At the generator level, differentiating $\mathrm{e}^{tA^\dagger}\eta\mathrm{e}^{tA}$ with respect to $t\ge0$ gives $\frac{\mathrm{d}}{\mathrm{d} t}(\mathrm{e}^{tA^\dagger}\eta\mathrm{e}^{tA})=\mathrm{e}^{tA^\dagger}(A^\dagger\eta+\eta A)\mathrm{e}^{tA}$, so a sufficient condition for $\mathrm{e}^A$ to belong to the contraction semigroup (or its strict interior) is
>
> $$
> A^\dagger\eta+\eta A\preceq0
>     \qquad
>     (\text{strictly contracting if } A^\dagger\eta+\eta A\prec0). \tag{S130}
> $$

### VI.B. Strict contraction implies trace convergence

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ We now show that any fixed-field Gaussian propagator $\hat U$ whose Nambu matrix $\mathcal{M}$ ($\hat\chi\hat U=\hat U\mathcal{M}\hat\chi$) lies in the strict interior, $\mathcal{M}^\dagger\eta\mathcal{M}\prec\eta$, is trace-class ($\operatorname{Tr}|\hat U|<\infty$).
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Although $\hat U$ is non-Hermitian in general, $\hat\rho=\hat U^\dagger\hat U$ is a positive Hermitian Gaussian operator. Taking the Hermitian conjugate of $\hat\chi\hat U=\hat U\mathcal{M}\hat\chi$ yields $\hat U^\dagger(C\hat\chi)=\overline{\mathcal{M}}(C\hat\chi)\hat U^\dagger$, or $\hat\chi\hat U^\dagger=\hat U^\dagger(C\overline{\mathcal{M}}^{-1}C)\hat\chi$. From $\mathcal{M}^\mathsf{T}\Omega\mathcal{M}=\Omega$ and $\Omega^2=-I_{2N}$ we have $\mathcal{M}^{-1}=-\Omega\mathcal{M}^\mathsf{T}\Omega$, so $\overline{\mathcal{M}}^{-1}=-\Omega\mathcal{M}^\dagger\Omega$ and
>
> $$
> C\overline{\mathcal{M}}^{-1}C=-C\Omega\mathcal{M}^\dagger\Omega C=\eta\mathcal{M}^\dagger\eta. \tag{S131}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Passing $\hat\chi$ through $\hat U^\dagger\hat U$ therefore gives
>
> $$
> \hat\chi(\hat U^\dagger\hat U)=(\hat U^\dagger\hat U)K\hat\chi,
>     \qquad
>     K=\eta\mathcal{M}^\dagger\eta\mathcal{M}. \tag{S132}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Since $\hat\rho=\hat\rho^\dagger$, the same conjugation relation implies $C\overline KC=K^{-1}$.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Set $P=\eta-\mathcal{M}^\dagger\eta\mathcal{M}\succ0$. Because $P$ is strictly positive definite, $W=P^{-1/2}$ is well defined and Hermitian, so $W\eta W$ is Hermitian and diagonalized by a unitary matrix $V$: $V^\dagger(W\eta W)V=D=\operatorname{diag}(d_1,\ldots,d_{2N})$. By Sylvester's law of inertia, $D$ has the same signature $(N,N)$ as $\eta$, so we order $d_1,\ldots,d_N>0$ and $d_{N+1},\ldots,d_{2N}<0$. Defining $T=WV|D|^{-1/2}$ gives simultaneously $T^\dagger\eta T=\eta$ and $T^\dagger PT=|D|^{-1}$, whence
>
> $$
> T^\dagger(\mathcal{M}^\dagger\eta\mathcal{M})T
>     =\eta-|D|^{-1}
>     =\operatorname{diag}\!\left(1-d_1^{-1},\ldots,1-d_N^{-1},\ -(1+|d_{N+1}|^{-1}),\ldots,-(1+|d_{2N}|^{-1})\right). \tag{S133}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Because $\mathcal{M}$ is invertible, $\mathcal{M}^\dagger\eta\mathcal{M}$ also has signature $(N,N)$. The last $N$ diagonal entries of Eq. (S133) are strictly negative ($<-1$), so all first $N$ entries must satisfy $0<\kappa_j\equiv1-d_j^{-1}<1$ ($j=1,\ldots,N$). Left-multiplying Eq. (S133) by $\eta$ and using $\eta T^\dagger=T^{-1}\eta$ shows that the first $N$ columns $v_1,\ldots,v_N$ of $T$ are eigenvectors of $K=\eta\mathcal{M}^\dagger\eta\mathcal{M}$ with eigenvalues $\kappa_j\in(0,1)$ and norms $v_i^\dagger\eta v_j=\delta_{ij}$. Applying $C\overline{(\cdot)}$ produces $w_j=C\overline{v_j}$ with $Kw_j=\kappa_j^{-1}w_j$ ($\kappa_j^{-1}>1$), $w_i^\dagger\eta w_j=-\delta_{ij}$, and $v_i^\dagger\eta w_j=0$ (as $\kappa_i<1<\kappa_j^{-1}$). Hence $T_{\mathrm{Bog}}=(v_1,\ldots,v_N,w_1,\ldots,w_N)$ satisfies $T_{\mathrm{Bog}}^\dagger\eta T_{\mathrm{Bog}}=\eta$, $C\overline{T_{\mathrm{Bog}}}C=T_{\mathrm{Bog}}$, and $T_{\mathrm{Bog}}^\mathsf{T}\Omega T_{\mathrm{Bog}}=\Omega$, defining a canonical Bogoliubov transformation to normal modes $\hat\beta_j$ with strictly positive excitation energies $E_j=-\frac{1}{2}\ln\kappa_j>0$. In this basis, $|\hat U|=(\hat U^\dagger\hat U)^{1/2}=c_0\,\mathrm{e}^{-\sum_{j=1}^{N}E_j(\hat\beta_j^+\hat\beta_j+1/2)}$ ($c_0>0$), which has a finite trace:
>
> $$
> \operatorname{Tr}|\hat U|=c_0\prod_{j=1}^{N}\frac{\mathrm{e}^{-E_j/2}}{1-\mathrm{e}^{-E_j}}<\infty. \tag{S134}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ In the particle-number-conserving case $\mathcal{M}=\operatorname{diag}(\mathcal{B},(\mathcal{B}^{-1})^\mathsf{T})$, the strict contraction condition $\mathcal{M}^\dagger\eta\mathcal{M}\prec\eta$ reduces directly to $\mathcal{B}^\dagger\mathcal{B}\prec I_N$, meaning that every singular value of $\mathcal{B}$ is strictly less than unity.

### VI.C. Unified sufficient condition for trace convergence and positivity

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Now combine the contraction semigroup with a shared physical antiunitary TRS $\Theta(\hat\chi)=U\hat\chi$ obeying Eq. (S119) ($\overline UU=\pm I_{2N}$, $U^\mathsf{T}\Omega U=\Omega$, $C\overline UC=U$). Note that $U$ automatically preserves the physical metric,
>
> $$
> U^\dagger\eta U=(CU^\mathsf{T} C)\eta U=-C(U^\mathsf{T}\Omega U)=-C\Omega=\eta. \tag{S135}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Suppose that for every auxiliary-field configuration $\phi$, each slice generator $(A_\ell(\phi_\ell),\xi_\ell(\phi_\ell))$ lies in the TRS-invariant contraction cone,
>
> $$
> A_\ell(\phi_\ell)^\dagger\eta+\eta A_\ell(\phi_\ell)\preceq0,
>     \qquad
>     U^{-1}\overline{A_\ell(\phi_\ell)}U=A_\ell(\phi_\ell),
>     \qquad
>     \xi_\ell(\phi_\ell)\in\mathbb{R}, \tag{S136}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ with at least one slice strictly contracting ($A_\ell^\dagger\eta+\eta A_\ell\prec0$), and that a positive thermal reference slice generator $A_0$ ($A_0^\dagger\eta+\eta A_0\prec0$, $U^{-1}\overline{A_0}U=A_0$, $W_{\mathrm{ref}}>0$, such as the zero-field free propagator $\mathrm{e}^{-\beta\hat H_0}$) belongs to the same cone. Because Eq. (S136) defines a convex cone of generators, the linear interpolation $A_\ell(s)=(1-s)A_0+sA_\ell(\phi_\ell)$ ($0\le s\le1$), which for standard HS decompositions reduces to scaling $\phi\mapsto s\phi$, keeps the full propagator $\mathcal{M}(s)$ strictly inside the TRS-invariant contraction semigroup for every $s\in[0,1]$. By Sec. VI B, $\operatorname{Tr}|\hat U(s)|<\infty$ throughout $0\le s\le1$, and the continuity argument of Sec. V B immediately establishes $W(\phi)=W(1)>0$ for both $\Theta^2=+I$ and $\Theta^2=-I$.

---

## VII. Benchmark models and numerical details

> [!WARNING]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ We use the triangular lattice with primitive vectors $\boldsymbol{a}_1=(1,0)$ and $\boldsymbol{a}_2=(1/2,\sqrt{3}/2)$, keeping $N_s=9$ sites with periodic boundary conditions. The two-flavor benchmark Hamiltonian is
>
> $$
> \begin{aligned}
>     \hat H={}&t\sum_{\langle ij\rangle}
>     \left(\hat b_i^+\hat b_j+\hat b_j^+\hat b_i
>     +\hat c_i^+\hat c_j+\hat c_j^+\hat c_i\right)
>     -\sum_i\left(\Delta\hat b_i^+\hat c_i^+ +\Delta^*\hat b_i\hat c_i\right)\\
>     &+U\sum_i(\hat n_{b,i}-\hat n_{c,i})^2,
> \end{aligned} \tag{S137}
> $$
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ where $t>0$, $\hat n_{b,i}=\hat b_i^+\hat b_i$, and $\hat n_{c,i}=\hat c_i^+\hat c_i$. We sample $\hat H-\mu\hat N$ in the grand-canonical ensemble, with $\hat N=\sum_i(\hat n_{b,i}+\hat n_{c,i})$. The relative-density interaction is decoupled by Eq. (S5).

For all benchmarks, we measure the density $\rho=\langle\hat N\rangle/N_s$, the energy $E=\langle\hat H\rangle$ excluding the chemical-potential term, and the superfluid and density-wave structure factors at $K=(4\pi/3,0)$. We plot the energy as $-E$,

$$
S_{\mathrm{SF}}(K)=N_s^{-2}\sum_{ij}\mathrm{e}^{\mathrm{i} K\cdot(r_i-r_j)}
    \langle\hat b_i^+\hat b_j+\hat c_i^+\hat c_j\rangle, \tag{S138}
$$

$$
S_{\mathrm{DW}}(K)=N_s^{-2}\sum_{ij}\mathrm{e}^{\mathrm{i} K\cdot(r_i-r_j)}
    \langle(\hat n_{b,i}+\hat n_{c,i})(\hat n_{b,j}+\hat n_{c,j})\rangle. \tag{S139}
$$

Here $r_i$ is the position of site $i$.

> [!NOTE]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ We first consider the number-conserving benchmark, with $\Delta=0$. For each real auxiliary-field configuration, the two flavors experience complex-conjugate potentials, $v_{b,i\ell}=\mathrm{i}\alpha_1\varphi_{i\ell}$ and $v_{c,i\ell}=\overline{v_{b,i\ell}}$, while their hopping and chemical-potential terms are identical. Every slice is therefore invariant under both $\Theta=\mathrm{i}\sigma_y\mathcal{K}$ ($\Theta^2=-I$) and $\Theta=\sigma_x\mathcal{K}$ ($\Theta^2=+I$), so Theorem 2 guarantees $W(\phi)>0$. Physically, the fixed-field $b$ and $c$ evolutions are exact complex conjugates. Their configuration weights and equal-time Green functions obey $W_c=\overline{W_b}$ and $G_c=\overline{G_b}$, so the full weight factorizes directly as $W=W_bW_c=|W_b|^2>0$. We evaluate only the $b$-flavor propagation and reconstruct the $c$-flavor weight factor and Green function by complex conjugation. The repulsive relative-density benchmark in Fig. 2 uses $t=1$, $\beta=4$, $\Delta\tau=0.01$, and $\mu=-3.5$, with $U$ varied. The BAFQMC results agree with finite-temperature exact diagonalization within statistical errors for all observables.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ The paired benchmark in Fig. 2 uses $U=1$, $t=1$, $\beta=4$, $\Delta\tau=0.01$, and $\mu=-5$, with the pairing amplitude varied. The BAFQMC observables show quantitative agreement with finite-temperature exact diagonalization. Positivity is guaranteed by the $\Theta^2=+I$ antiunitary TRS $\Theta=\mathrm{e}^{-\mathrm{i}\theta}\sigma_x\mathcal{K}$ on the flavor doublet $(\hat b_i,\hat c_i)^\mathsf{T}$, defined explicitly by $\Theta(\mathrm{i})=-\mathrm{i}$, $\Theta(\hat b_i)=\mathrm{e}^{-\mathrm{i}\theta}\hat c_i$, $\Theta(\hat c_i)=\mathrm{e}^{-\mathrm{i}\theta}\hat b_i$, $\Theta(\hat b_i^+)=\mathrm{e}^{\mathrm{i}\theta}\hat c_i^+$, and $\Theta(\hat c_i^+)=\mathrm{e}^{\mathrm{i}\theta}\hat b_i^+$, where $\theta=\arg\Delta$ for $\Delta\ne0$ (and $\theta=0$ when $\Delta=0$). Antilinearity gives $\Theta^2(\hat b_i)=\mathrm{e}^{\mathrm{i}\theta}\mathrm{e}^{-\mathrm{i}\theta}\hat b_i=+\hat b_i$ and $\Theta^2(\hat c_i)=+\hat c_i$, so $\Theta^2=+I$. The pairing term transforms as $\Theta(\Delta\hat b_i^+\hat c_i^+)=\Delta^*\mathrm{e}^{2\mathrm{i}\theta}\hat b_i^+\hat c_i^+=\Delta\hat b_i^+\hat c_i^+$, while the hopping and chemical-potential terms are invariant and $\hat n_{b,i}-\hat n_{c,i}$ changes sign. Combined with the reversal of $\mathrm{i}$, the anti-Hermitian HS coupling $\mathrm{i}\alpha_1\varphi_{i\ell}(\hat n_{b,i}-\hat n_{c,i})$ is invariant on every slice. Together with the trace convergence established below, Theorem 2 guarantees $W(\phi)>0$ for every configuration.
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ For both benchmarks, with $U\ge0$ and either $\Delta=0$ or finite pairing, we verify the conditions of Theorem 1. Let $\hat K_0$ denote the hopping, pairing, and chemical-potential terms in $\hat H-\mu\hat N$. The triangular-lattice dispersion is $\epsilon_{\boldsymbol{k}}=t|1+\mathrm{e}^{\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{a}_1}+\mathrm{e}^{\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{a}_2}|^2-3t\ge-3t$. Thus $\mu<-3t-|\Delta|$ makes all Bogoliubov excitation energies $\omega_{\boldsymbol{k}}=\sqrt{(\epsilon_{\boldsymbol{k}}-\mu)^2-|\Delta|^2}$ strictly positive, yielding a finite free thermal trace for every $\Delta\tau>0$,
>
> $$
> \operatorname{Tr}\,\mathrm{e}^{-\Delta\tau\hat K_0}
>     =\prod_{\boldsymbol{k}}\frac{\mathrm{e}^{\Delta\tau(\epsilon_{\boldsymbol{k}}-\mu-\omega_{\boldsymbol{k}})}}
>     {(1-\mathrm{e}^{-\Delta\tau\omega_{\boldsymbol{k}}})^2}<\infty. \tag{S140}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Because $U\ge0$, the HS coupling $\mathrm{i}\sqrt{2\Delta\tau U}\sum_i\varphi_{i\ell}(\hat n_{b,i}-\hat n_{c,i})$ is anti-Hermitian and produces unitary slice factors. Theorem 1 (Eqs. (S96) and (S97)) therefore guarantees absolute trace convergence for every auxiliary-field configuration, with a bound independent of the fields at fixed $\Delta\tau$ and $L_\tau$. Both scans satisfy $\mu<-3t-|\Delta|$: the number-conserving scan uses $\mu=-3.5t$, and the paired scan uses $\mu=-5t$ with $0\le|\Delta|\le0.3t$. Together with Theorem 2, this establishes finite, strictly positive configuration weights for the reported benchmarks.
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ With the positivity and finiteness of every configuration established, we now give the simulation parameters and the details of the exact-diagonalization reference. Each parameter point uses $\Delta\tau=0.01$, giving $L_\tau=400$ slices at $\beta=4$. We perform $500$ warmup sweeps, followed by $10^5$ measurement sweeps with one measurement bin per sweep. Statistical errors are standard errors over ten blocks of $10^4$ bins. Local field proposals are uniform shifts in $[-0.75,0.75]$ for number-conserving runs and $[-0.5,0.5]$ for paired runs. We stabilize matrix products every $N_{\mathrm{wrap}}=10$ slices using Secs. II D and III E. The BAFQMC, ED, and benchmark implementations are available in Ref. [143].
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ Finite-temperature ED provides the reference values in Fig. 2. We construct the Hamiltonian matrices and diagonalize them with QuSpin [145], while the finite-temperature sums and observable estimators are implemented in our own wrapper. At $U=0$ and $\Delta=0$, we use the exact free-boson result. For the repulsive $U$ scan, we diagonalize separately in each total-particle-number sector and include sectors through $N_{\mathrm{tot}}=10$; the last-shell contributions to the plotted observables are below $10^{-4}$ relative to their accumulated values. For finite pairing, the ED basis imposes the local cutoffs $n_{b,i},n_{c,i}\le3$ and the total-particle cutoff $N_{\mathrm{tot}}\le4$, giving 7297 states at the largest pairing amplitude. At this endpoint, the thermal weight on the total-particle cutoff boundary is $1.1\times10^{-4}$, while that on the local-occupation boundary is below $4\times10^{-14}$.

---

## VIII. More sign-problem-free models as examples and applications

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ In this section, we explore three further physical applications of sign-problem-free BAFQMC under Theorems 1 and 2: the opposite-flux Hofstadter–Bose–Hubbard model associated with double-semion topological order and the intrinsic sign problem, pairing-induced chiral Bogoliubov bands on the kagome lattice, and flavor-singlet odd-parity pairing on the frustrated triangular lattice. Each construction verifies both the trace-convergence condition of Theorem 1 and a shared physical time-reversal symmetry for Theorem 2.

### VIII.A. Opposite-flux Hofstadter–Bose–Hubbard model

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Fractional quantum Hall states show how interacting bosons in synthetic magnetic fields can form topological quantum matter whose quasiparticles carry fractional particle number and obey exchange statistics intermediate between bosons and fermions. A fundamental obstacle to simulating such matter is that fractional statistics can enforce an *intrinsic sign problem*: no local change of basis can make all off-diagonal Hamiltonian matrix elements real and nonpositive [60, 63, 64]. A canonical example is *double-semion topological order*, formed by combining two bosonic Laughlin states with opposite chirality. Time reversal exchanges the two components, so their Hall responses cancel while their fractional statistics survive [136]. This coexistence of time-reversal symmetry and non-stoquasticity makes the opposite-flux Hofstadter–Bose–Hubbard model a particularly illuminating application of our framework.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Consider two bosonic components $b,c$ on a square lattice with nearest-neighbor hopping and onsite repulsion,
>
> $$
> \begin{aligned}
>     \hat H={}&-t\sum_{\langle ij\rangle}\left(
>        \mathrm{e}^{\mathrm{i} A_{ij}}\hat b_i^+\hat b_j
>        +\mathrm{e}^{-\mathrm{i} A_{ij}}\hat c_i^+\hat c_j+\mathrm{h.c.}\right)\\
>     &+\frac{U}{2}\sum_i\left[
>        \hat n_{b,i}(\hat n_{b,i}-1)
>        +\hat n_{c,i}(\hat n_{c,i}-1)\right]
>        +V\sum_i\hat n_{b,i}\hat n_{c,i}\\
>     &-\mu\sum_i(\hat n_{b,i}+\hat n_{c,i}),
> \end{aligned} \tag{S141}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ where $t,U>0$, $V\ge0$, and $A_{ij}=-A_{ji}$ is the real Peierls phase acquired by a $b$ boson hopping from $j$ to $i$. Each bond is counted once. Choosing $A_{(x+1,y),(x,y)}=0$ and $A_{(x,y+1),(x,y)}=\Phi x$ gives opposite uniform fluxes $\Phi$ and $-\Phi$ per plaquette for the two flavors, while $V$ couples their densities. This model has a direct cold-atom realization in which two atomic internal states act as synthetic layers: opposite-flux Hofstadter hopping has been implemented experimentally [134], bosonic fractional quantum Hall states have been realized with single-atom control [67], and the $V=0$ limit underlies proposed measurements of hidden topological order [135].
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ At $V=0$, the two components decouple, and at filling $\nu_b=\nu_c=1/2$ (one boson per two magnetic flux quanta in each layer) tensor-network and exact-diagonalization studies establish opposite-chirality bosonic Laughlin states [135, 136, 146–148]. Their elementary quasiholes behave as a semion and an antisemion, which together with their bosonic composite and the vacuum constitute double-semion topological order. In a world-line expansion, the two components can follow different loops enclosing different areas, so opposite fluxes do not cancel the phase of each configuration. More fundamentally, no local basis transformation can render a Hamiltonian hosting double-semion order stoquastic [60, 63]. On a torus, the two Laughlin layers produce four topologically degenerate ground states [136], and a Dehn twist acts on this manifold with topological-spin eigenvalues $\{1,1,\mathrm{i},-\mathrm{i}\}$. By contrast, for a local stoquastic Hamiltonian the same twist must be represented in a nonnegative ground-state basis by a permutation matrix [63]; any four-state permutation with eigenvalue $\mathrm{i}$ must have spectrum $\{1,\mathrm{i},-1,-\mathrm{i}\}$, contradicting the absence of $-1$ and ruling out local stoquasticity.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ To obtain a TRS-preserving HS decomposition, define the onsite pseudospin $\hat S_i^a=\frac{1}{2}(\hat b_i^+,\hat c_i^+)\sigma_a(\hat b_i,\hat c_i)^\mathsf{T}$, with $a=x,y,z$. The density interaction obeys the exact identity
>
> $$
> \hat H_{I,i}=(U+V)\bigl[(\hat S_i^x)^2+(\hat S_i^y)^2\bigr]
>       +2U(\hat S_i^z)^2
>       -(U+V/2)(\hat n_{b,i}+\hat n_{c,i}). \tag{S142}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ The linear term shifts the chemical potential to $\mu+U+V/2$. After Trotter decomposition into sites and pseudospin components, each positive square is decoupled as
>
> $$
> \mathrm{e}^{-\Delta\tau g_a(\hat S_i^a)^2}
>       =\int\frac{\mathrm{d}\phi_{ia}}{\sqrt{2\pi}}\,
>         \mathrm{e}^{-\phi_{ia}^2/2}
>         \mathrm{e}^{\mathrm{i}\sqrt{2\Delta\tau g_a}\,\phi_{ia}\hat S_i^a},
>     \quad g_x=g_y=U+V,\quad g_z=2U, \tag{S143}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ where the $\phi_{ia}$ are independent real Gaussian fields. On the flavor doublet, $\Theta=\mathrm{i}\sigma_y\mathcal{K}$ obeys $\Theta^2=-I$ and reverses every $\hat S_i^a$. Antiunitarity reverses the accompanying $\mathrm{i}$, so every HS factor preserves $\Theta$, as do the opposite-flux hopping and shifted chemical potential.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Let $\epsilon_{\min}$ be the lowest eigenvalue of the single-flavor hopping matrix. Choosing
>
> $$
> \mu+U+V/2<\epsilon_{\min} \tag{S144}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ ensures strictly positive single-particle excitation energies for the shifted hopping Hamiltonian, while all HS couplings in Eq. (S143) are anti-Hermitian ($g_a>0$). Theorems 1 and 2 therefore guarantee absolute trace convergence and strictly positive weights for every auxiliary-field configuration, independently of the magnetic flux $\Phi$. Since $\epsilon_{\min}\ge-4t$ on the square lattice, $\mu+U+V/2<-4t$ is a simple sufficient choice for any flux.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ This construction brings the distinction between local stoquasticity and sign-problem-free auxiliary-field QMC into sharp focus. Whereas existing SSE realizations of double-semion physics rely on specially engineered twisted quantum-double Hamiltonians [46], BAFQMC applies a general symmetry principle directly to the conventional complex hopping and onsite repulsion of the Hofstadter–Bose–Hubbard model. Within the convergent regime, BAFQMC provides unbiased, sign-problem-free access to the finite-temperature thermodynamics, intercomponent density correlations, and equilibrium current responses of this non-stoquastic lattice Hamiltonian, pointing toward systematic auxiliary-field routes for bosonic topological matter in synthetic gauge fields.

### VIII.B. Pairing-induced chiral bands

Pair creation with spatially varying phases provides a route to topological bosonic matter. On the kagome lattice, this mechanism yields Chern Bogoliubov bands and chiral edge modes in nonlinear bosonic systems and parametrically coupled photonic cavities [127, 128]. The same pairing structure supports topologically protected quantum-limited amplification and chiral transport [129], and has been realized experimentally in a bosonic Kitaev chain with chiral amplification [130]. We use this phase-winding mechanism to construct an interacting model in which a local interaction can mix the two conjugate chiral sectors.

Place bosons $\hat b_i$ and $\hat c_i$ on the sites of a kagome lattice, with sublattices $A,B,C$ labelled counterclockwise around an upward triangle. The pairing phases are $(\varphi_A,\varphi_B,\varphi_C)=(0,2\pi/3,4\pi/3)$, and $\varphi_i$ is the phase of the sublattice containing site $i$. Consider $\hat H=\hat H_0+\hat H_I$, with

$$
\begin{aligned}
\hat H_0={}&\omega_0\sum_i(\hat n_{b,i}+\hat n_{c,i})
       -t\sum_{\langle i,j\rangle}
       (\hat b_i^+\hat b_j+\hat b_j^+\hat b_i
        +\hat c_i^+\hat c_j+\hat c_j^+\hat c_i) \\
&-\frac{\Delta_{\mathrm{s}}}{2}\sum_i\left[
         \mathrm{e}^{\mathrm{i}\varphi_i}(\hat b_i^+)^2
        +\mathrm{e}^{-\mathrm{i}\varphi_i}(\hat c_i^+)^2
        +\mathrm{e}^{-\mathrm{i}\varphi_i}\hat b_i^2
        +\mathrm{e}^{\mathrm{i}\varphi_i}\hat c_i^2\right],
\end{aligned} \tag{S145}
$$

$$
\hat H_I=U\sum_i(\hat n_{b,i}-\hat n_{c,i})^2,
    \qquad U>0, \tag{S146}
$$

Here $\omega_0>0$ is the onsite energy, $t>0$ is the hopping amplitude, and $\Delta_{\mathrm{s}}>0$ is the pair-creation amplitude. Each nearest-neighbor bond is counted once. The onsite pairing creates two bosons of the same flavor, with a phase that winds in opposite directions for $b$ and $c$ around a triangle. At $U=0$, each flavor realizes the kagome squeezing model of Ref. [127] with onsite pair creation. The phase pattern opens gaps and produces Bogoliubov bands with nonzero Chern numbers. Complex conjugation reverses those Chern numbers, so the two flavors carry oppositely propagating edge modes. Chirality is thus resolved by flavor in this time-reversal-invariant two-component system.

> [!NOTE]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ A sufficient stability condition is $\omega_0>4t+\Delta_{\mathrm{s}}$, since the kagome coordination number is four. It makes all free Bogoliubov excitation energies strictly positive, while $U>0$ yields anti-Hermitian HS couplings below. Theorem 1 therefore guarantees absolute trace convergence for every auxiliary-field configuration.
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ On the flavor doublet $(\hat b_i,\hat c_i)^\mathsf{T}$, both $\Theta_1=\sigma_x\mathcal{K}$ ($\Theta_1^2=+I$) and $\Theta_2=\mathrm{i}\sigma_y\mathcal{K}$ ($\Theta_2^2=-I$) preserve $\hat H_0$ and reverse the number imbalance, $\hat n_{b,i}-\hat n_{c,i}\mapsto-(\hat n_{b,i}-\hat n_{c,i})$. The continuous Hubbard–Stratonovich identity

$$
\mathrm{e}^{-\Delta\tau U(\hat n_{b,i}-\hat n_{c,i})^2}
    =\frac{1}{\sqrt{2\pi}}
    \int_{-\infty}^{\infty}d\phi_i\,\mathrm{e}^{-\phi_i^2/2}
    \mathrm{e}^{\mathrm{i}\sqrt{2\Delta\tau U}\,\phi_i
      (\hat n_{b,i}-\hat n_{c,i})} \tag{S147}
$$

> [!WARNING]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ therefore preserves both time reversals for every real value of $\phi_i$. Complex conjugation changes the sign of $\mathrm{i}$, while the exchange of $b$ and $c$ supplies the second sign change, so Theorem 2 guarantees strictly positive configuration weights. At fixed auxiliary fields, the $b$ and $c$ evolutions also remain separate and are exact complex conjugates, so their many-body traces factorize directly as

$$
W(\phi)=W_b(\phi)\overline{W_b(\phi)}
    =|W_b(\phi)|^2>0. \tag{S148}
$$

> [!WARNING]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ The onsite interaction links this chiral pairing structure to a distinct many-body ordering problem. Expanding $U(\hat n_{b,i}-\hat n_{c,i})^2$ gives an interflavor attraction $-2U\hat n_{b,i}\hat n_{c,i}$ together with repulsion within each flavor. The interaction favors equal local populations. Starting from equal populations, adding a single boson costs an imbalance energy $U$, whereas adding one $b$ boson and one $c$ boson together leaves the imbalance unchanged. Interflavor pairs can therefore fluctuate without this energy cost even when single-boson fluctuations are suppressed, motivating coherent pair order $\langle\hat b_i\hat c_i\rangle\ne0$. Such order breaks the separate flavor parities preserved by the imposed same-flavor pairing. A nonzero pair amplitude acts at quadratic level as an interflavor term proportional to $\hat b_i\hat c_i+\mathrm{h.c.}$ and hence mixes the two conjugate BdG sectors. Because these sectors carry opposite Chern numbers and counterpropagating edge modes, the pair order directly hybridizes the edge channels and can open an interaction-induced edge gap. The same mechanism can drive a bulk gap closing and reopening, providing a concrete setting to study interaction-driven changes between a chiral-band regime and an interflavor-paired regime. This is the many-body extension of the phase-winding mechanism used in topological photonic systems, including nonlinear photonic crystals and superconducting cavity arrays [127–129]. BAFQMC can determine whether interflavor pair order develops and resolve the associated edge-mode reconstruction and pair correlations without a sign problem.

### VIII.C. Flavor-singlet odd-parity pairing on the triangular lattice

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Odd-parity pairing links unconventional Bose gases and frustrated quantum magnetism through an antisymmetric flavor channel. In resonant mixtures it supports finite-momentum superfluidity [131, 149]; in rotating two-component gases it yields exact paired states [150]; and in Schwinger-boson theories it forms the spin-singlet bonds from which spin-liquid states are built [132, 133]. Across these settings, Bose exchange symmetry requires a spatially odd pair to be antisymmetric in flavor. For two flavors this gives the unique channel
>
> $$
> \hat P_{ij}^+=\hat b_i^+\hat c_j^+-\hat b_j^+\hat c_i^+,
>     \qquad
>     \hat P_{ij}=\hat c_j\hat b_i-\hat c_i\hat b_j, \tag{S149}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ which obeys $\hat P_{ji}^+=-\hat P_{ij}^+$ while respecting bosonic commutation relations.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ A concrete interacting realization uses two bosonic flavors on the frustrated triangular lattice. Broad interspecies $p$-wave resonances have been observed in Rb mixtures [151], and ultracold heteronuclear $p$-wave molecules have been created from Na and Rb atoms [152], where a coherent molecular field supplies an atomic pair field with the structure in Eq. (S149). For real $t>0$ and $\Delta_{\mathrm{p}}>0$, consider

$$
\hat H=\hat H_0+\hat H_I, \tag{S150}
$$

$$
\hat H_0=-\mu\sum_i(\hat n_{b,i}+\hat n_{c,i})
      +t\sum_{\langle i,j\rangle}
       (\hat b_i^+\hat b_j+\hat b_j^+\hat b_i
        +\hat c_i^+\hat c_j+\hat c_j^+\hat c_i)
      -\Delta_{\mathrm{p}}\sum_{\langle i,j\rangle}(\hat P_{ij}^++\hat P_{ij}), \tag{S151}
$$

$$
\hat H_I=g_1\sum_{\langle i,j\rangle}\hat J_{ij}^2
       +g_2\sum_{\langle i,j\rangle}
          [-\mathrm{i}(\hat P_{ij}^+-\hat P_{ij})]^2,
    \qquad g_1,g_2>0, \tag{S152}
$$

$$
\hat J_{ij}=-\mathrm{i}(\hat b_i^+\hat b_j-\hat b_j^+\hat b_i
                       +\hat c_i^+\hat c_j-\hat c_j^+\hat c_i). \tag{S153}
$$

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Each nearest-neighbor bond is counted once, oriented along $\boldsymbol{a}_1=(1,0)$, $\boldsymbol{a}_2=(1/2,\sqrt{3}/2)$, or $\boldsymbol{a}_2-\boldsymbol{a}_1$, which fixes the sign of the odd-parity bond field. The current square combines density interactions, pair hopping, and coupling between the two flavor currents, while the second square introduces pair scattering and coherent creation or removal of two bond pairs. Both $\hat H_0$ and $\hat H_I$ preserve global flavor $SU(2)$.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Because both interaction couplings are strictly positive ($g_1,g_2>0$), decoupling each bond channel via Eq. (S4) yields unitary auxiliary-field factors,
>
> $$
> \begin{aligned}
>     \mathrm{e}^{-\Delta\tau g_1\hat J_{ij}^2}
>     &=\int\frac{\mathrm{d}\phi_{ij}}{\sqrt{2\pi}}\,
>       \mathrm{e}^{-\phi_{ij}^2/2}
>       \mathrm{e}^{\mathrm{i}\sqrt{2\Delta\tau g_1}\,\phi_{ij}\hat J_{ij}},\\
>     \mathrm{e}^{-\Delta\tau g_2[-\mathrm{i}(\hat P_{ij}^+-\hat P_{ij})]^2}
>     &=\int\frac{\mathrm{d}\varphi_{ij}}{\sqrt{2\pi}}\,
>       \mathrm{e}^{-\varphi_{ij}^2/2}
>       \mathrm{e}^{\mathrm{i}\sqrt{2\Delta\tau g_2}\,\varphi_{ij}
>         [-\mathrm{i}(\hat P_{ij}^+-\hat P_{ij})]},
> \end{aligned} \tag{S154}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ where $\phi_{ij}$ and $\varphi_{ij}$ are independent real Gaussian fields. Choosing $\mu$ so that all free Bogoliubov excitation energies $E_{\boldsymbol{k}}=\sqrt{\xi_{\boldsymbol{k}}^2-|\Delta_{\boldsymbol{k}}|^2}$ are strictly positive, where

$$
\xi_{\boldsymbol{k}}=-\mu+2t\bigl[\cos(\boldsymbol{k}\cdot\boldsymbol{a}_1)
       +\cos(\boldsymbol{k}\cdot\boldsymbol{a}_2)
       +\cos(\boldsymbol{k}\cdot(\boldsymbol{a}_2-\boldsymbol{a}_1))\bigr], \tag{S155}
$$

> [!TIP]
> $$
> \Delta_{\boldsymbol{k}}=-2\mathrm{i}\Delta_{\mathrm{p}}\bigl[\sin(\boldsymbol{k}\cdot\boldsymbol{a}_1)
>        +\sin(\boldsymbol{k}\cdot\boldsymbol{a}_2)
>        +\sin(\boldsymbol{k}\cdot(\boldsymbol{a}_2-\boldsymbol{a}_1))\bigr],
>     \qquad \xi_{\boldsymbol{k}}>|\Delta_{\boldsymbol{k}}|, \tag{S156}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ ensures $\operatorname{Tr}\,\mathrm{e}^{-\beta\hat H_0}<\infty$, so Theorem 1 guarantees absolute trace convergence for every auxiliary-field configuration. Meanwhile, simple complex conjugation $\Theta=\mathcal{K}$ ($\Theta^2=+I$, leaving $\hat b_i$ and $\hat c_i$ unchanged) preserves $\hat H_0$ while reversing the explicit factors of $-\mathrm{i}$ in both $\hat J_{ij}$ and $-\mathrm{i}(\hat P_{ij}^+-\hat P_{ij})$. Antiunitarity reverses the accompanying $\mathrm{i}$ in Eq. (S154), so every slice preserves $\Theta=\mathcal{K}$ and Theorem 2 guarantees strictly positive configuration weights despite frustrated hopping and odd-parity pairing. (The Kramers symmetry $\Theta'=\mathrm{i}\sigma_y\mathcal{K}$ with $\Theta'^2=-I$ also preserves $\hat H_0$ and Eq. (S154), allowing additional repulsive terms such as $U\sum_i(\hat n_{b,i}-\hat n_{c,i})^2$ while keeping the simulation sign-problem-free.)
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ At zero temperature, the model poses a direct competition between pair correlations and single-boson condensation. In the absence of interactions, the odd-parity field pairs $b$ bosons near one valley with $c$ bosons near the other without producing a single-boson condensate. The triangular-lattice hopping has two minima at $\pm\boldsymbol{K}=\pm(4\pi/3,0)$. In the stable noninteracting ground state, $\langle\hat b_{\boldsymbol{K}}\rangle=\langle\hat c_{-\boldsymbol{K}}\rangle=0$, whereas $\langle\hat b_{\boldsymbol{K}}\hat c_{-\boldsymbol{K}}\rangle\ne0$: the atoms are correlated in pairs before acquiring individual phase coherence. A central zero-temperature question is whether interactions drive a transition to a single-boson condensate with both $\langle\hat b_{\boldsymbol{K}}\rangle\ne0$ and $\langle\hat c_{-\boldsymbol{K}}\rangle\ne0$, spontaneously breaking the global flavor $SU(2)$ symmetry.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ The same valley structure also determines the spatial pattern that emerges if both components condense. At a fixed total density $\rho$, shared equally by the two flavors, consider the coherent-state amplitudes

$$
\langle\hat b_i\rangle=\sqrt{\rho/2}\,\mathrm{e}^{\mathrm{i}\boldsymbol{K}\cdot\boldsymbol{r}_i},
    \qquad
    \langle\hat c_i\rangle=-\mathrm{i}\sqrt{\rho/2}\,\mathrm{e}^{-\mathrm{i}\boldsymbol{K}\cdot\boldsymbol{r}_i}. \tag{S157}
$$

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ On a bond $j=i+\boldsymbol{\delta}$, the two flavor currents are $\rho\sin(\boldsymbol{K}\cdot\boldsymbol{\delta})$ and $-\rho\sin(\boldsymbol{K}\cdot\boldsymbol{\delta})$. Their sum vanishes, and the singlet amplitude $\langle\hat P_{ij}\rangle=-\rho\sin(\boldsymbol{K}\cdot\boldsymbol{\delta})$ is real. By contrast, placing both flavors in the same valley gives a nonzero total current and zero singlet amplitude. Relative to that same-valley state, Eq. (S157) lowers the coherent-state energy per site by $9g_1\rho^2+\sqrt{3}\Delta_{\mathrm{p}}\rho$. Both the current-square interaction and the odd-parity pair field therefore favor opposite flavor currents in this fixed-density comparison.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ These opposite currents have a direct connection to frustrated magnetic order. In this coherent state, $\langle\hat b_i^+\hat c_i\rangle=-\mathrm{i}(\rho/2)\mathrm{e}^{-2\mathrm{i}\boldsymbol{K}\cdot\boldsymbol{r}_i}$, whose phase rotates by $120^\circ$ between the three triangular sublattices. Interpreting $b,c$ as two spin states, this forms a coplanar $120^\circ$ spin texture; opposite-valley occupation and flavor counterflow also underlie the chiral spin superfluid studied in Ref. [153]. Pairing further shifts the low-energy momenta through $E_{\boldsymbol{k}}=\sqrt{\xi_{\boldsymbol{k}}^2-|\Delta_{\boldsymbol{k}}|^2}$, opening the possibility of incommensurate spin textures, while spiral order with a continuously tunable wave vector has been realized in triangular optical-lattice simulators [154].
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Beyond these zero-temperature properties, the model provides a setting to study the thermal melting of single-boson coherence and composite order. Theory predicts a chiral normal fluid between the superfluid and fully disordered phases in an orbital lattice model [155], whereas recent double-valley atomic experiments report the opposite sequence, with a time-reversal-symmetric superfluid as the intermediate phase [156]. These contrasting sequences expose a long-standing question: which order melts first, and when does an intermediate phase appear? This frustrated two-component model brings singlet pairing, single-boson coherence, and spin order into one sign-problem-free setting, where unbiased BAFQMC can determine their zero-temperature ordering and thermal evolution, resolve competing melting scenarios, and identify intermediate phases.
