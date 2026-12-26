"""Kruppa (1913), Zur Ermittlung eines Objektes aus zwei Perspektiven mit innerer Orientierung, Eqs. (1)–(9)."""

from __future__ import annotations

from dataclasses import dataclass

import sympy as sp
from sympy import Matrix, Poly, Rational, expand, resultant, symbols

from .equations import conics, eq6a, eq6b, minors, sigma
from .scene import RationalStereoScene


def prove_universal_tangency_at_c() -> dict[str, sp.Expr]:
    """The unscaled gradients cancel at c. For smooth isolated branches this
    implies multiplicity at least two, with equality requiring a second-order check.
    """
    u1, u2, u3 = symbols("u1 u2 u3")
    u = (u1, u2, u3)
    k = symbols("d12 d13 d23 d1 d2 d3")
    kp = symbols("d12p d13p d23p d1p d2p d3p")
    d, e = symbols("dx dy dz"), symbols("ex ey ez")
    dp, ep = symbols("dxp dyp dzp"), symbols("exp_ eyp ezp")

    up = sigma(d, e, dp, ep, u)
    A_aff = eq6a(k, kp, u, up).subs(u3, 1)
    B_aff = eq6b(k, kp, u, up).subs(u3, 1)

    origin = {u1: 0, u2: 0}
    res = {
        "A_at_c": expand(A_aff.subs(origin)),
        "B_at_c": expand(B_aff.subs(origin)),
        "dA_du1_plus_dB_du1": expand(sp.diff(A_aff, u1).subs(origin) + sp.diff(B_aff, u1).subs(origin)),
        "dA_du2_plus_dB_du2": expand(sp.diff(A_aff, u2).subs(origin) + sp.diff(B_aff, u2).subs(origin)),
    }
    assert all(v == 0 for v in res.values()), f"Tangency identity failed: {res}"
    return res


@dataclass
class KruppaSystem:
    scene: RationalStereoScene
    u: tuple[sp.Symbol, sp.Symbol, sp.Symbol]
    H1: Matrix
    H2: Matrix
    d: Matrix
    e: Matrix
    dp: Matrix
    ep: Matrix
    U1p: sp.Expr
    U2p: sp.Expr
    U3p: sp.Expr
    C: sp.Expr
    Cp: sp.Expr
    A: Poly
    B: Poly
    u_true: Matrix
    up_true: Matrix

    def cremona_to_cam1_epipole(self, u_pt: Matrix) -> Matrix:
        """Invert the Cremona map (Eq. 5) and undo the projective change of basis."""
        x = Matrix([u_pt[1] * u_pt[2], u_pt[2] * u_pt[0], u_pt[0] * u_pt[1]])
        return self.H1 * x

    def eval_sigma(self, u_pt: Matrix) -> Matrix:
        sub = {self.u[0]: u_pt[0], self.u[1]: u_pt[1], self.u[2]: u_pt[2]}
        return Matrix([self.U1p.subs(sub), self.U2p.subs(sub), self.U3p.subs(sub)])

    def eval_sextics(self, u_pt: Matrix) -> tuple[sp.Expr, sp.Expr]:
        sub = {self.u[0]: u_pt[0], self.u[1]: u_pt[1], self.u[2]: u_pt[2]}
        return self.A.as_expr().subs(sub), self.B.as_expr().subs(sub)

    def has_simple_tangency_at_c(self) -> bool:
        """Independent denominator clearing rescales the gradients. Cancel the
        linear terms before testing the quadratic difference on the common tangent.
        """
        x, y, z = self.u
        a, b = (Poly(f.as_expr().subs(z, 1), x, y) for f in (self.A, self.B))
        if a.TC() or b.TC():
            return False
        ax, ay = a.coeff_monomial(x), a.coeff_monomial(y)
        bx, by = b.coeff_monomial(x), b.coeff_monomial(y)
        if not (ax or ay) or not (bx or by) or ax * by != ay * bx:
            return False
        diff = bx * a - ax * b if ax else by * a - ay * b
        return (
            ay**2 * diff.coeff_monomial(x**2)
            - ay * ax * diff.coeff_monomial(x * y)
            + ax**2 * diff.coeff_monomial(y**2)
        ) != 0


