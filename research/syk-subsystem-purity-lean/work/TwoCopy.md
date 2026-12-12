# 两份态估计与方向替换

[原稿](../input/purity.md) · [角度稿](../input/angular.md) · [上游记录](Upstream.md) · [最初的核验摘录](audit/TwoCopy.txt)

## 已核验的结果

令 $\rho,\sigma$ 是两个有限维复密度矩阵，维数可以不同。给定全序的 $d$ 个指标，选两组 Hermitian 矩阵 $A_i,B_i$，只要求 $A_i^2=a_iI$ 和 $B_i^2=b_iI$，其中 $a_i,b_i\ge0$。对偶集 $S$ 定义

$$
z_S=i^{|S|/2}\operatorname{Tr}\!\left(\rho\prod_{j\in S}^{\uparrow} A_j\right),
\qquad
w_S=i^{|S|/2}\operatorname{Tr}\!\left(\sigma\prod_{j\in S}^{\uparrow} B_j\right).
$$

奇集取零。允许同一组内各矩阵不反对易，也允许零列。对任意实权 $t_i$，

$$
\sum_S \operatorname{Re}(z_Sw_S)\prod_{j\in S}t_j
\le \prod_{i=1}^d\sqrt{1+t_i^2 a_i b_i}.
$$

这一步使用普通 Kronecker 积。每个因子 $1\pm it_i(A_i\otimes B_i)$ 都满足 $U^*U=(1+t_i^2a_ib_i)I$，按固定次序相乘保持相应的标量平方律。把所有权同时取反后平均，奇项精确消去。偶项的相位 $i^{|S|}$ 分配到两份词上，产生普通复乘积 $z_Sw_S$。用 $\operatorname{Tr}((U-zI)\rho(U-zI)^*)\ge0$，其中 $z=\operatorname{Tr}(\rho U)$，得到迹的模长界。两组都由反对易对合构成时，各 $z_S,w_S$ 都是实数。令两份态和标架相同便得到原稿式 (23)。

## 证明对应

按使用次序排列，声明名均位于命名空间 `SYK`。

| 手稿 | 源码及声明 | 精确用途 |
| --- | --- | --- |
| 纯度稿式 (2) 前 | [Coefficient](../output/SYK/Coefficient.lean) 的 `frameCoeff` 与 [Phase](../output/SYK/Phase.lean) 的 `phased_trace_real`、`ofReal_frameCoeff` | 偶次取相位迹的实部，奇次取零。反转 $k$ 个互异生成元的符号为 $(-1)^{\lfloor k/2\rfloor}$，保证原标架上的相位迹本身为实数。 |
| 式 (23) | [TwoCopy](../output/SYK/TwoCopy.lean) 的 `twoCopy_raw_weighted_le`、`twoCopy_le`、`frameCoeff_sq_weighted_le` | 依次为非正交复词加强版、不同标架与不同密度矩阵的双线性版、原式。所有结果保留空集项。 |
| 式 (2) 前及 (19) 所需长度界 | 同模块的 `norm_trace_mul_le_of_scaled_isometry`、`norm_rawFrameCoeff_le`、`frameCoeff_abs_le_one`、`one_le_sum_frameCoeff_sq`、`sum_frameCoeff_sq_le` | 密度矩阵对缩放等距算符的模长估计，复词的长度乘积上界，实系数至多一，以及 $1\le D\le2^m$。上端取 $t_i=1$。 |
| 式 (19) | [ColumnMoment](../output/SYK/ColumnMoment.lean) 与 [ResidualTest](../output/SYK/ResidualTest.lean) 的 `rawFrameCoeff_test_map`、`rawFrameCoeff_test_second`、`rawFrameCoeff_test_tail` | 留一列得到实线性、复值的连续映射。若其余列固定且长度至多 $C\ge1$，所有实测试满足 $\mathbb E\langle a,g\rangle^2\le\kappa\lVert a\rVert^2$，则复词二阶矩至多 $2\kappa C^{2d}$，严格超出 $\varepsilon$ 的概率至多 $2\kappa C^{2d}/\varepsilon^2$。二来自实部与虚部。 |
| 式 (17)、(19) 至 (22) | [RawWord](../output/SYK/RawWord.lean) 的 `rawFrameCoeff_change_insert`、`column_telescope` 与 [Replacement](../output/SYK/Replacement.lean) 的 `rawFrameCoeff_change_le`、`rawFrameCoeff_group_replace` | 对每次替换，把本列改成残差，先前替换列换成条件测试列。同组向量误差与单残差测试模长均至多 $\eta$、向量长度至多 $C$ 时，一整组复系数误差至多 $\delta=d(dC^d\eta+\eta)$。 |
| 式 (24) | [AmplificationCore](../output/SYK/AmplificationCore.lean) 的 `amplification_stable` 及 [Amplification](../output/SYK/Amplification.lean) 的 `twoCopy_gamma_raw_le`、`amplification_gamma` | 若两份复系数分别距 $F_S\in[-1,1]$ 至多 $\delta$，每对方向的长度平方乘积至多 $Y$，则 $D\le(1+Y)^m+2^{2m}\delta(2+\delta)$。在 Atlas 的 `gamma` 上直接证明，保留零列。 |
| 式 (9) 的逐点步骤 | [AtlasReplacement](../output/SYK/AtlasReplacement.lean) 的 `ResidualTests`、`purity_le_of_residual_tests`、`tendsto_replacementBound` | $0\le Y,\eta\le1$，预测方向长度平方至多 $Y+\eta$，同组近似与测试误差至多 $\eta$。以 $C=3$ 取上述 $\delta$，得到 $(1+Y+\eta)^m+2^{2m}\delta(2+\delta)$，当 $\eta\to0$ 时趋于 $(1+Y)^m$。两组从同一原标架分别替换。 |

