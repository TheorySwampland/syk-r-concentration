# Scope of the Lean evidence · Lean 核验范围

This is an independent source tree for **private review**. It preserves a recorded proof of the bounded-size selection theorem for the actual Gaussian quartic SYK ensemble, plus local and conditional results used in the paper. The one-mode optimal purity exponent, its finite spectral estimates and the vacuum purity lower bound for every fixed mode count are compiled. The general upper-tail theorem and the central-band question have distinct proof obligations.

本目录供独立私阅。实际四次系综的选态定理、单模式最优纯度指数及其有限样本推论、任意固定模式数的真空纯度下界已有编译记录。一般态最优尾率和中心带原题均有额外证明义务。正文中的数学论证可独立阅读。

## Result · 已有记录的结论

The [model](ResearchAtlas/Foundation/SYK.lean) and [observable](ResearchAtlas/Atlas0063SykStrongSubsystemEth/Definition.lean) retain the Jordan–Wigner convention, strictly increasing quadruples, independent standard Gaussian couplings, positive parity, first $m$ spins, and the full trace norm. The Lean index $j\ge0$ corresponds to $k=j+1$ and $N=8k+2=2n$. The [ordered energies](SYK/SimpleEven.lean) in Lean are nonincreasing. Reversing the finite index order gives the convention in the paper. The inverse rotation on disorder in [Orbit](SYK/Orbit.lean) is the same change of variables as using $R^{\mathsf T}$ on columns in the paper.

令 $S(J)$ 为有序正宇称能级的可测指标集。对于每个固定的旋转，$S$ 在四阶外幂作用下几乎处处不变，例外集可以依赖旋转。若 $|S(J)|\le k_N$ 几乎处处成立，$k_N$ 为确定的整数上限，$1\le m<n$ 且 $\varepsilon>0$，则 [`syk_selected_tail`](SYK/Selected.lean) 给出论文式 (7.2)。令 $K_m=2^{2m-1}-1$，有

$$
\Pr_J\left\{\max_{j\in S(J)}
  \|\rho_{j,[m]}-2^{-m}I\|_1>\varepsilon\right\}
 \le 2K_m k_N\exp\left[-\frac{(N-2m+1)\varepsilon^2}{2K_m}\right].
$$

The event in [`Selected.lean`](SYK/Selected.lean) ranges over **all unit vectors** at the selected energies, including ties. A measurable selection must be invariant almost surely for each fixed rotation. The theorem assumes the deterministic cap $k_N$ almost surely. [`syk_selected_tendsto`](SYK/Selected.lean) gives convergence to zero in probability for fixed $m$ and $\log(1+k_N)=o(N)$. The deterministic single-index form is `syk_index_tail`. There is no energy restriction. These statements were built in the original project. The expected-size refinement and growing-$m$ conclusion in the paper go beyond those declarations.

空选集在 `selectedDefect` 中取零。原题的 `worstDefect` 在空带取二。对 $n\le m$ 的有限前缀，这两个定义分别取零与二。将题面的能带选为指标集不消除指数大小的代价。选态定理没有对应的整题 Comparator 接受记录。

## Evidence · 编译与公理记录

The following links pair the original audit entry with the saved output. Counts are the numbers of `#print axioms` results, not counts of all lemmas in a file. The reported dependencies are limited to `propext`, `Classical.choice` and `Quot.sound`. The type listings, including implicit arguments, are in the linked text files.

