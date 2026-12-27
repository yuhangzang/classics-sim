<h1 align="center">Executable Classics</h1>

<p align="center">
  <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <img src="assets/cover.svg" alt="Executable Classics" width="480">
</p>

Python reconstructions of mathematical procedures from historical texts.

## Kruppa’s Five-Point Problem Revisited: From Tangent Sextics to the Essential Matrix

Erwin Kruppa (1913) · *Zur Ermittlung eines Objektes aus zwei Perspektiven mit innerer Orientierung*

Given five pairs of matching points in two calibrated images, what rotation and translation direction relate the cameras? Kruppa reduced the problem to solving two homogeneous equations of degree six, excluding 25 of the 36 intersections to leave 11 epipole pairs (22 orientations). Because the two curves are always tangent at vertex $c$, that intersection has multiplicity 2, leaving $36 - 26 = 10$ generic epipole pairs (20 orientations). This directory reproduces Kruppa’s equations line by line and certifies the tangency multiplicity, the generic count of ten, and the resulting essential matrices over the rationals.

[Equation-by-equation comparison](classics_sim/kruppa1913/README.md) · [Implementation](classics_sim/kruppa1913/) · [Tests](tests/) · [Chinese translation](https://yuhangzang.github.io/zh/translations/kruppa-1913/) · [English write-up](https://yuhangzang.github.io/blog/math/kruppa-1913/) · [Chinese write-up](https://yuhangzang.github.io/zh/blog/math/kruppa-1913/)

## Quick Start

```bash
python -m pip install -e ".[dev]"
python -m pytest -v
```

[Math & Proofs](https://yuhangzang.github.io/blog/math/) · [Classics in Translation](https://yuhangzang.github.io/translations/) · [Classics in Lean 4](https://github.com/yuhangzang/classics-lean4)
