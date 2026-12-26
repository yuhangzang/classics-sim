<h1 align="center">Executable Classics (<code>classics-sim</code>)</h1>

<p align="center">
  <img src="assets/cover.svg" alt="Executable Classics Cover" width="560">
</p>

<div align="center">

[![CI](https://github.com/yuhangzang/classics-sim/actions/workflows/ci.yml/badge.svg)](https://github.com/yuhangzang/classics-sim/actions/workflows/ci.yml)
[![Modules](https://img.shields.io/badge/Modules-1_Published-462229)](#modules)
[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](#quick-start)
[![License](https://img.shields.io/badge/License-Apache--2.0-green)](LICENSE)
<br>
[![Translations](https://img.shields.io/badge/📚_Classics_in_Translation-30_Books-1f3b4d)](https://yuhangzang.github.io/translations/)
[![Textual Notes](https://img.shields.io/badge/📝_Textual_Notes-yuhangzang.github.io-213630)](https://yuhangzang.github.io/translations/notes/)
[![Lean 4](https://img.shields.io/badge/✓_Formalized_Theorems-classics--lean4-1b2c44)](https://github.com/yuhangzang/classics-lean4)
[![Write-ups](https://img.shields.io/badge/🔬_Executable_Classics-Write--ups-6d2e35)](https://yuhangzang.github.io/translations/simulations/)

</div>

> **Primary-source equations and algorithms from the history of computer vision, mathematics, and computing — made runnable, inspectable, and independently verified.**

---

Landmark papers in the history of science and computing are routinely cited in modern introductions, yet their original equations and procedures rarely exist as runnable code. Some were published without diagrams or worked examples; others sit behind outdated notation or subtle edge cases that textbooks summarize in a single footnote.

**Executable Classics (`classics-sim`)** is a growing modular library that implements classic equations and computational procedures *verbatim from the primary texts*, pairing each module with exact symbolic checks and independent cross-validation against modern formulations.

### Design & Verification Principles

- **Faithful to the primary text.** Every module cites exact equation numbers, sections, or tables from the original edition — no silent modernization or invented specs.
- **Zero-guesswork verification.** Rather than relying on ad-hoc visual inspection, each module is tested across independent mathematical or modern baselines: exact rational / symbolic identities, algebraic invariant audits, and cross-checks against independent modern solvers.
- **Modular & extensible.** Each classic lives in its own isolated subpackage (`classics_sim/<author_year>/`) with a dedicated test suite (`tests/test_<author_year>.py`), designed to grow cleanly alongside the 30-book translation series.

---

## The Classics Family

This repository is part of an open-scholarship series connecting primary-source translations, textual collation, formal proofs, and executable reproductions:

| Project | What’s inside | Use it when you want to |
|---|---|---|
| **[Classics in Translation](https://yuhangzang.github.io/translations/)** | 30 annotated translations of public-domain classics in computing, vision, and optics (Leibniz, Lambert, Babbage, Lovelace, Boole, Wheatstone, Panum, Helmholtz, Kempe, Kruppa, …) | Read the primary texts with redrawn figures, interactive demos, and historical context |
| **[Textual Notes](https://yuhangzang.github.io/translations/notes/)** | Primary-edition collation, experimental apparatus audits, and quantitative recalculations (Lambert 1760, Panum 1858, …) | Check printing discrepancies, experimental setups, and line-by-line table recalculations |
| **[Classics in Lean 4](https://github.com/yuhangzang/classics-lean4)** | Machine-checked Lean 4 / Mathlib4 formalizations of classic theorems (Kempe 1877 linkages, …) | Inspect or reuse formal proofs built on Mathlib4 |
| **[Executable Classics](https://github.com/yuhangzang/classics-sim)** *(this repo)* | Exact symbolic & numerical reproductions of classic equations and algorithms (Kruppa 1913, …) | Run primary-source equations directly and audit them against modern algorithms |

---

## Modules

| ID | Status | Classic | Package | Primary Focus | Links |
|:--:|:--:|---|---|---|---|
| **S001** | Published | **Erwin Kruppa (1913)** — Five-Point Relative Orientation | [`kruppa1913`](classics_sim/kruppa1913/) | Exact Eqs. `(1)–(9)` over $\mathbb{Q}$, universal tangency at $c$, $36 = 26 + 10$ resultant audit, 1-to-1 bijection with modern 10-solution essential matrices | [Details](#s001--erwin-kruppa-1913) · [Write-up (EN)](https://yuhangzang.github.io/translations/simulations/kruppa-1913/) · [中文](https://yuhangzang.github.io/zh/translations/simulations/kruppa-1913/) |
| **S002** | Planned | **Ada Lovelace (1843)** — Note G Bernoulli Engine Trace | `lovelace1843` | Exact cycle-by-cycle execution of Table G’s 25 operations, including the historical division typo vs. corrected trace | [Translation](https://yuhangzang.github.io/zh/translations/menabrea-lovelace-1843/) |
| **S003** | Planned | **George Boole (1847)** — Elective-Symbol Logic Solver | `boole1847` | Symbolic expansion & elimination of categorical and hypothetical syllogisms via $x^2 = x$ | [Translation](https://yuhangzang.github.io/zh/translations/boole-logic-1847/) |
| **S004** | Planned | **Percy Ludgate (1909)** — Irish Logarithm Multiplier | `ludgate1909` | Exact table-driven index-number multiplication & division verified across all digit pairs | [Translation](https://yuhangzang.github.io/zh/translations/ludgate-analytical-machine-1909/) |
| **S005** | Planned | **J. H. Lambert (1760)** — *Photometria* Experimental Tables | `lambert1760` | Exact recalculation of photometric experiments & cross-edition discrepancy auditing | [Translation](https://yuhangzang.github.io/zh/translations/lambert-photometria-1760/) · [Note N001](https://yuhangzang.github.io/translations/notes/lambert-747/) |

---

## S001 · Erwin Kruppa (1913)

- **Source:** E. Kruppa, *Zur Ermittlung eines Objektes aus zwei Perspektiven mit innerer Orientierung*, Sitzungsberichte der Kaiserlichen Akademie der Wissenschaften in Wien, Math.-Naturwiss. Klasse, 122(IIa), 1939–1948.
- **Companion translation:** [《从两幅已知内参的透视图测定三维物体》](https://yuhangzang.github.io/zh/translations/kruppa-1913/)
- **Companion write-up:** [English](https://yuhangzang.github.io/translations/simulations/kruppa-1913/) · [中文](https://yuhangzang.github.io/zh/translations/simulations/kruppa-1913/)

### How `kruppa1913` Differs from Existing Kruppa & 5-Point Repositories

Most open-source repositories mentioning *Kruppa* or the *five-point problem* implement one of two modern formulations rather than Kruppa’s original 1913 construction:

| Category | Problem & Method | Representative Repos |
|---|---|---|
| **Modern “Kruppa equations” self-calibration** | Recovers **unknown intrinsics** ($K$ / DIAC $\omega^*$) from fundamental matrices $F$ (Faugeras–Luong–Maybank 1992, Sturm 2000) | `autocalibration_kruppa`, `Self-Calibration-Varying-Intrinsics` |
| **Modern 5-point relative pose solvers** | Solves calibrated 5-point pose via essential-matrix cubics and Gröbner / Macaulay elimination (Demazure 1988, Nistér 2004, Stewénius 2006) | OpenCV `findEssentialMat`, `opengv`, `calibrated_fivepoint` |
| **This module (`kruppa1913`)** | Reproduces **Kruppa’s original 1913 Equations `(1)–(9)`** verbatim over $\mathbb{Q}$: quadratic birational map $\Sigma$, two sextics $A = 0, B = 0$, universal symbolic tangency at $c = (0,0,1)$, exact $36 = 26 + 10$ resultant accounting, and 1-to-1 bijection with all 10 complex modern essential-matrix solutions | [`classics_sim/kruppa1913/`](classics_sim/kruppa1913/) |

In real-time SLAM and SfM, modern essential-matrix solvers remain the right engineering choice — Kruppa’s 1913 sextics carry 26 high-multiplicity extraneous intersections and are numerically ill-conditioned. `kruppa1913` exists for exact symbolic verification, teaching multi-view geometry, and preserving a runnable version of the 1913 paper (which appeared with no diagrams and no worked numerical example).

### Four-Layer Verification

1. **Universal symbolic tangency proof** (`prove_universal_tangency_at_c`): keeping all 24 parameters symbolic, proves identically that $A(c) = B(c) = 0$ and $\nabla A(c) + \nabla B(c) \equiv 0$ at $c = (0, 0, 1)$, so $A$ and $B$ always share the same tangent line at $c$ and meet with multiplicity **2** rather than Kruppa’s **1** (as established in Faugeras & Maybank 1990).
2. **Exact rational ground-truth injection**: constructs calibrated stereo pairs via Cayley rotations $R \in SO(3, \mathbb{Q})$ and verifies $A(\bar{o}_{\mathrm{true}}) = 0$ and $B(\bar{o}_{\mathrm{true}}) = 0$ in exact rational arithmetic.
3. **Exact Bézout decomposition (`36 = 26 + 10`)**: factors the degree-36 resultant of $A$ and $B$ over $\mathbb{F}_p$ ($p = 1000003$) across two generic scenes and accounts for every intersection:
   - $a(1, 0, 0)$: multiplicity **3**
   - $b(0, 1, 0)$: multiplicity **3**
   - $c(0, 0, 1)$: multiplicity **2** *(Kruppa counted 1)*
   - Base points $\bar{d}, \bar{e}, \bar{p}$ of $\Sigma$: **4 + 4 + 4 = 12**
   - Remaining points on conic $C \cap C'$: **6**
   - **Genuine solutions**: $36 - 26 = 10$
4. **Independent modern cross-check**: solves the Demazure (1988) / Nistér (2004) essential-matrix cubic system ($2 E E^\top E - \mathrm{tr}(E E^\top) E = 0$, $\det E = 0$) independently and verifies a 1-to-1 bijection between all 10 complex essential-matrix epipoles and the 10 non-extraneous intersections of Kruppa’s 1913 sextics.

---

## Repository Layout

```text
classics-sim/
├── assets/
│   └── cover.svg
├── classics_sim/
│   ├── __init__.py
│   └── kruppa1913/              # S001: Erwin Kruppa (1913)
│       ├── scene.py             # Exact rational Cayley SO(3, Q) stereo scenes
│       ├── sextics.py           # Eqs. (1)–(9), symbolic tangency & GF(p) resultant
│       └── essential.py         # Independent Demazure/Nistér 10-solution cross-check
├── tests/
│   └── test_kruppa1913.py       # 4-layer verification suite
└── pyproject.toml
```

## Quick Start

```bash
git clone https://github.com/yuhangzang/classics-sim.git
cd classics-sim
pip install -e ".[dev]"
pytest -v
```

## Contributing a New Classic

Each new classic follows the same self-contained pattern:

1. Create `classics_sim/<author_year>/` implementing the primary-source equations or procedure with exact citations to edition and equation/table numbers.
2. Add `tests/test_<author_year>.py` with independent verification (symbolic identities, exact rational arithmetic, or cross-checking against an independent modern method).
3. Register the new module in the [Modules](#modules) table above.

## License

Apache-2.0
