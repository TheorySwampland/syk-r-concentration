# A dependent free-row pair forces a large second-block kernel

Date: 2026-10-27. Author: Lacia research team. Status: a uniform individual-member obstruction for the actual split-core family, awaiting independent review.

The [unit entry](../ENTRY.md) was reread in full. This note continues the accepted [second-block residual](20261027-second-wick-symplectic-incidence.md) and [split-core reduction](20261027-critical-split-core-schur.md). It does not infer an individual rank from the [absence of a common kernel](20261027-second-wick-universal-row-kernel.md). No finite instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

Let $q=2m+1\ge5$, let $\dim B=2q$, and retain
\[
\beta=\begin{pmatrix}K&v\\-v^{\mathsf T}&0\end{pmatrix},
\qquad
K=\operatorname{diag}(J\omega_1,\ldots,J\omega_m),
\qquad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\tag{1}
\]
Assume the product wedge maps
\[
\omega_i\omega_j:\Lambda^{q-2}B\longrightarrow\Lambda^{q+2}B
\]
are isomorphisms for every core pair $i,j$, including $i=j$.

**Theorem.** If, for even one core pair $i$, its two free-row entries $v_{2i-1},v_{2i}\in\Lambda^2B$ are linearly dependent over $\mathbb C$, then
\[
\boxed{\qquad
\operatorname{corank}M_2(\beta)\ge(q-3)(q+3)=q^2-9.
\qquad}
\tag{2}
\]
Thus every coefficient in this subset fails the current critical total-corank allowance. In particular, both free-row entries in every carrier pair must be linearly independent in any successful split-core construction. This necessary condition does not prove rank for fully independent pairs.

## Exact one-sided residual block

A determinant-one change of basis in the selected two-dimensional carrier pair preserves its core $J\omega_i$. Linear dependence lets us arrange that its free-row entries are $(f,0)$, including $f=0$. Call its two residual carrier coordinates $+$ and $-$, and call the remaining residual coordinates $R$.

The actual full second block has the nonsingular core restriction already proved in the split-core note. Its exact Schur residual acts on
\[
A'\otimes\Lambda^{q-2}B,
\qquad \dim A'=q-1.
\]
In the decomposition $+,-,R$, it has the alternating block form
\[
\boxed{\qquad
S_2=
\begin{pmatrix}
A&B&C\\
-B^{\mathsf T}&0&0\\
-C^{\mathsf T}&0&D
\end{pmatrix}.
\qquad}
\tag{3}
\]
Here $A,B$ are square matrices of size $\binom{2q}{q-2}$, and $D$ acts on $(q-3)\binom{2q}{q-2}$ residual dimensions. The blocks $B,D$ are independent of $f$.

One direct way to retain all Schur terms in this assertion is to use carrier covariance. The transformation $\operatorname{diag}(t,t^{-1})$ in the selected pair preserves $K$ and sends $(f,0)$ to $(tf,0)$. Core elimination respects this congruence. The residual is polynomial of degree two in the free row. Its $--$ block would have carrier weight $-2$, and its $-R$ block weight $-1$, so both must vanish: a polynomial in $t$ cannot have those negative powers. The $+-$ and $RR$ blocks have weight zero and hence equal their values at $f=0$. The remaining blocks have the permitted positive weights and give $A,C$ in (3).

Equivalently, substitution of $(f,0)$ in the exact residual equations
\[
KU_xK=vx^{\mathsf T}K+Kxv^{\mathsf T},
\qquad
\mathcal S_{K,v}(x)=KU_xv-v(x^{\mathsf T}v)
\]
gives the same zero blocks. The covariance argument applies to this complete residual; it does not discard its core-inverse contribution.

Delete the selected carrier pair and let $\gamma$ be the resulting skew matrix. Its carrier dimension is $q-2$, while its body space is still $B$ of dimension $2q$. At $f=0$, the original coefficient is the carrier direct sum of $J\omega_i$ and $\gamma$. Therefore the block $D$ in (3) is exactly the second-compound Schur residual of $\gamma$, still on body source degree $q-2$.

