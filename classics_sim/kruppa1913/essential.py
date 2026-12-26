"""Independent modern 5-point essential-matrix solver (Demazure 1988 / Nistér 2004)
and numerical substitution into Kruppa's 1913 sextics A = 0, B = 0.
"""

from __future__ import annotations

import numpy as np
import sympy as sp

from .scene import RationalStereoScene
from .sextics import KruppaSystem


def _five_point_nullspace(scene: RationalStereoScene) -> np.ndarray:
    """Compute the 4D nullspace basis E1, E2, E3, E4 of the five epipolar equations x2^T E x1 = 0."""
    rows = []
    for x1, x2 in zip(scene.rays_1, scene.rays_2):
        v1 = np.array([float(x1[0]), float(x1[1]), float(x1[2])], dtype=np.float64)
        v2 = np.array([float(x2[0]), float(x2[1]), float(x2[2])], dtype=np.float64)
        # x2^T E x1 = sum_{i,j} x2_i x1_j E_{ij}
        rows.append(np.kron(v2, v1))
    M = np.vstack(rows)  # 5 x 9
    _, _, Vt = np.linalg.svd(M)
    basis = Vt[5:].reshape(4, 3, 3)
    return basis


def _poly_mult_3(p: dict[tuple[int, int, int], float], q: dict[tuple[int, int, int], float]) -> dict[tuple[int, int, int], float]:
    out: dict[tuple[int, int, int], float] = {}
    for (a1, b1, c1), v1 in p.items():
        for (a2, b2, c2), v2 in q.items():
            k = (a1 + a2, b1 + b2, c1 + c2)
            out[k] = out.get(k, 0.0) + v1 * v2
    return out


def _poly_add(p: dict[tuple[int, int, int], float], q: dict[tuple[int, int, int], float], scale: float = 1.0) -> dict[tuple[int, int, int], float]:
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, 0.0) + scale * v
    return out


