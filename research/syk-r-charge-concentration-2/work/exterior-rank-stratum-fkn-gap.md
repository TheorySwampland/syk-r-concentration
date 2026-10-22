# Exterior rank-stratum gap from Boolean stability

Date: 2026-10-22.

This note proves an absolute exponential rank-stratum deficit for the exterior alternating slice tensor, using the one-body stability estimate in [Exterior tensor stability gap](exterior-tensor-stability-gap.md) and the FKN theorem on a balanced Boolean slice. Its key additional input is an exact distance estimate for the kernel of an alternating form with a prescribed isotropic subspace.

The result is uniform in the odd interaction order and uses no finite examples, rank calculations, or enumeration. The FKN constants are absolute but are not numerically extracted here. Thus the conclusion beats any prescribed polynomial deficit for all sufficiently large odd orders, without giving an explicit first order. This is a research derivation awaiting review; it does not by itself prove generic RC.

## Statement

Let $q\ge5$ be odd, put $n=3q-1$, and fix a Hermitian structure and unit volume form on $V=\mathbb C^n$. Set

$$
A=\Lambda^{q-1}V,\qquad B=\Lambda^qV,\qquad
m=\dim A,\qquad \dim B=2m,
$$

and let

$$
\tau(a,b,c)=\operatorname{vol}(a\wedge b\wedge c).
$$

For $0\ne\alpha\in A$, let $K$ be the kernel of the alternating form $\tau_\alpha=\tau(\alpha,-,-)$, and let its rank be $\rho$. Suppose that $T\subset A$ is a complex linear subspace satisfying

$$
\tau(T,K,K)=0.
\tag{1}
$$

Then an absolute constant $c>0$, independent of $q,\alpha,T$, satisfies

$$
\boxed{\quad
\rho-\dim T\ \ge\ c\binom{2q}{q}.
\quad}
\tag{2}
$$

The same assertion applies to the tangent space of any smooth nonzero constant-rank stratum of the map $\alpha\mapsto\tau_\alpha$. Hence, for every such stratum $Y$ of slice rank $\rho$,

$$
\rho-\dim Y\ge c\binom{2q}{q}.
\tag{3}
$$

No conic or radial assumption beyond the usual rank-stratum tangent condition is needed for (2).

## Projection and one-body input

Write $P=P_T$, $Q=P_K$, and $\delta=\rho-\dim T$. Normalize the exterior tensor to unit norm and denote it by $\Psi$. Its one-factor reduced operators are $I_A/m,I_B/(2m),I_B/(2m)$. All operator actions below are on the corresponding tensor arguments; this convention avoids an irrelevant transpose when the tensor is written in dual coordinates.

Condition (1) says that the component with all three projections present is zero. If $s\in\{0,1,2,3\}$ counts the number of present projections in the orthogonal tensor decomposition, only $s=0,1,2$ occur. Moreover,

$$
\mathbb E s
=\frac{\dim T}{m}+\frac{\dim K}{m}
=2-\frac\delta m.
$$

It follows directly that $\delta\ge0$, and that the residual

$$
\mathcal R(P,Q)\Psi
=(P\otimes I\otimes I+I\otimes Q\otimes I
+I\otimes I\otimes Q-2I)\Psi
$$

satisfies

$$
\|\mathcal R(P,Q)\Psi\|^2
=\mathbb E(2-s)^2\le\frac{2\delta}{m}.
\tag{4}
$$

The [symmetric action-map gap](exterior-tensor-stability-gap.md) gives Hermitian one-body operators $X$ on $A$ and $Y$ on $B$, induced by one common Hermitian operator on $V$ and separate scalar shifts, such that

$$
E_0:=\|P-X\|_{\mathrm{HS}}^2+\|Q-Y\|_{\mathrm{HS}}^2
\le C_0\delta,\qquad C_0=\frac83.
\tag{5}
$$

Here every Hilbert–Schmidt norm is **unnormalized**. The common one-body operator can be diagonalized by a unitary change of basis in $V$. In that exterior basis, the eigenvalue functions of $X$ and $Y$ are affine functions on the slices of $(q-1)$-subsets and $q$-subsets of $[n]$.

## Rounding a projection

