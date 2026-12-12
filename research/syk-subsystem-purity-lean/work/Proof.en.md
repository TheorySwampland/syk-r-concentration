# Haar purity of a fermionic subsystem and a bound throughout the SYK band

This manuscript draft gives a mathematical proof adapted to the finite-dimensional Lean development. The main limit, its vacuum witness, the full-spectrum and band bounds, and the selection theorem have been checked in Lean. See the [theorem map](Result.md) for proof variants and the [audit](Audit.md) for the scope of the checks. Its sources are the [purity draft](../input/purity.md), the [angular estimate](../input/angular.md) and the [selection theorem](../input/original/selected-subsystem-eth.md).

## Statement

Write $N=2n$ and use the [specified Jordan–Wigner representation](../input/problem.md). Fix $m\ge1$, $d=2m<N$. For any input density matrix $\omega$, dephase between the two parity sectors and restrict the resulting state to the Clifford algebra of a uniform orthonormal $d$-frame $U=(v_1,\ldots,v_d)$ in $\mathbb R^N$. Let $\rho_U$ denote its local density matrix, and set $D=2^m\operatorname{Tr}\rho_U^2$. For $1<r<2^m$,

$$
\lim_{n\to\infty}\frac1{2n}\log\sup_\omega\Pr_U(D>r)
=\frac m2\log(2-r^{1/m}).
$$

The state can vary with dimension. Each probability is computed for a state fixed before the frame is drawn. The positive-parity vacuum gives the matching rate.

Take $n=4(j+1)+1$ and let
$H=-\binom{N}{4}^{-1/2}\sum_{a<b<c<e}J_{abce}\gamma_a\gamma_b\gamma_c\gamma_e$
with independent standard real Gaussian couplings. The probability that **some** normalized positive-parity eigenvector, at any energy, has normalized purity greater than $r$ on the first $m$ spins is eventually at most

$$
\exp\left[N\left(\frac{\log 2}2+\frac m2\log(2-r^{1/m})+\eta\right)\right]
$$

for every $\eta>0$. This convention covers zero probabilities. In the closed band $[-1,1]$, let $\Delta$ be the supremum of $\|\rho-2^{-m}I\|_1$ over all such eigenvectors, with value $2$ on an empty band. For every $\varepsilon>0$,

$$
\Pr\{\Delta>\sqrt{(2-2^{-1/m})^m-1}+\varepsilon\}\longrightarrow0.
$$

The constant is strictly between zero and one. Sharpness concerns the worst single-state angular rate. No claim of sharpness for SYK or of convergence of $\Delta$ to zero follows.

## Coefficients and splitting

For even $S$, let $F_S$ be the expectation of $i^{|S|/2}\prod_{j\in S}\gamma(v_j)$ in increasing order, with $F_\varnothing=1$. Extend to general inputs by normalized antisymmetrization. Set odd coefficients to zero. Conjugation by the individual Majoranas separates the ordered words by their signs. Thus the words are orthonormal for the normalized trace inner product. Parseval and Cauchy–Schwarz on the $2^m$ singular values give

$$
D=\sum_S F_S^2,\qquad 1\le D\le2^m,\qquad
\|\rho_U-2^{-m}I\|_1^2\le D-1.
$$

For real skew $B$ with $|B|^2=\sum_{a<b}B_{ab}^2\le1$, put
$Q(B)=iN^{-1/2}\sum_{a<b}B_{ab}\gamma_a\gamma_b$.
Writing the sum as half a sum over both indices and bounding each row gives
$\|Q(B)\|\le(2\sqrt N)^{-1}\sum_a\|B_{a\cdot}\|\le1/\sqrt2$.
The CAR yield
$[Q(B),\gamma(v)]=2iN^{-1/2}\gamma(Bv)$ and
$[Q(B),Q(C)]=2iN^{-1/2}Q([B,C])$.
Commutators with fixed-degree unit words and with any unit-ball quadratic observable are uniformly $O_m(N^{-1/2})$.

