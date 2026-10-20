# Retained literal344 star result

2026-10-20。五个完整 gate 均通过。literal344 的原始物理墙在 $\mathbb F_{251}$ 上的秩为 **40784**，保存的 $42608\times1824$ 矩阵 K 是该特化的**完整物理核基**。对原始系数族可推出泛型墙秩至少 40784、核维数至多 1824；不把有限域特化的核维数等号提升为泛型等号。本记录仅关闭 star 根与实际 K，mixed pairing 和旧 ledger 的恢复另行接入。

## Proof

原始 $W\oplus U$ 坐标下，$A=\begin{pmatrix}0&B\\-B^{\mathsf T}&D\end{pmatrix}$，其中 $B$ 为 $15880\times26728$。完整 LU 恒等式与非零主元认证 $\operatorname{rank}B=15880$。随后分别逐项验证本 case 实际 solve 分割 $[P,F]$ 中的 $B_PX=B_F$，以及按该分割还原 $N=[-X;I]$ 后的整个 $S=N^{\mathsf T}DN$。

第四关以保存 factor 验证原始 S 的指定 $9024\times9024$ 有序 minor。原始 S 的 selector 与该 minor factor 自身的数学 P/Q 分别绑定，没有把局部 factor 当作完整 S factor。因此

$$
\operatorname{rank}A=2\operatorname{rank}B+\operatorname{rank}S\ge2(15880)+9024=40784.
$$

最后一关直接在原始 B/D 坐标中遍历全部 $AK$ 项，得到 $AK=0$；同时检查全部 $1824^2=3326976$ 个指定坐标项，得到 $K[Q,:]=I_{1824}$，坐标残差也为零。故 K 有 1824 个线性独立列，且

$$
\operatorname{rank}A\le42608-1824=40784.
$$

上下界相等，因而认证该有限域特化的精确墙秩和完整 K。该实际 K 的 SHA256 为 `36258d8171817ee0961497164689386ed81d4844e568ecbf84b12e5477144b46`；行序是原始 W 后接原始 U。下游读取 [完整 K report](nonic-retained-singular-star-344-kernel-report.json) 中的 K/B/D、basis、source metadata 与 predecessor 链，不以准备状态作为 PASS。

## Gate

| Gate | Checked entry | Nonzero residual | Wall second | Sampled peak RSS byte |
| --- | ---: | ---: | ---: | ---: |
| Original B factor | 424,440,640 | 0 | 68.841 | 1,888,518,144 |
| Actual pivot solve | 172,266,240 | 0 | 5.530 | 880,263,168 |
| Physical Schur | 117,679,104 | 0 | 27.781 | 1,608,155,136 |
| Saved specified S minor | 81,432,576 | 0 | 8.836 | 906,608,640 |
| Physical A K | 77,716,992 | 0 | 4.953 | 1,127,956,480 |

五关均满足 300 秒、8 GiB RSS、3 GiB 单数组限制。每次启动前，冻结 wrapper 均要求磁盘可用量大于完整失败流最坏大小再加 16 GiB；内存计划另含 1 GiB workspace reserve。所有残差流为空。

## Record

* [Compact aggregate](nonic-retained-singular-star-344-result.json)
* [Preparation manifest](nonic-retained-singular-star-344-manifest.json)
* [B report](nonic-retained-singular-star-344-b-report.json)
* [X report](nonic-retained-singular-star-344-x-report.json)
* [Physical Schur report](nonic-retained-singular-star-344-schur-report.json)
* [Specified minor report](nonic-retained-singular-star-344-minor-report.json)
* [Complete physical K report](nonic-retained-singular-star-344-kernel-report.json)

本记录汇集已完成的 gate 及其 source/launch/native/report 绑定。未重新运行数值、未重新读取或 hash 大型 artifact、未重新分解或重建 K；未修改 ledger。
