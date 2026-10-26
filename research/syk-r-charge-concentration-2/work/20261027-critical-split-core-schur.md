# Split carrier core and the actual Wick Schur pencil

Date: 2026-10-27. Author: Lacia research team.

Status: an exact simultaneous reduction for the whole actual Wick family, awaiting independent review. A split even carrier core can be made nonsingular in every compound block. The remaining full-block problem is then a quadratic Schur pencil in the free row, with the odd canonical vector fixed throughout that pencil. No small-corank assertion is made for the remaining Schur forms.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, instance enumeration, or numerical rank certificate is used. The established constant bound for $M_{q-2}$ is retained without further review.

## One actual coefficient family

Let $q=2m+1\ge5$, let $A=A'\oplus\mathbb Ca_q$ with $\dim A'=2m$, and let $\dim B=2q$. Choose body two-forms $\omega_1,\ldots,\omega_m$ and put

$$
K=\operatorname{diag}(J\omega_1,\ldots,J\omega_m),
\qquad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

Let $v=(v_1,\ldots,v_{2m})^{\mathsf T}$ be an arbitrary column of actual body two-forms, and use the full skew matrix

$$
\boxed{\qquad
\beta(\omega,v)=
\begin{pmatrix}K&v\\-v^{\mathsf T}&0\end{pmatrix}.
\qquad}
\tag{1}
$$

No entry in (1) is replaced by an independent scalar during the argument. The inverse operators below are inverses of specified ordinary linear maps between exterior degrees, not inverses of body forms in the exterior algebra.

For $i\in[2m]$, let $p(i)=\lceil i/2\rceil$, and let $\tau(i)$ be its partner in $\{2p(i)-1,2p(i)\}$. For a carrier subset $I\subset[2m]$, write

$$
\Omega_I=\prod_{i\in I}\omega_{p(i)}.
\tag{2}
$$

Repeated factors are included when both members of a pair lie in $I$.

## A simultaneous nondegenerate core

Fix $1\le s\le q-1$ and put $d=q-s$. The core restriction of the $s$th Wick block has source

$$
U_s=\Lambda^sA'\otimes\Lambda^dB.
$$

The determinant compound of $K$ has exactly one potentially nonzero entry in each carrier row:

$$
\det K_{I,J}
=
\begin{cases}
\sigma_I\Omega_I,&J=\tau(I),\\
0,&J\ne\tau(I),
\end{cases}
\qquad \sigma_I\in\{1,-1\}.
\tag{3}
$$

Thus, after the signed carrier permutation, its body map is the direct sum of

$$
L_I:\Lambda^{q-s}B\longrightarrow\Lambda^{q+s}B,
\qquad f\longmapsto\Omega_I f,
\qquad |I|=s.
\tag{4}
$$

There is a nonempty parameter open $\mathcal U$ on which every map (4), for every carrier subset and every $s$, is an isomorphism. Indeed, choose a symplectic two-form $L$ and first set every $\omega_i=L$. Then (4) is multiplication by $L^s$, a linear symplectic Lefschetz isomorphism. Each determinant is a polynomial in the actual two-form coefficients, and only finitely many such determinants occur for a fixed $q$. Their simultaneous nonvanishing defines the required nonempty open.

This open also contains linearly independent tuples $(\omega_1,\ldots,\omega_m)$. Linear independence is another nonempty open in the same irreducible tuple space, and $m\le\dim\Lambda^2B$. Hence the proof does not force the scalar-core specialization. Each $\omega_i$ is symplectic on $\mathcal U$, since the $s=1$ map in (4) is its middle Lefschetz map.

Let $A_s(\omega)$ denote the resulting alternating matrix on $U_s$, after fixing a body volume and the Wick block sign. Equation (3) proves that $A_s$ is nonsingular on $\mathcal U$.

## The full Schur form

Split the full source as

