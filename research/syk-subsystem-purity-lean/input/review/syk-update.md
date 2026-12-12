# SYK Subsystem and Quartic Bound

[Lean Formalization](../STATUS.state.md) · [前次评估](partial-spectral.md) · [查重](../screen/spectral.md) · 2026-12-12 11:19

**新数学优先 #63 任意态旋转后约化纯度的最优大偏差率及 SYK 全带推论。Lean 可先启动 #63 的选态定理。#5 只作可选附录。** 两个旧稿的核心不等式和 [#63 新稿][supp63] 的两条角度速率通过纸面复核。旧选态定理保留有限样本常数，允许阈值随尺寸缩小。#5 的星形估计可由同类向量族的简单对照改进，单独成稿的增量偏小。两项都没有证明 Atlas 的原命题。本次只审稿与核对库接口，未构建、未作公理审计。

## Subsystem ETH #63

[原稿式 (6)][sel] 的交付范围如下。$N=8k+2$，$k\ge1$，$n=N/2$，$D=2^{n-1}$，$1\le m<n$。取 [Atlas 的独立标准高斯四次系综][atlas]、正宇称块有序谱，$\rho_{j,[m]}$ 按[题面][def63]取前 $m$ 个自旋。可测指标集 $\mathcal J(J)\subseteq\{1,\ldots,D\}$ 满足 $|\mathcal J|\le k_N$ 几乎处处，且对每个固定 $R\in SO(N)$ 都有 $\mathcal J((\bigwedge^4 R)J)=\mathcal J(J)$ 几乎处处。取空集最大值为零。对每个 $\varepsilon>0$，令 $K_m=2^{2m-1}-1$，则

$$
\Pr_J\!\left(\max_{j\in\mathcal J(J)}
 \|\rho_{j,[m]}-2^{-m}I\|_1>\varepsilon\right)
 \le 2K_m k_N\exp\!\left(-\frac{(N-2m+1)\varepsilon^2}{2K_m}\right).
$$

固定 $m$、$\log(1+k_N)=o(N)$ 即得依概率趋零。可取固定谱序、按有序能量挑选的有限族，能量不限。按固定子系统的缺陷排序通常破坏旋转不变性。全谱并集需要消耗 $\log D=(N/2-1)\log 2$，小 $\varepsilon$ 时估计失效。原题对闭带 $[-1,1]$ 内全部单位本征向量取上确界，空带记 $2$。这两种空集约定不能互换。

### Audit

* **常数。** 原稿式 (2) 下标有断行笔误，应读作非空偶基数的 $S\subseteq[2m]$。局部 Clifford 基的 Hilbert–Schmidt 范数平方为 $2^m$，奇次期望因宇称消失，Parseval 中的 $2^{-m}$ 正好抵消迹范数平方转 Frobenius 范数平方的 $2^m$。若迹范数缺陷超过 $\varepsilon$，则余下 $K_m$ 项中至少一项绝对值超过 $\varepsilon/\sqrt{K_m}$。
* **球面。** 对 $2\le s=|S|\le2m$，固定前 $s-1$ 个正交方向，剩余空间实维数 $d=N-s+1\ge3$。最后方向均匀。取余空间正交基所得 Hermitian 对合两两反对易，期望向量 $b$ 满足 $\|b\|\le1$，因为以 $b$ 为权的算符和的平方为 $\|b\|^2I$。故可用实球面内积界，替换 $d\ge N-2m+1$ 的方向正确。
* **单谱与可测性。** [有限维原稿][simple] 的交换族中，$s_as_b$ 对所有无序对逐项相等迫使两个符号串仅差整体符号，$n$ 为奇数排除负号。故判别式非零，取实部与虚部的平方和即可套实多项式零集定理。在单谱集用 $\prod_{\ell\ne j}(H_+-\lambda_\ell I)/(\lambda_j-\lambda_\ell)$ 定义投影，重根处补零。偏迹对投影线性，迹范数连续，事件可测，免选本征向量相位。秩一投影的偏迹与 [`marginal`][def63] 在单位本征向量上须给出同一矩阵。
* **随机选态。** 旋转诱导的四次系数变换必须在递增四元组坐标上正交，偶 Clifford 元的自旋实现保持宇称。谱投影消去两种自旋提升的符号。用矩阵系数与投影表述事件后可验证联合可测性，逐个固定旋转的零例外集经 Tonelli 即可交换量词。应先固定原样本和选集，再对独立旋转用并集界。仅将单个固定序号的概率界乘随机选集大小没有依据。

