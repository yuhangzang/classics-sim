"""Construct the essential matrices at all ten Kruppa intersections over QQ[x]/(h)."""

from __future__ import annotations

from sympy import Matrix, Poly, diag, eye, zeros

from .counting import _FRAME, _require, _residual
from .equations import sigma
from .sextics import KruppaSystem


def certify_essential_matrices(system: KruppaSystem) -> tuple[Poly, Matrix]:
    """Return the squarefree eliminant h and a 3 by 3 matrix E(x) of degree < 10.

    Evaluation at each root of h gives one projective essential matrix. Verify
    the lift to A = B = 0, the five matches and the essential matrix equations
    by polynomial remainders, without computing any roots numerically.
    """
    a, b, h, _ = _residual(system)
    z, x = a.gens

    def residue(expr):
        return Poly(expr, x, domain="QQ").rem(h)

    def reduce(expr):
        return residue(expr).as_expr()

    # The linear subresultant l(x) z + m(x) vanishes at every common point.
    # Invert only after reducing l to keep the rational coefficients small.
    linear = next((f for f in a.subresultants(b) if f.degree(z) == 1), None)
    _require(linear is not None, "no linear subresultant for this projection")
    ell = residue(linear.as_expr().coeff(z))
    _require(ell.gcd(h).degree() == 0, "linear subresultant does not separate the solutions")
    z0 = (-residue(linear.as_expr().subs(z, 0)) * ell.invert(h)).rem(h)

    def vanishes(f):
        value = residue(0)
        for j in range(f.degree(z), -1, -1):
            value = (value * z0 + residue(f.as_expr().coeff(z, j))).rem(h)
        return value.is_zero

    _require(vanishes(a) and vanishes(b), "a lifted point misses a sextic")
    s = system
    u = _FRAME * Matrix([x, 1, z0.as_expr()])
    up = [reduce(v) for v in sigma(s.d, s.e, s.dp, s.ep, u)]
    # In triangle coordinates the first three matches require zero diagonal.
    # The null vectors of this matrix have coordinates 1/u and 1/u' respectively.
    skew = Matrix([[0, -1, 1], [1, 0, -1], [-1, 1, 0]])
    f = (diag(*up) * skew * diag(*u)).applyfunc(reduce)
    e = (s.H2.inv().T * f * s.H1.inv()).applyfunc(reduce)

    rays = s.scene.rays_1, s.scene.rays_2
    _require(len(rays[0]) == len(rays[1]) == 5, "expected five point pairs")
    for i, (p, q) in enumerate(zip(*rays), 1):
        _require(reduce((q.T * e * p)[0]) == 0, f"epipolar constraint failed at match {i}")
    gram = (e * e.T).applyfunc(reduce)
    trace = gram.trace()
    _require(residue(trace).gcd(h).degree() == 0, "zero or isotropic essential matrix")
    _require(reduce(e.det()) == 0, "essential determinant failed")
    cubics = (2 * gram - trace * eye(3)) * e
    _require(cubics.applyfunc(reduce) == zeros(3), "Demazure cubics failed")
    return h, e