**与原稿的接口差异。** 这里只在原正交标架处把实系数与复词相认。非正交输入处的 `rawFrameCoeff` 是有序复词，未作交替化。需要在 (19) 处直接测试其复模长，单独控制原稿的实交替形式不能直接代入。这样证明 (24) 时可省去 (18)、(21) 及极分解延拓步骤。假设仍包括同组近似和各个替换历史上的测试界。单残差条件引理要求固定其余测试方向，不能假设给定其余原列后所有替换列都与该残差独立。

## English summary

The finite-dimensional proof bounds the real part of the product of two ordered complex coefficients for arbitrary density matrices. Averaging the two global signs of the weights removes odd supports. Each factor uses only the individual squared length of a column. This allows direct substitution of unnormalised, possibly dependent or vanishing columns. The resulting deterministic estimate requires the complex ordered-word analogue of (19) and the same-group approximation in (17). The two-copy argument then avoids the orthogonal completion and polar decomposition. The conditional second moment controls fixed tests, with a factor of two for the real and imaginary parts. The high-probability hypotheses for all requisite tests remain separate from this deterministic implication.

## 上游比对

* 直接调用 [Mathlib 矩阵序](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Analysis/Matrix/Order.lean) 的 `Matrix.PosSemidef.kronecker`、[Kronecker 代数](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/LinearAlgebra/Matrix/Kronecker.lean) 的 `mul_kronecker_mul`、`trace_kronecker`、`conjTranspose_kronecker`，以及 [正半定夹乘与迹](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/LinearAlgebra/Matrix/PosDef.lean)、[Riesz 表示](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Analysis/InnerProductSpace/Dual.lean) 和 [Markov 不等式](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/MeasureTheory/Integral/Bochner/Basic.lean)。锁定 Lean 4.37.0-rc1，Mathlib `31ce06ea`，[Apache-2.0 许可](../output/license/mathlib)。
* [GDM 的 JordanWignerExt](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/QuantumInformation/JordanWignerExt.lean) 对特定表示给出反对易关系。这里在任意自伴标量平方矩阵上直接使用锁定版 Mathlib 的代数接口，省去跨版本表示转换。
* [TauCeti 的矩阵迹](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/CStarAlgebra/Matrix/Trace/Basic.lean) 适用 `CStarMatrix` 的归一化迹。本引理使用任意混态加权迹。Qatlib 的 [有限 Majorana 旋转](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Papers/QCatalysis20/MainResults/FiniteMajoranaWord.lean) 与 [双份 Bell 测量](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Papers/TwoCopyEval25/MainResults/BellMagnitude.lean) 分别处理旋转共轭和 Pauli 测量。查阅的 Qatlib 版本为 Lean 4.35.0，TauCeti 为 4.37.0-rc1，二者均为 Apache-2.0。上述线索未直接提供所需的加权不等式。在本组模块中没有另复制它们的证明。
* 对自适应测试还查阅了 [TauCeti 球覆盖数](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/Normed/Module/CoveringNumber.lean) 和 [OpenAI 欧氏球网](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Analysis/RieszRectifiability/Nets/EuclideanBallNet.lean)。有序词对每个位置实线性，可直接用 Mathlib 的 `stdOrthonormalBasis` 和 `OrthonormalBasis.sum_repr` 展开。此法不需截断残差长度，适用性不依赖球网大小。

