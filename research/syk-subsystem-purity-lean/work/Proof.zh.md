# 任意态的 Haar 局域纯度与四次 SYK 的全带推论

这是双语稿的中文证明稿。数学论证使用 [纯度稿](../input/purity.md)、[角度稿](../input/angular.md) 与 [选态稿](../input/original/selected-subsystem-eth.md)，下文给出适合有限维形式化的变体。下述主定理、真空匹配、全谱与闭带推论以及选态定理均已在 Lean 验证。[定理对照](Result.md) 区分正式证明与文中的等价推导。[验收记录](Audit.md) 给出实际公理和构建范围。

## 定理

令 $N=2n$，采用 [题面](../input/problem.md) 的 Jordan–Wigner 表示，$\gamma(v)=\sum_a v_a\gamma_a$。固定 $m\ge1$，$d=2m<N$。在任意密度矩阵 $\omega$ 上先按宇称平均，再限制到 Haar 正交标架 $U=(v_1,\ldots,v_d)$ 对应的 Clifford 子代数。所得密度矩阵为 $\rho_U$。置 $D_\omega(U)=2^m\operatorname{Tr}(\rho_U^2)$。则对 $1<r<2^m$，

$$
\lim_{n\to\infty}\frac{1}{2n}\log\sup_{\omega}
\Pr_U\{D_\omega(U)>r\}
=\frac m2\log(2-r^{1/m}).
$$

上确界允许输入态随尺寸改变。每个概率都对一个预先固定的态计算。正宇称真空给出匹配下界。

对 $n=4(j+1)+1$，取独立标准实高斯、递增四元组和题面的归一化
$H=-\binom{N}{4}^{-1/2}\sum_{a<b<c<e}J_{abce}\gamma_a\gamma_b\gamma_c\gamma_e$。
对正宇称全谱全部单位本征向量同时取局域纯度的上确界，超过 $r$ 的概率有对数上率

$$
\frac{\log 2}{2}+\frac m2\log(2-r^{1/m}).
$$

此处对数上率意为每个 $\eta>0$ 下，概率最终至多为 $\exp(N(\text{上率}+\eta))$，允许概率为零。令 $\Delta$ 取闭带 $[-1,1]$ 中全部正宇称单位本征向量的首 $m$ 个自旋约化态相对 $2^{-m}I$ 的最大迹范数缺陷，空带记 $2$。则每个 $\varepsilon>0$ 都满足

$$
\Pr\{\Delta>\sqrt{(2-2^{-1/m})^m-1}+\varepsilon\}\longrightarrow0.
$$

最优性仅指单态角度概率。该常数严格介于 $0$ 与 $1$，尚缺 Atlas 原题要求的趋零上界。

## 系数与方差

对偶子集 $S$，令 $F_S$ 为按递增顺序的 $i^{|S|/2}\prod_{j\in S}\gamma(v_j)$ 的期望。偶阶在一般输入上用除以阶乘的交替化延拓。奇阶系数取零。共轭每个生成元给出的符号区分不同支撑，故局部有序词在归一化迹内积下构成正交基。因而

$$
D=\sum_S F_S^2,\qquad 1\le D\le2^m,\qquad
\|\rho_U-2^{-m}I\|_1^2\le D-1.
$$

最后一步对 $2^m$ 个奇异值用 Cauchy–Schwarz，展开中心化的平方迹。空项为一。

对实斜矩阵 $B$ 取 $|B|^2=\sum_{a<b}B_{ab}^2\le1$，令
$Q(B)=iN^{-1/2}\sum_{a<b}B_{ab}\gamma_a\gamma_b$。
用半倍全矩阵和及对每行的生成元等距性，得
$\|Q(B)\|\le(2\sqrt N)^{-1}\sum_a\|B_{a\cdot}\|\le1/\sqrt2$。
反对易关系给出 $[Q(B),\gamma(v)]=2iN^{-1/2}\gamma(Bv)$。对任意固定阶单位方向的词以及所有 $Q(C), |C|\le1$，交换子一致为 $O_m(N^{-1/2})$。后二次族的估计还用到 $[Q(B),Q(C)]=2iN^{-1/2}Q([B,C])$。

