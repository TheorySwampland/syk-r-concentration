# 主定理与原稿对照

证明固定在 `4d1de96db67f5b2de3bd6b906a8a253f723b0650`。从 [SYK](../output/SYK.lean) 单独导入，实际 [交付查询](../output/SYK/DeliveryAudit.lean) 给出 [20 条完整 Lean 类型和传递公理](audit/DeliveryAudit.txt)。全部只列 `propext`、`Classical.choice` 和 `Quot.sound`。下文列出同一组声明的可读形式，统一省去 `SYK.` 前缀，补全四处节变量，无隐藏类型类或系统尺寸假设。`∂μ` 表示按测度 $\mu$，`μ.real` 为实数概率，`μ` 本身在非负扩充实数中取值。`atTop` 表示沿自然数趋于无穷。

**范围。** [纯度稿](../input/purity.md) 的 (2) 是任意态角度概率的等式。(25) 是真实四次 SYK 所有正宇称本征态的上界。(1) 给闭带迹范数缺陷一个严格介于零与一之间的阈值。后两条没有匹配下界。完整 [Atlas 目标](../input/atlas/Challenge.lean.txt) 要求每个正阈值都成立，仍未证明。

## Haar 最优尾率

令 $N=2n$。每个 $n$ 可重新选取任意输入态，且须先固定态再取概率。写 $P$ 为宇称，$R$ 为独立抽取的正交变换，$U_R$ 为其自旋实现。对 $m\le n$ 置

$$
 \rho_R=\operatorname{Tr}_{m+1,\ldots,n}
   \left[U_R^\dagger\frac{\rho+P\rho P}{2}U_R\right],\qquad
 D_\rho(R)=2^m\operatorname{Tr}(\rho_R^2),\qquad
 p_n^*(r)=\sup_{\rho\succeq0,\operatorname{Tr}\rho=1}\Pr_R(D_\rho(R)>r).
$$

* [`Density n`](../output/SYK/Purity.lean) 是以 $n$ 位布尔字为行列的半正定复矩阵，迹为一。未假设输入是纯态、宇称本征态或高斯态。`Frame n` 是 $\mathbb R^{2n}$ 的线性等距自同构，`frameLaw n` 是 $O(2n)$ 上的归一化 Haar 测度。首 $2m$ 列给出所需标架。
* `samplePurity` 在 $m\le n$ 时等于全部偶次 Clifford 系数的平方和，含空项 $1$。在 $m>n$ 时取 $1$。`worstAngular` 是上述 $p_n^*$。[`vacuumProbability`](../output/SYK/VacuumLimit.lean) 固定同一计算基的全零正宇称纯态。两个概率最终都严格为正。
* [`IsPinLift R U`](../output/SYK/SpinLift.lean) 指 $U$ 酉、$UP=\det(R)PU$ 及 $U\gamma(v)=\gamma(Rv)U$。`SpinImplementation` 对所有 $n,R$ 指定矩阵。[`exists_spin_implementation`、`tracePurity_eq`、`continuous_tracePurity`](../output/SYK/Physical.lean) 依次给出存在性、`tracePurity` 与 `samplePurity` 的逐点等式和纯度的连续性。酉实现本身无需可测。`haar_purity_trace_limit` 中的 `hU` 可直接用存在定理供给。

[主定理](../output/SYK/Result.lean) 同时说明真空达到相同的指数。一般 $m$ 未声称真空在每个有限尺寸都达到上确界。

```lean
theorem haar_purity_extremum (m : ℕ) (hm : 1 ≤ m) (r : ℝ)
    (hr : 1 < r) (hr' : r < (2 : ℝ)^m) :
    (∀ᶠ n in atTop, 0 < worstAngular m n r) ∧
    Tendsto (fun n => log (worstAngular m n r) / (2 * (n : ℝ))) atTop
      (𝓝 ((m : ℝ) / 2 * log (2 - r ^ (1 / (m : ℝ)))))

theorem vacuum_purity_rate (m : ℕ) (hm : 1 ≤ m) (r : ℝ)
    (hr : 1 < r) (hr' : r < (2 : ℝ)^m) :
    (∀ᶠ n in atTop, 0 < vacuumProbability m n r) ∧
    Tendsto (fun n => log (vacuumProbability m n r) / (2 * (n : ℝ))) atTop
      (𝓝 ((m : ℝ) / 2 * log (2 - r ^ (1 / (m : ℝ)))))
```

