# S001 · 克鲁帕（1913）逐式对照

[English](README.md) · **简体中文**

测试能说明代码前后一致，却不能说明它忠于原文。这一页把两者并排列出，供人核对。

| 文件 | 内容 |
|---|---|
| [equations.py](equations.py) | 按克鲁帕原式写出的 (1) 和 (4)–(9)，不涉及任何算例。审核时拿这一个文件同原文比较即可。 |
| [scene.py](scene.py) | 两个坐标全为有理数的双相机算例，真实答案已知。 |
| [sextics.py](sextics.py) | 由方程构造曲线 A、B，并计算交点数。 |
| [essential.py](essential.py) | 另一套五点求解器，不使用克鲁帕的方程。 |

**底本**　E. 克鲁帕《从两幅已知内参的透视图测定三维物体》（1913），据 [arXiv:1801.01454](https://arxiv.org/abs/1801.01454) 所附影印页。表中链接指向[中译本](https://yuhangzang.github.io/zh/translations/kruppa-1913/)。

## 命题

| | 原文 | 意思 | 代码 | 测试 | 与原文的差别 |
|---|---|---|---|---|---|
| K1 | [(1)](https://yuhangzang.github.io/zh/translations/kruppa-1913/four-equations/) | 从核点向绝对圆锥曲线的像引两条切线。式 (1) 给出它们同直线 ab 的交点。 | `minors`, `tangent_form` | `test_eq1_tangents_from_the_epipole` | 公式没有差别。核点本身不在 ab 上时，它才表示两条切线。 |
| K2 | [(2)–(4b)](https://yuhangzang.github.io/zh/translations/kruppa-1913/four-equations/) | 两组七条射线成射影对应，消去比例因子后得到四个方程。 | `eq4`, `eq4a`, `eq4b` | `test_eq4_follows_from_eq3`, `test_eq4_holds_at_the_true_epipoles` | 分式改成交叉相乘。分母都不为零时，才与原文等价。 |
| K3 | [(5)–(6b)](https://yuhangzang.github.io/zh/translations/kruppa-1913/four-equations/) | 用代换 Φ 并约去公因子后，四个方程得到简化。 | `phi`, `eq6`, `eq6a`, `eq6b` | `test_eq5_turns_eq4_into_eq6`, `test_eq4_and_eq6_differ_when_a_coordinate_is_zero` | u、u′ 的坐标都不为零时，约分前后才等价。第一项测试还确认了原刊印得不清楚的公因子。 |
| K4 | [(7)](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | (6) 的两个方程确定两幅图之间的二次变换 Σ。 | `sigma` | `test_eq7_solves_eq6`, `test_eq7_is_the_only_solution_unless_it_vanishes` | Σ(u) 不是 (0, 0, 0) 时，它是唯一解。在 d̄、ē 等处它等于 (0, 0, 0)，不代表任何点。 |
| K5 | [(8)](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | Σ 在边 u₃ = 0 上的形式。 | `eq8` | `test_eq8_is_eq7_on_the_side_u3` | 公式没有差别，条件同 K4。 |
| K6 | [(9)](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | A、B 都是六次曲线。A 以 a 为三重点、b 为单点，B 相反；两者在 c 都是单点，在 d̄、ē、p̄ 都是二重点。 | `build_kruppa_system` | `test_orders_of_the_sextics_at_the_excluded_points` | 两个算例，精确计算。p̄ 只核对了它在计数中占 4（见 K8）。 |
| K7 | [c 计一次](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | c 是两条曲线的单点，克鲁帕因此只计一个交点。 | `prove_universal_tangency_at_c` | `test_kruppas_argument_at_c_stops_at_one_curve`, `test_layer1_universal_tangency_at_c`, `test_tangency_requires_a_nonzero_quadratic_difference` | **更正原文。** 两条曲线在 c 处共切，所以重数一般至少为 2，在两个算例中恰好为 2。 |
| K8 | [36 − 25 = 11](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | 36 个交点里有 25 个不是解，剩下 11 个。 | `verify_resultant_decomposition_mod_p` | `test_layer3_exact_bezout_36_equals_26_plus_10` | **更正原文。** 应为 36 − 26 = 10。用两个算例，在一个素数模下算出。 |
| K9 | [余下的点](https://yuhangzang.github.io/zh/translations/kruppa-1913/intersections/) | 剩下的交点就是所求的核点。 | `solve_essential_matrix_10` | `test_ten_modern_epipoles_are_not_excluded_points`, `test_layer4_numerical_epipole_substitution`, `test_layer2_exact_rational_ground_truth` | 数值检验，两个算例。独立求解器给出十个互不相同的核点，都在两条曲线上，也都不是被剔除的点。 |

K1–K5 的测试证明的是多项式恒等式，对符号的一切取值成立。要让它们具有原文所说的几何意义，还须满足最后一列的条件。K2、K3 的条件包含在克鲁帕所说的“一般情形”里，即方程的任何一边都不为零、不为无穷大，也不是不定式。K1、K4、K5 的条件是这里另加的。

K6、K8、K9 只在两个算例中检验过。

## 出了错能不能发现

| 错误 | 测试 |
|---|---|
| 第二幅图里有一个点配错 | `test_a_wrong_match_moves_the_curves_off_the_true_epipole` |
| 六个子式中任何一个正负号写反 | `test_a_sign_error_in_any_minor_is_caught` |
| 旋转方向写反 | `test_default_cayley_direction` |

## 没有复现的内容

- “一般有十个解”的普遍证明。这里只算了两个算例，证明见德马聚尔（1988）。
- 由核点求相机位置，包括每对核点对应的两种定向。克鲁帕定理一的 22 把两种都算在内，所以十对核点应得 20。
- 定理二及其 24 个解。
- 克鲁帕没有解出的六点问题。
