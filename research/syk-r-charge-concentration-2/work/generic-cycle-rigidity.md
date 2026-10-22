# Generic cycle rigidity

Date: 2026-10-22. Author: Lacia research team. Status: direct theoretical deduction, not independently reviewed. The unit's `ENTRY.md` and exact RC proposition were read in full. No finite-parameter rank calculation or instance enumeration was performed. This note gives necessary conditions and a uniform exclusion of bounded balanced-product cycle constructions; it does not prove or refute RC.

The [existing geometric route](geometric-route.md) already proves square-zero of the first-wall cycle space, constructs semistable factorless square-zero forms, and excludes one fixed orbit from generic coefficients. The new contributions below are the general universal-module identity, a sharper tangent-rank restriction, and an incidence bound for the entire family of sums of balanced odd products, including its closure.

## Universal annihilation

Let $q$ be odd, let $V$ have dimension $N$, and put

\[
S=\mathbb C[c_I:|I|=q],\qquad
\mathcal C=\sum_{|I|=q}c_Ie_I,\qquad
\mathcal E=S\otimes\Lambda V.
\]

Write $d=\mathcal C\wedge-$, and let $\mathcal H=\ker d/\operatorname{im}d$ be the universal cohomology, retaining its exterior grading. For a constant $D\in\Lambda^qV$, write $\partial_D$ for coefficient differentiation in direction $D$. If $\alpha\in\mathcal E$ is a polynomial cycle, differentiating $\mathcal C\alpha=0$ gives

\[
D\alpha=-\mathcal C\,\partial_D\alpha.
\tag{1}
\]

Thus multiplication by every $q$-form acts as zero on universal cohomology. Since $q$-forms generate the exterior ideal of all degrees at least $q$,

\[
\boxed{\quad \Lambda^{\ge q}V\,\mathcal H=0.\quad}
\tag{2}
\]

This is an identity over the polynomial coefficient ring, not merely after localization. Differentiation itself is not $S$-linear; equation (1) is the direct argument on every polynomial cycle, so no $S$-linear chain homotopy is asserted. The same proof works over the coefficient fraction field. Alternatively, on a constant-rank coefficient open one can differentiate local kernel sections, proving (2) for every fiber there.

For comparison, contraction by a covector $\xi$ gives the separate identity

\[
\iota_\xi(\mathcal C\alpha)
=(\iota_\xi\mathcal C)\alpha-\mathcal C\,\iota_\xi\alpha.
\]

Hence the even $(q-1)$-forms $\iota_\xi\mathcal C$ also annihilate cohomology. Equation (2) concerns all $q$-forms, independently of the Jacobian span.

## Literal cycle product

Let $\alpha$ and $\beta$ be universal cycles of exterior degrees $u$ and $v$. Multiplying (1) by $\beta$, and using $\mathcal C\beta=0$, gives

\[
D\alpha\beta=0\qquad\text{for every }D\in\Lambda^qV.
\]

If $u+v\le N-q$, this implies

\[
\boxed{\quad \alpha\beta=0\text{ in }\mathcal E,\quad u+v\le N-q.\quad}
\tag{3}
\]

Indeed, any nonzero coefficient of a form of degree at most $N-q$ can be detected by wedging a suitable complementary $q$-monomial. The same conclusion holds for rational cycles, and therefore for all pairs of vectors in the corresponding generic cycle spaces. This is literal vanishing in the exterior algebra; it is stronger than saying that the product is a boundary. It contains the previously known critical identity at $u=v=q,N=3q$ and the first-wall square-zero identity at $u=v=q+1,N=3q+3$.

## Tangent-rank restriction

Suppose $p$ is even and $2p+q\le N$. On a nonempty constant-rank coefficient open, set

\[
K_C^p=\ker(C:\Lambda^pV\longrightarrow\Lambda^{p+q}V),
\qquad k=\dim K_C^p,
\]

and, for $\alpha\in\Lambda^pV$, write

\[
r_j(\alpha)=\operatorname{rank}
\bigl(\alpha:\Lambda^jV\longrightarrow\Lambda^{p+j}V\bigr).
\]

For every $\alpha\in K_C^p$,

\[
\boxed{\quad r_q(\alpha)+r_p(\alpha)
\le\binom Np-k.\quad}
\tag{4}
\]

To prove this, extend $\alpha$ locally to a kernel section $\alpha(C)$. Equation (3) says that the whole kernel space has pairwise zero products, so $\alpha(C)^2=0$. Differentiating the two identities gives

\[
D\alpha=-C\,\partial_D\alpha,
\qquad
\alpha\,\partial_D\alpha=0.
\]

The second equation uses evenness of $p$ and characteristic zero. Consequently

\[
\alpha\Lambda^qV
\subset C\,\operatorname{Ann}(\alpha)^p.
\]

By (3), $K_C^p\subset\operatorname{Ann}(\alpha)^p$. The kernel of multiplication by $C$ restricted to this latter space is exactly $K_C^p$. Its rank is therefore

\[
\dim\operatorname{Ann}(\alpha)^p-k
=\binom Np-r_p(\alpha)-k,
\]

which proves (4).

