# 正宇称谱与有序选态

## 数学对应

本节服务于 [选态稿](../input/original/selected-subsystem-eth.md) 式 (4)–(6)、[角度稿](../input/angular.md) 式 (18) 下的谱论步骤，以及 [纯度稿](../input/purity.md) 式 (25) 的全谱并集。映射表列出源码位置。构建范围见末节。

| 论证 | Lean 模块和声明 | 范围 |
| --- | --- | --- |
| 正宇称子空间 | [EvenSpace](../output/SYK/EvenSpace.lean) 中的 `EvenSpin`、`evenHamiltonian`、`card_evenSpin` | 直接使用 Atlas 的 `zSign` 乘积等于 1 的二进制串，保留原 Hamiltonian 的主子矩阵。首位由尾串确定，$n>0$ 时维数为 $2^{n-1}$。 |
| 简单谱的零测例外集 | [Spectrum](../output/SYK/Spectrum.lean) 中的 `ae_simple_pencil`、`ae_simple_gaussianPencil` | 参数为独立实坐标，有限无原子分量律即可。矩阵系数可以是复数。要求实参数处矩阵 Hermitian 且至少存在一个简单点。 |
| 对角见证 | [SimpleWitness](../output/SYK/SimpleWitness.lean) 中的 `exists_simple_pencil_of_diagonal_separation` | 任意两行均能被某个对角系数区分，即可在对角系数的实线性张成中同时分离所有行。只有见证的非对角系数置零。 |
| 降序谱与相位 | [SpectrumOrdered](../output/SYK/SpectrumOrdered.lean) 中的 `continuous_ordered_eigenvalues`、`ordered_eigenvector_span` | 即使重根也有降序谱连续性。只在简单谱时断言同能量向量成比例。 |
| 真实 SYK 实例 | [SimpleEven](../output/SYK/SimpleEven.lean) 中的 `evenHamiltonian_eq_pencil`、`ae_simple_spinCount`、`orderedStates_nonempty`、`ae_orderedStates_phase_same` | 使用相邻 Majorana 成对的四元组分离正宇称字。索引为 `Fin (Fintype.card (EvenSpin n))`，从 0 开始，按能量非增排列。实高斯参数及归一化与题面相同。 |
| 全空间与能带 | [SimpleBand](../output/SYK/SimpleBand.lean) 中的 `allStates_eq_iUnion_orderedStates`、`mem_bandStates_iff_ordered`、`bandStates_nonempty_iff_ordered`、`measurableSet_exists_ordered_gt`、`fullPurityBad_eq_iUnion_ordered` | 对每个样本逐点，重根处将整个单位球面计入每个同能量索引。闭带端点均保留。事件取存在量词，可测性不需可测地挑选向量。 |
| 正宇称酉协变 | [SimpleCovariance](../output/SYK/SimpleCovariance.lean) 中的 `orderedEnergy_eq_of_intertwine`、`orderedStates_image_of_intertwine` | 任意保宇称的酉矩阵 $U$ 满足 $UH(J)=H(J')U$ 时，逐谱序能量保持且 $U$ 映上整个单位本征态集，含重根。 |
| 能量规则 | [SimpleSelection](../draft/Pending/SYK/SimpleSelection.lean) 中的 `measurable_spectralSelection`、`invariant_spectralSelection`、`measurable_energyWindow`、`invariant_energyWindow` | 规则只需每个索引的入选事件 Borel。变换不变性允许每个固定变换各有零例外集。大小上界须另给，整条闭带的规模未受次指数选态结论控制。 |

## 证明细节

令 $H(J)=\sum_a J_a A_a$，$p(X)=\det(XI-H)$。采用 $\operatorname{Res}(p,p')$，两阶数界固定为矩阵维数 $d$ 和 $d-1$。结式与系数代入相容。复数域上 $p$ 首一，非零结式等价于 $p$ 可分，Hermitian 分解使之等价于有序谱无重复值。对实参量先沿 $x\mapsto x+0i$ 推前每个分量律。每个复单点的原像至多含一个实点，推前律保持无原子。于是可在复系数域直接使用有限乘积零集定理，完全不要求矩阵各元素独立。

[Word](../output/SYK/Word.lean) 的 `exists_pair_separating` 和 `quartic_pair` 给出对角分离。对角系数的每一对不同字符给出一个非零线性多项式，在独立标准高斯下同时避开有限多个零集可取到一个简单点。这取代 [角度稿](../input/angular.md) 中以二的幂加权的特定编码，证得相同的存在条件。此后回到全部四元组的真实 `couplingLaw`。

[SimpleBand](../output/SYK/SimpleBand.lean) 中的 `vecMulVec_smul_phase` 先证 $|c|=1$ 时完整秩一矩阵不变，再推得 `marginal_smul_phase`、`defect_smul_phase` 与 `localPurity_smul_phase`。因此可测性和协变性各自成立后，可在单谱样本上逐序选任一向量计算概率，无需选取可测的全局相位。

## English statement

For $n=4(j+1)+1$, the principal submatrix on the computational words with $\prod_s Z_s=1$ has dimension $2^{n-1}$ and almost surely simple spectrum under the exact real Gaussian quartic ensemble. Its ordered eigenvalues are continuous in the coupling vector, including at ties. For each sample the union of the full unit eigenspheres over all ordered indices equals the set of all positive-parity unit eigenvectors. Restricting the union to indices with energy in $[-1,1]$ gives exactly the Atlas band. A parity-preserving unitary $U$ with $UH(J)=H(J')U$ sends each ordered eigensphere onto the corresponding one, even at ties. The probability of an empty band and the tail estimates require separate arguments.

## 上游与许可

* [TauCeti](https://github.com/TauCetiProject/TauCeti/tree/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c) 的工具链为 Lean 4.37.0-rc1，Mathlib 为 `9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52`。本单元在 Atlas 的 Mathlib `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` 重编译。[Apache-2.0 许可](../output/license/TauCeti) 及原版权说明均保留。
* [MvPolynomialZeroLocus](../output/TauCeti/MeasureTheory/Measure/MvPolynomialZeroLocus.lean) 与 [上游原件](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/MeasureTheory/Measure/MvPolynomialZeroLocus.lean) 逐字节相同。[SpectrumWeyl](../output/SYK/SpectrumWeyl.lean) 选取 [Courant–Fischer](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/InnerProductSpace/CourantFischer/Basic.lean)、[矩阵扰动界](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/Matrix/Eigenvalues/Basic.lean#L443-L459)、[有序谱连续性与可测性](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/Matrix/Eigenvalues/Continuous.lean) 及必要的子空间与坐标引理，合并并调整导入。Courant–Fischer 与部分子空间代码原作者来自 Kitware。
* [重根判别](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/Matrix/Eigenvalues/Discriminant.lean#L46-L49) 和 [索引重排](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/Matrix/Eigenvalues/SimpleSpectrum.lean#L54-L56) 的短证明移植到 `simple_iff_separable`。完整判别式库另带局部化、根枚举、幂基等依赖。固定大小结式由锁定 Mathlib 的 `Polynomial.resultant_map_map`、`Polynomial.isUnit_resultant_iff_isCoprime` 和 `Polynomial.separable_prod_X_sub_C_iff` 直接处理。
* [来源与 SHA-256](../draft/Spectrum/source.tsv) 包含检索过的两个 TauCeti 版本。运行 `uv run --no-project draft/SpectrumSlice.py` 可从固定源码复核裁取，首次需要网络或已有源文件缓存。正式项目的编译与恢复均不依赖该脚本、联网抓取的原件或其它项目的构建产物。

## 核验

* 2026-12-12 03:25–03:53 UTC，按原 proof.lock 规则已构建 `SYK.EvenSpace`、`SYK.Spectrum`、`SYK.SpectrumOrdered`、`SYK.SimpleWitness`、`SYK.SimpleEven`、`SYK.SimpleBand`、`SYK.SimpleCovariance`。这七个本地文件合计 865 行，含注释和极短的上游适配。另有原样上游零集模块 137 行和裁取的 `SYK.SpectrumWeyl` 419 行。按已编译的单模块计，合批中的其它任务有失败。
* [基础审计](../output/SYK/SpectrumAudit.lean) 67 行，24 项类型和公理逐项核对，见 [Lean 记录](../draft/Spectrum/audit.txt)。这 24 项均只依赖 `propext`、`Classical.choice` 和 `Quot.sound`。该审计初次构建于批次 `1797047236683103000`，记录取自 `1797047393971769000` 的回放。
* `SYK.SimpleSelection` 89 行待复验。批次 `1797047393971769000` 在 `mem_energyWindow` 的成员判别处留下一个目标。现已改用显式 `Finset.mem_filter`，未重新编译。[实例审计](../draft/Pending/SYK/SimpleAudit.lean) 116 行、52 项尚未验收，故上述实例的传递公理尚未计为已核。主端按当前单队列规则增量构建 `+SYK.SimpleAudit` 可覆盖上述范围。有完整 Lake 记录后在单元根目录运行 `uv run --no-project draft/SpectrumRecord.py` 可归并审计文本。
* 这组声明仅覆盖谱论与事件层，没有宣称原题收敛，也不匹配原题 Comparator 的完整目标。未给共享账号的总额度变动分摊任务成本。