## Haar Extremum #63

**`72365f2` 的 [angular.md][angular] 与 [purity.md][pu1] 两条主链通过独立纸面复核。** 对任意输入态，包括混态，先作宇称平均，令 $U$ 为独立 Haar 正交标架，$F_{2p}$ 为单个 Hermitian Majorana 单项式期望，$D_U=2^m\operatorname{Tr}(\rho_U^2)$ 为归一化局部纯度。$N$ 沿偶数趋于无穷，$p,m$ 各自固定。每个维数先对输入态取上确界，态可依赖 $N$，不能依赖这次抽取的 $U$。

$$
\begin{aligned}
\lim_{N\to\infty}N^{-1}\log\sup_\omega\Pr_U(|F_{2p}^\omega|>a)
 &=\tfrac p2\log(1-a^{2/p}), &&0<a<1,\\
\lim_{N\to\infty}N^{-1}\log\sup_\omega\Pr_U(D_U^\omega>r)
 &=\tfrac m2\log(2-r^{1/m}), &&1<r<2^m.
\end{aligned}
$$

两行均由正宇称真空态达到对数速率。[Bianchi–Hackl–Kieburg 式 (13)](https://arxiv.org/pdf/2103.05416v2#page=3) 已给出随机纯 Gaussian 态的局部协方差奇异值联合密度，[Turkeshi 等附录 A](https://arxiv.org/html/2609.15739v1#A1) 已给出该特例的 Pfaffian 平方矩。两文的模式数对应这里的 $N/2$。[Tarabunga](https://arxiv.org/abs/2606.05066v1) 已使用两份态上的 $\sum_i\gamma_i\otimes\gamma_i$。此次未检出覆盖任意态的一致最优尾界。**主张新意应集中在一致上界和 SYK 推论，避免把真空分布和两份态技巧单列为首创。**

### Independent Check

1. [方差分解][ang1]。实斜块给 $\|Q(B)\|\le1/\sqrt2$，两结果测量的条件增益是 $V^2/(1-\mu^2)$。均值向量误差用对全部单位斜矩阵的一致界，未损失随维数增长的分量数。$\delta_N=N^{-1/8}$ 使增益压过 $O(N^{-1/2})$ 扰动，$L_N=\lceil N^{3/8}\rceil$ 层后，弃权重及累计扰动均为 $O(N^{-1/8})$。一棵树即可处理全部固定偶阶，叶数为 $\exp(o(N))$。纯度回推取系数向量的欧氏范数用三角不等式，空集系数也只损失弃权重。
2. [单项式残差][ang2]。留两个方向的双线性型由方差条件给出 $\|R_{ij}\|_F^2\le2N\delta_N$，其中因子 $2$ 对应实斜矩阵上下三角。按 $|F_{2p}|^{2cN}$ [倾斜][ang3]后，固定其余列，投影长度平方服从 $\mathrm{Beta}(cN+1/2,(N-2p)/2)$，极限为 $q=2c/(1+2c)$。再固定带符号期望后，残向量各方向二阶矩至多 $1/(N-2p)$。按稿中 $b_{j|i}$ 替换后，测试向量只含条件数据，无需假设不同残向量独立。$|f|\ge\eta$ 上截断分母一致有界，先对右旋转取有限网，再选择斜块中各一列。由此取得 $q^{p/2}$。对[对数矩][ang4]使用 $-L_N'\ge0$ 的 Fatou 引理，先避开 $c=0$，再令积分下端趋零，方向正确。
3. [纯度条件投影][pu2]。$M_i$ 的秩至多 $2^{2m-2}$，由 $\operatorname{Tr}(\rho\gamma_i\rho\gamma_i)\ge0$ 得 $0\preceq M_i\preceq A_i I$。按 $D_U^{cN}$ [倾斜][pu3]，秩为 $h$ 时投影球密度的边界幂为 $(N-2m+1-h-2)/2$。固定 $m,c$，秩只有有限种可能，取子列固定秩后允许极限矩阵降秩。对数权函数在内球一致收敛，边界项压低球外积分。一切极大点均满足式 (13)，无需极大点唯一。令 $u=x_i/D_U$，得 $u(1-2c+4cu)\le o_{\Pr}(1)$，从而 $y_i\le\max(0,(2c-1)/(2c+1))+o_{\Pr}(1)$，包括 $c=1/2$。
4. [依样本选择标架][pu4]。条件于其余列及 $z_i$，每个 $F_S$ 和 $X$ 都固定。式 (17) 中的 $-X_{ij}g_i$ 来自正交投影，不能漏。取网只涉及式 (15)、(16)、(18)、(19) 的有界 Lipschitz 量，避开可能秩跳变的投影 $z_i$。先将 $L$ 化为斜块再分别对角化 $X$ 的两个主块，保留组内 $L_{ji}=X_{ij}=0$。每一组分别作极分解，零列可在另一组原列的正交补中补齐。两组各自得到合法态，未把它们拼成同一标架。形式化可用有限网定义好事件，随后逐点选择基，免选可测对角化器。
5. [两份态估计][pu5]。普通张量积中每个 $I+\mathrm i t_i\beta_i\otimes\beta_i$ 的范数为 $\sqrt{1+t_i^2}$。偶阶相位 $\mathrm i^{|S|}$ 恰为两份系数相乘的相位，奇阶因宇称平均消失。式 (22) 的两份表示相乘后只产生每个方向一次的权重 $t_i=\sqrt{y_i}$。Cauchy–Schwarz 给 $D_U\le(1+Y(c))^m+o_{\Pr}(1)$。[积分与下界][pu6] 中令 $t=r^{1/m}$、$c=t/[2(2-t)]$，所得对数率为 $(m/2)\log(2-t)$。真空构造每对列的条件代价为 $(N/2)\log(1-b^2)+o(N)$，其余固定个投影约束只损失趋于一的因子，极限纯度为 $(1+b^2)^m$。

### SYK Consequence

[单项式全谱界][ang5] 的常数为 $(1-2^{-1/p})^{p/2}$。[纯度推论][pu7] 中对整个正宇称谱取并集，增加的对数率为 $(\log 2)/2$，故阈值 $r_*=(2-2^{-1/m})^m$ 以上有指数衰减。由迹范数平方至多 $D_U-1$，加上空带概率，得对每个固定 $m\ge1$、$\varepsilon>0$，

$$
\Pr_J\{\Delta_{N,m}>\sqrt{(2-2^{-1/m})^m-1}+\varepsilon\}\longrightarrow0 .
$$

空带单独核算成立。归一化正宇称迹下 $\tau H^2\to1$、$\mathbb E\tau H^4\to3$，配对给 $\mathbb E\tau H^6\le15$。四次基正交，Poincaré 与 Bessel 给 $\operatorname{Var}(\tau H^4)\le240/\binom N4$。空带时 $W=H^2-I$ 正定，$(\tau W^2)^2\le(\tau W)(\tau W^3)$，左端趋于 $4$，右端趋零，排除高概率空带。**原稿只给出空带概率趋零，不能把全谱尾界的指数速率直接标给空带记 $2$ 的原题。** 常数位于 $(0,1)$，$m=1$ 时为 $1/\sqrt2$。[旧单模稿][old1] 另报严格小于此值的上界，本次未复审该分支。最优性指单个态随机标架下的两个速率，未声称真实本征态族的最大迹范数达到这个常数。后续 [`4aa1bf5` 的最大本征值扩展][pureNext] 未计入 `72365f2` 的复核。

## Quartic Expectation #5

[星形原稿式 (1)][star] 适用于任意偶数 $N\ge10$ 和正宇称单位纯态，$Q_A=-\prod_{a\in A}^{\uparrow}\gamma_a$，$q_A=\langle\psi,Q_A\psi\rangle$，$D=2^{N/2-1}$。置 $L=\binom{N-1}3$、$r=2D-1$，则

$$
 S_4=\sum_{|A|=4}q_A^2
 \ge \frac{NL(L-r)}{6r(N-5)(N-4)}.
$$

固定 $i\in A$ 的向量 $Q_A\psi$ 在实化空间中与 $\mathrm i\psi$ 正交，故可用维数 $r$。不同支撑交一或三点时实 Gram 项为零，交两点时平方为 $q_{A\triangle B}^2$。给定四元集 $C$ 且 $i\notin C$，第二个公共指标有 $N-5$ 种，分配给第一支撑的两点有 $6$ 种，已计顺序。每个 $C$ 出现在 $N-4$ 个星中。由 Welch 界复得原式。右端仅在 $N=10,12,14,16,18$ 为正，落在 Atlas 序列上的只有 $10,18$。$N=18$ 时得 $13260/3577$，除以 $\binom{18}4=3060$ 后为 $13/10731$。

**新意对照。** 同一 Welch 检验取全部 $T=\binom N3$ 个三次 Majorana 向量。它们在相反宇称块内，实维数 $2D$。不同三元组仅交一点时可能贡献非零实 Gram 项，每个四元支撑计 $6(N-4)$ 个有序对，给出对照值 $T(T-2D)/(12D(N-4))$。在 $N=18$ 为 $323/56>13260/3577$。所以星形选择并非取得正下界的必要条件。此处仅作审稿比较，不主张首创。新稿 [size26.md][size] 也使用一、三次向量在四次全零态上的正交性。

[题面][def5] 还要求中心 Poisson 极限和同一尺度的点过程收敛。原稿把纯态界用于单重能级各方向导数，得到 $c_{18}$ 尚依赖[密度几何][density]和[横截穿越][simple]。[旧稿][flat] 在 $N=26$ 已给出 $S_4=0$ 的态。[新稿][supp5] 提出利用实 Clifford 扩张及 Hessian 处理该尺寸，[带权碰撞渐近][contact] 仍限制权重和极限次序。两项新进展均未纳入本次核验或工量。

## Prior Work

[Wehner–Winter](https://arxiv.org/abs/0710.1185v2) 的反对易观测量界和 [Welch 界][welch] 都属标准输入。[He 定理 1.1](https://arxiv.org/html/2609.35024v1) 控制确定方向去局域化，局部投影的秩随 $D$ 增长。[Huang–Tan–Yao](https://arxiv.org/abs/2409.07043v1) 研究宏观子系统熵亏损。[随机费米 Gaussian 态](https://arxiv.org/abs/2609.15739v1) 的分布结果限于特殊态族。[Benigni–Cipolloni](https://arxiv.org/html/2608.03771v3) 在弱去局域化一节给定阶 Clifford 矩阵元平方平均的上界。结合[上一轮论文与 Hexagon 检索](../screen/spectral.md)，未定位到上述精确选态尾界或 $N=18$ 纯态下界的同题论文。不同表述的既有结果仍可能覆盖它们。

## Lean Interface

三家库本次核到的版本与上次一致。[OpenAI 的 GaussianPatternRotation][oai] `231fff3` 处理高斯样本矩阵的旋转，[LaughlinFock][oai2] 处理产生湮灭算符。[Anthropic 的 Singular][ant] `6bb031d` 处理随机矩阵奇异值。两家均未定位到可直接移植的上述结论。主要可用接口来自 [Google DeepMind PaperLib][gdm] `6fbdced`，Lean 4.36.0，[锁定][lock] mathlib `fc4f59e` 与 TauCeti `d91980b`。Atlas 采用 4.37.0-rc1。估算按先在 PaperLib 版本对齐 Atlas 定义，保留授权与来源，整库升级另计。

| 部分 | 核实可用的接口 | 仍需完成 | 净增千行 |
| --- | --- | --- | ---: |
| 共用 | [QubitSpace][qd] 的布尔基与 [Pauli Y][qy] 符合题面。[JordanWignerExt][jw] 有[对称性、平方和反对易关系][car] | 每个位置 $i$ 的 A、B 均多 $(-1)^i$，须换号。连接 `toEuclideanLin`、`EvenSpin` 子矩阵与全空间宇称，建立有序乘积、对称差与迹 | 2–4 |
| #5 星形 | [`card_sq_le_finrank_mul_sum_inner_sq`][welch] 只依赖 Mathlib | 实正交补、维数、支撑对计数与代入 | 1.5–3 |
| #63 局部展开 | [`frobNormSqOf_eq_sum_sq_singularValues`][frob]、[`inner_partialTraceRight_eq_sum`][tr] | `Fin` 转 `range`、`Fin.append` 对应、Clifford 正交基与 Parseval | 2–4 |
| #63 单谱 | [`measure_pi_setOfPred_eval_eq_zero`][zero] 适用无原子有限乘积，[`measurable_eigenvalues₀`][eig] 给有序谱 | 对角见证、判别式、谱序及可测投影。[Kato 投影][kato] 仍需可测性 | 2.5–5 |
| #63 旋转 | [`map_pi_eq_stdGaussian` 与 `stdGaussian_map`][gauss] 给实等距变换保律 | 四阶外幂的正交性、旋转的 Clifford 实现、谱投影协变及定向标架 | 3–7 |
| #63 尾界 | [`measureReal_abs_inner_ge_uniformSphereMeasure_le`][sphere] | 反对易期望向量、球面平均、可测选集并集与极限 | 1.5–3 |

**更正前估。** `SphericalProjection.lean` 直接给出阈值 $t/\sqrt d$ 的双侧界 $2e^{-t^2/2}$，取 $t=\varepsilon\sqrt{d/K_m}$ 即保留原稿常数。无需沿用前次的 $1/32$ 或重证偶矩。该文件依赖 TauCeti 的球面测度和 Beta 分布，不能当成单文件 Mathlib 引理。

按[校准口径](calibration.md)扣除原样移植与定义副本，**#63 单独 11–23 千行，#5 单独 3.5–7 千行，合做 12.5–26 千行**，折合 codex4 周额度约 1.25%–2.6%。只做共用、局部展开与尾界约 5.5–11 千行，须外给单谱可测投影、保律和旋转协变，尚未落实到实际 SYK。#5 如追加单重能级逐坐标导数，[`hasDerivAt_pencil_eigenvalues₀_of_simple`][hf] 可用，另估 0.5–1.5 千行。各项均不含密度极限、角度最优速率或全题。

## Haar Estimate

下表是新稿相对旧表的新增或共用模块，按净增千行计。最费工的是将随 $N$ 变化的标架、条件分布和倾斜测度连接起来。未定位到现成的带倾斜条件分布定理。

| 模块 | 可用接口与主要缺口 | 千行 |
| --- | --- | ---: |
| 两个速率共用 | 方差树、交替形式与残差 3–7。标架条件积分 3–8。旋转协变、有限网与误差传递 3–7。对数矩积分、统一上极限和 Markov 2–4 | 11–26 |
| 单项式上界增量 | [球面坐标平方][beta]、[Beta 幂偏置][pbias]、[均值与方差][bvar] 可用，需补倾斜后的条件核、Hodge 变换和 $p$ 列替换 | 2–5 |
| 纯度上界增量 | 固定秩投影密度和参数一致的极值估计 3–7。双分组、[允许降秩的右极分解][polar]与误差传递 4–9。两份态式 (23)–(24) 1–3 | 8–19 |
| 两个下界共用 | [分块 Pfaffian 乘法][pfa] 可用，需真空期望恒等式、逐对抽列的联合小区间下界和主子式极限 | 3–7 |
| 原题空带 | [实多元 Gaussian 的 Wick 公式][wick]、[全光滑检验函数的 Poincaré 界][poin]，需补高斯坐标转换、可积性与迹矩。[有界导数版本][poinWeak] 不能直接用于 $\tau H^4$ | 2–5 |

* [均匀 Stiefel 测度][stiefel] 是正交群 Haar 的推前，[实 Householder 分解][house] 给出高斯首向量与低维 Haar 的分解。[球面坐标块平方和][bsum] 只给投影长度的 Beta 律。仍需证明固定其余列及投影后残向量的二阶矩，处理投影秩变化，以及 $O(N)$ 标架边际与保宇称 $SO(N)$ 的对应。合并估算中，实际系综的自旋实现及定向变换列入旧表旋转，标架的条件积分列入新表共用。
* [实斜对称标准形][skew] 用单元素族即可，核空间尚须补成二维零块。该文件在 [TauCeti `e0c9948`][skewVersion]，工具链为 4.37.0-rc1，PaperLib 所锁 `d91980b` 没有同路径文件。只计局部移植和适配。极分解要先在另一组原列的正交补中取坐标，避免将补齐的零列放到错误子空间。

| 独立交付 | 去重后的组成 | 净增千行 |
| --- | --- | ---: |
| 任意态的单项式最优率 | 旧表共用、两速率共用、单项式上界及真空下界 | 18–42 |
| 任意态的纯度最优率 | 旧表共用与局部展开、两速率共用、纯度上界及真空下界 | 26–60 |
| SYK 全带正常数上界 | 纯度上界，另加单谱、旋转、空带，省去真空下界 | 30.5–70 |
| 纯度最优率与全带上界 | 全带上界另加真空下界 | 33.5–77 |
| 两个最优率、全带上界及旧选态 | 再加单项式上界增量、旧选态尾界 | 37–85 |

**立项顺序。** 优先把纯度最优率与 SYK 全带推论作为同一数学成果。形式化从公共 Clifford、局部展开及旧选态起步，可提前独立交付。后续先核标架条件积分与低秩投影，再接纯度替换和真空下界。单项式高次矩的整条证明无需作为纯度的前置。合做最后一行约占 codex4 周额度 3.7%–8.5%，不含 #5。未以实际编译或完整依赖移植验证上下端。

[supp63]: https://github.com/ACACIA0047/research-atlas-cache/blob/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/ATTEMPT.md
[sel]: https://github.com/ACACIA0047/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/work/selected-subsystem-eth.md
[atlas]: https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/lean/ResearchAtlas/Foundation/SYK.lean
[def63]: https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/lean/ResearchAtlas/Atlas0063SykStrongSubsystemEth/Definition.lean
[simple]: https://github.com/ACACIA0047/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/work/finite-n-foundation.md
[angular]: https://github.com/ACACIA0047/research-atlas-cache/blob/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/angular.md
[pu1]: https://github.com/ACACIA0047/research-atlas-cache/blob/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/purity.md#L13-L34
[ang1]: https://github.com/ACACIA0047/research-atlas-cache/blob/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/angular.md#L29-L107
[ang2]: https://github.com/ACACIA0047/research-atlas-cache/blob/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/angular.md#L108-L152
[ang3]: https://github.com/ACACIA0047/research-atlas-cache/blob/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/angular.md#L154-L273
[ang4]: https://github.com/ACACIA0047/research-atlas-cache/blob/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/angular.md#L275-L321
[pu2]: https://github.com/ACACIA0047/research-atlas-cache/blob/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/purity.md#L36-L111
[pu3]: https://github.com/ACACIA0047/research-atlas-cache/blob/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/purity.md#L113-L187
[pu4]: https://github.com/ACACIA0047/research-atlas-cache/blob/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/purity.md#L189-L272
[pu5]: https://github.com/ACACIA0047/research-atlas-cache/blob/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/purity.md#L274-L304
[pu6]: https://github.com/ACACIA0047/research-atlas-cache/blob/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/purity.md#L306-L339
[ang5]: https://github.com/ACACIA0047/research-atlas-cache/blob/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/angular.md#L323-L341
[pu7]: https://github.com/ACACIA0047/research-atlas-cache/blob/72365f2cf9c6253471fa8b079e236e2eae4af1eb/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/purity.md#L341-L373
[old1]: https://github.com/ACACIA0047/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/output/report.md#L216-L227
[pureNext]: https://github.com/ACACIA0047/research-atlas-cache/blob/4aa1bf58042368b64340adeabb1ae8e98bc13b53/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/purity.md#L375-L452
[star]: https://github.com/ACACIA0047/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/work/star-gram-density.md
[size]: https://github.com/ACACIA0047/research-atlas-cache/blob/1fd96baf546ea283cbe6dde32199ad6bc83ce2dd/problem/0005-syk-sine2-universality/attempt/20261211-spectral-averaging/size26.md
[def5]: https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/lean/ResearchAtlas/Atlas0005SykSine2Universality/Definition.lean
[density]: https://github.com/ACACIA0047/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/work/density-geometry.md
[flat]: https://github.com/ACACIA0047/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/work/density-upper-bound.md
[supp5]: https://github.com/ACACIA0047/research-atlas-cache/blob/1fd96baf546ea283cbe6dde32199ad6bc83ce2dd/problem/0005-syk-sine2-universality/attempt/20261211-spectral-averaging/ATTEMPT.md
[contact]: https://github.com/ACACIA0047/research-atlas-cache/blob/d3b677597e72d3e0fba4162038fd2019294be760/problem/0005-syk-sine2-universality/attempt/20261211-spectral-averaging/contact.md
[welch]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Geometry/CohnElkies/WelchBound.lean#L69-L80
[oai]: https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Probability/InvariantIsing/Gaussian/GaussianPatternRotation.lean
[oai2]: https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Analysis/LaughlinFock/Covariance.lean
[ant]: https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/lattices/proof/QL/Gauss/RandomMatrix/Singular.lean
[gdm]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/lean-toolchain
[lock]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/lake-manifest.json
[qd]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/QuantumInformation/Defs.lean#L503-L509
[qy]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/QuantumInformation/PauliGroup.lean#L677-L680
[jw]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/QuantumInformation/JordanWignerExt.lean#L94-L110
[car]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/QuantumInformation/JordanWignerExt.lean#L377-L528
[frob]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/Matrix/FrobeniusRayleigh/FrobeniusAPI.lean#L508-L516
[tr]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/TensorProduct/PartialTrace.lean#L342-L357
[zero]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/MeasureTheory/Measure/MvPolynomialZeroLocus.lean#L109-L116
[eig]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Analysis/Matrix/Eigenvalues/Continuous.lean#L42-L78
[kato]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/Matrix/KatoEigenprojector.lean#L398-L411
[gauss]: https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/Probability/Distributions/Gaussian/Multivariate.lean#L125-L143
[sphere]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Probability/Concentration/SphericalProjection.lean#L229-L251
[hf]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/Matrix/PencilVariation.lean#L485-L497
[beta]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Probability/Distributions/Uniform/Sphere/Coordinate.lean#L165-L181
[pbias]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Probability/Distributions/Beta/PowerBias.lean#L41-L48
[bvar]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Probability/Distributions/Beta/Basic.lean#L307-L325
[polar]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/Matrix/RightPolarDecomposition.lean#L267-L273
[pfa]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/ExteriorPower/Pfaffian/Congruence.lean#L384-L396
[wick]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Probability/Distributions/Gaussian/Wick.lean#L132-L140
[poin]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Probability/Concentration/Poincare/Gaussian/Basic.lean#L58-L66
[poinWeak]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Probability/Distributions/Gaussian/Poincare.lean#L313-L322
[stiefel]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/MeasureTheory/Geometric/StiefelConcentration.lean#L385-L410
[house]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Probability/HaarFactorization/HaarMeasure.lean#L536-L547
[bsum]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Probability/Distributions/Uniform/Sphere/Dirichlet.lean#L88-L98
[skew]: https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/InnerProductSpace/SkewSymmetric/NormalForm.lean#L203-L213
[skewVersion]: https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/lean-toolchain
