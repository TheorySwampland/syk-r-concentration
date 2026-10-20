# Saved ordinary product

2026-10-20。新增 [通用保存乘积入口](nonic-mixed-saved-product-check.py) 处理 case344、88、020、010，复用冻结的 [generic native](nonic-mixed-saved-product-engine.cpp) 与 case24 utility；case24 全部既有文件保持不变。当前交接只准备源码与计划，未执行 build、prepare 或数值阶段。

| Case | 原 literal character | Square partner | 物理 wall 维数 \(m\) | Partner B 阶数 \(n\) | 完整 K 列数 \(h\) | 原 H2 指定 minor |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| 344 | 344 | 221 | 42608 | 20192 | 1824 | 1824 |
| 88 | 88 | 211 | 41524 | 19562 | 1400 | 1398 |
| 020 | 320 | 221 | 40440 | 20192 | 1068 | 1064 |
| 010 | 64 | 211 | 39206 | 19562 | 452 | 442 |

`020`、`010` 是 case 标签，分别绑定旧 character320、character64；010 的旧 coupling prefix 是无编号的 `nonic-mixed-second-order`。原 G 的行列分别保持 wall 和 square partner 的物理 W+U 次序；K、U、Z、H2 的原文件、记录 hash、维数、原生成源码、basis 与 coefficient recipe 都被绑定。

## Gate

`prepare` 可先于 K root 完成，只读取有界源码、JSON、basis 和 coefficient，检查数学矩阵文件长度并编译冻结 native；它不读取或 hash G/B/D/K/U/Z/H2，也不声称 pending root 已通过。

每次数值启动都要求 `nonic-retained-singular-star-<case>-kernel-report.json` 实际通过，明确认证原 K 是完整物理 kernel，并绑定其原 K 元数据、B/D、物理 W/U basis、给定 identity-row 次序与完整 \(A K=0\) 检查；同时要求 `nonic-retained-square-<partner>-report.json` 实际认证对应 B 满秩。缺失、失败或不一致的 root 均停止该启动。

三条独立恒等式依次为：

* `u`：原保存的 \(U=G^{\mathsf T}K\)，完整检查 \(2nh\) 项。
* `z`：原保存的 \(BZ=U_W\)，完整检查 \(nh\) 项。
* `h2`：原保存的 \(H_2=U_U^{\mathsf T}Z-Z^{\mathsf T}U_U\)，完整检查 \(h^2\) 项。

稀疏乘法逐条读取原 `<uint32 row,uint32 column,uint16 value>` stream，先归一化至模 251 的非负整数，用 signed int64 完整累加；H2 使用非负整数 binary64 DGEMM，点积严格小于 \(2^{53}\)。原 float32 编码须为有限整数且绝对值不超过 \(2^{53}\)，每项独立归一化。每个 native 检查输入前后完整 hash，保存完整非零残差；成功与失败均不能由旧 rank、determinant 或小样本推定。

`collect` 仅在三条完整恒等式和两条实际 root 都通过后写 `saved_ordinary_second_order_provenance_verified`，其 `H2_rank_certified` 仍为 false。随后 [指定 minor terminal](nonic-mixed-saved-product-terminal.md) 保持原 coupling 的有序 R/C，只 factor 一次并完整检查 \(H_2[R[P],C[Q]]=L U\)；所有结构有效的候选都检查，包括 rank 低于目标的候选。只有 root 可据完整链推导 orbit 后果。

## Command

在研究单元根目录，由唯一数值 operator 按 case344 → 88 → 020 → 010 执行。以下 `<case>` 必须替换为实际 case：

```sh
uv run --no-project python work/nonic-mixed-saved-product-check.py --case <case> --stage prepare
uv run --no-project python work/nonic-mixed-saved-product-check.py --case <case> --stage u
uv run --no-project python work/nonic-mixed-saved-product-check.py --case <case> --stage z
uv run --no-project python work/nonic-mixed-saved-product-check.py --case <case> --stage h2
uv run --no-project python work/nonic-mixed-saved-product-check.py --case <case> --stage collect
uv run --no-project python work/nonic-mixed-saved-product-terminal.py --case <case> --stage prepare
uv run --no-project python work/nonic-mixed-saved-product-terminal.py --case <case> --stage factor
uv run --no-project python work/nonic-mixed-saved-product-terminal.py --case <case> --stage check
```

Product 的四个 prepare 共享新 `nonic-mixed-saved-product-build.json`，其 build key 绑定 generic native、通用 Python、冻结 utility、toolchain helper 及实际 compiler/header/runtime。每条 product 恒等式独立限时 300 秒；terminal factor/check 两次 native 合计限时 300 秒。每数组严格小于 3 GiB，RSS 严格小于 8 GiB，环境固定 `OMP_NUM_THREADS=1`、`VECLIB_MAXIMUM_THREADS=4`。启动 marker、candidate、日志及完整或中断残差保留；失败不自动重跑。

## Resource

| Case | Product 最大保守峰值 bytes | U 完整残差上界 bytes | Z 完整残差上界 bytes | H2 完整残差上界 bytes |
| --- | ---: | ---: | ---: | ---: |
| 344 | 2441069056 | 736604160 | 368302080 | 33269760 |
| 88 | 2096916832 | 547736000 | 273868000 | 19600000 |
| 020 | 1867542976 | 431301120 | 215650560 | 11406240 |
| 010 | 1409367280 | 176840480 | 88420240 | 2043040 |

上表 product 峰值含 1 GiB 加 16 MiB workspace reserve，不新建 dense 数学矩阵。每条启动另要求完整最坏残差、64 MiB 文本/log allowance 与 16 GiB 可用空间 reserve。各 case 的 `nonic-mixed-saved-product-<case>-source-plan.json` 给出精确阶段内存、磁盘、路径、源码 hash 与 pending gate 合同；terminal 资源见其单独说明。

源码和计划的存在不代表数值通过。当前 source-only 检查只验证语法、导入、有界元数据及物理 basis/coefficients；没有读取或 hash G/B/D/K/U/Z/H2，没有生成任何新数值证书。
