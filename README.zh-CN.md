<h1 align="center">经典算法与仿真</h1>

<p align="center">
  <a href="./README.md">English</a> · <strong>简体中文</strong>
</p>

<p align="center">
  <img src="assets/cover.svg" alt="经典算法与仿真" width="480">
</p>

用 Python 复现经典著作中的数学方法和计算过程。

## S001 · 埃尔温·克鲁帕（1913）

克鲁帕在研究已知相机内参的五点相对定向问题时，算出了 11 个解。在复现的算例中，两条六次曲线在他排除的一个交点处共切。对二阶项的精确检验表明，这个交点的重数恰好为 2。按重数扣除后，结式中剩余因子的总次数从 11 降到了 10。

我们还用独立的五点求解器算出极点，再将它们代回克鲁帕的两条六次曲线方程，计算残差，做单向数值核验。

[实现源码](classics_sim/kruppa1913/) · [测试](tests/test_kruppa1913.py) · [原著中译](https://yuhangzang.github.io/zh/translations/kruppa-1913/) · [中文解读](https://yuhangzang.github.io/zh/translations/simulations/kruppa-1913/) · [英文解读](https://yuhangzang.github.io/translations/simulations/kruppa-1913/)

## 快速开始

```bash
python -m pip install -e ".[dev]"
python -m pytest -v
```

[译丛](https://yuhangzang.github.io/zh/translations/) · [经典定理的 Lean 4 形式化](https://github.com/yuhangzang/classics-lean4/blob/main/README.zh-CN.md)
