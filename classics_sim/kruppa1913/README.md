# S001 · Kruppa (1913), equation by equation

**English** · [简体中文](README.zh-CN.md)

Tests can show that the code is consistent. They cannot show that it follows the paper, so this page sets the two side by side. For the full exposition, derivations, and general-position proof, see the [website write-up](https://yuhangzang.github.io/translations/simulations/kruppa-1913/).

| File | Contents |
|---|---|
| [equations.py](equations.py) | Eqs. (1) and (4)–(9) as Kruppa printed them, with no reference to any scene. To review the reconstruction, compare this file with the paper. |
| [scene.py](scene.py) | Two camera scenes with exact rational coordinates, so the true answer is known. |
| [sextics.py](sextics.py) | Builds the curves A and B from the equations and counts their intersections. |
| [counting.py](counting.py) | Why c counts twice, and the exact check behind the general count of ten. |
| [exact.py](exact.py) | Constructs essential matrices from the epipole pairs and checks the matches and Demazure equations over the rationals. |
| [essential.py](essential.py) | A separate five-point solver that uses none of Kruppa's equations, and the camera orientations. |

**Source.** E. Kruppa, *Zur Ermittlung eines Objektes aus zwei Perspektiven mit innerer Orientierung* (1913), from the facsimile in [arXiv:1801.01454](https://arxiv.org/abs/1801.01454). Links in the table go to the Chinese translation.

## Claims

| | Paper | Meaning | Code | Test | Difference from the paper |
|---|---|---|---|---|---|
| K1 | [(1)](https://yuhangzang.github.io/zh/translations/kruppa-1913/four-equations/) | From an epipole, two tangents can be drawn to the image of the absolute conic. Eq. (1) gives the points where they meet the line ab. | `minors`, `tangent_form` | `test_eq1_tangents_from_the_epipole` | None in the formula. It gives the tangents only if the epipole is not itself on ab. |
| K2 | [(2)–(4b)](https://yuhangzang.github.io/zh/translations/kruppa-1913/four-equations/) | The two pencils of seven rays correspond projectively. Removing the scale factors leaves four equations. | `eq4`, `eq4a`, `eq4b` | `test_eq4_follows_from_eq3`, `test_eq4_holds_at_the_true_epipoles` | Fractions are cross-multiplied. The result says the same as the paper only if no denominator is zero. |
| K3 | [(5)–(6b)](https://yuhangzang.github.io/zh/translations/kruppa-1913/four-equations/) | The substitution Φ simplifies the four equations after a common factor is divided out. | `phi`, `eq6`, `eq6a`, `eq6b` | `test_eq5_turns_eq4_into_eq6`, `test_eq4_and_eq6_differ_when_a_coordinate_is_zero` | The two forms are equivalent only if no coordinate of u or u′ is zero. The first test also confirms the common factors, which are hard to read in the original print. |
| K4 | [(7)](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | The two equations (6) define a quadratic transformation Σ between the images. | `sigma` | `test_eq7_solves_eq6`, `test_eq7_is_the_only_solution_unless_it_vanishes` | Σ(u) is the only solution when it is not (0, 0, 0). When it is, as at d̄ and ē, it is not a point. |
| K5 | [(8)](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | Σ on the side u₃ = 0. | `eq8` | `test_eq8_is_eq7_on_the_side_u3` | None in the formula. The condition of K4 applies. |
| K6 | [(9)](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | A and B are sextics. A has a triple point at a and a simple point at b, B has the reverse, both are simple at c and double at d̄, ē and p̄. | `build_kruppa_system`, `singular_member`, `third_base_point` | `test_orders_of_the_sextics_at_the_excluded_points`, `test_orders_at_a_b_and_c_are_at_least_kruppas_for_all_values`, `test_orders_at_the_base_points_are_at_least_two_for_all_values` | These are lower bounds on the orders when all six points are defined and distinct. Both examples attain them. |
| K7 | [c counted once](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | Kruppa counts one intersection at c, because each curve is simple there. | `prove_universal_tangency_at_c`, `corner_c_form`, `corner_c_equation` | `test_kruppas_argument_at_c_stops_at_one_curve`, `test_layer1_universal_tangency_at_c`, `test_tangency_requires_a_nonzero_quadratic_difference`, `test_the_sum_of_the_sextics_has_no_linear_term_at_c` | **Corrects the paper,** as [Faugeras and Maybank](https://inria.hal.science/inria-00075401) did in 1990. The curves share a tangent at c, so c counts at least twice. |
| K8 | [36 − 25 = 11](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | Of the 36 intersections, 25 are not solutions and 11 remain. | `verify_resultant_decomposition_mod_p` | `test_layer3_exact_bezout_36_equals_26_plus_10`, `test_faugeras_maybank_table_1` | **Corrects the paper.** 36 − 26 = 10, for two scenes modulo a prime. [Table 1](../../tests/test_kruppa1913_faugeras_maybank.py) supplies a separate check of the decic. See K10 for the generic count. |
| K9 | [the remaining points](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | The remaining intersections are the epipoles that solve the problem. | `solve_essential_matrix_10`, `certify_essential_matrices` | `test_ten_modern_epipoles_are_not_excluded_points`, `test_layer4_numerical_epipole_substitution`, `test_layer2_exact_rational_ground_truth`, `test_kruppa_conics_are_gram_entries`, `test_exact_essential_matrices_from_intersections` | Constructs the matrices directly (see the [website write-up](https://yuhangzang.github.io/translations/simulations/kruppa-1913/)) and verifies them exactly in two scenes. A separate numerical solver checks the reverse direction. |
| K10 | ["in general 11 solutions"](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/#eleven) | The number of solutions in general. | `certify_general_count` | `test_no_bound_is_exceeded_and_ten_general_solutions_remain`, `test_the_count_does_not_depend_on_the_prime`, `test_rational_equations_alone_admit_points_on_ab` | **Corrects the paper.** Ten distinct solutions over the complex numbers. The open-set conditions and proof are in [Appendix A of the write-up](https://yuhangzang.github.io/translations/simulations/kruppa-1913/#proof); here a rational witness shows the open set is nonempty. |
| K11 | [Theorem 1: 22](https://yuhangzang.github.io/zh/translations/kruppa-1913/five-points/#theorem-1) | Each pair of epipoles gives two orientations, which differ by a half turn about the baseline. | `poses` | `test_each_epipole_pair_gives_two_orientations`, `test_poses_preserves_projective_scale` | **Corrects the paper:** 2 × 10 = 20. Numerical, two scenes. |

For K1–K5, the tests prove polynomial identities, which hold for all values of the symbols. The geometric meaning needs the conditions in the last column. Kruppa requires finite, nonzero, well-defined fractions. The transversal in K1 and reciprocal coordinates in K3 also require each epipole to lie off the sides of its triangle. For example, if $x_3=x'_3=0$ with the other coordinates nonzero, generically the ratios in (4) are 1 and those in (4a), (4b) are $-1$, yet the geometric construction fails.

The modular computation in K8, the exact substitution in K9 and the pose decomposition in K11 use two scenes. [Appendix A of the write-up](https://yuhangzang.github.io/translations/simulations/kruppa-1913/#proof) explains how K10 passes from a witness to generic data.

## Does a mistake show up?

| Mistake | Test |
|---|---|
| One point is matched to the wrong point in the second image | `test_a_wrong_match_moves_the_curves_off_the_true_epipole` |
| The sign of any one of the six minors is wrong | `test_a_sign_error_in_any_minor_is_caught` |
| The rotation has the wrong direction | `test_default_cayley_direction` |
| A special position is counted as if it were general | `test_a_special_position_is_rejected` |
| A double line is treated as a generic conic | `test_double_line_is_not_a_generic_conic` |
| The fifth match changes after forming the sextics | `test_exact_check_detects_a_changed_match` |
| A zero matrix or isotropic translation is decomposed | `test_poses_rejects_degenerate_matrices` |
