# 核验与恢复

## 验收结论

2026-12-12 05:20 UTC，已在本单元 `output/` 实际增量构建 [`SYK.DeliveryAudit`](../output/SYK/DeliveryAudit.lean)，退出码为 0。[原始日志](audit/Delivery.log) 的 SHA-256 为 `3ce6461ae075e86f36ee1ed87402d5d8f22cab19a6816bbd54b3d1269fb74c25`。该入口只导入 [`SYK`](../output/SYK.lean)。[20 条完整类型与公理实录](audit/DeliveryAudit.txt) 的 SHA-256 为 `71f1372d0d8feb50110872451255090947fd918cf4e0c4ba9b93037c09c5723d`。对应 Lean 源码、项目配置和本条实录固定在 `4d1de96db67f5b2de3bd6b906a8a253f723b0650`。后续整理只涉及记录、索引、说明和许可。

```sh
/usr/bin/lockf -k /Users/Reiko/Project/Research/research-discussion/zoo/resource/ising.lock /usr/bin/nice -n 12 /usr/bin/env LEAN_NUM_THREADS=1 lake build +SYK.DeliveryAudit
```

* 实际使用 Lean 4.37.0-rc1 和 mathlib `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`。用共享包覆盖和已构建对象增量执行。最后这次 `SYK` 用时 4.9 秒，`SYK.DeliveryAudit` 用时 1.0 秒。日志末尾的 7,048 个 Lake 作业包含缓存、依赖和其他构建动作。
* [声明索引](Result.md) 与源码逐项比对。每个 `#check @...` 均配有 `#print axioms`。20 项均只含 `propext`、`Classical.choice` 和 `Quot.sound`，包括被引用的上游证明。不存在以外部公理保留的纯度上界、真空下界、空带估计、单谱或旋转假设。
* 日志含 102 行 `warning:`，其中 53 行涉及战术风格，31 行为未用节变量，9 行为过时名称，5 行为未使用的简化参数，另有 4 行简化建议。过时名称为 `mul_le_one₀`、`dif_pos`、`dif_neg` 与 `ContinuousLinearMap.sum_apply`。这些提示允许锁定版本构建成功。警告行数包括重复和来自先前构建的诊断。原始日志逐字节保留，包括三条 `Try this` 提示结尾的空格。
* 按共享机降优先指令，未启动冷构建、整套重放或重复的逐文件核验。没有给出跨机器冷构建通过的声明。

## 证据

| 入口 | 验收内容 |
| --- | --- |
| [交付](audit/DeliveryAudit.txt) | 最终 `import SYK` 后 20 条类型和 20 条公理。启用全名、宇宙层、证明和绑定变量类型显示。 |
| [主定理](audit/ResultAudit.txt) 与 [物理表述](audit/PhysicalAudit.txt) | 纯度稿 (2)、(25)、(1) 的六个主声明，另核任意酉实现的矩阵解释和全谱上确界。 |
| [任意态上界](audit/GoodTiltAudit.txt)、[真空下界](audit/VacuumLimitAudit.txt) 与 [单模等式](audit/PairBetaAudit.txt) | 逐尺寸一致上界、严格超阈概率的下界见证及单模有限尺寸极值。 |
| [原选态](audit/SelectedAudit.txt)、[规模插值](audit/SelectionGrowthAudit.txt) 与 [端点](audit/SelectionEndpointAudit.txt) | 固定谱序、可测不变选集、原常数、依概率的规模条件和空带分离。 |
| [全带](audit/BandFiniteAudit.txt)、[空带](audit/EmptyBandLimitAudit.txt) 与 [四阶符号](audit/MajoranaOverlapAudit.txt) | 真实耦合律上的概率界、四阶方差 $138/M$ 以及原稿的 $240/M$，交叠符号和四阶极限。 |
| [模块](audit/Module.tsv) | 每份正式 Lean 文件的 SHA-256、行数和局部直接导入。`SYK` 的传递闭包正好等于全部非查询模块。 |
| [查询记录](audit/Receipt.tsv) | 每个审计入口所用原日志、日志及摘录的 SHA-256、两类查询数。形成索引时逐条对照本地 31 份日志。最终入口保留完整原始日志，其他阶段保留相关原始消息与原日志指纹。 |
| [公理索引](audit/Axiom.tsv) | 每次实际 `#print axioms` 的全名、所在审计文件、源码行号和公理。声明在不同入口重查时保留多行。 |

全部 46 个审计入口合计 595 次 `#check`，588 次 `#print axioms`，后者覆盖 562 个不同声明，逐次均为上述三项。部分基础定义只查类型，另有单独查公理的引理，两种计数无需相同。最终 20 项两类查询一一对应。

