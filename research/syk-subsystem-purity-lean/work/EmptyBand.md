# 空带及四次迹方差

[原文](../input/purity.md) 式 (25) 后的空带段。这里保留 $N=2n=8k+2$、$M=\binom N4$、闭带 $[-1,1]$ 和原题空带缺陷 $2$。下列数学推导提供 Lean 实现路线，各模块验收进度另列。**没有给空带事件标注指数衰减率。**

## 有限样本归约

记 $\tau$ 为正宇称块归一化迹，$T_j=\tau(H^j)$。空带时每个平方本征值 $x=E^2$ 满足 $x>1$。取 $u>0$，对 $(x-1)(1-ux)^2\ge0$ 求谱平均即得

$$
 1\le(1+2u)T_2-(2u+u^2)T_4+u^2T_6 .
$$

若 $T_2\le1+u$ 且 $T_4\ge2$，上式化为 $1\le u T_6$。因此只要 $d\ge5/2$，在所有样本上均有

$$
 \mathbf1_{\mathcal E=\varnothing}
 \le \frac{(T_2-1)^2}{u^2}+4(T_4-d)^2+uT_6 .
$$

取 $d=\mathbb E T_4$。固定任意四元组时，与之相交的四元组所占比例至多 $16/N$，故高斯配对给 $d\ge3-32/N$，$N\ge64$ 时满足要求。二阶正交、六阶配对以及原稿的四阶方差界给出

$$
 \Pr\{\mathcal E=\varnothing\}
 \le\frac{2}{Mu^2}+\frac{960}{M}+15u.
$$

先固定 $u$ 令 $N\to\infty$ 再令 $u\downarrow0$。沿题面序列，首次需要这项估计的索引可取 $j=7$，对应 $N=66$。

## 高斯积分分部

原稿以高斯 Poincaré 不等式得到 $\operatorname{Var}T_4\le240/M$。为避免引入高维光滑函数的完整分析库，下面给出直接证明。令 $V_i=M^{-1/2} A_i$，其中 $A_i$ 是题面的带符号正宇称四次对合，$H=\sum_i J_i V_i$。置 $\kappa=1/M$，有

$$
 V_i^2=\kappa I,\qquad
 \tau(V_iV_j)=\kappa\delta_{ij},\qquad
 V_iV_jV_i=s_{ij}V_j,\quad |s_{ij}|=\kappa.
$$

正交性需要 $N>8$。所有涉及函数是有限次多项式，连同各偏导数均有任意有限阶高斯矩。定义 $F=T_4$、$R=F-\mathbb EF$、$P_i=\tau(V_iH^3)$。由迹的循环性有 $F=\sum_i J_i P_i$ 和 $\partial_i F=4P_i$。三次导数中的中间项不得省略，

$$
 \begin{aligned}
 \partial_iP_i
   &=\tau(V_i^2H^2)+\tau(V_iHV_iH)+\tau(V_iH^2V_i)\\
   &=\sum_j(2\kappa+s_{ij})\kappa J_j^2 .
 \end{aligned}
$$

令 $w_j=\sum_i(2\kappa+s_{ij})\kappa$、$Q=\sum_jw_j(J_j^2-1)$。则 $|w_j|\le3\kappa$，$\mathbb E Q^2=2\sum_jw_j^2\le18\kappa$。对每个坐标用一维高斯积分分部，得到

$$
 \mathbb E R^2
 =\sum_i\mathbb E[J_iP_iR]
 =\mathbb E[QR]+4\mathbb E\sum_i P_i^2 .
$$

这里减去 $\sum_j w_j$ 不改变等式，因为 $R$ 的期望为零。再由 $\tau((\kappa H^3-\sum_iP_i V_i)^2)\ge0$ 展开得 $\sum_iP_i^2\le\kappa T_6$。结合 $2QR\le Q^2+R^2$ 及 $\mathbb ET_6\le15$，

$$
 \operatorname{Var}T_4
 \le18\kappa+8\kappa\cdot15
 =138/M\le240/M.
$$

因此可原样接回原稿常数。四次对合的共轭符号使散度成为对角二次型，这一步不能套到任意 Hermitian 随机矩阵。

## English statement

Write $T_j$ for the normalized trace of $H^j$ on the positive-parity block of the Atlas Hamiltonian. For $N=8k+2\ge64$, $M=\binom N4$, and every $u>0$, the probability of no eigenvalue in the closed interval $[-1,1]$ is at most $2/(Mu^2)+960/M+15u$. Indeed, averaging $(x-1)(1-ux)^2\ge0$ over the squared eigenvalues gives the first displayed inequality on the empty-band event. When $T_2\le1+u$ and $T_4\ge2$, this implies $uT_6\ge1$. The remaining two events admit second-moment bounds about $1$ and $\mathbb ET_4\ge5/2$, respectively.

For the alternative variance proof, set $P_i=\tau(V_iH^3)$ and $R=T_4-\mathbb E T_4$. The signs of quartic commutation make $\sum_i\partial_iP_i$ a diagonal quadratic form. Its centered part $Q$ has variance at most $18/M$. Coordinatewise Gaussian integration by parts gives $\mathbb E R^2=\mathbb E[QR]+4\mathbb E\sum_iP_i^2$. Bessel's inequality bounds the sum by $T_6/M$, so $\mathbb E R^2\le138/M$. This recovers the manuscript's $240/M$ bound. The scalar formula applies to the entire parity block without a simplicity assumption. The empty-band penalty is charged separately in the central-band estimate.

## 实现路径

