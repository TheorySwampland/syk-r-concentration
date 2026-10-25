# Primitive annihilation at the accepted even seed

Date: 2026-10-25. Author: Lacia research team. Status: direct theoretical deduction from the accepted degree-$q$ exactness and full coefficient variation; awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used. This note gives an additional necessary condition on a common multiplier radical. It does not prove that the radical vanishes or construct a jointly injective multiplier pair.

## Setup

Let $q\ge3$ be odd, let $V$ have dimension $N=3q+1$, and put

\[
E=\Lambda V,\qquad p=q+1,\qquad
K_\beta^p=\ker(\beta:E_p\to E_{2q+1}).
\]

The accepted generic lower gap supplies a nonempty full-coefficient open on which

\[
\ker(\beta:E_q\to E_{2q})=\mathbb C\beta.
\tag{1}
\]

Shrink this open so that $K_\beta^p$ and the following raw product radical both form vector bundles:

\[
\mathcal R_\beta
=\{a\in K_\beta^p:aK_\beta^p=0
\text{ literally in }E_{2q+2}\}.
\tag{2}
\]

Such a nonempty shrink exists by taking the generic ranks of the relevant multiplication maps. The incoming space $\beta V$ lies in $\mathcal R_\beta$. Its quotient

\[
R_\beta=\mathcal R_\beta/(\beta V)
\tag{3}
\]

is the common radical of the actual degree-$(q-1)$ actions on $H_\beta^{q+1}$:

\[
R_\beta
=\bigcap_{\gamma\in E_{q-1}}
\ker\bigl[\gamma:H_\beta^{q+1}\to H_\beta^{2q}\bigr].
\tag{4}
\]

Indeed, top-wedge duality identifies $H_\beta^{2q}$ with $(H_\beta^{q+1})^*$, and the corresponding pairing is $\operatorname{top}(\gamma ab)$. Varying $\gamma\in E_{q-1}$ detects every coefficient of $ab\in E_{2q+2}$. This proves (2)–(4), with the same actual boundary space on the target.

Equivalently, for every $a\in\mathcal R_\beta$ and $\gamma\in E_{q-1}$ there is a primitive

\[
P_a(\gamma)\in E_q,
\qquad \beta P_a(\gamma)=a\gamma.
\tag{5}
\]

The primitive is unique modulo $\mathbb C\beta$ by (1). It can be chosen linearly in $\gamma$. On a coefficient neighborhood admitting a nonvanishing maximal minor, it can also be chosen regularly in $\beta$ and in a local radical section $a$.

## Theorem

**Theorem.** On the full-coefficient open just specified, every $a\in\mathcal R_\beta$ and every actual primitive in (5) satisfy

\[
\boxed{\qquad aP_a(\gamma)=0
\quad\text{literally in }E_{2q+1}
\quad\text{for every }\gamma\in E_{q-1}.\qquad}
\tag{6}
\]

Consequently,

\[
\boxed{\qquad
aE_{q-1}\subseteq
\beta\operatorname{Ann}(a)^q.
\qquad}
\tag{7}
\]

Thus full coefficient variation forces division primitives to remain inside the actual annihilator of the same radical vector. Ordinary radicality gives (5); the additional content is (6).

**Proof.** Fix a point $\beta$ of the open and $a\in\mathcal R_\beta$. Extend $a$ locally to a regular section $a(\beta)$ of the raw radical bundle. Since $a$ itself lies in $K_\beta^p$, the radical condition implies

\[
a^2=0.
\tag{8}
\]

The degree $p=q+1$ is even. Differentiating (8) in an arbitrary coefficient direction $\eta\in E_q$ therefore gives

\[
a\,\partial_\eta a=0.
\tag{9}
\]

For a fixed $\gamma\in E_{q-1}$, choose a local regular primitive in (5). Differentiation gives

\[
\eta P_a(\gamma)+\beta\,\partial_\eta P_a(\gamma)
=(\partial_\eta a)\gamma.
\tag{10}
\]

Multiply by $a$. The term containing $\beta$ vanishes because $\beta a=0$, and the right side vanishes by (9). Hence

\[
\eta\,aP_a(\gamma)=0
\qquad\text{for every }\eta\in E_q.
\tag{11}
\]

The product $aP_a(\gamma)$ has degree $2q+1=N-q$. The perfect pairing $E_q\otimes E_{N-q}\to\det V$ makes (11) equivalent to (6). Changing the primitive by a multiple of $\beta$ does not affect (6), because $a\beta=0$. Equation (7) follows from (5)–(6). $\square$

