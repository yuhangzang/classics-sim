"""The forward map from Kruppa's intersections to projective essential matrices."""

from dataclasses import replace

import pytest
from sympy import Matrix, Poly, diag, expand, symbols, zeros

from classics_sim.kruppa1913 import (
    build_kruppa_system,
    certify_essential_matrices,
    default_scene,
    second_scene,
)
from classics_sim.kruppa1913.equations import conics, eq6, eq6a, eq6b, minors


@pytest.mark.claim("K9")
def test_kruppa_conics_are_gram_entries():
    u, v = symbols("u1:4"), symbols("v1:4")
    d, dp = symbols("d1:4"), symbols("p1:4")
    w = Matrix([[1, 0], [0, 1], [-1, -1]])
    j = Matrix([[0, -1], [1, 0]])
    f = diag(*v) * w * j * w.T * diag(*u)
    assert expand((Matrix(dp).T * f * Matrix(d))[0] - eq6(d, dp, u, v)) == 0

    # For S = H^T H, adj(S) clears the denominator det(S) in L^T L.
    s = Matrix(3, 3, lambda i, k: symbols(f"s{min(i, k)}{max(i, k)}"))
    m, n, c = conics(minors(s), u)
    gram = w.T * diag(*u) * s.adjugate() * diag(*u) * w
    assert (gram - Matrix([[n, c], [c, m]])).applyfunc(expand) == zeros(2)

    # The off-diagonal entries of adj(G) G' recover the sextic equations.
    k, kp = symbols("k0:6"), symbols("p0:6")
    m, n, c = conics(k, u)
    mp, np_, cp = conics(kp, v)
    product = Matrix([[m, -c], [-c, n]]) * Matrix([[np_, cp], [cp, mp]])
    assert expand(product[0, 1] - eq6a(k, kp, u, v)) == 0
    assert expand(product[1, 0] - eq6b(k, kp, u, v)) == 0


@pytest.mark.claim("K9", "certify_essential_matrices")
@pytest.mark.parametrize("scene", [default_scene(), second_scene()], ids=["first", "second"])
def test_exact_essential_matrices_from_intersections(scene):
    h, e = certify_essential_matrices(build_kruppa_system(scene))
    assert h.domain.is_QQ and h.degree() == 10 and h.is_sqf
    x = h.gen
    assert all(Poly(entry, x, domain="QQ").degree() < h.degree() for entry in e)
    # The known rational pose must occur in the output, up to a common scale.
    true = scene.essential_true
    i = next(k for k, value in enumerate(true) if value)
    for root in h.ground_roots():
        found = e.subs(x, root)
        if found[i] and found * true[i] == true * found[i]:
            break
    else:
        pytest.fail("the exact matrices miss the ground truth")


def test_exact_check_detects_a_changed_match():
    # Keep the two sextics fixed but check their matrices against a different fifth pair.
    scene = default_scene()
    s = build_kruppa_system(scene)
    changed = replace(scene, points_3d=(*scene.points_3d[:4], Matrix([2, 3, 5])))
    with pytest.raises(ValueError, match="epipolar constraint failed at match 5"):
        certify_essential_matrices(replace(s, scene=changed))
