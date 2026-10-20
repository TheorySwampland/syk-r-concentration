# Retained literal88 star result

2026-10-20。五个完整 gate 均通过。literal88 的原始物理墙在 $\mathbb F_{251}$ 上的秩为 **40124**，保存的 $41524\times1400$ 矩阵 K 是该特化的**完整物理核基**。对原始系数族可推出泛型墙秩至少 40124、原始墙核维数至多 1400；这里不声称泛型秩或泛型核维数等号。本记录仅关闭 star 根与实际 K，mixed pairing 和旧 ledger 的恢复另行接入。

## Proof

原始 $W\oplus U$ 坐标下，$A=\begin{pmatrix}0&B\\-B^{\mathsf T}&D\end{pmatrix}$，其中 $B$ 为 $15316\times26208$。完整 LU 恒等式与非零主元认证 $\operatorname{rank}B=15316$。随后分别逐项验证本 case 实际 solve 分割 $[P,F]$ 中的 $B_PX=B_F$，以及按该分割还原 $N=[-X;I]$ 后的整个 $S=N^{\mathsf T}DN$。

第四关以保存 factor 验证原始 S 的指定 $9492\times9492$ 有序 minor。实际 solve 的物理 $[P,F]$、原始 S 的有序 row/column selector，以及该 minor factor 自身的局部数学 $P_S,Q_S$ 分别绑定。该局部 factor 只认证指定 minor，得到

$$
\operatorname{rank}A=2\operatorname{rank}B+\operatorname{rank}S\ge2(15316)+9492=40124.
$$

最后一关直接在原始 B/D 坐标中遍历全部 $58{,}133{,}600$ 个 $AK$ 项，得到 $AK=0$；同时检查全部 $1400^2=1{,}960{,}000$ 个指定坐标项，得到 $K[I_K,:]=I_{1400}$，坐标残差也为零。故 K 有 1400 个线性独立列，且

$$
\operatorname{rank}A\le41524-1400=40124.
$$

上下界相等，因而认证该有限域特化的精确墙秩和完整 K。该实际 K 的 SHA256 为 `9fe89bb53528b73a16658bcae1c65a3e9d5e00023e020d4ff50e202e77473131`；行序是原始 W 后接原始 U。下游读取 [完整 K report](nonic-retained-singular-star-88-kernel-report.json) 中的 K/B/D、basis、source metadata 与 predecessor 链，不以准备状态作为 PASS。

## Gate

| Gate | Checked entry | Nonzero residual | Wall second | Sampled peak RSS byte |
| --- | ---: | ---: | ---: | ---: |
| Original B factor | 401,401,728 | 0 | 65.284 | 1,790,099,456 |
| Actual pivot solve | 166,821,872 | 0 | 5.290 | 852,574,208 |
| Physical Schur | 118,635,664 | 0 | 27.669 | 1,580,072,960 |
| Saved specified S minor | 90,098,064 | 0 | 9.853 | 952,254,464 |
| Physical A K | 58,133,600 | 0 | 3.577 | 853,655,552 |

五关均满足 300 秒、8 GiB RSS、3 GiB 单数组限制。每次启动前，冻结 wrapper 均要求磁盘可用量大于完整失败流最坏大小再加 16 GiB；内存计划另含 1 GiB workspace reserve。所有残差流为空。

## Record

* [Compact aggregate](nonic-retained-singular-star-88-result.json)
* [Preparation manifest](nonic-retained-singular-star-88-manifest.json)
* [B report](nonic-retained-singular-star-88-b-report.json)
* [X report](nonic-retained-singular-star-88-x-report.json)
* [Physical Schur report](nonic-retained-singular-star-88-schur-report.json)
* [Specified minor report](nonic-retained-singular-star-88-minor-report.json)
* [Complete physical K report](nonic-retained-singular-star-88-kernel-report.json)

本记录汇集已确认通过的 gate 及其 source/launch/native/report 绑定。未重新运行数值、未重新读取或 hash 大型 artifact、未重新分解或重建 K；未修改 ledger。
