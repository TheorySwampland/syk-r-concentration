# Scope of the Lean evidence · Lean 核验范围

The [public import](SYK.lean) and the [audit that imports it alone](SYK/DeliveryAudit.lean) are fixed at `4d1de96db67f5b2de3bd6b906a8a253f723b0650`. The [saved output](record/DeliveryAudit.txt) gives the full types of twenty declarations and the transitive axiom list for each. The recorded dependencies are `propext`, `Classical.choice` and `Quot.sound`. These are historical incremental build results. No Lean build, independent kernel replay or Comparator run was performed when assembling this review edition.

本版记录已覆盖任意混态纯度的最优指数、正宇称真空达到相同指数、实际四次系综的全谱纯度上界和闭带迹范数正常数界。它们均无待补的方差、倾斜或空带假设。**第 63 题要求的全带偏差趋零仍然开放。** 这些声明没有对应的 Comparator 验收记录。

## Declaration · 交付声明

Names below are relative to the `SYK` namespace. Each row links the defining module and the corresponding more specialized audit. All twenty names also occur together in the [single-import record](record/DeliveryAudit.txt).

| Source | Declaration | Scope and record |
| --- | --- | --- |
| [GoodTilt](SYK/GoodTilt.lean) | `Tilt.haar_purity_upper` | [Uniform upper bound](record/GoodTiltAudit.txt) for every density matrix at every sufficiently large dimension. |
| [VacuumLimit](SYK/VacuumLimit.lean) | `vacuum_lower` | [Matching lower bound](record/VacuumLimitAudit.txt) for the positive-parity all-zero state. |
| [Result](SYK/Result.lean) | `haar_purity_extremum`, `vacuum_purity_rate` | [Both logarithmic limits](record/ResultAudit.txt), including eventual positivity. |
| [Physical](SYK/Physical.lean) | `haar_purity_trace_limit` | [Matrix formulation](record/PhysicalAudit.txt) with the state space, parity average and partial trace. |
| [Result](SYK/Result.lean) | `syk_full_spectrum_rate`, `syk_full_spectrum_purity` | [Eventual exponential bound and extended-real upper limit](record/ResultAudit.txt) for the positive-parity spectrum. |
| [Physical](SYK/Physical.lean) | `syk_full_spectrum_sup` | [Supremum over all positive-parity unit eigenvectors](record/PhysicalAudit.txt) with the marginal on the first $m$ spins displayed. |
| [EmptyBandLimit](SYK/EmptyBandLimit.lean) | `empty_band_vanishes` | [Empty-band probability tends to zero](record/EmptyBandLimitAudit.txt) for the actual coupling law. |
| [Result](SYK/Result.lean) | `syk_central_band_bound`, `syk_central_band_constant` | [Closed-band trace-norm threshold](record/ResultAudit.txt) and its strict bounds between zero and one. |
| [Selected](SYK/Selected.lean) | `syk_selected_tail`, `syk_selected_tendsto` | [Finite tail and convergence](record/SelectedAudit.txt) with an almost-sure deterministic cap. |
| [SelectionGrowth](SYK/SelectionGrowth.lean) | `syk_selected_growth` | [Random selection size controlled in probability](record/SelectionGrowthAudit.txt) for fixed mode count. |
| [SelectionEndpoint](SYK/SelectionEndpoint.lean) | `syk_selected_quantile`, `band_exceedance_iff_selection` | [Finite quantile and exact empty-band correction](record/SelectionEndpointAudit.txt). |
| [BandFinite](SYK/BandFinite.lean) | `syk_band_finite`, `one_mode_central_band` | [Finite probability bound and one-mode limit](record/BandFiniteAudit.txt). |
| [PairBeta](SYK/PairBeta.lean) | `one_mode_sup_beta` | [Exact one-mode beta tail](record/PairBetaAudit.txt) for $n\ge2$ and every real threshold. |
| [Band](SYK/Band.lean) | `measurable_worstDefect` | [Measurability of the central-band defect](record/MarginalAudit.txt), retaining eigenspaces at ties. |

## Purity · 任意态纯度

