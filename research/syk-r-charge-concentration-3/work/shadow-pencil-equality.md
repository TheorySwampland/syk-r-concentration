# Exact and next-to-exact shadow of an exterior pencil

Date: 2026-10-28. Status: the complete two-dimensional classification at shadow dimensions $2p-1$ and $2p$ is proved below. It allows arbitrary nondecomposable forms and arbitrary coefficient dependence. The proof is new and has not received a separate independent review.

The [unit entry](../ENTRY.md) was reread in full. The accepted [lower-shadow inequality](global-section-response-shadow-gap.md) is used as an input. No finite physical-parameter matrix or numerical rank certificate is used.

## Statement

Let $V$ be a finite-dimensional vector space over an algebraically closed field of characteristic zero, and let

$$
L\subset\Lambda^pV,\qquad \dim L=2,\qquad
\partial L=\operatorname{span}\{\iota_v\omega:v\in V^*,\ \omega\in L\}.
$$

The theorem holds for every $p\ge2$. The research application takes $V=W^*$ and even $p=2s\ge4$.

**Theorem.** Exactly the following pencils have $\dim\partial L\le2p$.

* If $\dim\partial L=2p-1$, then $L=\rho\wedge\langle a,b\rangle$, where $\rho$ is decomposable of degree $p-1$ and $a,b$ are independent modulo its support. Every nonzero member is decomposable.
* If $\dim\partial L=2p$, then for some $2\le r\le p$ and a decomposable common factor $\gamma$ of degree $p-r$, the pencil has one of the normal forms
  \[
  \boxed{L=\gamma\wedge
  \left\langle e_1\cdots e_r,\ f_1\cdots f_r\right\rangle,}
  \tag{1}
  \]
  or
  \[
  \boxed{L=\gamma\wedge\left\langle e_1\cdots e_r,\
  \sum_{i=1}^r e_1\cdots e_{i-1}f_i e_{i+1}\cdots e_r
  \right\rangle.}
  \tag{2}
  \]
  The factors in $\gamma$, the $e_i$, and the $f_i$ are mutually independent.

Thus the next shadow stratum consists exactly of noncontained secant pencils (1) and tangent pencils (2) of the Plücker Grassmannian. It includes genuine nondecomposable members. Neither chosen basis vector of $L$ is assumed decomposable.

Equivalently, the locus of pencils with shadow at most $2p$ is, set-theoretically, the closed family of secant and tangent lines of the Grassmannian, including its contained lines. The proof first produces a decomposable member and then classifies the pencil around it.

## Generic contraction and the exact minimum

For an independent pair of $p$-forms, $\iota_v:L\to\Lambda^{p-1}V$ is injective for generic $v$. Indeed, two contraction maps that are pointwise dependent everywhere are proportional: compare two vectors with independent images under the first map, whose rank is at least $p\ge2$, and then compare their sums with any further vector. This would make the original forms proportional.

Fix such a generic $v$, choose $e\in V$ with $v(e)=1$, and put $V_0=\ker v$. If $A=\iota_vL$, then contraction by $v$ on $\partial L$ has image $\partial A$ and kernel containing $A$. Hence

$$
\boxed{\dim\partial L\ge2+\dim\partial A.}
\tag{3}
$$

At $\dim\partial L=2p-1$, the lower bound forces $\dim\partial A=2(p-1)-1$. Induct from degree two, where a three-dimensional shadow is the joint support and every pencil member is decomposable.

The induction uses the following elementary criterion: a form of degree at least three whose every first contraction is decomposable is itself decomposable. Its contraction image is a linear space of decomposable $(p-1)$-forms. The alpha/beta classification gives either a common $(p-2)$-factor or support in one $p$-space. A common nonzero factor of all derivatives is impossible for a nonzero form: contract first in that factor's dual direction and then in all complementary directions. The second alternative puts the original form in the top exterior power of a $p$-space.

Thus every member of a minimum-shadow pencil is decomposable. A line of decomposable forms has a common $(p-1)$-factor and has shadow $2p-1$, proving the first assertion.

For $p\ge3$, the same argument shows that a pencil with shadow $2p$ has

$$
\boxed{\dim\partial(\iota_vL)=2(p-1)\quad\text{for generic }v,\quad p\ge3.}
\tag{4}
$$

The only smaller possibility in (3) is $2p-3$; it would make every generic contraction of every member decomposable, and hence make $L$ a minimum-shadow pencil.

## A fixed joint support

We first record an elementary estimate. If $H\subset V$ and $\nu\notin\Lambda^pH$, then

$$
\boxed{\dim\operatorname{im}\left[
\partial\nu\longrightarrow
\Lambda^{p-1}V/\Lambda^{p-1}H\right]\ge p-1.}
\tag{5}
$$