称所有 $Q(B)$ 的方差均不超过 $\delta=N^{-1/8}$ 的态为好态。对其余态选一个违反者 $Q$，用 $M_\pm=\sqrt{(I\pm Q)/2}$ 作两结果测量。置 $w_\pm=\omega(M_\pm^2)$，子态 $\omega_\pm(X)=\omega(M_\pm X M_\pm)/w_\pm$。有 $w_\pm>0$，$\|I-M_\pm\|\le2/3$。恒等式

$$
2[M,X]=[M^2,X]+(I-M)[M,X]+[M,X]\,(I-M)
$$

给出 $\|[M_\pm,X]\|\le3\|[Q,X]\|/4$，故上述两类期望的加权平均漂移至多 $O_m(N^{-1/2})$。对 $Q(C)$ 的一致性保证二次均值向量的漂移也满足这个界，没有坐标数因子。

记二次均值向量的模平方为 $E\le1/2$。若 $\mu=\omega(Q)$、$V=\operatorname{Var}_\omega Q$，则子态沿 $B$ 的均值为 $\mu\pm V/(1\pm\mu)$，两点方差为 $V^2/(1-\mu^2)$。故充分大时 $E$ 的条件平均增益至少 $g=\delta^2/2$。由逐项平方的凸性与系数有界性有 $D\le\sum w_\pm D_\pm+e$，其中 $e=O_m(N^{-1/2})$。

在深度 $k$ 内遇好态即停。若所有已停叶子的纯度至多 $R\ge0$，则

$$
kg(D-R-ke)\le2^m(1/2-E).
$$

对 $k=0$ 以及根已好时直接成立。否则对子树用 $k-1$ 的结论取加权平均，右端因增益少 $2^m g$，这足以支付最后一份 $g(D-R-ke)$。取 $k=\lceil N^{3/8}\rceil$ 得 $ke\to0$、$kg\to\infty$。于是任意固定稍低阈值下，至多 $2^k$ 个好态的事件即可覆盖原事件。同一集合用于所有标架。

## 倾斜与单列估计

在好态上用密度正比于 $D^{cN}$ 的测度 $\nu_c$，其中 $c>0$ 固定。以下常数允许依赖 $m,c$。对 $i\in S$，以 $B_{S,i}$ 表示 $F_S$ 对第 $i$ 个输入的实线性泛函。令 $\Pi_i$ 投影到其余列的正交补。使用原稿的记号

$$
\begin{aligned}
x_i&=\sum_{S\ni i}F_S^2,& A_i&=D-x_i,\\
H_i&=\sum_{S\ni i}F_SB_{S,i},&
X_{ji}&=\langle v_j,H_i\rangle=\sum_K F_{jK}F_{iK},\\
M_i&=\sum_{S\ni i}(\Pi_iB_{S,i})(\Pi_iB_{S,i})^\mathsf{T},&
G_i&=M_i v_i=H_i-\sum_{j\ne i}X_{ji}v_j.
\end{aligned}
$$

带序下标将所列输入移至最前，出现重复时取零。固定其余列后，$A_i\ge1$、$M_i$ 均已固定，且 $D=A_i+\langle v_i,M_i v_i\rangle$。局部共轭 $\rho\mapsto\gamma_i\rho\gamma_i$ 反转含 $i$ 的偶项，故 $A_i-x_i=2^m\operatorname{Tr}(\rho\gamma_i\rho\gamma_i)\ge0$。这对所有允许的新列成立，从而 $0\le M_i\le A_i I$，秩至多 $2^{d-2}$。

将 $M_i$ 除以 $A_i$ 得 $0\le M\le I$。令 $u=v_i$，所在球面的环境维数为 $h=N-d+1$。写 $q=\langle u,Mu\rangle$、$k=2c$、$\beta=1+(1+k)q$，

$$
b=\frac{kMu}{\beta}=\frac{2cG_i}{D+2cx_i},\qquad g=u-b.
$$

给定其余列后，球面密度正比于 $(1+q)^{cN}$。可等价地在固定初始标架的未用方向上独立右乘一次 Haar 变换，用 Tonelli 把每条球面上的不等式乘回其未归一化质量，免去条件版本的选择。

对固定向量 $w$ 置 $z=\langle w,u\rangle$。球面切向场 $w-zu$ 的散度为 $-(h-1)z$。对带密度的切向场乘光滑测试函数 $f$ 积分分部得