def solve_essential_matrix_10(scene: RationalStereoScene) -> list[np.ndarray]:
    """Solve the modern Demazure/Nistér five-point system:
        x2_i^T E x1_i = 0  (i = 1..5),
        det(E) = 0,
        2 E E^T E - tr(E E^T) E = 0,
    returning all 10 complex essential matrices (normalized to unit Frobenius norm).
    Uses the classic 10x20 Macaulay elimination -> 10x10 action matrix on monomials in (x, y, z)
    with E = x E1 + y E2 + z E3 + E4.
    """
    X, Y, Z, W = _five_point_nullspace(scene)
    # Build 3x3 matrix of linear polynomials in (x, y, z)
    E = [
        [
            {(1, 0, 0): X[i, j], (0, 1, 0): Y[i, j], (0, 0, 1): Z[i, j], (0, 0, 0): W[i, j]}
            for j in range(3)
        ]
        for i in range(3)
    ]

    # EET[i][j] = sum_k E[i][k] * E[j][k]
    EET = [[{} for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            acc: dict[tuple[int, int, int], float] = {}
            for k in range(3):
                acc = _poly_add(acc, _poly_mult_3(E[i][k], E[j][k]))
            EET[i][j] = acc

    tr = _poly_add(_poly_add(EET[0][0], EET[1][1]), EET[2][2])

    # 9 trace-constraint cubics: 2 E E^T E - tr(E E^T) E = 0
    eqs: list[dict[tuple[int, int, int], float]] = []
    for i in range(3):
        for j in range(3):
            acc = {}
            for k in range(3):
                acc = _poly_add(acc, _poly_mult_3(EET[i][k], E[k][j]), 2.0)
            acc = _poly_add(acc, _poly_mult_3(tr, E[i][j]), -1.0)
            eqs.append(acc)

    # 10th cubic: det(E) = 0
    def det3(M):
        t1 = _poly_mult_3(M[0][0], _poly_add(_poly_mult_3(M[1][1], M[2][2]), _poly_mult_3(M[1][2], M[2][1]), -1.0))
        t2 = _poly_mult_3(M[0][1], _poly_add(_poly_mult_3(M[1][0], M[2][2]), _poly_mult_3(M[1][2], M[2][0]), -1.0))
        t3 = _poly_mult_3(M[0][2], _poly_add(_poly_mult_3(M[1][0], M[2][1]), _poly_mult_3(M[1][1], M[2][0]), -1.0))
        return _poly_add(_poly_add(t1, t2, -1.0), t3, 1.0)

    eqs.append(det3(E))

    # All 20 monomials of degree <= 3 ordered as:
    # 10 eliminated degree-3 monomials first, then 10 basis monomials (degree <= 2)
    elim_mons = [
        (3, 0, 0), (2, 1, 0), (1, 2, 0), (0, 3, 0),
        (2, 0, 1), (1, 1, 1), (0, 2, 1),
        (1, 0, 2), (0, 1, 2), (0, 0, 3),
    ]
    basis_mons = [
        (2, 0, 0), (1, 1, 0), (0, 2, 0),
        (1, 0, 1), (0, 1, 1), (0, 0, 2),
        (1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0),
    ]
    all_mons = elim_mons + basis_mons
    A_mat = np.zeros((10, 20), dtype=np.float64)
    for r, eq in enumerate(eqs):
        for c, mon in enumerate(all_mons):
            A_mat[r, c] = eq.get(mon, 0.0)

    # Express the 10 degree-3 monomials in terms of the 10 basis monomials:
    # A_elim * m_elim + A_basis * m_basis = 0 => m_elim = -A_elim^{-1} A_basis * m_basis
    M_reduce = -np.linalg.solve(A_mat[:, :10], A_mat[:, 10:])

    # Action matrix for multiplication by z on basis_mons:
    # z * basis_mons[i] is either in basis_mons or in elim_mons!
    basis_idx = {m: i for i, m in enumerate(basis_mons)}
    elim_idx = {m: i for i, m in enumerate(elim_mons)}
    Mz = np.zeros((10, 10), dtype=np.float64)
    for i, (a, b, c) in enumerate(basis_mons):
        zm = (a, b, c + 1)
        if zm in basis_idx:
            Mz[i, basis_idx[zm]] = 1.0
        else:
            Mz[i, :] = M_reduce[elim_idx[zm], :]

    # Eigenvectors of Mz^T? Wait: Mz * m_basis = z * m_basis!
    # So right eigenvectors of Mz give the evaluated basis vector m_basis at each of the 10 solutions!
    eigvals, eigvecs = np.linalg.eig(Mz)
    solutions: list[np.ndarray] = []
    for k in range(10):
        v = eigvecs[:, k]
        # Normalize so constant monomial (0,0,0) = index 9 equals 1
        v = v / v[9]
        xv, yv, zv = v[6], v[7], v[8]
        Ek = xv * X + yv * Y + zv * Z + W
        Ek = Ek / np.linalg.norm(Ek)
        # Verify Demazure constraints numerically (explicit 3x3 det avoids LU warning on singular rank-2 E)
        EETk = Ek @ Ek.T
        res_tr = np.linalg.norm(2 * EETk @ Ek - np.trace(EETk) * Ek)
        det_ek = (
            Ek[0, 0] * (Ek[1, 1] * Ek[2, 2] - Ek[1, 2] * Ek[2, 1])
            - Ek[0, 1] * (Ek[1, 0] * Ek[2, 2] - Ek[1, 2] * Ek[2, 0])
            + Ek[0, 2] * (Ek[1, 0] * Ek[2, 1] - Ek[1, 1] * Ek[2, 0])
        )
        res_det = abs(det_ek)
        assert res_tr < 1e-8 and res_det < 1e-8, f"Essential residual too large: {res_tr}, {res_det}"
        solutions.append(Ek)
    return solutions


def cross_check_epipoles(
    scene: RationalStereoScene, sys: KruppaSystem
) -> dict[str, float | int]:
    """Report sextic residuals, projective separation and error against the known pose.

    This one-way numerical check neither enumerates Kruppa's residual intersections
    nor rules out extraneous intersections.
    """
    Es = solve_essential_matrix_10(scene)
    H1_inv = np.array(sys.H1.inv().tolist(), dtype=np.complex128)
    u1, u2, u3 = sys.u
    A_fn = sp.lambdify((u1, u2, u3), sys.A.as_expr(), "numpy")
    B_fn = sp.lambdify((u1, u2, u3), sys.B.as_expr(), "numpy")

    epipoles_u: list[np.ndarray] = []
    max_A_rel = 0.0
    max_B_rel = 0.0
    A_scale = float(max(abs(c) for c in sys.A.coeffs()))
    B_scale = float(max(abs(c) for c in sys.B.coeffs()))

    for Ek in Es:
        # Right null vector of Ek gives view-1 camera epipole: Ek @ e1 = 0
        # Use complex SVD: for complex matrix Ek, Vt[-1].conj() is the right null vector!
        _, _, Vh = np.linalg.svd(Ek)
        e1_cam = Vh[-1].conj()
        o1 = H1_inv @ e1_cam
        if not np.isfinite(o1).all() or (o1 == 0).any():
            raise ValueError("Epipole outside the reciprocal coordinate chart")
        u_pt = np.array([1.0 / o1[0], 1.0 / o1[1], 1.0 / o1[2]], dtype=np.complex128)
        u_pt = u_pt / np.linalg.norm(u_pt)
        epipoles_u.append(u_pt)
        valA = abs(complex(A_fn(u_pt[0], u_pt[1], u_pt[2]))) / A_scale
        valB = abs(complex(B_fn(u_pt[0], u_pt[1], u_pt[2]))) / B_scale
        if not np.isfinite([valA, valB]).all():
            raise ValueError("Non-finite sextic residual")
        max_A_rel = max(max_A_rel, valA)
        max_B_rel = max(max_B_rel, valB)

    # Check all 10 projective points are pairwise distinct
    min_pair_dist = min(
        np.linalg.norm(
            np.cross(epipoles_u[i], epipoles_u[j])
        )
        for i in range(10)
        for j in range(i + 1, 10)
    )

    # Check ground-truth epipole matches one of the 10
    u_true_np = np.array([complex(sys.u_true[0]), complex(sys.u_true[1]), complex(sys.u_true[2])])
    u_true_np = u_true_np / np.linalg.norm(u_true_np)
    gt_dist = min(float(np.linalg.norm(np.cross(u_true_np, pt))) for pt in epipoles_u)

    return {
        "num_solutions": len(epipoles_u),
        "max_A_rel_residual": max_A_rel,
        "max_B_rel_residual": max_B_rel,
        "min_pairwise_proj_sep": float(min_pair_dist),
        "ground_truth_match_err": gt_dist,
    }


# Compatibility for callers of the original numerical report.
verify_bijection_with_kruppa = cross_check_epipoles