For fixed $m\ge1$, $1<r<2^m$ and $N=2n$, let $D=2^m\operatorname{Tr}(\rho_U^2)$. The [state and frame definitions](SYK/Purity.lean) use all positive semidefinite trace-one matrices and Haar measure on the orthogonal group. When $m<n$, the first $2m$ columns have the uniform frame law in the paper. The [physical formulation](SYK/Physical.lean) proves existence of a spin implementation and equality of the purity for **any** such implementation, without assuming that the choice of the implementing unitary is measurable. Parity averaging precedes the rotation and partial trace. At each size the input is fixed before the frame is drawn.

$$
\lim_{n\to\infty}\frac{\log\sup_\omega\Pr_U\{D^\omega>r\}}{2n}
=\lim_{n\to\infty}\frac{\log\Pr_U\{D^\Omega>r\}}{2n}
=\frac m2\log(2-r^{1/m}).
$$

The earlier [measurement reduction](SYK/MomentUpper.lean) has an explicit `GoodTilt m` premise. [`Tilt.goodTilt`](SYK/GoodTilt.lean) now proves it for every $m\ge1$. The proof uses the [one-column estimate](record/TiltBoundAudit.txt), [two-slot remainder](record/RotationResidualAudit.txt), [paired tests](record/TiltPairAudit.txt), [finite cover](record/AdaptiveAudit.txt) and [two-copy estimate](record/TwoCopyAudit.txt). It uses ordered complex words as in (11.1). A finite list of bases controls the two small matrices. The complementary index sets can have different sizes. The calculation requires no polar completion of the two groups.

对于纯度，这条编译过的论证已从条件推论走到无条件结论。它与正文的证明共享关键估计，具体替换步骤有别。第 4 节为同时处理三个观测量而选等长的两组并分别补齐标架。不能把纯度结论延伸为另外两项多模式指数或同一标架交、并事件已有形式化证明。

For $m=1$ the [vacuum attains the finite-dimensional supremum](record/VacuumMaximumAudit.txt). For $n\ge2$ its value at $r$ is the mass of $(r-1,\infty)$ under $\operatorname{Beta}(1/2,n-1)$. The two finite inequalities in (8.5) have their [own recorded declarations](record/PairOneAudit.txt). For general $m$ the vacuum result is equality of exponents.

## Spectrum and band · 全谱与闭带

The [model](ResearchAtlas/Foundation/SYK.lean) and [observable](ResearchAtlas/Atlas0063SykStrongSubsystemEth/Definition.lean) retain the increasing quadruples of independent standard real Gaussians, Jordan–Wigner convention, positive parity, the same first $m$ spins and the trace norm without a factor of one half. Here $j\ge0$ corresponds to $k=j+1$ and $N=8k+2=2n$. The full-spectrum event tests every positive-parity unit eigenvector at every energy. Equation (8.2) is an **upper** exponent with the additive term $(\log 2)/2$. The extended logarithm retains zero-probability events. There is no matching lower bound for actual SYK eigenstates.

For $N\ge64$, $M=\binom N4$ and $u>0$, [`empty_band_finite`](SYK/EmptyBandLimit.lean) gives

$$
\Pr_J\{\text{no positive-parity eigenstate in }[-1,1]\}
\le \frac{2}{M u^2}+\frac{960}{M}+15u.
$$

With $u=M^{-1/3}$ this tends to zero. The [quartic crossing sign](record/MajoranaOverlapAudit.txt), the [second moment](record/EmptyBandSecondAudit.txt), the [fourth and sixth moments](record/QuarticAudit.txt) and the [fourth-trace variance](record/EmptyBandLimitAudit.txt) are recorded separately. For the original closed band, including all unit vectors at ties and the empty-band value $2$, the compiled result is

$$
\Pr_J\{\Delta_{N,m}>P_m+\varepsilon\}\longrightarrow0,\qquad
P_m=\sqrt{(2-2^{-1/m})^m-1}\in(0,1),\qquad \varepsilon>0.
$$

