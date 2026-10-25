# Factor-generated linear relation

Date: 2026-10-25. Author: Lacia research team.

Status: exact generation of every exterior linear relation by relations carrying a common vector factor, awaiting independent review. The resulting projected conormal presentation uses only this actual family of factor relations. No quantitative bound sufficient for the nine remaining columns is proved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The argument uses the exact [balanced quadratic-kernel presentation](20261025-balanced-quadratic-kernel.md) and the [linear exterior presentation](20261025-linear-exterior-presentation-conormal.md).

## Setup

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, put $E=\Lambda R$, and let $\gamma\in E_q$ be balanced. Write

$$
H=\operatorname{Ann}(\gamma)/(\gamma),\qquad A=H^q,\qquad B=H^{q+1},\qquad Q=E/(\gamma).
$$

Choose a volume on $R$, so that $A^*=H^{2q-2}$ and $B^*=H^{2q-3}$. For $0\ne x\in R$, define

$$
K_x=\ker(x:A\longrightarrow B).
$$

The balanced inverse is

$$
\Gamma^{-1}:E_{2q-1}\longrightarrow E_{q-1},\qquad \Gamma(v)=\gamma v.
$$

For $u\in Q^{2q-2}$, the actual quadratic generator is

$$
\kappa_x(u)=\left[x\Gamma^{-1}(xu)\right]\in A.
\tag{1}
$$

The relation space under consideration is

$$
\mathcal R_H=\ker(R\otimes A\longrightarrow B).
\tag{2}
$$

## Symmetric factor map

**Lemma.** For every nonzero $x$, restriction of (1) defines a symmetric surjection

$$
\boxed{\kappa_x:A^*\twoheadrightarrow K_x.}
\tag{3}
$$

Symmetry means $\langle u,\kappa_x(v)\rangle=\langle v,\kappa_x(u)\rangle$ for $u,v\in A^*$.

First, every class in $K_x$ has a unique cycle representative divisible by $x$. Indeed, if $c$ is an arbitrary cycle lift and $xc=\gamma y$, then $\gamma xy=0$. Balanced injectivity in degree two gives $xy=0$, hence $y=\lambda x$. Replacing $c$ by $c+\lambda\gamma$ gives $xc=0$. Uniqueness follows from $x\gamma\ne0$.

Write the factor representative as $c=xv$. Its cycle condition gives $x\gamma v=0$, hence $\gamma v=xu$ for some $u\in E_{2q-2}$. Thus (1) maps the full space $Q^{2q-2}$ onto $K_x$.

This remains surjective after restricting to $A^*$. Adding $xw$, with $w\in E_{2q-3}$, to $u$ does not change $xu$. Since $\gamma x\ne0$, the functional

$$
w\longmapsto\operatorname{top}(\gamma xw)
$$

is nonzero. Such an addition therefore makes $\gamma u=0$ without changing (1).

For symmetry, put $v_u=\Gamma^{-1}(xu)$ and $v_v=\Gamma^{-1}(xv)$. Both have even degree $q-1$, so

$$
\begin{aligned}
\langle u,\kappa_x(v)\rangle
&=\operatorname{top}(xu\,v_v)\\
&=\operatorname{top}(\gamma v_uv_v)\\
&=\operatorname{top}(\gamma v_vv_u)
=\langle v,\kappa_x(u)\rangle.
\end{aligned}
\tag{4}
$$

Consequently

$$
K_x^\perp=\ker(\kappa_x:A^*\to A).
\tag{5}
$$

## Generation theorem

**Theorem.** Every linear relation of the actual principal cohomology is a sum of factor relations:

$$
\boxed{
\mathcal R_H
=\operatorname{span}_{0\ne x\in R}\{x\otimes c:c\in K_x\}.
}
\tag{6}
$$

In particular, the exterior module $H$ admits the presentation

$$
H\cong
\frac{E\otimes A}
{E\cdot\{x\otimes c:0\ne x\in R,\ c\in K_x\}},
\tag{7}
$$