早期多目标命令中的 `AtlasReplacementAudit`、`MajoranaAudit`、`ReplacementAudit`、`ResidualAudit`、`TransferAudit` 和 `TwoCopyAudit` 各自通过时，同批其他目标有失败。相应摘录保留 `Target built, other targets failed`，只证明当时该目标完成。此后正文依赖已在最终成功的单目标导入链内核验。[阶段历史](History.md) 保留各次状态。`Transfer.txt`、`TwoCopy.txt` 等早期节选不重复计数。

[摘录工具](../draft/record.py) 只提取相应模块自己的 `info` 诊断。最初的工具曾在其他模块的消息头后继续拼接缩进的行，现已按消息边界重新提取。该修正未删去任何本模块查询，未改动最终 20 项记录。早期条目的精确数目以 [查询记录](audit/Receipt.tsv) 为准。

## 规模

以下行数按实际文件计，未重复累加不同目标的共享模块。最后一列为去掉空白和注释等非代码行的静态估计。第三方混合文件整份从本地净新增量中扣除，主入口和所有查询也排除在净新增量外。

| 类别 | 文件 | 全部行 | 非空代码行 |
| --- | ---: | ---: | ---: |
| 本地证明正文 | 110 | 19,387 | 14,897 |
| 含上游改编的混合文件 | 9 | 1,561 | 1,174 |
| 上游文件和裁取 | 9 | 1,835 | 1,154 |
| 原 Atlas 模型及观测量 | 2 | 120 | 60 |
| 公开导入入口 | 1 | 17 | 8 |
| 查询 | 46 | 1,666 | 1,398 |
| 合计 | 177 | 24,586 | 18,691 |

[九个混合文件](Upstream.md) 是 `GaussianTrace`、`Marginal`、`ParsevalBasis`、`Prefix`、`RotationWeight`、`Spectrum`、`Sphere`、`SphereBeta` 和 `TiltStein`。末次整理时依源码署名把借鉴 GDM 证明的 `Marginal` 与 `ParsevalBasis` 共 282 行也整份扣除。阶段记录中的旧口径保留。按最终口径，`SYK.SelectedAudit` 涉及 48 个本包模块，净正文 5,396 行。它与 `SYK.ResultAudit` 合并去重为 117 个模块，净正文 17,827 行。完整 `SYK` 正文导入链共 131 个模块、22,920 行，含原件、改编、上游和入口。

[备选证明](../draft/Moment/) 的 7 个文件共 872 行，未经正式验收。它们以及上游检索副本、脚本、日志和输入都不参与构建或上述计数。

## Comparator

[原 Atlas 配置](../input/atlas/lakefile.toml) 锁定 `constructive_qft_comparator` 的 `e5a34e26ae0366de23e08877285e1eeea9ee1fdf`。原 [Challenge](../input/atlas/Challenge.lean.txt) 的唯一目标 `central_band_strong_subsystem_eth` 要求 $\Pr(\Delta_{N,m}>\varepsilon)\to0$ 对每个 $\varepsilon>0$ 成立。交付中的全带推论为 $\Pr(\Delta_{N,m}>C_m+\varepsilon)\to0$ 且 $C_m>0$。旧选态结论另有选集假设。原包没有匹配的部分命题，故未运行 Comparator。没有改写原命题、导入含占位的模块或将部分成果列为整题通过。

## 恢复

完整单元保留 [原始输入](../input/README.md)、[独立源码包](../output/README.md)、[依赖许可](../output/Dependency.md)、[中稿](Proof.zh.md) 和 [英稿](Proof.en.md)。只恢复 Lean 工程时取 `output/` 即可，无需复制 `.lake`、`draft` 或外部私有仓的工作树。共享机上仍按 [入口](../ENTRY.md) 执行单锁短命令，独立机器见源码包说明。

在本单元根目录进行只读完整性检查可用以下命令。它们核对已存结果，不启动 Lean。

```sh
(cd input && shasum -a 256 -c SHA256SUMS)
(cd output && shasum -a 256 -c SHA256SUMS)
uv run --no-project python -B draft/audit.py
```

[静态检查](../draft/audit.py) 对照输入、两个 Atlas 模块、工具链、源码摘要、局部导入链、查询行号、声明名、正文中的常见占位标记和实录。它还调用 [声明对照](../draft/interface.py)，查验正文列出的全部 Lean 声明头。默认模式可离线读取封存结果，只有重建索引的 `--emit` 模式需要原工作目录中的成功构建对象与阶段日志。静态检查的作用限于完整性。实际 Lean 验证以原日志和编译时的公理输出为据。