Call a state good if the variance of every such quadratic observable is at most $\delta=N^{-1/8}$. At any other state apply the two-outcome measurement $M_\pm=\sqrt{(I\pm Q)/2}$ for a violating observable. The probabilities $w_\pm=\omega(M_\pm^2)$ are positive and the children are $\omega_\pm(X)=\omega(M_\pm X M_\pm)/w_\pm$. Since $\|I-M_\pm\|\le2/3$, the identity

$$
2[M,X]=[M^2,X]+(I-M)[M,X]+[M,X]\,(I-M)
$$

implies $\|[M_\pm,X]\|\le3\|[Q,X]\|/4$. Both families of expectations drift by at most $O_m(N^{-1/2})$ in the weighted average. Uniformity over the quadratic unit ball bounds the Euclidean drift of the whole vector of quadratic means without a dimension factor.

Its squared norm $E$ is at most $1/2$. With $\mu=\omega(Q)$ and $V=\operatorname{Var}_\omega Q$, the child means in the selected direction equal $\mu\pm V/(1\pm\mu)$. The resulting two-point variance is $V^2/(1-\mu^2)$. For all large $N$ the expected gain in $E$ is at least $g=\delta^2/2$. Convexity gives $D\le\sum w_\pm D_\pm+e$ for $e=O_m(N^{-1/2})$.

Stop good branches, with a depth cap $k$. If all stopped good leaves have purity at most $R\ge0$, then
$kg(D-R-ke)\le2^m(1/2-E)$.
The induction starts at zero depth. At a split, average the bound at depth $k-1$. The gain saves $2^mg$ on the right, paying for the extra $g(D-R-ke)$. With $k=\lceil N^{3/8}\rceil$, $ke\to0$ and $kg\to\infty$. This gives an event cover by at most $2^k$ good states at any slightly smaller fixed threshold. Choices are made before sampling the frame.

## A tilted column

Fix $c>0$ and tilt by $D^{cN}$, writing $\nu_c$ for the normalized law. For $i\in S$, let $B_{S,i}$ represent the linear functional in slot $i$. Let $\Pi_i$ project away all other columns. Define

$$
\begin{aligned}
H_i&=\sum_{S\ni i} F_S B_{S,i},&
X_{ji}&=\langle v_j,H_i\rangle=\sum_K F_{jK}F_{iK},\\
x_i&=\sum_{S\ni i}F_S^2,& A_i&=D-x_i,\\
M_i&=\sum_{S\ni i}(\Pi_i B_{S,i})(\Pi_i B_{S,i})^\mathsf{T},&
G_i&=M_i v_i=H_i-\sum_{j\ne i}v_jX_{ji}.
\end{aligned}
$$

An ordered subscript places the listed slots first, with repeated inputs giving zero. Given the other columns, $A_i\ge1$ and $M_i$ are fixed and $D=A_i+\langle v_i,M_i v_i\rangle$. Conjugating by the local $i$-th Majorana reverses the sign of even words containing $i$. Thus $A_i-x_i=2^m\operatorname{Tr}(\rho_U\gamma_i\rho_U\gamma_i)\ge0$ for every admissible column. In particular $0\le M_i\le A_i I$ and $\operatorname{rank}M_i\le2^{d-2}$.

Write $M=M_i/A_i$, $u=v_i$, $h=N-d+1$, $q=\langle u,Mu\rangle$, $k=2c$ and $\beta=1+(1+k)q$. Define
$b=kMu/\beta=2cG_i/(D+2cx_i)$ and $g=u-b$.
The column law has density proportional to $(1+q)^{cN}$ on the unit sphere in dimension $h$. Equivalently one can integrate over an independent Haar action fixing the other slots, multiplying each fibre estimate by its unnormalized mass before applying Tonelli.

For a fixed vector $w$ set $z=\langle w,u\rangle$. The tangent field $w-zu$ has spherical divergence $-(h-1)z$. Integration by parts against the tilted density gives

$$
 N\mathbb E\left[\frac{\beta}{1+q}\langle w,g\rangle f\right]
 =\mathbb E\left[df(w-zu)+(N+1-h)zf\right].
$$

