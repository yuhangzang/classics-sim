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
- **切点重数的精确检验**　在复现的算例中，二阶项表明两条曲线在 $c=(0:0:1)$ 处的交点重数恰好为 2。克鲁帕只计了一次。按重数扣除后，剩余次数为 $36 - 26 = 10$。

我们将独立五点求解器给出的极点代回两个方程，计算残差，做单向数值核验。

[逐式对照](classics_sim/kruppa1913/README.zh-CN.md) · [实现源码](classics_sim/kruppa1913/) · [测试](tests/) · [原著中译](https://yuhangzang.github.io/zh/translations/kruppa-1913/) · [中文解读](https://yuhangzang.github.io/zh/translations/simulations/kruppa-1913/) · [英文解读](https://yuhangzang.github.io/translations/simulations/kruppa-1913/)

## 快速开始

```bash
python -m pip install -e ".[dev]"
python -m pytest -v
```

[译丛](https://yuhangzang.github.io/zh/translations/) · [经典定理的 Lean 4 形式化](https://github.com/yuhangzang/classics-lean4/blob/main/README.zh-CN.md)
