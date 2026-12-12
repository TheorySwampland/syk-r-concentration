# 倾斜分布与纯度尾率

## 范围

本部分以 [纯度稿](../input/purity.md) 式 (9) 作为好态上的输入，证明式 (2) 中上界所需的分析步骤。另给从 [角度稿](../input/angular.md) 测量分裂的单步估计到坏事件覆盖的两条路线，以及将上界和给定真空事件下界合成最坏单态概率夹逼的步骤。倾斜集中与真空构造由相应的几何模块承担。量子测量和模型化的部分按下文的核验表区分。这里的原态空间和标架空间可随尺寸改变。

## 证明对照

令 $X=\log D$，$K(u)=\log\int e^{uX}\,d\mu$。取 $1\le D\le2^m$，$N$ 是趋于无穷的速度。对 $c>0$，`purityTilt μ D N c` 采用 Mathlib 的指数倾斜，其未归一化密度为 $e^{cNX}=D^{cN}$。所有实参数下的可积性和概率归一性见 [Moment](../output/SYK/Moment.lean)。

* [Moment](../output/SYK/Moment.lean) 中的 `cgf_step_of_purityTilt` 给出有限尺寸公式。若 $a\le b$ 且 $bN$ 倾斜下 $\Pr(D>e^z)\le1/2$，则在该测度下对 $\{X\le z\}$ 用左尾 Chernoff，得到
    $$
    K(bN)\le K(aN)+N(b-a)z+\log2.
    $$
* [MomentRate](../output/SYK/MomentRate.lean) 中的 `PurityMoment.cgf_envelope` 与 `purity_tail_of_tilt` 用有限段比较代替原稿求导积分。令 $c(t)=t/[2(2-t)]$，$P(t)=m c(t)\log t+(m/2)\log(2-t)$。两次应用 $\log x\ge1-1/x$ 给出 $P(t)-P(s)\ge m(c(t)-c(s))\log s$。从 $c=0$ 到 $c(1)=1/2$ 起步，在 $t$ 上取步长至多 $\delta/(m+1)$。单步中取 $z=m\log t+\delta$，用 $\log t-\log s\le t-s$，并吸收常数 $\log2$，归纳得到 $K(c(t)N)\le N(P(t)+3\delta c(t))$。回到原测度用右尾 Chernoff 即得 $\Pr(D>t^m)\le\exp(N[(m/2)\log(2-t)+\eta])$，其中 $\eta>0$ 任意。每个容限只用有限个倾斜参数，对不同参数没有一致收敛要求。
* [MomentUniform](../output/SYK/MomentUniform.lean) 的 `purity_tail_uniform_of_tilt` 使用尺寸和态的依赖和类型及投影拉回的过滤器，原态或好态集合可空。选定阈值 $1<s<t$ 后先固定好态族，再对相应事件取并集。`purity_tail_of_cover` 显式吸收叶数开销和从 $t$ 到 $s$ 的损失。`uniformPurityTail_rpow` 把 $t^m$ 改回原稿的 $r$。
* [MomentTree](../output/SYK/MomentTree.lean) 的 `purity_cover_of_mixture` 由角度稿式 (4) 一致的逐系数误差推出覆盖。若 $|g_j|\le1$，$|g_j-\sum_h w_h f_{hj}|\le\epsilon$，$w_h\ge0$ 且 $\sum_h w_h\le1$，每个叶子的系数平方和至多 $R\ge0$，则 $\sum_j g_j^2\le R+2\#\{j\}\epsilon$。直接用 $2g_j f_{hj}\le g_j^2+f_{hj}^2$ 即可，空集系数同样计入。
* [MomentSplit](../output/SYK/MomentSplit.lean) 的 `PuritySplit.leaf_bound` 从每步分裂直接得到覆盖所需的不等式。记 $E$ 为二次均值向量的模平方，$0\le E\le C$，$D\le B$。坏态每步的两个子态令 $E$ 的条件均值增加至少 $d\ge0$，且 $D$ 至多为子态加权均值加 $e\ge0$。则存在至多 $2^k$ 个好态，若它们的纯度都不超过 $R\ge0$，就有
    $$
    kd\,[D_x-R-ke]\le B(C-E_x).
    $$
    深度零成立。坏态递推时对两个子态的式子加权，右边至多 $B(C-E_x-d)$，左边至少 $kd[D_x-R-(k+1)e]$。再加 $d[D_x-R-(k+1)e]\le dB$ 即得所需。这样无需为测量树的各层选取可测分裂器。`purity_split_of_coefficients` 把每步的逐系数误差转成纯度误差。
