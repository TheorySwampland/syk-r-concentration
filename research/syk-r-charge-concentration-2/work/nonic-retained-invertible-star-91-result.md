# Retained literal91 star result

2026-10-20。literal character 91 的四个完整 gate 均通过，原始物理墙在 $\mathbb F_{251}$ 上的秩为 **43586**，核维数为 **0**；对应整数系数特化给出同阶非零行列式，故该物理墙的泛型秩也为 43586。这里只恢复 star 根节点，不释放 mixed orbit 或修改旧 ledger。

## Proof

在原始 $W\oplus U$ 坐标中，墙为 $A=\begin{pmatrix}0&B\\-B^{\mathsf T}&D\end{pmatrix}$，其中 $B$ 为 $16078\times27508$，star coordinate 为 21。第一关的完整 LU 恒等式和非零主元认证 $\operatorname{rank}B=16078$。使用本 case 实际 solve 的有序物理列分割 $[P,F]$，第二关逐项验证 $B_PX=B_F$；把 $[-X;I]$ 按该分割还原到原始 $U$ 坐标，得到 $N$。第三关验证完整保存矩阵 $S=N^{\mathsf T}DN$。

第四关使用保存于 [111 coupling](nonic-mixed-second-order-111-coupling.json) 的完整 $11430\times11430$ S factor，以其自身局部数学行列置换 $P_S,Q_S$ 验证全部 LU 恒等式和非零主元，得到 $\operatorname{rank}S=11430$。局部 S-factor 置换与实际 solve 的物理列分割分别绑定；物理 $[P,F]$ 来自实际 solve 的 `kernel_column_order`。于是

$$
\operatorname{rank}A=2\operatorname{rank}B+\operatorname{rank}S=2(16078)+11430=43586.
$$

[完整 aggregate](nonic-retained-invertible-star-91-result.json) 绑定原始系数、原始 W/U basis、B/D sparse stream、X、S、两份保存 factor，以及各关 source、launch、native result、report 与空残差流。每一后继关均要求所有前关的完整 PASS 及哈希链；所有比较均遍历完整对象。

## Gate

| Gate | Checked entry | Nonzero residual | Wall second | Sampled peak RSS byte |
| --- | ---: | ---: | ---: | ---: |
| Original B factor | 442,273,624 | 0 | 75.615 | 1,960,820,736 |
| Actual pivot solve | 183,771,540 | 0 | 6.220 | 926,482,432 |
| Physical Schur | 130,644,900 | 0 | 34.119 | 1,715,666,944 |
| Saved full S factor | 130,644,900 | 0 | 16.949 | 1,180,991,488 |

各关均满足 300 秒、8 GiB RSS、3 GiB 单数组限制。四关均有独立的 campaign 启动前磁盘 guard，要求可用磁盘大于该关最大完整失败流加 16 GiB；这些记录作为外部 guard 绑定，冻结 wrapper 保持原样。

## Record

* [Preparation manifest](nonic-retained-invertible-star-91-manifest.json)
* [B report](nonic-retained-invertible-star-91-b-report.json)；[B disk guard](nonic-retained-invertible-star-91-b-campaign-disk-guard.json)
* [X report](nonic-retained-invertible-star-91-x-report.json)；[X disk guard](nonic-retained-invertible-star-91-x-campaign-disk-guard.json)
* [Physical Schur report](nonic-retained-invertible-star-91-schur-report.json)；[Schur disk guard](nonic-retained-invertible-star-91-schur-campaign-disk-guard.json)
* [Final factor report](nonic-retained-invertible-star-91-factor-report.json)；[factor disk guard](nonic-retained-invertible-star-91-factor-campaign-disk-guard.json)

本记录仅汇集 parent 已确认通过的四关结果；未重新运行数值、未重新读取或 hash 大型 artifact、未重新分解。旧 coupling 的其余结论未因此自动认证。
