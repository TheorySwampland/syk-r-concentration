# Retained old020 star result

2026-10-20。case020 的实际旧 character 为 **320**。五个完整 gate 均通过，原始物理墙在 $\mathbb F_{251}$ 上的秩为 **39372**，保存的 $40440\times1068$ 矩阵 K 是该特化的**完整物理核基**。对原始系数族可推出泛型墙秩至少 39372、原始墙核维数至多 1068；这里不声称泛型秩或泛型核维数等号。本记录仅关闭 star 根与实际 K，mixed pairing 和旧 ledger 的恢复另行接入。

## Proof

原始 $W\oplus U$ 坐标下，$A=\begin{pmatrix}0&B\\-B^{\mathsf T}&D\end{pmatrix}$，其中 $B$ 为 $14752\times25688$，实际 solve 的自由维数为 10936。完整 LU 恒等式与非零主元认证 $\operatorname{rank}B=14752$。随后分别逐项验证本 case 实际 solve 分割 $[P,F]$ 中的 $B_PX=B_F$，以及按该分割还原 $N=[-X;I]$ 后的整个 $S=N^{\mathsf T}DN$。

第四关以保存 factor 验证原始 S 的指定 $9868\times9868$ 有序 minor。实际 solve 的物理 $[P,F]$、原始 S 的有序 row/column selector，以及该 minor factor 自身的局部数学 $P_S,Q_S$ 分别绑定。该局部 factor 只认证指定 minor，得到

$$
\operatorname{rank}A=2\operatorname{rank}B+\operatorname{rank}S\ge2(14752)+9868=39372.
$$

最后一关直接在原始 B/D 坐标中遍历全部 $43{,}189{,}920$ 个 $AK$ 项，得到 $AK=0$；同时检查全部 $1068^2=1{,}140{,}624$ 个指定坐标项，得到 $K[I_K,:]=I_{1068}$，坐标残差也为零。故 K 有 1068 个线性独立列，且

$$
\operatorname{rank}A\le40440-1068=39372.
$$

上下界相等，因而认证该有限域特化的精确墙秩和完整 K。该实际 K 的 SHA256 为 `2c23bb544d6bc942e764c2c0e0b9dc1de8b12df94689ef9315bfef1860703f22`；行序是原始 W 后接原始 U。下游读取 [完整 K report](nonic-retained-singular-star-020-kernel-report.json) 中的 K/B/D、basis、source metadata 与 predecessor 链，不以准备状态作为 PASS。

## Gate

| Gate | Checked entry | Nonzero residual | Wall second | Sampled peak RSS byte |
| --- | ---: | ---: | ---: | ---: |
| Original B factor | 378,949,376 | 0 | 55.438 | 1,695,973,376 |
| Actual pivot solve | 161,327,872 | 0 | 4.856 | 825,655,296 |
| Physical Schur | 119,596,096 | 0 | 25.325 | 1,551,286,272 |
| Saved specified S minor | 97,377,424 | 0 | 10.397 | 986,038,272 |
| Physical A K | 43,189,920 | 0 | 2.866 | 645,922,816 |

五关均满足 300 秒、8 GiB RSS、3 GiB 单数组限制。每次启动前，冻结 wrapper 均要求磁盘可用量大于完整失败流最坏大小再加 16 GiB；内存计划另含 1 GiB workspace reserve。所有残差流为空。

## Record

* [Compact aggregate](nonic-retained-singular-star-020-result.json)
* [Preparation manifest](nonic-retained-singular-star-020-manifest.json)
* [B report](nonic-retained-singular-star-020-b-report.json)
* [X report](nonic-retained-singular-star-020-x-report.json)
* [Physical Schur report](nonic-retained-singular-star-020-schur-report.json)
* [Specified minor report](nonic-retained-singular-star-020-minor-report.json)
* [Complete physical K report](nonic-retained-singular-star-020-kernel-report.json)

本记录汇集已确认通过的 gate 及其 source/launch/native/report 绑定。未重新运行数值、未重新读取或 hash 大型 artifact、未重新分解或重建 K；未修改 ledger。
