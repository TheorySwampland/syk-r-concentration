# Common quadratic annihilator of a zero-product pair

Date: 2026-10-22. Author: Lacia research team. Status: uniform theoretical deduction, not independently reviewed. The unit entry was read in full. No finite exterior-complex instance, numerical rank computation, or parameter enumeration was performed.

This note bounds the full family of zero-product pairs killed by one common nonzero bivector. It includes every residual translation and spectator coefficient, and allows the common bivector to vary over the entire projective space of bivectors. The actual common-bivector branch of a pure-quadratic coefficient presentation satisfies an additional decomposability identity; its physical cycles are excluded by the existing four-plane quotient theorem for all sufficiently large odd interaction orders.

## Statement

Let $q\ge5$ be odd, let $V$ have dimension $n=3q+1$, and set

\[
p=q-1,\qquad m=n-2=3p+2,\qquad
M=\binom nq,\qquad A=\binom mp.
\]

For $0\ne B\in\Lambda^2V$, define

\[
\mathcal A_q(B)
=\{(h,d)\in(\Lambda^qV)^2:Bh=Bd=hd=0\}.
\tag{1}
\]

**Theorem.** Every nonzero $B$ satisfies

\[
\dim\mathcal A_q(B)
\le M-g(p)A<M-n^2,
\tag{2}
\]

where

\[
g(p)=\frac{(p+2)(5p+3)}{3(p+1)(2p+3)}
=\frac56+\frac{p-3}{6(p+1)(2p+3)}>\frac56.
\tag{3}
\]

Consequently,

\[
\dim\bigcup_{0\ne B\in\Lambda^2V}\mathcal A_q(B)
\le M-g(p)A+\binom n2-1<M-n.
\tag{4}
\]

No independence or factorlessness assumption on $(h,d)$ is needed. The coefficient in (4) varies projectively because scalar multiples of $B$ define the same fiber. In particular no choice of top-input multiplicity, translate, or presentation adds a parameter beyond this incidence.

## Degeneration

Every nonzero bivector has an orbit degeneration to a decomposable bivector. Choose coordinates $x,y$ for which its $xy$ coefficient is nonzero, choose a complement $W$, and scale that complement by $t$, fixing $x,y$. The resulting bivector tends to a nonzero multiple of $xy$ as $t\to0$. For $t\ne0$ it lies in the original $\operatorname{GL}(V)$ orbit.

The equations in (1) define a closed cone in the trivial output bundle over $\mathbb P(\Lambda^2V)$. Projectivizing the output pair gives a closed subvariety of

\[
\mathbb P(\Lambda^2V)\times
\mathbb P\bigl((\Lambda^qV)^2\bigr),
\]

whose projection to the first factor is proper. Projective fiber dimension is upper semicontinuous, while the group action identifies fibers along an orbit. The affine cone dimensions differ from the nonempty projective fiber dimensions by one; a fiber containing only zero causes no exception. Therefore

\[
\dim\mathcal A_q(B)\le\dim\mathcal A_q(xy).
\tag{5}
\]

## Carrier expansion

Fix $V=\langle x,y\rangle\oplus W$, with $\dim W=m$. The equations $xyh=xyd=0$ are equivalent to

\[
\begin{aligned}
h&=xH+yK+xyL,\\
d&=xP+yQ+xyR,
\end{aligned}
\tag{6}
\]

where

\[
H,K,P,Q\in\Lambda^pW,
\qquad L,R\in\Lambda^{p-1}W.
\]

Indeed, multiplication by $xy$ is injective on the component with zero $\langle x,y\rangle$ degree, and it kills every component with positive such degree. Since $p$ is even, the only surviving part of the product in (6) is

\[
hd=xy(HQ-KP).
\]

Thus the full remaining equation is

\[
HQ-KP=0,
\tag{7}
\]

and $L,R$ are free. Put

\[
b=\binom m{p-1},\qquad c=\binom m{p+2},
\qquad
\mathcal D=\{(H,K,P,Q)\in(\Lambda^pW)^4:HQ-KP=0\}.
\]

Then

\[
\dim\mathcal A_q(xy)=2b+\dim\mathcal D.
\tag{8}
\]

## Determinant bound

**Lemma.** The complete leading-coefficient variety satisfies

