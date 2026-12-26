# Executable Classics (`classics-sim`)

[![CI](https://github.com/yuhangzang/classics-sim/actions/workflows/ci.yml/badge.svg)](https://github.com/yuhangzang/classics-sim/actions/workflows/ci.yml)

Exact symbolic reproductions and executable audits of classic equations and algorithms from the history of computer vision, mathematics, and computing. Companion repository to [yuhangzang.github.io/translations/simulations/](https://yuhangzang.github.io/translations/simulations/).

## Erwin Kruppa (1913) — Five-Point Relative Orientation Sextics (`36 = 26 + 10`)

- Companion write-up: [English](https://yuhangzang.github.io/translations/simulations/kruppa-1913/) · [中文](https://yuhangzang.github.io/zh/translations/simulations/kruppa-1913/)
- Companion Chinese translation of Kruppa (1913): [《从两幅已知内参的透视图测定三维物体》](https://yuhangzang.github.io/zh/translations/kruppa-1913/)

### How This Differs from Existing Kruppa & 5-Point Repositories

Most open-source repositories mentioning *Kruppa* or the *five-point problem* fall into two modern categories rather than Kruppa’s original 1913 construction:

| Category | Problem & Method | Examples |
|:--|:--|:--|
| **Modern “Kruppa equations” self-calibration** | Recovers **unknown intrinsics** ($K$ / DIAC $\omega^*$) from fundamental matrices $F$ (Faugeras–Luong–Maybank 1992, Sturm 2000) | `autocalibration_kruppa`, `Self-Calibration-Varying-Intrinsics` |
| **Modern 5-point relative pose solvers** | Solves calibrated 5-point pose via essential-matrix cubics and Gröbner / Macaulay elimination (Demazure 1988, Nistér 2004, Stewénius 2006) | OpenCV `findEssentialMat`, `opengv`, `calibrated_fivepoint` |
| **This repository (`kruppa1913`)** | Reproduces **Kruppa’s original 1913 Equations `(1)–(9)`** over $\mathbb{Q}$: quadratic birational map $\Sigma$, two sextics $A = 0, B = 0$, universal symbolic tangency at $c = (0,0,1)$, exact $36 = 26 + 10$ resultant accounting, and 1-to-1 bijection with all 10 complex modern essential-matrix solutions | `classics_sim/kruppa1913/` |

In practice, modern essential-matrix solvers remain the right tool for real-time SLAM/SfM; Kruppa’s 1913 sextics have 26 high-multiplicity extraneous intersections and are numerically ill-conditioned. This implementation exists for exact symbolic verification, teaching multi-view geometry, and archiving a runnable version of the 1913 paper (which was published without diagrams or worked numerical examples).

### Four-Layer Verification

1. **Universal symbolic tangency proof** (`prove_universal_tangency_at_c`): keeping all 24 parameters symbolic, proves identically that $A(c) = B(c) = 0$ and $\nabla A(c) + \nabla B(c) \equiv 0$ at $c = (0, 0, 1)$, so $A$ and $B$ share the same tangent line at $c$ and intersect with multiplicity **2** rather than Kruppa’s **1** (as noted in Faugeras & Maybank 1990).
2. **Exact rational ground-truth injection**: constructs calibrated stereo pairs via Cayley rotations $R \in SO(3, \mathbb{Q})$ and verifies $A(\bar{o}_{\mathrm{true}}) = 0$ and $B(\bar{o}_{\mathrm{true}}) = 0$ in exact rational arithmetic.
3. **Exact Bézout decomposition (`36 = 26 + 10`)**: factors the degree-36 resultant of $A$ and $B$ over $\mathbb{F}_p$ ($p = 1000003$) across two generic scenes and accounts for every intersection:
   - $a(1, 0, 0)$: multiplicity **3**
   - $b(0, 1, 0)$: multiplicity **3**
   - $c(0, 0, 1)$: multiplicity **2** *(Kruppa counted 1)*
   - Base points $\bar{d}, \bar{e}, \bar{p}$ of $\Sigma$: **4 + 4 + 4 = 12**
   - Remaining points on conic $C \cap C'$: **6**
   - **Genuine solutions**: $36 - 26 = 10$
4. **Independent modern cross-check**: solves the Demazure (1988) / Nistér (2004) essential-matrix cubic system ($2 E E^\top E - \mathrm{tr}(E E^\top) E = 0$, $\det E = 0$) independently and verifies a 1-to-1 bijection between all 10 complex essential-matrix epipoles and the 10 non-extraneous intersections of Kruppa’s 1913 sextics.

## Run Tests

```bash
pip install -e ".[dev]"
pytest -v
```

## License

Apache-2.0