$$
N\,\mathbb E\left[\frac{\beta}{1+q}\langle w,g\rangle f\right]
=\mathbb E\left[df(w-zu)+(N+1-h)zf\right].
$$

Lean 对平面旋转下的不变积分求导，再对坐标求和来证明这一分部积分式。取多项式 $f=\beta\langle w,g\rangle=\beta z-k\langle w,Mu\rangle$。因 $0\le M\le I$ 和 $\|w-zu\|\le2\|w\|$，有 $|f|\le2(1+k)\|w\|$ 和 $|df(w-zu)|\le8(1+k)\|w\|^2$。左边由 $\beta\ge1$、$1+q\le2$ 至少为 $N\mathbb E\langle w,g\rangle^2/2$。代入 $N+1-h=2m$ 得

$$
\mathbb E\langle w,g\rangle^2\le\frac{(16+8m)(1+2c)}{N}\|w\|^2 .
$$

只用方向二阶矩即可。对 $M$ 的像取正交基求和，得 $\|P_{\mathrm{im}M} g\|=o_{\Pr}(1)$。记 $a=\langle u,b\rangle$、$y=\|b\|^2$，则 $a-y=\langle g,b\rangle=o_{\Pr}(1)$。由 $M^2\le M$，
$y\le k a-(1+k)a^2$。故 $y\le Y(c)+o_{\Pr}(1)$，其中 $Y(c)=\max(0,(2c-1)/(2c+1))$，包括 $c=1/2$。所有概率误差对好态一致。

## 两组替换

留出 $j,i$ 两个输入得到斜矩阵 $C^S_{ji}$，使 $B_{S,j}=C^S_{ji}v_i$。令 $\ell^S_{ji}$ 为将 $j,i$ 移到最前的符号乘余下单项式系数，$\Gamma$ 为全局二点斜矩阵。则

$$
C^S_{ji}=\ell^S_{ji}\Gamma+R^S_{ji},\qquad
\|R^S_{ji}\|_F\le\sqrt{2N\delta}+2\sqrt d .
$$

在其余输入的正交补上，以任意单位斜矩阵 $B$ 测试上三角部分，再除以 $\sqrt N$，得到剩余词与 $Q(B)$ 的协方差。剩余词为对合，故 Cauchy–Schwarz 给上界 $\sqrt\delta$。从上三角到全矩阵的平方范数多因子二。移除 $\Gamma$ 两边投影时每边损失至多 $\sqrt d$，因为 $\|\Gamma\|\le1$。$R^S_{ji}$ 不依赖 $v_i$，故逐行应用球面二阶矩得 $\|R^S_{ji}g_i\|=o_{\Pr}(1)$。

令 $L_{ji}=\sum_{S\supset\{i,j\}}F_S\ell^S_{ji}=\sum_K F_{jiK}F_K$。在 $b_j$ 的表达式中冻结所有 $F_S$、$X$、$D$、$x_j$，只把 $B_{S,j}$ 的第 $i$ 个输入及投影和中的 $v_i$ 换为 $b_i$，得到 $p_{ij}$。直接相减给

$$
b_j-p_{ij}=\frac{2c}{D+2cx_j}\left(
 L_{ji}\Gamma g_i-X_{ij}g_i+\sum_{S\supset\{i,j\}} F_S R^S_{ji}g_i\right).
$$

因而差的范数至多为 $C_{m,c}(|L_{ji}|+|X_{ij}|)+o_{\Pr}(1)$。负的 $X$ 项来自正交投影。

为统一控制长度，令 $\widehat p_{ij}=p_{ij}$ 当 $\|p_{ij}\|\le4$，其余取零。若 $\|b_j\|\le2$，由反三角不等式知此操作不会增加到 $b_j$ 的距离。上面的长度估计使所有 $\|b_j\|\le2$ 以趋于一的概率同时成立。

令 $Z_S$ 表示带原相位的**有序复词期望**，不对一般输入作交替化。在原正交标架上它等于 $F_S$。对每个选定的偶支撑和每个替换历史，将第 $i$ 个输入置为 $g_i$，早先已替换的位置 $j$ 置为 $\widehat p_{ij}$，其余保持 $v_j$。所得复词为 $o_{\Pr}(1)$。事实上，冻结其余列后，$b_i$ 落在其余列与所有 $B_{S,i}$ 张成的空间 $W$ 中，故 $\dim W\le d+2^d$。对每个 $(j,S)$ 再加入不含 $i$ 的固定项或两槽线性映射作用于 $W$ 的像。这至多给出

