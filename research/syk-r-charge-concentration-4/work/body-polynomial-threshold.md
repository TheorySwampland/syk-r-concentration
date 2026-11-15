# A polynomial auxiliary-spin threshold for every body channel

Date: 2026-11-15. Status: the explicit polynomial threshold below follows from complete operator bounds, branch normalization, and the full repeated-cluster Schur argument. The constants are deliberately coarse. The theorem covers a growing range of body labels; it does not settle the remaining physical labels or RC.

The [entry](../ENTRY.md) was reread in full. Inputs are the [uniform body spin window](body-uniform-spin-window.md), the [actual vector recoupling](body-vector-subprincipal.md), its [polynomial remainder bound](body-recoupling-bound.md), and the [complete classical body spectrum](body-classical-balanced-spectrum.md). The [eventual one-site sign theorem](higher-label-eventual-sign.md) and the exact scalar signs supply the final normal. No finite physical parameter enumeration or numerical rank certificate is used.

## Quantitative statement

Let $s,c\ge0$, put $m=s+c\ge1$ and $n=m+1$, and let $h$ be an integer auxiliary spin. Then

$$
\boxed{h\ge2^{48}(m+1)^{17}}
\tag{1}
$$

is sufficient for generic full-channel injection:

$$
\boxed{
\Lambda^2\Omega:
\Lambda^2R_h\otimes(M_{s,2c})_{m-1}
\xrightarrow{\ \sim\ }
\Lambda^2R_h^*\otimes(M_{s,2c})_{m+1}.
}
\tag{2}
$$

A relative coefficient recombination of the irreducible spin-$h$ net supplies a witness. Restoring the entire physical factor $V_{\operatorname{Sp}_{2h+2}}(2^{h+1-s-2c},1^{2c})$ preserves the isomorphism. Condition (1) already implies the required physical range and excludes the primitive and invariant endpoints.

There is a separate quantitative matched-spectrum statement. Put $H=h(h+1)$. For

$$
\boxed{h\ge2^{22}n^9,}
\tag{3}
$$

every actual matched kernel spin satisfies

$$
\boxed{
\left|T(T+1)-\lambda H\right|\le2^{40}n^{15}
\quad\text{for some }\lambda\in\Lambda_{s,c},
}
\tag{4}
$$

where

$$
\Lambda_{s,c}
=\left\{2+2\cos\frac{k\pi}{\mu+1}:
c\le\mu\le s+c,\quad1\le k\le\mu\right\}.
\tag{5}
$$

The value $\mu=0$ contributes no source and no root. Repeated values in (5) remain complete eigenspaces throughout the proof.

## Compact normalization of the complete body branch

Use the positive compact symplectic norm on the actual graded body. In the null coordinates $a=X+iZ$, $b=X-iZ$, its complete restriction is the orthogonal sum

$$
M_{s,2c}=
\bigoplus_{\mu=c}^{m}\ \bigoplus_{j=-c}^{c}
\operatorname{CI}_{\mu,j},
\qquad
\operatorname{CI}_{\mu,j}
=\mathbb C[a,b]/(a^{\mu+j+1},b^{\mu-j+1}).
\tag{6}
$$

The summands are inequivalent irreducibles for the compact long-root subgroup, so their orthogonality is literal. The critical and quadratic target degrees in each summand are $\mu-1$ and $\mu+1$.

In the retained Cartesian normalization, $a,b$ are standard compact $\mathfrak{sl}_2$ raising operators. This normalization can be checked on the fundamental representation: the $E\to U$ blocks of $X,Z$ are $\sigma_x/2,\sigma_z/2$, and $(\sigma_x\pm i\sigma_z)/2$ are rank-one partial isometries with mutually orthogonal initial and final spaces. Their compact adjoints complete the two commuting standard $\mathfrak{sl}_2$ triples. The same normalization acts on every actual symplectic summand.

Thus on a branch with highest labels $p=\mu+j$, $q=\mu-j$ and bottom vector $v$, the compact monomial norms are

$$
\|a^ib^kv\|^2
=\|v\|^2
\frac{i!\,p!}{(p-i)!}
\frac{k!\,q!}{(q-k)!}.
\tag{7}
$$

All coordinates and bounds below are on the actual finite body, with the full Cartan quotient retained.