We use the following balanced-slice consequence of [Filmus, *Friedgut–Kalai–Naor theorem for slices of the Boolean cube*, Theorem 3.1](https://arxiv.org/html/1410.7834v3#S3): there are absolute constants $\epsilon_*>0$ and $F\ge1$ such that, whenever $k/n\in[1/4,1/2]$, a Boolean function on $\binom{[n]}k$ at squared $L^2$ distance at most $\epsilon\le\epsilon_*$ from an affine function is at squared distance at most $F\epsilon$ from one of $0,1,x_i,1-x_i$. The measure is uniform on the slice. Both exterior degrees here lie in that density interval.

For completeness, the passage from operator distance to this Boolean theorem is elementary. Let $P'$ be a projection and $Z$ a real diagonal operator, with diagonal entries $z_I$. Put $p_I=(P')_{II}\in[0,1]$ and $E=\|P'-Z\|_{\mathrm{HS}}^2$. Then

$$
E=\sum_I\bigl[p_I(1-z_I)^2+(1-p_I)z_I^2\bigr].
\tag{6}
$$

Let $f_I$ be a nearest element of $\{0,1\}$ to $z_I$. Equation (6) gives

$$
\sum_I(f_I-z_I)^2\le E,
\qquad
\|P'-\operatorname{diag}f\|_{\mathrm{HS}}^2\le4E.
\tag{7}
$$

For the second inequality, when $f_I=0$ the summand $p_I$ is at most four times $p_I(1-z_I)^2$, and when $f_I=1$ the summand $1-p_I$ is at most four times $(1-p_I)z_I^2$.

If $E/d\le\epsilon_*$, where $d$ is the dimension of the vector space on which $P'$ acts, the FKN theorem supplies a Boolean affine function $g$ differing from $f$ at at most $FE$ coordinates. The squared triangle inequality and (7) therefore give

$$
\|P'-\operatorname{diag}g\|_{\mathrm{HS}}^2
\le(8+2F)E.
\tag{8}
$$

Apply this separately to $(P,X)$ and $(Q,Y)$ in the common one-body eigenbasis. If $\delta<\epsilon_*m/C_0$, their normalized errors satisfy the theorem's hypothesis. We obtain projections $P_*,Q_*$ of constant, coordinate-star, or coordinate-complement form, with

$$
E_1:=\|P-P_*\|_{\mathrm{HS}}^2+\|Q-Q_*\|_{\mathrm{HS}}^2
\le C_1\delta,
\qquad C_1=(8+2F)C_0.
\tag{9}
$$

If $\delta\ge\epsilon_*m/C_0$, the desired lower bound will already follow from the dimension comparison below.

## Coupling the two rounded projections

By the scalar one-factor reduced operators and the squared triangle inequality,

$$
\begin{aligned}
\|[\mathcal R(P_*,Q_*)-\mathcal R(P,Q)]\Psi\|^2
&\le\frac{3E_1}{m},\\
\|\mathcal R(P_*,Q_*)\Psi\|^2
&\le\frac{4\delta+6E_1}{m}
\le\frac{C_2\delta}{m},
\qquad C_2=4+6C_1.
\end{aligned}
\tag{10}
$$

For these diagonal Boolean projections, the last squared norm has a discrete interpretation. Choose a uniformly random ordered partition $(I,J,L)$ of $[n]$ with sizes $q-1,q,q$. It equals the expectation of the square of the integer

$$
P_*(I)+Q_*(J)+Q_*(L)-2.
\tag{11}
$$

There are exactly two types for which (11) vanishes identically:

$$
(P_*,Q_*)=(0,I_B),
\tag{12}
$$

or, for one coordinate $i$,

$$
P_*=P_{\Lambda^{q-1}(e_i^\perp)},
\qquad
Q_*=P_{\Lambda^q(e_i^\perp)}.
\tag{13}
$$

Indeed, $Q_*=0$ cannot work; $Q_*=I$ forces $P_*=0$. If $Q_*$ is the star at $i$, its two contributions sum to $1-1_{i\in I}$, which would require the Boolean $P_*(I)$ to equal $1+1_{i\in I}$. If $Q_*$ is the complement star, its two contributions sum to $1+1_{i\in I}$, forcing the matching complement in (13).

Every other pair has squared residual at least $1/16$. Its integer amplitude depends on at most two coordinates. Every assignment of those coordinates to the three blocks has probability at least

$$
\frac{(q-1)(q-2)}{(3q-1)(3q-2)}\ge\frac1{16}
\qquad(q\ge5).
$$

A nonzero amplitude has squared magnitude at least one; the one-coordinate and constant cases have still larger assignment probabilities. Therefore, unless

$$
\delta\ge\frac{m}{16C_2},
\tag{14}
$$

the rounded pair must have one of the exact forms (12)–(13).

## Distance from a kernel to a complement star

Here is the key additional kernel constraint. Let $M$ be any alternating bilinear form on a Hermitian space $B$, with kernel $K$ and rank $\rho$. Suppose $S\subset B$ is isotropic and has dimension $s$. Then

