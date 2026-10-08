# 输入说明

## 题面

[conjectures.baseline.tex](conjectures.baseline.tex) 原样取自[上游固定题档](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/input/conjectures.baseline.tex)，研究目标为其中的 `conj:RC`。该文件自含定义、量词与参考文献；同文中的 E3 不属于本任务目标。

* Source branch: `codex/rc-universal-goal-20260929`
* Source commit: `5a646ba5413b1417475c5390c95d6214da2c4bbd`
* SHA-256: `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`
* 上游材料：[固定提交中的研究单元](https://github.com/chimingchang/syk-r-concentration/tree/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929)；[来源记录](upstream.json)。访问需要该私人仓库的权限。

## 已有研究

以下材料直接引用上游固定提交。2026-10-08 清理前，原本地快照的全部 1,720 个 Git blob 均与上游核对一致；重复快照及其中的计算产物已移除。题档确定研究目标，其余材料提供已有论证及线索，具体结论保留原件中的前提与审阅范围。旧 `AGENTS.source.md` 对应上游的 `AGENTS.md`，属于历史材料，不是当前执行指令。

| 材料 | 用途 |
| --- | --- |
| [RESULTS](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md) | 上游报告接受的部分结果、范围及证明定位。开头给出最新汇总，后面的历史条目保留各自范围。 |
| [暂停检查点](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/pause-checkpoint-20261005-after-results228.md) | RESULTS228 的接受边界，以及未审候选和中断线索。 |
| [历史材料索引](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/historical-materials-preservation-index-20261005.md) | 后来保存的历史来源、审阅、替代版本与待分类材料。 |
| [基线主稿](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/input/main.baseline.tex) | 启动时的研究背景、化简与引用来源；当前成果范围以 RESULTS 和暂停检查点为准。 |

上游报告已接受 q3 的所有 N；q5 的 5–37 及 39、41、43、45、47、49、51；q7 的 7–23 及 25；一般奇数 q 的 q ≤ N ≤ 3q。完整 universal RC 仍未解决，q5 的首个缺口为 N38，q7 的首个缺口为 N24。

q9 top3 两份完整候选尚未完成独立审阅；star3 与 q5 N38 的部分推导仅有消息线索。历史文件的后续保存未扩大 RESULTS228 的接受范围。特殊 nongeneric 形式或零指标扇区的缺陷须与完整 RC 的 generic 非零指标量词区分。

上述未解情形和候选是已有研究的定位，不是本任务的默认待办。旧会话的机器路径、运行设置和操作限制属于其历史记录。

## 本地保留

除固定题档外，`upstream/work/` 只保留以下两份原样文件，共 26,914 字节。冻结的 q5 执行脚本会按原 SHA-256 读取它们；该脚本的执行计划也保留原来的本地链接，其余说明优先引用上游。

* [GCW25 证明](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md)：本地 `upstream/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md`。
* [GCW25 复核](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25-fresh-review.md)：本地 `upstream/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25-fresh-review.md`。

引用迁移只替换历史证明和复核文档的链接目标，未修改论证。旧审阅中的文件 SHA-256 对应迁移前版本；[引用变更记录](../work/evidence-cleanup-20261008/citation-migration.json) 保存前后摘要和替换关系。代码中按字面 SHA-256 绑定的 23 份 Markdown 全部保持原样。[清理报告](../work/evidence-cleanup-20261008/report.json) 记录删除范围；本轮新增数值产物的[历史摘要](../work/evidence-cleanup-20261008/artifact-summary.json) 不能替代已删除的重放数据。
