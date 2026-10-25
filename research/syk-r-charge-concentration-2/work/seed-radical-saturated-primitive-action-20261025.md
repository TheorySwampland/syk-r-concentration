# Saturated primitive action at the even seed

Date: 2026-10-25. Author: Lacia. Status: direct analytical consequence of full coefficient variation, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank computation is used.

The [first primitive identity](seed-radical-primitive-annihilation-20261025.md) and the [second-order note](seed-radical-second-order-closure-20261025.md) imply more than closure for products of two division primitives. Multiplying a division primitive by any degree-$q$ annihilator of the same raw radical vector gives an exact boundary-saturation statement. It supplies a canonical partial recursion for an actual coefficient pencil and a larger, intrinsically defined isotropic derivative image. No unconditional common-radical bound or new RC range follows here.

## Setup

Let $q\ge3$ be odd, $\dim V=N=3q+1$, and $E=\Lambda V$. Work on the full coefficient open of the first primitive note. Thus

\[
\ker(\beta:E_q\longrightarrow E_{2q})=\mathbb C\beta,
\qquad
\mathcal R_\beta
=\{a\in\operatorname{Ann}(\beta)^{q+1}:
a\operatorname{Ann}(\beta)^{q+1}=0\}
\]

forms a vector bundle. Put

\[
B=H_\beta^{q+1},\qquad
R=\mathcal R_\beta/(\beta V),\qquad
\overline B=B/R,\qquad n=\dim\overline B.
\]

For $A\in E_{q-1}$, let $M_A$ denote actual multiplication $B\to H_\beta^{2q}\cong B^*$. It is a symmetric form, with common radical exactly $R$, so it induces a symmetric form on $\overline B$.

Fix $a\in\mathcal R_\beta$, and retain the actual spaces

\[
K_a=\operatorname{Ann}(a)^q,
\qquad
W_a=\{P\in E_q:\beta P\in aE_{q-1}\}\subseteq K_a.
\tag{1}
\]

For every $A\in E_{q-1}$ choose $P_A$ with $\beta P_A=Aa$. The choices are unique modulo $\mathbb C\beta$, and

\[
W_a=\mathbb C\beta+\operatorname{span}\{P_A:A\in E_{q-1}\}.
\]

The first primitive theorem gives $aP_A=0$ for every actual choice. Products of subspaces below mean their linear span in the exterior algebra.

## Saturation

**Theorem.** There is an exact equality

\[
\boxed{\qquad
(W_aK_a)\cap\beta E_q=\beta K_a.
\qquad}
\tag{2}
\]

In particular, whenever $P\in W_a$, $Q\in K_a$, and $PQ=\beta U$ with $U\in E_q$, every such $U$ satisfies $aU=0$.

**Proof.** Extend $a$ to a local regular section of $\mathcal R$, and extend $P$ to a local section of $W_a$. This is possible by taking a fixed linear combination of the $P_A$ and $\beta$. For any actual coefficient direction $\eta\in E_q$, differentiation of $aP=0$ gives

\[
a_\eta P=-aP_\eta.
\]

Consequently, for every $Q\in K_a$,

\[
a_\eta P Q=0.
\tag{3}
\]

If $PQ=\beta U$, differentiation of $\beta a=0$ gives $\beta a_\eta=-\eta a$, and (3) implies

\[
0=a_\eta\beta U=-\eta aU
\qquad(\eta\in E_q).
\]

Since $aU$ has degree $N-q$, top-wedge duality forces $aU=0$. The argument also applies to a linear combination of products $PQ$, proving that the left side of (2) is contained in the right side. The reverse inclusion follows from $\beta\in W_a$. $\square$

All of $W_aK_a$ consists of actual $\beta$-cycles: for $P=P_A$ and $Q\in K_a$,

\[
\beta P_AQ=AaQ=0,
\]

and the assertion is immediate for $P=\beta$. Thus (2) gives an exact injection

