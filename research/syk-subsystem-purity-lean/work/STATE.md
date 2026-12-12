# 交付状态

2026-12-12 UTC。本单元请求的部分结论已完成。固定 Lean 版本为 `4d1de96db67f5b2de3bd6b906a8a253f723b0650`。从 [公开导入入口](../output/SYK.lean) 可访问全部成果。这里的公开指 Lean 模块可见性。私有仓与原始输入未对外发布。

## 主结论

* 固定 $m\ge1$，$1<r<2^m$，$N=2n$。对每个密度矩阵先宇称平均，在 Haar 正交标架下取首 $m$ 个模式的约化态。$D=2^m\operatorname{Tr}\rho_{\rm local}^2$ 的严格超阈概率先计算，再逐尺寸对输入态取上确界。其 $N^{-1}\log$ 极限恰为 $(m/2)\log(2-r^{1/m})$。全零正宇称真空有同一指数。两者最终为正。单模另有精确有限尺寸极值与 Beta 律。
* 原样独立高斯四次 SYK 取 $n=4(j+1)+1$。所有正宇称单位本征向量、所有能量的纯度上确界有扩充实数对数上率，前述右端增加 $(\log2)/2$。保留简并本征空间的全部单位向量。零概率取 $\log0=-\infty$。
* 原闭带 $[-1,1]$ 的最坏迹范数缺陷在 $\sqrt{(2-2^{-1/m})^m-1}+\varepsilon$ 处的超阈概率趋零，对每个 $\varepsilon>0$ 成立。空带按题面取 $2$，空带概率已单独证明趋零。阈值常数严格在零与一之间。**未证明实际 SYK 最优性或 Atlas 的任意正阈值趋零。**
* [可测不变选集](Selected.md) 上保留原有限样本常数和依概率趋零的次指数定理。每个固定保向旋转的零测例外集可以不同，空选集取零。[规模插值](Growth.md) 允许选集的指数规模上界仅依概率成立。

所有主结论的参数和前提均见 [定理对照](Result.md) 与 [交付实录](audit/DeliveryAudit.txt)。证明稿有 [中文](Proof.zh.md) 和 [英文](Proof.en.md)。[输入](../input/README.md) 固定原题与后续差异。2026-12-12 05:39 UTC 复查 `angular.md` 和 `purity.md`，`72365f2` 后涉及两文件的提交仍仅 `4aa1bf58`，追加最大本征值一节。旧选态稿式 (2) 的下标按非空偶子集读。

## 验收节点

| UTC | 本仓提交 | 实际范围 |
| --- | --- | --- |
| 03:21 | `cd9d6fe` | 启动及原件封存。 |
| 04:25 | `287c357` | [选态独立验收](audit/SelectedAudit.txt)，固定谱序及原稿 (6)、次指数极限。 |
| 05:05 | `9cb17a8` | [六个主声明](audit/ResultAudit.txt)，纯度稿 (2)、(25)、(1) 完成。 |
| 05:12 | `d6c3fda` | [矩阵与全谱上确界](audit/PhysicalAudit.txt)、[单模精确律](audit/PairBetaAudit.txt) 及实际选窗。 |
| 05:18 | `15e6013` | [规模插值](audit/SelectionGrowthAudit.txt)、[选态端点](audit/SelectionEndpointAudit.txt) 和 [四阶交叠符号](audit/MajoranaOverlapAudit.txt)。 |
| 05:20 | `4d1de96` | 仅导入 `SYK` 的 [20 项核验](audit/Delivery.log) 通过。自启动约 119 分钟，包含编写、阅读、等待和编译。 |
| 05:36 起 | `9d322d5`、`ea19aa5` | 依赖许可、源码与实录索引、原稿引理对照。Lean 文件和工具链保持不变。 |

[审计说明](Audit.md) 汇总 46 个审计入口和 131 个正文、依赖及根模块。正式 Lean 共 24,586 行，保守扣除全部上游、混合、Atlas、索引及查询后，净新增正文 19,387 行。20 项交付声明传递公理均为 `propext`、`Classical.choice`、`Quot.sound`。锁定版增量构建通过，存在风格和过时名称等警告。未作冷启动重放。原 Comparator 仅有完整趋零声明，未运行同题比较。没有待核的主结论或外部阻塞。阶段细节见 [历程](History.md)，资源读数属于共享账号，不按本任务计费。

## 恢复

1. 核对 [原始输入](../input/SHA256SUMS) 与 [输出文件](../output/SHA256SUMS)。[源码包](../output/README.md) 附工具链、锁定清单、配置、第三方源码及 [许可](../output/Dependency.md)。工作区私有的包覆盖与缓存不随包复制。
2. 在单元根目录以 `uv run --no-project python -B draft/audit.py` 只读校验现存源码和验收记录。无需 Lean 或缓存。
3. 需要复查 Lean 时，从 `output/` 依照 [入口](../ENTRY.md) 的资源限制选一个实际目标。交付入口为 `+SYK.DeliveryAudit`，旧选态的独立入口为 `+SYK.SelectedAudit`。已验版本没有待跑任务。
4. [旧模块名](Module.md) 仅供追踪早期拆分。[备选分支](../draft/Moment/) 没有通过核验，且未进入正式导入链。原题的进一步研究留给原研究单元。