## 核验

| UTC | Lake 日志编号 | 通过模块及审计 |
| --- | --- | --- |
| 2026-12-12 03:44 | `1797046931189417000` | Coefficient、Phase、TwoCopy、AmplificationCore、RawWord。[TwoCopyAudit](../output/SYK/TwoCopyAudit.lean) 打印 11 个声明的传递公理。 |
| 03:45 | `1797047071736209000` | Replacement 及 [ReplacementAudit](../output/SYK/ReplacementAudit.lean)，3 个声明。 |
| 03:51 | `1797047393971769000` | Amplification、AtlasReplacement、ColumnMoment、ResidualTest 及 [AtlasReplacementAudit](../output/SYK/AtlasReplacementAudit.lean)、[ResidualAudit](../output/SYK/ResidualAudit.lean)，8 个声明。 |

10 个证明模块共 1,129 行，另计 4 个核验模块。上述 22 个声明的 `#print axioms` 均只列出 `propext`、`Classical.choice`、`Quot.sound`。每次合并构建中其它模块当时有错误，表格仅记录单独通过的模块。本组不对应整个 Atlas Challenge，未运行整题 Comparator。构建方式见 [项目恢复说明](../output/README.md)。

## 续接

截至 2026-12-12 03:56 UTC，[AdaptiveTest](../draft/Pending/SYK/AdaptiveTest.lean) 与 [ResidualCutoff](../draft/Pending/SYK/ResidualCutoff.lean) 已提交主端等待 [AdaptiveAudit](../draft/Pending/SYK/AdaptiveAudit.lean) 增量核验。两模块增加 303 行待验源码。前者按固定有限维子空间的正交基处理随残差自适应选取的测试列，后者从可测好事件内逐样本的 `HasResidualFrame` 转到统一倾斜上界及指数尾。未证明完整旋转几何、真实系综的概率结论或原题。

## 上界接续

2026-12-12 04:20 UTC。按降优先级指令，以下部分仅作源码、数学与接口核对，未由本分支再次运行 Lean。已验收结果止于上表。需区分实际通过的 `purity_le_of_residual_tests` 与依赖下列接头的 `goodTilt`。

