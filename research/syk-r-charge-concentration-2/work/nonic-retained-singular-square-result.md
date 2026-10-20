# Singular square result

2026-10-20。主线唯一数值 operator 已完成并接受111（literal1089）、literal1345 和 literal1346 的三个 singular-square root。本文按新 bounded report 记录闭合结果；没有重跑数值、重新 hash raw data、复查旧证明或修改历史 ledger。各 `complete.json` 已是机器可读的根节点聚合，不再另建重复 JSON。

| Case | Literal | B rank | Physical wall rank | Complete K / nullity | State |
| --- | ---: | ---: | ---: | ---: | --- |
| 111 | 1089 | 18088 | 36176 | 312 | [Complete PASS](nonic-retained-singular-square-111-complete.json) |
| 1345 | 1345 | 18368 | 36736 | 1128 | [Complete PASS](nonic-retained-singular-square-1345-complete.json) |
| 1346 | 1346 | 18368 | 36736 | 1128 | [Complete PASS](nonic-retained-singular-square-1346-complete.json) |

## Literal 1089

[Sparse export](nonic-retained-singular-square-111-export-report.json) 验证原 B 的1633430条记录及 hash，保留有序 selector 指定的1616860条 sparse 记录。[Factor report](nonic-retained-singular-square-111-factor-report.json) 以保存 factor 的局部数学排列检查18088阶 minor 的全部327175744个条目，residual 为零；没有新增 PLUQ。

[Physical K report](nonic-retained-singular-square-111-kernel-report.json) 检查保存36488×312 K 的全部11384256个物理 \(AK\) 条目和规定 \(I_{312}\) 坐标子矩阵，两个 residual 均为零，输入 hash 全部通过。[Complete record](nonic-retained-singular-square-111-complete.json) 因此给出 B rank18088、wall rank36176、nullity312及该 K 的完整性。K 是 `tmp/nonic-mixed-second-order-111-kernel.f32`，SHA256 `002fac1f9bd5243d0a3308d71132187476ed9dc764e1643fc4d5348996f91e64`；completion SHA256 为 `5c1a0ebf2e0e13d6e0301aa426466815e8668968200f1b1300600a367284f036`，绑定 preparation manifest `f0cce8f0233c99a2e036b8d962077a57330b586cebadb0c0cf2c30d0070e468f`。Completion 没有再次读取 raw K。

| Stage | Parent wall time, seconds | Reported peak RSS, bytes |
| --- | ---: | ---: |
| Sparse export | 0.448353 | 41271296 |
| Retained minor identity | 67.809976 | 1521401856 |
| Physical K | 0.880024 | 182337536 |

该共享 root 服务88+111的 `01,b1` 和111→91的 `1O,b1`；两个 consumer 复用同一个实际 K，不追加 raw-K 检查。本 root 记录本身不认证后续 pairing、inverse action、H2 或 orbit。

## Literal 1345

[Sparse export](nonic-retained-singular-square-1345-export-report.json) 验证原 B 的全部1681600条记录及 hash，使用保存的有序原始 row/column selector，生成18368阶 minor 的1613492条 sparse 记录。[Factor report](nonic-retained-singular-square-1345-factor-report.json) 使用该 minor 和保存 factor 的局部数学排列，逐项检查337383424个条目；residual 为零。没有新增 PLUQ。

[Physical K report](nonic-retained-singular-square-1345-kernel-report.json) 对原始18932² B、显式空 D 和保存的37864×1128 K 检查全部42710592个物理 \(AK\) 条目，并验证规定坐标子矩阵为 \(I_{1128}\)；两个 residual 均为零，输入 hash 全部通过。K 的实际字节仍为 `tmp/nonic-mixed-two-kernel-344-d-kernel.f32`，SHA256 `f4a9d6090db18938d6b069646df3ce3ba57dc4162f98f5c5f470b4b88d13b868`。该 literal 的原始 basis 与1346分开绑定。

[Complete record](nonic-retained-singular-square-1345-complete.json) 合并相同物理矩阵的 rank lower bound 和1128个独立核向量，给出 B rank18368、wall rank36736、nullity1128及保存 K 的完整性。该记录 SHA256 为 `282b406870f1bfeb36932b5875de529e2238c919c0b5c15727ae7eb98b67c78a`；绑定 preparation manifest SHA256 `9724220196e47257307634fd03f07b89ed8416cda692432765a40d65148ac410`。Completion 没有再次读取 raw K。

| Stage | Parent wall time, seconds | Reported peak RSS, bytes |
| --- | ---: | ---: |
| Sparse export | 0.456714 | 44089344 |
| Retained minor identity | 69.841871 | 1564000256 |
| Physical K | 3.152699 | 621494272 |

该 root 可由344+1345的 two-kernel consumer 复用，服务 `01,b2`；本记录本身不认证后续 U/T/LA/Z/H2，也不释放 orbit。完整接口、原 selector 与局部排列的区别及资源约束见 [source contract note](nonic-retained-singular-square-check.md)。

## Literal 1346

[Factor report](nonic-retained-singular-square-1346-factor-report.json) 直接使用18932²原 B、完整保存 factor 和完整数学排列，逐项检查358420624个条目，residual 为零，认证 B rank18368。该路线没有导出 minor 或执行新 PLUQ。

[Physical K report](nonic-retained-singular-square-1346-kernel-report.json) 对保存37864×1128 K 检查全部42710592个物理 \(AK\) 条目和规定 \(I_{1128}\) 坐标子矩阵，两个 residual 均为零，输入 hash 全部通过。[Complete record](nonic-retained-singular-square-1346-complete.json) 给出 wall rank36736、nullity1128及该 K 的完整性。K 是 `tmp/nonic-mixed-second-order-1346-kernel.f32`，SHA256 `e8ddfcee1bc7409ea5f860fdf4ba9584bec7ed0429ff26a8d0573bd92bed62a3`，与1345的实际 K 不同；completion SHA256 为 `029e82d03405e0db968afbcf9a668421910d93977686c24ed6cf942dab53dc38`，绑定 preparation manifest `0fe199b39e2f5975bb927c14b673ee9331e6f15c8ef4b1a5035bcf08a0d1abb1`。Completion 没有再次读取 raw K。

| Stage | Parent wall time, seconds | Reported peak RSS, bytes |
| --- | ---: | ---: |
| Retained full B identity | 72.216637 | 1649328128 |
| Physical K | 2.580363 | 621477888 |

该 root 服务1346→220的 `1O,b2`，供 inverse-action consumer 复用。三个 root 的本批闭合均没有重算 rank profile、重分解 factor、重复 raw-K gate 或释放后续 orbit；其输出可直接由各自的依赖链消费。
