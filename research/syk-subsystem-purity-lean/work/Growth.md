# 不变选态的规模与阈值

[选态稿](../input/original/selected-subsystem-eth.md) 式 (5)–(7) 与 [纯度稿](../input/purity.md) 式 (2) 可以直接合用。这里把两条证明接到同一条定量界上，并将选集的确定性基数控制放宽到依概率控制。这是本单元的组合推论。没有对实际 SYK 本征态族声称最优性。

## 结论

仍取 $n=4(j+1)+1$、$N=2n$。对每个样本 $J$，$S_j(J)$ 是正宇称谱序的可测选集，对每个固定保向旋转几乎处处不变。令 $Z_{m,j}$ 为所有入选能量的全部单位本征向量的首 $m$ 个模式迹范数缺陷的最大值，空选集取零。设 $a\ge0$ 且

$$
 \forall\eta>0,\qquad \Pr\{|S_j|>\exp[(a+\eta)N]\}\longrightarrow0.
$$

则对每个固定 $m\ge1$、每个 $\varepsilon>0$，

$$
 \Pr\!\left\{Z_{m,j}>\sqrt{(2-e^{-2a/m})^m-1}+\varepsilon\right\}
 \longrightarrow 0.
$$

* $a=0$ 时只需选集大小依概率为次指数，允许小概率例外样本上选出整个谱。
* $a=\tfrac12\log 2$ 时，正宇称维数 $2^{n-1}$ 自动给出基数控制，阈值常数正是 $\sqrt{(2-2^{-1/m})^m-1}$。闭带仍须单独加上空带事件。
* 确定性的近似有限界可直接用任意 $L\ge0$。设 $m<n$，$u\ge0$，$r\le1+u^2$，已知每个密度矩阵在 Haar 标架上的纯度超过 $r$ 的概率至多为 $b\ge0$。则
  $\Pr\{Z_{m,j}>u\}\le\Pr\{|S_j|>L\}+Lb$。
* 若有确定性基数上界 $k$ 几乎处处成立，则对每个 $t>0$，

$$
 \Pr\!\left\{Z_{m,j}>
 \sqrt{\frac{2K_m}{N-2m+1}
   [\log(2K_m\max(1,k))+t]}\right\}\le e^{-t},
 \qquad K_m=2^{2m-1}-1.
$$

## 推导

在 $|S_j|>L$ 的样本上把选集替换为空集。这一操作保持可测性与逐旋转的不变性，剩下的基数至多 $\lfloor L\rfloor$。迹范数平方至多为归一化纯度减一，故在新选集上应用 [固定样本后对旋转取并集](Orbit.md) 的证明就给出有限界。只在最后加回删去的样本概率。

令 $q=2-e^{-2a/m}$。取略大于 $q$ 且小于 $2$ 的 $t$，使 $t^m<1+(\sqrt{q^m-1}+\varepsilon)^2$。则 $a+\tfrac m2\log(2-t)<0$。取同一正余量 $\eta$ 使这项加 $2\eta$ 后仍为负。令 $L=e^{(a+\eta)N}$，使用已验的任意态上界，$Lb$ 即以负指数趋零。例外样本的概率无需指数率。最后一条有限置信界直接代入旧选态式 (6)，对 $k=0$ 同样有效。

## 复核

[SelectionGrowth](../output/SYK/SelectionGrowth.lean) 与 [SelectionEndpoint](../output/SYK/SelectionEndpoint.lean) 直接调用本单元的 `invariant_selection_bound`、`ordered_purity_turn`、`Tilt.uniform_haar_upper` 和 `syk_selected_tail`。截断使用锁定 mathlib 的 [自然数下取整](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Algebra/Order/Floor/Ring.lean) 与概率 API。逐项的 Lean 类型、全部参数和传递公理见 [规模定理](audit/SelectionGrowthAudit.txt) 与 [端点及空带](audit/SelectionEndpointAudit.txt)。

## English corollary

Let $S_j$ be a measurable family of positive-parity eigenvalue indices, almost surely invariant under each fixed proper Majorana rotation. Suppose that $\Pr\{|S_j|>e^{(a+\eta)N}\}\to0$ for every $\eta>0$ and some $a\ge0$. Then the maximum trace-norm defect among all unit vectors with a selected energy is at most $\sqrt{(2-e^{-2a/m})^m-1}+o_{\Pr}(1)$ for each fixed positive $m$. An empty selection contributes zero. At the full-sector endpoint one must add the probability of an empty band to recover the Atlas convention.

Indeed, discard samples where the cap $L=e^{(a+\eta)N}$ fails. The truncated selection remains measurable and invariant, with at most $\lfloor L\rfloor$ indices. For $t$ just above $2-e^{-2a/m}$, the normalized purity threshold $t^m$ still lies below one plus the square of the stated defect threshold with positive slack. The probability of a violation on retained samples is at most $L\exp[N((m/2)\log(2-t)+\eta)]$ for large $N$. Take $\eta$ small enough to make the exponent negative. The discarded probability need only tend to zero.