Choose a complement $X$ and the largest nonzero outside-degree component
$\nu_j\in\Lambda^{p-j}H\otimes\Lambda^jX$, with $j\ge1$.
If $j=1$, contraction in $H^*$ has rank at least $p-1$ in outside degree one: project an $X$ coefficient to a nonzero $(p-1)$-form and use its contraction rank.
If $j\ge2$, contraction in $H^*$ has rank at least $p-j$ in outside degree $j$, while contraction in $X^*$ has rank at least $j$ in outside degree $j-1$. Both survive the quotient. The latter images have no outside-degree-$j$ component, so the bounds add to at least $p$. Lower components cannot cancel these highest-grade estimates. This proves (5).

A nondecomposable $p$-form has support dimension at least $p+2$, since every $p$-form on a $(p+1)$-space is decomposable. If such a member $\omega\in L$ has support $H$ of dimension $m$, then $\dim\partial\omega=m$. Any other member outside $\Lambda^pH$ would give

$$
\dim\partial L\ge m+p-1\ge2p+1.
$$

Consequently a shadow-$2p$ pencil has

$$
\boxed{L\subset\Lambda^pH,\qquad p+2\le m:=\dim H\le2p,}
\tag{6}
$$

where $H$ is the support of every nondecomposable member. A generic member is concise on this fixed joint support.

## Codimension of decomposable contractions

**Lemma.** For a nondecomposable $\omega\in\Lambda^pV$ with $p\ge3$,

$$
\boxed{\operatorname{codim}_{V^*}
\{v:\iota_v\omega\text{ is decomposable or zero}\}\ge p-2.}
\tag{7}
$$

At a point with nonzero decomposable contraction $\rho=\iota_v\omega$, put $Y=\operatorname{supp}\rho$, of dimension $p-1$. Choose $e$ with $v(e)=1$ and a complement $X$ to $Y$ in $\ker v$. Write

$$
\omega=e\rho+\beta,\qquad\beta\in\Lambda^p(Y\oplus X).
$$

The outside-degree-one term of $\beta$ is $\rho x$ and can be absorbed into $e$. Since $\omega$ is not decomposable, a nonzero part of outside degree at least two remains.

The tangent space to the decomposable cone at $\rho$ is $\Lambda^{p-2}Y\wedge V$. In the derivative of $v\mapsto\iota_v\omega$, the contribution from $e\rho$ is tangent. If the largest remaining outside degree is two, contraction in $Y^*$ supplies normal rank at least $p-2$. If it is $j\ge3$, contraction in $Y^*$ and $X^*$ supplies at least $p-j$ and $j$ independent highest-grade normal outputs, for total rank at least $p$. These are the same graded estimates as in (5), now modulo outside degree at most one.

Thus every component meeting the nonzero decomposable-contraction locus has tangent codimension at least $p-2$ at its smooth points. A component contained in the zero-contraction locus has codimension at least the support dimension $p+2$. This proves (7).

For $p\ge4$, a one-parameter family of such loci cannot cover a generic contraction vector if every pencil member is nondecomposable.

## Existence of a decomposable pencil member

We prove this for shadow $2p$ by induction.

In degree two, the four-dimensional shadow is the joint support. On a four-space the decomposable locus is the Pfaffian quadric, and a projective line meets it over an algebraically closed field. A contained line would have shadow three.

In degree three, (6) gives support dimension five or six. On a five-space a concise three-form has the normal form $a\sigma$, where $\sigma$ is a nondegenerate two-form on a complementary four-space $X$. This is the elementary rank-four normal form of its volume-dual two-form. Write the other member as $a\tau+\upsilon$, with $\upsilon\in\Lambda^3X$.

The first shadow is $\mathbf k\sigma\oplus aX$, of dimension five. If $\upsilon\ne0$, its three-dimensional contraction image injects modulo that space: the nondegenerate $\sigma$ is not supported on the three-space supporting $\upsilon$. The shadow would therefore exceed six. Hence $\upsilon=0$, and the pencil is $a$ times a two-form pencil on $X$. The Pfaffian argument supplies a decomposable member.

For degree three on a six-space, choose a concise $\omega$. Its shadow equals $\partial L$, so the second member $\nu$ defines a unique nonscalar endomorphism $A$ of the contraction space by

$$
\iota_v\nu=\iota_{Av}\omega.
\tag{8}
$$

Double contractions make $A$ transferable between every pair of argument slots of $\omega$: it lies in its centroid. The following argument works for a concise $p$-form on a $2p$-space.

If $A$ has two or more eigenvalues, polynomial spectral projections and slot transfer make $\omega$ a direct sum on the generalized eigenspaces. Every nonzero summand requires at least $p$ dimensions. There are exactly two $p$-dimensional blocks, each with a volume form, and $A$ is scalar on each block. The pencil contains those two decomposable forms.

If $A$ has one eigenvalue, subtract it to obtain a nonzero nilpotent centroid element $N$, of index $e$. Inserting $N^{e-1}$ in one argument gives a nonzero alternating $p$-form, by conciseness, that descends through $\ker N^{e-1}$ in every argument. Thus $\operatorname{rank}N^{e-1}\ge p$. There are at least $p$ Jordan blocks of length $e$, so $2p\ge ep$. Hence $e=2$ and $\operatorname{rank}N=p$. Inserting $N$ now gives a volume form on a $p$-dimensional quotient. It equals $\nu-c\omega$, where $c$ is the sole eigenvalue, and is a decomposable member. This settles the degree-three base.