空带概率趋零已足以推出上式。正文引理 7.4 另证带内谱质量小于 $1/8$ 的超指数界，以保留式 (8.1) 的概率指数。该引理的强形式、式 (8.1) 的联合事件以及重要性说明中带内迹范数概率的指数界均按纸面证明列示。

## Selection · 选态

Let $S(J)$ be a measurable set of ordered positive-parity spectral indices. For each fixed $R\in SO(N)$ the selection must be invariant almost surely under the induced rotation of the couplings. The null set may depend on $R$. The [ordered energies](SYK/SimpleEven.lean) are nonincreasing in Lean, the reverse of the paper's order. Reversing the indices is a fixed permutation. The inverse action on disorder in [Orbit](SYK/Orbit.lean) gives the same change of variables as $R^{\mathsf T}$ on columns in the paper.

对每个入选能量，取其全部单位本征向量的迹范数偏差的上确界，记为 $X_S$，空选集取零。对 $1\le m<n$ 且几乎处处有确定的基数上限 $k_N$，式 (7.2) 及反解的式 (7.3) 均有编译记录。把窗内能量全部选入时，还须单列空带罚值。对于 $t\ge0$，[精确事件关系](SYK/SelectionEndpoint.lean) 为

$$
\{\Delta_{N,m}>t\}
=\{X_{[-1,1]}>t\}\ \cup\
\{\mathcal E_N=\varnothing,\ t<2\}.
$$

For fixed $m\ge1$ and $s\ge0$, the compiled interpolation in Section 11 allows a random selection size satisfying the following growth condition.

$$
\left[\forall\eta>0,\quad\Pr_J\{\# S>e^{(s+\eta)N}\}\to0\right]
\quad\Longrightarrow\quad
\Pr_J\left\{X_S>\sqrt{(2-e^{-2s/m})^m-1}+\varepsilon\right\}\to0
\quad(\varepsilon>0).
$$

At $s=0$ the maximum vanishes in probability. At $s=(\log 2)/2$ the entire sector meets the size condition. Markov's inequality gives the premise from the expected-size assumption in Section 11. The direct finite estimate with expected cardinality in Theorem 7.3, the growing-mode and fidelity bounds in Section 9 and the quartic lower bound in Section 10 have mathematical proofs in the paper and are outside the archived build claims.

## Record · 证据索引

The [original build log](record/Delivery.log), [module fingerprints](record/Module.tsv), [transcript index](record/Receipt.tsv) and [axiom index](record/Axiom.tsv) are archived at `ea19aa576e2ff05208a429976b9283c427ab7a24`. The proof sources, configuration and twenty-declaration transcript are byte-identical to the mathematical revision above. The log records a successful incremental build with linter and deprecation warnings. Only the final audit has its entire original build log in this copy. The other entries retain their own output and the fingerprint of the originating log.

全部 46 份摘录共记录 595 次类型查询和 588 次传递公理查询，后者涉及 562 个不同声明。主入口的 20 项已包括在内。六个早期目标的记录保留了同批其他目标曾失败的标注。索引版按原始日志中的消息边界截取各模块的输出，避免拼入相邻模块的续行。离线校验脚本只比对这些存档内容。

## Reproduction · 独立复现

The [toolchain](lean-toolchain) is Lean `4.37.0-rc1`. The [Lake configuration](lakefile.toml) and [manifest](lake-manifest.json) pin mathlib `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` and its dependencies. The import closure of `SYK` contains 131 local modules, including the entry itself, the two model files and seven TauCeti modules. The 46 additional audit modules are separate. No audit or challenge module is imported by `SYK`. The [dependency list](Dependency.md) and [source and licence notice](../NOTICE.md) give the origins and terms.

For an optional independent build in a fresh copy with Elan, Git and network access, run the following from this directory. The final command requests the single audit module which imports `SYK`. No private repository or package override is required.

```sh
lake exe cache get
LEAN_NUM_THREADS=1 lake build +SYK.DeliveryAudit
```

上述命令供持有独立副本的审阅者选用。打包时没有在匿名副本中重新构建 Lean，也没有独立重放内核或 Comparator。正文、证明方法和形式化边界详见[映射](../mapping.md)。
