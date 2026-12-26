"""Lower bounds and a rational witness certifying the generic count of ten solutions."""

from __future__ import annotations

import sympy as sp
from sympy import Matrix, Poly, symbols

from .equations import bracket, conics, minors
from .sextics import KruppaSystem, verify_resultant_decomposition_mod_p

EXCLUDED = {"a": 3, "b": 3, "c": 2, "d_bar": 4, "e_bar": 4, "p_bar": 4}


def corner_c_form(k, u):
    """Q: what M is to the corner a and N to the corner b, for the corner c. It has no u3."""
    _, d13, d23, _, _, d3 = k
    return d13 * u[1] ** 2 + d23 * u[0] ** 2 + 2 * d3 * u[0] * u[1]


def corner_c_equation(k, kp, u, up):
    """Q C' - Q' C, which equals (6a) + (6b) because M + N = 2C + Q."""
    return corner_c_form(k, u) * conics(kp, up)[2] - corner_c_form(kp, up) * conics(k, u)[2]


def sigma_factors(d, e, dp, ep):
    """Matrices X and Y with Σ(u) = Xu × Yu."""
    def factor(p, q):
        rows = ((0, p[1], -p[2]), (-p[0], 0, p[2]), (p[0], -p[1], 0))
        return Matrix(3, 3, lambda i, j: q[i] * rows[i][j])

    return factor(d, dp), factor(e, ep)


def singular_member(d, e, dp, ep):
    """The singular matrix sX + tY other than X and Y themselves. Its kernel is p̄."""
    x, y = sigma_factors(d, e, dp, ep)
    # det(sX + tY) = st(gs + ht), because X and Y are singular.
    g = sum(Matrix.vstack(*(y[i, :] if i == j else x[i, :] for i in range(3))).det() for j in range(3))
    h = sum(Matrix.vstack(*(x[i, :] if i == j else y[i, :] for i in range(3))).det() for j in range(3))
    return h * x - g * y


def third_base_point(d, e, dp, ep):
    """p̄, the base point of Σ that Kruppa finds from Sturm's associated pole."""
    m = singular_member(d, e, dp, ep)
    return m[0, :].cross(m[1, :])


_X, _Z = symbols("x z")
_FRAME = Matrix([[1, 2, 3], [1, 5, 7], [2, 3, 11]])


def _require(condition, message):
    if not condition:
        raise ValueError(message)


def _residual(s: KruppaSystem) -> tuple[Poly, Poly, Poly, dict[str, int]]:
    """Exact resultant decomposition in the chart u = frame · (x, 1, z) over QQ."""
    _require(all((*s.d, *s.e, *s.dp, *s.ep)), "a point lies on a side of the triangle abc")
    chart = dict(zip(s.u, _FRAME * Matrix([_X, 1, _Z])))

    def plane(expr):
        return Poly(sp.expand(expr).xreplace(chart), _Z, _X, domain="QQ")

    a, b, c, cp = map(plane, (s.A.as_expr(), s.B.as_expr(), s.C, s.Cp))
    _require([f.degree(_Z) for f in (a, b, c, cp)] == [6, 6, 2, 4], "bad projection centre")
    meet, conic = a.resultant(b).monic(), c.resultant(cp).monic()
    _require(meet.degree() == 36 and conic.degree() == 8, "common component or intersection at infinity")
    _require(conic.is_sqf, "the conic and quartic need eight distinct projected intersections")

    points = {
        "a": (1, 0, 0), "b": (0, 1, 0), "c": (0, 0, 1),
        "d_bar": [1 / x for x in s.d], "e_bar": [1 / x for x in s.e],
        "p_bar": third_base_point(s.d, s.e, s.dp, s.ep),
    }
    inverse = _FRAME.inv()
    roots, count = set(), {}
    for name, point in points.items():
        w = inverse * Matrix(3, 1, list(point))
        _require(w[1] != 0, f"{name} is undefined or projects to infinity")
        root = w[0] / w[1]
        _require(root not in roots, f"{name} shares a projection with another excluded point")
        roots.add(root)
        factor = Poly(_X - root, _X, domain="QQ")
        # Only a and b occur in both lists. Remove each of them once from the octic.
        shared = name in ("a", "b")
        _require((conic.eval(root) == 0) == shared, f"unexpected conic intersection at {name}")
        if shared:
            conic = conic.exquo(factor)
        count[name] = 0
        while meet.eval(root) == 0:
            meet = meet.exquo(factor)
            count[name] += 1

    _require(count == EXCLUDED, f"unexpected projected multiplicities: {count}")
    _require(meet.is_sqf, "the remaining intersections must have distinct simple projections")
    _require(conic.degree() == 6 and meet.rem(conic).is_zero, "missing conic intersections")
    h = meet.exquo(conic)
    _require(h.degree() == 10, "expected ten residual roots")

    # A nonzero resultant at x rules out vanishing at *any* point of A above x.
    # The final factor excludes isotropic epipoles when constructing E.
    up = (s.U1p, s.U2p, s.U3p)
    m, n, c0 = conics(minors(s.H1.T * s.H1), s.u)
    sides = (*s.u, *bracket(s.d, s.u), *bracket(s.e, s.u), m, n, c0,
             *up, *bracket(s.dp, up), *bracket(s.ep, up), *conics(minors(s.H2.T * s.H2), up))
    for side in (*sides, m * n - c0**2):
        _require(h.gcd(a.resultant(plane(side))).degree() == 0, "a required factor may vanish")
    return a, b, h, {**count, "conic": conic.degree(), "solutions": h.degree()}


def certify_general_count(system: KruppaSystem, p: int | None = None) -> dict[str, int]:
    """Check a witness for the generic open-set conditions over QQ.

    If p is supplied, also compare with the modular resultant check modulo p. A failed check can mean a
    bad projection or bad reduction, even when the scene has ten solutions.
    """
    _, _, _, count = _residual(system)
    if p is not None:
        _require(sp.isprime(p), "the cross-check requires a prime")
        tally = verify_resultant_decomposition_mod_p(system, p)
        modular = {key: tally[key] for key in EXCLUDED}
        modular.update(conic=tally["conic_C_other"], solutions=tally["genuine"])
        _require(modular == count, f"modular cross-check failed at {p}: {modular}")
    return count
