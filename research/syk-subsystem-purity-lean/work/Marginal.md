# 偏迹与谱事件

[模型及原题定义](../input/README.md) · [原稿](../input/purity.md) · [偏迹](../output/SYK/Marginal.lean) · [谱事件](../output/SYK/Band.lean) · [类型与公理检查](../draft/Pending/SYK/MarginalAudit.lean)

## 证明对应

| 原稿 | Lean 名称，省略 `SYK.` | 内容 |
| --- | --- | --- |
| 题面首 $m$ 个自旋 | `joinSpin_apply`, `marginal_eq_reduceSpin`, `trace_reduceSpin`, `posSemidef_reduceSpin` | 用 `Fin.appendEquiv` 和同一个依赖长度转换拼接。环境指标相同的主子矩阵求和给出偏迹，保迹且保半正定。对秩一输入，与 Atlas 的 `marginal` 定义相等。 |
| 纯度稿式 (2) 前 | `localPurity`, `normalizedPurity_mem_Icc`, `localPurity_mem_Icc` | $D=2^m\operatorname{Re}\operatorname{Tr}(\rho\rho)$。任意正半定、迹为一的局域矩阵均满足 $1\le D\le2^m$。 |
| 纯度稿式 (25) 后 | `sum_sq_singularValues_eq_trace`, `traceNorm_sq_le`, `centered_traceNorm_sq_le`, `defect_sq_le_localPurity_sub_one` | 使用 Atlas 的前 $2^m$ 个欧氏奇异值，含零和重数。Gram 矩阵谱给出平方和，Cauchy–Schwarz 给出系数 $2^m$，以迹一校正得到 $D-1$。纯向量版本只需归一化。 |
| 事件可测性 | `traceNorm_eq_re_trace_abs`, `continuous_defect`, `continuous_localPurity` | 迹范数是矩阵模 $\sqrt{A^*A}$ 的迹实部。连续性包括重根及降秩点。 |
| 全谱与闭带 | `energyMean_eq`, `isClosed_allGraph`, `isClosed_bandGraph`, `isCompact_allStates`, `isCompact_bandStates` | 归一化本征向量唯一确定其能量。整个正宇称谱无需统一能量截断，原题闭带取闭区间的逆像，均保留简并空间的所有单位向量。 |
| 选态稿式 (5)–(6) 所需的单指标事件 | `measurableSet_exists_eigen_gt` | 给出任意可测实能量函数和连续态指标的严格超阈事件。以 $(J,E)$ 为底空间，先投影掉紧集中的 $\psi$，再沿 $(J,\lambda(J))$ 拉回。能量可重复，毋须选择可测相位。 |
| 纯度稿式 (25) | `fullPurityBad`, `mem_fullPurityBad_iff_lt_sSup`, `measurableSet_fullPurityBad` | 全谱超阈是存在一个正宇称单位本征向量超阈。非空谱上与上确界表述等价。$n\le m$ 时此辅助事件为空。 |
| 纯度稿式 (1) 的事件归约 | `exists_worstDefect`, `lt_worstDefect_iff`, `measurableSet_empty_band`, `measurable_worstDefect`, `band_bad_subset_full` | 若 $m<n$, $t\ge0$, $r\le t^2+1$，则 $\{\Delta>t\}\subseteq\{\mathcal E=\varnothing\}\cup\{\exists\psi\text{ 全谱}, D(\psi)>r\}$。空带且 $t<2$ 时确实超阈，$t=2$ 时无此贡献。$n\le m$ 保持原题值 2。 |

闭图投影把闭的额外态条件变为耦合样本上的闭集，严格超阈取有理数分割后为可数个闭集的并。该部分不使用几乎处处单谱。要把整条能级的角度概率归约到某个代表态，仍需单谱和旋转协变。

## English statement

Let $m\le n$ and let $\psi$ be any unit vector on the $n$ Jordan–Wigner spins. The partial trace over a common environment word coincides with the Atlas marginal and gives a positive semidefinite matrix $\rho$ of trace one. Its normalized purity satisfies $1\le D=2^m\operatorname{Tr}(\rho^2)\le 2^m$, and the trace norm in the Atlas singular-value convention satisfies $\lVert\rho-2^{-m}I\rVert_1^2\le D-1$. This calculation needs neither an eigenvalue equation nor definite parity.

For the quartic ensemble the graphs of the normalized positive-parity eigenstates, with real energy unrestricted or constrained to the closed interval $[-1,1]$, are closed. The fibers are compact. Every continuous state observable therefore has Borel strict-exceedance events, including when tested on a full eigensphere at any Borel choice of an energy. Degenerate eigenspaces are retained. On a nonempty band the worst defect is attained. The Atlas event at threshold $t$ is exactly the union of a strict exceedance by a band eigenvector and the event of an empty band with $t<2$.

## 上游

* 直接使用锁定 [Mathlib 的奇异值](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Analysis/InnerProductSpace/SingularValues.lean) 的 `LinearMap.sq_singularValues_fin`、Hermitian 谱定理、`CFC.continuous_abs`、`Fin.appendEquiv` 和 `isClosedMap_fst_of_compactSpace`。保留 [许可](../output/license/mathlib)。
* 最小适配 [GDM TraceNormDuality](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/Matrix/TraceNormDuality.lean) 中的矩阵模与实连续函数演算改写，改在 Gram 矩阵上计算，并直接连接 Atlas 的奇异值求和。GDM 的 `IsHermitian.trace_cfc_abs_eq_traceNorm` 限 Hermitian 且使用 `kyFanTraceNorm`。这里对任意以自旋字为指标的复方阵证明，保留 [Apache-2.0 许可](../output/license/PaperLib)。
* 核对 [GDM FrobeniusAPI](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/Matrix/FrobeniusRayleigh/FrobeniusAPI.lean) 与 [TauCeti Matrix.SingularValues](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/Matrix/SingularValues.lean)。前者锁 Lean 4.36.0 和 TauCeti `d91980b`，后者锁 Lean 4.37.0-rc1。两条平方和证明均依赖酉不变半范数包。用同一个 Gram 谱求和引理处理迹与平方和，避免移植该整套依赖。
* [Qatlib 秩界](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Foundations/MixedFidelity/TraceNormRankBound.lean) 已有更强的秩因子，使用 QuantumInfo 的迹范数及奇异值定义。[OpenAI TraceNorm](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/InformationTheory/Entanglement/TraceNorm.lean) 从矩阵模的迹起步。两者均需先补与 Atlas 的接口。本处直接用已核对的平方和与 Mathlib 的 `sq_sum_le_card_mul_sum_sq`。
* [Qatlib 偏迹](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Foundations/PureStateMath/BornBridge/PartialTraceCovariance.lean) 用乘积维度表示，[SubsystemPurity](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Papers/BrydgesRenyi19/MainResults/SubsystemPurity.lean) 处理随机测量。这里需要布尔字首段的具体嵌入。没有导入外部题面或未经审计的外部证明。

## 核验

2026-12-12 03:39 UTC，批次 `1797046536895576000` 已编译 `SYK.Marginal`，耗时 4.2 秒。03:49 UTC，批次 `1797047236683103000` 已编译 `SYK.Band`，耗时 2.3 秒。两批都包含其它未通过模块，以上仅指这两个已成功的目标。新增正文共 555 行，检查另计。完整签名和传递公理待主端在 [MarginalAudit](../draft/Pending/SYK/MarginalAudit.lean) 中验收。

该部分提供确定性和可测性步骤，仍须另接随机标架尾率、谱并集与 [空带概率](EmptyBand.md)。未匹配完整 Atlas 声明，未运行 Comparator。
