#!/usr/bin/env python3
"""Independent verification of trace-convergence criteria in BAFQMC.

Checks all algebraic identities, sufficiency/necessity mechanisms, and solvable
non-anti-Hermitian examples documented in theory_zh.md:
  1. Standard Hermitian-square HS: unitary trace bound (lambda > 0) vs high-occupation
     divergence for attractive real-HS channels (lambda < 0), both number-conserving
     and paired.
  2. Parametric pumping across Trotter slices when non-anti-Hermitian channels do not
     share a common similarity matrix S.
  3. Two-mode non-anti-Hermitian repulsive model: exact Fock-space quartic identity
     and sharp singular-value threshold beta * epsilon > ln(r).
  4. Theta^2 = +I rigidity theorem: Hermiticity of the quartic interaction plus a
     common positive-definite metric forces every channel to be anti-Hermitian.
  5. Four-mode Theta^2 = -I Kramers repulsive model: exact Fock-space operator identity,
     TRS invariance, strict positivity and Gauss-Hermite partition-function match for
     1 < r < exp(beta * epsilon), trace-norm blowup at r >= exp(beta * epsilon), and
     real-eigenvalue pole crossing once inter-orbital hopping violates the S-bound.
  6. Coherent-state Bargmann kernel identity T^dag (I - F^dag F) T = eta_ph - M^dag eta_ph M.
"""

from __future__ import annotations

import itertools
import numpy as np


def expm(mat: np.ndarray) -> np.ndarray:
    """Matrix exponential via scaling-and-squaring Taylor expansion."""
    norm = np.linalg.norm(mat, ord=np.inf)
    scale = max(0, int(np.ceil(np.log2(max(norm, 1e-12))))) + 3
    scaled = mat / (2.0 ** scale)
    result = np.eye(mat.shape[0], dtype=complex)
    term = np.eye(mat.shape[0], dtype=complex)
    for k in range(1, 26):
        term = term @ scaled / k
        result = result + term
    for _ in range(scale):
        result = result @ result
    return result


def build_boson_sector_ops(num_modes: int, max_total_n: int) -> tuple[list[np.ndarray], int]:
    """Build exact bosonic annihilation operators truncated to total occupation <= max_total_n."""
    states: list[tuple[int, ...]] = []
    for n_tot in range(max_total_n + 1):
        for occ in itertools.product(range(n_tot + 1), repeat=num_modes):
            if sum(occ) == n_tot:
                states.append(occ)
    index = {occ: idx for idx, occ in enumerate(states)}
    dim = len(states)
    ann_ops = [np.zeros((dim, dim), dtype=complex) for _ in range(num_modes)]
    for col, occ in enumerate(states):
        for m in range(num_modes):
            if occ[m] > 0:
                target = list(occ)
                target[m] -= 1
                row = index[tuple(target)]
                ann_ops[m][row, col] = np.sqrt(occ[m])
    return ann_ops, len([s for s in states if sum(s) <= max_total_n - 2])