The Lean proof obtains this identity by differentiating integrals invariant under plane rotations and summing over coordinates. Take the polynomial $f=\beta\langle w,g\rangle=\beta z-k\langle w,Mu\rangle$. The inequalities $0\le M\le I$ and $\|w-zu\|\le2\|w\|$ give $|f|\le2(1+k)\|w\|$ and $|df(w-zu)|\le8(1+k)\|w\|^2$. The left side is at least $N\mathbb E\langle w,g\rangle^2/2$ since $\beta\ge1$ and $1+q\le2$. As $N+1-h=2m$, this gives

$$
 \mathbb E\langle w,g\rangle^2\le\frac{(16+8m)(1+2c)}{N}\|w\|^2.
$$

Summing over an orthonormal basis of the range of $M$ gives $\|P_{\mathrm{im}M}g\|=o_{\Pr}(1)$. Write $a=\langle u,b\rangle$, $y=\|b\|^2$. Then $a-y=o_{\Pr}(1)$ and $M^2\le M$ gives $y\le k a-(1+k)a^2$. Consequently $y\le Y(c)+o_{\Pr}(1)$ where $Y(c)=\max(0,(2c-1)/(2c+1))$, including the endpoint $c=1/2$. The estimates are uniform over good states.

## Two groups of slots

Leaving slots $j,i$ open gives $B_{S,j}=C^S_{ji}v_i$. Write $\ell^S_{ji}$ for the signed coefficient obtained by removing these slots after moving them to the front. If $\Gamma$ is the global two-point skew matrix, then

$$
 C^S_{ji}=\ell^S_{ji}\Gamma+R^S_{ji},\qquad
 \|R^S_{ji}\|_F\le\sqrt{2N\delta}+2\sqrt d.
$$

On the complement of the other inputs, test the upper triangle against any unit skew matrix and divide by $\sqrt N$. This gives a covariance of the remaining word with $Q(B)$, of absolute value at most $\sqrt\delta$ by Cauchy–Schwarz. Both triangles contribute to the squared Frobenius norm. Removing each projection on $\Gamma$ costs at most $\sqrt d$ since $\|\Gamma\|\le1$. As $R^S_{ji}$ is fixed on the $i$-th fibre, the directional second moment applied to its rows gives $\|R^S_{ji}g_i\|=o_{\Pr}(1)$.

Put $L_{ji}=\sum_{S\supseteq\{j,i\}}F_S\ell^S_{ji}=\sum_K F_{jiK}F_K$. In $b_j$ freeze the scalar coefficients $F_S,X,D,x_j$, replacing $v_i$ by $b_i$ only in the input to $B_{S,j}$ and in the projection sum. Denote the result by $p_{ij}$. Then

$$
b_j-p_{ij}=\frac{2c}{D+2cx_j}
 \left(L_{ji}\Gamma g_i-X_{ij}g_i+
       \sum_{S\supseteq\{i,j\}} F_S R^S_{ji}g_i\right).
$$

The projection contributes the negative $X$ term. The norm of the difference is at most $C_{m,c}(|L_{ji}|+|X_{ij}|)+o_{\Pr}(1)$.

Put $\widehat p_{ij}=p_{ij}$ if $\|p_{ij}\|\le4$ and zero otherwise. Whenever $\|b_j\|\le2$ the reverse triangle inequality shows that this operation cannot increase the distance to $b_j$. The length bound gives this condition simultaneously for all $j$ with probability tending to one.

Let $Z_S$ be the **ordered complex expectation**, including the phase and without antisymmetrization away from the frame. On the original orthonormal frame it equals $F_S$. Insert $g_i$ in slot $i$, use $\widehat p_{ij}$ at any subset of earlier replacements and retain all other inputs. Every such test is $o_{\Pr}(1)$. Indeed, given all columns except $i$, the other columns and all $B_{S,i}$ span a space $W$ of dimension at most $d+2^d$ containing $b_i$. For each $(j,S)$ add the unaffected row or the image of $W$ under the two-slot linear map. The resulting space contains all $\widehat p_{ij}$ and has at most $d+2^d+d2^d(d+2^d+1)$ generators. Expand each surrogate in an orthonormal basis of this fixed space. This gives a finite sum of bounded deterministic linear functionals of $g_i$ on the fibre with bounded random coefficients. Use the directional second-moment bound on real and imaginary parts. No independence between the residual and the surrogates is assumed.

