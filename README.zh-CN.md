<h1 align="center">经典算法与仿真</h1>

<p align="center">
  <a href="./README.md">English</a> · <strong>简体中文</strong>
</p>

<p align="center">
  <img src="assets/cover.svg" alt="经典算法与仿真" width="480">
</p>

用 Python 复现经典著作中的数学方法和计算过程。

## S001 · 克鲁帕五点相对定向方程组

埃尔温·克鲁帕（1913）·《从两幅已知内参的透视图测定三维物体》

已知两台相机的内参和两幅图像中的五对匹配点，怎样求出相机之间的相对旋转和平移方向？克鲁帕把这个问题化为联立求解两个六次齐次方程 $A(u)=0$ 和 $B(u)=0$。

- **贝祖定理与交点计数**　在复射影平面上，两条没有公共分量的六次曲线按重数计共有 $6 \times 6 = 36$ 个交点。克鲁帕扣除 25 个，余下 11 个。
- **在 $c=(0:0:1)$ 处相切**　克鲁帕把这个交点只计了一次。福热拉和梅班克 1990 年指出，两条曲线在这里相切，所以要计两次。原因可以归结为恒等式 $A+B=QC'-Q'C$，它的右边在 $c$ 处没有一次项。
- **一般有十个解**　我们列出一组可以用有理数精确检验的条件，证明满足条件的像点数据构成非空的扎里斯基开集。此时扣除 26 个交点，余下十个都是单交点，与德马聚尔 1988 年的定理一致。每个解有两种定向，克鲁帕定理一的 22 因此应为 20。

在两个算例中，我们从交点直接构造本质矩阵，精确检验五对匹配和德马聚尔方程。另用独立的五点求解器做反向数值核验，把它给出的核点代回两条六次曲线。

[逐式对照](classics_sim/kruppa1913/README.zh-CN.md) · [实现源码](classics_sim/kruppa1913/) · [测试](tests/) · [原著中译](https://yuhangzang.github.io/zh/translations/kruppa-1913/) · [中文解读](https://yuhangzang.github.io/zh/translations/simulations/kruppa-1913/) · [英文解读](https://yuhangzang.github.io/translations/simulations/kruppa-1913/)

## 快速开始

```bash
python -m pip install -e ".[dev]"
python -m pytest -v
```

[译丛](https://yuhangzang.github.io/zh/translations/) · [经典定理的 Lean 4 形式化](https://github.com/yuhangzang/classics-lean4/blob/main/README.zh-CN.md)