\[
\boxed{\qquad
W_aK_a/(\beta K_a)\hookrightarrow H_\beta^{2q}.
\qquad}
\tag{4}
\]

This statement retains the full incoming boundary space $\beta E_q$. It is stronger than declaring a quotient modulo the smaller, chosen space $\beta K_a$.

## Full derivative image

Let $D_a:E_q\to E_{q+1}$ be the derivative at $\beta$ of any local raw-radical section through $a$. For $Q\in K_a$,

\[
\beta D_a(Q)=-Qa=0.
\]

Hence there is a canonical map of the raw pair $(\beta,a)$,

\[
\boxed{\qquad
G_a:K_a/\mathbb C\beta\longrightarrow\overline B,
\qquad [Q]\longmapsto[D_a(Q)]\pmod R.
\qquad}
\tag{5}
\]

Changing the local section changes its derivative at the point by an element of $\mathcal R_\beta$, so (5) is independent of that choice. The scaling direction $\beta$ maps into $\mathcal R_\beta$, because the raw-radical subspace is unchanged under nonzero rescaling of the coefficient. This proves the factorization by $\mathbb C\beta$. As in the second-order note, no invariance under changing the raw representative $a$ by $\beta v$ is asserted.

Differentiating $\beta P_A=Aa$ in direction $Q\in K_a$ gives the exact cohomological identity

\[
\boxed{\qquad [QP_A]=M_A G_a([Q]).\qquad}
\tag{6}
\]

Thus the earlier map $C_a(A)=D_a(P_A)\bmod\mathcal R_\beta$ is the restriction of the larger map $G_a$ to the actual primitive subspace.

Put

\[
S_a=\operatorname{im}G_a,\qquad
T_a=\operatorname{span}_{A\in E_{q-1}}M_A(S_a)
\subseteq\overline B^*.
\tag{7}
\]

The image in (4) is exactly $T_a$. To see that it annihilates $R$, take $b\in\mathcal R_\beta$. Mixed primitive annihilation gives $bP_A=-aP_{b,A}$, and hence $bP_AQ=0$ for $Q\in K_a$. Equation (6) then identifies the two spans.

Moreover,

\[
\boxed{\qquad M_A(S_a,S_a)=0
\quad\text{for every }A\in E_{q-1}.\qquad}
\tag{8}
\]