The alternating-form pairings over the remaining indices give $D(UO)=D(U)$ and $(X,L)(UO)=(O^\mathsf T X O,O^\mathsf T L O)$ for $O\in O(d)$. Put $L$ in skew normal form. Group one contains a single axis of each nonzero plane. Group two contains the others and the kernel. Diagonalize the two compressions of $X$ separately. Every within-group off-diagonal entry of either matrix vanishes. Equal group sizes are unnecessary.

**A finite cover of the small matrices suffices.** For a given tolerance, the chosen rotation and partition work on an open neighborhood of the matrix pair. Bounded symmetric and skew pairs in a closed ball form a compact set. Choose a finite subcover. The tilted law is right invariant under these rotations, so the required tests hold with high probability at every member of this finite list. The rotation can then be chosen pointwise. No measurable diagonalizer or uniform Lipschitz bound on the residual tests is needed.

In this frame replace the first group by the $b_i$ one slot at a time. The difference at each step has $g_i$ at the current slot. Replacing the earlier $b_j$ by $\widehat p_{ij}$ costs a bounded multiple of the tolerance and a vanishing error. The remaining term is a test estimated above. Restart from the original frame for group two. The two resulting ordered complex words $z_S,w_S$ both approximate the same $F_S$. Take the dimension limit first, then the tolerance to zero.

## Two-copy estimate

For arbitrary density matrices on two spaces, take Hermitian families $P_i,Q_i$ with $P_i^2=a_i I$, $Q_i^2=b_i I$, $a_i,b_i\ge0$. For the even complex coefficients of their ordered words and arbitrary real $t_i$,

$$
\sum_{S\text{ even}}\operatorname{Re}(z_S w_S)\prod_{i\in S}t_i
\le \prod_i\sqrt{1+t_i^2 a_i b_i}.
$$

Average the expectations of the two ordered products $\prod_i(I\pm i t_i P_i\otimes Q_i)$ in the ordinary tensor product state and take the real part. Odd terms cancel and the remaining phases multiply correctly. Each factor has adjoint times itself equal to $(1+t_i^2 a_i b_i)I$. This proof permits zero columns, nonorthogonal inputs and different states on spaces of different dimensions.

Set $t_i=1$ in the two replacements. Exactly one copy replaces each column, so $a_i b_i$ is its predicted squared length. If both coefficients are within $e$ of $F_S$, then $|F_S|\le1$ bounds the discrepancy by $e(2+e)$ per term. Thus

$$
 D\le (1+Y(c))^m+o_{\Pr}(1)
 =\max\{1,4c/(1+2c)\}^m+o_{\Pr}(1).
$$

This version dispenses with polar decomposition and lower bounds on predicted lengths.

## The exponent and its witness

Let $\Lambda_N(c)=N^{-1}\log\mathbb E D^{cN}$. For $0\le a<c$, if $\nu_c(\log D\le z)\ge1/2$, integrating $D^{(a-c)N}$ on this event gives
$\Lambda_N(c)-\Lambda_N(a)\le(c-a)z+N^{-1}\log 2$.
On a fixed partition of $[0,c]$, take $z$ just above the log cutoff at each right endpoint. Pass first to the upper limit in $N$, then let the slack and mesh vanish. The bound is $m\int_0^c\log\max\{1,4s/(1+2s)\}\,ds$. For $r=t^m$, $1<t<2$, use $c=t/[2(2-t)]$ and subtract $cm\log t$ by Markov's inequality. This gives $(m/2)\log(2-t)$. Apply the good-state cover and let its threshold increase to $r$. In Lean a [finite partition estimate](Moment.md) compares successive values of $P(t)=mc(t)\log t+(m/2)\log(2-t)$ directly and gives the same bound.

