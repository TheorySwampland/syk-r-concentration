# Clifford 基础

## 来源与取舍

* [Atlas 模型](../input/atlas/SYK.lean) 及 [原题](../input/problem.md) 固定计算基、首位自旋、前缀 Z、局域 X 或 Y、升序四元组与整体负号。正式项目导入 [原样模型](../output/ResearchAtlas/Foundation/SYK.lean)。
* Google DeepMind [JordanWignerExt](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/QuantumInformation/JordanWignerExt.lean#L95-L111) 使用 QubitSpace 上的线性算子，A 和 B 各有额外的 $(-1)^j$。[OrderedBasis](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/CliffordAlgebra/OrderedBasis.lean) 面向抽象 Clifford 代数，其基定理未直接给出 Atlas 矩阵的迹配对。该版 PaperLib 使用 Lean 4.36.0、Mathlib `fc4f59e5`、Apache-2.0。
* Qatlib [FermionDefs](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Concepts/FermionAlgebra/CarJordanWigner/FermionDefs.lean#L96-L104) 取奇生成元 $i(a-a^\dagger)$，在零占据输入上贡献 $-i$，与本题的 $+i$ 差一个负号。[Fermion.g1](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Concepts/FermionAlgebra/CarJordanWigner/Fermion.lean#L674-L705) 给出产生湮灭算符的 CAR。[版本](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/lake-manifest.json) 为 Lean 4.35.0、Mathlib `56a00585`、Physlib `af04d60b`，[许可](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/LICENSE) 为 Apache-2.0。
* OpenAI [OInfinity.JordanWigner](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Analysis/OInfinity/JordanWigner.lean) 在给定 CAR 的前提下建立幂零算符族及其交换关系。TauCeti [QuadraticMajoranaHamiltonians](https://github.com/TauCetiProject/TauCetiRoadmap/blob/d39b78783de613a268e86664f3dced99a9d608a6/TauCetiRoadmap/QuadraticMajoranaHamiltonians/README.md) 的声明名在路线图中仅为提案。
* 因前缀子系统还需要逐矩阵元作用、占据位翻转和正宇称的显式形式，本模块将翻转符号直接用作 CAR 的共同证明。直接复用锁定 Mathlib 的矩阵、有限乘积、排序与迹的引理。上述参考项目仅作定义与前提对照，未将其源码或定理作为依赖。

## 原稿映射

* [Majorana](../output/SYK/Majorana.lean) 的 `jwPhase_toggle` 给出零基编号下翻转 $j$ 改变第 $a$ 个振幅符号的充要阈值 $2j<a$。`majorana_hermitian`、`majorana_mul_self`、`majorana_anticommute`、`parity_majorana` 和 `majorana_pair` 提供 [选态稿](../input/original/selected-subsystem-eth.md) 式 (1)–(2) 与 [角度稿](../input/angular.md) 真空段共享的模型基础。
* [Word](../output/SYK/Word.lean) 的 `trace_wordOf_orthogonal` 只要求有限维 Hermitian 对合两两反对易，生成元数为偶数，支撑集按固定线性序排列。生成元逐个共轭所得的符号区分各支撑。迹内积对角元为矩阵维数，未归一化。这是 [纯度稿](../input/purity.md) 式 (2) 前的 Clifford 展开的正交部分。
* `quartic_pair` 给出原始四次乘积为 $-Z_i Z_j$，与 Hamiltonian 的整体负号相消。`exists_pair_separating` 给出 [有限维原稿](../input/original/finite-n-foundation.md) “A commuting subspace” 的正宇称符号分离，前提是自旋数为奇数。它只提供单谱见证所需的分离点。判别式及高斯零集仍需另外证明。

## 正宇称迹

[QuarticTrace](../output/SYK/QuarticTrace.lean) 沿用 [EvenSpace](../output/SYK/EvenSpace.lean) 的正宇称指标。设 $N=2n$，$M=\binom N4$，$D=2^{n-1}$，$A_a$ 为带整体负号、尚未乘 $M^{-1/2}$ 的四次单项式。对 $N>8$，两个四元组最多占用八个方向，任取一个未占用方向。其生成元与两个四次词对易，与宇称反对易，故插入一次宇称后的迹为零。结合全空间正交性得

$$
\operatorname{Tr}_+(A_a A_b) = D\,\mathbf 1_{a=b},
\qquad
\frac{\operatorname{Re}\operatorname{Tr}_+(H^2)}{D}
 = \frac1M\sum_a J_a^2 .
$$

对应 [纯度稿全谱段](../input/purity.md) 的首个迹矩恒等式。Lean 接口为 `card_quartet`、`positiveBlock_mul`、`trace_positive_block`、`evenQuartic_orthogonal` 及 `evenHamiltonian_second`。这里的有序乘积和任意态大偏差中的局域乘积共享同一套零基 Majorana 编号。

## 高斯递推复用

[移植文件](../output/TauCeti/Probability/Distributions/Gaussian/MomentRecursion.lean) 从 [TauCeti](https://github.com/TauCetiProject/TauCeti/tree/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c) 的 13 个文件摘取 Gaussian 产品递推所需声明，保留作者、[Apache-2.0 许可](../output/license/TauCeti)、路径和行范围。上游 [工具链](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/lean-toolchain) 同为 Lean 4.37.0-rc1，[清单](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/lake-manifest.json) 使用 Mathlib `9a422c5b`。本单元在 Atlas 的 `31ce06ea` 上重放。完整模块的间接依赖同时涉及绝对矩、独立分解与一般协方差，本处只需要独立标准高斯坐标。采纳 [乘积递推](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Probability/Distributions/Gaussian/MomentRecursion.lean#L100-L187)，省去一般完全匹配类型与坐标协方差的转换。[抽取程序](../draft/MajoranaFetch.py) 和 [原件 SHA-256](../draft/MajoranaSource.sha256) 记录取材，正式项目已包含完整编译输入，无需联网重新抽取。

## 过渡到空带估计

下列部分在 2026-12-12 04:01 UTC 仍待总端核验。此处记录手稿到源码的对应，避免把源码存在当作证明完成。

* [QuarticCrossing](../draft/Pending/SYK/QuarticCrossing.lean) 定义 `crossingSign`。任意两项对易或反对易，不相交时一定对易。固定第一项后，与之相交的四元组数至多 $4\binom{N-1}{3}$。因 $N\binom{N-1}{3}=4\binom N4$，相交比例至多 $16/N$，故平均符号至少 $1-32/N$。
* [QuarticWick](../draft/Pending/SYK/QuarticWick.lean) 用 `integral_eval_mul_prod_pi_gaussianReal` 保留重复指标的三类四阶配对。一般坐标乘积的期望由递推可知非负。逐项取酉矩阵有序乘积的迹实部上界，得到任意非交换酉矩阵高斯和的非负整数次迹矩上界，见 `Wick.trace_pow_integral_le`。六阶右侧在标量和上施用 `integral_clm_mul_prod_pi_gaussianReal` 三次得到 $15M^3$，再除以 $M^3$。
* [QuarticMoment](../draft/Pending/SYK/QuarticMoment.lean) 中 `evenMoment_four_formula` 对应两个平面配对与一个交叉配对。`evenMoment_four_bounds` 的目标为 $3-32/N\le \mathbb E\tau H^4\le 3$。`evenMoment_four_lower` 取 $N\ge 64$，供空带论证使用 $5/2$ 的固定门槛。`evenMoment_six_upper` 的目标是 $\mathbb E\tau H^6\le15$。`evenMoment_integrable` 明示这些迹矩的可积性。
* [符号与极限补充稿](../draft/MajoranaOverlap.lean) 继续把矩阵定义的交换符号写为 $(-1)^{|I\cap K|}$，提出与手稿逐字对应的交叉项公式及期望趋于 3 的声明。此文件单独存放，未编译。
* [QuarticAudit](../draft/Pending/SYK/QuarticAudit.lean) 是这三份增量的类型与公理检查入口。四次矩方差和从矩到空带概率的桥梁由独立的 EmptyBand 文件完成。

## 核验记录

2026-12-12 03:44 至 03:52 UTC 分批构建。Majorana、Word、QuarticTrace 共 780 行自写 Lean 源码，另有 525 行移植与 52 行 [MajoranaAudit](../output/SYK/MajoranaAudit.lean)。审计中的 20 条声明均仅依赖 `propext`、`Classical.choice`、`Quot.sound`，包含两个直接复用的高斯递推。核对 [完整类型和公理输出](../draft/MajoranaAudit.log)。这些声明的构建行来自组合批次，整个批次另有未通过的模块。QuarticCrossing 此前仅有私有乘积符号引理留下化简目标，已改写，尚未重核。根据降优先指令不另行排队。上述证明未声称整题成立，未对 Atlas 的整题声明执行 Comparator。

## English note

The spin chain uses the original Atlas matrices. The full-space trace pairing of ascending Clifford words is diagonal, with diagonal entry $2^n$. On the positive sector, a spare generator makes the parity-weighted trace of any two quartic words vanish for $2n>8$. The restricted matrices therefore retain orthogonality with diagonal entry $2^{n-1}$. The finite second-moment identity keeps the exact binomial normalization. These statements hold before the random couplings are drawn. The higher-moment files are separate and pending verification.
