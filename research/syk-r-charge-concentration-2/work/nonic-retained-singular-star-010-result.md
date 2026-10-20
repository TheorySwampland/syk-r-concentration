# Retained old010 star result

2026-10-20。case010 的实际旧 character 为 **64**。五个完整 gate 均通过，原始物理墙在 $\mathbb F_{251}$ 上的秩为 **38754**，保存的 $39206\times452$ 矩阵 K 是该特化的**完整物理核基**。对原始系数族可推出泛型墙秩至少 38754、原始墙核维数至多 452；这里不声称泛型秩或泛型核维数等号。本记录仅关闭 star 根与实际 K，mixed pairing 和旧 ledger 的恢复另行接入。

## Proof

原始 $W\oplus U$ 坐标下，$A=\begin{pmatrix}0&B\\-B^{\mathsf T}&D\end{pmatrix}$，其中 $B$ 为 $14108\times25098$，实际 solve 的自由维数为 10990。完整 LU 恒等式与非零主元认证 $\operatorname{rank}B=14108$。随后分别逐项验证本 case 实际 solve 分割 $[P,F]$ 中的 $B_PX=B_F$，以及按该分割还原 $N=[-X;I]$ 后的整个 $S=N^{\mathsf T}DN$。

第四关以保存 factor 验证原始 S 的指定 $10538\times10538$ 有序 minor。实际 solve 的物理 $[P,F]$、原始 S 的有序 row/column selector，以及该 minor factor 自身的局部数学 $P_S,Q_S$ 分别绑定；原始 W/U basis 另行绑定。该局部 factor 只认证指定 minor，得到

$$
\operatorname{rank}A=2\operatorname{rank}B+\operatorname{rank}S\ge2(14108)+10538=38754.
$$

最后一关直接在原始 B/D 坐标中遍历全部 $17{,}721{,}112$ 个 $AK$ 项，得到 $AK=0$；同时检查全部 $452^2=204{,}304$ 个指定坐标项，得到 $K[I_K,:]=I_{452}$，坐标残差也为零。故 K 有 452 个线性独立列，且

$$
\operatorname{rank}A\le39206-452=38754.
$$

上下界相等，因而认证该有限域特化的精确墙秩和完整 K。该实际 K 的 SHA256 为 `18d641b6707b6d3da1a25f4f42ed2069e53b26860529445c7d2e749a37876244`；行序是原始 W 后接原始 U，来源为不带编号的 [saved K metadata](nonic-mixed-second-order-kernel.json)。下游读取 [完整 K report](nonic-retained-singular-star-010-kernel-report.json) 中的 K/B/D、basis、source metadata 与 predecessor 链，不以准备状态作为 PASS。

## Gate

| Gate | Checked entry | Nonzero residual | Wall second | Sampled peak RSS byte |
| --- | ---: | ---: | ---: | ---: |
| Original B factor | 354,082,584 | 0 | 49.273 | 1,589,166,080 |
| Actual pivot solve | 155,046,920 | 0 | 5.053 | 793,903,104 |
| Physical Schur | 120,780,100 | 0 | 25.637 | 1,518,223,360 |
| Saved specified S minor | 111,049,444 | 0 | 12.897 | 1,055,768,576 |
| Physical A K | 17,721,112 | 0 | 1.548 | 288,391,168 |

五关均满足 300 秒、8 GiB RSS、3 GiB 单数组限制。每次启动前，冻结 wrapper 均要求磁盘可用量大于完整失败流最坏大小再加 16 GiB；内存计划另含 1 GiB workspace reserve。所有残差流为空。

## Record

* [Compact aggregate](nonic-retained-singular-star-010-result.json)
* [Preparation manifest](nonic-retained-singular-star-010-manifest.json)
* [B report](nonic-retained-singular-star-010-b-report.json)
* [X report](nonic-retained-singular-star-010-x-report.json)
* [Physical Schur report](nonic-retained-singular-star-010-schur-report.json)
* [Specified minor report](nonic-retained-singular-star-010-minor-report.json)
* [Complete physical K report](nonic-retained-singular-star-010-kernel-report.json)

本记录汇集已确认通过的 gate 及其 source/launch/native/report 绑定。未重新运行数值、未重新读取或 hash 大型 artifact、未重新分解或重建 K；未修改 ledger。