def check_standard_hs() -> None:
    """Verify Theorem 1 for repulsive vs attractive Hermitian-square channels."""
    # 1a. Number-conserving attractive channel: H0 = K0, O = Q = Q^dag != 0
    k0 = np.array([[1.2, -0.4], [-0.4, 1.5]], dtype=complex)
    q_op = np.array([[0.3, 0.5 - 0.2j], [0.5 + 0.2j, -0.4]], dtype=complex)
    beta = 2.0
    evals_q, evecs_q = np.linalg.eigh(q_op)
    idx = int(np.argmax(np.abs(evals_q)))
    q_val = evals_q[idx]
    u_vec = evecs_q[:, idx]
    bound_free = np.linalg.norm(expm(beta * k0), ord=2)
    t_field = np.sign(q_val) * (np.log(bound_free) + 0.6) / abs(q_val)
    amp = np.linalg.norm(expm(-beta * k0) @ expm(t_field * q_op) @ u_vec)
    assert amp > 1.5, f"Expected single-particle amplification > 1, got {amp}"

    # 1b. Paired single-mode channels in Nambu space: eta_ph = diag(1, -1)
    eta = np.diag([1.0, -1.0])
    bw = 1.5
    d_free = np.diag([np.exp(-bw), np.exp(bw)])
    # Anti-Hermitian squeezing V = 0.5 * ((a^dag)^2 - a^2) -> A = [[0, 1], [1, 0]]
    a_repulsive_sq = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
    for t_val in [-8.0, -2.0, 0.0, 2.0, 8.0]:
        m_mat = d_free @ expm(t_val * a_repulsive_sq)
        min_ev = np.min(np.linalg.eigvalsh(eta - m_mat.conj().T @ eta @ m_mat))
        assert min_ev > 0.0, f"Repulsive squeezing must stay strictly contracting: {min_ev}"

    # Attractive Hermitian pairing V = 0.5 * ((a^dag)^2 + a^2) -> A = [[0, 1], [-1, 0]]
    # Trace diverges as soon as cosh(2*bw) * cos(2*t) <= 1.
    a_attractive_pair = np.array([[0.0, 1.0], [-1.0, 0.0]], dtype=complex)
    t_crit = 0.5 * np.arccos(1.0 / np.cosh(2.0 * bw))
    m_inside = d_free @ expm(0.95 * t_crit * a_attractive_pair)
    m_outside = d_free @ expm(1.05 * t_crit * a_attractive_pair)
    assert np.min(np.linalg.eigvalsh(eta - m_inside.conj().T @ eta @ m_inside)) > 0.0
    assert np.min(np.linalg.eigvalsh(eta - m_outside.conj().T @ eta @ m_outside)) < 0.0


def check_parametric_pumping() -> None:
    """Verify multi-slice pumping when channels require incompatible metrics."""
    r = 2.0
    b1 = np.array([[0.0, r], [-1.0 / r, 0.0]], dtype=complex)
    b2 = np.array([[0.0, 1.0 / r], [-r, 0.0]], dtype=complex)
    # Check quartic Hermiticity on two-boson Fock space (total occupation <= 4)
    ann, dim_safe = build_boson_sector_ops(2, 4)
    b_op, c_op = ann[0], ann[1]
    v1 = r * (b_op.conj().T @ c_op) - (1.0 / r) * (c_op.conj().T @ b_op)
    v2 = (1.0 / r) * (b_op.conj().T @ c_op) - r * (c_op.conj().T @ b_op)
    h_int = -0.5 * (v1 @ v1 + v2 @ v2)[:dim_safe, :dim_safe]
    assert np.linalg.norm(h_int - h_int.conj().T) < 1e-13

    # One slice with angles (+pi/2, -pi/2) pumps mode b by r^2 = 4
    one_cycle = expm((np.pi / 2.0) * b1) @ expm((-np.pi / 2.0) * b2)
    assert np.allclose(one_cycle, np.diag([r * r, 1.0 / (r * r)]))

    beta_mu = -10.0  # Strong chemical-potential suppression exp(-10)
    l_slices = 8     # r^(2*8) = 2^16 = 65536 > exp(10) ~ 22026
    full_b = np.exp(beta_mu) * np.linalg.matrix_power(one_cycle, l_slices)
    assert np.linalg.norm(full_b, ord=2) > 2.9