| Audit entry | Recorded output | Count | Mathematical scope |
| --- | --- | ---: | --- |
| [MomentMeasurementAudit](SYK/MomentMeasurementAudit.lean) | [Measurement](record/MomentMeasurementAudit.txt) | 7 | Square-root Kraus operators, the disturbance bound and conditional-state mean identities. |
| [VacuumAudit](SYK/VacuumAudit.lean) | [Vacuum algebra](record/VacuumAudit.txt) | 17 | Positive-parity vacuum, covariance and the deterministic purity estimate. |
| [PairAudit](SYK/PairAudit.lean) | [Pair events](record/PairAudit.txt) | 12 | The successive-pair lower bound for Haar frames. |
| [VacuumLimitAudit](SYK/VacuumLimitAudit.lean) | [Vacuum limit](record/VacuumLimitAudit.txt) | 3 | Unconditional purity lower bound at fixed mode count and a conditional exact limit. |
| [EmptyBandSecondAudit](SYK/EmptyBandSecondAudit.lean) | [Second moment](record/EmptyBandSecondAudit.txt) | 4 | Mean square of the normalized second spectral moment about one. |
| [QuarticAudit](SYK/QuarticAudit.lean) | [Fourth and sixth moments](record/QuarticAudit.txt) | 11 | Fourth-moment crossing formula, fourth and sixth expectation bounds, and integrability. |
| [SphereOneAudit](SYK/SphereOneAudit.lean) | [One-mode upper estimate](record/SphereOneAudit.txt) | 8 | Spherical cap comparison and the arbitrary-state upper bound for one mode. |
| [PairOneAudit](SYK/PairOneAudit.lean) | [One-mode rate](record/PairOneAudit.txt) | 7 | Vacuum lower bound, sharp one-mode purity exponent, finite spectrum and band inequalities (8.5). |
| [MarginalAudit](SYK/MarginalAudit.lean) | [Marginal](record/MarginalAudit.txt) | 53 | Partial trace, trace norm, spectral events and measurability of the worst defect. |
| [EmptyBandAudit](SYK/EmptyBandAudit.lean) | [Empty band](record/EmptyBandAudit.txt) | 7 | Empty-band probability bound and convergence assuming model moment estimates. |
| [SelectedAudit](SYK/SelectedAudit.lean) | [Selected](record/SelectedAudit.txt) | 13 | Actual ensemble, individual indices and invariant selections. Theorem 7.3 with a deterministic cap. |
| [ConsequenceAudit](SYK/ConsequenceAudit.lean) | [Consequence](record/ConsequenceAudit.txt) | 14 | Mixed-state purity and unconditional finite full-spectrum transfer. Conditional implications for the asymptotic rates. |
| [RotationAudit](SYK/RotationAudit.lean) | [Rotation](record/RotationAudit.txt) | 21 | Spin lift, exterior action with signs, joint measurability and Gaussian invariance. |
| [TransferAudit](SYK/TransferAudit.lean) | [Transfer](record/Transfer.txt) | 17 | Abstract selection, support count, Haar action and implications from probability bounds. |
| [TwoCopyAudit](SYK/TwoCopyAudit.lean) | [Two copies](record/TwoCopy.txt) | 11 | The one-sided estimate used in (5.1), complex form (11.1) and deterministic errors. |
| [ReplacementAudit](SYK/ReplacementAudit.lean) | [Replacement](record/ReplacementAudit.txt) | 3 | Telescoping replacement of a group of columns under explicit error hypotheses. |
| [ResidualAudit](SYK/ResidualAudit.lean) | [Residual](record/ResidualAudit.txt) | 4 | Fixed tests of an ordered word given a directional second moment bound. |
| [AtlasReplacementAudit](SYK/AtlasReplacementAudit.lean) | [Pointwise purity](record/AtlasReplacementAudit.txt) | 4 | A conditional implication for the actual Majoranas from residual tests to a purity cutoff. |

十八份记录共 216 条公理输出。部分摘录明确标示同次构建的其他目标曾失败，只有所列的目标与声明在这里作为证据。编译成功、列出传递公理和 Comparator 接受是三件事。本目录没有原题的证明占位文件，也没有把声明草稿视作已证明定理。

### One mode · 单模式

[`one_mode_haar_rate`](SYK/PairOneRate.lean) proves eventual positivity and the optimal rate $\frac12\log(2-r)$ for $1<r<2$ with no further angular hypothesis. [`one_mode_spectrum_finite` and `one_mode_band_finite`](record/PairOneAudit.txt) give the two inequalities in (8.5). The second one retains an explicit empty-band probability. [`one_mode_band_of_empty`](SYK/PairOneRate.lean) assumes that this probability vanishes.

单模式结论已接到题面中的高斯样本、宇称和局部迹范数。这里验过的是单模式最优纯度指数、真空下界以及上述有限不等式。正文用 Beta 分布给出的有限维精确最坏概率等式，不额外计为已编译的声明。

### Vacuum · 真空纯度下界

For each fixed $m\ge1$, $1<r<2^m$ and $\eta>0$, [`vacuum_lower`](SYK/VacuumLimit.lean) proves that for all sufficiently large $n=N/2$ the all-zero, positive-parity input satisfies

$$
\Pr_U\{D^\Omega(U)>r\}
\ge \exp\!\left(N\left[\tfrac m2\log(2-r^{1/m})-\eta\right]\right).
$$

[`haar_lower`](record/VacuumLimitAudit.txt) supplies `HaarLower m` unconditionally. [`vacuum_rate_of_upper`](SYK/VacuumLimit.lean) still assumes `HaarUpper m` for the exact limit. The Lean proof can use a fixed tolerance on each pair. The simultaneous lower bound for all three observables in Section 6 is a mathematical result of the article.

这项编译结果提供各固定 $m$ 的真空纯度指数下界。仅凭这个方向不能得到极限等式，不能推断同一构造的其余两个观测量已经形式化。论文和重要性说明举出部分已编译的结论，本页逐项说明另附的记录。

### Conditional statement · 条件的保留