$$
E_s=U_s\oplus R_s,
\qquad
R_s=(a_q\wedge\Lambda^{s-1}A')\otimes\Lambda^{q-s}B.
\tag{5}
$$

The entire actual block, in ordinary vector-space coordinates, is

$$
M_s(\omega,v)=
\begin{pmatrix}
A_s(\omega)&B_s(\omega,v)\\
-B_s(\omega,v)^{\mathsf T}&D_s(\omega,v)
\end{pmatrix}.
\tag{6}
$$

Here $B_s$ is linear in $v$. Expanding a compound entry in its column indexed by $q$ expresses it as a sum of a free-row coefficient times an $(s-1)$st core minor. The block $D_s$ is homogeneous quadratic in $v$ for $s\ge2$, because its row and column sets each contain $q$ and the $(q,q)$ entry vanishes. For $s=1$, it is zero.

Ordinary block elimination gives the exact remaining form

$$
\boxed{\qquad
S_s(\omega,v)
=D_s(\omega,v)
+B_s(\omega,v)^{\mathsf T}A_s(\omega)^{-1}B_s(\omega,v),
\qquad
\operatorname{corank}M_s(\omega,v)
=\operatorname{corank}S_s(\omega,v).
\qquad}
\tag{7}
$$

The source of $S_s$ has dimension

$$
\dim R_s=\binom{q-1}{s-1}\binom{2q}{q-s}.
\tag{8}
$$

For fixed $\omega\in\mathcal U$, equation (7) is an actual quadratic pencil of alternating forms in the $2m$ free body two-forms. Its coefficients are rational functions of the actual $\omega_i$ coefficients, defined on $\mathcal U$. There are no higher powers of $v$ hidden in the Schur form, since its eliminated block is independent of $v$.

For clarity, the inverse in (7) is explicit from (3): after the signed carrier permutation, its components are the inverse linear maps $L_I^{-1}$ of (4). Products with the free-row multiplication maps generally do not commute with these inverses. Localizing a formal scalar coefficient ring would instead make $K$ an invertible skew matrix and would give zero scalar Schur complement, since $v^{\mathsf T}K^{-1}v=0$. That formal argument does not apply to (7). The possible rank in (7) measures the failure of the middle-degree Lefschetz inverses to behave as inverses in the coefficient algebra.

## First and second block

For $s=1$, write

$$
L_i:\Lambda^{q-1}B\longrightarrow\Lambda^{q+1}B,
\qquad f\longmapsto\omega_i f.
$$

The whole first block reduces to the alternating form associated, up to the harmless fixed convention sign, with the operator

$$
\boxed{\qquad
S_1(\omega,v)
=\sum_{i=1}^m
\left(
v_{2i-1}L_i^{-1}v_{2i}
-v_{2i}L_i^{-1}v_{2i-1}
\right)
:
\Lambda^{q-1}B\longrightarrow\Lambda^{q+1}B.
\qquad}
\tag{9}
$$

Each occurrence of $v_j$ is exterior multiplication between the indicated degrees. The separate middle inverses are essential. Formula (9) retains the entire remaining source, of dimension $\binom{2q}{q-1}$.

For $s=2$, every core inverse is multiplication by one of $\omega_i^2$ or $\omega_i\omega_j$, inverted as a middle-degree linear map

$$
\Lambda^{q-2}B\longrightarrow\Lambda^{q+2}B.
$$

The remaining source is

$$
R_2\cong A'\otimes\Lambda^{q-2}B.
$$

Its full Schur form is the quadratic expression (7), with both $D_2$ and the inverse-core term retained. Nonsingularity of the core alone proves no rank statement about this remaining form.

## Fixed odd canonical vector

Suppose $s=q-2r$ is odd. Write $D_K$ for the contraction operator using only the core entries $K$, with body multiplication as in the Wick construction. The projection to $R_s$ of the canonical kernel vector $C_r=D_\beta^r\operatorname{vol}_A/r!$ is

$$
\boxed{\qquad
k_s(\omega)
=a_q\wedge\frac{D_K^r}{r!}\operatorname{vol}_{A'}
\in R_s.
\qquad}
\tag{10}
$$

It is independent of $v$: any contraction using a free-row entry removes $a_q$, and therefore contributes only to $U_s$. It is nonzero on a nonempty open, as seen at the common symplectic specialization. Shrink $\mathcal U$ by these finitely many nonvanishing conditions if necessary.

The full canonical vector lies in the radical of $M_s$. Because $A_s$ is invertible, solving its upper row and substituting into the lower row proves

$$
S_s(\omega,v)k_s(\omega)=0
\qquad\text{for every }v.
\tag{11}
$$

Thus each odd Schur pencil has the fixed canonical line that its parity floor requires. For $s=1$, its vector is the body form $\prod_i\omega_i$. The dimension in (8) has the same parity as the full block, since its eliminated alternating summand is nonsingular. There is no parity obstruction to a nonsingular even Schur block, and no additional odd floor follows merely from this reduction.

## Column relation and remaining target

The formal canonical column in (1) can be written without dividing by a body form:

$$
c_q=\prod_{i=1}^m\omega_i,
\qquad
\begin{pmatrix}c_{2i-1}\\c_{2i}\end{pmatrix}
=-J^{-1}
\begin{pmatrix}v_{2i-1}\\v_{2i}\end{pmatrix}
\prod_{j\ne i}\omega_j.
\tag{12}
$$

All components have body degree $2m=q-1$, and $\beta c=0$. The last row vanishes pair by pair because the two free-row forms commute. When all $\omega_i$ coincide, (12) has a large common factor and reduces to the prohibited degree-two column relation. Distinct core forms remove that immediate formal factorization. They do not by themselves prove absence of actual lower-degree column relations after exterior specialization.

The [column-syzygy propagation theorem](20261027-critical-wick-column-syzygy-propagation.md) therefore remains a mandatory constraint: any nonzero actual relation of degree at most $q-2$ already forces more total corank than the critical allowance. No such relation is ruled out here.

The remaining rank question is precise: for each unclosed $s$, construct actual $(\omega,v)$ with $\omega\in\mathcal U$ for which the entire quadratic form $S_s(\omega,v)$ has at most the required small radical. A successful specialization for one $s$ would define a nonempty rank open in the unrestricted actual $\beta$ space and could be intersected with the already established block opens. The high odd bound does not imply the rank of these lower Schur forms, and no factorization through that block is asserted.
