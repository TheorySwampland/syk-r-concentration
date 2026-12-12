# 真空见证与单模极值

## 核验状态

2026-12-12 04:00 UTC。真空部分启动于 03:42 UTC。新增证明源码 814 行，另有审核入口 65 行，按物理文件计。仅有第一轮 [Vacuum.lean](../output/SYK/Vacuum.lean) 初编记录（批次 `1797047236683103000`，4.6 秒），因复数偏序、单元矩阵展开、定义可见性和改写位置等未通过，源码已修订。Owner 调整优先级后暂停提交构建。**修订版及其它模块均待实编、公理和声明核验，暂不计为通过。** 先核验 [VacuumAudit.lean](../output/SYK/VacuumAudit.lean) 的两份证明模块，再核验 [VacuumMaximumAudit.lean](../draft/Pending/SYK/VacuumMaximumAudit.lean) 的有限尺寸附加结论。单元锁与队列服从 Owner 最新指示。

## 确定性下界

[角度稿式 (17)](../input/angular.md#真空态的下界) 和 [纯度稿式 (2) 下界](../input/purity.md#角度概率) 来自 `72365f2`。采用相同全零自旋真空与零起编号。原稿中用到的全体主 Pfaffian 恒等式只需其中成对支撑的下界。以下是该下界的有限误差推导。

* [Vacuum](../output/SYK/Vacuum.lean) 的 `vacuumVector_normalized`、`vacuumVector_parity`、`vacuumDensity_posSemidef`、`vacuumDensity_trace` 处理归一化、正宇称和纯态密度矩阵。`vacuumDirection n` 是实正交复结构 $J$，将偶号基向量送到下一根奇号基向量，奇号基向量送到对应偶号基向量的负向。其矩阵上三角块元为 $-1$。真空 ket 上 $\gamma(Ju)=i\gamma(u)$，bra 上 $\gamma(Ju)=-i\gamma(u)$。因此对 $u\perp v$ 有 $\langle i\gamma(u)\gamma(v)\rangle=-\langle Ju,v\rangle$，见 `vacuum_two_coeff`。
* 令 $C(u)=\gamma(Ju)+i\gamma(u)$，其真空行消失。若 $u\perp v$，则 $\langle A C(u)\gamma(v)\rangle=2i(\langle A\gamma(u)\gamma(v)\rangle-i\langle Ju,v\rangle\langle A\rangle)$，见 `vacuum_last_pair`。这里尖括号表示真空期望。
* [VacuumPair](../output/SYK/VacuumPair.lean) 中 `vacuum_creator_estimate` 和 `vacuum_pair_estimate` 把 $C(u)$ 向左移过 $A$ 的每一因子 $\gamma(x)$，每步误差至多 $2|\langle Ju,x\rangle|$。若 $A$ 是 $k$ 根旧列的乘积且交叉量至多 $\delta$，则新配对期望与 $i\langle Ju,v\rangle\langle A\rangle$ 的差至多 $k\delta$。这里只要求每一对首列的 $J$ 像同全部旧列的交叉量小，次列无需此限制。
* 对每个 $S\subseteq[m]$，`vacuumSupport S` 收集其中各对的两根列。若每对满足 $|\langle Ju,v\rangle|\ge b$、$0\le b\le1$，则 `vacuum_paired_coeff_lower` 给出 $b^{|S|}\le |F_{\mathrm{pair}(S)}|+2m|S|\delta$。使用 $a^2-c^2\le2a(a-|c|)$ 和 $0\le a\le1$，再对全部成对支撑求和，`vacuum_purity_lower` 得到
  $$
  D\ge (1+b^2)^m-2^m\,4m^2\delta.
  $$
  其它支撑的平方贡献非负。取 $b>\sqrt{r^{1/m}-1}$ 后可先固定充分小的 $\delta>0$ 再令体积趋向无穷。[PairVacuum](../draft/Pending/SYK/PairVacuum.lean) 负责对应的抽列概率和渐近接口。

## 单模补充

[VacuumCompare](../draft/Pending/SYK/VacuumCompare.lean) 的 `haar_last_linear_domination` 对任意固定第一列比较两个线性泛函。一方 Riesz 向量长度至多一，另一方长度为一。对每一节，用反射把单位向量对齐后，由补空间 Haar 右不变性得到上尾支配。反射仅用于逐节的确定性比较。积分对象是原有柱事件的截面概率，避免可测选择对齐旋转。

[VacuumOne](../draft/Pending/SYK/VacuumOne.lean) 的 `vacuum_one_domination` 处理每个有限 $n$ 和任意两列标准正交族。宇称平均后只剩空支撑和一项二阶系数。对任意混态，二阶系数对第二根列实线性，范数由酉矩阵期望界控制。对真空，Riesz 向量是第一根列的 $J$ 像的正负之一。故 [VacuumMaximum](../draft/Pending/SYK/VacuumMaximum.lean) 的 `vacuum_attains_one_purity` 目标为所有 $n\ge1$ 和 $r\in\mathbb R$ 有 $\sup_\rho \Pr_R\{D_{1,n}^\rho>r\}=\Pr_R\{D_{1,n}^{\rm vac}>r\}$。此项涉及角度分布。它不提供 SYK 异常本征态。

## 复用核对

* [Qatlib 的 Wick 定理](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Papers/FermLinOpt04/MainResults/Claims/Wick.lean) 以 `IsGaussianState` 为前提。该接口需要把态写成对应的 Pfaffian Gaussian 算子，且指定坐标与本单元的任意实标架尚需衔接。[同库占据投影](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Papers/RandomFermEth15/MainResults/ProjectorCovariance.lean) 处理实占据模式投影的协方差。间接使用本单元 [RotationWeight](../output/SYK/RotationWeight.lean) 适配的 Qatlib 加权反对易公式，Apache-2.0 [许可](../output/license/Qatlib)。
* [GDM Wick](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Algebra/Vertex/FreeFermion/Wick.lean) 面向带电复费米场的分组有序行列式。[GDM WickContraction](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/FockSpace/WickContraction.lean) 为 Bargmann–Fock 积分。[OpenAI WickIdentity](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/LinearAlgebra/SpectralBooks/Fermion/WickIdentity.lean) 处理 Laurent 系数。均未在真空模块直接移植。三家版本和许可见[全单元记录](Upstream.md)。
* 直接复用锁定 mathlib `31ce06ea` 的 `Matrix.trace_single_mul`、`entry_norm_bound_of_unitary`、`Finset.prod_one_add`、`Submodule.reflection_sub` 和 Haar 保测定理。通过 [Haar](../output/SYK/Haar.lean) 依赖 TauCeti 的紧性和拓扑模块。实际公理须由各审核入口逐声明核对。

## 变分证明备选稿

**以下是独立的纸面变体，未形式化，未计入 Lean 核验范围。** 它针对 [角度稿式 (2)–(4)](../input/angular.md#二次观测量的方差分解) 和 [纯度稿的对数矩上界](../input/purity.md#角度概率)，与真空下界无逻辑依赖。第一步提供 [PuritySplit](../output/SYK/MomentSplit.lean) 所需的一次分裂。第二步给出绕开整棵树的选择原则，仍需好态的倾斜上界。现有形式化接口继续使用树的递推。

### 有理式的二结果测量

令 $A$ 是实斜矩阵，$|A|^2=\sum_{a<b} A_{ab}^2\le1$，$e_j$ 为实标准正交基。直接把上下三角配对，有

$$
Q(A)=\frac{i}{2\sqrt N}\sum_j\gamma(Ae_j)\gamma(e_j),\qquad
\|Q(A)\|\le\frac{\sum_j\|Ae_j\|}{2\sqrt N}
\le\frac1{\sqrt2}.
$$

最后一步使用 $\sum_j\|Ae_j\|^2=2|A|^2$。Clifford 关系给 $[Q(A),\gamma(v)]=2i\gamma(Av)/\sqrt N$。若同样有 $|C|\le1$，交换子依次作用于上述两个因子，得到

$$
\|[Q(A),Q(C)]\|\le\frac1N\sum_j
\left(\|ACe_j\|+\|Ce_j\|\|Ae_j\|\right)
\le\frac2{\sqrt N}+\frac2N.
$$

这里分别用了 $\|A\|_{\rm op}\le\sqrt2$ 和两次 Cauchy–Schwarz。长度 $r$ 的相位修正正交词 $X$ 满足 $\|[Q(A),X]\|\le2\sqrt2\,r/\sqrt N$。

对当前态 $\omega$，记 $Q=Q(A)$、$B=Q-\omega(Q)I$、$K=B/4$、$S=(I+iK)^{-1}$。因 $\|K\|\le1/2$，$I+K^2$ 可逆，$\|S\|\le1$。取

$$
M_\pm=2^{-1/2}(I\pm K)S,\qquad
w_\pm=\omega(M_\pm^* M_\pm),\qquad
\omega_\pm(X)=\frac{\omega(M_\pm^* X M_\pm)}{w_\pm}.
$$

两个效应各自至少为 $I/10$，因为 $(I\pm K)^2\succeq I/4$ 且 $S^*S=(I+K^2)^{-1}\succeq4I/5$。两效应之和为 $I$。对任意 $X$，直接展开可得

$$
\sum_\pm M_\pm^* X M_\pm-X
=S^*\big[X+KXK-(I-iK)X(I+iK)\big]S
=iS^*[K,X]S.
$$

故均值扰动至多 $\|[Q,X]\|/4$。这个恒等式只涉及矩阵求逆和乘法。特别地，对 $B$ 没有扰动。由于 $K,S$ 同 $B$ 对易，

$$
w_+\omega_+(B)-w_-\omega_-(B)
=\tfrac12\omega(S^*B^2S)\ge\tfrac25\operatorname{Var}_\omega Q .
$$

令 $x,x_+,x_-$ 为二次均值向量，即 $\langle x,C\rangle=\omega(Q(C))$，其范数至多 $1/\sqrt2$。记 $\bar x=\sum w_\pm x_\pm$。上述扰动在整个单位球一致，故 $\|\bar x-x\|\le1/\sqrt N$，且 $\langle\bar x-x,A\rangle=0$。沿 $A$ 的分量为 $\langle x_\pm-\bar x,A\rangle=\omega_\pm(B)$。将带符号均值平方，用权重和为一的 Cauchy–Schwarz 得

$$
\begin{aligned}
\sum_\pm w_\pm\|x_\pm\|^2
&=\|\bar x\|^2+\sum_\pm w_\pm\|x_\pm-\bar x\|^2\\
&\ge\|x\|^2-\sqrt{2/N}+\sum_\pm w_\pm\omega_\pm(B)^2\\
&\ge\|x\|^2-\sqrt{2/N}+\tfrac4{25}(\operatorname{Var}_\omega Q)^2.
\end{aligned}
$$

取 $\delta_N=N^{-1/8}$。若好态条件失败，则可取 $A$ 使 $\operatorname{Var}_\omega Q>\delta_N$，充分大 $N$ 时能量 $E=\|x\|^2$ 的条件增益至少 $d_N=2N^{-1/4}/25$。各偶词的均值误差至多 $\sqrt2m/\sqrt N$。由 `purity_split_of_coefficients` 的逐项平方不等式，对每个标架同时有

$$
D_\omega\le w_+D_{\omega_+}+w_-D_{\omega_-}+e_N,\qquad
e_N=2^{2m+1}\sqrt2m/\sqrt N.
$$

### 对数矩的变分选择

固定 $m$ 和 $c>0$，取足够大 $N$ 使 $p=cN\ge1$。对 Haar 概率定义 $G(\omega)=\|D_\omega\|_{L^p}$，满足 $1\le G\le2^m$。若 $0\le E\le C$，且坏态均可按上述方式分裂，Minkowski 不等式给 $G(\omega)\le\sum_\pm w_\pm G(\omega_\pm)+e_N$。于是对任意 $\lambda>e_N/d_N$ 和任一坏态都有

$$
\sum_\pm w_\pm (G+\lambda E)(\omega_\pm)
\ge (G+\lambda E)(\omega)+\lambda d_N-e_N.
$$

离 $G+\lambda E$ 全体态上确界小于 $\lambda d_N-e_N$ 的态因而必为好态，否则至少一子态超过上确界。此论证也证明好态集合非空。取任意近似极大化序列，并令 $\lambda\downarrow e_N/d_N$，得到

$$
\sup_{\omega} G(\omega)\le\sup_{\omega\text{ 好}} G(\omega)+ C e_N/d_N .
$$

对本题 $C=1/2$，$e_N/d_N=O_m(N^{-1/4})$。因为 $\Lambda_{N,\omega}(c)=N^{-1}\log\int D_\omega^{cN}=c\log G(\omega)$ 且 $G\ge1$，把好态的对数矩上界移到全体态至多付出 $c C e_N/d_N=o(1)$。此处每个 $c$ 可独立选择态，不依赖当次抽取的标架。之后照常作 Markov 优化即可。这个变体保留倾斜估计的全部证明义务，仅替代从坏态到好态的递归覆盖。