$$
 d+2^d+d2^d(d+2^d+1)
$$

个生成元，且所得空间包含所有 $\widehat p_{ij}$。在该固定空间取正交基并展开这些输入，每项对 $g_i$ 都是有界的确定性线性泛函乘以有界随机系数。实虚部分开应用二阶矩界，有限求和即证。这里没有假设 $\widehat p_{ij}$ 和 $g_i$ 独立。

只需要使同组的 $L_{ji}$ 和 $X_{ij}$ 足够小。交替形式在剩余指标上的内积给出

$$
D(UO)=D(U),\qquad (X,L)(UO)=(O^\mathsf T X O,O^\mathsf T L O)
$$

对每个 $O\in O(d)$ 成立。将斜矩阵 $L$ 化为正交二阶块，第一组取每个非零块的第一根轴，其余放在第二组。分别对角化两组中 $X$ 的压缩，两个组内的非对角 $X$ 和 $L$ 条目均为零。以下估计不要求两组等大，故无需把核分成二阶零块。

**只对小矩阵取有限覆盖。** 固定容差，令选定的变换和分组在条目严格小于容差的邻域内保持不变。所有有界对称、斜对称矩阵对构成的闭球紧致，因此有一个有限列表覆盖所有样本。因 $D$ 右不变，$\nu_c$ 也右不变。只需上述概率测试在列表中每个旋转处都通过，再逐点选用其中一项。无需可测对角化器，也无需测试对旋转的统一 Lipschitz 界。先固定容差再令 $N$ 趋于无穷。

在选出的标架中逐列替换第一组。每步差项在当前位置含 $g_i$。将先前的 $b_j$ 改为 $\widehat p_{ij}$ 只产生容差的常数倍和趋零项，其余由上述复词测试控制。另从原标架出发只替换第二组。于是两份有序复词 $z_S,w_S$ 都逼近同一 $F_S$，误差可任意小。两个替换族均不必正交。

## 两份态不等式

设两份混态各有一组 Hermitian 算符 $P_i,Q_i$，满足 $P_i^2=a_i I$、$Q_i^2=b_i I$，$a_i,b_i\ge0$。按共同顺序形成偶次有序复系数 $z_S,w_S$。对任意实权 $t_i$，

$$
\sum_{S\text{ 偶}}\operatorname{Re}(z_S w_S)\prod_{i\in S} t_i
\le \prod_i\sqrt{1+t_i^2 a_i b_i}.
$$

在普通张量积态下，对两个有序乘积 $\prod_i(I\pm i t_i P_i\otimes Q_i)$ 的期望取平均，再取实部。奇次消去，偶次相位是两份相位之积。每个因子的伴随乘自身是 $(1+t_i^2a_i b_i)I$，由范数次乘性得证。两份态和矩阵尺寸可不同。

取替换后的两组词，令全部 $t_i=1$。每个位置恰替换一次，故 $a_i b_i=\|b_i^{\rm pred}\|^2$。若两份系数的误差均至多 $e$，则 $|F_S|\le1$ 蕴含逐项平方误差至多 $e(2+e)$。因此

$$
D\le(1+Y(c)+o_{\Pr}(1))^m+o_{\Pr}(1)
=\max\{1,4c/(1+2c)\}^m+o_{\Pr}(1).
$$

此处 $b_i^{\rm pred}$ 指上文预测向量，与本小节的标量 $b_i$ 无关。原证明中的两组极分解和极小预测长度的特殊处理至此均可省去。

## 上率与真空

记 $\Lambda_N(c)=N^{-1}\log\mathbb E D^{cN}$。若 $0\le a<c$ 且 $\nu_c\{\log D\le z\}\ge1/2$，则将 $D^{(a-c)N}$ 在这半数质量上积分给

$$
\Lambda_N(c)-\Lambda_N(a)\le(c-a)z+N^{-1}\log 2.
$$