\[
\dim\mathcal D
\le D_0:=4A\frac{1+4A/c}{2+4A/c}
=\frac{2(4p+5)}{3(p+1)}A.
\tag{9}
\]

**Proof.** Write $E=(\Lambda^pW)^4$, and polarize the determinant in (7). On the four-dimensional coordinate space in the order $(H,K,P,Q)$, its symmetric polar matrix is

\[
N=\frac12
\begin{pmatrix}
0&0&0&1\\
0&0&-1&0\\
0&-1&0&0\\
1&0&0&0
\end{pmatrix},
\qquad NN^*=\frac14I_4.
\tag{10}
\]

Tensor this matrix with top wedge in exterior degrees $p,p,p+2$ on $W$. The resulting trilinear tensor $\tau$ has slot dimensions $4A,4A,c$, and $\tau(f,f,-)$ is the top-wedge pairing of $HQ-KP$ with $\Lambda^{p+2}W$. After normalizing the tensor to squared norm one, its three Gram operators are

\[
\frac{I_E}{4A},\qquad\frac{I_E}{4A},\qquad
\frac{I_{\Lambda^{p+2}W}}c.
\tag{11}
\]

For the exterior factors, this follows directly in a monomial orthonormal basis: different vectors in each slot have disjoint coefficient supports, and each belongs to the same number of ordered disjoint partitions of the full index set. Equation (10) supplies the same property for the four-dimensional coefficient factor.

Choose a smooth locally closed stratum $Y\subset\mathcal D$ on which the polar map $M_f=\tau(f,-,-)$ has constant rank $\rho$. Let $K=\ker M_f$ and $J=\ker M_f^{\mathsf t}$, so

\[
\dim K=4A-\rho,\qquad\dim J=c-\rho.
\]

Differentiating the quadratic equations defining $\mathcal D$ gives $T_fY\subseteq K$, hence

\[
\dim Y\le4A-\rho.
\tag{12}
\]

Constant rank also gives

\[
\tau(T_fY,K,J)=0.
\tag{13}
\]

To see this, extend any vector of $K$ to a local kernel section, differentiate $M_f u(f)=0$ in a tangent direction to $Y$, and pair with any vector of $J$. The term involving the derivative of the kernel section vanishes against $J$.

Let $P_1,P_2,P_3$ be the orthogonal projections to the three subspaces in (13), acting on their respective tensor slots. They commute, and

\[
P_1+P_2+P_3\le2I+P_1P_2P_3,
\qquad P_1P_2P_3\tau=0.
\]

Taking the inner product with the normalized tensor and using (11) yields

\[
\frac{\dim Y}{4A}
+\frac{4A-\rho}{4A}
+\frac{c-\rho}{c}\le2,
\]

or

\[
\dim Y\le\left(1+\frac{4A}{c}\right)\rho.
\tag{14}
\]

The minimum of the right sides of (12) and (14) is at most their common value at their intersection, namely the first expression in (9). Smooth constant-rank strata cover the reduced variety, so the same bound holds for $\dim\mathcal D$. Finally,

\[
\frac cA=\frac{2(2p+1)}{p+2}
\]

gives the second expression in (9). This argument does not require the equations in (7) to define a reduced scheme or a complete intersection. $\square$

## Uniform gap

Pascal's identity and $\binom m{p+1}=2A$ give

\[
M=\binom{m+2}{p+1}=4A+b,
\qquad \frac bA=\frac p{2p+3}.
\tag{15}
\]

Subtracting (8) and (9) from (15) proves exactly

\[
M-(2b+D_0)
=\left(4-\frac p{2p+3}-\frac{2(4p+5)}{3(p+1)}\right)A
=g(p)A.
\tag{16}
\]

Since $p\ge4$ and $m=3p+2\ge14$, binomial monotonicity gives $A\ge\binom m4$. Therefore

\[
\begin{aligned}
g(p)A
&>\frac56A
\ge\frac56\binom m4\\
&=\frac{5(m-2)(m-3)}{72}\binom m2
>6\binom m2\\
&=3m(m-1)>(m+2)^2=n^2.
\end{aligned}
\tag{17}
\]

The penultimate strict inequality uses $m\ge14$; the last is $2m^2-7m-4>0$ throughout this range. This is a uniform symbolic inequality, with no finite-instance computation.

