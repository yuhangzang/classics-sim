"""Local orders, witnesses for the generic count, and the two orientations."""

from dataclasses import replace

import numpy as np
import pytest
from sympy import Matrix, Poly, expand, symbols

from classics_sim.kruppa1913 import (
    build_kruppa_system,
    certify_general_count,
    corner_c_equation,
    corner_c_form,
    default_scene,
    poses,
    second_scene,
    singular_member,
    solve_essential_matrix_10,
    third_base_point,
)
from classics_sim.kruppa1913.counting import sigma_factors
from classics_sim.kruppa1913.equations import conics, eq4, eq4a, eq4b, eq6a, eq6b, minors, phi, sigma

U, UP = symbols("u1:4"), symbols("v1:4")
D, E, DP, EP = (symbols(f"{n}1:4") for n in ("d", "e", "dp", "ep"))
K, KP = symbols("k12 k13 k23 k1 k2 k3"), symbols("q12 q13 q23 q1 q2 q3")
SCENES = pytest.mark.parametrize("scene", [default_scene(), second_scene()], ids=["first", "second"])


@pytest.mark.claim("K6")
def test_orders_at_a_b_and_c_are_at_least_kruppas_for_all_values():
    up = sigma(D, E, DP, EP, U)
    for eq, expected in ((eq6a, (3, 1, 1)), (eq6b, (1, 3, 1))):
        monoms = Poly(expand(eq(K, KP, U, up)), *U).monoms()
        assert tuple(min(6 - m[i] for m in monoms) for i in range(3)) == expected


@pytest.mark.claim("K6", "singular_member", "third_base_point")
def test_orders_at_the_base_points_are_at_least_two_for_all_values():
    # (6a) and (6b) are quadratic in u', and u' = Σ(u) vanishes at d̄, ē and p̄.
    t = symbols("t")
    for eq in (eq6a, eq6b):
        assert expand(eq(K, KP, U, [t * v for v in UP]) - t**2 * eq(K, KP, U, UP)) == 0
    # p̄ is the kernel of a singular combination of X and Y, so X p̄ and Y p̄ are parallel.
    x, y = sigma_factors(D, E, DP, EP)
    cross = (x * Matrix(U)).cross(y * Matrix(U))
    assert all(expand(i - j) == 0 for i, j in zip(cross, sigma(D, E, DP, EP, U)))
    assert expand(singular_member(D, E, DP, EP).det()) == 0
    numbers = (1, 2, 5), (3, -1, 4), (2, 7, 1), (1, 3, -2)
    point = third_base_point(*numbers)
    assert any(point) and sigma(*numbers, point) == (0, 0, 0)


@pytest.mark.claim("K7", "corner_c_form", "corner_c_equation")
def test_the_sum_of_the_sextics_has_no_linear_term_at_c():
    # M belongs to the corner a, N to b and Q to c: each is A_ii of Eq. (1) after Φ.
    a = Matrix(3, 3, lambda i, j: symbols(f"a{min(i, j) + 1}{max(i, j) + 1}"))
    x, corner = Matrix(phi(U)), Matrix([0, 0, 1])
    a33 = (x.T * a * x)[0] * a[2, 2] - (x.T * a * corner)[0] ** 2
    assert expand(a33 - U[2] ** 2 * corner_c_form(minors(a), U)) == 0

    m, n, c = conics(K, U)
    assert expand(m + n - 2 * c - corner_c_form(K, U)) == 0
    assert expand(eq6a(K, KP, U, UP) + eq6b(K, KP, U, UP) - corner_c_equation(K, KP, U, UP)) == 0
    # Q is quadratic in u1 and u2. So is Q', because Σ sends c to c'.
    assert Poly(corner_c_form(K, U), U[0], U[1]).is_homogeneous
    assert [expand(v) for v in sigma(D, E, DP, EP, (0, 0, U[2]))][:2] == [0, 0]


@pytest.mark.claim("K10", "certify_general_count")
@SCENES
def test_no_bound_is_exceeded_and_ten_general_solutions_remain(scene):
    count = certify_general_count(build_kruppa_system(scene))
    assert count == {"a": 3, "b": 3, "c": 2, "d_bar": 4, "e_bar": 4, "p_bar": 4,
                     "conic": 6, "solutions": 10}


@pytest.mark.claim("K10", "certify_general_count")
def test_the_count_does_not_depend_on_the_prime():
    system = build_kruppa_system(default_scene())
    assert certify_general_count(system, p=998244353) == certify_general_count(system)