对 $[0,c]$ 的任意固定分割，在每个右端点用刚才的倾斜上界，把 $z$ 取在相应对数上界稍上方。先取上极限，再缩小容差和网格，得到 $m\int_0^c\log\max\{1,4s/(1+2s)\}\,ds$。写 $r=t^m$，$1<t<2$，取 $c=t/[2(2-t)]$。Markov 后减去 $cm\log t$ 恰得 $(m/2)\log(2-t)$。好态的上率按方差分裂推广到全部态。Lean 用 [有限分割估计](Moment.md) 直接比较 $P(t)=mc(t)\log t+(m/2)\log(2-t)$ 在相邻端点的增量，得到同一上界。

在全零真空中令 $J$ 把每对坐标的第一根轴转到第二根，第二根转到负第一根。取 $\sqrt{t-1}<b<a<s<1$。依次选列对 $(u_j,v_j)$，要求

$$
 |\langle Ju_j,v_j\rangle|\ge b,\qquad
 |\langle Ju_j,x\rangle|\le\xi
 \quad(x\text{ 为已选较早的列}).
$$

取 $\xi>0$ 足够小，使 $b\le a(1-2m\xi)$。当 $n\ge2m+3$ 时，给定较早各列，第一列的限制失败概率至多 $4m\exp(-n\xi^2/2)$，最终至多为 $1/2$。$Ju_j$ 与 $u_j$ 正交，在余下允许空间的投影长度至少 $1-2m\xi$。将第二列沿投影单位方向的坐标绝对值限制在 $a$ 与 $s$ 之间。由球面坐标平方的 Beta 律，兼顾第一列的限制后，每对成功概率至少为 $(s^2-a^2)(1-s^2)^n/4$。严格证明用固定已选列的 Haar 右乘平均，避免选择条件律的版本。

只计算由完整坐标对组成的支撑。写 $C(u)=\gamma(Ju)+i\gamma(u)$。真空行 $\langle0|C(u)=0$，而 $C(u)|0\rangle=2i\gamma(u)|0\rangle$。对最后一对 $(u,v)$ 和之前的有序词 $A$，将 $C(u)$ 穿过较早各列移至左端，每次反对易产生一个绝对值至多 $2\xi$ 的标量项。余下词是酉矩阵。故

$$
 |\langle A\gamma(u)\gamma(v)\rangle-i\langle Ju,v\rangle\langle A\rangle|
 \le d\xi.
$$

归纳后含 $k$ 对的系数绝对值至少 $b^k-2mk\xi$。平方并求和得到 $D\ge (1+b^2)^m-2^m4m^2\xi>t^m$，最后一个严格不等式只需进一步缩小 $\xi$。乘上各对的概率下界再令 $s\downarrow\sqrt{t-1}$ 即可。这同时保证对数中的概率最终严格为正。

单模时有更精确的结论。对 $n\ge2$ 和任意实数 $r$，最坏概率就是 $\mathrm{Beta}(1/2,n-1)$ 在 $(r-1,\infty)$ 上的质量。固定第一列后，二点函数是第二列上的范数至多一的线性泛函。真空使其在允许空间中的范数恰为一。因此同一个真空在所有阈值上都达到上确界，见 [有限尺寸核验](audit/PairBetaAudit.txt)。多模结论只涉及指数。

## 真实系综

正宇称块维数为 $2^{n-1}$。在对角四次族 $Z_aZ_b$ 上，两个正宇称字若在每个无序对上给出相同符号积，则只可能相同或整体翻转。因 $n$ 奇，后者改变宇称。避开有限个真超平面即得简单谱见证。特征多项式与导数的结式是系数中的非零多项式，故高斯样本几乎处处单谱。排序特征值连续。用单位球面紧性投影闭的本征关系和闭的缺陷下界，再用有理数可数并得到严格超过事件的可测性，保留全部退化向量。

对正交矩阵 $R$，若行列式为负就在未用坐标上右乘一次反射，所得 $Q\in SO(N)$ 保持前 $2m$ 列。逐个反射用宇称乘单位 Majorana 实现，得到实现 $Q$ 且与宇称对易的酉。四次作用在递增四元组上正是带符号四阶子式，无阶乘。其正交性保证 $T_RJ=(\wedge^4 Q^{-1})J$ 保持独立标准高斯律。固定单谱样本后，变换后每一谱序的所有单位本征向量仅差相位，首模式系数等于原样本对应态在 $R$ 标架上的系数。