Let $A:M_{m-1}\to M_{m+1}$ be the branchwise isomorphism used in the classical spectrum: multiplication by $a^2$ for $j>0$, by $ab$ for $j=0$, and by $b^2$ for $j<0$. Its inverse has a uniform compact bound:

$$
\boxed{\|A^{-1}\|\le1.}
\tag{8}
$$

Indeed, in a balanced branch the singular value of $ab$ on $a^ib^{\mu-1-i}v$ is

$$
(i+1)(\mu-i)\ge\mu\ge1.
$$

For $j\ge1$, put $r=\mu-j$. The critical basis is $a^{\mu-1-k}b^kv$, $0\le k\le r$. The squared singular value of $a^2$ is

$$
(\mu-k)(\mu+1-k)(j+k)(j+k+1)\ge4.
$$

The negative-$j$ branch is identical after exchanging $a,b$. The orthogonal direct sum proves (8), with no dependence on the number or size of the branches.

## A polynomially conditioned classical pencil

For a balanced branch, (7) at critical degree simplifies to

$$
\|a^ib^{\mu-1-i}v\|^2
=\frac{\|v\|^2(\mu!)^2}{(i+1)(\mu-i)}.
\tag{9}
$$

The ratio of the largest to the smallest squared norm is at most $\mu$, because

$$
\mu\le(i+1)(\mu-i)\le(\mu+1)^2/4\le\mu^2.
$$

One common rescaling of the monomials in each balanced branch therefore makes the synthesis map from the unit path basis have norm at most one and inverse norm at most $\sqrt\mu$. Leave the unbalanced branches in their compact orthonormal bases. The resulting full source coordinate map $V$ obeys

$$
\boxed{\|V\|\le1,\qquad \|V^{-1}\|\le\sqrt m\le n.}
\tag{10}
$$

The branch-dependent common factors in (9), however large or small, are absorbed by these common rescalings. They do not enter the condition number.

In an unbalanced branch with $j\ge1$, the operator $N=(a^2)^{-1}ab$ sends the critical monomial with index $k$ to that with index $k+1$. Its squared compact shift coefficient is

$$
\frac{(k+1)(\mu-j-k)}{(\mu-1-k)(j+k+2)}\le1,
\qquad0\le k<\mu-j.
\tag{11}
$$

The denominator minus the numerator is $(j+1)\mu-2(k+1)>0$. Thus $\|N\|\le1$ on the whole branch, including its zero terminal shift. The same bound holds for $j<0$.

Put $q_u=(u-2)ab-a^2-b^2$. In the coordinates (10), the complete normalized leading operator

$$
F(u)=V^{-1}A^{-1}m_{q_u}V
$$

has balanced blocks $(u-2)I_\mu-J_\mu$, where $J_\mu$ is the unit path adjacency matrix, and unbalanced blocks $-I+(u-2)N-N^2$ with $N$ contractive. For $0\le u\le4$, the latter inverse has the exact finite expansion

$$
[-I+(u-2)N-N^2]^{-1}
=-\sum_{\ell=0}^{r}
U_\ell\!\left(\frac{u-2}{2}\right)N^\ell.
\tag{12}
$$

The elementary bound $|U_\ell(x)|\le\ell+1$ for $x\in[-1,1]$ gives

$$
\boxed{\|F(u)^{-1}\|_{\rm unbalanced}\le n^2.}
\tag{13}
$$

Thus the nilpotent blocks incur a polynomial inverse bound, not an exponential sum of arbitrary polynomial coefficients. On the balanced blocks the inverse norm is the reciprocal of the distance to the path spectrum.

Distinct roots in (5) have distance at least $8/n^3$, by the complete classical spectrum theorem. Set

$$
g=n^{-3}.
\tag{14}
$$

The spacing statement is vacuous if there is only one distinct root. Equations (12)–(14) will control the complete complementary inverse, including every unbalanced branch.

## Uniform actual recoupling bound

The [uniform window theorem](body-uniform-spin-window.md) applies once $h\ge10368n^5$. Every actual matched kernel spin then satisfies

$$
T\ge\frac{h+1}{36m(m+1)},
\qquad
\frac1{1296m^2(m+1)^2}\le\frac{T(T+1)}H
\le4-\frac1{1296m^2(m+1)^2}.
\tag{15}
$$