[上界](../output/SYK/GoodTilt.lean) 对所有态使用同一个起始尺寸。[下界](../output/SYK/VacuumLimit.lean) 使用显式真空。两者都保留任意 $\eta>0$。

```lean
theorem Tilt.haar_purity_upper (m : ℕ) (hm : 1 ≤ m)
    {r η : ℝ} (hr : 1 < r) (hr' : r < (2 : ℝ)^m) (hη : 0 < η) :
    ∀ᶠ n in atTop, ∀ ρ : Density n,
      (frameLaw n).real {R | r < samplePurity m n ρ R} ≤
        Real.exp (2 * (n : ℝ) * ((m : ℝ)/2 * Real.log (2 - r ^ (1/(m : ℝ))) + η))

theorem vacuum_lower {m : ℕ} (hm : 1 ≤ m) {r : ℝ} (hr : 1 < r) (hr' : r < (2 : ℝ)^m)
    {η : ℝ} (hη : 0 < η) :
    ∀ᶠ n : ℕ in atTop, exp (2 * (n : ℝ) *
        ((m : ℝ)/2 * log (2 - r ^ (1 / (m : ℝ))) - η)) ≤ vacuumProbability m n r
```

[物理矩阵形式](audit/PhysicalAudit.txt) 直接展示态空间与概率上确界的顺序。[单模精确律](audit/PairBetaAudit.txt) 对每个 $n\ge2$、每个实阈值给出 $\operatorname{Beta}(1/2,n-1)$ 的严格上尾。另有 [`vacuum_attains_one_purity`](audit/VacuumMaximumAudit.txt) 对 $n\ge1$ 证明有限尺寸可达。

```lean
theorem haar_purity_trace_limit (m : ℕ) (hm : 1 ≤ m) (r : ℝ)
    (hr : 1 < r) (hr' : r < (2 : ℝ)^m) (U : SpinImplementation)
    (hU : ∀ n R, IsPinLift R (U n R)) :
    let p := fun n : ℕ => sSup (Set.range fun ρ :
      {A : Matrix (Spin n) (Spin n) ℂ // A.PosSemidef ∧ A.trace = 1} =>
        (orthogonalHaar (V n)).real {R | r < tracePurity U m n ρ R})
    (∀ᶠ n in atTop, 0 < p n) ∧
      Tendsto (fun n => log (p n) / (2 * (n : ℝ))) atTop
        (𝓝 ((m : ℝ) / 2 * log (2 - r ^ (1 / (m : ℝ)))))

theorem one_mode_sup_beta {n : ℕ} (hn : 2 ≤ n) (r : ℝ) :
    supPurityProbability (frameLaw n) (samplePurity 1 n) r =
      (betaMeasure (1/2) ((n:ℝ)-1)).real (Set.Ioi (r-1))
```

## 真实全谱

[原模型](../output/ResearchAtlas/Foundation/SYK.lean) 取 `spinCount j` 为 $n=4(j+1)+1$，`speed j` 为 $N=2n$。`Quartet n` 是从四个位置到 $N$ 根 Majorana 轴的严格递增映射。`couplingLaw n` 是各四元组独立的标准实高斯乘积律。按题面 Jordan–Wigner 次序取

$$
 H=-\binom N4^{-1/2}\sum_{a<b<c<e}J_{abce}\gamma_a\gamma_b\gamma_c\gamma_e.
$$

[`allStates n J`](../output/SYK/Band.lean) 是样本 $J$ 的全部单位正宇称本征向量，不限能量。退化时保留整个本征空间单位球面。`localPurity` 用 [原偏迹](../output/ResearchAtlas/Atlas0063SykStrongSubsystemEth/Definition.lean) 计算前 $m$ 个自旋的 $2^m\operatorname{Tr}\rho^2$。`fullPurityBad` 指 $m<n$ 且存在这样的向量严格超阈，$n\le m$ 时为空事件。`measurableSet_fullPurityBad` 证明可测。最后的概率只有原样本 $J$ 一个随机输入。

