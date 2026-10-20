# Saved product gate

2026-10-20。新增 [通用 native](nonic-mixed-saved-product-engine.cpp) 和 [case24 adapter](nonic-mixed-saved-product-24-check.py)，只直接认证保存的普通二阶乘积，不重新求核、求逆、三角求解或搜索秩。native 的三个 stage 不依赖 case24 的尺寸，可复用于 00,b1、00,b2、0O,b0、0O,b1、0O,b2 五条普通 square-partner 链；当前 metadata adapter 仅绑定 0O,b0。

## Identity

以原物理基为准，检查完整恒等式

\[
G^{\mathsf T}K_{24}=U,\qquad
B_{201}Z=U_W,\qquad
U_U^{\mathsf T}Z-Z^{\mathsf T}U_U=H_2.
\]

`G` 为 \(40365\times37806\)，`K24` 为 \(40365\times879\)，`U` 为 \(37806\times879\)，`Z` 为 \(18903\times879\)，`H2` 为 \(879\times879\)。`U_W` 是 U 的前 18903 行，`U_U` 是其后 18903 行。

顺序与符号来自 [原 producer](nonic-mixed-second-order-engine.cpp) 的实际写出顺序：先保存完整 `U=G^T K`；求解后通过 `column_order` 散回原物理 U 坐标，保存 `Z`；随后形成 `P=U_U^T Z` 并保存 `P-P^T`。因此 `Z` 不处于 LU 排列坐标。原 A 的约定为 `[[0,B],[-B^T,0]]`，对应的上述正负号不可交换。两个物理 `W+U` 基及 `G=top(row wedge gamma1041 wedge column)` 的系数、whole-family transport、原 sparse stream 来源均与 [原 manifest](nonic-mixed-second-order-24-manifest.json) 和 [原 coupling](nonic-mixed-second-order-24-coupling.json) 绑定。

adapter 直接复用 [已接受完整 K24](nonic-chi24-wall-restoration.json) 和 [已接受 B201 满秩](nonic-retained-square-201-report.json)。B201 可逆后，`B201 Z=U_W` 即为所需半个逆像作用，不需保存完整 \(A^{-1}U\)，也不依赖旧 FFLAS/TRSM 输出内部状态。

## Arithmetic

每个 dense 输入先检查完整 SHA256 和 float32 编码：有限整数且绝对值不超过 \(2^{53}\)，再精确转换为 int64 并取模 251 到 `[0,250]`。sparse 输入按原 `<IIH>` 字节流读取，重复坐标相加，使用有界 signed int64 累加；每条记录最多贡献 62500，记录总数的全局界在计算前检查。无需稠密化或保留 G/B。

H2 阶段使用非负 canonical double 的一次 DGEMM。每个点积至多 \(18903\cdot250^2=1181437500<2^{53}\)，每个乘积和部分和都精确。先验证输出有限、整数且处于该界内，再以 int64 计算 `P[i,j]-P[j,i]` 并比较保存的每个 H2 元素。

各输入在读取时和计算结束后均按预期 SHA256 绑定。wrapper 另外绑定 native 源码、adapter、冻结 toolchain helper、编译器、完整头文件依赖、链接 stub、runtime、可执行文件及 build receipt；原 metadata 与已接受证据在 stage 前后保持相同。所有非零残差完整写为 `<IIH>`，值为 `product-minus-saved modulo251`，JSON 只附前 16 个样本。

## Execution

数值启动权仍属于 `/root/rank_engine_plan`。在研究单元根目录顺序执行；每个数值 stage 各自最多 300 秒：

```sh
uv run --no-project python work/nonic-mixed-saved-product-24-check.py --stage prepare
uv run --no-project python work/nonic-mixed-saved-product-24-check.py --stage u
uv run --no-project python work/nonic-mixed-saved-product-24-check.py --stage z
uv run --no-project python work/nonic-mixed-saved-product-24-check.py --stage h2
uv run --no-project python work/nonic-mixed-saved-product-24-check.py --stage collect
```

`prepare` 编译并冻结 bounded metadata，不读取或 hash 数学大 binary。其余三个 stage 是独立的直接恒等式检查；一个 stage 的失败不改变保存的 U/Z/H2。launch marker、stdout/stderr、完整或中断的 partial residual 均保留，已有输出或 marker 阻止重跑。只在三条恒等式全部通过时，`collect` 生成 `work/nonic-mixed-saved-product-24-report.json`；它不包含 H2 秩或 orbit 恢复声明。

| Stage | 完整比较元素 | 含 reserve 的计划峰值 bytes | 最坏完整残差 bytes |
| --- | ---: | ---: | ---: |
| `u` | 33231474 | 1702484186 | 332314740 |
| `z` | 16615737 | 1456216478 | 166157370 |
| `h2` | 772641 | 1565031368 | 7726410 |

最大单数组为 265851792 bytes，均低于 3 GiB；每阶段 RSS cap 为 8 GiB。计划含 1 GiB workspace reserve 和 16 MiB IO/metadata allowance。所有三个完整失败残差合计最多 506198520 bytes，不写新稠密矩阵；每阶段另外要求 16 GiB 磁盘余量及 64 MiB 文本/log allowance。固定环境 `OMP_NUM_THREADS=1`、`VECLIB_MAXIMUM_THREADS=4`。

## Handoff

本次仅执行 native `-fsyntax-only`、Python 语法检查和 bounded metadata binding；二者通过。没有运行 native、读取数学大 binary、hash 数学大 binary 或生成 numerical manifest。

三条来源恒等式通过后，下一独立终端是 [原 coupling](nonic-mixed-second-order-24-coupling.json) 规定的 872 阶有序 H2 minor。使用已冻结的 generic dense factor/identity checker，仅分解该指定 minor 并认证全部因子恒等式。当前新增源文件不重搜 rank profile，也不据旧 `rank=872` 数值恢复 orbit 或 ledger。