| 模块 | 关键声明 | 数学内容 |
| --- | --- | --- |
| [EmptyBandCore](../output/SYK/EmptyBand.lean) | `spectralMean_eq_trace`, `empty_spectral_inequality`, `measureReal_empty_of_moments` | 实迹与谱平均、逐点多项式估计、一般测度上的概率界 |
| [EmptyBand](../output/SYK/EmptyBand.lean) | `empty_band_moment_inequality`, `empty_band_bound`, `empty_band_tendsto_of_moments` | 真实谱，暂以 `EmptyBandMoments` 为显式条件 |
| [GaussianTrace](../output/SYK/GaussianTrace.lean) | `Gauss.integral_coord_mul`, `Gauss.integral_sq_diagQuad` | 原始高斯坐标乘积律、积分分部、对角二次型 |
| [EmptyBandSecond](../output/SYK/EmptyBandSecond.lean) | `evenMoment_second_l2` | $\mathbb E(T_2-1)^2=2/M$，使用 [QuarticTrace](../output/SYK/QuarticTrace.lean) |
| [TraceAlgebra](../output/SYK/TraceVariance.lean) | `Gauss.current_sum_sq_le`, `Gauss.sum_curvature`, `Gauss.sum_sq_divWeight` | Bessel 及对角化 |
| [TraceCalculus](../output/SYK/TraceVariance.lean) | `Gauss.partial_current`, `Gauss.partial_quartic` | 坐标导数、乘积和迹的可积性 |
| [TraceVariance](../output/SYK/TraceVariance.lean) | `Gauss.integral_quartic_centered`, `Gauss.quartic_variance` | 适用已给正交、缩放平方、共轭标量与六阶界的矩阵族 |
| [EmptyBandFourth](../output/SYK/EmptyBandFourth.lean) | `evenMoment_four_l2_of_sixth` | 接入四次 SYK 的实际归一化与符号规则 |
| [EmptyBandLimit](../output/SYK/EmptyBandLimit.lean) | `empty_band_moments`, `empty_band_vanishes`, `central_band_of_fullPurityRate` | 经 [QuarticMoment](../output/SYK/QuarticMoment.lean) 提供的四、六阶期望接回全带。最后一项另要求全谱纯度上界。 |

## 复用与核验

* 使用 [TauCeti 一维积分分部](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Probability/Distributions/Gaussian/IntegrationByParts/Basic.lean) 与 [坐标重抽样](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Probability/Distributions/Gaussian/MomentRecursion.lean) 的本地最小移植，见 [代码](../output/TauCeti/Probability/Distributions/Gaussian/MomentRecursion.lean) 与 [许可](../output/license/TauCeti)。坐标分部恒等式推广到满足显式可积性条件的任意实值可微测试函数。
* [TauCeti 的有界求导版本](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Probability/Distributions/Gaussian/Poincare.lean) 不能直接用于四次多项式。[完整版本](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Probability/Concentration/Poincare/Gaussian/Basic.lean) 依赖光滑截断、张量化与等距推前。[GDM GaussianMoments](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Probability/Moments/GaussianMoments.lean) 给欧氏范数四阶矩，但这里还需要有权对角形式的精确方差。上式的直接积分分部可共用已经引入的上游片段。
* 截至 2026-12-12 03:59 UTC，上游 `MomentRecursion` 和 `SYK.QuarticTrace` 在批次 `1797047155241631000` 通过编译。该批 `EmptyBandCore` 报错两处，已补 `Pi.pow_apply` 与明确被积函数，尚待复编。其余新写的空带链尚未验收。[EmptyBandAudit](../output/SYK/EmptyBandAudit.lean) 仅导入偏迹审计和带矩条件的空带极限。[EmptyBandSecondAudit](../output/SYK/EmptyBandSecondAudit.lean) 单独检查二次型与二阶矩。[EmptyBandLimitAudit](../output/SYK/EmptyBandLimitAudit.lean) 合并上述检查与最终候选链。后续只由主端按 Owner 的最新队列安排核验。所有未核验结论按稿件处理。

## 验收

04:49 UTC，`+SYK.BandFiniteAudit` 退出 0。以下条目的传递公理仅为 `propext`、`Classical.choice`、`Quot.sound`。以下各步均已消去与它相应的条件。

* [谱矩归约](audit/EmptyBandAudit.txt) 及 [二阶波动](audit/EmptyBandSecondAudit.txt) 给出空带上界和第一项 $2/(Mu^2)$。
* [四阶与六阶矩](audit/QuarticAudit.txt) 给出第四矩期望的两个界和第六矩期望的上界 $15$。
* [方差与实际空带](audit/EmptyBandLimitAudit.txt) 的 `Gauss.quartic_variance` 在方差恒等式中用 $2qr\le q^2+r^2$ 和 Bessel 不等式。`evenMoment_four_l2` 得 $138/M$，`evenMoment_four_bound` 恢复原文的 $240/M$。最终 `empty_band_finite` 给上文的有限尺寸界，`empty_band_vanishes` 证明题面尺寸序列的空带概率趋零，不含外部矩估计假设。
* [有限样本与单模](audit/BandFiniteAudit.txt) 直接包含 `one_mode_central_band`。任意 $\varepsilon>0$ 时，原题 $m=1$ 的最坏缺陷超过 $\sqrt{1/2}+\varepsilon$ 的概率趋零。更一般地，$m<n$、$N\ge64$、$t\ge0$、$u>0$ 时，`syk_band_finite` 给出

$$
 \Pr\{\Delta>t\}\le \frac{2}{Mu^2}+\frac{960}{M}+15u+
 2^{n-1}\sup_\rho \Pr_R\{D(\rho,R)>1+t^2\}.
$$

用 $0\le t<1$ 及 $m=1$ 时，`one_mode_band_explicit` 将最后一项换为 $[2(1-t^2)]^{n-1}$。原题的空带罚值始终为二。没有主张空带概率具有指数率。
