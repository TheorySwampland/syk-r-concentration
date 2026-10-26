# High odd Wick block as a Pfaffian Jacobian pullback

Date: 2026-10-27. Author: Lacia research team.

Status: an exact identity for an entire actual block, awaiting independent review. The block $M_{q-2}$ is the pullback of $M_1$ along the Jacobian of the same maximal-Pfaffian vector. The identity identifies its radical exactly as a restricted pairing radical. It does not prove a small radical for either block.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The established [highest even block construction](20261027-critical-wick-top-even-block.md) is used only as context, without further review.

## Common coefficient and map

Let $q=2m+1\ge5$, let $\dim A=q$ and $\dim B=2q$, and retain the actual skew matrix

$$
\beta=(\beta_{ij}),\qquad \beta_{ij}\in\Lambda^2B,
$$

from the [critical Wick family](20261027-critical-wick-parity-target.md). All its entries belong to the commutative even part of $\Lambda B$. Define its signed maximal-Pfaffian vector by

$$
P_i(\beta)=(-1)^{i-1}\operatorname{Pf}(\beta_{\widehat i,\widehat i}),
\qquad P=(P_1,\ldots,P_q)^{\mathsf T}.
\tag{1}
$$

Each $P_i$ has body degree $q-1$, and the polynomial identity $\beta P=0$ holds after this actual specialization.

Fix the oriented volume $a_1\cdots a_q$. Identify the high odd source with the space of variations of $\beta$:

$$
U=\Lambda^{q-2}A\otimes\Lambda^2B
\cong\Lambda^2A^*\otimes\Lambda^2B.
$$

Explicitly, the variation $\delta=(\delta_{ij})$ corresponds to

$$
u_\delta=\sum_{i<j}
\delta_{ij}\,\iota_{a_j^*}\iota_{a_i^*}(a_1\cdots a_q).
\tag{2}
$$

The Jacobian of (1) is the actual linear map

$$
J_\beta:U\longrightarrow F:=A\otimes\Lambda^{q-1}B,
\qquad
J_\beta(\delta)=\left.\frac{d}{dt}\right|_{t=0}P(\beta+t\delta).
\tag{3}
$$

The $i$th component is the usual Pfaffian differential: it sums the products of $\delta_{ab}$ with the signed Pfaffians obtained by deleting $i,a,b$. It uses the same $\beta$ in every component. The entries of $J_\beta$ have degree $m-1$ in the two-form parameters.

For $u,v\in F$, the first Wick block is

$$
M_1(\beta)(u,v)=\operatorname{top}_B(u^{\mathsf T}\beta v).
\tag{4}
$$

The vectors $u,v$ have even body degree $q-1$, so (4) is alternating by skew symmetry of $\beta$.

## Exact pullback identity

**Theorem.** With the block signs in the Wick decomposition and the identification (2),

$$
\boxed{\qquad
M_{q-2}(\beta)(u_\delta,u_\varepsilon)
=(-1)^{m-1}
M_1(\beta)(J_\beta\delta,J_\beta\varepsilon).
\qquad}
\tag{5}
$$

In particular, the identity is a congruent pullback of alternating forms, not an identification with an unrestricted matrix of the same size.

**Proof.** First work with a formal odd skew matrix $b$ over a polynomial ring of characteristic zero. Write $p_i=(-1)^{i-1}\operatorname{Pf}(b_{\widehat i,\widehat i})$. Under oriented complementation, the following polynomial identity holds:

$$
\operatorname{Comp}_{q-2}(b)(\delta,\varepsilon)
=(dp_b\delta)^{\mathsf T}b(dp_b\varepsilon),
\tag{6}
$$

where the left side is the determinant compound paired on the oriented complementary $(q-2)$-subsets. We verify it on the dense rank-$(q-1)$ locus, which suffices because both sides are polynomial in $b,\delta,\varepsilon$.

After a congruence and its corresponding oriented basis change, write

$$
b=\begin{pmatrix}H&0\\0&0\end{pmatrix},
\qquad H\text{ invertible and skew of size }2m,
\qquad h=\operatorname{Pf}(H).
$$