For the all-zero vacuum let $J$ rotate each coordinate pair by a quarter turn, sending the first axis to the second. Choose $\sqrt{t-1}<b<a<s<1$ and $\xi>0$ with $b\le a(1-2m\xi)$. For each successive pair $(u_j,v_j)$ require $|\langle Ju_j,v_j\rangle|\ge b$ and $|\langle Ju_j,x\rangle|\le\xi$ for every earlier column $x$.

For $n\ge2m+3$ the restrictions on each first column fail with conditional probability at most $4m\exp(-n\xi^2/2)$, eventually at most $1/2$. As $Ju_j$ is perpendicular to $u_j$, its projection on the remaining free space has length at least $1-2m\xi$. Restrict the absolute coordinate of the second column along this normalized projection to the interval between $a$ and $s$. The beta law of the squared coordinate gives a joint lower bound $(s^2-a^2)(1-s^2)^n/4$ per pair. Right averaging over transformations fixing the previous columns implements this argument without choosing versions of conditional distributions.

Keep only supports composed of whole pairs. Set $C(u)=\gamma(Ju)+i\gamma(u)$. Then $\langle0|C(u)=0$ and $C(u)|0\rangle=2i\gamma(u)|0\rangle$. For the last pair $(u,v)$ and the earlier ordered word $A$, move $C(u)$ to the left across the preceding columns. Each anticommutation contributes a scalar of absolute value at most $2\xi$ times a unitary word. Hence

$$
 |\langle A\gamma(u)\gamma(v)\rangle-i\langle Ju,v\rangle\langle A\rangle|
 \le d\xi.
$$

Induction bounds the absolute coefficient for $k$ pairs below by $b^k-2mk\xi$. Taking squares with the corresponding additive error and summing gives $D\ge(1+b^2)^m-2^m4m^2\xi>t^m$ for small enough $\xi$. Multiply the per-pair lower bounds and let $s\downarrow\sqrt{t-1}$. This proves eventual strict positivity of the probability inside the logarithm.

For one mode and $n\ge2$, the worst probability for every real $r$ equals the mass of $(r-1,\infty)$ under $\mathrm{Beta}(1/2,n-1)$. Conditional on the first column, the two-point function is a linear functional of norm at most one on the allowed space for the second column. The vacuum attains norm one there. Thus a single vacuum maximizes the tail at every threshold, as checked in the [finite-size audit](audit/PairBetaAudit.txt). For multiple modes the conclusion concerns the exponent.

## The disorder and the selection

The positive sector has dimension $2^{n-1}$. In the commuting quartic family $Z_aZ_b$, equality of all two-site sign products forces two bit strings to agree up to overall sign. Odd $n$ excludes the opposite sign within a parity sector. Avoiding finitely many proper hyperplanes gives a simple-spectrum witness. The resultant of the characteristic polynomial and its derivative is a nonzero polynomial, hence nonzero almost surely. Ordered eigenvalues are continuous. Project closed eigenvector conditions and closed lower bounds on the defect along the compact unit sphere, then use a countable union for strict exceedance. This establishes measurability while retaining all vectors in a multiple eigenspace.

Correct the orientation of $R$ if necessary by right multiplication by a reflection on an unused coordinate. The result $Q\in SO(N)$ has the same first $2m$ columns. Each hyperplane reflection has a lift given by parity times a unit Majorana. The product for $Q$ commutes with parity. On ascending quartets the action is the signed fourth minor with no factorial. Being orthogonal, $T_RJ=(\wedge^4Q^{-1})J$ preserves the independent Gaussian law. Fix a simple sample. All transformed unit vectors at an ordered level have the same projector and their local coefficients are the original state's coefficients in frame $R$.

For a measurable random selection $S(J)$, assume $|S|\le k_N$ almost surely and invariance almost surely for each fixed proper rotation. First fix the sample and take the union over its selected levels in the independent rotation. In the reverse integral the sample exceptions are null separately for each fixed rotation. For the entire spectrum the cost of $2^{n-1}$ levels is $(\log 2)/2$ per Majorana. The exponent is negative above $r_*=(2-2^{-1/m})^m$. On a nonempty band use the trace-norm estimate. Add the [empty-band probability](EmptyBand.md) separately.