* **先核对小模块。** [AdaptiveTest](../draft/Pending/SYK/AdaptiveTest.lean) 和 [ResidualCutoff](../draft/Pending/SYK/ResidualCutoff.lean) 的单独入口为 [AdaptiveAudit](../draft/Pending/SYK/AdaptiveAudit.lean)。`adaptive_residual_tail` 假设测试位置固定、早先替换列落在一个固定的秩至多 $H$ 的子空间、这些列长度至多 $C\ge1$。它们可以任意依赖残差。正交基展开一个位置，若复模超过 $\varepsilon$，至少有一个基方向的测试超过 $\varepsilon/((H+1)C)$。以 $H+1$ 代替 $H$ 允许零空间。对 $|J|$ 个先前位置归纳，损失不超过 $[(H+1)((H+1)C)^2]^{|J|}$。这里不把条件二阶矩假设移到依样本选择的向量上。
* **固定一列。** [ColumnSurrogate](../draft/TwoCopy/SYK/ColumnSurrogate.lean) 以 `colTrial` 保留原来的 $F_S$、$X_{\ell j}$、$\alpha_j$，仅在 Riesz 向量与投影项里替换第 $i$ 列。令其输入为 $b_i$ 得到 $p_{ij}=b_{j\mid i}$。差值包含 $-X_{ij}g_i$。[SurrogateBound](../draft/TwoCopy/SYK/SurrogateBound.lean) 的 `colSurrogate_error` 为式 (17) 给出显式估计。参数 $k=2c$、$\|g_i\|,\|\Gamma g_i\|\le T$、全部余项模长至多 $\varepsilon$ 时，误差至多 $kT(|L_{ji}|+|X_{ij}|)+k2^{2m}\varepsilon$。
* **条件依赖与秩。** [SurrogateSpan](../draft/TwoCopy/SYK/SurrogateSpan.lean) 中 $d=2m$。固定其余列后，$b_i$ 落在其余列与所有 $B_{S,i}$ 张成的空间内，使用至多 $d+2^d$ 个生成元。每一对 $(j,S)$ 再取一个常量和该空间在两槽线性映射下的像，给出共同秩界 $H=d+2^d+d2^d(d+2^d+1)$。把长度大于 4 的 $p_{ij}$ 置零仍属于此空间。若 $\|b_j\|\le2$，该操作不增加它与 $b_j$ 的距离。[SurrogateMeasurable](../draft/TwoCopy/SYK/SurrogateMeasurable.lean) 给出可测性，[SurrogateTest](../draft/TwoCopy/SYK/SurrogateTest.lean) 将 $C=4$ 的自适应估计作用于倾斜标架纤维。这里 $H$ 不随总自旋数增长，足以令每项的代价趋零。
* **固定标架测试。** [FixedProbe](../draft/TwoCopy/SYK/FixedProbe.lean) 与 [FixedProbeTail](../draft/TwoCopy/SYK/FixedProbeTail.lean) 对接 Tilt 分支的 `colPred_cutoff_tail`、`pairRemainder_tail`，以及这里的 `colProbe_tail`。容差 $0<t<1$，长度测试以 $t/2$ 代入，故 $\|b_i\|^2\le Y(c)+t$，从而 $T=3$ 足够。两槽误差以 $\varepsilon=t/(2c2^{2m}+1)$ 代入。按 $i$、$(i,j,S)$、$(i,S,J)$ 取三个有限并集。目标 `uniform_fixed_probe` 的状态类型正是 `{ρ : Density n // Quadratic.Good n ρ}`。
* **有限旋转与最终接口。** [ResidualCover](../draft/TwoCopy/SYK/ResidualCover.lean) 只对紧的小矩阵对取有限旋转列表。选组后若同组 $|L_{ji}|+|X_{ij}|\le2t$，则同组误差至多 $6c(2t)+t$。取 $t=\eta/(12c+1)$ 使它不超过 $\eta$。所有旋转分别保持原测度并保持纯度，因而也保持倾斜概率。取有限交后逐点选组，免去可测选基。[ProbePenalty](../draft/TwoCopy/SYK/ProbePenalty.lean) 保留两个矩阵项的指标次序。[GoodTilt](../draft/TwoCopy/SYK/GoodTilt.lean) 的目标为 `SYK.Tilt.goodTilt m hm : SYK.Quadratic.GoodTilt m` 及 `SYK.Tilt.haar_purity_upper`。后者包含方差分解和对数矩转移，目标量词是对固定 $m,r,\eta$，充分大的每个 $n$ 上同时覆盖所有输入密度矩阵。未完成核验前，这些只作为证明草稿。

**恢复顺序。** 本分支的扩展置于 [draft/TwoCopy/SYK](../draft/TwoCopy/SYK/)。在隔离恢复副本中保留 `output` 已有文件，将这些源文件按同名模块映射至 `SYK/`，其它分支草稿也遵循其模块名。先核 `AdaptiveAudit`。再配合 `TiltColumn` 核 `ColumnSurrogate`、`SurrogateSpan`、`SurrogateBound`，配合 `TiltBound` 核 `SurrogateMeasurable`、`SurrogateTest`。随后接入 `AdaptiveCover`、`TiltPairTail`、`MomentQuadraticTail`、`TiltPairL`、`ParsevalGradient` 和 `BlockAction`、`BlockData`。最终 [GoodTiltAudit](../draft/TwoCopy/SYK/GoodTiltAudit.lean) 是此链的类型与传递公理入口。编译由主端按 [单元入口](../ENTRY.md) 的资源约束安排。

**核验摘录。** 追加核查的完整声明分别见 [ReplacementAudit](audit/ReplacementAudit.txt)、[AtlasReplacementAudit](audit/AtlasReplacementAudit.txt) 和 [ResidualAudit](audit/ResidualAudit.txt)。这些日志覆盖替换引理、确定性推论及固定测试的条件估计，不覆盖上述新增扩展。

2026-12-12 04:21 UTC 的静态核对从 `SYK.GoodTiltAudit` 出发，按模块名合并单元内正式源码与各分支草稿。可追到 100 个 `SYK` 模块，未见本地导入缺失或循环，引用的 Mathlib 模块在锁定版本可找到。此次还比对了 `pairRemainder_tail`、`colL_eq_contractionL`、`colH_inner_flip`、`samplePurity_testedFrame` 与 `penalty_le_of_blockTest` 的参数次序。该检查不替代 Lean 构建。待验扩展正文共 1,479 行，其中前两模块 303 行，`draft/TwoCopy/SYK/` 内另有 1,176 行。审计源码另计。
