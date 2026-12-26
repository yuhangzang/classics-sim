# S001 · 克鲁帕（1913）逐式对照

[English](README.md) · **简体中文**

测试能说明代码前后一致，却不能说明它忠于原文。这一页把原文、代码与测试并排列出，供人核对；完整的几何直觉、推导与一般位置证明见[网站解读](https://yuhangzang.github.io/zh/translations/simulations/kruppa-1913/)。

| 文件 | 内容 |
|---|---|
| [equations.py](equations.py) | 按克鲁帕原式写出的 (1) 和 (4)–(9)，不涉及任何算例。审核时拿这一个文件同原文比较即可。 |
| [scene.py](scene.py) | 两个坐标全为有理数的双相机算例，真实答案已知。 |
| [sextics.py](sextics.py) | 由方程构造曲线 A、B，并计算交点数。 |
| [counting.py](counting.py) | c 为什么要计两次，以及“一般有十个解”所需的精确检验。 |
| [exact.py](exact.py) | 由核点对直接构造本质矩阵，在有理数域上检验五对匹配和德马聚尔方程。 |
| [essential.py](essential.py) | 另一套五点求解器，不使用克鲁帕的方程；并由解求出相机定向。 |

**底本**　E. 克鲁帕《从两幅已知内参的透视图测定三维物体》（1913），据 [arXiv:1801.01454](https://arxiv.org/abs/1801.01454) 所附影印页。表中链接指向[中译本](https://yuhangzang.github.io/zh/translations/kruppa-1913/)。

## 命题

| | 原文 | 意思 | 代码 | 测试 | 与原文的差别 |
|---|---|---|---|---|---|
| K1 | [(1)](https://yuhangzang.github.io/zh/translations/kruppa-1913/four-equations/) | 从核点向绝对圆锥曲线的像引两条切线。式 (1) 给出它们同直线 ab 的交点。 | `minors`, `tangent_form` | `test_eq1_tangents_from_the_epipole` | 公式没有差别。核点本身不在 ab 上时，它才表示两条切线。 |
| K2 | [(2)–(4b)](https://yuhangzang.github.io/zh/translations/kruppa-1913/four-equations/) | 两组七条射线成射影对应，消去比例因子后得到四个方程。 | `eq4`, `eq4a`, `eq4b` | `test_eq4_follows_from_eq3`, `test_eq4_holds_at_the_true_epipoles` | 分式改成交叉相乘。分母都不为零时，才与原文等价。 |
| K3 | [(5)–(6b)](https://yuhangzang.github.io/zh/translations/kruppa-1913/four-equations/) | 用代换 Φ 并约去公因子后，四个方程得到简化。 | `phi`, `eq6`, `eq6a`, `eq6b` | `test_eq5_turns_eq4_into_eq6`, `test_eq4_and_eq6_differ_when_a_coordinate_is_zero` | u、u′ 的坐标都不为零时，约分前后才等价。第一项测试还确认了原刊印得不清楚的公因子。 |
| K4 | [(7)](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | (6) 的两个方程确定两幅图之间的二次变换 Σ。 | `sigma` | `test_eq7_solves_eq6`, `test_eq7_is_the_only_solution_unless_it_vanishes` | Σ(u) 不是 (0, 0, 0) 时，它是唯一解。在 d̄、ē 等处它等于 (0, 0, 0)，不代表任何点。 |
| K5 | [(8)](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | Σ 在边 u₃ = 0 上的形式。 | `eq8` | `test_eq8_is_eq7_on_the_side_u3` | 公式没有差别，条件同 K4。 |
| K6 | [(9)](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | A、B 都是六次曲线。A 以 a 为三重点、b 为单点，B 相反；两者在 c 都是单点，在 d̄、ē、p̄ 都是二重点。 | `build_kruppa_system`, `singular_member`, `third_base_point` | `test_orders_of_the_sextics_at_the_excluded_points`, `test_orders_at_a_b_and_c_are_at_least_kruppas_for_all_values`, `test_orders_at_the_base_points_are_at_least_two_for_all_values` | 六点有定义且互异时，消失阶至少如表所列。两个算例均取等号。 |
| K7 | [c 计一次](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | c 是两条曲线的单点，克鲁帕因此只计一个交点。 | `prove_universal_tangency_at_c`, `corner_c_form`, `corner_c_equation` | `test_kruppas_argument_at_c_stops_at_one_curve`, `test_layer1_universal_tangency_at_c`, `test_tangency_requires_a_nonzero_quadratic_difference`, `test_the_sum_of_the_sextics_has_no_linear_term_at_c` | **更正原文，**[福热拉和梅班克](https://inria.hal.science/inria-00075401)1990 年已经指出。两条曲线在 c 处共切，所以至少计两次。 |
| K8 | [36 − 25 = 11](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | 36 个交点里有 25 个不是解，剩下 11 个。 | `verify_resultant_decomposition_mod_p` | `test_layer3_exact_bezout_36_equals_26_plus_10`, `test_faugeras_maybank_table_1` | **更正原文。** 应为 36 − 26 = 10。两个算例在模素数下核对。另用[报告表1](../../tests/test_kruppa1913_faugeras_maybank.py)复算十次式。一般情形见 K10。 |
| K9 | [余下的点](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | 剩下的交点就是所求的核点。 | `solve_essential_matrix_10`, `certify_essential_matrices` | `test_ten_modern_epipoles_are_not_excluded_points`, `test_layer4_numerical_epipole_substitution`, `test_layer2_exact_rational_ground_truth`, `test_kruppa_conics_are_gram_entries`, `test_exact_essential_matrices_from_intersections` | 从交点直接构造本质矩阵（推导见[网站解读](https://yuhangzang.github.io/zh/translations/simulations/kruppa-1913/)），在两个算例中精确验证。独立求解器另做反向数值核验。 |
| K10 | [“一般有 11 个解”](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/#eleven) | 一般情形下解的个数。 | `certify_general_count` | `test_no_bound_is_exceeded_and_ten_general_solutions_remain`, `test_the_count_does_not_depend_on_the_prime`, `test_rational_equations_alone_admit_points_on_ab` | **更正原文。** 十个互异复解（含实解）。开集条件与完整证明见[网站解读附录 A](https://yuhangzang.github.io/zh/translations/simulations/kruppa-1913/#proof)，这里用有理数算例验证非空。 |
| K11 | [定理一：22 种](https://yuhangzang.github.io/zh/translations/kruppa-1913/five-points/#theorem-1) | 每对核点给出两种定向，彼此相差绕基线转半圈。 | `poses` | `test_each_epipole_pair_gives_two_orientations`, `test_poses_preserves_projective_scale` | **更正原文：**2 × 10 = 20。数值检验，两个算例。 |

K1–K5 的测试证明的是多项式恒等式，对符号的一切取值成立。要让它们具有原文所说的几何意义，还须满足最后一列的条件。克鲁帕要求各分式有限、非零且有定义。还须要求核点不在各自的三角形边上，才能使用 K1 的截线和 K3 的倒数坐标。若两个核点分别在 $ab,a'b'$ 上，即 $x_3=x'_3=0$，其余坐标非零，则对一般数据 (4) 的比值都是 1，(4a)、(4b) 的比值都是 $-1$，几何作图却已经失效。

K8 的模素数计算、K9 的精确代回和 K11 的定向分解均在两个算例中检验。K10 从算例推到一般位置的依据见[网站解读附录 A](https://yuhangzang.github.io/zh/translations/simulations/kruppa-1913/#proof)。

## 出了错能不能发现

| 错误 | 测试 |
|---|---|
| 第二幅图里有一个点配错 | `test_a_wrong_match_moves_the_curves_off_the_true_epipole` |
| 六个子式中任何一个正负号写反 | `test_a_sign_error_in_any_minor_is_caught` |
| 旋转方向写反 | `test_default_cayley_direction` |
| 把特殊位置当成一般情形来计数 | `test_a_special_position_is_rejected` |
| 把重直线算作一般位置的圆锥曲线 | `test_double_line_is_not_a_generic_conic` |
| 求出交点后换掉第五对匹配点 | `test_exact_check_detects_a_changed_match` |
| 对零矩阵或退化平移求定向 | `test_poses_rejects_degenerate_matrices` |