[`FullSpectrumRate m`](../output/SYK/BandLimit.lean) 是每个 $1<t<2$ 在阈值 $t^m$ 的 [`ExpUpper`](../output/SYK/Rate.lean)。即对每个 $\eta>0$，充分大 $j$ 时概率至多

$$
 \exp\!\left[N\left(\frac{\log 2}2+\frac m2\log(2-t)+\eta\right)\right].
$$

相应的上极限用 `ENNReal.log` 后在 `EReal` 比较，空事件贡献 $-\infty$。取 $r=t^m$。有限尺寸并集损失恰用正宇称维数 $2^{n-1}$ 作上界，见 [转移](Orbit.md)。末条展开了原模型的全部本征向量条件及上确界。

```lean
theorem syk_full_spectrum_rate (m : ℕ) (hm : 1 ≤ m) : FullSpectrumRate m

theorem syk_full_spectrum_purity (m : ℕ) (hm : 1 ≤ m) (r : ℝ)
    (hr : 1 < r) (hr' : r < (2 : ℝ)^m) :
    Filter.limsup (fun j => ((speed j)⁻¹ : ℝ) * ENNReal.log
      (couplingLaw (spinCount j) (fullPurityBad m (spinCount j) r))) atTop ≤
        ((log 2 / 2 + (m : ℝ) / 2 * log (2 - r ^ (1 / (m : ℝ))) : ℝ) : EReal)

theorem syk_full_spectrum_sup (m : ℕ) (hm : 1 ≤ m) (r : ℝ)
    (hr : 1 < r) (hr' : r < (2 : ℝ)^m) :
    Filter.limsup (fun j =>
      let n := spinCount j
      ((2 * (n : ℝ))⁻¹ : ℝ) * ENNReal.log (couplingLaw n
        {J | ∃ h : m < n, r < sSup
          ((fun ψ => (2 : ℝ)^m * ((marginal m n h.le ψ) * (marginal m n h.le ψ)).trace.re) ''
            {ψ | (∑ w, Complex.normSq (ψ w)) = 1 ∧
              (∀ w, (∏ i, zSign (w i)) * ψ w = ψ w) ∧
              ∃ E : ℝ, (hamiltonian n J).mulVec ψ = (E : ℂ) • ψ})})) atTop ≤
        ((log 2 / 2 + (m : ℝ) / 2 * log (2 - r ^ (1 / (m : ℝ))) : ℝ) : EReal)
```

## 闭带

[原定义](../output/ResearchAtlas/Atlas0063SykStrongSubsystemEth/Definition.lean) 中 `bandStates` 限制能量在闭区间 $[-1,1]$。`defect` 是首 $m$ 个自旋的约化态减去 $2^{-m}I$ 后的奇异值之和，没有额外的 $1/2$。`worstDefect` 取带内所有单位正宇称本征向量的上确界，空带取 $2$，$n\le m$ 的有限前缀也取 $2$。[`EmptyBandVanishes`](../output/SYK/BandLimit.lean) 精确表示空带概率趋零。[独立矩估计](EmptyBand.md) 已从真实耦合律推出该命题。

```lean
theorem measurable_worstDefect (m n : ℕ) : Measurable (worstDefect m n)

theorem empty_band_vanishes : EmptyBandVanishes

theorem syk_central_band_bound (m : ℕ) (hm : 1 ≤ m) (ε : ℝ) (hε : 0 < ε) :
    Tendsto (fun j => couplingLaw (spinCount j)
      {J | worstDefect m (spinCount j) J >
        √((2 - (2 : ℝ) ^ (-(m : ℝ)⁻¹)) ^ m - 1) + ε}) atTop (𝓝 0)

theorem syk_central_band_constant (m : ℕ) (hm : 1 ≤ m) :
    0 < √((2 - (2 : ℝ) ^ (-(m : ℝ)⁻¹)) ^ m - 1) ∧
      √((2 - (2 : ℝ) ^ (-(m : ℝ)⁻¹)) ^ m - 1) < 1
```

[有限尺寸界](../output/SYK/BandFinite.lean) 以 $M=\binom{N}{4}$ 计数。$u$ 是任意正实数，$t$ 是非负迹范数缺陷阈值。前三项控制空带，末项控制全谱。单模渐近结论也经独立有限界得到。