Equations (5), (8), (9), and (17) prove (2). The incidence over $\mathbb P(\Lambda^2V)$ has dimension at most the largest fiber dimension plus $\binom n2-1$, proving (4). Indeed,

\[
n^2>\binom n2-1+n
\]

for the stated range. If one restricts to decomposable $B$, the parameter cost improves to $2(n-2)$, but that improvement is unnecessary.

## Coefficient branch

Consider the pure-bivector presentation from [Regular quadratic coefficient of a zero-product pair](zero-product-regular-quadratic-coefficient.md), after fixing its ordinary coefficient parameter so that scalar coefficients lie in $\mathbb C$:

\[
h=\sum_i z_iB_i+H_{\mathrm{res}},
\qquad d=\sum_i z_iC_i+D_{\mathrm{res}},
\]

whose coefficient identities include

\[
B_iC_j=B_jC_i,
\qquad B_i d=C_i h.
\tag{18}
\]

Suppose the coefficient-column space has one common nonzero bivector direction $B$ and spans both output directions. After taking linear combinations of columns, it contains $(B,0)$ and $(0,B)$. The first identity in (18) applied to these two columns gives

\[
B^2=0,
\tag{19}
\]

while the second gives $Bh=Bd=0$. A nonzero bivector over $\mathbb C$ has square zero exactly when it is decomposable: in its alternating normal form, two or more independent symplectic pairs give a nonzero four-form term in the square. Thus $B=xy$ for independent degree-one directions.

The dimension theorem already treats every evaluated nonzero $B$, without needing (19). For the physical application, the stronger formal statement also handles evaluations where the two degree-one directions become dependent. In the free graded-commutative algebra, after choosing $x,y$ among the degree-one generators, multiplication by $xy$ kills precisely the ideal $(x,y)$. Indeed the algebra splits as $\Lambda\langle x,y\rangle$ tensored with the free algebra on the remaining generators, and multiplication by $xy$ is injective on the component of $x,y$ degree zero. Consequently the formal identities $xyh=xyd=0$ force

\[
h,d\in(x,y),
\tag{20}
\]

and (20) persists under every evaluation.

## Physical cycle

Use a different letter $X$ for the physical ambient space, with $\dim X=3q+3$. In the rank-one-star cycle presentation, the two distinguished degree-one directions $s,t$ give

\[
\alpha=stE+sh+td\in\Lambda^{q+1}X.
\tag{21}
\]

Equation (20) implies

\[
\alpha\in(s,t,x,y)^2.
\tag{22}
\]

The span of these four directions has dimension at most four and can be enlarged to a four-plane $S\subset X$. Therefore $\alpha\in(S)^2$ in every evaluation, including those where the evaluated common bivector vanishes.

The [uniform four-plane quotient theorem and its physical filtration consequence](exterior-rank-stratum-fkn-gap.md) supply an absolute constant $c_*>0$ and, whenever

\[
c_*\binom{2q}{q}+1>4(3q-1),
\tag{23}
\]

one nonempty Zariski-open set of physical coefficients $\omega\in\Lambda^qX$ satisfying

\[
\operatorname{Ann}(\omega)^{q+1}\cap(S)^2=0
\qquad\text{for every four-plane }S\subset X.
\tag{24}
\]

Condition (23) holds for all sufficiently large odd $q$, without an explicit first order being claimed. Thus a nonzero actual cycle with the formal common-bivector, two-output coefficient branch cannot occur for $\omega$ in this one common open set. This uses the same physical coefficient for every moving four-plane; it does not transfer genericity from an unrelated residual form.

## Scope

The theorem closes the common-quadratic-annihilator incidence for every odd $q\ge5$. The additional coefficient identity closes its actual formal two-output branch on the established four-plane generic open for all sufficiently large odd $q$.

The distinct proportional-column branch with a common output direction may give only $Bd=0$. That condition does not imply $Bh=0$. The separate [one-quadratic-annihilator theorem](zero-product-one-quadratic-annihilator.md) bounds its full moving zero-product family for every odd $q\ge7$, while retaining the nonzero annihilated output. The $q=5$ common-output branch, presentations using only lower-degree inputs, and the full generic RC assertion remain outside these conclusions.