The argument needs a radical section over a full-dimensional coefficient open: an arbitrary radical vector at a special coefficient need not satisfy (6). It does not differentiate in a fictitious independent matrix space. The directions $\eta$ are exactly the actual degree-$q$ coefficient directions.

The identity is compatible with every incoming change of representative. If $v\in V$ and $a'=a+\beta v$, then $P_{a'}(\gamma)=P_a(\gamma)+v\gamma$ is a primitive for $a'\gamma$. Since $q$ is odd, $\gamma$ is even, and $v^2=0$,

\[
\begin{aligned}
a'P_{a'}(\gamma)
&=aP_a(\gamma)+av\gamma+\beta vP_a(\gamma)
  +\beta v^2\gamma\\
&=aP_a(\gamma)+av\gamma-v\beta P_a(\gamma)\\
&=aP_a(\gamma).
\end{aligned}
\tag{6a}
\]

Thus the annihilator-valued division and the rank consequence below hold for every representative in the full coset $a+\beta V$.

## Rank consequence

For a homogeneous $a\in E_p$, write

\[
r_j(a)=\operatorname{rank}(a:E_j\to E_{p+j}),
\qquad M=\binom Nq.
\]

For every $a\in\mathcal R_\beta$ on the above open,

\[
\boxed{\qquad r_{q-1}(a)+r_q(a)\le M-1.\qquad}
\tag{12}
\]

Indeed, $\operatorname{Ann}(a)^q$ has dimension $M-r_q(a)$. The kernel of multiplication by $\beta$ on this space is exactly $\mathbb C\beta$: equation (1) gives the ambient kernel, and $a\beta=0$ puts that line in the source. Its image therefore has dimension $M-r_q(a)-1$. By (7), it contains $aE_{q-1}$, proving (12).

More concretely, the primitives and the coefficient span a space

\[
W_a=\mathbb C\beta+\operatorname{im}P_a
\subseteq\operatorname{Ann}(a)^q
\]

with

\[
\dim W_a=1+r_{q-1}(a),
\qquad \beta W_a=aE_{q-1}.
\tag{13}
\]

The image and dimension are independent of the linear splitting used for the primitives. Thus (13) is an actual compatible family of odd forms, rather than a dimension-only substitute for them.

In fact,

\[
W_a=\{P\in E_q:\beta P\in aE_{q-1}\},
\qquad
0\longrightarrow\mathbb C\beta\longrightarrow W_a
\xrightarrow{\ \beta\ }aE_{q-1}\longrightarrow0.
\tag{13a}
\]

Every element of this entire preimage annihilates $a$. This is an exact reconstruction with the actual multiplication by $\beta$; the coefficient line in the kernel cannot be discarded before counting dimensions.

The square multiplication map in $r_q(a)$ is alternating under top-wedge duality, since its two inputs have odd degree $q$. Its rank is therefore even. No claim that this parity restriction alone makes (12) impossible is made.

The earlier [generic cycle rigidity estimate](generic-cycle-rigidity.md#tangent-rank-restriction) does not directly cover this seed: its automatic literal-product range requires $2p+q\le N$, whereas here $2p+q=N+1$. The raw radical hypothesis supplies precisely the missing literal vanishing in this adjacent degree, and the proof above yields annihilator-valued primitives as well as the rank estimate.

## Mixed identity

For $a,b\in\mathcal R_\beta$, choose primitives linearly in the raw radical vector. Applying (6) to $a+b$ and subtracting the diagonal identities gives

\[
\boxed{\qquad
aP_b(\gamma)+bP_a(\gamma)=0
\quad\text{for every }\gamma\in E_{q-1}.
\qquad}
\tag{14}
\]

Each term is independent of changing its primitive by a multiple of $\beta$. Individual mixed products need not descend under changing $a$ or $b$ by incoming boundaries, so (14) is stated on the raw radical (2), not as an asserted bilinear form on the cohomological quotient (3).

## Remaining condition

The [shifted symplectic theorem](shifted-symplectic-transfer-20261025.md) supplies injectivity one power below the middle map. The remaining common radical is compatible with the lower-center strings identified there. The accepted generator statement leaves the degree-$(q+2)$ layer, dual to the lower socle in degree $2q-1$; the [all-line socle calculation](all-line-socle-gap.md) does not eliminate that layer.

Equations (6)–(14) further restrict this actual radical but do not prove $R_\beta=0$. In particular, the full multiplier ideal is linearly presented, yet relations among the division primitives can still give nonboundary degree-$(q+1)$ cycles. Annihilator-valued primitives do not by themselves show those cycles are incoming boundaries. No jointly injective primary pair, small enough common-primary-kernel bound, or new RC coverage follows from this note alone.
