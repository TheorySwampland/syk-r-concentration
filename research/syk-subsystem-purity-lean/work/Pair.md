# 真空标架的概率下界

对应 [angular.md 的真空构造](../input/angular.md#真空态的下界) 和 [purity.md 式 (2) 的下界](../input/purity.md#角度概率)。这里取 $N=2n$。$m$、阈值和误差容限固定后，输入态是 $n$ 个 Jordan–Wigner 自旋全为 false 的正宇称真空，先于随机标架确定。

## 核验范围

2026-12-12 03:49 UTC 左右，单线程增量日志 `1797047236683103000` 第 378 行显示 `✔ [6803/6824] Built SYK.PairFrame (3.3s)`。该批次另有其它模块失败，不能称整批通过。此后本端遵从 Owner 的排队调整，不自行排入编译。`PairFrame` 已编译，其余本页所列模块及公理清单在本次记录时仍待主端核验。2026-12-12 04:01 UTC 时 Pair 系列共 1,037 行，其中 969 行为自写源码和说明，另有 68 行审计入口。后续以主端最新构建与公理记录为准。

| 模块 | 主要声明和证明用途 |
| --- | --- |
| [PairFrame](../output/SYK/PairFrame.lean) | `SYK.Pair.gain` 以右乘不变性和 Tonelli 做事件截面。`small_coordinates` 用有限并集，`cap_mass` 处理非单位投影方向。 |
| [PairOne](../draft/Pending/SYK/PairOne.lean) | `SYK.Pair.one_pair` 给出 $n\ge2$ 的一对列下界，斜像本来就在第一列正交补内。 |
| [PairStep](../draft/Pending/SYK/PairStep.lean) | `projection_loss`、`add_guard`、`add_hit` 保留先前列，依次加入新约束。 |
| [Pair](../draft/Pending/SYK/Pair.lean) | `pair_step`、`pair_probability` 按前缀长度归纳。斜等距 $J$ 可任取，要求 $\langle Jw,w\rangle=0$。 |
| [PairOneVacuum](../draft/Pending/SYK/PairOneVacuum.lean) | `SYK.one_purity_lower` 用真空双线性系数计算一个模式的下界。 |
| [PairVacuum](../draft/Pending/SYK/PairVacuum.lean) | `SYK.vacuum_purity_base` 含固定真空和正前因子。`vacuum_purity_exp_lower` 保留固定真空的指数下界。`vacuum_purity_witness` 接入 `PurityWitnessLower`。 |
| [PairOneRate](../draft/Pending/SYK/PairOneRate.lean) | 单模精确角度率，真实正宇称全谱指数界，含空带项的有限样本上界及假设 `EmptyBandVanishes` 的极限。 |
| [PairBeta](../draft/Pending/SYK/PairBeta.lean) | `Pair.skew_square_law` 给任意 Borel 集的精确 Beta 概率。`one_mode_sup_beta` 结合 [VacuumMaximum](../draft/Pending/SYK/VacuumMaximum.lean) 的有限维随机序比较，得到整个单模尾函数。 |
| [PairAudit](../draft/Pending/SYK/PairAudit.lean)、[PairOneAudit](../draft/Pending/SYK/PairOneAudit.lean)、[PairBetaAudit](../draft/Pending/SYK/PairBetaAudit.lean) | 多对几何、单模极限与有限维等式的独立类型与传递公理命令。待主端按在用的单队列规则检查。 |

短编可先检查 `+SYK.Pair` 的前缀几何部分；`+SYK.PairAudit` 同时依赖 `SYK.Purity`、`SYK.VacuumPair` 和 `SYK.MomentWitness`。本页不把备好的 `#print axioms` 命令当作已取得的审计结果。

## 推导

设 $E$ 为实 $2n$ 维内积空间，$X=(X_i)_{i<2m}$ 是确定的标准正交族，$R$ 在 $O(E)$ 取归一化 Haar，$J$ 为斜对称线性等距自同构。记 $u_j=RX_{2j}$ 和 $v_j=RX_{2j+1}$。对固定 $0<b<a<s<1$ 和 $\delta>0$，要求

$$
b\le a(1-2m\delta),\qquad 2m+3\le n,\qquad
4m\exp(-n\delta^2/2)\le 1/2.
$$

逐对考察事件

$$
|\langle Ju_j,v_j\rangle|\ge b,\qquad
|\langle Ju_j,RX_i\rangle|\le\delta\quad(i<2j).
$$

设先前的未旋转列张成 $K$，新列为 $v\in K^\perp$。在 $K^\perp$ 另取独立正交变换 $S$，再用反射将 $v$ 送到 $S^{-1}v$。该反射固定 $K$，全标架的右乘不变性保证重新抽列后仍为原 Haar 律。对任意原事件 $P$ 和目标事件 $Q$，若每个落在 $P$ 中的旧标架重抽后进入 $Q$ 的概率至少为 $c$，则 $\Pr(Q)\ge c\Pr(P)$。这一步用可测的柱事件，不需要把随样本选择的投影方向做成可测映射。

* **第一列。** 固定先前列后，测试方向 $R^{-1}J^{-1}RX_i$ 的投影范数至多 $1$。余维至少 $n$。球面双侧尾界与有限并集给出失败概率至多 $4m\exp(-n\delta^2/2)$。
* **第二列。** 现在 $K$ 已包含配对的第一列。$R^{-1}Ju_j$ 在每个先前坐标的投影绝对值至多 $\delta$，在 $X_{2j}$ 的投影正好为零。三角不等式给出其在 $K^\perp$ 内的投影范数至少 $1-2m\delta$。在该投影的单位方向取坐标绝对值属于 $(a,s)$ 的事件。若余维 $3\le d\le2n$，则该事件的条件概率至少为 $(s^2-a^2)(1-s^2)^{d/2}/2\ge(s^2-a^2)(1-s^2)^n/2$。
* **合并。** 逐次应用截面不等式，所有条件同时成立的概率至少为 $((s^2-a^2)/4)^m(1-s^2)^{mn}$。整个计算没有假设不同列独立。

真空态的 [确定性估计](../output/SYK/VacuumPair.lean) 只取成对支撑，给出 $D\ge(1+b^2)^m-C_m\delta$，不需对新配对的第二列附加早期坐标条件。对 $1<t<r<2$ 取 $s=\sqrt{r-1}$ 并令 $\sqrt{t-1}<b<a<s$。选 $\delta$ 使投影条件成立且 $(1+b^2)^m-C_m\delta>t^m$。对固定 $m$，这使 $\Pr(D>t^m)$ 最终至少为 $C(2-r)^{mn}$，其中 $C>0$ 与 $n$ 无关。随后令 $r$ 从上方趋于 $t$。所得每 Majorana 的对数下界为 $\tfrac m2\log(2-t)$。严格超阈值由正余量保证。

## 单模推论

在 $n\ge 2$ 时，真空的 $D-1$ 条件于首列精确服从 $\operatorname{Beta}(1/2,n-1)$。因为 $Ju_0$ 在首列的正交补中已经是单位向量，其坐标平方是 $2n-1$ 维欧氏空间的球面坐标平方。任意态只能缩短同一坐标的测试向量，故对每个实数 $r$，所有混态中最大的单模尾概率恰为该 Beta 律在 $(r-1,\infty)$ 上的质量。此结论保留严格不等号。它进一步给出任意态一致的单模角度率 $\tfrac12\log(2-r)$，$1<r<2$。

[PairOneRate](../draft/Pending/SYK/PairOneRate.lean) 的角度极限直接使用 [SphereOne](../draft/Pending/SYK/SphereOne.lean) 和单对区间下界；有限维 Beta 等式单独成支。对 $N=8k+2$、$n=N/2$，取 $1\le r<2$ 和 $0\le u<1$，候选有限样本界为

$$
\begin{aligned}
\Pr\{\text{全正宇称谱存在纯度}>r\}
  &\le [2(2-r)]^{n-1},\\
\Pr\{\Delta_{N,1}>u\}
  &\le \Pr\{\mathcal E_N=\varnothing\}+[2(1-u^2)]^{n-1}.
\end{aligned}
$$

第二行是说在原题约定下，空带仍单列失败一次。只有另证空带概率趋零后，才能对 $u=1/\sqrt2+\varepsilon$ 得到所需的正常数界。

## English statement

For fixed $m\ge1$, $1<t<2$, and $\eta>0$, the positive-parity Jordan–Wigner vacuum has, for all sufficiently large $n$, Haar-frame probability at least $\exp\{2n[(m/2)\log(2-t)-\eta]\}$ of normalized reduced purity strictly larger than $t^m$. The argument resamples one column at a time. A new pair costs a factor at least $(s^2-a^2)(1-s^2)^n/4$ for any fixed $\sqrt{t-1}<b<a<s<1$ and a sufficiently small fixed tolerance. The vacuum is a witness for the worst single-state probability. This construction makes no claim that the vacuum occurs as a selected SYK eigenstate. At one mode the candidate exact finite-size tail is the upper tail of a beta distribution with parameters $1/2$ and $n-1$, evaluated at $r-1$. The finite-size formula and the multi-pair induction are pending compilation.

## 复用

* 配置沿用本单元的 Lean 4.37.0-rc1 和 Mathlib `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`。使用 `OrthonormalBasis.span`、`orthogonalProjectionOnto_apply_eq_sum`、`starProjection_orthogonal_val`、正规化以及实概率积分。直接引用 [SphereFrame](../output/SYK/SphereFrame.lean)、[SphereHaar](../output/SYK/SphereHaar.lean)、[SphereBeta](../output/SYK/SphereBeta.lean) 与 [Haar](../output/SYK/Haar.lean)。这几项的外部依赖与 Apache-2.0 许可沿用单元记录。
* 另读取 Google DeepMind PaperLib `6fbdced1be1cb1154052f19f5ca64052e32dc819` 的 [HaarMeasure](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Probability/HaarFactorization/HaarMeasure.lean)、[StiefelConcentration](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/MeasureTheory/Geometric/StiefelConcentration.lean) 和 [HaarOrthogonalMinors](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Probability/RandomMatrix/HaarOrthogonalMinors.lean) 中的导入和声明。涉及高斯首列分解、矩阵标架和子式平均，未发现直接覆盖上述带条件成对下界的声明。这里仅复用本单元的反射和球面测度接口，未从这三份源码抄入证明。