$$
\boxed{\quad
\|P_K-P_{S^\perp}\|_{\mathrm{HS}}^2\ge s.
\quad}
\tag{15}
$$

The image of $S$ in the nondegenerate alternating quotient $B/K$ is isotropic, so

$$
\dim(S\cap K)\ge s-\frac\rho2.
$$

The projection-distance identity is

$$
\|P_K-P_{S^\perp}\|_{\mathrm{HS}}^2
=\rho-s+2\operatorname{tr}(P_KP_S).
$$

When $\rho\le2s$, use $\operatorname{tr}(P_KP_S)\ge\dim(K\cap S)$ to obtain (15). When $\rho>2s$, the rank difference alone gives a distance at least $\rho-s>s$. This proves (15) without any bound on the singular values or condition number of $M$.

For the actual exterior slice, every one-star

$$
S_i=e_i\wedge\Lambda^{q-1}(e_i^\perp)
$$

is isotropic, since two of its elements wedge to zero. Its dimension is

$$
s=\binom{3q-2}{q-1}.
$$

Thus the exact rounded pair (13) and (9) imply

$$
C_1\delta\ge s.
\tag{16}
$$

This exponential obstruction is why proximity to the equality family cannot persist for an actual slice kernel.

## Minimal slice rank

Every nonzero $\alpha\in\Lambda^{q-1}V$ has

$$
\rho\ge R:=\binom{2q}{q}.
\tag{17}
$$

Choose any nonzero coordinate coefficient $\alpha_S$, with $|S|=q-1$. In the multiplication map $\Lambda^qV\to\Lambda^{2q-1}V$, take columns indexed by $q$-subsets $I\subset S^c$ and rows indexed by $S\cup J$ for the same family of subsets $J$. An off-diagonal entry can be nonzero only if $I\subset S\cup J$, which, because $I\subset S^c$, forces $I=J$. The selected square matrix is diagonal with entries $\pm\alpha_S$. It has size $\binom{|S^c|}{q}=R$. Top-wedge duality identifies this multiplication rank with the slice rank.

For the exact rounded pair (12), therefore,

$$
E_1=\|P\|_{\mathrm{HS}}^2+\|Q-I\|_{\mathrm{HS}}^2
=\dim T+\rho\ge R.
\tag{18}
$$

Together with (9), this again gives $C_1\delta\ge R$.

Finally $m\ge s\ge R$ for $q\ge3$. For the last comparison, monotonicity of the upper binomial argument gives

$$
\binom{3q-2}{q-1}\ge\binom{2q+1}{q-1},
\qquad
\frac{\binom{2q+1}{q-1}}{\binom{2q}{q}}
=\frac{q(2q+1)}{(q+1)(q+2)}\ge1.
$$

Equations (14), (16), (18), and the large-error alternative before (9) prove (2) with the quantified absolute choice

$$
c=\min\left\{
\frac{\epsilon_*}{C_0},
\frac1{16C_2},
\frac1{C_1}
\right\}>0.
\tag{19}
$$

## Rank-stratum consequence

For a smooth stratum $Y$ on which the alternating slice rank is constant, differentiating the rank condition gives $\tau(T_\alpha Y,K,K)=0$. Applying (2) proves (3).

Since

$$
\binom{2q}{q}\ge\frac{4^q}{2q+1},
$$

there is an absolute $q_0$ such that every odd $q\ge q_0$ satisfies

$$
\rho-\dim Y>12q.
$$

The same conclusion holds with any fixed polynomial in place of $12q$. The following application uses the absolute constant directly, without extracting a numerical threshold.

## Uniform four-plane quotient injection

First work on a fixed $n=3q-1$ dimensional space $W$. Define the bad coefficient locus

$$
\mathcal B_q(W)
=\{C\in\Lambda^qW:
\operatorname{Ann}(C)^{q-1}\ne0\}.
$$

This is a closed determinantal locus for multiplication by $C$. The rank-stratum theorem gives the stronger codimension estimate

$$
\boxed{
\operatorname{codim}_{\Lambda^qW}\mathcal B_q(W)
\ge c\binom{2q}{q}+1.
}
\tag{20}
$$

To check the affine and projective dimensions explicitly, stratify nonzero $\alpha\in\Lambda^{q-1}W$ by the rank $\rho$ of $M_\alpha$. Each irreducible component $Y$ of such a stratum can be taken conic. The incidence over its projectivization is

$$
\{([\alpha],C)\in\mathbb P(Y)\times\Lambda^qW:
\alpha\wedge C=0\}.
$$

