# Saved ordinary H2 terminal

2026-10-20。[通用终端入口](nonic-mixed-saved-product-terminal.py) 处理剩余四条 ordinary 链，优先 case344。它对原 coupling 指定的有序 minor 只产生一次新分解，然后使用冻结的 dense checker 检查完整恒等式。case24 及其全部既有文件保持冻结。

| Case | 原 literal character | 原 coupling prefix | 原 H2 阶数 | 指定 minor 阶数 | 完整检查元素数 |
| --- | ---: | --- | ---: | ---: | ---: |
| 344 | 344 | `nonic-mixed-second-order-344` | 1824 | 1824 | 3326976 |
| 88 | 88 | `nonic-mixed-second-order-88` | 1400 | 1398 | 1954404 |
| 020 | 320 | `nonic-mixed-second-order-020` | 1068 | 1064 | 1132096 |
| 010 | 64 | `nonic-mixed-second-order` | 452 | 442 | 195364 |

原 source selector R/C 保持 coupling JSON 中的给定次序，不排序；新 factor 的 P/Q 是 minor 内部的完整数学排列，单独保存。验证式为 \(H_2[R[P],C[Q]]=L\,U\pmod{251}\)。所有结构有效的 candidate 都必须进入完整 oracle，包括候选 rank 小于指定 minor 阶数的情形。只有完整恒等式通过才能认证该 minor 的 rank；旧 determinant 不作为前提。入口不写 cohomology、orbit 或 ledger 结论。

## Command

在研究单元根目录，由唯一数值 operator 按顺序执行，`<case>` 取 `344`、`88`、`020` 或 `010`：

```sh
uv run --no-project python work/nonic-mixed-saved-product-terminal.py --case <case> --stage prepare
uv run --no-project python work/nonic-mixed-saved-product-terminal.py --case <case> --stage factor
uv run --no-project python work/nonic-mixed-saved-product-terminal.py --case <case> --stage check
```

`prepare` 只绑定源码、小元数据与 source selector，检查数学输入文件长度，并编译冻结的 native；它不读取或 hash H2，可先于 product collector PASS。`factor` 和 `check` 都要求 [通用保存乘积入口](nonic-mixed-saved-product-check.py) 的同 case collect 已实际 PASS，同时精确绑定其原 K 元数据、实际完整物理 kernel 与 square partner 根证据以及 U/Z/H2 三条证据。已关闭的物理恒等式不重新运行。

两次 native 启动合计最多 300 秒，阶段间空闲时间不计；每数组小于 3 GiB，RSS 小于 8 GiB。保守峰值含 2 GiB workspace reserve；启动前另留 16 GiB 可用空间 reserve 和 64 MiB 文本/log allowance。

| Case | 保守峰值 bytes | 新 factor bytes | 完整残差最大 bytes | 新 binary 总上界 bytes |
| --- | ---: | ---: | ---: | ---: |
| 344 | 2210391168 | 13307904 | 33269760 | 46621440 |
| 88 | 2192215096 | 7817616 | 19544040 | 27395208 |
| 020 | 2180497008 | 4528384 | 11320960 | 15874880 |
| 010 | 2161351240 | 781456 | 1953640 | 2745704 |

残差以 `<uint32 row, uint32 column, uint16 value>` 完整保存在原 H2 坐标中。case344 和 case88 的最坏残差超过 16 MiB 小元数据上限，入口先约束完整残差长度，再流式校验其 hash。启动 marker、candidate、完整或中断残差和 log 均保留；不自动重跑，不更换 factor。输出统一使用 `nonic-mixed-saved-product-<case>-terminal-*` 新路径。

## Source handoff

当前工作仅实现源码并检查语法和 bounded metadata 接口；未执行 `prepare`、数值或 native 阶段，未读取或 hash 数学 binary，未修改任何既有冻结文件。终端通过 `MAIN_SHA` 固定通用保存乘积 Python 源码，并通过原 retained Schur helper 固定 dense factor/checker 与构建来源。
