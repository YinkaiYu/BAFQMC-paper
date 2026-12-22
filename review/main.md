# Sign-problem-free Bosonic Auxiliary Field Quantum Monte Carlo

*Synchronized KaTeX review mirror of [`main.tex`](../main.tex) with diff highlights against `main` (`2415e76`). Highlight any sentence or formula to leave inline comments; canonical edits are applied to `main.tex`, compiled to `pdf/main.pdf`, `pdf/main-diff-round.pdf`, and `pdf/main-diff-main.pdf`, and refreshed via `scripts/sync-review.py` (see [`review/README.md`](README.md)).*

**Authors:** Yin-Kai Yu, Zhong-Chao Wei, and Zi-Xiang Li

**Diff highlight baseline:** `main` (`2415e76`) — 12 modified $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$, 16 new $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$, 13 unchanged blocks.
- **Plain text**: unchanged relative to `main`.
- **Amber alert box** ($\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$): modified relative to `main`.
- **Green alert box** ($\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$): newly added or substantially rewritten relative to `main`.
- **Blue alert box** ($\colorbox{#DBEAFE}{\textcolor{#1E40AF}{\textsf{\small UPDATED}}}$): contiguous section containing both modified and new blocks.

---

## Review Map

- Abstract $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$
- Introduction $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$
- Bosonic auxiliary-field quantum Monte Carlo $\colorbox{#DBEAFE}{\textcolor{#1E40AF}{\textsf{\small UPDATED}}}$
- Sign-problem-free Condition $\colorbox{#DBEAFE}{\textcolor{#1E40AF}{\textsf{\small UPDATED}}}$
- Examples and applications $\colorbox{#DBEAFE}{\textcolor{#1E40AF}{\textsf{\small UPDATED}}}$
- Concluding remarks $\colorbox{#DBEAFE}{\textcolor{#1E40AF}{\textsf{\small UPDATED}}}$
- Acknowledgments
- Data availability
- Code availability

---

## Abstract

> [!WARNING]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ The sign problem poses a fundamental barrier to numerically exact quantum Monte Carlo simulations, severely hindering our understanding of quantum many-body physics across disciplines ranging from condensed matter to particle and nuclear physics. Geometrical frustration makes this barrier especially acute for interacting bosons. Here, we develop a bosonic auxiliary-field quantum Monte Carlo (BAFQMC) method, establish the exact condition ensuring finite configuration weights, and rigorously prove that time-reversal symmetry provides a general sufficient condition for sign-problem-free simulations. Crucially, under this criterion, BAFQMC evades the sign problem even on frustrated lattices where conventional world-line and stochastic-series-expansion methods fail. Benchmarking our approach on a two-flavor Bose-Hubbard model on the triangular lattice yields excellent quantitative agreement with finite-temperature exact diagonalization. By establishing a unifying principle to solve the sign problem in BAFQMC, our work substantially expands the reach of unbiased, numerically exact simulations for frustrated bosonic matter.

---

## Introduction

Understanding interacting quantum many-body systems remains a central challenge in modern physics [1, 2]. Quantum Monte Carlo (QMC) methods are among the major numerical approaches for quantitative studies of these systems, particularly in more than one spatial dimension [3–9]. They are invaluable for strongly correlated matter, delivering unbiased and numerically exact results where perturbative frameworks often fail. However, the central obstacle of QMC simulations is the notorious sign problem: when quantum-mechanical configuration weights are not non-negative, the required computational effort scales exponentially with system size and inverse temperature [10]. Therefore, the sign problem represents a fundamental barrier to exploring quantum many-body physics in various areas, ranging from condensed matter to particle and nuclear physics [11]. Although no universal solution is expected [12], the sign problem can be avoided in important classes of physical systems. Indeed, much of QMC's continued impact [13–23] rests on the ongoing discovery of sign-free formulations for pivotal models [24–32], alongside a deepening theoretical understanding of the sign problem that has inspired novel strategies to avoid or mitigate it [11, 33–47].

For bosonic systems, the sign problem is commonly attributed to geometrical frustration [48, 49]. Off-diagonal hopping or exchange processes carry signs that cannot generally be made mutually compatible around closed loops of frustrated lattices such as the triangular and kagome lattices [48–50]. Apart from a limited number of models where specially designed formulations or regroupings eliminate or substantially reduce the negative signs [33, 46, 51–59], most frustrated bosonic systems still lack sign-problem-free QMC formulations. For broad classes of bosonic topological phases, the sign problem is even believed to be intrinsic [60–64]. Geometrical frustration has therefore become almost synonymous with the sign problem in bosonic QMC. This computational barrier has placed some of the most sought-after phenomena in quantum matter beyond the reach of unbiased large-scale simulations, including bosonic fractional quantum Hall states [65–67], frustrated supersolids [68, 69], chiral Mott phases and the associated quantum criticality [70–72], frustrated superfluids [73–75], and quantum spin liquids [69, 76–79].

However, this familiar identification of frustration with the sign problem in bosonic systems is rooted in a specific paradigm: QMC frameworks that assemble statistical weights from local matrix elements, such as world-line QMC (WLQMC) and stochastic-series-expansion (SSE) methods [8, 9, 61, 80–84]. By contrast, auxiliary-field QMC (AFQMC)—the workhorse algorithm for interacting fermions—circumvents this local construction entirely. Through a Hubbard-Stratonovich (HS) transformation, interactions are decoupled and the original quantum degrees of freedom are traced out exactly at fixed auxiliary fields, shifting the Monte Carlo sampling to the resulting global weight [3–5, 85–89]. Crucially, because the local quantum degrees of freedom are traced out, geometrical frustration of individual matrix elements no longer dictates the sign [83]. For fermions, while AFQMC can still suffer from negative determinant weights [10], the global symmetries and mathematical structures of the HS-decoupled Hamiltonian can rigorously protect weight positivity across broad classes of models. Principles such as time-reversal symmetry (TRS) [24–27], reflection positivity (RP) [30], and related algebraic structures [11, 29, 90] have provided general routes to sign-problem-free simulations, enabling a wealth of large-scale fermionic studies [16, 91–119]. Although AFQMC and related methods have also been applied to interacting bosons [7, 120–123], no unifying criteria currently exist to guarantee sign-free weights. Consequently, whenever negative or complex weights appear, exact bosonic calculations remain confined to small systems, forcing large-scale simulations to rely on systematically biased approximations [122–125]. It is therefore both crucial and urgent to establish general principles, rooted in the Hamiltonian's global symmetries and mathematical structures, that can systematically solve the sign problem in bosonic systems.

> [!WARNING]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ In this Letter, we establish a unifying principle for sign-problem-free AFQMC simulations in bosonic systems. We introduce a finite-temperature bosonic auxiliary-field quantum Monte Carlo (BAFQMC) method, establish the exact condition for finite configuration weights, and rigorously prove that TRS provides a general sufficient condition for strictly positive weights. As illustrated in Fig. 1, whenever the HS-decoupled Hamiltonian satisfies this criterion, our BAFQMC framework completely evades the sign problem, even in strongly frustrated lattice geometries. This development brings unbiased, numerically exact simulations of a broad class of frustrated models within reach, bypassing the fundamental limitations of WLQMC and SSE and opening a new avenue to explore long-sought phases of frustrated bosonic matter. To benchmark the method and demonstrate its reliability, we solve a frustrated two-flavor Bose-Hubbard model on the triangular lattice, finding excellent quantitative agreement with finite-temperature exact diagonalization.
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ **FIG. 1. Schematic illustration of sign-problem-free regimes in bosonic QMC.** Frustrated and unfrustrated lattices occupy the left and right regions. The upper region satisfies our sign-problem-free time-reversal symmetry (TRS) criterion for the HS-decoupled Hamiltonian. BAFQMC is sign-free throughout this region, while world-line QMC (WLQMC) and stochastic-series-expansion QMC (SSE) are sign-free in the right region. The upper-left quadrant marks the new sign-free regime unlocked by this work, illustrated by frustrated nearest-neighbor hopping ($t>0$) on a triangular lattice. By tracing out bosons at fixed auxiliary fields, BAFQMC shifts the basis for positivity from local matrix elements to global TRS protection of the resulting weights, opening frustrated bosonic systems to sign-free QMC.

---

## Bosonic auxiliary-field quantum Monte Carlo

> [!TIP]
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ We consider a general interacting bosonic Hamiltonian
>
> $$
> \hat H = \hat H_0 + \sum_\gamma g_\gamma \hat O_\gamma^2, \tag{1}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ where the quadratic part $\hat H_0$ has strictly positive excitation energies ($\operatorname{Tr}\,\mathrm{e}^{-\beta\hat H_0}<\infty$) and each $\hat O_\gamma$ is a Hermitian one-body operator. After Trotter-Suzuki discretization into $L_\tau$ imaginary-time slices of width $\Delta\tau=\beta/L_\tau$, a Hubbard-Stratonovich (HS) transformation [85, 86] decouples each $g_\gamma>0$ channel via
>
> $$
> \mathrm{e}^{-\Delta\tau g_\gamma\hat O_\gamma^2}
>     =\int\frac{\mathrm{d}\phi}{\sqrt{2\pi}}\,
>      \mathrm{e}^{-\frac{1}{2}\phi^2+\mathrm{i}\sqrt{2\Delta\tau g_\gamma}\,\phi\hat O_\gamma}, \tag{2}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ introducing independent real Gaussian auxiliary fields across all channels and time slices [126]. For each fixed spacetime auxiliary-field configuration $\phi$, bosons evolve under one-body operators $\hat h_\ell(\phi_\ell)$, and BAFQMC evaluates the bosonic trace exactly at fixed $\phi$:

$$
Z = \int \mathcal{D}\phi\; P_{\mathrm{HS}}(\phi)\, W(\phi),
    \quad
    W(\phi)=\operatorname{Tr}\left[\prod_{\ell=1}^{L}
    \mathrm{e}^{\hat h_\ell(\phi_\ell)}\right]. \tag{3}
$$

> [!NOTE]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ Here $L$ is the number of factors in the ordered product, $\ell$ labels the spacetime auxiliary-field variables generated by the Trotter and HS decomposition, and $P_{\mathrm{HS}}(\phi)=\prod_{\ell}\frac{1}{\sqrt{2\pi}}\mathrm{e}^{-\frac{1}{2}\phi_{\ell}^{2}}$ is the product of the Gaussian HS factors [126]. Unlike fermionic AFQMC, Eq. (3) is well defined only when the bosonic trace $W(\phi)$ is finite for every auxiliary-field configuration. Below, we establish the necessary and sufficient condition for this finiteness.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ **Theorem 1 (Trace-convergence criterion).** *For the HS decomposition of Eq. (1), the bosonic trace $W(\phi)$ in Eq. (3) is finite for every auxiliary-field configuration $\phi$ if and only if $g_\gamma>0$ for all channels $\gamma$.*
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ To see why $g_\gamma>0$ is sufficient, write the full propagator as an alternating product $TV_1\cdots TV_{L_\tau}$, where $T=\mathrm{e}^{-\Delta\tau\hat H_0}$ is the free slice propagator and $V_j=\prod_\gamma\mathrm{e}^{\mathrm{i}\sqrt{2\Delta\tau g_\gamma}\,\phi_{\gamma j}\hat O_\gamma}$ collects the HS auxiliary-field factors on slice $j$. Because $\hat H_0$ has strictly positive excitation energies, $T$ is diagonal in the many-body energy eigenbasis $\{|a\rangle\}$ of $\hat H_0$ with positive eigenvalues $t_a$ whose sum $\operatorname{Tr} T=\sum_a t_a$ is finite. For $g_\gamma>0$, the purely imaginary exponent in Eq. (2) makes every $V_j$ unitary, so each matrix element obeys $|\langle a|V_j|b\rangle|\le1$. Inserting $\{|a\rangle\}$ between successive slices immediately yields the field-independent bound $|W(\phi)|\le\sum_{a_1,\ldots,a_{L_\tau}}t_{a_1}\cdots t_{a_{L_\tau}}=(\operatorname{Tr} T)^{L_\tau}<\infty$, establishing that $W(\phi)$ is finite for every $\phi$. Conversely, $g_\gamma>0$ is also necessary: if any channel has $g_\gamma<0$, the trace diverges at large auxiliary fields. The complete proof of Theorem 1 is given in Sec. IV of the SM [126].
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ Under trace convergence, $W(\phi)$ admits explicit closed-form Gaussian determinant formulas. The simplest case is a one-body evolution that conserves particle number. Each slice is then a bosonic quadratic form $\hat h_\ell(\phi_\ell)=\hat{\boldsymbol{a}}^+B_\ell(\phi_\ell)\hat{\boldsymbol{a}}$, where $\hat{\boldsymbol{a}}=(\hat a_1,\ldots,\hat a_N)^\mathsf{T}$ collects the annihilation operators of $N$ bosonic modes, $\hat a_j^+$ creates a boson in mode $j$, $B_\ell$ is an $N\times N$ coefficient matrix, and $[\hat a_i,\hat a_j^+]=\delta_{ij}$. The bosonic Gaussian trace gives [123]

$$
W(\phi)=
    \det\!\left(I_N-\mathcal{B}(\phi)\right)^{-1}. \tag{4}
$$

Here $\mathcal{B}(\phi)=\mathrm{e}^{B_1(\phi_1)}\mathrm{e}^{B_2(\phi_2)}\cdots\mathrm{e}^{B_L(\phi_L)}$ is the propagation coefficient matrix in the single-particle space.

If $\hat h_\ell$ contains pairing terms, particle number is not conserved and the one-body evolution is written in Nambu space. With $\hat\chi=(\hat{\boldsymbol{a}},\hat{\boldsymbol{a}}^+)^\mathsf{T}$, $[\hat\chi_\mu,\hat\chi_\nu]=\Omega_{\mu\nu}$, and $\Omega=\left(\begin{smallmatrix}0&I_N\\-I_N&0\end{smallmatrix}\right)$, a quadratic slice is written as $\hat h_\ell(\phi_\ell)=-\frac{1}{2}\hat\chi^\mathsf{T}\Omega A_\ell(\phi_\ell)\hat\chi+\xi_\ell(\phi_\ell)$, with $\Omega A_\ell+A_\ell^\mathsf{T}\Omega=0$. The scalar $\xi_\ell(\phi_\ell)$ includes the normal-ordering constant in this Nambu representation. The corresponding trace formula is

$$
W(\phi)=\exp\!\left[\sum_{\ell=1}^{L}\xi_\ell(\phi_\ell)\right]
    \bigl[(-1)^N\det(I_{2N}-\mathcal{M}(\phi))\bigr]^{-\frac{1}{2}}. \tag{5}
$$

> [!WARNING]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ Here $\mathcal{M}(\phi)=\mathrm{e}^{A_1(\phi_1)}\mathrm{e}^{A_2(\phi_2)}\cdots\mathrm{e}^{A_L(\phi_L)}$, and Eq. (5) applies to Hamiltonians with explicit pairing terms.

BAFQMC performs importance sampling of auxiliary-field configurations using the weights in Eqs. (4) and (5). Derivations of the trace formulas, fast-update algorithms, and observable estimators are given in Secs. II and III of the SM [126].

---

## Sign-problem-free Condition

> [!NOTE]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ The central question is identifying the conditions that guarantee a positive real weight for every auxiliary-field configuration in BAFQMC, thereby avoiding the sign problem. In fermionic AFQMC, the absence of the sign problem can often be established by analyzing the global symmetries and underlying mathematical structures of the HS-decoupled Hamiltonians, as developed extensively in Refs. [11, 24–27, 29, 30, 90]. Inspired by this framework, we establish a general sufficient criterion for bosonic models.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ **Theorem 2 (Sign-problem-free criterion).** *Assume that $\hat H$ in Eq. (1) satisfies $g_\gamma>0$ for all channels and all slices $\hat h_\ell(\phi_\ell)$ in Eq. (3) share a time-reversal symmetry $\Theta$ with $\Theta^2=\pm I$. Then the configuration weight $W(\phi)$ is real and strictly positive for every auxiliary-field configuration, so the BAFQMC simulation is sign-problem-free.*
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Consider first the particle-number-conserving case $\hat h_\ell=\hat{\boldsymbol{a}}^+B_\ell\hat{\boldsymbol{a}}$, where Eq. (4) expresses the weight in terms of the eigenvalues $\lambda$ of $\mathcal{B}(\phi)$ as $W(\phi)=\det[I_N-\mathcal{B}(\phi)]^{-1}=\prod_\lambda(1-\lambda)^{-1}$. By Theorem 1, trace convergence requires every eigenvalue to lie inside the unit disk, $|\lambda|<1$. Every real eigenvalue therefore satisfies $-1<\lambda<1$ and contributes a positive factor $1-\lambda>0$ to $\det[I_N-\mathcal{B}(\phi)]$. Meanwhile, the shared antiunitary TRS $\Theta=U\mathcal{K}$, where $U$ is a unitary matrix and $\mathcal{K}$ denotes complex conjugation, imposes $U^\dagger\overline{\mathcal{B}(\phi)}U=\mathcal{B}(\phi)$ on the propagation matrix. Because $\mathcal{B}(\phi)$ and $\overline{\mathcal{B}(\phi)}$ are similar, they share the same spectrum, pairing every nonreal eigenvalue $\lambda$ with its complex conjugate $\overline\lambda$ to contribute $(1-\lambda)(1-\overline\lambda)=|1-\lambda|^2>0$. Hence $\det[I_N-\mathcal{B}(\phi)]>0$ and $W(\phi)>0$.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ The same TRS protection extends to general paired Hamiltonians described by Eq. (5), where particle number is not conserved. To fix the sign and square-root branch, scale any target configuration continuously from zero field via $s\phi$ ($0\le s\le1$). Theorem 1 ensures a finite trace everywhere along $s\phi$ and a positive thermal reference $W(0)=\operatorname{Tr}\,\mathrm{e}^{-\beta\hat H_0}>0$, while the shared TRS $\Theta=U\mathcal{K}$ in Nambu space imposes $U^{-1}\overline{\mathcal{M}(s\phi)}U=\mathcal{M}(s\phi)$ and $\xi_\ell(s\phi_\ell)\in\mathbb{R}$, ensuring that $(-1)^N\det[I_{2N}-\mathcal{M}(s\phi)]$ is real. Squaring Eq. (5) yields
>
> $$
> W(s\phi)^2(-1)^N\det[I_{2N}-\mathcal{M}(s\phi)]
>     =\mathrm{e}^{2\sum_{\ell=1}^{L}\xi_\ell(s\phi_\ell)}>0. \tag{6}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Because trace convergence keeps $W(s\phi)$ finite everywhere on $0\le s\le1$, Eq. (6) forbids $(-1)^N\det[I_{2N}-\mathcal{M}(s\phi)]$ from vanishing. Since $W(0)>0$ makes this factor positive at $s=0$, it stays strictly positive throughout $0\le s\le1$. Continuity of the convergent Gaussian trace then locks $W(s\phi)$ onto the positive square-root branch of Eq. (5) selected by $W(0)>0$, establishing $W(\phi)>0$. Detailed proofs and an example showing that TRS cannot be omitted are provided in Sec. V of the SM [126].
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ In practice, constructing a sign-problem-free bosonic model reduces to decomposing interactions into positive squares ($g_\gamma>0$) whose operators $\hat O_\gamma$ are odd under a TRS $\Theta$ ($\Theta^2=\pm I$) preserved by $\hat H_0$. From a unified perspective, Theorems 1 and 2 can be cast in the contraction-semigroup framework [90]. Any TRS-invariant Nambu propagator $\mathcal{M}(\phi)$ strictly contracting the canonical bosonic metric $\eta=\operatorname{diag}(I_N,-I_N)$ ($\mathcal{M}^\dagger\eta\mathcal{M}\prec\eta$, reducing to $\mathcal{B}^\dagger\mathcal{B}\prec I_N$ when particle number is conserved) is simultaneously trace-convergent and sign-problem-free (Sec. VI of the SM [126]). Together, these conditions define the sign-free regime shown schematically in Fig. 1, guaranteeing strictly positive auxiliary-field weights even on frustrated lattices.
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ **FIG. 2. BAFQMC versus exact diagonalization (ED) on a frustrated triangular lattice.** Results for Eq. (7) on a periodic $3\times3$ lattice with $t=1$ and inverse temperature $\beta=4$. The simulations use $\hat H-\mu\sum_i(\hat n_{b,i}+\hat n_{c,i})$, where $\mu$ is the chemical potential. (a–d) Interaction scan at $\Delta=0$ and $\mu=-3.5$. (e–h) Pairing scan at $U=1$ and $\mu=-5$. The columns show the density per site $\rho$, negative energy $-E=-\langle\hat H\rangle$, and superfluid and density-wave structure factors $S_{\mathrm{SF}}(K)$ and $S_{\mathrm{DW}}(K)$ at a Brillouin-zone corner $K$. Red points are ED results; blue open circles are BAFQMC means with standard-error bars.

---

## Examples and applications

A crucial frustrated model identified in our framework is a two-flavor Bose-Hubbard model on the triangular lattice. With $\hat n_{b,i}=\hat b_i^+\hat b_i$ and $\hat n_{c,i}=\hat c_i^+\hat c_i$, consider

> [!NOTE]
> $$
> \begin{aligned}
>     \hat H ={}&
>     t\sum_{\langle ij\rangle}
>     \left(\hat b_i^+\hat b_j+\hat c_i^+\hat c_j+\mathrm{h.c.}\right)
>     -\sum_i\left(\Delta\,\hat b_i^+\hat c_i^+ +\mathrm{h.c.}\right)\\
>     &+U\sum_i\left(\hat n_{b,i}-\hat n_{c,i}\right)^2.
> \end{aligned} \tag{7}
> $$
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ Here $\langle ij\rangle$ denotes nearest-neighbor bonds, $t$ is the hopping amplitude, $\Delta$ is the pairing amplitude, and $U\ge0$ is the Hubbard interaction strength. For $t>0$, the hopping is frustrated and produces a sign problem in world-line QMC and SSE. However, BAFQMC avoids this obstruction. For $U\ge0$, Eq. (2) decouples $U(\hat n_{b,i}-\hat n_{c,i})^2$ into the imaginary coupling $\mathrm{i}\sqrt{2\Delta\tau U}\,\phi(\hat n_{b,i}-\hat n_{c,i})$, assigning opposite imaginary potentials to the two flavors. With chemical potential $\mu<-3t-|\Delta|$, all free Bogoliubov excitation energies are strictly positive, so Theorem 1 guarantees a finite trace for every auxiliary-field configuration [126]. Furthermore, for both $\Delta=0$ and $\Delta\ne0$, every slice preserves the antiunitary TRS $\Theta=\mathrm{e}^{-\mathrm{i}\theta}\sigma_x\mathcal{K}$ ($\Theta^2=+I$), where $\sigma_x$ exchanges the two flavors and $\theta=\arg\Delta$ for $\Delta\ne0$ ($\theta=0$ for $\Delta=0$). Theorem 2 therefore guarantees sign-problem-free simulations across both parameter regimes.
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ Figure 2 compares BAFQMC with finite-temperature exact diagonalization (ED) on a $3\times3$ triangular lattice with periodic boundary conditions. We scan $U$ at $\Delta=0$, then scan $\Delta$ at $U=1$. The BAFQMC results coincide with ED within statistical errors for the density, energy, and both structure factors. These benchmarks establish the reliability of BAFQMC.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ We reveal more sign-problem-free models in the SM [126]. Among these, pairing-induced chiral bands and odd-parity bosonic pairing open unbiased routes to interacting topological bosonic matter [127–130], unconventional superfluidity [131], and frustrated quantum magnetism [132, 133]. In the opposite-flux Hofstadter-Bose-Hubbard model [67, 134, 135], our framework further eliminates the sign problem for a paradigmatic non-stoquastic Hamiltonian hosting double-semion topological order, a canonical setting of the intrinsic sign problem [60, 63, 64, 136].

---

## Concluding remarks

> [!NOTE]
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ In summary, we have formulated a BAFQMC framework that establishes a unifying principle for solving the sign problem in interacting bosonic systems. Our sign-problem-free criterion, combining time-reversal symmetry with the necessary and sufficient condition for bosonic trace convergence, provides concise, directly checkable guidance for constructing and simulating sign-free bosonic models. We validated this approach by simulating a frustrated two-flavor Bose-Hubbard model on the triangular lattice, achieving excellent agreement with exact diagonalization within statistical errors. Crucially, our results demonstrate a fundamental shift in the organizing principle for bosonic sign-free simulations: from the positivity of local matrix elements to the global symmetries and mathematical structures of the HS-decoupled Hamiltonian. As depicted in Fig. 1, this unlocks a new sign-problem-free route into the regime of geometric frustration, transcending the natural boundaries of world-line QMC and SSE.
>
> $\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$ This result also connects the bosonic and fermionic auxiliary-field viewpoints. In both cases, symmetry conditions on the HS-decoupled one-body problem define sign-free regimes. The statistical distinction enters directly through the Gaussian trace: fermions produce $\det[I_N+\mathcal{B}(\phi)]$, whereas bosons produce the inverse determinant $\det[I_N-\mathcal{B}(\phi)]^{-1}$. Because a convergent bosonic determinant never vanishes, a single TRS ($\Theta^2=\pm I$) suffices to guarantee weight positivity. In fermionic AFQMC, by contrast, the determinant can vanish, so ensuring sign-problem-free weights requires Kramers degeneracy or multiple symmetries (see Table S1 of the SM [126]). Zeros of the determinant also underlie the bosonic inverse-determinant pole problem [123], the bosonic analogue of the infinite-variance problem in fermionic AFQMC [137–139]. Theorem 1 delineates a sharp boundary for this issue: throughout the trace-convergent regime, the determinant remains uniformly bounded away from zero across all auxiliary-field configurations, avoiding determinant poles and infinite-variance problems [126].
>
> $\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$ A major frontier opened by this work is the ability to revisit frustrated bosonic and spin systems from a new perspective. Frustration has long obstructed local-weight QMC [49], leaving the study of frustrated Bose-Hubbard models, frustrated quantum magnets, and spin-liquid physics largely reliant on methods outside the realm of sign-free QMC [68, 71, 76–78]. Whenever such models admit a convergent TRS-invariant HS decoupling, BAFQMC provides a direct, constructive route to sign-problem-free simulation. Similar positivity principles should also guide bosonic projector AFQMC, where ground-state properties can be targeted directly [122, 140]. Extending our framework to canonical fixed-particle-number formulations is another promising direction, enabling direct control over the boson density [141, 142].

---

## Acknowledgments

We thank Lei Wang for helpful discussions. Y.-K.Y. and Z.-X.L. are supported by the National Natural Science Foundation of China under Grant Nos. 12347107 and 12474146, and Beijing Natural Science Foundation under Grant No. JR25007. Z.-X.L. is supported by the New Cornerstone Investigator Program.

---

## Data availability

The benchmark data and scripts for reproducing the numerical results are available in the BAFQMC repository [143].

---

## Code availability

The BAFQMC and ED codes used in this work are available under the MIT license in Ref. [143].
