# Two-kernel restoration

2026-10-20。仅新增 source、原记录的 metadata adapter、固定编译产物和准备清单；未运行任何数值 gate、未读取或 hash 数学矩阵 binary，未释放旧 ledger hold。本计划消费 [mixed restoration 的最小合同](nonic-mixed-restoration-plan.md)，不重复 incoming、parity、Hall 或 transport 证明。

## Contract

| Branch | Actual pair | \(K_A\) | \(K_D\) | \(T\) | \(L_A\) | Original H2 minor |
| --- | --- | --- | --- | --- | --- | --- |
| 344 | 344 / **1345**, finite case 121 | \(42608\times1824\) | \(37864\times1128\) | \(1824\times1128\) | \(1824\times696\) | 696 |
| 88 | 88 / **1089**, finite case 111 | \(41524\times1400\) | \(36488\times312\) | \(1400\times312\) | \(1400\times1088\) | 1086 |

1345 的物理 B、K 和 basis 与 1346 严格分开。`u` 认证 \(U=G^{\mathsf T}K_A\)；新 `t` 认证 \(T=U^{\mathsf T}K_D\)，其中 T 行是原 \(K_A\) 列序、T 列是原 \(K_D\) 列序。`t_factor` 直接复用保存的完整矩形 T factor 及原数学 row/column gather order，逐项认证完整 \(T[P,Q]=L\,U_{\rm upper}\)，不执行新 PLUQ。

`la` 同时认证 \(T^{\mathsf T}L_A=0\) 和 \(L_A[F,:]=I\)。F 从原 residual JSON 的 `free_a_coordinate_index` 逐项保留，不从 nullity 或尾段位置推断。结合 T 的满列秩，\(L_A\) 是完整残余基。`ures` 认证 \(U_{\rm res}=UL_A\)，从而 \(K_D^{\mathsf T}U_{\rm res}=T^{\mathsf T}L_A=0\)。随后 `z` 直接检查完整 \(B_DZ=(U_{\rm res})_W\)，`h2` 检查 \((U_{\rm res})_U^{\mathsf T}Z-Z^{\mathsf T}(U_{\rm res})_U=H_2\)。不重演旧 compatibility compact factor 或 TRSM。

`u`、`z`、`h2` 原样复用冻结的 ordinary product native。新 native 只增加 `t`、`la`、`ures`，将所有 float32 有限整数先精确转为模 251 的非负 residue，再进行整数界严格小于 \(2^{53}\) 的 binary64 DGEMM。残差逐项输出，任何非零残差都完整保留。

## Source

* [主 wrapper](nonic-mixed-two-kernel-restoration.py)，SHA256 `f909f13d159a913bb731f63cbfb4a482d2f734e106f22a0ed4a2452ac60e403c`。
* [新 native](nonic-mixed-two-kernel-restoration-engine.cpp)，SHA256 `de265e93ff5bdb8287d646e1a2a786b21006f252bb176b404e399234973c9f04`；包含冻结 ordinary native，未修改原文件。
* [344 准备清单](nonic-mixed-two-kernel-restoration-344-manifest.json) 与 [88 准备清单](nonic-mixed-two-kernel-restoration-88-manifest.json) 已完成，仅有 `prepared_not_checked` 状态。
* H2 应使用 [terminal v2](nonic-mixed-two-kernel-restoration-terminal-v2.py)，SHA256 `4930999cd40252315361312c250c666917f26860e80ea618207e3cd8aa351805`；[344 v2 清单](nonic-mixed-two-kernel-restoration-344-terminal-v2-manifest.json) 和 [88 v2 清单](nonic-mixed-two-kernel-restoration-88-terminal-v2-manifest.json) 均已准备。v1 terminal 的 source 与清单保留为已被替代的准备记录；v1 曾错误地要求 collector 顶层有 `source_kernel_metadata`，v2 从已绑定的 `preparation.binding` 读取同一字段。v1 未进行数值操作。

每个 build 都绑定 source、included source、Python helper、compiler、compiler-resolved header closure、runtime library 和实际 executable/receipt 的 hash。两个产品清单共用同一份新 native；T 和 H2 使用既有冻结 dense checker，H2 factor 使用既有 safe factor engine。

## Resource

