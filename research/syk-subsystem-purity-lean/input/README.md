# 输入与版本

| 材料 | 来源及用途 |
| --- | --- |
| [题面](problem.md) | research-atlas-cache 的 0063，取自 `72365f2cf9c6253471fa8b079e236e2eae4af1eb`。保留全部量词。 |
| [角度稿](angular.md) 与 [纯度稿](purity.md) | 同提交的 [20261211-exceptional-eigenstate](https://github.com/ACACIA0047/research-atlas-cache/tree/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate)。证明蓝图，不能作为 Lean 公理。 |
| [后续变动](4aa1bf5.patch) | `4aa1bf58042368b64340adeabb1ae8e98bc13b53` 仅追加最大本征值一节。 |
| [旧题面](original/63-syk-strong-subsystem-eth.md)、[选态](original/selected-subsystem-eth.md)、[报告](original/report.md) | 本仓 `411fd04ba45ef1d7f078fe6322e1879fbd144ae1` 的 syk-strong-subsystem-eth。选态式 (2) 的断行应读为非空偶子集。 |
| [有限维基础](original/finite-n-foundation.md) | 本仓 `2a42bc063500161827d075c5dac8dc182c114a87`，只用于正宇称单谱等共用论证。 |
| [定义](atlas/Definition.lean)、[模型](atlas/SYK.lean)、[声明文本](atlas/Challenge.lean.txt) | [Atlas Comparator](https://github.com/ACACIA0047/research-atlas-comparator/tree/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/lean) 的原件。正式项目中仅复制模型与定义。保留 [工具链](atlas/lean-toolchain)、[Lake 配置](atlas/lakefile.toml) 和 [清单](atlas/lake-manifest.json)。 |
| [纸面复核](review/syk-update.md) | research-discussion/zoo/lean/review 下 2026-12-12 11:19 版，供路线及常数对照。 |

[SHA-256](SHA256SUMS) 覆盖上述输入原件。原件内相对链接保留各自上游仓的目录语义。工作材料仅在 Owner 私有仓中使用，未见覆盖全部私有输入的公开再分发许可。