Indeed, apply (3) with $\eta=Q'\in K_a$. It gives $D_a(Q')P_AQ=0$. Using (6) and pairing with the cycle $D_a(Q')$ proves (8). This argument uses actual coefficient derivatives; $G_a$ is not an arbitrarily selected isotropic subspace of a symmetric pencil.

The kernel also has an exact division interpretation:

\[
\boxed{\quad
\ker G_a
=\{[Q]\in K_a/\mathbb C\beta:
QW_a\subseteq\beta K_a\}.
\quad}
\tag{9}
\]

By (6), vanishing of $G_a([Q])$ is equivalent to vanishing of every $[QP_A]$, because the induced family $M_A$ has zero common radical on $\overline B$. Saturation (2) replaces membership in $\beta E_q$ by membership in $\beta K_a$, proving (9).

For $s=\dim S_a$ and $t=\dim T_a$, equations (7)–(8) give

\[
s+t\le n,
\qquad
\dim(W_aK_a)=\binom Nq-r_q(a)-1+t.
\tag{10}
\]

Every residual primary form has corank at least $\max\{0,s-t\}$, since its map on $S_a$ has image in $T_a$. If $S_a\ne0$, then $T_a\ne0$ by joint faithfulness. These are exact constraints, but no lower bound for $s$ or $t$ sufficient to bound $R$ is established here.

## Zero-image branch

The alternative $G_a=0$ has a further literal consequence:

\[
\boxed{\qquad
W_aK_a=\beta K_a,
\qquad W_a^2K_a=0.
\qquad}
\tag{10a}
\]

The first equality follows from (6), (2), the definition of $G_a$, and $\beta\in W_a$. For the second,

\[
W_a^2K_a\subseteq W_a\beta K_a
=\beta W_aK_a\subseteq\beta^2K_a=0,
\]

where signs do not affect the subspace identity. The triple products have degree $3q=N-1$, so their vanishing is not automatic from exterior degree.

There is also an exact persistence statement. For every $\xi\in W_a$ such that $\gamma=\beta+\xi$ still satisfies degree-$q$ exactness,

\[
\gamma K_a=\beta K_a,
\qquad a\in\mathcal R_\gamma.
\tag{10b}
\]

Indeed, (10a) gives the inclusion $\gamma K_a\subseteq\beta K_a$. Both maps have one-dimensional kernel on $K_a$, namely $\mathbb C\gamma$ and $\mathbb C\beta$, because $\gamma,\beta\in K_a$ and the respective ambient degree-$q$ kernels are these lines. Their image dimensions are equal, proving the first equality. Since $aE_{q-1}\subseteq\beta K_a$, the equality supplies every actual primitive required for the raw radical at $\gamma$; also $a\gamma=0$. Thus (10b) follows by the same top-wedge characterization used in the first primitive note. Degree-$q$ exactness holds on a nonempty open of this affine subspace, since it holds at $\xi=0$.

Consequently the zero-image branch cannot be treated as absence of structure: it forces a literal triple-annihilation relation and a coefficient subspace along which the same raw radical vector persists. This does not show that the branch is impossible.

## Actual recursive division

Fix $P=P_A\in W_a$ independent of $\beta$, and consider the actual coefficient pencil

\[
\beta_z=\beta+zP.
\]

The two literal identities

\[
\beta_z a=0,
\qquad
\beta_zP=Aa
\tag{11}
\]

hold for every $z$, because $aP=P^2=0$. To continue a second equation $\beta P_B=Ba$ with $a$ fixed, one seeks

\[
Q(z)=\sum_{j\ge0}z^jQ_j,\qquad Q_0=P_B,
\qquad
\beta Q_{j+1}=-P Q_j.
\tag{12}
\]

If $Q_j\in K_a$, then $P Q_j$ is a $\beta$-cycle. Its actual obstruction is

\[
\chi_P(Q_j)=[P Q_j]\in H_\beta^{2q}.
\tag{13}
\]

When this obstruction vanishes, (2) guarantees that every next primitive $Q_{j+1}$ belongs to $K_a$. Therefore (12) is a genuine recursive division chain inside one fixed annihilator space; no new annihilator assumption is needed at later steps.

There is also a canonical formulation of the ambiguity. The map $\chi_P$ factors through

\[
F_a=K_a/\langle\beta,P\rangle,
\]

because $P\beta$ is a boundary and $P^2=0$. On its kernel, division in (12) defines a partial linear endomorphism

\[
\mathsf T_P:\ker(\chi_P:F_a\to H_\beta^{2q})\longrightarrow F_a,
\qquad [Q]\longmapsto[U],\quad\beta U=-PQ.
\tag{14}
\]

Changing $U$ changes it only by a multiple of $\beta$. Changing $Q$ by a multiple of $P$ has no effect, and changing it by $c\beta$ changes $U$ by $cP$. Thus (14) is well-defined. Its successive obstruction tests describe whether a fixed initial class can continue through (12).

All $Q_j$ have exterior degree $q$, and all obstructions (13) have degree $2q$. Exterior degree alone therefore supplies no termination bound. The first obstruction for $Q_0=P_B$ is precisely $[P_AP_B]=M_BC_a(A)$ from the second-order note. Saturation proves that successful division never leaves $K_a$; it does not prove that the successive obstruction classes vanish, nor that one must be nonzero for every nonboundary raw radical vector. Controlling this actual partial endomorphism or the ranks in (10) is the remaining step.
