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
- **Tangency at $c=(0:0:1)$.** Kruppa counted this intersection once. The two curves are tangent there, as Faugeras and Maybank pointed out in 1990, so it counts twice. The reason is a short identity, $A+B=QC'-Q'C$, whose right side has no linear term at $c$.
- **Ten solutions in general.** On a nonempty Zariski open set of image data, 26 intersections are excluded and the remaining ten are simple. We give the conditions and verify them over the rationals. This agrees with Demazure’s theorem of 1988. Counting both orientations gives 20 in place of the 22 in Kruppa’s Theorem 1.

In two examples we construct the essential matrices directly from the intersections and check the five matches and Demazure’s equations exactly. An independent numerical solver also checks the reverse direction by substituting its epipoles into the sextics.

[Equation-by-equation comparison](classics_sim/kruppa1913/README.md) · [Implementation](classics_sim/kruppa1913/) · [Tests](tests/) · [Chinese translation](https://yuhangzang.github.io/zh/translations/kruppa-1913/) · [English write-up](https://yuhangzang.github.io/translations/simulations/kruppa-1913/) · [Chinese write-up](https://yuhangzang.github.io/zh/translations/simulations/kruppa-1913/)

## Quick Start

```bash
python -m pip install -e ".[dev]"
python -m pytest -v
```

[Classics in Translation](https://yuhangzang.github.io/translations/) · [Classics in Lean 4](https://github.com/yuhangzang/classics-lean4)