def build_kruppa_system(scene: RationalStereoScene) -> KruppaSystem:
    p1 = scene.rays_1
    p2 = scene.rays_2

    H1 = Matrix.hstack(p1[0], p1[1], p1[2])
    H2 = Matrix.hstack(p2[0], p2[1], p2[2])
    if H1.det() == 0 or H2.det() == 0:
        raise ValueError("First three image points must form a non-degenerate triangle in both views.")

    H1_inv = H1.inv()
    H2_inv = H2.inv()
    d, e = H1_inv * p1[3], H1_inv * p1[4]
    dp, ep = H2_inv * p2[3], H2_inv * p2[4]

    # Image of absolute conic x^T x = 0 under y = H^{-1} x is y^T (H^T H) y = 0
    k, kp = minors(H1.T * H1), minors(H2.T * H2)

    o1 = H1_inv * scene.epipole_1_cam
    o2 = H2_inv * scene.epipole_2_cam
    u_true = Matrix([1 / o1[0], 1 / o1[1], 1 / o1[2]])
    up_true = Matrix([1 / o2[0], 1 / o2[1], 1 / o2[2]])

    u = symbols("u1 u2 u3")
    U1p, U2p, U3p = up = tuple(expand(c) for c in sigma(d, e, dp, ep, u))
    C, Cp = conics(k, u)[2], conics(kp, up)[2]
    A = Poly(expand(eq6a(k, kp, u, up)), *u, domain="QQ").clear_denoms()[1]
    B = Poly(expand(eq6b(k, kp, u, up)), *u, domain="QQ").clear_denoms()[1]

    return KruppaSystem(
        scene=scene,
        u=u,
        H1=H1,
        H2=H2,
        d=d,
        e=e,
        dp=dp,
        ep=ep,
        U1p=U1p,
        U2p=U2p,
        U3p=U3p,
        C=C,
        Cp=Cp,
        A=A,
        B=B,
        u_true=u_true,
        up_true=up_true,
    )


def verify_resultant_decomposition_mod_p(
    sys: KruppaSystem, p: int = 1000003
) -> dict[str, int]:
    """The “genuine” tally counts residual degrees after removing known extraneous factors."""
    u1, u2, u3 = sys.u
    S = Matrix([[1, 2, 3], [1, 5, 7], [2, 3, 11]])
    S_inv = S.inv()
    v1, v2, v3 = symbols("v1 v2 v3")
    u_vec = S * Matrix([v1, v2, v3])
    subs_map = {u1: u_vec[0], u2: u_vec[1], u3: u_vec[2]}

    def to_gf(expr: sp.Expr) -> Poly:
        poly_zz = Poly(expand(expr), u1, u2, u3, domain="QQ").clear_denoms()[1]
        return Poly(expand(poly_zz.as_expr().subs(subs_map)), v1, v2, v3, domain=sp.GF(p))

    As = Poly(expand(sys.A.as_expr().subs(subs_map)), v1, v2, v3, domain=sp.GF(p))
    Bs = Poly(expand(sys.B.as_expr().subs(subs_map)), v1, v2, v3, domain=sp.GF(p))
    Cs, Cps = to_gf(sys.C), to_gf(sys.Cp)
    U1s, U2s, U3s = to_gf(sys.U1p), to_gf(sys.U2p), to_gf(sys.U3p)

    def res_v1(P1: Poly, P2: Poly) -> Poly:
        return Poly(
            resultant(
                Poly(P1.as_expr().subs(v2, 1), v3, v1, domain=sp.GF(p)),
                Poly(P2.as_expr().subs(v2, 1), v3, v1, domain=sp.GF(p)),
                v3,
            ),
            v1,
            domain=sp.GF(p),
        )

    res_AB = res_v1(As, Bs)
    res_CCp = res_v1(Cs, Cps)
    gcd_U = sp.gcd(res_v1(U1s, U2s), res_v1(U1s, U3s))

    def proj_mod(pt: list[Rational]) -> int:
        vv = S_inv * Matrix(pt)
        r = Rational(vv[0]) / Rational(vv[1])
        return (int(r.p) * pow(int(r.q), -1, p)) % p

    known = {
        "a": proj_mod([Rational(1), Rational(0), Rational(0)]),
        "b": proj_mod([Rational(0), Rational(1), Rational(0)]),
        "c": proj_mod([Rational(0), Rational(0), Rational(1)]),
        "d_bar": proj_mod([1 / sys.d[0], 1 / sys.d[1], 1 / sys.d[2]]),
        "e_bar": proj_mod([1 / sys.e[0], 1 / sys.e[1], 1 / sys.e[2]]),
        "u_true": proj_mod([sys.u_true[0], sys.u_true[1], sys.u_true[2]]),
    }

    tally = {
        "bezout_total": res_AB.degree(),
        "a": 0,
        "b": 0,
        "c": 0,
        "d_bar": 0,
        "e_bar": 0,
        "p_bar": 0,
        "conic_C_other": 0,
        "genuine": 0,
        "u_true_found": 0,
    }

    _, facs = res_AB.factor_list()
    for f, mult in facs:
        contrib = f.degree() * mult
        matched_named = None
        if f.degree() == 1:
            r = (-int(f.nth(0)) * pow(int(f.nth(1)), -1, p)) % p
            for name, pr in known.items():
                if pr == r:
                    matched_named = name
                    break
        if matched_named in ("a", "b", "c", "d_bar", "e_bar"):
            tally[matched_named] += contrib
        elif sp.rem(gcd_U, f).is_zero:
            tally["p_bar"] += contrib
        elif sp.rem(res_CCp, f).is_zero:
            tally["conic_C_other"] += contrib
        else:
            tally["genuine"] += contrib
            if matched_named == "u_true":
                tally["u_true_found"] += contrib

    tally["extraneous_total"] = (
        tally["a"]
        + tally["b"]
        + tally["c"]
        + tally["d_bar"]
        + tally["e_bar"]
        + tally["p_bar"]
        + tally["conic_C_other"]
    )
    return tally