def check_two_mode_non_antihermitian() -> None:
    """Verify Section 4.1 two-mode repulsive model with non-anti-Hermitian HS channels."""
    r = 2.0
    eps = np.log(3.0)  # beta = 1.0 -> r * exp(-beta * eps) = 2/3 < 1
    g = 0.7
    ann, dim_safe = build_boson_sector_ops(2, 5)
    b_op, c_op = ann[0], ann[1]
    nb = b_op.conj().T @ b_op
    nc = c_op.conj().T @ c_op

    v1 = r * (b_op.conj().T @ c_op) - (1.0 / r) * (c_op.conj().T @ b_op)
    v2 = 1j * (r * (b_op.conj().T @ c_op) + (1.0 / r) * (c_op.conj().T @ b_op))
    # Verify neither channel is anti-Hermitian on physical states
    assert np.linalg.norm((v1 + v1.conj().T)[:dim_safe, :dim_safe]) > 1.0
    assert np.linalg.norm((v2 + v2.conj().T)[:dim_safe, :dim_safe]) > 1.0

    # Verify exact Hamiltonian identity on all states up to n <= 3 (safe from n <= 5 cutoff)
    h_exact = ((eps + g) * (nb + nc) + 2.0 * g * (nb @ nc))[:dim_safe, :dim_safe]
    h_hs = (eps * (nb + nc) - 0.5 * g * (v1 @ v1 + v2 @ v2))[:dim_safe, :dim_safe]
    assert np.linalg.norm(h_exact - h_hs) < 1e-13

    # Verify single-particle singular-value bound across multi-slice random configurations
    b1 = np.array([[0.0, r], [-1.0 / r, 0.0]], dtype=complex)
    b2 = np.array([[0.0, 1j * r], [1j / r, 0.0]], dtype=complex)
    s_mat = np.diag([np.sqrt(r), 1.0 / np.sqrt(r)])
    for b_mat in (b1, b2):
        b_tilde = np.linalg.inv(s_mat) @ b_mat @ s_mat
        assert np.linalg.norm(b_tilde + b_tilde.conj().T) < 1e-14

    rng = np.random.default_rng(20261204)
    l_slices = 12
    dt = 1.0 / l_slices
    max_sv = 0.0
    for _ in range(200):
        phis = rng.normal(size=(l_slices, 2))
        prop = np.eye(2, dtype=complex)
        for ell in range(l_slices):
            prop = (
                prop
                @ (np.exp(-dt * eps) * np.eye(2))
                @ expm(np.sqrt(g * dt) * phis[ell, 0] * b1)
                @ expm(np.sqrt(g * dt) * phis[ell, 1] * b2)
            )
        max_sv = max(max_sv, float(np.linalg.norm(prop, ord=2)))
    assert max_sv <= (2.0 / 3.0) + 1e-12


def check_theta_plus_rigidity() -> None:
    """Verify Theorem 4: Theta^2 = +I + Hermiticity + common metric => anti-Hermitian."""
    rng = np.random.default_rng(314159)
    for num_modes in (2, 3, 4):
        # Random unitary symmetric U = W^T W representing Theta = U K with Theta^2 = +I
        w_mat, _ = np.linalg.qr(rng.normal(size=(num_modes, num_modes)) + 1j * rng.normal(size=(num_modes, num_modes)))
        u_trs = w_mat.T @ w_mat
        assert np.allclose(u_trs.conj() @ u_trs, np.eye(num_modes))

        # Positive-definite metric eta with both degenerate and distinct eigenvalues
        q_eta, _ = np.linalg.qr(rng.normal(size=(num_modes, num_modes)) + 1j * rng.normal(size=(num_modes, num_modes)))
        evals = np.array([1.0, 2.3, 1.0, 4.1][:num_modes])
        eta = q_eta @ np.diag(evals) @ q_eta.conj().T

        # Find real vector space of matrices B obeying U^dag B^* U = B and B^dag eta + eta B = 0
        basis: list[np.ndarray] = []
        for i in range(num_modes):
            for j in range(num_modes):
                for coeff in (1.0, 1j):
                    mat = np.zeros((num_modes, num_modes), dtype=complex)
                    mat[i, j] = coeff
                    basis.append(mat)
        cols = []
        for mat in basis:
            c1 = u_trs.conj().T @ mat.conj() @ u_trs - mat
            c2 = mat.conj().T @ eta + eta @ mat
            cols.append(np.concatenate([c1.real.ravel(), c1.imag.ravel(), c2.real.ravel(), c2.imag.ravel()]))
        _, s_vals, vt = np.linalg.svd(np.column_stack(cols))
        subspace = [sum(vec[k] * basis[k] for k in range(len(basis))) for vec in vt[s_vals < 1e-10]]

        # Separate anti-Hermitian vs non-anti-Hermitian directions in this subspace:
        # any combination containing a non-anti-Hermitian component must violate quartic Hermiticity!
        non_ah = [b for b in subspace if np.linalg.norm(b + b.conj().T) > 1e-8]
        if non_ah:
            p = sum(np.einsum("ij,kl->ikjl", b, b) for b in non_ah)
            p = 0.25 * (p + np.transpose(p, (1, 0, 2, 3)) + np.transpose(p, (0, 1, 3, 2)) + np.transpose(p, (1, 0, 3, 2)))
            err = np.linalg.norm(p - np.transpose(p.conj(), (2, 3, 0, 1)))
            assert err > 1e-2, f"Non-anti-Hermitian Theta^2=+I channel unexpectedly Hermitian: {err}"


