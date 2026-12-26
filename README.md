<h1 align="center">Executable Classics</h1>

<p align="center">
  <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <img src="assets/cover.svg" alt="Executable Classics" width="480">
</p>

Python reconstructions of mathematical procedures from historical texts.

## S001 · Kruppa’s Five-Point Equations for Relative Orientation

Erwin Kruppa (1913) · *Zur Ermittlung eines Objektes aus zwei Perspektiven mit innerer Orientierung*

Given five pairs of matching points in two calibrated images, what rotation and translation direction relate the cameras? Kruppa reduced the problem to solving two homogeneous equations of degree six, $A(u)=0$ and $B(u)=0$.

- **Bézout’s theorem and the intersection count.** Two plane sextics with no common component meet $6 \times 6 = 36$ times in the complex projective plane, counting multiplicity. Kruppa subtracted 25 and obtained 11.
- **Exact multiplicity at the point of tangency.** In the worked examples, the quadratic terms show that the intersection at $c=(0:0:1)$ has multiplicity exactly two. Kruppa counted it only once. Counting it twice leaves a residual degree of $36 - 26 = 10$.

As a one-way numerical check, we substitute epipoles from an independent five-point solver into both equations and measure the residuals.

[Equation-by-equation comparison](classics_sim/kruppa1913/README.md) · [Implementation](classics_sim/kruppa1913/) · [Tests](tests/) · [Chinese translation](https://yuhangzang.github.io/zh/translations/kruppa-1913/) · [English write-up](https://yuhangzang.github.io/translations/simulations/kruppa-1913/) · [Chinese write-up](https://yuhangzang.github.io/zh/translations/simulations/kruppa-1913/)

## Quick Start

```bash
python -m pip install -e ".[dev]"
python -m pytest -v
```

[Classics in Translation](https://yuhangzang.github.io/translations/) · [Classics in Lean 4](https://github.com/yuhangzang/classics-lean4)
