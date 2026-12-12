# 局部 Clifford 展开

对应 [选态稿式 (2)](../input/original/selected-subsystem-eth.md) 与 [纯度稿定义、式 (5)](../input/purity.md)。矩阵乘法、偏迹中的基顺序以及相位均按 Atlas。表中名称位于 `SYK` 命名空间，编译和公理核验另列。

## 证明映射

| 稿件位置 | Lean 接口 | 作用 |
| --- | --- | --- |
| 纯度稿定义前的正交基 | [ParsevalBasis](../output/SYK/ParsevalBasis.lean) 的 `trace_family_expansion`、`trace_family_pairing`、[ParsevalWord](../output/SYK/ParsevalWord.lean) 的 `word_expansion` 和 `word_parseval` | 用未归一化迹配对。每个原始词的 Hilbert–Schmidt 范数平方为 $2^m$。指标数 $2^{2m}$ 等于矩阵空间的复维数。 |
| 首个子系统 | [Prefix](../output/SYK/Prefix.lean) 的 `majorana_joinSpin`、`word_joinSpin`、`trace_reduceSpin_mul_word` | 从 Atlas 的 `Fin.append` 与 `Function.update` 逐项证明前 $2m$ 个 Majorana 在分解后为局部矩阵与环境恒等矩阵的 Kronecker 积。 |
| 宇称平均与 $D$ | [Parseval](../output/SYK/Parseval.lean) 的 `trace_parityAverage_wordOf`、`mixedLocalPurity_eq_sum_frameCoeff_sq` | 先将全链矩阵换成 $(A+PAP)/2$ 再取偏迹。奇次原始词的迹配对严格为零，偶次词的 $i^{\#S/2}$ 相位使期望为实数。 |
| 选态稿式 (2) | `localPurity_eq_sum_frameCoeff_sq`、`defect_sq_le_sum_frameCoeff_sq` | 正宇称向量的秩一矩阵已经宇称不变。单位归一化后只扣除空词的 $1$，指标为全部非空偶集。所用 `marginal`、`defect` 直接来自题面。 |
| 纯度稿式 (5) | [ParsevalColumn](../output/SYK/ParsevalColumn.lean) 的 `trace_majorana_purity_difference`、`two_mul_column_le_mixedLocalPurity` | 共轭翻转含第 $i$ 个指标的偶次项。正矩阵乘积的迹非负，得到 $D-2x_i\ge0$。 |
| 任意态的正交标架 | [ParsevalLift](../output/SYK/ParsevalLift.lean) 的 `frameReduction`、`continuous_frameReduction` 与 [ParsevalFrame](../output/SYK/ParsevalFrame.lean) 的 `frameReduction_state`、`frameReduction_parseval`、`frame_column_le_half` | 局部态由所有原始词的偶次期望唯一重建。显式有限和使矩阵随输入和各列连续。选取正交延拓和提升只用于逐点证明它等于物理偏迹。 |

## 单列二次型

[ParsevalForm](../draft/Pending/SYK/ParsevalForm.lean) 的 `SYK.Tilt.cardContainingEven` 与 `exists_gramForm` 为式 (3)–(5) 接到单列倾斜的通用接口。删去给定的 $i$，包含 $i$ 的偶集与余下 $2m-1$ 个指标上的奇集一一对应，因此行数精确为 $2^{2m-2}$。

令 $b_s$ 为其余列固定后、在正交补中表示线性泛函的向量。写 $Gx=\sum_s\langle b_s,x\rangle b_s$，假设每个单位向量 $u$ 满足 $\sum_s\langle b_s,u\rangle^2\le A$ 且 $A>0$。若 $Gx\ne0$，取 $u=Gx/\|Gx\|$，由 Cauchy–Schwarz 得

$$
 \|Gx\|^2=\left(\sum_s\langle b_s,x\rangle\langle b_s,u\rangle\right)^2
 \le A\sum_s\langle b_s,x\rangle^2=A\langle x,Gx\rangle .
$$

$Gx=0$ 的情形直接成立。故 $M=G/A$ 对称且满足 $\|Mx\|^2\le\langle x,Mx\rangle$。可用所有 $b_s$ 的张成空间作为预测向量的容纳子空间，允许降秩。稿中的 $M_i$ 对应 $G$，`SYK.Tilt.Form.M` 对应 $G/A$。该文件只证明从行向量假设到二次型的构造，实际条件标架的各行由独立的 Tilt 模块负责。

## 旋转协变

[PrefixChange](../draft/Pending/SYK/PrefixChange.lean) 以 $V=(v_i)$ 表示原标架，$O$ 为首 $2m$ 维的任意正交变换。设 $T$ 把标准标架送到 $V$，$U$ 为 $T$ 的全局提升，$W$ 为 $O$ 在 $m$ 个自旋上的局部提升。记 $B(V)$ 为宇称平均后的约化态。对任意一个新方向 $q=Oe_i$，旧标架的基下相应全局算符为

$$
U^*\gamma(Vq)U=\gamma_m(q)\otimes I.
$$

这来自逐列的 `majorana_joinSpin` 以及 $\gamma$ 对实向量的线性。上式相乘后取迹，由偏迹对偶得 $B(VO)=W^* B(V) W$，其中奇次词两端均为零。故 $D(VO)=D(V)$。这个表达式允许 $\det O=-1$，没有用到某个保持宇称的局部提升。

### 两个收缩的纸面推导

取 $B=B(V)$，$g_i=\gamma_m(e_i)$，$w_K$ 为 $K$ 的递增原始词。定义 $C_i(B)=(g_iB-Bg_i)/2$ 与 $N_i(B)=(g_iB+Bg_i)/2$。以下 $F_{iK}$、$F_{jiK}$ 的前置指标严格按顺序排列，重复时定义为零。$B$ 与宇称对易，可由原始词展开中奇次项消失得到。

* 在 $K$ 为奇集且 $i\notin K$ 时，$g_i$ 与 $w_K$ 反对易，$\operatorname{Tr}(C_i(B)w_K)=-\operatorname{Tr}(Bg_iw_K)$。若 $i\in K$，这两因子对易，左边为零。若 $K$ 为偶集，$C_i(B)$ 为奇次，左边仍为零。因此对全部 $K$ 有 $i^{\lfloor(\#K+1)/2\rfloor}\operatorname{Tr}(C_i(B)w_K)=-F_{iK}$，幂的底为虚数单位。
* 计算 $N_i(C_j(B))$ 时只需偶集 $K$，因为另一个配对矩阵是偶态 $B$。若 $i\in K$，反对易使迹为零。若 $i\notin K$，循环移位后留下 $\operatorname{Tr}(C_j(B)g_iw_K)$。当 $j=i$ 或 $j\in K$ 时 $g_j$ 与 $g_iw_K$ 对易，仍给零。否则它们反对易，得到 $-\operatorname{Tr}(Bg_jg_iw_K)$。乘以 $i^{\#K/2}$ 恰为 $iF_{jiK}$。
* 依次用 `word_pairing`，两端的公共相位在共轭乘积中消去，得到稿中式 (3)、(7) 的矩阵表达

$$
 X_{ij}=2^m\operatorname{Re}\operatorname{Tr}(C_i(B)^* C_j(B)),\qquad
 L_{ji}=2^m\operatorname{Im}\operatorname{Tr}(B N_i(C_j(B))).
$$

令 $B'=W^*BW$，则 $C_i(B')=W^* C_{Oe_i}(B)W$。将 $C$ 换作 $N$ 同理。迹的酉不变性及上述两个表达式分别对两方向实双线性，故得到稿中式 (8) 的 $X(VO)=O^{\mathsf T} X(V)O$、$L(VO)=O^{\mathsf T} L(V)O$。上述推导只用局部矩阵，不依赖固定阶外幂的换基和补子式。倾斜分布下的概率估计仍需另证。

[符号核验](../draft/ParsevalCheck.py) 在 $m=1,2,3$ 的确定性半正定混合输入上逐项比较迹和有序系数和。2026-12-12 03:58 UTC 本机运行通过，$X$、$L$ 各比对 56 个有序元素，同时检查 $D$、$x_i$ 与式 (5)。此为相位约定的有限检验。

[ParsevalContraction](../draft/Pending/SYK/ParsevalContraction.lean) 处理单指标，双指标及矩阵换基的待验收草稿为 [ParsevalPair](../draft/ParsevalPair.lean)、[ParsevalCovariance](../draft/ParsevalCovariance.lean)、[ParsevalRotation](../draft/ParsevalRotation.lean)。[ParsevalInsertion](../draft/ParsevalInsertion.lean) 和 [ParsevalGradient](../draft/ParsevalGradient.lean) 还将 $X_{ji}$ 接到 $\langle v_j,H_i\rangle$。把 $S$ 的升序列表写成 $u$、$i$、$w$ 三段。设 $K=S\setminus\{i\}$，若 $j\notin K$，将 $i$ 或替代它的 $j$ 提到首位都越过同一段 $u$，故两符号相乘为 $1$。若 $j\in K$，交替性及前置系数的重复约定同时给零。由 $S\leftrightarrow K$ 的双射求和，得到 $\langle v_j,H_i\rangle=X_{ji}$，进而 $X_{ii}=x_i$。正交投影减去的是全部其它列的这组系数。草稿间使用预期正式模块 `SYK.ParsevalPair` 等名称。迁入 `output/SYK/` 后可用 [ParsevalRotationAudit](../draft/ParsevalRotationAudit.lean) 查看全部假设与公理。未过构建前只作推导记录。

## 上游复用

* [OpenAI 的部分迹对偶](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/MathematicalPhysics/PEPSMove/PartialTrace.lean#L45-L51) 的 `ptrR_dual` 最小移植为 `trace_tensor_prefix`，保留按乘积指标求和及交换有限和的证明。将 `ptrR` 的定义内联，将 `tensorLeftHom` 换为 Mathlib 的 `⊗ₖ`，去掉额外的对数压缩依赖与未用的行相等判定。上游为 Lean 4.34.1，Mathlib `d13f23b7`，[Apache-2.0](../output/license/OpenAI)。
* [DeepMind 的 Pauli 基](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/QuantumInformation/PauliBasis.lean) 中 `linearIndependent_pauliNMat`、`normalizedHSInner_eq_sum_pauliNCoeff` 以布尔对为指标。此处推广其系数检验和维数计数，直接用未归一化迹及任意正交族，省掉 Pauli 表与 Majorana 支撑之间的额外双射。上游为 Lean 4.36.0，Mathlib `fc4f59e5`，[Apache-2.0](../output/license/PaperLib)。
* [OpenAI 的矩阵 Parseval](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Analysis/FreeEntropy/MatrixParseval.lean) 使用特定矩阵单位的 Hermitian 组合。[DeepMind 的部分迹](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/TensorProduct/PartialTrace.lean) 使用张量积线性映射，[Qatlib 的协变](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Foundations/PureStateMath/BornBridge/PartialTraceCovariance.lean) 使用 `Fin D` 量子寄存器。三者都需要额外适配 Atlas 字指标。本模块直接使用上面的矩阵对偶公式。
* Qatlib 的 [MajoranaRotation](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Papers/QCatalysis20/MainResults/MajoranaRotation.lean) 处理两生成元平面旋转，[FermionMatchgateConjugation](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Concepts/MpsAdaptation/MpsTransfer/FermionMatchgateConjugation.lean) 处理有限模上的匹配门。这两条线索尚缺本文的完整标架两收缩公式，故继承本工程基于反射的 `IsPinLift`。
* DeepMind 的 [FrameOperator](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/InnerProductSpace/FrameOperator.lean) 以 Hilbert 标架为基础，[PositiveContraction](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/InnerProductSpace/PositiveContraction.lean) 研究已知正算子的支撑投影。实际行族只有上标架界，直接用 Mathlib 的 `rankOne`、`sum_mul_sq_le_sq_mul_sq` 和 `finrank_range_le_card` 组合，不要求可逆性。
* 本地复核记录对照 [SYK 更新](../input/review/syk-update.md)。未定位到可直接引用且匹配完整 Atlas 子系统的现成声明。

## 验证

[ParsevalAudit](../draft/Pending/SYK/ParsevalAudit.lean) 给出完整类型与传递公理检查，[ParsevalChangeAudit](../draft/Pending/SYK/ParsevalChangeAudit.lean) 另查标架变换。均以锁定 Lean 4.37.0-rc1 与 Mathlib `31ce06ea` 为准。

* 2026-12-12 03:38、03:46、03:49 UTC，分别构建通过 ParsevalBasis、ParsevalWord 与 Prefix。对应日志为 `1797046536895576000`、`1797047155241631000` 与 `1797047236683103000`。最后一批的 Parseval 仅在 `Complex.ofReal_nonneg` 名称处报错，现已改用 `Complex.zero_le_real`。同批其余目标的状态另计。
* 截至 03:57 UTC，后续模块仍待主端短编，尚未验收 Parseval 核心与公理。严格遵守 Owner 最新的统一队列，不由子端提交。当前主线 832 行，另有旋转与收缩实现及草稿，统计不含审计。
* 04:02 UTC 增加独立的单列二次型构造 154 行，尚未编译。