def check_four_mode_kramers_model() -> None:
    """Verify Section 4.3 sign-free non-anti-Hermitian model with Theta^2 = -I."""
    sigma_x = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
    sigma_y = np.array([[0.0, -1j], [1j, 0.0]], dtype=complex)
    sigma_z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)
    quats = [np.eye(2, dtype=complex), 1j * sigma_x, 1j * sigma_y, 1j * sigma_z]

    # 5a. Exact Fock-space operator check on 4 bosonic modes (total occupation <= 4)
    r = 2.0
    eps = np.log(3.0)
    g = 0.15
    ann, dim_safe = build_boson_sector_ops(4, 4)
    a_ops = ann[:2]
    b_ops = ann[2:]
    na = a_ops[0].conj().T @ a_ops[0] + a_ops[1].conj().T @ a_ops[1]
    nb = b_ops[0].conj().T @ b_ops[0] + b_ops[1].conj().T @ b_ops[1]
    n_tot = na + nb

    v_fock_list = []
    for q_mat in quats:
        l_op = sum(
            q_mat[u, v] * (a_ops[u].conj().T @ b_ops[v])
            for u in range(2)
            for v in range(2)
        )
        l_dag = sum(
            np.conj(q_mat[u, v]) * (b_ops[v].conj().T @ a_ops[u])
            for u in range(2)
            for v in range(2)
        )
        v_fock_list.append(r * l_op - (1.0 / r) * l_dag)

    for v_op in v_fock_list:
        assert np.linalg.norm((v_op + v_op.conj().T)[:dim_safe, :dim_safe]) > 1.0

    sum_sq = sum(v_op @ v_op for v_op in v_fock_list)[:dim_safe, :dim_safe]
    expected_hi = (2.0 * (na @ nb) + 2.0 * n_tot)[:dim_safe, :dim_safe]
    assert np.linalg.norm(-0.5 * sum_sq - expected_hi) < 1e-13

    # 5b. Kramers TRS invariance: U_trs = diag(i*sigma_y, i*sigma_y), U_trs^* U_trs = -I_4
    u_trs = np.block([[1j * sigma_y, np.zeros((2, 2))], [np.zeros((2, 2)), 1j * sigma_y]])
    assert np.allclose(u_trs.conj() @ u_trs, -np.eye(4))

    def build_b_mats(ratio: float) -> list[np.ndarray]:
        mats = []
        for q_mat in quats:
            mats.append(np.block([[np.zeros((2, 2)), ratio * q_mat], [-(1.0 / ratio) * q_mat.conj().T, np.zeros((2, 2))]]))
        return mats

    b_mats_r2 = build_b_mats(r)
    for b_mat in b_mats_r2:
        assert np.allclose(u_trs.conj().T @ b_mat.conj() @ u_trs, b_mat)

    # 5c. Exact threshold check at beta * eps = ln(3): compare r = 2, 3, 4 on swap configuration
    for ratio, expected_sv in ((2.0, 2.0 / 3.0), (3.0, 1.0), (4.0, 4.0 / 3.0)):
        b0 = build_b_mats(ratio)[0]
        prop_swap = np.exp(-eps) * expm((np.pi / 2.0) * b0)
        sv_max = float(np.linalg.norm(prop_swap, ord=2))
        det_val = np.linalg.det(np.eye(4) - prop_swap)
        assert abs(sv_max - expected_sv) < 1e-13
        # Determinant stays constant at (1 + 1/9)^2 = 100/81 even when trace-class fails!
        assert abs(det_val - (100.0 / 81.0)) < 1e-13

    # 5d. Exact 4D Gauss-Hermite quadrature of single-slice HS partition function at r = 2 < 3
    # Compare integral P_HS(phi) * det(I - B(phi))^{-1} against exact Trotterized Fock trace!
    beta = 1.0
    eps_gh = 1.6  # exp(-1.6) * 2 = 0.4038 < 1, rapid convergence across Fock sectors
    g_gh = 0.08
    nodes, weights = np.polynomial.hermite.hermgauss(13)
    # Standard normal phi = sqrt(2) * x, weight = w / sqrt(pi)
    phis_1d = np.sqrt(2.0) * nodes
    w_1d = weights / np.sqrt(np.pi)

    # Precompute 1D channel exponentials to make 13^4 = 28561 quadrature fast
    chan_exps = [
        [expm(np.sqrt(beta * g_gh) * phi * b_mats_r2[ch]) for phi in phis_1d]
        for ch in range(4)
    ]
    z_quad = 0.0
    for i0, i1, i2, i3 in itertools.product(range(len(phis_1d)), repeat=4):
        w_prod = w_1d[i0] * w_1d[i1] * w_1d[i2] * w_1d[i3]
        prop = np.exp(-beta * eps_gh) * (chan_exps[0][i0] @ chan_exps[1][i1] @ chan_exps[2][i2] @ chan_exps[3][i3])
        w_det = 1.0 / np.linalg.det(np.eye(4) - prop)
        assert abs(w_det.imag) < 1e-13 and w_det.real > 0.0
        z_quad += w_prod * w_det.real

    # Exact Fock-space Trotter trace summed sector by sector through n_tot = 15
    z_fock = 1.0  # vacuum n_tot = 0
    for n_sec in range(1, 16):
        states_n = [occ for occ in itertools.product(range(n_sec + 1), repeat=4) if sum(occ) == n_sec]
        idx_n = {occ: k for k, occ in enumerate(states_n)}
        dim_n = len(states_n)
        trot_n = np.exp(-beta * eps_gh * n_sec) * np.eye(dim_n, dtype=complex)
        for q_mat in quats:
            v_sec = np.zeros((dim_n, dim_n), dtype=complex)
            for col, occ in enumerate(states_n):
                for u in range(2):
                    for v in range(2):
                        # r * q_{uv} * a_u^dag b_v
                        if occ[2 + v] > 0 and q_mat[u, v] != 0:
                            tgt = list(occ)
                            tgt[2 + v] -= 1
                            tgt[u] += 1
                            v_sec[idx_n[tuple(tgt)], col] += r * q_mat[u, v] * np.sqrt(occ[2 + v] * tgt[u])
                        # -(1/r) * conj(q_{uv}) * b_v^dag a_u
                        if occ[u] > 0 and q_mat[u, v] != 0:
                            tgt = list(occ)
                            tgt[u] -= 1
                            tgt[2 + v] += 1
                            v_sec[idx_n[tuple(tgt)], col] -= (1.0 / r) * np.conj(q_mat[u, v]) * np.sqrt(occ[u] * tgt[2 + v])
            trot_n = trot_n @ expm(0.5 * beta * g_gh * (v_sec @ v_sec))
        z_fock += float(np.trace(trot_n).real)
    assert abs(z_quad - z_fock) < 1e-9, f"Quadrature {z_quad} vs Fock trace {z_fock}"

    # 5e. Inter-orbital hopping: check Theorem 3 explicit bound vs large-r double-pole crossing
    t_hop = 0.2
    eps_hop = 1.5
    h_kin = np.block([[eps_hop * np.eye(2), -t_hop * np.eye(2)], [-t_hop * np.eye(2), eps_hop * np.eye(2)]])
    # At r = 2: lambda_min = 1.5 - 0.5*(2 + 0.5)*0.2 = 1.25 > ln(2) = 0.6931 -> safe!
    eh_half = expm(-0.5 * h_kin)
    prop_safe = eh_half @ expm((np.pi / 2.0) * build_b_mats(2.0)[0]) @ eh_half
    assert np.linalg.norm(prop_safe, ord=2) < np.exp(-1.25) * 2.0 + 1e-12 < 1.0

    # At r = 30: real Kramers eigenvalue pair crosses > 1!
    prop_unsafe = eh_half @ expm((np.pi / 2.0) * build_b_mats(30.0)[0]) @ eh_half
    max_real_ev = np.max(np.linalg.eigvals(prop_unsafe).real)
    assert max_real_ev > 1.1, f"Expected eigenvalue crossing > 1 at large r, got {max_real_ev}"