Use the weaker convenient margin $\delta=1/(4096n^4)$. The full body spins in the critical, middle, and target grades are at most $2m+1<3n$. At $h\ge2^{20}n^5$, (15) makes the complete stable coupling range automatic. The lower bound gives $T>3n$. For the upper boundary, $\delta h\ge256n$ implies $T<2h$ and

$$
2h-T
=\frac{(2h)(2h+1)-T(T+1)}{2h+T+1}
\ge\frac{\delta h-2}{5}>3n.
\tag{16}
$$

Consequently every angular label needed by the actual two-factor product is physically present. No representation boundary is silently continued past an endpoint.

The compact coordinate norm satisfies $\|x_i\|\le\sqrt{m(m+1)}/2\le n$ on both consecutive body maps. The exact remainder calculation therefore gives

$$
\mathsf K_{h,T}=H m_{q_u}+K_1(h,T)+E^{\rm raw}_{h,T},
\qquad u=T(T+1)/H,
\tag{17}
$$

$$
\|K_1(h,T)\|\le2^{13}n^5\sqrt H,
\qquad
\|E^{\rm raw}_{h,T}\|\le2^{37}n^{10}.
\tag{18}
$$

These estimates hold on the complete actual grades and in the exact Clebsch multiplicity placement. The proof in [the remainder note](body-recoupling-bound.md) uses the six possible vector angular transitions as direct sums of the retained multiplicity matrices, so it incurs no body-dimension loss.

Apply (8) and (10) to (17). With deliberately relaxed constants, the actual normalized matrix has the form

$$
\boxed{
\widetilde K_{h,T}/H
=F(u)+H^{-1/2}B_{h,T}+H^{-1}E_{h,T},
\quad
\|B_{h,T}\|\le M_n:=2^{13}n^6,
\quad
\|E_{h,T}\|\le E_n:=2^{38}n^{11}.
}
\tag{19}
$$

The full first correction, including the generator term $\tau\{Z,\mathbf L\cdot x\}/2$, has exactly one long-root-complement factor in every term. Its source-target normalization and the coordinate map (10) preserve branch indices. Therefore, for the complete balanced root projector $P_\lambda$,

$$
\boxed{P_\lambda B_{h,T}P_\lambda=0.}
\tag{20}
$$

This is the exact repeated-cluster cancellation, not a norm estimate. Keeping the actual $h,T$ dependence of $B_{h,T}$ avoids any additional coefficient approximation.

## Quantitative Schur localization

Assume (3). Every preceding window and recoupling hypothesis follows. Write

$$
\mathcal R=H^{-1/2}B_{h,T}+H^{-1}E_{h,T},
\qquad
\rho=\frac{M_n}{\sqrt H}+\frac{E_n}{H}.
$$

Since $n\ge2$ and $\sqrt H\ge h$, (3) gives

$$
\rho\le2^{-9}n^{-3}+2^{-6}n^{-7}<g/4.
\tag{21}
$$

If $\operatorname{dist}(u,\Lambda_{s,c})>2\rho$, the balanced inverse norm is less than $(2\rho)^{-1}$, while the full unbalanced inverse norm is at most $n^2$ by (13). Hence $\|F(u)^{-1}\mathcal R\|<1$, contradicting a kernel. Any actual kernel thus has a unique nearby distinct root $\lambda$, with $|u-\lambda|\le2\rho<g/2$.

Let $P=P_\lambda$ and $Q=1-P$. Every other balanced eigenvalue is at distance at least $8g-g/2$, and all unbalanced inverses remain bounded by $n^2$. Thus

$$
\|[QF(u)Q]^{-1}\|\le n^3,
\qquad
\boxed{\|[Q(F(u)+\mathcal R)Q]^{-1}\|\le2n^3.}
\tag{22}
$$

The second estimate uses $n^3\rho<1/4$. The full repeated root space is kept in $P$, and the full unbalanced part is kept in $Q$.

The Schur complement on $P$ is

$$
(u-\lambda)P+H^{-1}PE_{h,T}P
-P\mathcal RQ[Q(F(u)+\mathcal R)Q]^{-1}Q\mathcal RP.
\tag{23}
$$