```lean
theorem syk_band_finite (m j : ℕ) (h : m < spinCount j) (hn : 64 ≤ 2 * spinCount j)
    {u t : ℝ} (hu : 0 < u) (ht : 0 ≤ t) :
    let n := spinCount j
    let M : ℝ := (2*n).choose 4
    (couplingLaw n).real {J | worstDefect m n J > t} ≤
      (2 / M) / u^2 + 4 * (240 / M) + u * 15 +
        (2 : ℝ) ^ (n - 1) * worstAngular m n (t^2 + 1)

theorem one_mode_central_band {ε : ℝ} (hε : 0 < ε) :
    Tendsto (fun j => couplingLaw (spinCount j)
      {J | worstDefect 1 (spinCount j) J > √((1 : ℝ)/2) + ε}) atTop (𝓝 0)
```

## 选态

[旧定理](Selected.md) 及 [规模插值](Growth.md) 使用同一 `couplingLaw`。`Disorder n` 为四元组到实数的函数。`Level n` 按非增序编号，重数计入。`MeasurableSelection` 要求每个序号入选的事件可测。`RotationInvariant` 要求对每个固定的 $R\in SO(N)$，选集在耦合的 $\wedge^4R$ 作用下几乎处处不变，例外集可以依 $R$ 改变。`selectedDefect` 取所有入选能量的全部单位本征向量上的最大缺陷，空选集和 $n\le m$ 取零。`measurable_selectedDefect` 证明其可测。

* `K m` 为 $2^{2m-1}-1$。`SubexponentialSize k` 为 $\log(1+k_j)/N_j\to0$。有限界与旧次指数结果要求几乎处处的确定性基数上界。
* [`SizeRate S a`](../output/SYK/SelectionGrowth.lean) 为对每个 $\eta>0$ 都有 $\Pr(|S_j|>e^{(a+\eta)N_j})\to0$。这允许例外样本。取 $a=0$ 得依概率次指数选集的趋零结论。取 $a=(\log2)/2$ 时规模条件自动成立。
* `energyWindow` 取能量落在指定集合内的全部谱序。最后一条 [事件等价](../output/SYK/SelectionEndpoint.lean) 显示切换到闭带必须保留空带罚项。

```lean
theorem syk_selected_tail {m : ℕ} (j : ℕ) (hm : 1 ≤ m) (h : m < spinCount j)
    (S : Disorder (spinCount j) → Finset (Level (spinCount j)))
    (hs : MeasurableSelection S) (hi : RotationInvariant S)
    {k : ℕ} (hk : ∀ᵐ J ∂couplingLaw (spinCount j), (S J).card ≤ k)
    {ε : ℝ} (hε : 0 < ε) :
    (couplingLaw (spinCount j)).real
        {J | selectedDefect m (spinCount j) S J > ε} ≤
      2 * (K m : ℝ) * k * exp (-((speed j - 2 * m + 1) * ε ^ 2) / (2 * K m))

theorem syk_selected_tendsto (m : ℕ) (hm : 1 ≤ m)
    (S : ∀ j, Disorder (spinCount j) → Finset (Level (spinCount j)))
    (hs : ∀ j, MeasurableSelection (S j)) (hi : ∀ j, RotationInvariant (S j))
    (k : ℕ → ℕ) (hk : ∀ j, ∀ᵐ J ∂couplingLaw (spinCount j), (S j J).card ≤ k j)
    (hg : SubexponentialSize k) (ε : ℝ) (hε : 0 < ε) :
    Tendsto (fun j => couplingLaw (spinCount j)
      {J | selectedDefect m (spinCount j) (S j) J > ε}) atTop (𝓝 0)

theorem syk_selected_quantile {m : ℕ} (j : ℕ) (hm : 1 ≤ m) (h : m < spinCount j)
    (S : Disorder (spinCount j) → Finset (Level (spinCount j)))
    (hs : MeasurableSelection S) (hi : RotationInvariant S)
    {k : ℕ} (hk : ∀ᵐ J ∂couplingLaw (spinCount j), (S J).card ≤ k)
    {t : ℝ} (ht : 0 < t) :
    (couplingLaw (spinCount j)).real
        {J | selectedDefect m (spinCount j) S J >
          √(2 * (K m : ℝ) / (speed j - 2*m + 1) *
            (log (2 * (K m : ℝ) * (max 1 k : ℕ)) + t))} ≤ exp (-t)

theorem syk_selected_growth (m : ℕ) (hm : 1 ≤ m)
    (S : ∀ j, Disorder (spinCount j) → Finset (Level (spinCount j)))
    (hs : ∀ j, MeasurableSelection (S j)) (hi : ∀ j, RotationInvariant (S j))
    (a : ℝ) (ha : 0 ≤ a) (hg : SizeRate S a) (ε : ℝ) (hε : 0 < ε) :
    Tendsto (fun j => couplingLaw (spinCount j)
      {J | selectedDefect m (spinCount j) (S j) J >
        √((2 - exp (-(2*a)/(m:ℝ)))^m - 1) + ε}) atTop (𝓝 0)

theorem band_exceedance_iff_selection {m n : ℕ} (h : m < n) (J : Disorder n) {u : ℝ} (hu : 0 ≤ u) :
    u < worstDefect m n J ↔ (¬(bandStates n J).Nonempty ∧ u < 2) ∨
      u < selectedDefect m n (energyWindow n (Set.Icc (-1) 1)) J
```

