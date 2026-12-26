"""Derives each of Kruppa's numbered equations from the one before it, with every quantity symbolic,
then checks that breaking an input breaks the result.
"""

from dataclasses import dataclass

import pytest
from sympy import Matrix, Poly, Rational, cancel, diff, expand, factor, symbols

from classics_sim.kruppa1913 import (
    RationalStereoScene,
    build_kruppa_system,
    default_scene,
    second_scene,
    solve_essential_matrix_10,
)
from classics_sim.kruppa1913.equations import (
    eq4, eq4a, eq4b, eq6, eq6a, eq6b, eq8, minors, phi, sigma, tangent_form,
)

U, UP = symbols("u1:4"), symbols("v1:4")
D, E, DP, EP = (symbols(f"{n}1:4") for n in ("d", "e", "dp", "ep"))
K, KP = symbols("k12 k13 k23 k1 k2 k3"), symbols("q12 q13 q23 q1 q2 q3")
SCENES = pytest.mark.parametrize("scene", [default_scene(), second_scene()], ids=["first", "second"])


@pytest.mark.claim("K1", "minors", "tangent_form")
def test_eq1_tangents_from_the_epipole():
    a = Matrix(3, 3, lambda i, j: symbols(f"a{min(i, j) + 1}{max(i, j) + 1}"))
    x, (y1, y2) = Matrix(symbols("x1:4")), symbols("y1 y2")
    y = Matrix([y1, y2, 0])

    def q(p, r):
        return (p.T * a * r)[0]

    # The line xy touches the conic exactly when this discriminant vanishes.
    discriminant = q(x, x) * q(y, y) - q(x, y) ** 2
    a11, a12, a22 = tangent_form(minors(a), x)
    assert expand(a11 * y1**2 + 2 * a12 * y1 * y2 + a22 * y2**2 - discriminant) == 0


@pytest.mark.claim("K2", "eq4")
def test_eq4_follows_from_eq3():
    a, b, x3, x3p = symbols("a b x3 x3p")
    x = (*symbols("x1 x2"), x3)
    xp = (a * x[0], b * x[1], x3p)
    # (3) also asks that (d'x')_2 : (d'x')_1 = a (dx)_2 : b (dx)_1, with (dx)_1 = d2 x3 - d3 x2.
    dx1, dx2 = D[1] * x3 - D[2] * x[1], D[2] * x[0] - D[0] * x3
    s = symbols("s")
    dp1 = cancel((DP[2] * xp[0] - s * a * dx2) / x3p)
    dp2 = cancel((DP[2] * xp[1] + s * b * dx1) / x3p)
    assert cancel(eq4(D, (dp1, dp2, DP[2]), x, xp)) == 0

    # The third line of (3), used to eliminate A'11, A'12 and A'22.
    a11, a12, a22 = symbols("A11 A12 A22")
    b11, b12, b22 = a11 / a**2, a12 / (a * b), a22 / b**2
    assert cancel(a11 * x[0] * b12 * xp[1] - b11 * xp[0] * a12 * x[1]) == 0
    assert cancel(a22 * x[1] * b12 * xp[0] - b22 * xp[1] * a12 * x[0]) == 0


@pytest.mark.claim("K2", "eq4", "eq4a", "eq4b")
@SCENES
def test_eq4_holds_at_the_true_epipoles(scene):
    s = build_kruppa_system(scene)
    x, xp = s.H1.inv() * scene.epipole_1_cam, s.H2.inv() * scene.epipole_2_cam
    k, kp = minors(s.H1.T * s.H1), minors(s.H2.T * s.H2)
    assert eq4(s.d, s.dp, x, xp) == eq4(s.e, s.ep, x, xp) == 0
    assert eq4a(k, kp, x, xp) == eq4b(k, kp, x, xp) == 0


@pytest.mark.claim("K3", "phi", "eq6", "eq6a", "eq6b")
def test_eq5_turns_eq4_into_eq6():
    # These are the common factors Kruppa says he divided out.
    x, xp = phi(U), phi(UP)
    (u1, u2, u3), (v1, v2, v3) = U, UP
    assert expand(eq4(D, DP, x, xp) - u1 * u2 * u3 * v1 * v2 * v3 * eq6(D, DP, U, UP)) == 0
    # The minus sign comes from A12, which (6a) and (6b) use with the opposite sign.
    factor_a = -(u1**2) * u2 * u3 * v1**2 * v2 * v3
    factor_b = -u1 * u2**2 * u3 * v1 * v2**2 * v3
    assert expand(eq4a(K, KP, x, xp) - factor_a * eq6a(K, KP, U, UP)) == 0
    assert expand(eq4b(K, KP, x, xp) - factor_b * eq6b(K, KP, U, UP)) == 0


@pytest.mark.claim("K3", "phi", "eq6")
def test_eq4_and_eq6_differ_when_a_coordinate_is_zero():
    # The factor divided out above is zero here, so (4) holds and (6) does not.
    d, u, up = (1, 1, 1), (0, 1, 1), (1, 2, 1)
    assert eq4(d, d, phi(u), phi(up)) == 0
    assert eq6(d, d, u, up) == -1


@pytest.mark.claim("K4", "sigma")
def test_eq7_solves_eq6():
    up = sigma(D, E, DP, EP, U)
    assert expand(eq6(D, DP, U, up)) == 0
    assert expand(eq6(E, EP, U, up)) == 0