For $p\ge4$, equation (4) and induction give a decomposable member of $\iota_vL$ for generic $v$. If no member of $L$ were decomposable, the incidence

$$
\{([\omega],v)\in\mathbb P(L)\times V^*:
\iota_v\omega\text{ is decomposable or zero}\}
$$

would have dimension at most $1+\dim V-(p-2)\le\dim V-1$, by (7). It could not cover generic $v$, a contradiction. Thus $L$ has a decomposable member.

These are structural induction bases in exterior degree, not computations of physical parameter instances.

## Classification around that member

Choose a decomposable $\rho\in L$, with support $Y$ of dimension $p$, and a generic nondecomposable $\nu\in L$. Let $H$ be the fixed joint support from (6), and write $\dim H=p+r$, where $2\le r\le p$.

Since $\nu$ is concise, contraction identifies $H^*$ with $\partial\nu$. Also

$$
\dim(\partial\nu\cap\Lambda^{p-1}Y)
=(p+r)+p-2p=r.
$$

Put

$$
K=\{v\in H^*:\iota_v\nu\in\Lambda^{p-1}Y\},
\qquad \dim K=r.
$$

There is an injective linear map $A:K\to Y^*$ defined by
$\iota_v\nu=\iota_{A(v)}\rho$. Let $\pi:K\to Y^*$ be restriction.
Double contraction gives

$$
\boxed{\pi(v)\wedge A(w)+\pi(w)\wedge A(v)=0
\quad(v,w\in K).}
\tag{9}
$$

If $\operatorname{rank}\pi\ge2$, setting $w=v$ and comparing two independent images of $\pi$ forces $A=c\pi$ for one scalar. The same comparison kills $A$ on $\ker\pi$. Injectivity makes $\pi$ injective and $c\ne0$. Therefore

$$
\iota_v(\nu-c\rho)=0\quad(v\in K).
$$

The nonzero form $\nu-c\rho$ is supported on $K^\perp\subset H$, of dimension $p$, and is decomposable. This is the secant case. The two supporting planes meet in dimension $p-r$, giving (1).

If $\operatorname{rank}\pi=1$, equation (9) puts the entire image of $A$ in that one-dimensional line. This contradicts injectivity because $r\ge2$.

If $\pi=0$, then $K=\operatorname{ann}(Y)$, since both have dimension $r$. Every outside-direction contraction of $\nu$ is supported in $Y$. Thus $\nu$ contains at most one outside factor:

$$
\nu\in\Lambda^pY+\Lambda^{p-1}Y\wedge(H/Y).
$$

The pencil is tangent to the Grassmannian at $\rho$. The replacement map $Y\to H/Y$ has rank $r$, because $H$ is the whole support. Its rank normal form gives (2).

This exhausts the possibilities, including arbitrary original basis forms and every possible joint support.

## Verification of the two shadow values

For (1), the two decomposable support planes meet in dimension $p-r\le p-2$. Their $(p-1)$st exterior powers have zero intersection. Each contributes $p$ derivatives, so the shadow is $2p$.

For (2), the first generator contributes $p$ derivatives. The second is concise on the $(p+r)$-dimensional support. Its contractions in the $r$ replacement directions form an $r$-dimensional part of the first shadow. No additional contraction lies in that first shadow: when the replacement rank is at least two, contraction in an original supporting direction leaves a nonzero outside component. Hence

$$
\dim\partial L=p+(p+r)-r=2p.
$$

Explicitly, if the independent replacement covectors in $Y^*$ are $a_1,\ldots,a_r$, the outside component of contraction by $u\in Y^*$ vanishes only if $u\wedge a_i=0$ for every $i$. Two independent $a_i$ force $u=0$. This proves the stated intersection dimension without a generic-rank assumption.

A rank-one tangent direction gives a contained Grassmannian line and the smaller shadow $2p-1$.

In (1), the only decomposable projective members are the two endpoints. In (2), the only one is the tangent point; the line has a length-two contact scheme there, since a nonzero quadratic Plücker relation restricts to a multiple of the square of the transverse parameter. This also identifies the near-shadow locus as the closed image of the length-two secant construction for the smooth Grassmannian.

## Coefficient field and actual-use boundary

All shadow ranks survive field extension. Thus the classification applies to pencils depending arbitrarily on the actual coefficient field after extending it to an algebraic closure.

Over a non-algebraically-closed coefficient field, a secant pencil need not have rational decomposable generators: the two endpoints can be conjugate over a quadratic extension. The intrinsic conclusion is a length-two Grassmannian intersection scheme. A rational descent argument must retain this possibility instead of choosing two rational decomposable response functionals.

Shadow $2p$ therefore does not force every response direction to be decomposable, a common $(p-1)$-factor, or a fixed beta support. It forces exactly the secant/tangent geometry above. Further restrictions from the actual quotient, endpoint transport, or Cartan condition require separate arguments; no RC conclusion follows from this pure exterior classification alone.
