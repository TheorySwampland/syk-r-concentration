# 不变选态

[选态稿](../input/original/selected-subsystem-eth.md) 的固定谱序、式 (6) 和次指数推论已独立验收。使用 [Atlas 原模型](../output/ResearchAtlas/Foundation/SYK.lean) 的独立标准高斯和 [原可观测量](../output/ResearchAtlas/Atlas0063SykStrongSubsystemEth/Definition.lean) 的迹范数。以下类型逐字取自通过的 [声明](../output/SYK/Selected.lean)，加回节变量。全名、隐式参数与传递公理见 [编译实录](audit/SelectedAudit.txt)。没有额外类型类参数。

## 量词

* $n=4(j+1)+1$，$N=2n$。每个 $m$ 是固定的正整数。有限界要求 $m<n$。$K_m=2^{2m-1}-1$，$d_{N,m}=N-2m+1$。
* 令 `Disorder n` 为题面四元组到实数的函数，`Level n` 为按非增序排列的正宇称谱序，含重数。`orderedStates` 取对应能量的全部单位本征向量。重根处也保留整条单位球面。
* `MeasurableSelection` 要求逐谱序的成员事件可测。`RotationInvariant` 要求对每个固定的实特殊正交变换，选集在四阶外幂作用下几乎处处不变。例外零测集可以依旋转而变。基数上界也只要求几乎处处成立。
* `selectedDefect` 取选中全部单位向量的迹范数缺陷，并在取上确界前加入零。空选集取零。对极限的有限前缀 $n\le m$ 设为零。原题的 `worstDefect` 定义保持原样，空带为二。
* `SubexponentialSize k` 即 $\log(1+k_j)/N_j\to0$。`singleBound` 是 $2K_m\exp(-d_{N,m}\varepsilon^2/(2K_m))$。有限尾界使用实概率，极限直接使用测度值。

## 原稿 (6)

```lean
theorem syk_selected_tail {m : ℕ} (j : ℕ) (hm : 1 ≤ m) (h : m < spinCount j)
    (S : Disorder (spinCount j) → Finset (Level (spinCount j)))
    (hs : MeasurableSelection S) (hi : RotationInvariant S)
    {k : ℕ} (hk : ∀ᵐ J ∂couplingLaw (spinCount j), (S J).card ≤ k)
    {ε : ℝ} (hε : 0 < ε) :
    (couplingLaw (spinCount j)).real
        {J | selectedDefect m (spinCount j) S J > ε} ≤
      2 * (K m : ℝ) * k * exp (-((speed j - 2 * m + 1) * ε ^ 2) / (2 * K m))
```

## 次指数结论

```lean
theorem syk_selected_tendsto (m : ℕ) (hm : 1 ≤ m)
    (S : ∀ j, Disorder (spinCount j) → Finset (Level (spinCount j)))
    (hs : ∀ j, MeasurableSelection (S j)) (hi : ∀ j, RotationInvariant (S j))
    (k : ℕ → ℕ) (hk : ∀ j, ∀ᵐ J ∂couplingLaw (spinCount j), (S j J).card ≤ k j)
    (hg : SubexponentialSize k) (ε : ℝ) (hε : 0 < ε) :
    Tendsto (fun j => couplingLaw (spinCount j)
      {J | selectedDefect m (spinCount j) (S j) J > ε}) atTop (𝓝 0)
```

## 原稿 (4)

```lean
theorem syk_index_tail {m : ℕ} (j : ℕ) (hm : 1 ≤ m) (h : m < spinCount j)
    (i : Level (spinCount j)) {ε : ℝ} (hε : 0 < ε) :
    (couplingLaw (spinCount j)).real
        {J | ∃ ψ ∈ orderedStates (spinCount j) i J, ε < defect m (spinCount j) h.le ψ} ≤
      singleBound m (spinCount j) ε
```

## 论证

[转移](Orbit.md) 解释乘积空间上的积分顺序。球面引理保留最后一个自由方向的完整维数。局部 Parseval 和 Cauchy–Schwarz 把迹范数事件包含到 $K_m$ 个系数事件之并。式 (6) 因而对所有能量成立，无需假设选集与能带相关。该式直接应用于指数多的谱序时，不能证明原题要求的每个正阈值下趋零。

## English statement

At each Atlas size let a measurable family of positive-parity eigenvalue indices have cardinality at most $k_j$ almost surely. Assume invariance almost surely for each fixed spin rotation. For $1\le m<n$ and $\varepsilon>0$ the probability of a defect exceeding $\varepsilon$ among all unit vectors at those energies is at most $2K_m k_j\exp[-(N-2m+1)\varepsilon^2/(2K_m)]$. The maximum is zero on an empty selection. It converges to zero in probability for fixed $m$ whenever $\log(1+k_j)=o(N)$. This does not control the entire exponentially large sector at arbitrarily small thresholds.
