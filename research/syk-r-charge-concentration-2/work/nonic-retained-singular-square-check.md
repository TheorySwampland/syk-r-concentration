# Singular square restoration

2026-10-20。本文及新 adapter 只准备 literal 1089（旧111）、literal 1345（旧121）和 literal 1346 的保存对象检查。没有运行数值、读取或 hash 大型数据文件，没有修改旧证书、冻结 checker、历史 ledger 或 accepted 状态。准备阶段只读取 source／bounded JSON／toolchain，并对数据文件取 `stat`。

## Contract

[Source contract](nonic-retained-singular-square-source-contract.json) 固定旧 rank、family、kernel JSON 和两个实际 kernel producer。[Adapter](nonic-retained-singular-square-check.py) 根据这些 producer 的实际写入规则验证以下关系。

* 111、1345 的有序原始 selector 分别为 `kernel.pivot_rows.index`、`kernel.pivot_columns.index`，且必须逐项等于原 rank JSON 的 `minor.row_index`、`minor.column_index`。它们是长度 r 的无重复原始下标，**不能排序**。
* 保存 factor 是 \(M=B[R,C]\) 的 PLUQ。`factorization.row_order` 和 `column_order` 是 \(0,\dots,r-1\) 的完整局部数学排列。必须有 `physical_row_order[i] = R[row_order[i]]`，列同理。Sparse checker 接收新 M stream 和这两条局部排列。
* 1346 直接使用原 B 的完整保存 factor 和完整数学排列；其前 r 项必须逐项等于 K producer 的 pivot selector，完整 order 的 u32-LE hash 也必须等于 K producer 保存的 `full_input_factor` order hash。该路线不需要导出 minor，也不读取另存的 minor factor 内容。
* 三个 K 都是原 W 行顺序后接原 U 列顺序；列先为左核、后为右核。`coordinate_rows` 必须等于 R 的升序补集后接 \(n+\) C 的升序补集。相应保存 K descriptor 必须一致，literal family、原始 B hash、basis hash、coefficient hash 和 producer source hash 逐项绑定；1345 与 1346 使用不同 manifest。
* 物理墙为 \(A=\begin{pmatrix}0&B\\-B^{\mathsf T}&0\end{pmatrix}\)。运行时显式创建独立空 D stream，使用 SHA256(empty)，交给冻结 [physical K checker](nonic-star-kernel-residual-engine.cpp) 检查 \(AK=0\)、指定 \(K[I,:]=I\) 和全部原始输入 hash。不会根据 compact kernel 重新构造 K。

| Case | Literal | B shape | Factor comparison | Saved physical K | Required wall rank |
| --- | ---: | --- | --- | --- | ---: |
| 111 | 1089 | 18244² | Ordered selected minor 18088² | 36488×312 | 36176 |
| 1345 | 1345 | 18932² | Ordered selected minor 18368² | 37864×1128 | 36736 |
| 1346 | 1346 | 18932² | Full B, candidate rank 18368 | 37864×1128 | 36736 |

Factor success 给出 \(\operatorname{rank}B\ge r\)，从而 \(\operatorname{rank}A\ge2r\)。Physical K success 给出 k 个线性无关核向量，且 \(2n-2r=k\)。两个报告绑定相同 manifest 后，metadata-only `complete` 阶段据此给出完整核；该阶段不重新读取 raw K。没有单个 raw-K gate 的通过足以自行释放 mixed orbit。

## Export

[Reusable sparse exporter](nonic-sparse-selected-minor-export.py) 使用 Python 标准库的 exact integer/struct 操作，没有 NumPy、FFLAS、BLAS 或 dense allocation。独立 CLI 为：

```text
uv run python work/nonic-sparse-selected-minor-export.py --request <request.json> --result <fresh-result.json>
```

Request 包含 `prime=251`、`original_rows`、`original_columns`、`original_B={path,bytes,sha256}`、`row_selector={path,bytes,sha256}`、`column_selector={path,bytes,sha256}`、`minor_output`，可选 `source_binding` 原样进入报告。Selector 是无 header 的 uint32 little-endian 原始下标。调用方负责将 request 和 selector 绑定到物理 basis 和原 producer，并在父进程执行同样的资源限制。