where the generators are in degree $q$ and the displayed relations are in degree $q+1$.

Let $T$ denote the span on the right of (6). The inclusion $T\subseteq\mathcal R_H$ is immediate. To prove the reverse inclusion, take an element of its annihilator,

$$
g\in(R\otimes A)^*=R^*\otimes A^*.
$$

Regard $g$ as a linear polynomial family $x\mapsto g(x)\in A^*$. The condition $g\in T^\perp$ is precisely $g(x)\in K_x^\perp$ for every $x$. By (5), it is equivalent to the polynomial identity

$$
\kappa_x(g(x))=0.
\tag{8}
$$

The exact quadratic presentation, in polynomial degree three, says that the kernel in (8) is

$$
\delta Q^{2q-3}\subset R^*\otimes Q^{2q-2},\qquad
(\delta w)(x)=xw.
$$

Therefore $g(x)=xw$ in $Q^{2q-2}$ for a constant $w\in Q^{2q-3}$. Since the coefficients of $g$ belong to the cycle hyperplane $A^*$, one has

$$
\gamma xw=0\qquad\text{for every }x\in R.
\tag{9}
$$

Here $\gamma w$ has degree $n-1$. A form of that degree annihilated by all vectors is zero, so (9) gives $\gamma w=0$. Thus $w\in H^{2q-3}=B^*$.

It follows that $T^\perp$ is exactly the image of the transpose of $R\otimes A\to B$, up to the harmless fixed sign from commuting $x$ with $w$. This is $\mathcal R_H^\perp$, proving (6). Equation (7) then follows from the already established linear presentation of $H$.

The conclusion concerns the whole relation space, not merely the span of the subspaces $K_x$ inside $A$.

## Projected conormal relation

Put $t=q-3$, $U=E_t$, and fix $D\in U$ whose column $D:B\to A^*$ is surjective. For $0\ne b\in\ker D$, let

$$
J=\ker(U\xrightarrow{b}A^*),\qquad
C=\ker(A\xrightarrow{b}E_{2q+1}),\qquad
\operatorname{codim}J=\operatorname{codim}C=r.
$$

The projected target before imposing the linear relations is

$$
\mathcal S_{D,b}
=\frac{U\otimes A}{\mathbb CD\otimes A+J\otimes C}.
$$

The presentation from the preceding note now becomes the explicit factor presentation

$$
\boxed{
Z_{D,b}\cong
\frac{\mathcal S_{D,b}}
{\operatorname{span}\{(xF)\otimes c:
0\ne x\in R,\ F\in E_{t-1},\ c\in K_x\}}.
}
\tag{10}
$$

Let

$$
L_x=\operatorname{im}(xE_{t-1}\longrightarrow U/J).
$$

The relation image in the canonical subspace $(U/J)\otimes C\subset\mathcal S_{D,b}$ therefore contains

$$
\boxed{L_x\otimes(K_x\cap C)}
\tag{11}
$$

for every nonzero $x$. The remaining relation components use the projection of $K_x$ to $A/C$. All these subspaces arise from the same actual coefficient $\gamma$ and the same class $b$.

There is a limitation relevant to the generic mixed-curvature theorem. If $xF\in J$ and $c\in K_x\cap C$, choose the actual representative of $c$ divisible by $x$. The primitive equation

$$
(xF)b=\gamma P_b(xF)
$$

implies $xP_b(xF)=0$ by balanced injectivity in degree $q-1$. Hence $P_b(xF)c=0$ already. The mixed-curvature identity on this single factor relation is automatic. Its new content must lie in combinations whose projections belong to the restricted tensor space, rather than in one such elementary zero product.

Equation (10) supplies an actual factor description of every projected relation. It does not yet estimate the dimension of the span after quotienting by the paired subspaces $J$ and $C$. In particular, neither (6) nor (11) proves $\dim Z_{D,b}\le9r$.