每个产品或 retained-T gate 单独限制 **300 秒**、RSS **8 GiB**、单数组或 mapping **3 GiB**。主 wrapper 计入 1 GiB + 16 MiB reserve，T checker 与 H2 terminal 计入 2 GiB reserve。下表为 metadata 计算的保守 RSS 计划，包含 reserve，不是 benchmark。

| Stage | 344 planned byte | 88 planned byte |
| --- | ---: | ---: |
| u | 2385891136 | 2052610944 |
| t | 2456503040 | 1845370112 |
| t_factor | 2186357760 | 2161642496 |
| la | 1136726240 | 1116759040 |
| ures | 2250760448 | 2198183168 |
| z | 1380557280 | 1527353376 |
| h2 | 1465278848 | 1660509184 |
| terminal v2 | 2167623520 | 2181184024 |

产品 gate 的最大计划约 2.29 GiB，最大单数组为 552511488 byte。每个 launch 前要求可用磁盘至少等于完整失败残差的上界，加 64 MiB 日志 allowance，再加 **16 GiB reserve**。H2 terminal 的 factor 与 full-check 合计最多 300 秒；只允许分解原 696 或 1086 阶有序 minor 一次，任何结构有效的低秩 candidate 仍进入完整恒等式检查。原 source selector R/C 与新 local P/Q 保持区分。

所有数值 launch 使用共享 `nonic-retained-star-factor-check.lock`，先写不可覆盖的 launch marker。退出、超时或失败后保留 marker、日志和完整或 partial residual，禁止自动重跑、换 minor、重复 rank search 或自动修补旧对象。参数 `--root-go --operator rank_engine_plan` 仅由收到 root GO 的指定 operator 使用；准备本身不构成 GO。

## Root

每个数值阶段和 collector 都要求：

* `nonic-retained-singular-star-<344|88>-kernel-report.json` 完整通过，其实际 K/B/D、W/U basis、原 kernel metadata 与 native 全恒等式绑定到本分支。
* `nonic-retained-singular-square-<1345|111>-complete.json` 完整通过，且 B rank 为 18368 / 18088，物理 K 维数为 1128 / 312，并与原字节和 physical family 一致。

主 collector 在所有七条 gate 完整通过后仅发布 `saved_two_kernel_second_order_provenance_verified`。它不计算 H2 rank、不恢复 orbit，也不改 ledger。terminal v2 另在保存的 H2 上认证原指定 minor；最终 orbit 结论由主线结合已接受的 rank、incoming 与 transport 合同单独释放。

## Command

以下从研究单元目录执行。全部准备已由 source operator 完成，无需再次 `prepare`。`<case>` 为 `344` 或 `88`；收到 root GO 后，指定 heavy operator 依次执行：

```sh
uv run --no-project python work/nonic-mixed-two-kernel-restoration.py --case <case> --stage u --root-go --operator rank_engine_plan
uv run --no-project python work/nonic-mixed-two-kernel-restoration.py --case <case> --stage t --root-go --operator rank_engine_plan
uv run --no-project python work/nonic-mixed-two-kernel-restoration.py --case <case> --stage t_factor --root-go --operator rank_engine_plan
uv run --no-project python work/nonic-mixed-two-kernel-restoration.py --case <case> --stage la --root-go --operator rank_engine_plan
uv run --no-project python work/nonic-mixed-two-kernel-restoration.py --case <case> --stage ures --root-go --operator rank_engine_plan
uv run --no-project python work/nonic-mixed-two-kernel-restoration.py --case <case> --stage z --root-go --operator rank_engine_plan
uv run --no-project python work/nonic-mixed-two-kernel-restoration.py --case <case> --stage h2 --root-go --operator rank_engine_plan
uv run --no-project python work/nonic-mixed-two-kernel-restoration.py --case <case> --stage collect
uv run --no-project python work/nonic-mixed-two-kernel-restoration-terminal-v2.py --case <case> --stage factor --root-go --operator rank_engine_plan
uv run --no-project python work/nonic-mixed-two-kernel-restoration-terminal-v2.py --case <case> --stage check --root-go --operator rank_engine_plan
```

任何阶段失败立即停在该节点并交主线判定；不启动依赖该节点的后继。