Worker 验证 selector 文件的长度、hash、范围和单射性，构造 original-to-local inverse；按 65536 条 triplet 一批读取**全部**原 sparse B，验证每个原始坐标和 \(0\le v<251\)。只有落在 \(R\times C\) 内的条目才写入新局部坐标。原始 stream 顺序、零值记录和重复记录保留，重复项的数学含义仍为模251相加。原 B 的完整 SHA256 和字节数通过后才发布新 minor；同时输出新 stream 的 SHA256。该过程不要求预知选中记录数，也不把新 stream 的 hash 冒充原 B 的 hash。

Adapter 的 `export` 阶段由 bounded child 调用同一 worker。原 selector 按原顺序重新写入新路径，旧 selector binary 不改动；随后 factor stage 读取 export receipt，冻结 [sparse LU checker](nonic-pluq-safe-full-residual-engine.cpp) 再次认证新 minor 字节和保存 factor，逐项检查 \(M[P_{\rm local},Q_{\rm local}]=LU\)。局部排列与原 selector 的作用只组合一次。

## Resource

每个 export／factor／kernel 子进程分别受 300 秒、实测 RSS <8 GiB 和单数组 <3 GiB 限制。Adapter 同时持有现有 factor 与 kernel lock，避免本批启动两个 heavy process；主线仍是唯一数值 operator。原始 B、选定 minor 和 K 不会同时展开为 dense matrix。以下是源码计划值，包括 native 的 1 GiB workspace reserve；不是新 benchmark。

| Case | Factor peak upper bound, bytes | Physical K peak, bytes | Largest mapped array, bytes |
| --- | ---: | ---: | ---: |
| 111 | 2590267524 | 1263758280 | 1308702976 |
| 1345 | 2634290304 | 1703056320 | 1349533696 |
| 1346 | 2718504816 | 1703043360 | 1433682496 |

Export 的计划约273 MB，主要是256 MiB Python/metadata allowance；数据 chunk 各655360字节，selector inverse 随原始行列数线性增长。新 sparse minor 最大不超过原 B 的16334300／16816000字节。Factor 实际资源计划在 export 后用新记录数收紧，不能超过 preparation 上界。磁盘另预留两个检查全失败时的完整 residual stream、一个 sparse minor、64 MiB text/build allowance 和16 GiB余量；不生成新 dense factor。

## Operator

以下是主线完成具体计划 GO 后的单次队列；本次只运行 `prepare`。`export-internal` 是 adapter 管理的 child 接口，主线使用 `export`。每一步输出排他创建；失败不重试、不搜索新 pivot、不修复旧 factor。

```text
uv run python work/nonic-retained-singular-square-check.py --case <111|1345|1346> --stage prepare
uv run python work/nonic-retained-singular-square-check.py --case <111|1345> --stage export
uv run python work/nonic-retained-singular-square-check.py --case <111|1345|1346> --stage factor
uv run python work/nonic-retained-singular-square-check.py --case <111|1345|1346> --stage kernel
uv run python work/nonic-retained-singular-square-check.py --case <111|1345|1346> --stage complete
```

每个 case 的 manifest 为 `work/nonic-retained-singular-square-<case>-manifest.json`。最终成功节点为 `work/nonic-retained-singular-square-<case>-complete.json`，status 为 `singular_square_complete_kernel_verified`，含 `B_rank`、`physical_wall_rank`、`physical_wall_nullity`、K／physical B／physical family descriptor，以及 rank report、kernel report、preparation manifest 的 hash 链。Consumer 可复用该完整核和同一个实际 K descriptor；不再检查 raw K。

111 服务 `01,b1` 和 `1O,b1`；1345 服务 `01,b2`；1346 服务 `1O,b2`。这些 root 的恢复本身不认证后续 U、T、LA、Z/Y、H2 或 orbit。
