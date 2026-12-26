# S001 · Kruppa (1913), equation by equation

**English** · [简体中文](README.zh-CN.md)

Tests can show that the code is consistent. They cannot show that it follows the paper, so this page sets the two side by side.

| File | Contents |
|---|---|
| [equations.py](equations.py) | Eqs. (1) and (4)–(9) as Kruppa printed them, with no reference to any scene. To review the reconstruction, compare this file with the paper. |
| [scene.py](scene.py) | Two camera scenes with exact rational coordinates, so the true answer is known. |
| [sextics.py](sextics.py) | Builds the curves A and B from the equations and counts their intersections. |
| [essential.py](essential.py) | A separate five-point solver that uses none of Kruppa's equations. |

**Source.** E. Kruppa, *Zur Ermittlung eines Objektes aus zwei Perspektiven mit innerer Orientierung* (1913), from the facsimile in [arXiv:1801.01454](https://arxiv.org/abs/1801.01454). Links in the table go to the Chinese translation.

## Claims

| | Paper | Meaning | Code | Test | Difference from the paper |
|---|---|---|---|---|---|
| K1 | [(1)](https://yuhangzang.github.io/zh/translations/kruppa-1913/four-equations/) | From an epipole, two tangents can be drawn to the image of the absolute conic. Eq. (1) gives the points where they meet the line ab. | `minors`, `tangent_form` | `test_eq1_tangents_from_the_epipole` | None in the formula. It gives the tangents only if the epipole is not itself on ab. |
| K2 | [(2)–(4b)](https://yuhangzang.github.io/zh/translations/kruppa-1913/four-equations/) | The two pencils of seven rays correspond projectively. Removing the scale factors leaves four equations. | `eq4`, `eq4a`, `eq4b` | `test_eq4_follows_from_eq3`, `test_eq4_holds_at_the_true_epipoles` | Fractions are cross-multiplied. The result says the same as the paper only if no denominator is zero. |
| K3 | [(5)–(6b)](https://yuhangzang.github.io/zh/translations/kruppa-1913/four-equations/) | The substitution Φ simplifies the four equations after a common factor is divided out. | `phi`, `eq6`, `eq6a`, `eq6b` | `test_eq5_turns_eq4_into_eq6`, `test_eq4_and_eq6_differ_when_a_coordinate_is_zero` | The two forms are equivalent only if no coordinate of u or u′ is zero. The first test also confirms the common factors, which are hard to read in the original print. |
| K4 | [(7)](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | The two equations (6) define a quadratic transformation Σ between the images. | `sigma` | `test_eq7_solves_eq6`, `test_eq7_is_the_only_solution_unless_it_vanishes` | Σ(u) is the only solution when it is not (0, 0, 0). When it is, as at d̄ and ē, it is not a point. |
| K5 | [(8)](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | Σ on the side u₃ = 0. | `eq8` | `test_eq8_is_eq7_on_the_side_u3` | None in the formula. The condition of K4 applies. |
| K6 | [(9)](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | A and B are sextics. A has a triple point at a and a simple point at b, B has the reverse, both are simple at c and double at d̄, ē and p̄. | `build_kruppa_system` | `test_orders_of_the_sextics_at_the_excluded_points` | Two scenes, exact arithmetic. For p̄ only its contribution of four to the count is checked (K8). |
| K7 | [c counted once](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | Kruppa counts one intersection at c, because each curve is simple there. | `prove_universal_tangency_at_c` | `test_kruppas_argument_at_c_stops_at_one_curve`, `test_layer1_universal_tangency_at_c`, `test_tangency_requires_a_nonzero_quadratic_difference` | **Corrects the paper.** The curves share a tangent at c, so the multiplicity is at least two in general, and exactly two in both scenes. |
| K8 | [36 − 25 = 11](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | Of the 36 intersections, 25 are not solutions and 11 remain. | `verify_resultant_decomposition_mod_p` | `test_layer3_exact_bezout_36_equals_26_plus_10` | **Corrects the paper.** 36 − 26 = 10, for two scenes, computed modulo one prime. |
| K9 | [the remaining points](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | The remaining intersections are the epipoles that solve the problem. | `solve_essential_matrix_10` | `test_ten_modern_epipoles_are_not_excluded_points`, `test_layer4_numerical_epipole_substitution`, `test_layer2_exact_rational_ground_truth` | Numerical, two scenes. Ten distinct epipoles from an independent solver lie on both curves and away from the excluded points. |

For K1–K5, the tests prove polynomial identities, which hold for all values of the symbols. The geometric meaning needs the conditions in the last column. Those of K2 and K3 follow from what Kruppa calls the general case, where no side of any equation is zero, infinite or indeterminate. Those of K1, K4 and K5 are added here.

K6, K8 and K9 are checked only in the two scenes.

## Does a mistake show up?

| Mistake | Test |
|---|---|
| One point is matched to the wrong point in the second image | `test_a_wrong_match_moves_the_curves_off_the_true_epipole` |
| The sign of any one of the six minors is wrong | `test_a_sign_error_in_any_minor_is_caught` |
| The rotation has the wrong direction | `test_default_cayley_direction` |

## Not reproduced

- A general proof that the count is ten. It is computed for two scenes here; see Demazure (1988) for a proof.
- The step from epipoles to camera positions, including the two orientations for each pair of epipoles. Kruppa's figure of 22 for Theorem 1 counts both, so ten pairs give 20.
- Theorem 2 and its 24 solutions.
- The six-point problem that Kruppa left open.
