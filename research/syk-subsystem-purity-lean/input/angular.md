# 任意费米态的固定偶阶 Majorana 角度大偏差

**结论和范围。** 本节给出一项纸面证明，尚待独立复核。固定偶阶 $d=2p$，随机正交标架上单个 Clifford 单项式期望的大偏差，按所有态取最坏情形时恰有速率 $-\frac p2\log(1-a^{2/p})$。证明使用任意态的二次观测量方差分解，再在按单项式高次矩倾斜的标架上同时处理 $p$ 个方向。自由费米真空达到此速率。对 [#63](../../problem.md) 可以取整个正宇称谱的并集，得到依赖于 $p$ 的正常数上界。对固定 $p$ 还缺趋零结论。

## 定理

令 $N$ 取偶数，$d=2p\ge 2$ 固定，$d<N$。在 $N$ 个 Majorana 算符生成的矩阵代数上，允许任意态 $\omega$，包括混态。记 $\gamma(v)=\sum_{a=1}^Nv_a\gamma_a$，其中 $v\in\mathbb R^N$，并令 $U=(v_1,\ldots,v_d)$ 为 Haar 均匀正交标架。对任意偶数 $s$ 记

$$
 F_s^\omega(v_1,\ldots,v_s)
   =i^{s/2}\omega\big(\gamma(v_1)\cdots\gamma(v_s)\big)
   \quad\text{在正交标架上},\qquad F_0^\omega=1.
$$

在一般输入上，以乘积的全反对称化延拓成实交替形式，反对称化带 $1/s!$。由 Clifford 关系，正交单位输入给出 Hermitian 对合，故 $|F_s^\omega|\le 1$。一般输入的绝对值至多为输入向量张成的平行多面体体积，进而至多为各向量长度之积。下文省略 $\omega$ 并记 $f(U)=F_d(U)$。

对每个 $0<a<1$，有

$$
 \boxed{\displaystyle
 \lim_{N\to\infty}\frac1N\log
   \sup_\omega\Pr_U\{|F_d^\omega(U)|>a\}
    =\frac p2\log(1-a^{2/p}).}
 \tag{1}
$$

下界的态可取正宇称。上界对态一致，因此也适用于观察样本后固定的任意态，前提是接下来独立抽取标架。

## 二次观测量的方差分解

给实斜矩阵 $B$ 配置范数 $|B|^2=\sum_{a<b} B_{ab}^2=\|B\|_F^2/2$。考虑

$$
 Q(B)=\frac{i}{\sqrt N}\sum_{a<b}B_{ab}\gamma_a\gamma_b,
 \qquad |B|\le1.
$$

将 $B$ 正交化为二阶斜块，用 Cauchy–Schwarz 估计各块系数的绝对值之和，得 $\|Q(B)\|_{\mathrm{op}}\le 1/\sqrt 2$。由反对易关系直接算出

$$
 [Q(B),\gamma(v)]=2iN^{-1/2}\gamma(Bv),\qquad
 [Q(B),Q(D)]=2iN^{-1/2}Q([B,D]).
$$

因此只要 $X$ 是固定阶正交标架单项式或任意 $Q(D)$ 且 $|D|\le1$，就有 $\|[Q(B),X]\|_{\mathrm{op}}\le C_d N^{-1/2}$。第二个估计用到 $|[B,D]|\le 2|B||D|$。

称态满足方差条件，若

$$
 \sup_{|B|\le1}\operatorname{Var}_{\omega} Q(B)
 \le \delta_N,\qquad \delta_N=N^{-1/8}.
 \tag{2}
$$

下面把任意态的固定阶交替形式一致逼近为至多 $\exp(o(N))$ 个满足 (2) 的态的加权和，总权重至多一。

若某态不满足 (2)，选一个违反条件的 $B$，记 $Q=Q(B)$，进行一次两结果测量。定义

$$
 M_\pm=\sqrt{(I\pm Q)/2},\qquad
 w_\pm=\omega(M_\pm^2),\qquad
 \omega_\pm(X)=\omega(M_\pm X M_\pm)/w_\pm.
$$

两个权重都为正。因 $\|Q\|_{\mathrm{op}}\le1/\sqrt2$，平方根幂级数的一阶逐项范数界可求和，即 $\|[M_\pm,X]\|_{\mathrm{op}}\le C\|[Q,X]\|_{\mathrm{op}}$，常数与维数无关。又有 $\sum_\pm M_\pm^2=I$，故上述两类 $X$ 均满足

$$
 \left|\sum_\pm w_\pm\omega_\pm(X)-\omega(X)\right|
  \le \left\|\sum_\pm M_\pm [X,M_\pm]\right\|_{\mathrm{op}}
  \le C_d N^{-1/2}.
 \tag{3}
$$

令 $x(\omega)$ 是以 $\sum_{a<b}B_{ab}D_{ab}$ 为内积时，线性泛函 $B\mapsto\omega(Q(B))$ 的表示向量，故 $|x(\omega)|^2\le1/2$。写 $x_\pm=x(\omega_\pm)$ 和 $\bar x=\sum_\pm w_\pm x_\pm$。由 (3) 对全部 $Q(D)$ 的一致性，$|\bar x-x(\omega)|\le C N^{-1/2}$。写 $\mu=\omega(Q),\ V=\operatorname{Var}_\omega Q$，直接计算得到

$$
 w_\pm=(1\pm\mu)/2,\qquad
 \omega_\pm(Q)=\mu\pm V/(1\pm\mu),\qquad
 \sum_\pm w_\pm\omega_\pm(Q)=\mu.
$$

沿 $B$ 的分量即给出

$$
 \sum_\pm w_\pm |x_\pm|^2
 =|\bar x|^2+\sum_\pm w_\pm|x_\pm-\bar x|^2
 \ge |x(\omega)|^2-C N^{-1/2}+\frac{V^2}{1-\mu^2}.
$$

在充分大 $N$ 时，每次这样的分裂使条件平均的 $|x|^2$ 至少增加 $\delta_N^2/2$。满足条件的分支停止，其余继续，最多进行 $L_N=\lceil N^{3/8}\rceil$ 层。若第 $j$ 层未满足条件的总权重为 $b_j$，则 $b_j$ 非增，且由 $|x|^2\le1/2$ 得

$$
 b_{L_N}\le L_N^{-1}\sum_{j=0}^{L_N-1} b_j
 \le (L_N\delta_N^2)^{-1}=O(N^{-1/8}).
$$

丢弃这些未完成的分支，在每层按分支权重使用 (3)，其余叶子的态和权重记为 $\omega_h,w_h$。得到

$$
 \sup_U\left|F_d^\omega(U)-\sum_h w_h F_d^{\omega_h}(U)\right|
 \le C_d L_N N^{-1/2}+b_{L_N}=o(1),\qquad
 \sum_h w_h\le1,\qquad \#\{h\}\le2^{L_N}.
 \tag{4}
$$

该树只需根据原态选取一次，完全独立于标架。后续并集界只用叶子满足 (2) 和总个数为 $\exp(o(N))$。即使原态是精确本征态，叶子也无需是本征态。

## 留下两个方向的矩阵

此节及以下的倾斜论证假设 (2)。设 $\Gamma$ 为实斜矩阵，$\Gamma_{ab}=F_2(e_a,e_b)$，由交替形式界有 $\|\Gamma\|_{\mathrm{op}}\le1$。固定一组 $d$ 标架，并以 $U_{\widehat{ij}}$ 表示按原次序留下除第 $i,j$ 外的所有列。令 $\Pi_{ij}$ 为这 $d-2$ 列的正交补投影。对 $i<j$，令

$$
 \ell_{ij}=(-1)^{j-i-1} F_{d-2}(U_{\widehat{ij}}),\qquad
 u^{\mathsf T} C_{ij} v
 = F_d(v_1,\ldots,u\ {\rm at}\ i,\ldots,v\ {\rm at}\ j,\ldots,v_d).
$$

令 $\ell_{ji}=-\ell_{ij},\ C_{ji}=-C_{ij}$，对角为零。每个 $C_{ij}$ 是实斜矩阵，满足 $C_{ij}=\Pi_{ij} C_{ij}\Pi_{ij}$ 且 $\|C_{ij}\|_{\mathrm{op}}\le1$。用 $B_i$ 记第 $i$ 个输入的线性泛函的表示向量，故对所有 $j\ne i$ 有

$$
 f=\langle B_i,v_i\rangle,\qquad B_i=C_{ij}v_j,\qquad
 \|B_i\|\le1,\qquad B_i\perp v_j.
 \tag{5}
$$

一个重要估计是

$$
 R_{ij}=C_{ij}-\ell_{ij}\Pi_{ij}\Gamma\Pi_{ij},\qquad
 \|R_{ij}\|_F^2\le 2N\delta_N.
 \tag{6}
$$

为证此式，在 $\Pi_{ij}$ 的像上取正交基。把待填的两个算符移到前面，置换符号为 $(-1)^{j-i-1}$。对任意支撑在此正交补上的实斜矩阵 $D$，$|D|\le1$，以 $A$ 表示其余 $d-2$ 个方向的 Hermitian 单项式，得到

$$
 \frac1{\sqrt N}\left|\sum_{a<b}D_{ab}(R_{ij})_{ab}\right|
   =\left|\omega\big(A(Q(D)-\omega(Q(D))I)\big)\right|
   \le\sqrt{\delta_N}.
$$

这里 $A$ 与该正交补上的二次算符对易，且 $A^2=I$。对 $D$ 取上确界即得 (6)。

矩阵 $\ell=(\ell_{ij})$ 是 $F_{d-2}$ 在此标架内的 Hodge 对偶。具体地，把 $U$ 换成 $UO$，$O\in O(d)$，则

$$
 f(UO)=\det(O) f(U),\qquad
 \ell(UO)=\det(O)\,O^{\mathsf T}\ell(U)O.
 \tag{7}
$$

第二式由 $d-2$ 阶子式与互补二阶子式的关系直接得到。因此总能在标架内旋转，使 $\ell$ 呈二阶斜块对角形，从每块取一个指标得到集合 $I$，其大小为 $p$，且不同 $i,j\in I$ 满足 $\ell_{ij}=0$。这一旋转可能依赖标架，下一节先在所有旋转上一致地控制误差。

## 标架上的高次矩倾斜

固定 $c>0$。若 $f$ 恒零则上界自动成立，否则令 $\nu_c$ 是相对于 Haar 标架测度、密度正比于 $|f|^{2cN}$ 的概率测度。设

$$
 q=\frac{2c}{1+2c}.
$$

本节要证，对任意满足 (2) 的态序列以及任意 $\epsilon>0$，

$$
 \nu_c\{|f|> q^{p/2}+\epsilon\}\longrightarrow0.
 \tag{8}
$$

### 单个方向的条件分布

在 $\nu_c$ 下固定除第 $i$ 列以外的所有列。其余列张成空间的正交补维数为 $D=N-d+1$。由 (5)，$B_i$ 已固定，且在此正交补中。$B_i=0$ 的条件配置在倾斜后的边际测度下为零测集。记

$$
 b_i=\frac{f}{\|B_i\|^2}B_i,\qquad g_i=v_i-b_i.
$$

给定其余列，$v_i$ 的球面分布乘以 $|\langle v_i,B_i\rangle|^{2cN}$ 再归一化，故

$$
 \|b_i\|^2 \sim
  \operatorname{Beta}\left(cN+\tfrac12,\tfrac{D-1}2\right)
  \ \longrightarrow\ q \quad\text{依概率}.
 \tag{9}
$$

这里使用了均匀球面坐标平方的 Beta 密度，亦即一个标准高斯平方除以 $D$ 个独立标准高斯平方之和的分布。由 Beta 均值和方差公式，均值趋于 $q$，方差为 $O(1/N)$。再条件于带符号的 $f$，$b_i$ 已固定，$g_i$ 在垂直于其余列和 $B_i$ 的 $D-1$ 维空间中均匀分布于半径 $\sqrt{1-\|b_i\|^2}$ 的球面。特别地

$$
 \mathbb E_{\nu_c}(g_i g_i^{\mathsf T}\mid U_{\widehat i}, f)
 \preceq \frac{I_N}{D-1}.
 \tag{10}
$$

### 消去其余方向对条件残差的依赖

固定 $0<\eta<1$，只在事件 $|f|\ge\eta$ 上使用下面各近似。在该事件中 $\|B_i\|\ge\eta$。根据 (6) 和 (10)，因为 $R_{ji}$ 与 $v_i$ 无关，有

$$
 \mathbb E_{\nu_c}\|R_{ji}g_i\|^2\le\frac{2N\delta_N}{D-1}=o(1).
 \tag{11}
$$

对 $j\ne i$ 定义

$$
 B_{j|i}=C_{ji} b_i,\qquad
 b_{j|i}=\frac{f B_{j|i}}{\max\{\|B_{j|i}\|^2,\eta^2\}}.
$$

这些量在给定 $U_{\widehat i}, f$ 后均已固定，且 $\|b_{j|i}\|\le 1/\eta$。若 $\ell_{ji}=0$，则在 $|f|\ge\eta$ 上由 (5)、(6) 有

$$
 \|B_j-B_{j|i}\|=\|R_{ji}g_i\|,\qquad
 \|b_j-b_{j|i}\|\le C_\eta\|R_{ji}g_i\|.
 \tag{12}
$$

第二个不等式用到带截断分母的向量函数在单位球上 Lipschitz，并利用 $\|B_j\|\ge\eta$ 使截断对 $b_j$ 不生效。

对任何 $J\subseteq\{1,\ldots,d\}\setminus\{i\}$，记

$$
 Y_{i,J}=F_d(y_1,\ldots,y_d),\qquad
 y_i=g_i,\quad y_j=b_{j|i}\ (j\in J),\quad
 y_j=v_j\ (j\notin J\cup\{i\}).
$$

给定 $U_{\widehat i}, f$，除了 $g_i$ 的输入都已固定。交替形式的长度界和 (10) 给出

$$
 \mathbb E_{\nu_c}|Y_{i,J}|^2
   \le \eta^{-2|J|}/(D-1)=o(1).
 \tag{13}
$$

这里对每个 $J$ 都有估计，不需要预先确定将从各斜块选出哪些指标。

### 允许依样本旋转

对固定 $O\in O(d)$，$\nu_c$ 下的 $UO$ 与 $U$ 同分布，见 (7)。在 $|f|\ge\eta$ 上，下列量都作为 $O$ 的函数在 $UO$ 上计算，

$$
 \big|\|b_i\|^2-q\big|,\qquad \|R_{ji}g_i\|,\qquad
 |Y_{i,J}|.
 \tag{14}
$$

它们关于 $O$ 的 Lipschitz 常数可取为只依赖于 $d,\eta$ 的常数。确实，标架列变动对交替形式的影响由逐个输入相减控制。再对一个或两个单位测试向量取上确界，即得 $B_i$ 的向量范数和 $C_{ij}$ 的算符范数的同类界。投影 $\Pi_{ij}$ 是单位阵减去 $d-2$ 个列向量的外积之和，$\|\Gamma\|_{\mathrm{op}}\le1$，故 $R_{ji}$ 具有算符范数 Lipschitz 界。其余分母下界为 $\eta^2$，所有输入的长度也有固定上界。最后，$|f(UO)|=|f(U)|$ 保证同一事件适用于每个旋转。

因此对每个固定误差容限，取与 $N$ 无关的足够细的有限 $O(d)$ 网，在网点上对 (9)、(11)、(13) 作有限并集估计，再由上述 Lipschitz 界推广。得到

$$
 \mathbf1_{\{|f|\ge\eta\}}
  \sup_{O\in O(d)}\max_{i,j,J}
  \left(\big|\|b_i\|^2-q\big|+\|R_{ji}g_i\|+|Y_{i,J}|\right)(UO)
  \xrightarrow[\nu_c]{\Pr}0,
 \tag{15}
$$

其中 $j\ne i$，$i\notin J$，并约定在 $|f|<\eta$ 上左侧直接为零。这里先作一致估计，随后才能选择由样本决定的旋转。

### 同时使用一半的方向

应用 (7) 选取斜块标架，并从每块选一个指标构成 $I$。在此标架中依次把 $i\in I$ 的输入 $v_i$ 换成 $b_i$。第 $i$ 步的差是以 $g_i$ 为第 $i$ 个输入的交替形式，早先替换过的输入 $j\in J\subseteq I\setminus\{i\}$ 已是 $b_j$。由于 $\ell_{ji}=0$，可以用 (12) 把这些 $b_j$ 全部换成 $b_{j|i}$，总代价至多为 $C_{d,\eta}\max_{j\ne i}\|R_{ji}g_i\|$。换完后，差项恰为 $Y_{i,J}$。由 (15)，在 $|f|\ge\eta$ 上全部步骤的误差总和依 $\nu_c$ 概率趋零。

因此在该事件上，由交替形式的长度界和 (15)，

$$
 |f(U)|\le \prod_{i\in I}\|b_i\|+o_{\Pr}(1)
   = q^{p/2}+o_{\Pr}(1).
$$

取 $\eta<q^{p/2}$ 即证 (8)。这个步骤只用每个条件残差对其余替换项的单独估计，未假设各个 $g_i$ 共同独立。

## 从矩推回球面概率

仍先假定 (2)。对 $c>0$ 定义

$$
 L_N(c)=\frac1N\log\int |f|^{2cN}\,dU.
$$

此处 $dU$ 为 Haar 概率测度，若 $f$ 恒零可跳过该维数。由于 $x^\alpha|\log x|$ 对每个 $\alpha>0$ 在 $(0,1]$ 上有界，可在紧含于 $(0,\infty)$ 的区间上求导，

$$
 L_N'(c)=2\mathbb E_{\nu_c}\log |f|\le 0.
$$

由 (8) 和 $\log|f|\le0$，对每个固定 $c>0$ 有 $\limsup_N L_N'(c)\le p\log(2c/(1+2c))$。在 $[b,c]$ 上对 $-L_N'$ 用 Fatou 引理，并用 $L_N(b)\le0$，随后令 $b\downarrow0$。可得

$$
 \limsup_N L_N(c)
 \le p\int_0^c \log\frac{2s}{1+2s}\,ds
 =\frac p2\big(2c\log(2c)-(1+2c)\log(1+2c)\big).
 \tag{16}
$$

对 $\{|f|>a\}$ 使用 Markov 不等式，从 (16) 的右侧减去 $2c\log a$，取 $2c/(1+2c)=a^{2/p}$ 即得 (1) 的上界。以上结论对每个满足 (2) 的态序列成立，因而可在每个维数选取逼近最坏值的态，得到对这些态一致的上界。

最后回到一般态。固定 $a'<a$ 且 $a'>0$。由 (4)，充分大 $N$ 时，原态事件 $|F_d^\omega|>a$ 蕴含至少有一片保留叶子满足 $|F_d^{\omega_h}|>a'$。叶子至多 $2^{\lceil N^{3/8}\rceil}$ 片，故并集界在 $N^{-1}\log$ 尺度上不改变指数。令 $a'\uparrow a$ 即证一般上界。

## 真空态的下界

取 Jordan–Wigner 自旋真空 $|0\rangle^{\otimes N/2}$，它有正宇称。此时 $\Gamma$ 是正交斜矩阵，标准二阶块的上三角元为 $-1$，并且

$$
 F_{2p}(U)=\operatorname{Pf}(U^{\mathsf T}\Gamma U).
 \tag{17}
$$

可直接在坐标基上检验。若所取坐标没有成对出现，单项式在至少一处自旋有翻转，期望与 Pfaffian 都为零。若全成对出现，按顺序每对贡献 $-1$。由交替多线性即得一般标架的式子。

固定 $a^{1/p}<b<1$。顺序抽取 $p$ 对列。每对的第一列 $u$ 取在前面各列的正交补中，并要求它与各前列的 $\Gamma$ 像的内积绝对值不超过 $N^{-1/4}$。给定任何先前标架，由球面二阶矩和固定个数的并集界，此事件的条件概率为 $1-o(1)$。将 $\Gamma u$ 投影到前列和 $u$ 的正交补内，长度为 $1-o(1)$，记其归一化为 $h$。要求当前第二列 $v$ 与 $h$ 的内积落在 $[b,b+1/N]$。球面坐标密度正比于 $(1-y^2)^{(D'-3)/2}$，其中 $D'=N-O_p(1)$，归一化常数的对数为 $O(\log N)$，故该要求的对数概率为

$$
 \frac N2\log(1-b^2)+o(N).
$$

还可要求 $v$ 与各前列的 $\Gamma$ 像的内积为 $o(1)$，条件概率损失因子为 $1-o(1)$。确实，$h$ 与 $\Gamma u$ 距离为 $O_p(N^{-1/4})$，而 $\Gamma u$ 与各前列的 $\Gamma$ 像正交。给定与 $h$ 的内积后，$v$ 的剩余方向均匀，可再次用球面二阶矩取误差 $N^{-1/4}$。这些估计对既有符合要求的前列一致，此处 $O_p$ 的下标只表示常数可依赖固定整数 $p$。

于是 $U^{\mathsf T}\Gamma U$ 的各二阶对角块的非零元绝对值为 $b+o(1)$，不同块间的元素均为 $o(1)$。由 (17)，$|F_{2p}|=b^p+o(1)>a$。乘上各步概率，再令 $b\downarrow a^{1/p}$ 即得 (1) 的下界。

## 对本题的推论

取 $N=8k+2$。对任何固定 $p\ge1$ 和任意给定的 $2p$ 个不同 Majorana 坐标，记对应的 Hermitian 单项式为 $A$。有

$$
 \Pr_J\left\{
   \sup_{P_N\psi=\psi,\ \|\psi\|=1,\ H_N\psi=E\psi}
     |\langle\psi,A\psi\rangle|>
     (1-2^{-1/p})^{p/2}+\epsilon
 \right\}\longrightarrow0
 \qquad(\epsilon>0).
 \tag{18}
$$

这里 $E$ 可取任意本征值。为核对整个本征空间的量词，可用实四次 Hamiltonian $\sum_{j=2}^{n}2^j Z_1Z_j$ 作为正宇称谱简单的见证。其本征值唯一确定 $Z_1 Z_j$ 的全部符号，而翻转全部 $n$ 个符号因 $n$ 奇而改变宇称。故正宇称子空间的判别式是非零多项式，高斯抽样下几乎处处无简并。

固定样本后，在整个正宇称谱的 $2^{N/2-1}$ 个单位本征态代表上对 (1) 的上界作并集估计。再利用独立 $SO(N)$ 旋转在四次系数空间上正交、在自旋空间上由保宇称的酉共轭实现，即回到原样本律。前者由四阶外幂给出，后者可由坐标平面旋转的生成元 $\gamma_i\gamma_j/2$ 直接检验。由于 $2p<N$，所用各列的边际就是上述 Haar 标架分布。概率指数上界为 $\frac{\log 2}{2}+\frac p2\log(1-a^{2/p})$，其在 (18) 的阈值以上严格为负。有限个乃至 $\exp(o(N))$ 个预先给定的相同阶数标架也可同时控制。

这一步沿用[旧单元的选态旋转](https://github.com/ACACIA0047/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/work/selected-subsystem-eth.md)，替换了单态角度尾界。$p=1$ 时 (18) 只到 $1/\sqrt2$，$p=2$ 时到 $1-1/\sqrt2$。真空下界说明，继续只按任意单态估计再乘本征态数，不能对每个固定 $p$ 得到任意小阈值。仍需使用精确四次本征态的额外结构，或其作为同一样本中一族态的联合约束。原题的空带约定与整个固定子系统的迹范数也须保留。