* [`fullPurityBad_le_worstAngular`](SYK/Consequence.lean) is unconditional. For $m<n$, the full positive-parity spectral tail at $r$ is at most $2^{n-1}$ times the supremum of the single-state Haar probabilities at $r$.
* [`haar_upper_of_split_and_tilt`](SYK/Consequence.lean) still requires an admissible split of every input and a uniform tilted cutoff on the resulting class. [`haar_extremum_of_bounds`](SYK/Consequence.lean) requires both `HaarUpper` and `HaarLower`. A witness bound does not follow from the upper estimate.
* [`syk_spectrum_of_haar`](SYK/Consequence.lean) uses `HaarUpper`. [`FullSpectrumRate.limsup`](SYK/LogSpectrum.lean) uses the extended logarithm at zero. [`syk_band_of_haar`](SYK/Consequence.lean) also needs `EmptyBandVanishes`. It concludes a positive threshold plus $\varepsilon$, not convergence at every positive threshold.
* [`empty_band_tendsto_of_moments`](SYK/EmptyBand.lean) requires `EmptyBandMoments` eventually. The second, fourth and sixth moment records include the second-moment mean square and expectation inequalities for orders four and six. They do not by themselves supply the fourth-moment mean square hypothesis. This is distinct from the superexponential bound of Lemma 7.4.
* [`purity_le_of_residual_tests`](SYK/AtlasReplacement.lean) is pointwise. The [ordered coefficients](SYK/RawWord.lean) use complex products on nonorthogonal vectors. Equation (11.1) explains why the corresponding tests must be applied to real and imaginary parts. A test on the alternating form alone does not supply these hypotheses.

论文第 2 至 6 节给出测量树、条件球面积分、依样本旋转、两组替换和真空下界的纸面证明。以上条件推论没有在本版中组成无条件的形式化证明。引理 7.4 的超指数空带估计、定理 9.3 的保真度界和定理 10.1 的四次随机下界也不能从这份公理记录中读出。

## Reproduction · 独立复现

Source snapshot `0b2ddb442874361c267fd217415240336ee38740` includes the spectral moments `d2881f39b2c9a13492e9e23546213847905a893d`, the vacuum lower bound `d186288d25910927f80cfaedc657e036e201b588`, the moment implication `c512fe32c8b2ad64b92669c3542cd4300d0afe78`, the one-mode proof `bbf0bda6528a7bfc5fa15697f447905ef6b28359`, the earlier selection result `287c3577424d8fbd22578b6fb9a7fb5898b0a9c7` and transfer result `60b101ad4193d1f0b5f6225ff5a956ff86f2f219`. The 104 Lean modules constitute the union of the eighteen audit entries and their local imports. They retain their original paths and bytes. The [Lake configuration](lakefile.toml) lists these libraries without the original aggregate module or the unused PaperLib library. The [toolchain](lean-toolchain) is Lean `4.37.0-rc1`. The [manifest](lake-manifest.json) pins mathlib `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` and its transitive dependencies. No private repository, package override or pre-existing local cache is needed to resolve the source tree.

The following is an optional build procedure for a fresh, isolated copy with Elan, Git and network access. Run it from this directory. Individual target names may be used separately. The supplied evidence is historical. No Lean build or kernel replay was run when assembling this review copy.

```sh
lake exe cache get
LEAN_NUM_THREADS=1 lake build +SYK.SelectedAudit
LEAN_NUM_THREADS=1 lake build +SYK.ConsequenceAudit
LEAN_NUM_THREADS=1 lake build +SYK.SphereOneAudit +SYK.PairOneAudit
LEAN_NUM_THREADS=1 lake build +SYK.VacuumAudit +SYK.PairAudit +SYK.VacuumLimitAudit
LEAN_NUM_THREADS=1 lake build +SYK.EmptyBandSecondAudit +SYK.QuarticAudit
LEAN_NUM_THREADS=1 lake build +SYK.MarginalAudit +SYK.EmptyBandAudit
LEAN_NUM_THREADS=1 lake build +SYK.RotationAudit +SYK.TransferAudit
LEAN_NUM_THREADS=1 lake build +SYK.MomentMeasurementAudit
LEAN_NUM_THREADS=1 lake build +SYK.TwoCopyAudit +SYK.ReplacementAudit
LEAN_NUM_THREADS=1 lake build +SYK.ResidualAudit +SYK.AtlasReplacementAudit
```

在独立副本的本目录执行上述命令即可分别请求各项构建。首条是取得 mathlib 缓存的常用方式。代码与既有记录来自固定版本，打包时只核了源码、导入关系、许可与记录的对应，未在该副本上运行 Lean。所用上游与权限边界见 [归属说明](../NOTICE.md)。论文与证明的详细对应见 [结论映射](../mapping.md)。
