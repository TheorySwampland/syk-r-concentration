# Seed annihilator rigidity through a growing excess

Date: 2026-10-25. Author: Lacia research team. Status: complete analytical deduction from the cited shadow and division statements, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

The actual factor theorem extends from annihilator excess at most two to every excess at most $q-2$. The argument works on the full primitive open and does not require the derivative map $G_a$ to vanish. A division theorem over projective space replaces the earlier argument on a Grassmannian hyperplane; arbitrary higher-codimension Grassmannian sections need not be integral or have the expected codimension.

## Statement

Let $q\ge7$ be odd, $N=3q+1$, and set

\[
S=\binom{3q}{q-1},
\qquad
B_q=\binom{(5q-1)/2}{2q+1}.
\]

Assume the explicit uniform threshold

\[
\boxed{\qquad
2q^2+q-2
\le10^{-9}\min\left\{
\frac{S}{192q},\frac{2B_q}{q-1}
\right\}.
\qquad}
\tag{1}
\]

This holds for all sufficiently large odd $q$, since $S\ge3^{q-1}$ and $B_q\ge5^{(q-3)/2}$. No particular finite value of $q$ is evaluated.

Let $\beta$ belong to the established full-coefficient primitive open, and let $\mathcal R_\beta\subset\Lambda^{q+1}V$ denote the raw representative space of the common multiplier radical, containing the incoming boundary space $\beta V$. Write $R_\beta=\mathcal R_\beta/\beta V$.

**Theorem.** Every nonzero $a\in\mathcal R_\beta$ satisfying

\[
\dim\operatorname{Ann}(a)^q\le S+q-2
\tag{2}
\]

has an actual linear factor. Consequently

\[
\boxed{\qquad
R_\beta\ne0
\quad\Longrightarrow\quad
\dim\operatorname{Ann}(a)^q\ge S+q-1
\quad\text{for every }0\ne a\in\mathcal R_\beta.
\qquad}
\tag{3}
\]

In particular, one vector satisfying (2), including one incoming boundary, forces the common radical to vanish. The result concerns the complete family of actual multipliers; it does not assert that two members of this family already have zero joint kernel.

## An actual graph from the Hilbert shadow

Put

\[
K=\operatorname{Ann}(a)^q,
\qquad
r_j=\operatorname{rank}\bigl(a:\Lambda^jV\longrightarrow\Lambda^{q+1+j}V\bigr).
\]

The [minimal-annihilator theorem](seed-radical-minimal-annihilator-20261025.md), which uses the primitive inequality $r_{q-1}+r_q\le\binom Nq-1$ and the exact exterior Hilbert shadow, gives

\[
\dim K=S+b,
\qquad
1\le b\le q-2,
\qquad
r_{q-1}=S+t,
\qquad 0\le t\le b-1.
\tag{4}
\]

Therefore

\[
U=\operatorname{Ann}(a)^{q-1}
\quad\text{satisfies}\quad
\dim U=\binom{3q}{q-2}-t,
\qquad
\dim VU\le S+b.
\tag{5}
\]

The [growing-shadow chart theorem](seed-growing-shadow-chart-20261025.md) applies under (1). It supplies a splitting $V=\mathbb Cx\oplus H$, with $\dim H=3q$, and an actual subspace $A_0\subset\Lambda^{q-2}H$ of codimension $t$, such that

\[
U=\{xA+f(A):A\in A_0\},
\qquad
f:A_0\longrightarrow\Lambda^{q-1}H
\quad\text{linear}.
\tag{6}
\]