def test_double_line_is_not_a_generic_conic():
    # The first three rays are orthogonal. C becomes a double line and the
    # intersections of C and C' at a and b have multiplicity two apiece.
    points = [(1, 0, 1), (-1, 1, 1), (-1, -2, 1), (1, -1, 6), (2, 1, 7)]
    scene = replace(default_scene(), points_3d=tuple(map(Matrix, points)))
    s = build_kruppa_system(scene)
    assert s.C == 6 * s.u[2] ** 2
    assert s.A.gcd(s.B).total_degree() == 0
    assert Poly(s.C, *s.u).gcd(Poly(s.Cp, *s.u)).total_degree() == 0
    with pytest.raises(ValueError, match="eight distinct"):
        certify_general_count(s)


@pytest.mark.claim("K10")
def test_rational_equations_alone_admit_points_on_ab():
    # At x3 = x3' = 0 the two ratios (4) reduce to 1 and both conic
    # ratios to -1, yet the line ab cannot cut the pencil at its vertex.
    x, xp = (2, 3, 0), (5, 7, 0)
    for d, dp in ((D, DP), (E, EP)):
        assert expand(eq4(d, dp, x, xp)) == 0
    assert expand(eq4a(K, KP, x, xp)) == expand(eq4b(K, KP, x, xp)) == 0
    assert phi(phi(x)) == phi(phi(xp)) == (0, 0, 0)


@pytest.mark.claim("K11", "poses")
@SCENES
def test_each_epipole_pair_gives_two_orientations(scene):
    found = []
    for essential in solve_essential_matrix_10(scene):
        pair = poses(essential)
        for r, t in pair:
            cross = np.array([[0, -t[2], t[1]], [t[2], 0, -t[0]], [-t[1], t[0], 0]])
            assert np.allclose(r.T @ r, np.eye(3), atol=1e-7)
            assert np.allclose(np.cross(r[0], r[1]) @ r[2], 1, atol=1e-7)
            assert np.allclose(cross @ r, essential, atol=1e-7)
        (r1, t), (r2, _) = pair
        half_turn = 2 * np.outer(t, t) / (t @ t) - np.eye(3)
        assert np.allclose(half_turn @ r1, r2, atol=1e-7)
        found += [r1, r2]
    assert min(np.abs(p - q).max() for i, p in enumerate(found) for q in found[:i]) > 1e-3
    assert len(found) == 20
    true = np.array(scene.R.tolist(), dtype=float)
    assert min(np.abs(r - true).max() for r in found) < 1e-9


@pytest.mark.claim("K11", "poses")
@pytest.mark.parametrize("scale", [1e-6, -1e-200, 1e200, 1e-100j, 3 - 4j])
def test_poses_preserves_projective_scale(scale):
    scene = default_scene()
    e = np.array(scene.essential_true.tolist(), dtype=float)
    true = np.array(scene.R.tolist(), dtype=float)
    pair = poses(scale * e)
    assert len(pair) == 2
    for r, t in pair:
        # Compare after removing the input scale, even when squaring it underflows.
        x, y, z = t / scale
        cross = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
        np.testing.assert_allclose(cross @ r, e, atol=1e-12, rtol=1e-12)
        np.testing.assert_allclose(r.T @ r, np.eye(3), atol=1e-12, rtol=1e-12)
        np.testing.assert_allclose(np.cross(r[0], r[1]) @ r[2], 1, atol=1e-12, rtol=1e-12)
    assert min(np.abs(r - true).max() for r, _ in pair) < 1e-12


def test_poses_rejects_degenerate_matrices():
    with pytest.raises(ValueError, match="zero matrix"):
        poses(np.zeros((3, 3)))
    # A nonzero complex translation can satisfy t^T t = 0.
    with pytest.raises(ValueError, match="isotropic"):
        poses(np.array([[0, 0, 1j], [0, 0, -1], [-1j, 1, 0]]))
    with pytest.raises(ValueError, match="finite"):
        poses(np.full((3, 3), np.nan))


def test_a_special_position_is_rejected():
    # The fourth point lies in the plane of the first two rays, so d falls on the side ab.
    scene = default_scene()
    a, b, c, _, e = scene.points_3d
    with pytest.raises(ValueError, match="side of the triangle"):
        certify_general_count(build_kruppa_system(replace(scene, points_3d=(a, b, c, a + 2 * b, e))))
