# A nonsingular top even Wick block

Date: 2026-10-27. Author: Lacia research team.

Status: an explicit uniform construction for one actual Wick block, awaiting independent review. For every odd $q\ge5$, the block $M_{q-1}$ in the [critical Wick decomposition](20261027-critical-wick-parity-target.md) is nonsingular on a nonempty two-form parameter open. This is a positive block-rank result, not a full critical coefficient of small corank.

The [unit entry](../ENTRY.md) was reread in full for this batch. No finite exterior instance, enumeration, numerical rank certificate, or additional review of a completed result is used. The Markdown style skill was applied.

## Statement and construction

Write $q=2m+1\ge5$, and let

$$
V=A\oplus B,
\qquad \dim A=q,
\qquad \dim B=2q.
$$

Choose a decomposition of $B$ into $q$ two-planes with volume forms $z_0,\ldots,z_{q-1}$, and put

$$
L=\sum_{j=0}^{q-1}z_j,
\qquad \omega_j=L+t z_j.
$$

Indices in the following matrix are taken modulo $q$. Define the actual odd-cycle matrix

$$
\beta_{j,j+1}=\omega_j,
\qquad \beta_{j+1,j}=-\omega_j,
$$

with all other entries zero. Let $C=\exp(D)\operatorname{vol}_A$ be its Pfaffian replacement coefficient, as in the [Wick note](pfaffian-replacement-wick.md#family).

**Theorem.** For every sufficiently small nonzero real $t$, the actual alternating block

$$
M_{q-1}(\beta)
\quad\text{on}\quad
\Lambda^{q-1}A\otimes B
$$

is nonsingular. Consequently its determinant is a nonzero polynomial in the unrestricted two-form entries $\beta_{ij}$.

The parameter $t$ may depend on $q$; the proof covers the complete odd range $q\ge5$ and constructs no finite list of matrices.

## Pfaffian Gram reduction

For an odd skew matrix over a commutative ring, its adjugate is the outer product of its signed maximal-Pfaffian vector. Therefore, up to diagonal changes of signs in the $A$ basis, the $(q-1)$-compound entries in the Wick formula are

$$
p_i p_j,
\qquad
p_i=\operatorname{Pf}(\beta_{\widehat i,\widehat i}).
\tag{1}
$$

Deleting vertex $i$ from the odd cycle leaves a path with a unique perfect matching. Hence, up to an individual sign that does not affect nonsingularity,

$$
p_i=\prod_{j\in S_i}\omega_j,
\qquad
S_i=\{i+1,i+3,\ldots,i+2m-1\}\pmod q.
\tag{2}
$$

Because all $p_i$ lie in the paired subalgebra, the pairing on $\Lambda^{q-1}A\otimes B$ splits over the physical two-planes. For the plane with volume $z_l$, its matrix is, up to nonzero scalars and basis signs,

$$
\begin{pmatrix}0&G_l(t)\\-G_l(t)^{\mathsf T}&0\end{pmatrix},
\qquad
G_l(t)_{ij}=[z_0\cdots\widehat z_l\cdots z_{q-1}]\,
\bigl(p_i|_{z_l=0}\bigr)\bigl(p_j|_{z_l=0}\bigr).
\tag{3}
$$

Terms pairing vectors from two different physical two-planes vanish, since products of the $p_i$ cannot supply the two unmatched singleton vectors. Thus it suffices to show that each symmetric $q$-by-$q$ Gram matrix $G_l(t)$ is nonsingular. Cyclic symmetry reduces the proof to $l=0$.

## Boolean middle pairing

Work now in

$$
T=\mathbb R[z_1,\ldots,z_{2m}]/(z_1^2,\ldots,z_{2m}^2),
\qquad L=z_1+\cdots+z_{2m},
$$

giving each $z_j$ degree one. Write

$$
\langle f,g\rangle_{\mathrm{top}}
=[z_1\cdots z_{2m}]fg,
\qquad f,g\in T_m.
$$

The subspace

$$
V_0=L^{m-1}T_1\subset T_m
\tag{4}
$$

has dimension $2m$ and a nondegenerate top pairing. Moreover, for

$$
P_2=\ker\left[\Lambda:T_2\to T_1\right],
\qquad \Lambda(z_I)=\sum_{j\in I}z_{I\setminus\{j\}},
$$

the subspace $L^{m-2}P_2$ is orthogonal to $V_0$ and has positive definite top pairing.

Here is a direct version of the Boolean Lefschetz fact used in this assertion. Give the monomials the standard positive inner product. Then $\Lambda$ is the adjoint of multiplication by $L$, and

$$
[\Lambda,L]|_{T_j}=(2m-2j)I.
$$

The resulting strings give $T_j=\bigoplus_{a\le j}L^{j-a}P_a$, where $P_a=\ker\Lambda|_{T_a}$. For real $u,v\in P_a$,

$$
\langle L^{m-a}u,L^{m-a}v\rangle_{\mathrm{top}}
=(-1)^a(2m-2a)!\,(u,v)_{\mathrm{monomial}}.
\tag{5}
$$

Distinct primitive strings are orthogonal for the top pairing. For completeness, the coefficient identity underlying (5) is

$$
\sum_{I\subset J,\ |I|=a}u_I=(-1)^a u_{J^c},
\qquad |J|=2m-a.
$$

Indeed $\Lambda u=0$ means that the associated multilinear polynomial is unchanged by simultaneous translation of all its variables. Evaluate that identity at $\mathbf1_J=-\mathbf1_{J^c}+\mathbf1$ and use homogeneity. The coefficient formula for $L^{2m-2a}u$ now proves (5). Orthogonality follows by moving powers of $L$ to their adjoints and using primitivity. Taking $a=0,1,2$ proves the assertions about (4).

## Expansion and the missing direction

Set

$$
F_i(t)=p_i|_{z_0=0}
=L^m+tL^{m-1}u_i+t^2L^{m-2}v_i+O(t^3),
\tag{6}
$$

where

$$
u_i=\sum_{j\in S_i\setminus\{0\}}z_j,
\qquad
v_i=\sum_{\{j,k\}\subset S_i\setminus\{0\}}z_jz_k.
$$

The $q$ points $u_i$ are affinely independent in the $2m$-dimensional space $T_1$. To see this, let $A_{ij}=\mathbf1_{j\in S_i}$ be the full $q$-by-$q$ cyclic incidence matrix. At a $q$th root of unity $\zeta$, its eigenvalue is

$$
\zeta+\zeta^3+\cdots+\zeta^{2m-1}
=\begin{cases}
m,&\zeta=1,\\
-1/(1+\zeta),&\zeta\ne1.
\end{cases}
$$

All are nonzero. If $\sum_i c_i=0$ and $\sum_i c_i u_i=0$, then $A^{\mathsf T}c$ is supported only in its zeroth coordinate. Its coordinate sum is $m\sum_i c_i=0$, so it is zero, and $c=0$.

Consequently the regular vectors

$$
g_i(t)=\frac{F_i(t)-F_0(t)}{t},
\qquad 1\le i\le2m,
\tag{7}
$$

have leading terms forming a basis of $V_0$. Their Gram matrix is therefore nonsingular at $t=0$ and for all sufficiently small $t$.

To find the remaining direction, take

$$
c_i=\frac2q-\mathbf1_{i=0}-\mathbf1_{i=1},
\qquad Q=\sum_i c_i v_i.
$$

The two sets $S_0$ and $S_1$ partition $\{1,\ldots,2m\}$, and every body index belongs to exactly $m$ of the $S_i$. Hence

$$
\sum_i c_i=0,
\qquad \sum_i c_i u_i=-\frac Lq.
$$

It follows that

$$
H(t):=\sum_i c_iF_i(t)+\frac tqF_0(t)
=t^2\left(L^{m-2}Q+\frac1qL^{m-1}u_0\right)+O(t^3).
\tag{8}
$$

The class of $Q$ in $T_2/(LT_1)$ is nonzero. A pair of adjacent cyclic indices belongs to no $S_i$, while a pair at cyclic distance two belongs to exactly $m-1$ of them. Thus, writing $Q_{jk}$ for the coefficient of $z_jz_k$,

$$
Q_{12}=Q_{34}=0,
\qquad Q_{13}=Q_{24}=\frac{2(m-1)}q-1=-\frac3q.
$$

All four indices exist because $m\ge2$. Therefore

$$
Q_{13}+Q_{24}-Q_{12}-Q_{34}=-\frac6q\ne0.
\tag{9}
$$

For any $L\ell\in LT_1$, its corresponding four-coefficient difference is zero: the coefficient of $z_jz_k$ is the sum of the two coefficients of $\ell$. Equation (9) proves the claim. In the primitive decomposition $T_2=LT_1\oplus P_2$, write $Q_2\ne0$ for the primitive component of $Q$.

## Nonzero Schur complement

For small $t$, project $H(t)$ orthogonally, using the top pairing, away from the nondegenerate span of the vectors (7). Call the result $h(t)$. The inverse Gram matrix of (7) is regular near zero. Since $H(t)=O(t^2)$, replacing its leading projection by the projection to $V_0$ changes only terms of order at least three. Equations (8) and (9) therefore give

$$
h(t)=t^2L^{m-2}Q_2+O(t^3).
$$

By (5),

$$
\langle h(t),h(t)\rangle_{\mathrm{top}}
=t^4(2m-4)!\,(Q_2,Q_2)_{\mathrm{monomial}}+O(t^5),
\tag{10}
$$

whose leading coefficient is strictly positive. Thus the additional Schur complement is nonzero for sufficiently small nonzero real $t$.

The vectors (7) and $H(t)$ span the same space as the $F_i(t)$ when $t\ne0$. Indeed, the coefficient vectors of (7) have coordinate sum zero, whereas the coefficient vector defining $H(t)$ has sum $t/q$. Hence (10), together with the nondegenerate Gram matrix of (7), proves that the Gram matrix of all $q$ vectors $F_i(t)$ is nonsingular. This is $G_0(t)$ in (3). Cyclic symmetry proves the same assertion for every $G_l(t)$, completing the theorem.

## Scope

This gives a concrete nonempty parameter open for one nontrivial even block of the actual critical Wick family. The same coefficient is retained in every Pfaffian and every Gram entry. The argument uses a real primitive pairing only to certify a nonzero polynomial; the resulting nonempty open is also an open over $\mathbb C$.

The constructed coefficient remains inside the [paired-body family](20261027-critical-paired-body-parity.md), so its full critical kernel is large. That obstruction must occur in its other Wick blocks. Consequently this theorem does not claim a small total corank, establish the odd-block bounds, or remove the principal-quotient and even-power exceptions. Its contribution is the actual nonsingularity of $M_{q-1}$ for every odd $q\ge5$.
