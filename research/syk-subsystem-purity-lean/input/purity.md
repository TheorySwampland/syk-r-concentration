# 固定模式约化纯度的最优角度大偏差

**结论和范围。** 这里证明，对任意固定模式数 $m$，在任意态中随机旋转子系统，归一化纯度的最坏大偏差率由自由费米真空达到。对 [#63](../../problem.md) 的全带最坏迹范数缺陷，得到高概率上界

$$
 \Delta_{N,m}
 \le \sqrt{(2-2^{-1/m})^m-1}+o_{\Pr}(1).
 \tag{1}
$$

每个固定 $m$ 的常数都严格小于 $1$，也都严格大于 $0$。以下是纸面证明，尚待独立复核。仅在最后的本征态推论中使用随机 Hamiltonian。这个结果仍缺 [原题](../../problem.md) 要求的趋零。

## 定理

沿用 [angular.md](angular.md) 的记号。固定 $d=2m$，$N>d$ 为偶数，$U=(v_1,\ldots,v_d)$ 为 $\mathbb R^N$ 中的均匀正交标架。取任意态 $\omega$ 的宇称平均，限制到这 $d$ 个 Majorana 算符生成的矩阵代数上，所得密度矩阵记作 $\rho_U$。对定宇称态，宇称平均不会改变原态。按任意旋转到标准标架的实现，这是 $m$ 个模式的约化密度矩阵。

对 $S\subseteq[d]$，$|S|$ 为偶数，令 $F_S=F_{|S|}^\omega((v_i)_{i\in S})$，输入按指标递增排列，$F_\varnothing=1$。奇数阶设为零。带次序的下标 $F_{iK},F_{ijK}$ 表示先放所列的 $i$ 或 $i,j$，再按递增次序放 $K$ 中各列，如有重复则值为零。局部 Clifford 单项式在归一化 Hilbert–Schmidt 内积下构成标准正交基。记

$$
 D(U)=2^m\operatorname{Tr}(\rho_U^2)=\sum_{S\subseteq[d]}F_S^2,
 \qquad 1\le D\le2^m.
$$

对每个 $1<r<2^m$，有

$$
 \boxed{\displaystyle
 \lim_{N\to\infty}\frac1N\log
   \sup_{\omega}\Pr_U\{D(U)>r\}
 =\frac m2\log(2-r^{1/m}).}
 \tag{2}
$$

证明的关键是同时构造两份局部态。它们分别在互补的两组方向上放大原态的各阶系数。利用两份态在张量积上的一个酉算符，可以把逐方向的放大倍数合成为整个纯度的约束。

## 方差条件和局部微分

上界先假定 [angular.md 的 (2)](angular.md) 成立，即

$$
 \sup_{|B|\le1}\operatorname{Var}_\omega Q(B)\le\delta_N=N^{-1/8},
 \quad Q(B)=\frac{i}{\sqrt N}\sum_{a<b} B_{ab}\gamma_a\gamma_b,
 \quad |B|^2=\sum_{a<b} B_{ab}^2
$$

对所有实斜矩阵 $B$ 成立。该文的 (3)–(4) 对同一测量树和所有固定偶阶 $s\le d$ 同时适用，因为分裂条件只涉及二次观测量，误差常数可取这有限多个阶数中的最大值。

令 $B_{S,i}$ 为 $F_S$ 关于第 $i$ 个输入的线性泛函表示向量，$i\notin S$ 时设为零。这里取全空间中的向量。写

$$
 \begin{aligned}
 H_i&=\sum_{S\ni i}F_S B_{S,i},&
 X_{\ell i}&=\langle v_\ell,H_i\rangle
             =\sum_K F_{\ell K}F_{iK},&
 x_i&=X_{ii}=\sum_{S\ni i}F_S^2,\\
 \Pi_i&=I_N-\sum_{\ell\ne i}v_\ell v_\ell^{\mathsf T},&
 M_i&=\sum_{S\ni i}(\Pi_i B_{S,i})(\Pi_i B_{S,i})^{\mathsf T},&
 A_i&=D-x_i.
 \end{aligned}
 \tag{3}
$$

$H_i$ 是 $D$ 的环境空间梯度的一半。$X$ 的公式来自把第 $i$ 个输入换成 $v_\ell$，再把该输入移到最前，两个符号相消。特别地 $X$ 对称。固定其余列后，$A_i\ge1$ 和 $M_i$ 已固定，且

$$
 G_i=M_i v_i=\Pi_i H_i=H_i-\sum_{\ell\ne i}v_\ell X_{\ell i},
 \qquad x_i=v_i^{\mathsf T} M_i v_i.
 \tag{4}
$$

这些式子区分了 $B_{S,i}$ 和 $\Pi_i B_{S,i}$。遗漏投影会在以后替换方向时引入额外的内积项。

在 $\Pi_i$ 的像上有 $0\preceq M_i\preceq A_i I$，且 $\operatorname{rank} M_i\le 2^{d-2}$。秩界由 (3) 中包含 $i$ 的偶子集个数给出。为证算符上界，在任意允许的单位方向 $v_i$ 上，有

$$
 A_i-x_i
   = 2^m \operatorname{Tr}
      \big(\rho_U\,\gamma(v_i)\rho_U\,\gamma(v_i)\big)
   \ge 0,
 \tag{5}
$$

其中 $\gamma(v_i)$ 在局部矩阵代数中取值。确实，共轭使含 $i$ 的偶阶单项式反号，其余保号。等式右侧是两正矩阵乘积的迹乘以正常数，故非负。

写 $\Gamma_{ab}=F_2(e_a,e_b)$。对 $i,j\in S$ 且 $i\ne j$，记 $C^S_{ji}$ 为留下第 $j,i$ 两个输入得到的斜矩阵，使 $B_{S,j}=C^S_{ji}v_i$。其余列和输入次序如 $F_S$。设 $\ell^S_{ji}$ 是将 $j,i$ 依此顺序移到最前的置换符号乘 $F_{S\setminus\{j,i\}}$。由 [angular.md 的 (6)](angular.md)，

$$
 C^S_{ji}=\ell^S_{ji}\Gamma+R^S_{ji},
 \qquad \|R^S_{ji}\|_F\le \sqrt{2N\delta_N}+2\sqrt d,
 \qquad \|R^S_{ji}\|_{\mathrm{op}}\le 2 .
 \tag{6}
$$

这里把原来作用于 $\Gamma$ 两侧的投影也计入余项，因为各投影丢掉至多 $d$ 个方向且 $\|\Gamma\|_{\mathrm{op}}\le1$。$R^S_{ji}$ 只依赖于除 $i,j$ 外的列。定义斜矩阵

$$
 L_{ji}=\sum_{S\supseteq\{j,i\}} F_S\ell^S_{ji}
       =\sum_K F_{jiK}F_K,\qquad L_{ii}=0.
 \tag{7}
$$

对 $O\in O(d)$，由各阶交替形式的正交变换律，

$$
 D(UO)=D(U),\qquad
 X(UO)=O^{\mathsf T}X(U)O,\qquad
 L(UO)=O^{\mathsf T}L(U)O.
 \tag{8}
$$

例如 (7) 是将两个交替形式的 $K$ 指标作内积，对每个固定 $|K|$，该内积在相应的外幂上保持不变。$X$ 的变换律同理。

## 纯度倾斜下的单个方向

固定 $c>0$，用 $D(U)^{cN}$ 作密度权重，归一化得到标架分布 $\nu_c$。目标是证明

$$
 D(U)\le \max\left\{1,\frac{4c}{1+2c}\right\}^m+o_{\Pr}(1)
 \quad\text{在 }\nu_c\text{ 下}.
 \tag{9}
$$

本节先只考虑固定的列指标 $i$，并取充分大 $N$ 使 $N-d+1>2^{d-2}+2$。固定其余列，令 $z_i$ 是 $v_i$ 在 $M_i$ 的像上的正交投影，$\xi_i=v_i-z_i$。给定其余列和 $z_i$，所有 $F_S$ 均已固定。因为 $F_S$ 在 $i\in S$ 时只用到 $\langle\Pi_i B_{S,i},v_i\rangle$，而每个 $\Pi_i B_{S,i}$ 都在 $M_i$ 的像中。因此倾斜不影响剩余方向的条件均匀性。若 $h=\operatorname{rank}M_i$，则

$$
 \mathbb E_{\nu_c}\big[\xi_i\xi_i^{\mathsf T}\mid U_{\widehat i},z_i\big]
 \preceq I_N/(N-d+1-h).
 \tag{10}
$$

定义下列只含光滑标架数据的向量，

$$
 \alpha_i=\frac{2c}{D+2c x_i},\qquad
 b_i=\alpha_i G_i,\qquad g_i=v_i-b_i .
 \tag{11}
$$

它们中 $b_i$ 已由其余列和 $z_i$ 决定。我们先证

$$
 \|z_i-b_i\|=o_{\Pr}(1).
 \tag{12}
$$

若 $h=0$，两者均为零。否则取 $M_i$ 像中的正交坐标，$z=z_i$ 在 $h$ 维单位球内的条件密度正比于

$$
 (A_i+z^{\mathsf T}M_i z)^{cN}
 (1-\|z\|^2)^{(N-d+1-h-2)/2}.
$$

这是均匀球面投影密度乘以倾斜因子。写 $A=A_i,\ M=M_i$ 为此坐标下的参数，极限的归一化对数权函数为

$$
 \phi_{A,M}(z)= c\log(A+z^{\mathsf T}M z)+\tfrac12\log(1-\|z\|^2).
$$

$1\le A\le2^m$ 且 $0\preceq M\preceq 2^m I$。最大点均在球内并满足

$$
 \frac{2c Mz}{A+z^{\mathsf T}Mz}=\frac{z}{1-\|z\|^2},
 \qquad
 z=\frac{2c Mz}{A+(1+2c)z^{\mathsf T}Mz}.
 \tag{13}
$$

第二式用第一式与 $z$ 取内积后消去 $1-\|z\|^2$ 得到。

为说明集中对参数一致，假设存在某个固定的正容限，使 (13) 第二式左右相差超过该容限的条件概率不趋零。取子列使 $h$ 固定且 $(A,M)$ 收敛。实际密度的 $1/N$ 倍对数去掉归一化常数后，在任意闭内球上一致收敛到相应的 $\phi$。靠近单位球边界时它一致趋于负无穷，因为对充分大 $N$，$\log(1-\|z\|^2)$ 的系数至少为 $1/4$。故先固定一闭内球包含极限全部最大点，球外函数值比极大值低一固定量。球内由连续性和 (13)，偏离第二式至少该容限的点也与极大值有固定正差距。将这两部分积分与一个最大点的小邻域积分比较，所得概率指数趋零，矛盾。因 $M_i z_i=M_i v_i$，(13) 的第二式给出 (12)。此论证允许秩在不同的条件配置间变化。

记 $y_i=\|b_i\|^2$。由 (12) 及 $z_i$ 是正交投影，

$$
 y_i=\langle v_i,b_i\rangle+o_{\Pr}(1)
     =\frac{2c x_i}{D+2c x_i}+o_{\Pr}(1),\qquad
 x_i\le (D-x_i)y_i+o_{\Pr}(1).
 \tag{14}
$$

最后一个不等式来自 $x_i=z_i^{\mathsf T}M_i z_i$ 和 (5)。设 $u=x_i/D$，式 (14) 蕴含 $u(1-2c+4cu)\le o_{\Pr}(1)$，其中 $0\le u\le1/2$。在这个紧区间上解不等式，得到

$$
 y_i\le Y(c)+o_{\Pr}(1),\qquad
 Y(c)=\max\left\{0,\frac{2c-1}{2c+1}\right\}.
 \tag{15}
$$

## 两组方向的同时替换

### 控制条件依赖

给定 $U_{\widehat i}, z_i$，$g_i$ 是 $\xi_i$ 加上固定向量 $z_i-b_i$。后者依概率趋零且范数一致有界，因为 $d,c$ 固定且 (3)–(4)、(11) 的各项均有界。由 (10)、(12)，任意由这些条件数据决定、范数一致有界的向量 $w$ 都满足 $\langle g_i,w\rangle=o_{\Pr}(1)$。同理，由 (6) 有

$$
 \|R^S_{ji}g_i\|=o_{\Pr}(1)\qquad(i,j\in S,\ j\ne i).
 \tag{16}
$$

确实，$\xi_i$ 项的条件均方至多为 $\|R^S_{ji}\|_F^2/(N-d+1-h)=o(1)$，另一项用算符范数估计即可。

对 $j\ne i$，在 $H_j=\sum_{S\ni j}F_S B_{S,j}$ 中保留 $F_S$ 的数值，仅把 $B_{S,j}$ 内出现的 $v_i$ 换成 $b_i$，所得向量记作 $H_{j|i}$。定义

$$
 \begin{aligned}
 b_{j|i}
  &=\alpha_j\left(H_{j|i}-\sum_{\ell\ne j,i}v_\ell X_{\ell j}
                            -b_i X_{ij}\right),\\
 b_j-b_{j|i}
  &=\alpha_j\left(L_{ji}\Gamma g_i-X_{ij}g_i
            +\sum_{S\supseteq\{i,j\}}F_S R^S_{ji}g_i\right).
 \end{aligned}
 \tag{17}
$$

第二式由 (4)、(6)、(7) 直接展开。第一式中所有量都已由 $U_{\widehat i},z_i$ 固定，且范数有只依赖于 $d,c$ 的界。因此

$$
 \langle g_i,b_{j|i}\rangle=o_{\Pr}(1).
 \tag{18}
$$

对每个偶集 $S\ni i$ 和每个 $J\subseteq S\setminus\{i\}$，把 $F_S$ 的第 $i$ 个输入换成 $g_i$、第 $j\in J$ 个输入换成 $b_{j|i}$，其余保持 $v_\ell$。所得值记为 $Z_{i,S,J}$。它是 $g_i$ 与一个由条件数据确定的一致有界向量的内积，故

$$
 Z_{i,S,J}=o_{\Pr}(1).
 \tag{19}
$$

### 选择标架

所需的一致估计只涉及 (15) 左侧、(16)、(18)、(19)。将其中的 $U$ 换成 $UO$ 后，所有这些量对 $O\in O(d)$ 都有仅依赖于 $d,c$ 的 Lipschitz 界。因为向量 $B_{S,i}$ 与矩阵 $C^S_{ji}$ 来自交替形式，其向量范数与算符范数的变动由每个输入的变动之和控制。其余运算是固定个数的有界张量乘法、加法以及除以 $D+2cx_i\ge1$。这里无需 $z_i$ 连续，(11) 中的 $b_i$ 和 (17) 中的 $b_{j|i}$ 均由上述有界运算给出。

由 (8)，倾斜分布在右乘固定正交矩阵下不变。故对每个固定容限可取足够细的有限 $O(d)$ 网，先在网点和所有指标上取并集，再用 Lipschitz 界。于是 (15)、(16)、(18)、(19) 在所有旋转上同时成立，误差的上确界依 $\nu_c$ 概率趋零。

现在取依赖样本的正交标架。先把 $L$ 旋转为二阶斜块对角形，每块各取一个指标放入 $I$，其余放入 $I'$，两者大小都为 $m$。此时 $L$ 的两个相应主块都为零。再在 $I,I'$ 内分别作正交变换，使 $X$ 的两个主块各自对角化。由 (8)，这两步完成后，对在同一组中的不同 $i,j$ 有

$$
 L_{ji}=X_{ij}=0.
 \tag{20}
$$

以下都在这个共同标架内计算。以 (17) 和一致的 (16) 可得 $b_j-b_{j|i}=o_{\Pr}(1)$，只要 $i,j$ 在同一组且不同。又因 (4) 的投影给出 $\langle v_i,b_j\rangle=0$，由 (18) 可得

$$
 \langle b_i,b_j\rangle
   =-\langle g_i,b_j\rangle=o_{\Pr}(1).
 \tag{21}
$$

### 得到两份物理态的系数

先取组 $I$。对任意偶集 $S$，把 $S\cap I$ 中的输入逐个由 $v_i$ 换成 $b_i$。第 $i$ 步的差项以 $g_i$ 为输入，早先替换过的输入为 $b_j$，$j\in J\subseteq (S\cap I)\setminus\{i\}$。由于 (20)，把这些 $b_j$ 换成 $b_{j|i}$ 只产生 $o_{\Pr}(1)$ 误差，换完后的差项就是 (19)。因此所有偶集的 $F_S$ 在这轮替换后的误差均为 $o_{\Pr}(1)$。

由 (21)，以 $(b_i)_{i\in I}$ 为列的矩阵 $B$ 满足

$$
 B^{\mathsf T}B=\operatorname{diag}(y_i)_{i\in I}+o_{\Pr}(1)
 \quad\text{在算符范数下}.
$$

每列均垂直于 $(v_j)_{j\in I'}$。将极分解中的部分等距延拓为 $W$，使 $W$ 的 $m$ 列为该正交补中的正交标架，且 $B=W(B^{\mathsf T}B)^{1/2}$。因该补空间维数至少为 $m$，即使有零列也可以延拓。固定维数上正半定矩阵的平方根在有界集上一致连续，故 $b_i=\sqrt{y_i}\,w_i+o_{\Pr}(1)$，其中 $w_i$ 是 $W$ 的相应列。

令 $a_S$ 为原态在第 $i\in I$ 列为 $w_i$、第 $j\in I'$ 列仍为 $v_j$ 的正交标架上所得系数。另从共同标架重新出发，只处理 $I'$，得到 $a'_S$。两次构造都使用同一个 $X,L$ 和同一组数 $y_i$，合起来给出

$$
 F_S=\left(\prod_{i\in S\cap I}\sqrt{y_i}\right)a_S+o_{\Pr}(1)
     =\left(\prod_{i\in S\cap I'}\sqrt{y_i}\right)a'_S+o_{\Pr}(1).
 \tag{22}
$$

这两份系数分别来自完整的正交标架，未主张把两组同时换成 $b_i$ 后还保持原来的系数。

## 两份态的估计

对任意一份正交标架产生的系数 $a_S$ 和任意非负实数 $t_i$，有

$$
 \sum_{S\text{ 偶}} a_S^2\prod_{i\in S}t_i
 \le \prod_{i=1}^d\sqrt{1+t_i^2}.
 \tag{23}
$$

记这份标架上的 Majorana 为 $\beta_i$，在两份态的普通张量积上考察

$$
 \prod_{i=1}^d (I+\mathrm i\,t_i\,\beta_i\otimes\beta_i),
$$

这里 $\mathrm i=\sqrt{-1}$。每个因子都是 $\sqrt{1+t_i^2}$ 乘酉算符。展开乘积，在两份相同的宇称平均态下取期望，奇项消失，偶项的虚数因子恰给出 $a_S^2$ 所需的符号。因此该期望等于 (23) 左侧，估计其算符范数即证。

将 (22) 的两种表达式相乘，利用 $I,I'$ 互补并记 $t_i=\sqrt{y_i}$，由 Cauchy–Schwarz 和 (23) 得

$$
 \begin{aligned}
 D
 &=\sum_{S\text{ 偶}} a_S a'_S \prod_{i\in S} t_i + o_{\Pr}(1)\\
 &\le \prod_{i=1}^d \sqrt{1+y_i}+o_{\Pr}(1)
 \le (1+Y(c))^m+o_{\Pr}(1).
 \end{aligned}
 \tag{24}
$$

这就是 (9)。

## 角度概率

对满足方差条件的任意态序列，记 $\Lambda_N(c)=N^{-1}\log\mathbb E_U D^{cN}$。由于 $1\le D\le2^m$，$\Lambda_N(0)=0$，且 $\Lambda_N'(c)=\mathbb E_{\nu_c}\log D$ 一致有界。对 $c>0$ 使用 (9)，积分得

$$
 \limsup_{N\to\infty}\Lambda_N(c)
 \le m\int_0^c \log \max\left\{1,\frac{4s}{1+2s}\right\}ds .
$$

令 $t=r^{1/m}\in(1,2)$，$c=t/[2(2-t)]>1/2$，对 $D>r$ 用 Markov 不等式，得到

$$
 \limsup_{N\to\infty}\frac1N\log\Pr_U\{D>r\}
 \le m\int_{1/2}^c\log\frac{4s}{1+2s}\,ds-cm\log t
 =\frac m2\log(2-t).
$$

这对满足方差条件的态一致，因为可在每个维数选取逼近最坏概率的态。一般态用 [angular.md 的 (4)](angular.md) 的同一棵树，得到

$$
 \|(F_S)_S\|_2
 \le \sum_h w_h\|(F_S^{\omega_h})_S\|_2+o(1)
 \le \max_h\sqrt{D^{\omega_h}(U)}+o(1)
$$

对所有标架成立。空集的误差至多为丢弃的总权重，其余误差由固定个数的单项给出。保留叶子至多 $2^{\lceil N^{3/8}\rceil}$ 个，故可先对任意固定 $1<r'<r$ 在叶子上作并集估计，再令 $r'\uparrow r$。这就证明 (2) 的一般上界。

为证下界，取真空态。在 [angular.md 的真空构造](angular.md) 中选 $\sqrt{r^{1/m}-1}<b<1$，顺序选取 $m$ 对向量。在对数概率为 $\frac{mN}{2}\log(1-b^2)+o(N)$ 的事件上，$U^{\mathsf T}\Gamma U$ 接近由 $m$ 个非零元绝对值为 $b$ 的二阶斜块构成的矩阵。每个偶集的系数是相应主子矩阵的 Pfaffian，故

$$
 D(U)=\sum_{k=0}^m\binom mk b^{2k}+o(1)=(1+b^2)^m+o(1)>r.
$$

令 $b\downarrow\sqrt{r^{1/m}-1}$ 就得到 (2) 的匹配下界。

## 全谱推论

对 [#63](../../problem.md)，由 [angular.md 的全谱推论](angular.md) 所述的简单谱见证和旋转不变性，对整个正宇称谱的本征态作并集估计可得

$$
 \limsup_{N\to\infty}\frac1N\log
 \Pr_J\left\{\sup_{\psi\text{ 为正宇称单位本征态}}
         2^m\operatorname{Tr}(\rho_{\psi,[m]}^2)>r\right\}
 \le \frac{\log 2}2+\frac m2\log(2-r^{1/m}).
 \tag{25}
$$

当 $r>(2-2^{-1/m})^m$ 且 $r<2^m$ 时右侧严格为负。又有

$$
 \|\rho_{\psi,[m]}-2^{-m}I\|_1^2
 \le 2^m\operatorname{Tr}\big((\rho_{\psi,[m]}-2^{-m}I)^2\big)
 =2^m\operatorname{Tr}(\rho_{\psi,[m]}^2)-1.
$$

在非空带上取上确界，再加上趋零的空带概率，即得 (1)。这里 $2-2^{-1/m}<2^{1/m}$，因为 $x+x^{-1}>2$ 对 $x=2^{1/m}>1$ 成立。故 (1) 的上界常数严格小于 $1$。

这里也可直接检验空带概率。令 $\tau$ 表示正宇称归一化迹，$M=\binom N4$，$H=M^{-1/2}\sum_I J_I A_I$，其中 $A_I$ 为题面的带符号四次对合。$N>8$ 时各 $A_I$ 在 $\tau$ 下标准正交，因为不同项的乘积既无标量项也无体积元项。于是 $\tau H^2=M^{-1}\sum_I J_I^2\to1$ 依概率成立。高斯配对给 $\mathbb E\tau H^4=2+M^{-2}\sum_{I,K}(-1)^{|I\cap K|}\to 3$，因两个均匀四元组相交的概率为 $O(1/N)$。同理 $\mathbb E\tau H^6\le15$，因为每种配对所留乘积的归一化迹绝对值至多一。由高斯 Poincaré 不等式和 Bessel 不等式，

$$
 \operatorname{Var}(\tau H^4)
 \le \frac{16}M\mathbb E\sum_I |\tau(A_I H^3)|^2
 \le \frac{16}M\mathbb E\tau H^6=o(1).
$$

若空带，则 $W=H^2-I$ 在正宇称上为正，故 $(\tau W^2)^2\le(\tau W)(\tau W^3)$。而 $\tau W^2\to2$、$\tau W\to0$ 依概率成立，且 $|\tau W^3|\le \tau (H^2+I)^3=O_{\Pr}(1)$，故此事件概率趋零。

(2) 最优的是单态归一化纯度的角度率。没有证明 (1) 对实际 SYK 本征态族为最佳，也没有证明从纯度到迹范数的一步取到等号。真空态的下界涉及给定态的随机方向，没有构造出 SYK 的异常本征态。