Its fiber over $[\alpha]$ has affine dimension $\dim\Lambda^qW-\rho$. Top-wedge duality identifies this fiber with $\ker M_\alpha$. Hence its total dimension is

$$
\dim Y-1+\dim\Lambda^qW-\rho
\le\dim\Lambda^qW-c\binom{2q}{q}-1.
$$

The same estimate holds for the finite union over ranks and components. Its projection contains exactly the bad locus; equivalently one may use the full closed incidence over $\mathbb P(\Lambda^{q-1}W)$. This proves (20). The extra $+1$ comes from projectivizing the nonzero annihilator, while leaving $C$ in its full affine coefficient space.

Now put $V=\mathbb C^{3q+3}$. For each four-plane $S\subset V$, the quotient map

$$
\pi_S:\Lambda^qV\longrightarrow\Lambda^q(V/S)
$$

is surjective, so the preimage of $\mathcal B_q(V/S)$ has the same codimension as in (20). Four-planes vary in a Grassmannian of dimension

$$
\dim\operatorname{Gr}(4,V)=4(\dim V-4)=4(3q-1).
\tag{21}
$$

The corresponding closed relative determinantal incidence over this Grassmannian therefore has dimension at most

$$
\dim\Lambda^qV+4(3q-1)-c\binom{2q}{q}-1.
$$

Projection from the Grassmannian is proper. Consequently, whenever

$$
\boxed{
c\binom{2q}{q}+1>4(3q-1),
}
\tag{22}
$$

there is one nonempty Zariski-open subset $\mathcal U_q\subset\Lambda^qV$ such that every $C\in\mathcal U_q$ satisfies, simultaneously for **every** four-plane $S$,

$$
\pi_S(C)\wedge-:
\Lambda^{q-1}(V/S)\longrightarrow\Lambda^{2q-1}(V/S)
\quad\text{is injective}.
\tag{23}
$$

It is then injective in every smaller source degree as well. If a nonzero lower-degree form were killed, multiply it by a suitable exterior monomial to obtain a nonzero degree-$(q-1)$ form; it would still be killed, contradicting (23).

Condition (22) holds for all sufficiently large odd $q$. This supplies an infinite interaction-order range with a common full-coefficient open for all moving four-plane quotients. No finite-instance calculation is used to choose that range, and an explicit first order is not claimed.

## Physical filtration consequence

The quotient theorem gives two simultaneous statements about actual cycles of the same physical coefficient $C\in\mathcal U_q$.

First, for every four-plane $S\subset V$,

$$
\boxed{
\operatorname{Ann}(C)^{q+1}\cap(S)^2=0.
}
\tag{24}
$$

Here $(S)$ is the exterior ideal generated by $S$. Choose a complement $V=S\oplus W$. If a nonzero $\alpha\in(S)^2\cap\Lambda^{q+1}V$ satisfied $C\alpha=0$, let $j\ge2$ be its least nonzero $S$-degree. Its leading component lies in

$$
\Lambda^jS\otimes\Lambda^{q+1-j}W.
$$

The degree-$j$ part of $C\alpha=0$ says that every coefficient of this leading component is killed by $\pi_S(C)$. But $q+1-j\le q-1$, so the lower-degree version of (23) kills the leading component itself, a contradiction. This is an exact filtration argument; it does not replace the physical cycle by a formal coefficient array.

Second, let $U\subset V$ be any two-plane, write $\beta=\pi_U(C)\in\Lambda^q(V/U)$, and let $L\subset V/U$ be any two-plane. Then

$$
\boxed{
\operatorname{Ann}(\beta)^q\cap(L)=0.
}
\tag{25}
$$

Indeed, let $S$ be the inverse image of $L$ in $V$, so $S$ is a four-plane and $(V/U)/L\cong V/S$. A nonzero cycle in $(L)\cap\Lambda^q(V/U)$ has least $L$-degree $j\ge1$; its coefficient degree on $V/S$ is $q-j\le q-1$. The same leading-component argument and (23) give a contradiction. Because (23) holds for every $S$ before any choices are made, (24) and (25) hold for every indicated $S,U,L$ on one and the same open set $\mathcal U_q$.

The theorem therefore excludes degree-$(q+1)$ physical cycles with at least two legs in a four-plane, and degree-$q$ cycles on every two-plane quotient with a leg in a further two-plane, for all sufficiently large odd $q$. It does not yet exclude every possible degree-$(q+1)$ cycle. Generic RC, the remaining cycle configurations, and the lower interaction-order range remain separate questions.