The compound-core restriction of $\gamma$ is nonsingular by the same product assumptions. Hence
\[
\operatorname{corank}D
=\dim\ker\left[
\operatorname{Comp}_2(\gamma):
\Lambda^2\mathbb C^{q-2}\otimes\Lambda^{q-2}B
\longrightarrow
\Lambda^2(\mathbb C^{q-2})^*\otimes\Lambda^{q+2}B
\right].
\tag{4}
\]
Neither the body dimension nor the body source degree is reduced when the carrier pair is deleted.

## A block-rank inequality

Every matrix of the form (3), with the $+$ and $-$ spaces of equal dimension, satisfies
\[
\operatorname{corank}S_2\ge\operatorname{corank}D.
\tag{5}
\]
To see this directly, put $r=\dim\ker B=\dim\operatorname{coker}B$ and $k=\dim\ker D$. There are $r$ kernel vectors of the form $(0,y,0)$ with $By=0$.

The map
\[
\ker D\longrightarrow\operatorname{coker}B,
\qquad z\longmapsto[Cz]
\]
has kernel dimension at least $k-r$. For every vector in this kernel, choose $y$ solving $By=-Cz$. Then $(0,y,z)$ belongs to the kernel of (3). Together with the preceding $r$ vectors, these give at least $k$ independent kernel vectors. If $k<r$, the first $r$ vectors already suffice. This proves (5), regardless of the sizes or ranks of $A$ and $C$.

Thus the extra entry $f$ cannot remove the kernel in (4) through the one-sided coupling in (3).

## Pfaffian propagation in the unchanged body degree

The odd skew matrix $\gamma$ has carrier size $r=q-2$. Its signed maximal-Pfaffian column $p$ has actual body degree
\[
r-1=q-3,
\qquad \gamma p=0.
\]
Where this column is nonzero, its second-compound propagation gives literal kernel vectors
\[
(p\wedge a)b
\in\Lambda^2\mathbb C^{q-2}\otimes\Lambda^{q-2}B,
\qquad a\in\mathbb C^{q-2},\ b\in B.
\tag{6}
\]
The degree is exactly $(q-3)+1=q-2$, which is the retained source degree in (4).

The uniform independence argument from column-syzygy propagation gives at least
\[
(r-1)\bigl(\dim B-(r-1)\bigr)
=(q-3)(q+3)
\tag{7}
\]
independent vectors in (6). Explicitly, choose a nonzero monomial coefficient in one component of $p$, use the other $r-1$ carrier coordinates for $a$, and choose $b$ in the $q+3$-dimensional body complement of that monomial. Projection onto the selected carrier component and body monomial makes these images independent.

The maximal-Pfaffian column is nonzero on a nonempty open of the full space of actual $r$-by-$r$ skew two-form matrices. For example, a scalar skew matrix of rank $r-1$ times a symplectic body form has a nonzero maximal Pfaffian. The lower bound (7) is a closed determinantal condition on the second-compound map. It therefore extends from that dense open to every $\gamma$, including specializations for which the displayed Pfaffian column vanishes.

Combining (4)--(7) and the exact original core elimination proves (2).

## Scope of the obstruction

For every odd $q\ge5$, the bound $q^2-9$ exceeds the current allowance $q+\lfloor\sqrt{q-4}\rfloor$. Since the second Wick block is an actual direct summand, the whole critical coefficient fails that allowance whenever one free-row pair is dependent.

This obstruction applies to individual coefficients, even when the chosen core has zero universal residual kernel. It is therefore independent of the distinction between a common kernel and kernels moving with the free row.

Two independent entries in every pair remove the forced zero blocks used in (3): both residual carrier directions can then couple to the rest. The argument above gives no rank conclusion in that case. Small corank for one fully independent free row remains the outstanding actual quadratic rank problem.