def check_bargmann_contraction_identity() -> None:
    """Verify Appendix A identity T^dag (I - F^dag F) T = eta_ph - M^dag eta_ph M."""
    rng = np.random.default_rng(271828)
    for num_modes in (1, 2, 3):
        z_blk = np.zeros((num_modes, num_modes))
        i_blk = np.eye(num_modes)
        omega = np.block([[z_blk, i_blk], [-i_blk, z_blk]])
        eta = np.block([[i_blk, z_blk], [z_blk, -i_blk]])

        for _ in range(25):
            sym = rng.normal(size=(2 * num_modes, 2 * num_modes)) + 1j * rng.normal(size=(2 * num_modes, 2 * num_modes))
            sym = 0.5 * (sym + sym.T)
            gen = omega @ sym  # Omega * gen = -sym is symmetric -> Omega gen + gen^T Omega = 0
            m_mat = expm(0.3 * gen)
            assert np.allclose(m_mat.T @ omega @ m_mat, omega)

            p_blk = m_mat[:num_modes, :num_modes]
            q_blk = m_mat[:num_modes, num_modes:]
            r_blk = m_mat[num_modes:, :num_modes]
            s_blk = m_mat[num_modes:, num_modes:]
            s_inv = np.linalg.inv(s_blk)
            assert np.allclose(p_blk - q_blk @ s_inv @ r_blk, s_inv.T)

            f_mat = np.block([[q_blk @ s_inv, s_inv.T], [s_inv, -s_inv @ r_blk]])
            assert np.allclose(f_mat, f_mat.T)

            t_mat = np.block([[r_blk, s_blk], [i_blk, z_blk]])
            lhs = t_mat.conj().T @ (np.eye(2 * num_modes) - f_mat.conj().T @ f_mat) @ t_mat
            rhs = eta - m_mat.conj().T @ eta @ m_mat
            assert np.linalg.norm(lhs - rhs) < 1e-12


def main() -> None:
    check_standard_hs()
    print("[PASS] Theorem 1: standard Hermitian-square HS (number-conserving & paired)")

    check_parametric_pumping()
    print("[PASS] Theorem 3 necessity: multi-slice parametric pumping without common S")

    check_two_mode_non_antihermitian()
    print("[PASS] Section 4.1: two-mode non-anti-Hermitian repulsive model & threshold")

    check_theta_plus_rigidity()
    print("[PASS] Theorem 4: Theta^2 = +I anti-Hermitian rigidity")

    check_four_mode_kramers_model()
    print("[PASS] Section 4.3: four-mode Theta^2 = -I sign-free non-anti-Hermitian model & Gauss-Hermite Z")

    check_bargmann_contraction_identity()
    print("[PASS] Appendix A: coherent-state Bargmann contraction identity")

    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