若可测谱序集合 $S(J)$ 的基数几乎处处至多 $k_N$，对每个固定保向旋转几乎处处不变，则先固定 $J$，在该集合上取旋转概率的并集。反向积分时每个固定旋转的零测例外集分别消去。全谱时取 $2^{n-1}$ 项，故增加的率为 $(\log 2)/2$。在 $r>(2-2^{-1/m})^m$ 时所得指数严格负。非空带由迹范数平方不等式收尾，空带概率按 [独立矩证明](EmptyBand.md) 另加。

旧选态定理还可保留有限尺寸常数。非空偶支撑数为 $K_m=2^{2m-1}-1$。若缺陷超过 $\varepsilon$，至少一个系数绝对值超过 $\varepsilon/\sqrt{K_m}$。固定其余支撑列后它是剩余实球面上的范数至多一的线性泛函。维数至少 $N-2m+1$，坐标偶矩界给

$$
\Pr\{\max_{j\in S(J)}\!\operatorname{defect}_j>\varepsilon\}
\le 2 K_m k_N \exp\left(-\frac{(N-2m+1)\varepsilon^2}{2K_m}\right).
$$

这里空选集取零。固定 $m$ 与 $\log(1+k_N)=o(N)$ 给依概率趋零。空带记二的最坏值仍按原题另算。[规模插值](Growth.md) 进一步允许 $k_N$ 的指数上界只依概率成立。

## 空带罚项

写 $M=\binom N4$，$H=\sum_I J_I V_I$，其中 $V_I=M^{-1/2}A_I$，$A_I$ 是带整体负号的正宇称四次对合。令 $\tau$ 为该块归一化迹，$T_d=\tau(H^d)$。在 $N>8$ 时，任意两项的乘积至多涉及八根轴。用未占用轴的 Majorana 在两宇称间共轭，再用全链词的正交性，得 $\tau(V_IV_K)=\delta_{IK}/M$。因此 $\mathbb E(T_2-1)^2=2/M$。令 $\sigma_{IK}=(-1)^{|I\cap K|}$。高斯配对给

$$
 \mathbb ET_4=2+M^{-2}\sum_{I,K}\sigma_{IK}\ge 3-32/N,\qquad
 \mathbb ET_6\le 15 .
$$

这里两个均匀四元组相交的概率至多 $16/N$，而六次配对中每个未缩放酉词的归一化迹模长至多一。

置 $P_I=\tau(V_IH^3)$，$R=T_4-\mathbb ET_4$。利用 $V_IV_KV_I=\sigma_{IK}V_K/M$，得到

$$
 \partial_I T_4=4P_I,\qquad
 \sum_I\partial_I P_I=\sum_K w_K J_K^2,\qquad
 w_K=M^{-2}\sum_I(2+\sigma_{IK}).
$$

因此 $Q=\sum_K w_K(J_K^2-1)$ 满足 $\mathbb EQ^2\le18/M$。对 $\mathbb E[T_4R]=\sum_I\mathbb E[J_I P_I R]$ 逐坐标分部积分，得 $\mathbb ER^2=\mathbb E[QR]+4\mathbb E\sum_I P_I^2$。由 $2QR\le Q^2+R^2$ 及 Bessel 不等式 $\sum_I P_I^2\le T_6/M$，得 $\mathbb ER^2\le138/M\le240/M$。

若带空，则对每个平方本征值 $x$ 和每个 $u>0$ 都有 $(x-1)(1-ux)^2\ge0$。平均后若还满足 $T_2\le1+u$ 和 $T_4\ge2$，便有 $uT_6\ge1$。当 $N\ge64$ 时，$\mathbb ET_4\ge5/2$。对三个事件依次用二阶矩、四阶迹的方差和六阶迹的期望，得

$$
 \Pr\{\text{空带}\}\le 2/(Mu^2)+960/M+15u.
$$

先令 $N\to\infty$ 再令 $u\downarrow0$。这就处理了空带取二的约定，无需假设空带概率有指数率。

## 文献范围

真空态的分布有 [Bianchi–Hackl–Kieburg](https://arxiv.org/abs/2103.05416v2) 等在先结果。双份态上的 Clifford 算符有 [Tarabunga](https://arxiv.org/abs/2606.05066v1) 等用例。这里关注任意混态的一致角度率和四次系综的量词传递。上界常数未主张为真实 SYK 本征态族最优，也未主张是其他方法可达的最强常数。后续保真度稿 `6efcf5b` 给出不同的全带估计，未改动此处采用的两份原文。
