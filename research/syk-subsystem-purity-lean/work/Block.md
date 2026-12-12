# 有限覆盖与两组标架

## 依赖及改动

* [TauCeti 的斜算子标准形](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/InnerProductSpace/SkewSymmetric/NormalForm.lean) 支持有限维实内积空间上一族两两对易的斜算子。这里只传入单元素族，不要求 $X$ 与 $L$ 对易。原文件 322 行，Git blob `bf00f62a91326a61e30e786b4a1cef2e569496e2`。
* 该文件涉及 [正交对的延拓](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/InnerProductSpace/Orthonormal/Cons.lean) 71 行，Git blob `5850e251ff01dd1240ba80f24c764c7fa10eeaa3`。另从同版 [Basic](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/InnerProductSpace/SkewSymmetric/Basic.lean) 保留五条初等恒等式和许可头，改动导入，跳过辛基依赖。工具链 4.37.0-rc1，[Apache 2.0](../output/license/TauCeti)。
* 局部压缩的谱定理由锁定 mathlib 的 [InnerProductSpace/Spectrum](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Analysis/InnerProductSpace/Spectrum.lean) 给出。连续有限子覆盖、闭球紧性和 $O(2n)$ 右乘保 Haar 均直接使用同版库。

## 原稿对应

[纯度稿](../input/purity.md) 的 (8)、(17)、(20)–(24) 用到依标架选择的小旋转。固定模式数 $m$，令 $d=2m$。

1. `Block` 取斜矩阵 $L$ 每个非零标准二维块中的第一根向量张成 $K$。则 $L(K)\subseteq K^\perp$ 且 $L(K^\perp)\subseteq K$。在两部分内分别对角化对称算子 $X$ 的压缩。每一组内两种矩阵的非对角元均为零。这里让 $\ker L$ 整体留在 $K^\perp$，因而两组可不等长。两份态乘积用互补子集，只要求每个指标恰好放大一次。
2. `SmallPair` 与 `BlockData` 用 $d^2 2^d$ 作为两个算子的共同范数界。每个系数是密度矩阵在相位乘酉词上的期望实部或零，故绝对值不超过一。用所有 $2^d$ 个子集作上界，再把小矩阵展开为 $d^2$ 个秩一项即可。紧集只含这两个矩阵，维数与 $n$ 无关。
3. 对于预定误差，用 [AdaptiveCover](../output/SYK/AdaptiveCover.lean) 的 `compact_test_list` 每个小矩阵对选出一个开邻域，使选定基的组内非对角元仍小。紧性给出一个有限基列表及各自的分组。列表大小无需随 $n$ 变化。
4. `BlockAction` 把每个小旋转延拓到全空间并在右侧相乘。纯度不变，因此原 Haar 和倾斜概率均不变。有限列表各自的可测好事件拉回后取交。其补集的概率至多为原失败概率乘以列表长度。只有在这个交集上才逐点选择合适的小旋转。
5. `penalty_le_of_blockTest` 按 $|L_{ki}|+|X_{ik}|$ 的顺序读出两项损失。投影项 $X$ 保留。此方法不需要构造可测对角化器，也不要求投影秩局部恒定。

## English argument

Choose one axis per nonzero rotation plane of the skew operator. The span and its orthogonal complement are isotropic for the associated alternating form. Diagonalize the compression of the symmetric operator separately on the two spaces. The entire skew kernel can stay on one side because the two-copy estimate only uses complementary subsets. The matrix data lie in a fixed compact set. A finite subcover supplies finitely many bases, each with a partition, such that one basis makes the within-group losses small for every input. Pull back the fixed-frame good event by these finitely many right translations. They preserve both Haar measure and the purity tilt. A samplewise basis is needed only inside the measurable intersection, so no measurable eigenbasis is chosen.

## 核验范围

04:58 UTC。[分块与紧性](../output/SYK/SmallPair.lean) 及所用 [TauCeti 文件](../output/TauCeti/Analysis/InnerProductSpace/) 已通过，见 [类型与公理](audit/BlockAudit.txt)。实际矩阵对、右平移和损失读出已合并至 GoodTilt。后者按 [最新记录](STATE.md) 另验。
