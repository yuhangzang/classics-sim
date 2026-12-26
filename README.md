# Executable Classics (`classics-sim`)

[![CI](https://github.com/yuhangzang/classics-sim/actions/workflows/ci.yml/badge.svg)](https://github.com/yuhangzang/classics-sim/actions/workflows/ci.yml)

Verified executable reproductions and exact symbolic audits of classic algorithms and equations from the history of computer vision, mathematics, and computing—companion repository to [yuhangzang.github.io/translations/](https://yuhangzang.github.io/translations/).

## Modules

### Erwin Kruppa (1913) — Five-Point Relative Orientation Sextics (`36 = 26 + 10`)

Companion translation: [《从两幅已知内参的透视图测定三维物体》](https://yuhangzang.github.io/zh/translations/kruppa-1913/)

Reproduces Kruppa’s 1913 Equations `(1)–(9)` in exact rational arithmetic over $\mathbb{Q}$ and verifies four layers of correctness:

1. **Universal symbolic tangency proof** (`prove_universal_tangency_at_c`): proves identically for all symbolic parameters that $A(c) = B(c) = 0$ and $\nabla A(c) + \nabla B(c) \equiv 0$ at $c = (0, 0, 1)$, so $A$ and $B$ share the same tangent line at $c$ and intersect with multiplicity **2** rather than Kruppa’s **1**.
2. **Exact rational ground-truth injection**: constructs calibrated rational stereo pairs via Cayley rotations $R \in SO(3, \mathbb{Q})$ and verifies $A(\bar o_{\text{true}}) = 0/1$ and $B(\bar o_{\text{true}}) = 0/1$.
3. **Exact Bézout decomposition (`36 = 26 + 10`)**: factors the degree-36 resultant of $A$ and $B$ over $\mathbb{F}_p$ and accounts for all 36 intersections:
   - $a(1,0,0)$: multiplicity **3**
   - $b(0,1,0)$: multiplicity **3**
   - $c(0,0,1)$: multiplicity **2** *(Kruppa counted 1)*
   - Base points $\bar d, \bar e, \bar p$ of $\Sigma$: **4 + 4 + 4 = 12**
   - Remaining points on conic $C \cap C'$: **6**
   - **Genuine solutions**: $36 - 26 = \mathbf{10}$
4. **Independent modern cross-check**: solves the Demazure (1988) / Nistér (2004) essential-matrix cubic system ($2EE^\top E - \operatorname{tr}(EE^\top)E = 0$, $\det E = 0$) independently and verifies a 1-to-1 bijection between all 10 complex essential-matrix epipoles and the 10 non-extraneous intersections of Kruppa’s 1913 sextics.

## Run Tests

```bash
pip install -e ".[dev]"
pytest -v
```

## License

Apache-2.0