Its order-$H^{-1/2}$ diagonal term vanishes by (20). A kernel vector has nonzero $P$ component because the $Q$ block is invertible. Equations (22)–(23) therefore give

$$
|T(T+1)-\lambda H|
\le E_n+2n^3(M_n+E_n/\sqrt H)^2.
\tag{24}
$$

Under (3), $E_n/\sqrt H\le2^{16}n^2\le M_n$, since $8\le n^4$. Thus the right side of (24) is at most

$$
2^{38}n^{11}+2^{29}n^{15}
<2^{40}n^{15}.
$$

This proves (4) with every conditioning, target-normalization, and complementary-inverse factor included.

## Integer separation at the polynomial threshold

Now impose (1), which is stronger than (3), and put $C_n=2^{40}n^{15}$. Two distinct integer spins attached to the same root in (4) have Casimir difference at least

$$
2\min(T,T')+2\ge\frac{h}{18n^2}>2C_n.
\tag{25}
$$

The first inequality uses (15); the last follows from $h\ge2^{48}n^{17}$ and $2^7>18$. Hence at most one integer spin can occur near each distinct root, regardless of its repeated body multiplicity.

For two different roots, (4) and the separation $8/n^3$ give

$$
|T(T+1)-T'(T'+1)|
\ge\frac{8H}{n^3}-2C_n
\ge\frac{6H}{n^3},
\tag{26}
$$

because (1) implies $C_n\le H/n^3$. If $|T-T'|\le2$, the source triangle $T,T'\le2h+s+2c-1$ instead bounds this Casimir difference by $8h+8n+2\le10h$. But (1) gives $6H/n^3>10h$, a contradiction. Therefore the complete actual matched kernel satisfies

$$
\boxed{|T-T'|>2\quad\text{for every pair of distinct kernel spins}.}
\tag{27}
$$

The exchange-parity restriction defining the ordinary antisymmetric source remains exact throughout. The localization was proved on the complete stable carrier and therefore applies to that invariant sector without deleting a possible multiplicity.

## Completion of the full normal

Condition (1) implies all inequalities in the explicit spin-window theorem, including $T>3$ and

$$
T(T+1)>s(2h-s+1)
\tag{28}
$$

for every actual kernel spin. When $c\ge1$, it also implies $h+1\ge18m(m+1)$, so the [full one-site theorem](higher-label-eventual-sign.md) makes every $\gamma_a$ have the same nonzero sign $(-1)^c$. When $c=0$, the [exact scalar vector formula](scalar-one-site-vector.md) gives strict positivity, and $h>s$ excludes its zero-parameter-spin endpoint.

The actual Ward normal is the restriction of the diagonal multiplicity form with entries

$$
\frac{\gamma_a}{2}
[T(T+1)+j_a(j_a+1)-H],
\qquad j_a=h+s-2a.
\tag{29}
$$

Equation (28) makes every bracket positive. The definite form (29) remains nondegenerate on the actual real crossed-image subspace and its complexification. The proofs in [the complete body assembly](body-eventual-localization.md) and [the scalar assembly](scalar-eventual-injection.md) retain that full image and its unique antisymmetric lift.

Equation (27) removes all spin-two blocks between distinct kernel spins. Since $T>3$, the quadrupole theorem supplies a nonsingular spin factor on every remaining self block. The finitely many determinant-open conditions on the same five-dimensional relative coefficient direction intersect. One actual relative direction therefore has invertible normal on the whole matched kernel. Its Schur determinant proves (2). This last argument needs no additional threshold or quantitative conditioning assumption.

## Scope

The sufficient bound depends only on $m=s+c$, equivalently only on the relative source degree $d=m-1$. In that degree it is $h\ge2^{48}(d+2)^{17}$. Thus it supplies a growing range of complete body channels, with all physical multiplicities retained, rather than merely a separate unspecified threshold at each fixed label.

The constant and exponent have not been optimized. The invariant scalar channel $s=h+1$, the primitive positive-label boundary, and the complementary range of growing labels remain outside (1). The exceptional spins zero and three are excluded by the proved window, not treated as invertible quadrupole cases. Any further exterior ideal containment or RC conclusion requires its separate physical assembly; no full RC claim is made here.