* [MomentScale](../output/SYK/MomentScale.lean) 的 `purity_tail_of_variance_split` 使用 $B=2^m$、$C=1/2$、$d=(N^{-1/8})^2/2$、$e=K N^{-1/2}$、$k=\lceil N^{3/8}\rceil$。这里 $K$ 与尺寸无关。分别检查 $kd\to\infty$、$ke\to0$、$k/N\to0$。
* [MomentLimit](../output/SYK/MomentLimit.lean) 的 `supPurityProbability_bounds_rpow` 以每个固定 $\sqrt{t-1}<b<1$ 上的单态下界为前提。令 $b$ 从右侧逼近 $\sqrt{t-1}$，得到先对确定态取概率、再在该尺寸取上确界的指数夹逼。下界保证最终严格正，之后可以使用 [Rate](../output/SYK/Rate.lean) 的 `log_rate_of_exp_sandwich`。
* [MomentGain](../output/SYK/MomentGain.lean) 中的 `measurement_mean_gain` 与 `puritySplit_of_measurement` 给出从条件矩到单步纯度分裂的接口。令 $x,y,z$ 依次为原态和两个子态的二次均值向量，$b$ 是违反方差条件的单位球方向，$\mu=\langle b,x\rangle$，$p=(1+\mu)/2\in(0,1)$。两个带权位移在 $b$ 方向分别为 $V/2$ 和 $-V/2$。用 Cauchy–Schwarz 分别投影，条件增益下界为 $(V/2)^2(1/p+1/(1-p))=V^2/(1-\mu^2)$。只在原均值方向 $x$ 测量扰动，消耗至多 $2\epsilon$，没有随维数增长的分量数。
* [MomentWitness](../draft/Pending/SYK/MomentWitness.lean) 对 $N=2n$ 的尺度处理 $C(2-a)^{mn}$ 的正前因子。取 $a=1+b^2$，即可供 [PairVacuum](../draft/Pending/SYK/PairVacuum.lean) 的真空见证使用。

## 具体测量与矩阵

下列文件的核验状态见末表。

* [MomentKraus](../draft/Pending/SYK/MomentKraus.lean) 令 $M=\sqrt{(I+Q)/2}$。由 $\|Q\|^2\le1/2$ 得 $I/9\preceq M^2\preceq I$，算符单调性给 $M\succeq I/3$，故 $\|I-M\|\le2/3$。令 $C=[M,X]$，恒等式 $2C=(I-M)C+C(I-M)+[M^2,X]$ 给 $\|C\|\le3\|[Q,X]\|/4$。两个分支合计扰动至多 $3\|[Q,X]\|/2$。
* [MomentMeasurement](../draft/Pending/SYK/MomentMeasurement.lean) 使用密度矩阵 $\rho$，实均值为 $\operatorname{Re}\operatorname{Tr}(\rho X)$，后验态为 $M\rho M/p$，另一分支代入 $-Q$。目标依次是正半定、归一化、两个带权位移和全部 Hermitian 测试上的非选择性扰动界。
* [MomentQuadratic](../draft/Pending/SYK/MomentQuadratic.lean)、[MomentCoordinates](../draft/Pending/SYK/MomentCoordinates.lean) 和 [MomentUpper](../draft/Pending/SYK/MomentUpper.lean) 在 $N=2n$ 的实矩阵空间中用 Frobenius 范数。设 $B_a$ 是第 $a$ 行，$e_a$ 是标准基，$T(x,y)=\mathrm i[\gamma(x),\gamma(y)]/2$。则
    $$
    Q(B)=\frac1{\sqrt{2N}}\sum_a T(e_a,B_a)
        =\frac{\mathrm i}{\sqrt N}\sum_{a<b}\frac{B_{ab}-B_{ba}}{\sqrt2}\gamma_a\gamma_b.
    $$
    投影到上三角系数的映射是压缩，反向把 $U_{ab}/\sqrt2$ 放入上三角、负转置放入下三角即为等距右逆。因此全矩阵单位球和原稿上三角单位球产生完全相同的观测量。行三角不等式与 Cauchy–Schwarz 给 $\|Q(B)\|\le\|B\|_F/\sqrt2$。
