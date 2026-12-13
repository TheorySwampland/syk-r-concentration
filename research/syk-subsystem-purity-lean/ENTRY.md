# Lean 形式化

## 当前结果

已完成任意态 Haar 纯度最优尾率、真空匹配、真实四次 SYK 的全谱上界与闭带正常数阈值，以及可测不变选态的次指数结论。固定版 `4d1de96` 的 [交付入口](output/SYK/DeliveryAudit.lean) 只导入 `SYK`，20 条声明均已实编并核查传递公理。**完整 Atlas 趋零目标仍未解决。**

* 核对声明、可测性、空带约定与原稿式号，见 [定理与引理对照](work/Result.md)、[选态](work/Selected.md) 和 [规模插值](work/Growth.md)。
* 复核类型与公理，见 [实际输出](work/audit/DeliveryAudit.txt)、[原始日志](work/audit/Delivery.log) 和 [验收说明](work/Audit.md)。
* 续接与恢复，见 [交付状态](work/STATE.md)、[独立源码包](output/README.md)、[上游](work/Upstream.md) 和 [依赖许可](output/Dependency.md)。
* 双语证明说明见 [中文](work/Proof.zh.md) 和 [English](work/Proof.en.md)。

## 任务

### 形式化目标

形式化 [固定模式约化纯度稿](input/purity.md) 式 (2) 的任意态 Haar 旋转最优尾率和式 (25)、(1) 的真实四次 SYK 推论。保留任意混态的宇称平均、每个尺寸先取态的上确界、固定子系统及真空匹配下界。结合 [选态稿](input/original/selected-subsystem-eth.md) 式 (6) 及次指数极限，该部分可单独验收。严格遵循 [原题](input/problem.md) 的独立高斯系综、正宇称、闭带内所有单位本征向量、首个子系统及空带记 2 的约定。选态空集最大值记 0。

原题完整目标是 [Atlas 声明](input/atlas/Challenge.lean.txt) 中的 `ResearchAtlas.Atlas0063SykStrongSubsystemEth.central_band_strong_subsystem_eth`，由 t14q 独立研究。正常数上界并未解决此目标。本单元不做 #5 数值。按实际证明范围区分定理、引理和条件推论。保持题面原样，禁止用额外公理、占位或导入 Challenge 获得目标。

### 已有材料

* [输入与版本](input/README.md) 收录原单元、`72365f2` 的 [角度稿](input/angular.md) 与纯度稿、后续差异、[复核](input/review/syk-update.md) 和 Atlas 依赖。
* 续接先读 [当前状态](work/STATE.md)。[正式项目](output/) 和 [草稿](draft/) 分开存放。

### 资源和权限

* 资源为共享 M2 八核、24 GiB，参考仓、数学库和上游索引只读，文件操作限本单元。
* 允许联网查重和获取依赖，可安排 GPT-6.3-Astra 子代理。只分批提交本目录，保留并行改动与既有同步机制，不推送、不移除 remote、不发布。
* 复用锁定 mathlib 与 Lake overrides。按 03:50 UTC 降优先指令暂停大批构建和整套重放，只由主端进行必要的短编或直接交付验收，在 `output/` 给实际命令加前缀 `/usr/bin/nice -n 12 /usr/bin/env LEAN_NUM_THREADS=1`。codex1 周额度低于 1% 时保留续接点。

## 证明推进

围绕目标定理补齐关键缺口，复用适用的证明和库。开始大型实现前，先查找已有的形式化结果，核对其实际声明和假设。日常采用增量构建、复用编译结果。额外检查围绕具体问题展开，解决后继续推进证明。

将未完成的 Lean 草稿、辅助程序和必要数据保存在持久的 `draft/` 中，暂时不能构建的源码也要保留。有复用价值的补充证明和备选路线也可保留。在 `work/STATE.md` 中记录当前进展、剩余条件和材料用途，方便后续接续工作。目标或工作方式发生变化时，同步修订对应说明。

## 交付

正式项目放在 `output/`，交付前确认构建通过。项目应有清楚的架构，并随附必要源码、修改过的第三方代码、工具链和依赖的版本及恢复说明，使其能够独立构建和分发。参考原文与采用版本保存在 `input/`。

将最终定理的实际完整 Lean 类型整理成便于 Owner 阅读的形式，保留全部参数和假设，包括隐式参数与类型类参数。说明自定义概念和额外假设，并列明实际公理依赖。Owner 核对陈述是否表达了原题，Lean 检查证明的正确性。记录引理与原文的对应、实际编译和 `#print axioms` 结果，匹配原题时按锁定版本运行 Comparator。

## 旧路径

`input/` 保留读取时的原样，不随路径迁移改写；其中 research-discussion 的 `zoo/lean/` 已撤销，现为 research-task 的 `task/research-swarm/lean/`。记录中的全机锁（`ising.lock`、`analysis.lock`、`proof.lock`）是 2026-12-12 的临时安排，已撤销，编译与核验不再加全机锁。