For the original selection bound, the number of nonempty even supports is $K_m=2^{2m-1}-1$. A defect greater than $\varepsilon$ forces a coefficient greater in absolute value than $\varepsilon/\sqrt{K_m}$. Conditional on the other slots, that coefficient is a linear functional of norm at most one on a uniform sphere of dimension parameter at least $N-2m+1$. The coordinate moment bound yields

$$
\Pr\{\max_{j\in S(J)}\operatorname{defect}_j>\varepsilon\}
 \le 2K_m k_N\exp\left(-\frac{(N-2m+1)\varepsilon^2}{2K_m}\right).
$$

The empty selected maximum is zero. For fixed $m$ and $\log(1+k_N)=o(N)$ this maximum converges to zero in probability. The empty band still has the value two. The [growth bound](Growth.md) also allows an exponential size cap that holds only with high probability.

## The empty band

Write $M=\binom N4$ and $H=\sum_I J_I V_I$, where $V_I=M^{-1/2}A_I$ and $A_I$ is the signed quartic involution on the positive sector. Denote its normalized matrix trace by $\tau$ and put $T_d=\tau(H^d)$. When $N>8$ any product of two quartic terms leaves an axis unused. The Majorana along that axis interchanges the two sectors and commutes with the product. Full-space trace orthogonality therefore gives $\tau(V_IV_K)=\delta_{IK}/M$. In particular $\mathbb E(T_2-1)^2=2/M$. With $\sigma_{IK}=(-1)^{|I\cap K|}$, Gaussian pairing gives

$$
 \mathbb ET_4=2+M^{-2}\sum_{I,K}\sigma_{IK}\ge 3-32/N,\qquad
 \mathbb ET_6\le 15.
$$

Indeed, two independent uniform quartets intersect with probability at most $16/N$. Each of the fifteen sixth-moment pairings leaves unscaled unitary products whose normalized traces have modulus at most one.

Set $P_I=\tau(V_IH^3)$ and $R=T_4-\mathbb ET_4$. The relation $V_IV_KV_I=\sigma_{IK}V_K/M$ yields

$$
 \partial_I T_4=4P_I,\qquad
 \sum_I\partial_I P_I=\sum_K w_K J_K^2,\qquad
 w_K=M^{-2}\sum_I(2+\sigma_{IK}).
$$

Consequently $Q=\sum_K w_K(J_K^2-1)$ satisfies $\mathbb EQ^2\le18/M$. Integrate $\mathbb E[T_4R]=\sum_I\mathbb E[J_I P_I R]$ by parts in each Gaussian coordinate. This gives $\mathbb ER^2=\mathbb E[QR]+4\mathbb E\sum_I P_I^2$. Apply $2QR\le Q^2+R^2$ and Bessel's inequality $\sum_I P_I^2\le T_6/M$. This gives $\mathbb ER^2\le138/M\le240/M$.

An empty band forces $(x-1)(1-ux)^2\ge0$ for every squared eigenvalue $x$ and each $u>0$. Averaging shows that if $T_2\le1+u$ and $T_4\ge2$, then $uT_6\ge1$. For $N\ge64$ the mean of $T_4$ is at least $5/2$. Bounding the probabilities of the three exceptional events by the preceding moment estimates gives

$$
 \Pr\{\text{empty band}\}\le 2/(Mu^2)+960/M+15u.
$$

Take the limit in $N$ first and then let $u$ decrease to zero. This handles the penalty of two without an exponential estimate for the empty band.

## Scope of prior work

The vacuum law has precedents including [Bianchi, Hackl and Kieburg](https://arxiv.org/abs/2103.05416v2). Two-copy Clifford operators also appear in [Tarabunga](https://arxiv.org/abs/2606.05066v1). The focus here is the upper rate uniform over arbitrary states and the transfer to the specified ensemble. The subsequent fidelity estimate in the attempt at commit `6efcf5b` concerns a different bound. Neither angular manuscript used here was changed in that update.