Then $p=h a_q$. If $c=(\delta_{1q},\ldots,\delta_{q-1,q})^{\mathsf T}$, differentiation of $bp=0$ gives

$$
(dp_b\delta)_{\{1,\ldots,q-1\}}=-hH^{-1}c.
$$

Its remaining component is irrelevant to the right side of (6). For the corresponding vector $d$ from $\varepsilon$, that side is

$$
-\det(H)c^{\mathsf T}H^{-1}d.
\tag{7}
$$

On the left, a compound entry is zero unless both omitted pairs contain $q$, because otherwise one selected row or column is the zero last row or column of $b$. The surviving entries are the signed complementary cofactors of $H$. With the contraction orientation in (2), they give exactly (7). This proves (6). Both expressions transform with the same determinant-square factor under a basis change, so the calculation applies throughout the rank-$(q-1)$ locus.

Substitute the commuting actual two-forms $\beta_{ij}$ and variation two-forms $\delta_{ij},\varepsilon_{ij}$ into (6), and apply $\operatorname{top}_B$. This is legitimate as a polynomial identity in a commutative algebra; no inverse of an exterior element is used in the specialization.

Finally, the exact Wick sign on its $s$th block at source degree $q$ is

$$
(-1)^{(q-s)s+s(s-1)/2}.
$$

It is $+1$ for $s=1$ and $(-1)^{m-1}$ for $s=q-2=2m-1$. This proves (5). $\square$

## Exact radical and canonical line

Put

$$
L_\beta=\operatorname{im}J_\beta\subset F,
\qquad
L_\beta^{\perp_1}
=\{v\in F:M_1(\beta)(v,L_\beta)=0\}.
$$

Equation (5) gives the exact radical description

$$
\boxed{\qquad
\operatorname{rad}M_{q-2}(\beta)
=J_\beta^{-1}(L_\beta\cap L_\beta^{\perp_1}).
\qquad}
\tag{8}
$$

Equivalently, there is a short exact sequence of ordinary vector spaces

$$
0\longrightarrow\ker J_\beta
\longrightarrow\operatorname{rad}M_{q-2}(\beta)
\xrightarrow{J_\beta}
L_\beta\cap L_\beta^{\perp_1}
\longrightarrow0,
\tag{9}
$$

and therefore

$$
\operatorname{corank}M_{q-2}(\beta)
=\dim\ker J_\beta+
\dim(L_\beta\cap L_\beta^{\perp_1}).
\tag{10}
$$

Two actual polynomial identities further locate the canonical radical:

$$
J_\beta(\beta)=mP,
\qquad
\beta J_\beta(\delta)=-\delta P.
\tag{11}
$$

The first is Euler's identity, and the second differentiates $\beta P=0$. Since $P\in\operatorname{rad}M_1(\beta)$, equations (8) and (11) show

$$
\boxed{\qquad
\beta\in\operatorname{rad}M_{q-2}(\beta).
\qquad}
\tag{12}
$$

Under (2), this is exactly the canonical layer $C_1=D\operatorname{vol}_A$. It is nonzero whenever $\beta\ne0$. If $P=0$ at a specialization, (11) puts this vector in $\ker J_\beta$, so the conclusion still holds. On the nonempty open where $P\ne0$, its image is the nonzero canonical line $\mathbb CP\subset L_\beta$.

More generally, (8) contains $J_\beta^{-1}(\operatorname{rad}M_1)$, but equality with that smaller inverse image is not asserted. A vector can pair to zero with $L_\beta$ while pairing nontrivially with the rest of $F$.

## Remaining block requirement

The high odd block therefore asks for two separate controls: the kernel of the actual Pfaffian Jacobian and the restriction of the actual first-block pairing to its image. Even a minimal radical for $M_1$ would not imply a minimal radical for $M_{q-2}$ without the second control. Likewise, injectivity of $J_\beta$ alone says nothing about that restricted alternating radical.

This identity neither changes the [parity floor](20261027-critical-wick-parity-target.md) nor removes the [paired-body obstruction](20261027-critical-paired-body-parity.md). It provides a common-coefficient formulation for a whole remaining odd block. No critical small-corank witness or new RC case follows here.