Its proof uses the primary [Keevash–Long shadow-stability theorem](https://people.maths.ox.ac.uk/keevash/papers/vip-journal.pdf), with a parameter depending on $q$, followed by a monomial chart argument. The subspace $A_0$ in (6) is arbitrary and need not be a coordinate section. The monomial argument supplies the chart, not an actual common factor.

## Small curvature gives generic divisibility

Write $\ell=q-2$. Since $t\le q-3<q-1$, one has

\[
H A_0=\Lambda^{q-1}H.
\tag{7}
\]

Indeed, otherwise a nonzero dual $(q-1)$-form would have all its first contractions in the $t$-dimensional annihilator of $A_0$. The first-contraction space of a nonzero degree-$(q-1)$ form has dimension at least $q-1$, as follows by selecting one nonzero coordinate coefficient and contracting with each of its $q-1$ basis vectors. This contradicts $t<q-1$.

It follows that projection of $VU$ onto $x\Lambda^{q-1}H$ is surjective. Thus its pure-$H$ part

\[
\Xi=VU\cap\Lambda^qH
\quad\text{has dimension}\quad
e=\dim(VU)-S\le b\le q-2.
\tag{8}
\]

For general $v\in H$,

\[
\Xi\cap v\Lambda^{q-1}H=0.
\tag{9}
\]

To see this, the linear-annihilator space of any nonzero degree-$q$ form has dimension at most $q$. The incidence of $[\xi]\in\mathbb P(\Xi)$ and $[v]\in\mathbb P(H)$ satisfying $v\xi=0$ has dimension at most $e+q-2<3q-1$. Its projective image is therefore a proper closed subset of $\mathbb P(H)$. If $\Xi=0$, the conclusion is immediate.

For any such general $v$ and every $A\in A_0$ with $vA=0$, multiplication of (6) by $v$ gives

\[
vf(A)\in\Xi\cap v\Lambda^{q-1}H=0.
\tag{10}
\]

This is stronger than a statement restricted to decomposable elements: it holds for every element of $A_0$ divisible by each general vector $v$.

## Division over projective space

The [small-codimension division theorem](seed-small-codimension-division-20261025.md) applies to (10), since

\[
\operatorname{codim}(A_0)=t\le q-3=\ell-1.
\]

It gives one fixed vector $w\in H$ such that, after absorbing the exterior sign into $w$,

\[
f(A)=wA\quad(A\in A_0),
\qquad
\boxed{\quad U=(x+w)A_0.\quad}
\tag{11}
\]

For clarity, the key geometric mechanism is the following. On $\mathbb P(H)$ let $\mathcal Q$ be the quotient of the trivial bundle $H\otimes\mathcal O$ by the tautological line. The map $A_0\to\Lambda^\ell(H/\langle v\rangle)$ is surjective outside a locus of codimension at least $\ell-t+1\ge2$. This bound follows by parameterizing a nonzero element of the $t$-dimensional annihilator $A_0^\perp$ whose contraction by $v$ vanishes. Equation (10) makes $f$ descend on this open set to a bundle map

\[
\Lambda^\ell\mathcal Q\longrightarrow\Lambda^{\ell+1}\mathcal Q.
\]

Hartogs extension continues it across the omitted locus. Its global sections are precisely multiplication by a fixed vector of $H$: the Euler–Koszul resolution gives $H^0(\Lambda^p\mathcal Q)=\Lambda^pH$, and the resulting full-domain linear map preserves every vector factor, which forces exterior multiplication by one vector. The companion note proves the descent, extension, and section calculation. No geometric regularity of the section $\operatorname{Gr}(\ell,H)\cap\mathbb P(A_0)$ is assumed.

## Factor of the radical vector

Set $z=x+w$, so that $V=\mathbb Cz\oplus H$. Write

\[
a=zb_0+c,
\qquad b_0\in\Lambda^qH,
\qquad c\in\Lambda^{q+1}H.
\]

Since $aU=0$, equation (11) gives $cA_0=0$. Multiplication by $c$ on all of $\Lambda^{q-2}H$ consequently has rank at most $t$. But any nonzero degree-$(q+1)$ form on $H$ satisfies

\[
\operatorname{rank}\bigl(c:\Lambda^{q-2}H\longrightarrow\Lambda^{2q-1}H\bigr)
\ge\binom{2q-1}{q-2}>q-3\ge t.
\tag{12}
\]

The first inequality follows from a leading monomial and its complementary degree-$(q-2)$ monomials. Hence $c=0$, proving the actual factorization $a=zb_0$.

If $b=1$, the same argument as in the earlier [near-minimal theorem](seed-nearminimal-annihilator-rigidity-20261025.md) additionally gives $a\in\beta V$. Namely,

\[
\operatorname{Ann}(a)^q
=z\Lambda^{q-1}H\oplus\operatorname{Ann}_H(b_0)^q
\]

has second summand of dimension one. It contains both the odd form $b_0$ and the nonzero restriction $\beta\bmod z$, so these forms are proportional.

## Common radical and critical quotient

On the vector space $\mathcal R_\beta$, the minimum of $\dim\operatorname{Ann}(a)^q$ occurs on a nonempty open set. If any nonzero $a$ satisfies (2), the general representative does too, and hence has a linear factor. The established [affine factor-locus theorem](seed-affine-linear-factor-locus-20261025.md) says that the general raw representative has a linear factor exactly when $R_\beta=0$. This proves (3).

For a nonzero vector $z$, write $V=\mathbb Cz\oplus H$ and $\beta=\gamma+zB$. The incoming boundary $a=z\beta$ is nonzero by the degree-one gap. Direct decomposition gives

\[
\dim\operatorname{Ann}(z\beta)^q
=S+\dim\operatorname{Ann}_H(\gamma)^q
=S+1+\dim H_\gamma^q.
\tag{13}
\]

Therefore the new critical-quotient criterion is

\[
\boxed{\qquad
\exists z\ne0:\ \dim H_{\beta\bmod z}^{q}\le q-3
\quad\Longrightarrow\quad R_\beta=0.
\qquad}
\tag{14}
\]

Equivalently, a surviving nonzero common radical would force

\[
\dim H_{\beta\bmod z}^{q}\ge q-2
\quad\text{for every }z\ne0.
\tag{15}
\]

This improves the previous sufficient quotient bound from one to $q-3$. No assertion that one such quotient exists is made.

## Scope

The result closes a linearly growing interval of annihilator dimensions and is independent of the zero-derivative branch. The shadow theorem itself permits $b\le q$, but the present uniform division argument uses $t\le\ell-1$ and therefore yields $b\le q-2$ without additional information. At $t=\ell$, the isolated generic-vector division assertion has counterexamples; the companion note records one whose pure curvature is too large for the present seed bounds. Thus the next two excesses are not excluded by that counterexample, but require an argument using both the domain codimension and the curvature dimension.

Neither existence of a critical quotient satisfying (14), nor a jointly injective pair of actual middle multipliers, nor a new RC case is proved here.
