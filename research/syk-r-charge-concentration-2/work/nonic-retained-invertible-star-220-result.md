# Retained old220 star result

2026-10-20。old220 的实际旧 character 为 329。四个完整 gate 均通过，原始物理墙在 $\mathbb F_{251}$ 上的秩为 **44564**，核维数为 **0**；对应整数系数特化给出同阶非零行列式，故该物理墙的泛型秩也为 44564。这里只恢复 star 根节点，不释放 mixed orbit 或修改旧 ledger。

## Proof

在原始 $W\oplus U$ 坐标中，墙为 $A=\begin{pmatrix}0&B\\-B^{\mathsf T}&D\end{pmatrix}$，其中 $B$ 为 $15808\times28756$。完整 LU 恒等式及非零主元认证 $\operatorname{rank}B=15808$。使用本 case 实际 solve 的有序列分割 $[P,F]$，第二关逐项验证 $B_PX=B_F$；把 $[-X;I]$ 按该分割还原到原始 $U$ 坐标，得到 $N$。第三关验证整个保存矩阵 $S=N^{\mathsf T}DN$。

第四关使用保存于 [1346 coupling](nonic-mixed-second-order-1346-coupling.json) 的完整 $12948\times12948$ S factor，以其自身数学行列置换验证全部 LU 恒等式和非零主元，得到 $\operatorname{rank}S=12948$。该局部 factor 置换与实际 solve 的物理列分割分别绑定。于是

$$
\operatorname{rank}A=2\operatorname{rank}B+\operatorname{rank}S=2(15808)+12948=44564.
$$

[完整 aggregate](nonic-retained-invertible-star-220-result.json) 绑定原始系数、原始 W/U basis、B/D sparse stream、X、S、两份保存 factor，以及各关 source、launch、native result、report 与空残差流。每一后继关均要求所有前关的完整 PASS 及哈希链；所有比较均遍历完整对象。

## Gate

| Gate | Checked entry | Nonzero residual | Wall second | Sampled peak RSS byte |
| --- | ---: | ---: | ---: | ---: |
| Original B factor | 454,574,848 | 0 | 84.403 | 2,008,662,016 |
| Actual pivot solve | 204,681,984 | 0 | 8.063 | 1,009,713,152 |
| Physical Schur | 167,650,704 | 0 | 41.177 | 1,949,237,248 |
| Saved full S factor | 167,650,704 | 0 | 24.867 | 1,490,960,384 |

各关均满足 300 秒、8 GiB RSS、3 GiB 单数组限制。16 GiB campaign 磁盘余量要求在 Schur 运行期间明确；[Schur 记录](nonic-retained-invertible-star-220-schur-campaign-disk-observation.json) 准确标为运行中观察，[factor 记录](nonic-retained-invertible-star-220-factor-campaign-disk-guard.json) 为启动前 guard，不追认更早的启动前检查。

## Record

* [Preparation manifest](nonic-retained-invertible-star-220-manifest.json)
* [B report](nonic-retained-invertible-star-220-b-report.json)
* [X report](nonic-retained-invertible-star-220-x-report.json)
* [Physical Schur report](nonic-retained-invertible-star-220-schur-report.json)
* [Final factor report](nonic-retained-invertible-star-220-factor-report.json)

本记录仅汇集已完成的四关结果；未重新运行数值、未重新读取或 hash 大型 artifact、未重新分解。旧 coupling 的其余结论未因此自动认证。
