<h1 align="center">算法代码复现</h1>

<p align="center">
  <a href="./README.md">English</a> · <strong>简体中文</strong>
</p>

<p align="center">
  <img src="assets/cover.svg" alt="算法代码复现" width="480">
</p>

用 Python 复现经典著作中的数学方法和计算过程。

## 克鲁帕五点问题新解：从六次曲线相切到本质矩阵

埃尔温·克鲁帕（1913）·《从两幅已知内参的透视图测定三维物体》

已知两台相机的内参和两幅图像中的五对匹配点，怎样求出相机之间的相对旋转和平移方向？克鲁帕把这个问题化为联立求解两个六次齐次方程，在 36 个交点中剔除 25 个，得出 11 对核点（22 种定向）。但两条曲线在顶点 $c$ 处恒相切、应计重数 2，一般情形实为 $36 - 26 = 10$ 对核点（20 种定向）。本目录逐式复现原论文方程，并在有理数域上精确检验了相切重数、一般十解与对应的本质矩阵。

[逐式对照](classics_sim/kruppa1913/README.zh-CN.md) · [实现源码](classics_sim/kruppa1913/) · [测试](tests/) · [原著中译](https://yuhangzang.github.io/zh/translations/kruppa-1913/) · [中文解读](https://yuhangzang.github.io/zh/blog/math/kruppa-1913/) · [英文解读](https://yuhangzang.github.io/blog/math/kruppa-1913/)

## 快速开始

```bash
python -m pip install -e ".[dev]"
python -m pytest -v
```

[数理笔记](https://yuhangzang.github.io/zh/blog/math/) · [译丛](https://yuhangzang.github.io/zh/translations/) · [定理形式化](https://github.com/yuhangzang/classics-lean4/blob/main/README.zh-CN.md)
