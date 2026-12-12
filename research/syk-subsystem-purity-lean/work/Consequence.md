# 纯度率与全带转移

[核验实录](audit/ConsequenceAudit.txt) 对应 [纯度定义](../output/SYK/Purity.lean)、[固定态到全谱](../output/SYK/Orbit.lean)、[统一估计](../output/SYK/Consequence.lean)、[扩充对数](../output/SYK/LogSpectrum.lean) 和 [空带分离](../output/SYK/BandLimit.lean)。本页区分桥接定理自身的假设与后续提供这些假设的独立定理。

## 定义

令 $N=2n$，$d=2m$。所有混态为原题 $n$ 个自旋计算基上的半正定复矩阵，迹恰为 $1$，记作 `Density n`。无秩、纯度或宇称限制。`Frame n` 为实 Euclidean 空间上的等距线性自同构。`frameLaw n` 是其归一化 Haar 测度。`samplePurity m n ρ R` 取前 $d$ 个旋转 Majorana 的所有偶次系数实部平方之和，含空集一项。$m\le n$ 时，`rotatedPurity_eq_trace` 给出该量等于 $2^m$ 乘以先作宇称平均再约化的密度矩阵平方之迹，且位于 $[1,2^m]$，事件可测。$n<m$ 时取 $1$，仅影响任意态极限的有限前缀。

设 $p_n(\rho,r)=\Pr_R\{D(\rho,R)>r\}$，$p_n^*(r)=\sup_\rho p_n(\rho,r)$。对固定 $m\ge1$，令 $r=t^m$，$1<t<2$，$a_m(t)=\tfrac m2\log(2-t)$。实际声明的条件如下。

* `HaarUpper m` 要求对每个这样的 $t$ 和每个 $\eta>0$，充分大 $n$ 时对所有 $\rho$ 同时有 $p_n(\rho,r)\le\exp[N(a_m(t)+\eta)]$。可换为任意 $1<r<2^m$ 并取 $t=r^{1/m}$。
* `HaarLower m` 要求对相同的 $t,\eta$，充分大 $n$ 时存在 $\rho$ 使 $\exp[N(a_m(t)-\eta)]\le p_n(\rho,r)$。
* `EmptyBandVanishes` 为题面尺寸 $n=4(j+1)+1$ 下正宇称闭带 $[-1,1]$ 为空的概率随 $j\to\infty$ 趋零。

## 已核验的推导

1. `haar_extremum_of_bounds` 从两侧估计得出 $p_n^*(r)$ 最终为正及 $N^{-1}\log p_n^*(r)\to a_m(r^{1/m})$。无需假设上确界可达，也不要求跨尺寸选出唯一的一列态。
2. `fullPurityBad_le_worstAngular` 不需要任何角度率前提。对原题每个 $m<n$，在正宇称所有能量、所有单位本征向量上，纯度超阈事件的概率至多为 $2^{n-1}p_n^*(r)$。转移证明见 [标架与样本](Orbit.md)。
3. `syk_spectrum_of_haar` 从上侧估计得到 `FullSpectrumRate m`。`FullSpectrumRate.limsup` 把它转为原稿 (25) 的上极限，右端为 $\tfrac12\log 2+a_m(r^{1/m})$。使用 [mathlib 的扩充对数](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Analysis/SpecialFunctions/Log/ENNRealLog.lean)，使概率为零时贡献 $-\infty$。没有把实数库中 $\log 0$ 的默认值代入。
4. `syk_band_of_haar` 需要 `HaarUpper m` 及 `EmptyBandVanishes`。对每个 $\varepsilon>0$ 得原稿 (1)，在 $\sqrt{(2-2^{-1/m})^m-1}+\varepsilon$ 处的超阈概率趋零。空带仍罚二。此处没有为它声称指数率。
5. `haar_upper_of_split_and_tilt` 是上侧的充分条件，要求所有态上的方差分裂及相应低方差类上的一致倾斜截断。其完整条件和常数见实录。最优率中下界不用于 SYK 推论。

## English statement

The Haar law is sampled independently of the input density matrix. For each size take the supremum of the individual strict-tail probabilities. Uniform upper and matching witness lower estimates imply the sharp limit in (2) and eventual positivity. At every Atlas size the full positive-parity spectrum costs at most a factor $2^{n-1}$ by the union bound. The upper estimate alone thus implies (25), with $\log 0=-\infty$ in the extended reals. The empty-band probability is accounted for separately and need only tend to zero. This gives the stated positive threshold, without an optimality claim for the actual SYK eigenstate family.
