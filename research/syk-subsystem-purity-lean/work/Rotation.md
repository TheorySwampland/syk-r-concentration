# Majorana 旋转

交付对应 [选态稿](../input/original/selected-subsystem-eth.md) 式 (4)–(6)、[角度稿](../input/angular.md) 式 (18) 之后的旋转步骤、[纯度稿](../input/purity.md) 式 (25) 中的真实系综。这里讨论任意尺寸的有限维算子恒等式和高斯保律。大偏差与空带概率各有独立证明义务。

## 依赖

* [Qatlib WeightedModes](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Concepts/FermionAlgebra/CarJordanWigner/WeightedModes.lean#L48-L65) 原锁 Lean 4.35.0，Apache 2.0。只取独立的 `weighted_anticommutator`，保留署名、[许可](../output/license/Qatlib) 与变动说明。[MajoranaSO](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Papers/FermionicComp00/MainResults/MajoranaSO.lean) 该文件仅定义旋转和二次门并处理恒等变换。[Wick](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Papers/FermLinOpt04/MainResults/Claims/Wick.lean) 面向已满足 Gaussian 条件的态。
* [mathlib 投影与反射](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Analysis/InnerProductSpace/Projection/FiniteDimensional.lean) 提供 `LinearIsometryEquiv.reflections_generate_dim`、`Submodule.det_reflection`。[多元正态](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Probability/Distributions/Gaussian/Multivariate.lean) 提供 `ProbabilityTheory.map_pi_eq_stdGaussian` 与 `stdGaussian_map`。直接引用锁定的 mathlib。
* 查阅 OpenAI 数学库、GDM PaperLib 和 Anthropic 的现有筛查，未定位可直接套用本题系综的旋转证明。[GDM WickContraction](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/FockSpace/WickContraction.lean) 处理 Bargmann–Fock 高斯积分。[TauCeti 旋量表示路线图](https://github.com/TauCetiProject/TauCetiRoadmap/blob/d39b78783de613a268e86664f3dced99a9d608a6/TauCetiRoadmap/RepresentationTheory/SpinRepresentations/README.md) 所列计划不作已证明的接口使用。

## 证明对应

| 原稿步骤 | 接口和论证 |
| --- | --- |
| `angular.md` 的 $\gamma(v)$、酉对合 | [RotationWeight](../output/SYK/RotationWeight.lean) 和 [Rotation](../output/SYK/Rotation.lean) 将 Atlas 的生成元按实向量线性组合。由 CAR 得 $\gamma(v)^2=\lVert v\rVert^2 I$ 与算子范数 $\lVert v\rVert$。 |
| `angular.md` 定理后的一般交替延拓 | [RotationMinor](../output/SYK/RotationMinor.lean) 的 `trace_gammaProd_det` 仅要求左侧方向两两正交。将左侧第一根生成元移过右侧乘积，收缩项给 Laplace 余子式，末项在迹中恰为原式的负值。[RotationAlternating](../output/SYK/RotationAlternating.lean) 以此证明正交元组上的置换符号、$1/k!$ 归一化、任意输入的长度积界和随输入变化的维数一致估计。 |
| `angular.md` 式 (18) 后的保宇称实现 | [SpinLift](../output/SYK/SpinLift.lean) 的 `IsPinLift` 将任意正交变换实现为同一个酉矩阵对全部生成元的共轭，宇称乘以行列式。超平面反射用 $P\gamma(u)$ 实现，零法向量用恒等变换。未选择全局连续相位。 |
| 四阶外幂及谱保持 | [RotationGrade](../output/SYK/RotationGrade.lean) 以 $\sum_i\gamma_i A\gamma_i$ 的本征值 $(-1)^k(2n-2k)$ 分出四次张成空间。[RotationQuartic](../output/SYK/RotationQuartic.lean) 通过归一化迹构造实际递增四元组上的实正交作用并证明 `IsPinLift.hamiltonian_conjugate`。[RotationWedge](../output/SYK/RotationWedge.lean) 的 `couplingRotation_eq_exterior` 将其识别为四阶子式，行与列均按题面递增排列，含符号且无 $4!$。 |
| 选态稿 (5) 的作用，纯度稿 (25) 的高斯输入 | [RotationLaw](../output/SYK/RotationLaw.lean) 用 `MeasurableEquiv.toLp` 换坐标，将独立标准实高斯律送到锁库的 `stdGaussian`。任意参数空间上只要求逐向量作用可测，联合可测性用显式多项式，无需可测的自旋提升。 |
| 任意态的实系数及控制量 | [RotationForm](../output/SYK/RotationForm.lean) 的 `angularForm` 对偶阶取 $i^{k/2}$ 乘迹的实部，对奇阶恒零。它在正交标架上应与 `frameCoeff` 一致。 |

## 阶段核验

2026-12-12 03:54 UTC。分支开发约 28 分钟。按 Owner 的资源调整已停止发起编译，已启动批次自然结束。

* 输出 `1797047155241631000` 的 Rotation 和 SpinLift、`1797047236683103000` 的 RotationMinor、`1797047393971769000` 的 RotationGrade、RotationQuartic、RotationWedge、RotationAlternating 均通过。连同 RotationWeight 共 8 模块 996 行，其中 Qatlib 原样移植定理及其注释 18 行。其余 978 行含导入与说明。RotationWedge 两处 tactic 风格提示不影响核验。
* `1797047393971769000` 的 RotationLaw 正交与保律段无报错，后两处可测接口报错，已改为 `Complex.continuous_re.comp` 和 `Measurable.of_eval`。该稿另计 104 行。RotationForm 另计 106 行。此时该两模块及 [RotationAudit](../output/SYK/RotationAudit.lean)、[RotationFormAudit](../output/SYK/RotationFormAudit.lean) 尚待主端增量核验，未将未完成模块计作通过。
* [有序系数草稿](../draft/Rotation/RotationOrdered.lean) 讨论含重复下标的扩展，与 `ParsevalContraction` 的 `orderedCoeff`、`frontCoeff`、`pairCoeff` 相接。未编译。

## 两个自由输入

2026-12-12 04:02 UTC 续写。以下均在 `draft/Rotation`，尚未编译或检查传递公理。依赖顺序为 [RotationResidual](../draft/Rotation/RotationResidual.lean)、[RotationBivector](../draft/Rotation/RotationBivector.lean)、[RotationResidualGood](../draft/Rotation/RotationResidualGood.lean)。最后一项依赖 `MomentUpper` 中的 `Quadratic.good_iff_upper`。其预期目标是 `angular.md` 式 (6) 在正交补上的版本。还须把自由槽移回原位并核对符号、证明 `purity.md` 式 (6) 中丢去投影的低秩代价，以及接入倾斜积分。

* 对 $k$ 个已固定的正交单位方向 $K$（$k$ 偶），记 $A=i^{k/2}\Gamma(K)$ 为带相位的有序积。令 $\mu(X)=\operatorname{Re}\operatorname{Tr}(\rho X)$，$t(X)=\mu(XA)-\mu(X)\mu(A)$。以 $B=X-\mu(X)I$ 代入 $\mu((B-t(X)A)^*(B-t(X)A))\ge0$，因 $A^*A=I$、$X=X^*$ 且 $\mu(Y^*)=\mu(Y)$，得 $t(X)^2\le\operatorname{Var}_\rho(X)$。这一步只需尾部算子酉。
* 取正交补内任意正交单位向量族 $E_i$ 与 $Q_{ij}=i\gamma(E_i)\gamma(E_j)$（$i<j$）。置 $R_{ij}=t(Q_{ij})$，延拓为实斜矩阵。按定义，$R_{ij}=F_{k+2}(E_i,E_j,K)-F_k(K)F_2(E_i,E_j)$。交替性保证对角为零。原顺序与自由输入移到最前的顺序相差一个共同置换符号。
* 取上三角测试 $X=\sum_{i<j} R_{ij}Q_{ij}$。变换矩阵的行是 $E_i\wedge E_j$ 的坐标 $E_{ia}E_{jb}-E_{ib}E_{ja}$（$a<b$）。两行的内积为相应二阶 Gram 行列式，故来自不同递增对的行正交，同行长度为一。在标准坐标上测试即可保留同一上三角平方和。令 $s=\sum_{i<j} R_{ij}^2$。若 $s>0$，在 `Good` 中代入标准坐标系数除以 $\sqrt{s}$，得 $s^2=t(X)^2\le N\delta_Ns$。$s=0$ 时自动成立。两半相加得到 $\lVert R\rVert_F^2\le 2N\delta_N$，其中 $N=2n$、$\delta_N=N^{-1/8}$。

### 投影还原

2026-12-12 04:07 UTC 续写。前一阶段未接入的投影代价与条件二阶矩现在有 [满空间草稿](../draft/Rotation/RotationFullResidual.lean)、[算子草稿](../draft/Rotation/RotationResidualOperator.lean)，仍未编译。六个草稿合计约 940 行。

令 $K$ 有 $k$ 个方向，把 $K$ 延拓为正交基。交替性使 $F_{k+2}(x,y,K)$ 在 $x$ 或 $y$ 为某个 $K_i$ 时为零。对每个 $K_i$，映射 $y\mapsto F_2(K_i,y)$ 和 $x\mapsto F_2(x,K_i)$ 是范数不超过一的实线性泛函，故它们在任意正交单位族上的平方和不超过一。又 $|F_k(K)|\le1$。先取 $K$ 所占的全部 $k$ 行，再取剩余行中 $K$ 所占的 $k$ 列，最后剩下正交补的矩形块。这样不重复计数，并得到下列估计。

$$
 \lVert R\rVert_{\mathrm{op}}\le 2,\qquad
 \lVert R\rVert_F^2\le 2N\delta_N+2k.
$$

算子稿按 $\langle x,Ry\rangle=F_{k+2}(x,y,K)-F_k(K)F_2(x,y)$ 定义 $R$，用实 Riesz 定理组装连续线性算子。置换两根自由槽的顺序须同步改变 $F_{k+2}$ 与 $F_k$ 前的符号。对于固定在条件数据上的 $K$ 和 $R$，如果 $g$ 满足 `ColumnSecondMoment μ g C`，则 [TiltResidual](../output/SYK/TiltResidual.lean) 的 `linear_image_tail` 将上式送到

$$
 \mu\{\lVert Rg\rVert>\eta\}\le C(2N\delta_N+2k)/\eta^2.
$$

尚须将 `Tilt.colRep` 的原始槽顺序与这里按置换排列的自由输入相接，并验证倾斜条件空间、右旋转及联合事件。此稿可在需要时按顺序恢复到 `output/SYK/` 并增量检查，以 `RotationResidualOperator` 作为最后一个目标。`RotationOrdered` 独立依赖 `ParsevalContraction`，与这条算子链可分开核验。