At the first wall, $p=q+1$ and $N=3p$. Generic incoming multiplication $C:V\to\Lambda^pV$ is injective: a sum of two disjoint $q$-dimensional volumes already has no linear annihilator, and injectivity is open. Thus $k=N+h_C^p$, and (4) becomes

\[
r_{p-1}(\alpha)+r_p(\alpha)
\le\binom{3p}{p}-3p-h_C^p.
\tag{5}
\]

A hypothetical generic defect would force every member of its entire cycle space into the determinantal subset defined by (5) with $h_C^p\ge1$. No theorem currently bounds that subset strongly enough to contradict the defect. Merely proving $\alpha^2=0$ omits this additional tangent restriction.

## Balanced-product exclusion

Continue with even $p=q+1$, $N=3p$. Choose positive odd integers $a,b$ with $a+b=p$, and define

\[
T_{a,b}=\binom{3p}{a}+\binom{3p}{b}-1,
\qquad R=\binom{2p}{p-1}.
\]

Let $X_r\subset\mathbb P(\Lambda^pV)$ be the projective closure of the nonzero forms expressible as

\[
\alpha=\sum_{i=1}^r A_iB_i,
\qquad A_i\in\Lambda^aV,\quad B_i\in\Lambda^bV.
\tag{6}
\]

The dimension of a single affine product cone is at most $T_{a,b}$: reciprocal nonzero rescaling of its two factors fixes the product. The affine cone of sums in (6) has dimension at most $rT_{a,b}$, so

\[
\dim X_r\le rT_{a,b}-1.
\tag{7}
\]

Every nonzero $p$-form satisfies

\[
r_{p-1}(\alpha)\ge R.
\tag{8}
\]

A direct proof chooses a nonzero exterior coefficient of $\alpha$, lets $U$ be its $p$-dimensional coordinate support, and splits $V=U\oplus W$. The component of $\alpha$ with $U$-degree $p$ is a nonzero volume of $U$. Multiplication by $\alpha$ on $\Lambda^{p-1}W$, followed by projection onto $U$-degree $p$, is therefore injective. Its source has dimension $\binom{2p}{p-1}$. This proves (8) for every point of the projective closure $X_r$ as well.

For a fixed $[\alpha]\in X_r$, the equation $C\alpha=0$ imposes at least $R$ independent linear conditions on $C\in\Lambda^{p-1}V$. The incidence variety

\[
\mathcal I_r=
\{(C,[\alpha]):[\alpha]\in X_r,\ C\alpha=0\}
\]

therefore has dimension at most

\[
\binom{3p}{p-1}+rT_{a,b}-1-R.
\]

Its projection to coefficient space is closed because $X_r$ is projective. Its codimension is at least

\[
R-rT_{a,b}+1.
\tag{9}
\]

In particular,

\[
\boxed{\quad rT_{a,b}\le R
\quad\Longrightarrow\quad
\text{a nonempty full-coefficient open has no nonzero cycle in }X_r.
\quad}
\tag{10}
\]

This excludes arbitrary sums, all factor choices, and all their limiting degenerations. It does not assume that the forms in (6) are square-zero. For $r=1$, oddness of both factors guarantees square-zero, making (10) an exclusion of a whole square-zero family rather than one fixed orbit.

Choose $a$ to be the largest odd integer at most $p/2$, and put $b=p-a$. Then $a,b=p/2+O(1)$. With $H(x)=-x\log x-(1-x)\log(1-x)$, Stirling's formula gives

\[
\begin{aligned}
\log R&=2p\log2+O(\log p),\\
\log T_{a,b}&=3pH(1/6)+O(\log p),\\
\log\frac{R}{T_{a,b}}
&=\delta p+O(\log p),
\qquad
\delta=\log\!\left(\frac{25\sqrt5}{54}\right)>0.
\end{aligned}
\tag{11}
\]

Positivity follows from $3125>2916$, after squaring $25\sqrt5>54$. Thus, on a nonempty coefficient open depending on $p$, every nonzero cycle has balanced border-product strength strictly greater than

\[
\left\lfloor\frac{R}{T_{a,b}}\right\rfloor
=\exp\bigl(\delta p+O(\log p)\bigr).
\tag{12}
\]

Here “border-product strength at most $r$” means membership in $X_r$. Equation (12) is a lower bound on ordinary product strength as well. In particular every fixed bounded-strength balanced-product construction is excluded for all sufficiently large even $p$.

## Remaining gap

The balanced-product bound applies to incoming boundaries $Cv$ as well as hypothetical extra cycles. Those boundaries use the unbalanced split $1+(p-1)$, which does not conflict with their exponentially large complexity under the balanced split. The argument does not uniformly exclude the unbalanced family $3+(p-3)$, and it gives no bound on the dimension of the full cycle space.

Equations (2) and (3) are necessary structural constraints. A self-dual exterior module annihilated by all degrees at least $q$ can still have separated graded pieces, so annihilation alone does not establish central support. Equation (4) further restricts the possible generic cycle geometry, but its determinantal locus is not classified. The concrete new negative evidence is (10)–(12): a generic off-window obstruction at the first wall cannot be supplied by any bounded balanced-product family, even after taking its closure. No generic counterexample has been found, and no new RC parameter range follows.
