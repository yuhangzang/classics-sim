"""Four-layer exact algebraic & cross-validation test suite for Kruppa (1913)."""

from sympy import Matrix, Rational

from classics_sim.kruppa1913 import (
    RationalStereoScene,
    build_kruppa_system,
    cayley_rotation,
    default_scene,
    prove_universal_tangency_at_c,
    verify_bijection_with_kruppa,
    verify_resultant_decomposition_mod_p,
)


def test_layer1_universal_tangency_at_c():
    """Layer 1: Symbolic identity proving A and B are ALWAYS tangent at c = (0,0,1)
    (grad A(c) + grad B(c) == 0 identically for all parameters)."""
    res = prove_universal_tangency_at_c()
    assert res["A_at_c"] == 0
    assert res["B_at_c"] == 0
    assert res["dA_du1_plus_dB_du1"] == 0
    assert res["dA_du2_plus_dB_du2"] == 0


def test_layer2_exact_rational_ground_truth():
    """Layer 2: Exact rational ground-truth epipole satisfies Sigma (Eq. 7) and
    both Kruppa sextics A = 0, B = 0 with exact 0/1 residual."""
    scene = default_scene()
    sys = build_kruppa_system(scene)

    assert sys.A.total_degree() == 6
    assert sys.B.total_degree() == 6

    sig = sys.eval_sigma(sys.u_true)
    assert sig.cross(sys.up_true) == Matrix([0, 0, 0])

    valA, valB = sys.eval_sextics(sys.u_true)
    assert valA == 0 and valB == 0


def test_layer3_exact_bezout_36_equals_26_plus_10():
    """Layer 3: Exact degree-36 resultant decomposition over GF(p) verifies
    36 = (3 + 3 + 2) + (4 + 4 + 4) + 6 + 10 = 26 extraneous + 10 genuine,
    pinpointing multiplicity 2 (not 1) at c = (0,0,1) across two distinct generic scenes."""
    scenes = [
        default_scene(),
        RationalStereoScene(
            R=cayley_rotation([Rational(-1, 3), Rational(1, 4), Rational(2, 5)]),
            t=Matrix([Rational(-2), Rational(1), Rational(3)]),
            points_3d=(
                Matrix([Rational(0), Rational(1), Rational(4)]),
                Matrix([Rational(2), Rational(-1), Rational(5)]),
                Matrix([Rational(-1), Rational(-2), Rational(6)]),
                Matrix([Rational(1), Rational(2), Rational(7)]),
                Matrix([Rational(-2), Rational(1), Rational(8)]),
            ),
        ),
    ]
    for scene in scenes:
        sys = build_kruppa_system(scene)
        tally = verify_resultant_decomposition_mod_p(sys, p=1000003)
        assert tally["bezout_total"] == 36
        assert tally["a"] == 3
        assert tally["b"] == 3
        assert tally["c"] == 2  # Kruppa counted 1 here, missing the shared tangent!
        assert tally["d_bar"] == 4
        assert tally["e_bar"] == 4
        assert tally["p_bar"] == 4
        assert tally["conic_C_other"] == 6
        assert tally["extraneous_total"] == 26
        assert tally["genuine"] == 10
        assert tally["u_true_found"] == 1


def test_layer4_bijection_with_modern_10_essential_matrices():
    """Layer 4: All 10 complex epipoles from the independent modern Demazure/Nistér
    essential-matrix solver lie on Kruppa's 1913 sextics A = B = 0, are pairwise distinct,
    and contain the exact ground-truth epipole."""
    scene = default_scene()
    sys = build_kruppa_system(scene)
    report = verify_bijection_with_kruppa(scene, sys)
    assert report["num_solutions"] == 10
    assert report["max_A_rel_residual"] < 1e-10
    assert report["max_B_rel_residual"] < 1e-10
    assert report["min_pairwise_proj_sep"] > 1e-3
    assert report["ground_truth_match_err"] < 1e-11
