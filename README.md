<h1 align="center">Executable Classics</h1>

<p align="center">
  <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <img src="assets/cover.svg" alt="Executable Classics" width="480">
</p>

Python reconstructions of mathematical procedures from historical texts.

## S001 · Erwin Kruppa (1913)

Kruppa counted eleven solutions to the five-point relative orientation problem for calibrated cameras. In the worked examples, two sextics share a tangent at an intersection he discarded. An exact second-order check shows that this intersection counts twice, leaving degree ten.

An independent five-point solver provides a one-way numerical check. We substitute its epipoles into Kruppa’s sextics and measure the residuals.

[Implementation](classics_sim/kruppa1913/) · [Tests](tests/test_kruppa1913.py) · [Chinese translation](https://yuhangzang.github.io/zh/translations/kruppa-1913/) · [English write-up](https://yuhangzang.github.io/translations/simulations/kruppa-1913/) · [Chinese write-up](https://yuhangzang.github.io/zh/translations/simulations/kruppa-1913/)

## Quick Start

```bash
python -m pip install -e ".[dev]"
python -m pytest -v
```

[Classics in Translation](https://yuhangzang.github.io/translations/) · [Classics in Lean 4](https://github.com/yuhangzang/classics-lean4)