* [MomentCommutator](../draft/Pending/SYK/MomentCommutator.lean) 与 [MomentObservable](../draft/Pending/SYK/MomentObservable.lean) 用 CAR 先消去单个 $\gamma(v)$，剩下 $B$ 与 $B^{\mathsf T}$ 对 $v$ 的两次收缩，故交换子范数至多 $4\|v\|/\sqrt{2N}$。对另一个单位球内二次观测量的交换子范数至多 $8N^{-1/2}$，对 $2m$ 列中任意一个偶单项式至多 $8mN^{-1/2}$。空集和被宇称平均消除的奇项也包括在内。
* [MomentQuadraticState](../draft/Pending/SYK/MomentQuadraticState.lean) 与 [MomentQuadraticTail](../draft/Pending/SYK/MomentQuadraticTail.lean) 把上述单步界代入 $\delta=N^{-1/8}$ 的方差判据。均值扰动 $12N^{-1/2}$ 使得 $N^{1/4}\ge48$ 时可保证单步增益 $\delta^2/2$。累积纯度误差使用每步 $24m\cdot 2^{2m} N^{-1/2}$。结论 `uniform_purity_tail_of_good_tilt` 的剩余输入是好态上的倾斜集中 `GoodTilt m`。
* [合成草稿](../draft/Moment/MomentAssembly.lean) 将好态的 `UniformResidualFrames` 条件代入 [ResidualCutoff](../draft/Pending/SYK/ResidualCutoff.lean)，再经 [Consequence](../output/SYK/Consequence.lean) 连接最优率、全谱及全带。最优率还需匹配下界 `HaarLower`，全带正常数阈值还需空带消失 `EmptyBandVanishes`。所需好事件另见 [联合测试草稿](../draft/TwoCopy/SYK/GoodTilt.lean)，仅以实际构建和公理检查作为核验依据。
* [投影备选](../draft/Moment/MomentAngularResidual.lean) 及其依赖给出前两槽的协方差与投影额外代价 $2\sqrt k$。[旋转与外幂路线](../draft/Rotation/RotationFullResidual.lean) 有更强的平方界并能直接接入置换符号。

## 上游

* 直接使用锁定的 Mathlib `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` 中 [Measure.tilted](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/MeasureTheory/Measure/Tilted.lean)、[双侧 Chernoff 界](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Probability/Moments/Basic.lean) 和对数、实幂、过滤器引理。
* [MomentTilted](../output/SYK/MomentTilted.lean) 是 [TauCeti 原件](https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Probability/Moments/Tilted.lean)，SHA-256 为 `1d7b6fb23941fb1e63c0ab5b15c9ae7e0700a17e5f8760a726b05492953f7469`。保留原命名空间和版权，只更换模块路径，许可见 [Apache-2.0](../output/license/TauCeti)。直接调用 `TauCeti.cgf_tilted_mul`，两个参数的可积性均在单步比较中证明。
* [PaperLib 的 Gärtner–Ellis](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Probability/LargeDeviations/GartnerEllis.lean) 与 [Tilted](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Probability/LargeDeviations/Tilted.lean) 用于已知极限对数矩或大偏差原理时的变换。本题上界需要从倾斜下单侧集中导出对数矩的上界，未预设极限存在。OpenAI 的 `BenjaminiSchramm` 与 `FirstPassage` 倾斜模块针对特定模型。本次未发现可替换上述解析比较的整条上游定理。
* 量子测量直接采用 Mathlib 的 [算符平方根单调性](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/Order.lean)、[C⋆ 代数的序](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Analysis/CStarAlgebra/ContinuousFunctionalCalculus/Order.lean) 和 [矩阵正序](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Analysis/Matrix/Order.lean)。PaperLib 的 [KrausChannel](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/QuantumInformation/KrausChannel.lean) 与 [POVM](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/QuantumInformation/POVM.lean) 使用线性算子表示，未见本题所需的交换子扰动及条件方差增益。矩阵路线直接接 Atlas 和本单元 CAR。

## 核验

截至 2026-12-12 04:21 UTC，旧锁末批已自然结束，后续按入口中降优先要求仅由主端提交验收。

| 路径 | 范围 | 证据 |
| --- | --- | --- |
| [MomentAudit](../draft/Pending/SYK/MomentAudit.lean) | 自写分析 1,080 行，另有 TauCeti 原件 64 行 | 增量编译已通过 Moment、MomentRate、MomentUniform、MomentLimit、MomentTree、MomentSplit、MomentScale、MomentGain、MomentWitness 及 MomentTilted。批号 `1797046536895576000`、`1797046931189417000`、`1797047393971769000` 分别构建了其中的模块。同批有其他失败，未将整次命令列为通过。MomentWitness 后续只将两个未使用的形参重命名。类型与公理复核仍待主端执行。 |
| [MomentMeasurementAudit](../draft/Pending/SYK/MomentMeasurementAudit.lean) | Kraus 与矩阵后验 | 旧锁编译 Kraus 时仅报告一处纯加法式无法使用 `noncomm_ring`，已改 `abel`，修后未编。矩阵后验未编。 |
| [MomentQuadraticAudit](../draft/Pending/SYK/MomentQuadraticAudit.lean) | 二次族、坐标等价、交换子及应用 | 未编译。先有 Measurement，再接本仓 Rotation 和 Purity。 |
| [draft/Moment](../draft/Moment/) | 872 行，含组合入口及替代证明 | 未编译。文件按 `SYK.<文件名>` 导入。若启用备选路线，先放入项目的 `SYK/` 源目录。 |

整个 `output/SYK/Moment*.lean` 为 2,344 行，扣 64 行原样移植和 102 行检查，净新增 2,178 行。三个检查文件分别列出 22、7 和 11 项类型与公理查询。上述核验分层独立记录。当前不得据此声称无条件一般尺寸最优率或完整 ETH。