## 引理对照

下表按原稿用途排列，定理名省略命名空间。[源码模块](audit/Module.tsv) 记录导入关系，[公理索引](audit/Axiom.tsv) 记录实际查过的声明全名。正文中的每个等价数学变形不一定单列为 Lean 引理。

| 稿件位置 | 已验证的步骤 | 范围与差异 |
| --- | --- | --- |
| [角度稿](../input/angular.md) (2)–(4)，纯度稿的方差条件 | [`good_iff_upper`、`purity_split`](../output/SYK/MomentUpper.lean)、[`measurement_gain_half`](../output/SYK/MomentGain.lean)、[`purity_tail_of_variance_split`](../output/SYK/MomentScale.lean) | 证明全矩阵球与上三角球给出相同的观测量。每次分裂使均值向量能量获得增益，直接递推纯度覆盖，不要求可测选择测量树。 |
| 纯度稿 (3)–(5) | [`mixedLocalPurity_eq_sum_frameCoeff_sq`](../output/SYK/Parseval.lean)、[`frameReduction_state`](../output/SYK/ParsevalFrame.lean)、[`trace_majorana_purity_difference`](../output/SYK/ParsevalColumn.lean)、[`frame_column_le_half`](../output/SYK/ParsevalFrame.lean)、[`colH_inner`、`colGr_eq`](../output/SYK/ParsevalGradient.lean)、[`column_fibre`](../output/SYK/TiltBound.lean)、[`cardContainingEven`](../output/SYK/ParsevalForm.lean) | 保留空项、宇称平均、精确支撑数和单列的正交投影。见 [局部系数](Parseval.md)。 |
| (6)–(8)、(17) | [`full_slotResidual_frob_of_good`](../output/SYK/RotationResidualOperator.lean)、[`colRep_change_front`](../output/SYK/RotationGradient.lean)、[`colL_eq_contractionL`](../output/SYK/TiltPairTail.lean)、[`contractionX_rotateColumns`、`contractionL_rotateColumns`](../output/SYK/ParsevalRotation.lean)、[`sum_frameCoeff_sq_rotateColumns`](../output/SYK/PrefixChange.lean) | 恢复满空间的行列代价。置首顺序为 $j,i$，主项和余项带同一置换号。投影项为 $-X_{ij}g_i$。 |
| (9)–(16) | [`sphere_stein`](../output/SYK/TiltStein.lean)、[`Form.residual_secondMoment`](../output/SYK/Tilt.lean)、[`colPred_cutoff_tail`、`column_operator_tail`](../output/SYK/TiltBound.lean)、[`pairRemainder_tail`](../output/SYK/TiltPairTail.lean) | [球面积分分部](Tilt.md) 直接控制 (11) 的残差，给出 (12) 所需的投影尾界，含 $c=1/2$。未逐式构造 (10) 的再次条件律或 (13) 的 Laplace 极大点论证。 |
| (17)、(19) | [`colPred_sub_surrogate`](../output/SYK/ColumnSurrogate.lean)、[`finrank_surrogateSpan`、`colProbe_tail`](../output/SYK/SurrogateTest.lean)、[`uniform_fixed_probe`](../output/SYK/FixedProbeTail.lean) | 保留原标架上的标量因子。代用向量长度大于四时置零，在固定有限维空间内展开自适应的有序复词测试。 |
| (20) 与右乘选择 | [`paired_basis`](../output/SYK/SmallPair.lean)、[`compact_test_list`](../output/SYK/AdaptiveCover.lean)、[`uniform_residual_frames_of_cover`](../output/SYK/ResidualCover.lean) | [小矩阵](Block.md) 的两组可以大小不同。对 $(L,X)$ 取有限覆盖，无需可测对角化器。 |
| (18)、(21)–(24) 与 (9) 的完成 | [`twoCopy_le`、`twoCopy_raw_weighted_le`](../output/SYK/TwoCopy.lean)、[`rawFrameCoeff_group_replace`](../output/SYK/Replacement.lean)、[`amplification_gamma`](../output/SYK/Amplification.lean)、[`purity_le_of_residual_tests`](../output/SYK/AtlasReplacement.lean)、[`good_residual_frames`、`goodTilt`](../output/SYK/GoodTilt.lean) | [两份态](TwoCopy.md) 直接允许同一份的向量不正交或为零。无需另证 (18)、(21) 或 (22) 的极分解构造。 |
| (9) 至 (2) 上界 | [`cgf_step_of_purityTilt`](../output/SYK/Moment.lean)、[`cgf_envelope`](../output/SYK/MomentRate.lean)、[`uniform_purity_tail_of_good_tilt`](../output/SYK/MomentUpper.lean)、[`uniform_haar_upper`](../output/SYK/GoodTilt.lean) | 有限分割比较对数矩，结合 [方差分裂](Moment.md) 得输入态一致的上界。 |
| (2) 下界与单模 | [`vacuum_purity_lower`](../output/SYK/VacuumPair.lean)、[`vacuum_purity_exp_lower`](../output/SYK/PairVacuum.lean)、[`vacuum_purity_rate`](../output/SYK/Result.lean)、[`one_mode_sup_beta`](../output/SYK/PairBeta.lean) | [真空](Vacuum.md) 与 [成对取列](Pair.md) 给出严格超阈概率的见证。没有把真空当作随机 Hamiltonian 的本征态。 |
| (25) | [`ae_simple_spinCount`](../output/SYK/SimpleEven.lean)、[`measurePreserving_turn`、`ordered_purity_turn`](../output/SYK/Orbit.lean)、[`fullPurityBad_le_worstAngular`](../output/SYK/Consequence.lean)、[`syk_full_spectrum_sup`](../output/SYK/Physical.lean) | [单谱](Spectrum.md) 只用于概率估计。[旋转](Rotation.md) 在未用方向校正行列式，保持正宇称，第四外幂保持独立高斯律。 |
| (1) 与空带 | [`defect_sq_le_localPurity_sub_one`](../output/SYK/Marginal.lean)、[`measurable_worstDefect`](../output/SYK/Band.lean)、[`empty_band_vanishes`](../output/SYK/EmptyBandLimit.lean)、[`syk_central_band_bound`](../output/SYK/Result.lean) | [空带](EmptyBand.md) 用二、四、六阶迹矩，四阶方差以直接高斯分部积分代替 Poincaré。没有给空带指数率。 |
| [选态稿](../input/original/selected-subsystem-eth.md) (2)、(4)、(6)、(7) | [`syk_index_tail`、`syk_selected_tail`、`syk_selected_tendsto`](../output/SYK/Selected.lean)、[`syk_selected_quantile`](../output/SYK/SelectionEndpoint.lean) | (2) 的断行按非空偶子集解释。逐谱序球面界用 $N-2m+1$，不损失维数。 |

[中稿](Proof.zh.md)、[英稿](Proof.en.md) 和 [审计说明](Audit.md) 供审阅。后续输入差异见 [原件索引](../input/README.md)，`4aa1bf5` 增加的最大本征值一节不属于这里的纯度率定理。