@pytest.mark.claim("K4", "sigma")
def test_eq7_is_the_only_solution_unless_it_vanishes():
    # Both equations (6) are linear in u'. Σ is the cross product of their coefficients, so it is
    # zero exactly when the two equations are dependent.
    first = Matrix([diff(eq6(D, DP, U, UP), v) for v in UP])
    second = Matrix([diff(eq6(E, EP, U, UP), v) for v in UP])
    assert expand(first.dot(UP) - eq6(D, DP, U, UP)) == 0
    assert (first.cross(second) - Matrix(sigma(D, E, DP, EP, U))).expand() == Matrix([0, 0, 0])
    # At d̄ the first equation disappears, and Σ gives no point.
    d_bar = [1 / c for c in D]
    assert [cancel(c) for c in sigma(D, E, DP, EP, d_bar)] == [0, 0, 0]


@pytest.mark.claim("K5", "eq8")
def test_eq8_is_eq7_on_the_side_u3():
    u1, u2, _ = U
    side = sigma(D, E, DP, EP, (u1, u2, 0))
    assert all(expand(p - q) == 0 for p, q in zip(side, eq8(D, E, DP, EP, u1, u2)))


def _order_at(f, u, point):
    """Lowest degree in the Taylor expansion of `f` at `point`."""
    i = next(i for i, c in enumerate(point) if c)
    x, y = symbols("x y")
    local = iter((x, y))
    sub = {v: 1 if j == i else point[j] / point[i] + next(local) for j, v in enumerate(u)}
    return min(sum(m) for m in Poly(expand(f.as_expr().subs(sub, simultaneous=True)), x, y).monoms())


@pytest.mark.claim("K6", "build_kruppa_system")
@SCENES
def test_orders_of_the_sextics_at_the_excluded_points(scene):
    s = build_kruppa_system(scene)
    d_bar, e_bar = ([1 / c for c in v] for v in (s.d, s.e))
    expected = {(1, 0, 0): (3, 1), (0, 1, 0): (1, 3), (0, 0, 1): (1, 1),
                tuple(d_bar): (2, 2), tuple(e_bar): (2, 2)}
    for point, orders in expected.items():
        point = [Rational(c) for c in point]
        assert (_order_at(s.A, s.u, point), _order_at(s.B, s.u, point)) == orders
        assert s.A.as_expr().subs(dict(zip(s.u, point))) == 0


@pytest.mark.claim("K7")
def test_kruppas_argument_at_c_stops_at_one_curve():
    # He shows that c is a simple root of A on the side u2 = 0, which is right. So is the same
    # statement for B on u1 = 0. Neither says how the two curves meet each other.
    u1, u2, _ = U
    twist = (DP[0] * EP[1] - DP[1] * EP[0]) ** 2
    for eq, point, t, minor in ((eq6a, (u1, 0, 1), u1, K[4]), (eq6b, (0, u2, 1), u2, K[3])):
        f = Poly(expand(eq(K, KP, point, sigma(D, E, DP, EP, point))), t)
        assert f.nth(0) == 0
        assert factor(diff(f.nth(1), KP[0]) + D[2] ** 2 * E[2] ** 2 * minor * twist) == 0


@pytest.mark.claim("K9", "solve_essential_matrix_10")
@SCENES
def test_ten_modern_epipoles_are_not_excluded_points(scene):
    # Ten distinct common points outside the excluded set fill the residual degree of ten.
    import numpy as np
    from sympy import lambdify

    s = build_kruppa_system(scene)
    f = lambdify(s.u, [s.A.as_expr(), s.B.as_expr(), s.C, s.U1p, s.U2p, s.U3p], "numpy")
    scale = [max(abs(float(c)) for c in Poly(p.as_expr(), *s.u).coeffs())
             for p in (s.A, s.B, s.C, s.U1p, s.U2p, s.U3p)]
    h_inv = np.array(s.H1.inv().tolist(), dtype=complex)
    points = []
    for essential in solve_essential_matrix_10(scene):
        u = 1 / (h_inv @ np.linalg.svd(essential)[2][-1].conj())
        u /= np.linalg.norm(u)
        a, b, c, *up = (abs(v) / w for v, w in zip(f(*u), scale))
        assert max(a, b) < 1e-9
        assert c > 1e-6 and max(up) > 1e-6 and min(abs(u)) > 1e-6
        points.append(u)
    gaps = [np.linalg.norm(np.cross(p, q)) for i, p in enumerate(points) for q in points[:i]]
    assert len(points) == 10 and min(gaps) > 1e-3


@dataclass(frozen=True)
class MismatchedScene(RationalStereoScene):
    """The fifth point is matched to the wrong image point in the second view."""

    @property
    def rays_2(self):
        *rest, last = super().rays_2
        return (*rest, last + Matrix([1, 0, 0]))


def test_a_wrong_match_moves_the_curves_off_the_true_epipole():
    good = default_scene()
    s = build_kruppa_system(MismatchedScene(good.R, good.t, good.points_3d))
    assert s.eval_sigma(s.u_true).cross(s.up_true) != Matrix([0, 0, 0])
    assert all(v != 0 for v in s.eval_sextics(s.u_true))


@pytest.mark.parametrize("index", range(6))
def test_a_sign_error_in_any_minor_is_caught(index):
    s = build_kruppa_system(default_scene())
    k, kp = list(minors(s.H1.T * s.H1)), minors(s.H2.T * s.H2)
    assert eq6a(k, kp, s.u_true, s.up_true) == eq6b(k, kp, s.u_true, s.up_true) == 0
    k[index] = -k[index]
    assert (eq6a(k, kp, s.u_true, s.up_true), eq6b(k, kp, s.u_true, s.up_true)) != (0, 0)
