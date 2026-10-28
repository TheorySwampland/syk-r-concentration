# Equality and the first gap for a contraction shadow

Date: 2026-10-28. Status: equality is classified for arbitrary exterior subspaces, and a sharp non-beta gap is proved for $3\le t\le p+1$. The first-gap case has the exact recursive constraint stated below; an exhaustive nonmonomial normal form for that case is not asserted.

The unit [entry](../ENTRY.md) was reread in full. The proof uses the accepted shadow lower bound from [response shadow gap](global-section-response-shadow-gap.md). Equality is lifted by contraction induction, not by assuming that a monomial equality classification holds before degeneration. The sole external numerical input for the stronger gap is the Kruskal–Katona inequality with its hypotheses specified below. No finite exterior matrix or parameter-instance rank computation is used.

## Statement

Let $V$ be a finite-dimensional vector space over an algebraically closed field of characteristic zero, let $p\ge2$, and let

$$
0\ne L\subseteq\Lambda^pV,\qquad \dim L=t.
$$

Define

$$
\partial L=\operatorname{span}\{\iota_v\ell:v\in V^*,\ \ell\in L\},
\qquad
f_p(t)=tp-\binom t2.
$$

Call $L$ beta if it is contained in $\Lambda^pH$ for a $(p+1)$-plane $H\subset V$. For $t\ge2$, such an $H$ is unique, being the sum of the supports of any two independent forms in $L$.

**Equality theorem.** The following statements hold.

* If $t=1$, then $\dim\partial L=p$ exactly when $L$ is a decomposable line.
* If $2\le t\le p+1$, then

    $$
    \boxed{\dim\partial L=f_p(t)\quad\Longleftrightarrow\quad L\text{ is beta}.}
    \tag{1}
    $$

* If $t>p+1$, equality with $f_p(t)$ is impossible.

**Sharp gap theorem.** If $3\le t\le p+1$ and $L$ is not beta, then

$$
\boxed{\dim\partial L\ge f_p(t)+(t-2).}
\tag{2}
$$

This bound is attained for every such $(p,t)$ by one uniform family described below. In particular there is no shadow value $f_p(t)+1$ for $4\le t\le p+1$.

The actual application has $p=2s\ge4$, but the induction proves the statements in every exterior degree $p\ge2$.

## Support and a generic contraction

For a nonzero $\ell\in\Lambda^pV$, its essential support is the smallest subspace $U$ such that $\ell\in\Lambda^pU$. Its dimension equals the rank of

$$
V^*\longrightarrow\Lambda^{p-1}V,\qquad v\longmapsto\iota_v\ell.
$$

That rank is at least $p$. If $\ell$ is not decomposable, it is at least $p+2$: every $p$-form supported on at most $p+1$ vectors is decomposable.

**Lemma.** If $t\le p$, then $\iota_v:L\to\Lambda^{p-1}V$ is injective for generic $v$.

Indeed, the projective incidence of $[\ell]\in\mathbb P(L)$ and vectors $v$ with $\iota_v\ell=0$ has dimension at most

$$
(t-1)+\dim V-p<\dim V.
$$

Its projection is closed because $\mathbb P(L)$ is proper. This proves the assertion.

There is also a precise endpoint alternative:

$$
\boxed{
t=p+1,\quad\iota_v|_L\text{ noninjective for generic }v
\quad\Longrightarrow\quad
\text{every nonzero form in }L\text{ is decomposable}.}
\tag{3}
$$

If the generic form of $L$ were nondecomposable, its incidence would have dimension at most $p+\dim V-(p+2)=\dim V-2$. The proper decomposable locus has projective dimension at most $p-1$, so its incidence has dimension at most $\dim V-1$. Neither can cover generic $v$, proving (3).

## Exact contraction defect

Fix $v$ for which $\iota_v|_L$ is injective and put $A=\iota_vL$, so $\dim A=t$. Choose $e\in V$ with $v(e)=1$, and let $U=\ker v$. Then $A\subseteq\Lambda^{p-1}U$ and

$$
\iota_v(\partial L)=\partial A,
\qquad
A\subseteq\ker[\iota_v:\partial L\to\partial A].
$$

The first identity is the anticommutation of contractions. The second follows from $\iota_v^2=0$. Rank-nullity gives

$$
\boxed{\dim\partial L\ge t+\dim\partial A.}
\tag{4}
$$

More precisely, with

$$
\delta_p(L)=\dim\partial L-f_p(t),
$$

one has the exact nonnegative defect split

$$
\boxed{
\delta_p(L)=\delta_{p-1}(A)+\varepsilon_v,\qquad
\varepsilon_v=
\dim\ker[\iota_v:\partial L\to\partial A]-t\ge0.}
\tag{5}
$$

Thus equality, or a small defect, propagates to every generic contracted space. This is an assertion about the actual nonmonomial subspace.

## Decomposability detected by all first contractions

**Lemma.** Let $p\ge3$ and $0\ne\ell\in\Lambda^pV$. If every $\iota_v\ell$ is zero or decomposable, then $\ell$ is decomposable.

The contraction image is a linear space of decomposable $(p-1)$-forms. Such a space is of alpha or beta type: its supports either share a fixed $(p-2)$-plane or lie in a fixed $p$-plane. The elementary proof uses two adjacent supports and compares every third support with their intersection and sum.

The alpha case is impossible for a nonzero $\ell$. It would give a nonzero vector $r$ dividing every contraction. The exterior Euler identity then makes $r$ divide $\ell$. Writing $\ell=r\wedge\eta$ with $\eta$ free of $r$, contraction by a covector taking value one on $r$ gives $\eta$, contradicting its required divisibility by $r$.

In the beta case every first contraction belongs to $\Lambda^{p-1}H$ for a $p$-plane $H$. Iterated contractions then put the entire essential support of $\ell$ inside $H$. Hence $\ell$ is a top form on $H$ and is decomposable.

The same argument applies if decomposability is initially known only for generic $v$: the decomposable cone is closed, so it then holds for every $v$.

## Shadow of a decomposable linear space

If every nonzero element of $L$ is decomposable, the same alpha/beta classification applies in degree $p$.

For an alpha space,

$$
L=\rho\wedge U,\qquad
\rho\in\Lambda^{p-1}R,\quad\dim R=p-1,\quad
U\cap R=0,\quad\dim U=t,
$$

the contraction shadow is

$$
\partial L
=\mathbb C\rho\oplus\bigl(\Lambda^{p-2}R\wedge U\bigr).
$$

Consequently

$$
\boxed{
\dim\partial L=1+(p-1)t,\qquad
\delta_p(L)=\frac{(t-1)(t-2)}2.}
\tag{6}
$$

For $t=2$, this alpha space is also beta: its total support has dimension $p+1$.

For a beta space, volume duality identifies $\Lambda^pH$ with $H^*$ up to a one-dimensional factor. The group $\operatorname{GL}(H)$ is transitive on its $t$-dimensional subspaces. In a coordinate representative, the $t$ forms are $p$-faces of one $(p+1)$-set. Each has $p$ deletions, each pair shares one deletion, and no deletion belongs to three forms. Thus

$$
\boxed{\dim\partial L=f_p(t).}
\tag{7}
$$

## Proof of the equality theorem

The case $t=1$ is the essential-support characterization above. In degree $p=2$, the shadow is itself the collective vector support. If $t=2$ or $3$ and $\dim\partial L=f_2(t)=3$, then $L\subseteq\Lambda^2H$ for that three-dimensional support $H$. This proves the base case.

Induct on $p\ge3$. If $2\le t\le p$, generic contraction is injective. Equality in (4) and the accepted bound in degree $p-1$ force

$$
\dim\partial(\iota_vL)=f_{p-1}(t).
$$

The induction hypothesis makes $\iota_vL$ beta, so all first contractions of every $\ell\in L$ are decomposable. The preceding lemma makes every nonzero $\ell$ decomposable. Equation (6) excludes the non-beta alpha case when $t\ge3$; at $t=2$, alpha is already beta. Hence $L$ is beta.

Now let $t=p+1$. If generic contraction were injective, $A=\iota_vL$ would have exterior degree $q=p-1$ and dimension $q+2$. Any $(q+1)$-dimensional subspace $A'\subset A$ satisfies the accepted bound

$$
\dim\partial A\ge\dim\partial A'
\ge\frac{q(q+1)}2
=f_q(q+2)+1.
$$

Equation (4) would give $\dim\partial L\ge f_p(p+1)+1$, contradicting equality. Thus (3) makes every form in $L$ decomposable, and (6) again excludes alpha. This proves (1) at the endpoint.

If $t>p+1$, choose a $(p+1)$-dimensional subspace of $L$. Its shadow has dimension at least $p(p+1)/2$, whereas $f_p(t)<p(p+1)/2$. Equality is impossible.

For $2\le t\le p+1$, the equality locus is therefore the flag variety parametrizing

$$
R\subset H\subset V,\qquad
\dim R=p+1-t,\quad\dim H=p+1,
$$

via

$$
L=(\Lambda^{p+1-t}R)\wedge\Lambda^{t-1}(H/R).
\tag{8}
$$

In particular the classification is of the original subspace, not merely of a limiting monomial space.

## The numerical Kruskal–Katona input

Only the following numerical statement is needed for the stronger gap:

$$
\boxed{
\dim A=q+2,\quad A\subseteq\Lambda^qU,\quad q\ge2
\quad\Longrightarrow\quad
\dim\partial A\ge\binom{q+1}{2}+q-1.}
\tag{9}
$$

To verify its precise external hypothesis, [Serra–Vena, Theorem 1, page 2](https://arxiv.org/pdf/2304.05145#page=2) states the lower-shadow inequality for a family of $q$-subsets using its unique $q$-binomial decomposition. Here

$$
q+2=\binom{q+1}{q}+\binom{q-1}{q-1},
$$

which is a valid decomposition for $q\ge2$. Its first lower shadow has bound

$$
\binom{q+1}{q-1}+\binom{q-1}{q-2}
=\binom{q+1}{2}+q-1.
$$

For arbitrary $A$, take a diagonal monomial degeneration. Contraction-shadow dimension cannot increase at the limit, so this numerical monomial inequality gives (9). No equality statement for monomial families is transferred to $A$. No Gotzmann persistence hypothesis is used.

## Proof of the sharp non-beta gap

Induct on exterior degree. The initial case is $p=2,t=3$: if a three-space of bivectors is not beta, its vector support has dimension at least four, giving defect at least one, exactly $t-2$.

First treat the endpoint $t=p+1$ for $p\ge3$. If generic contraction is not injective, (3) makes all forms decomposable. A non-beta space is then alpha, and (6) gives defect at least $t-2$.

If generic contraction is injective, let $q=p-1$. Equation (9) applies to $A=\iota_vL$, which has dimension $q+2$. Its lower bound differs from $f_q(q+2)$ by exactly $q=t-2$. Equation (5) gives the same lower bound for $\delta_p(L)$.

For $3\le t\le p$, suppose instead that $\delta_p(L)<t-2$. Generic contraction is injective, and (5) puts $\delta_{p-1}(\iota_vL)<t-2$. By induction that contracted space is beta. The decomposability lemma therefore makes all forms in $L$ decomposable. A non-beta alpha space has defect $(t-1)(t-2)/2\ge t-2$, a contradiction. This proves (2).

There is also a numerical extension beyond the beta range. Applying (9) in degree $p$ to any $(p+2)$-subspace gives

$$
\dim L\ge p+2
\quad\Longrightarrow\quad
\boxed{\dim\partial L\ge\binom{p+1}{2}+p-1.}
\tag{10}
$$

This is stronger than the strictness with respect to $f_p(t)$.

## A uniform family attaining the gap

Let $H$ have basis $e_1,\ldots,e_{p+1}$, and choose $z\notin H$. For $3\le t\le p+1$, take $L$ spanned by the $t-1$ coordinate $p$-forms on

$$
H\setminus\{e_i\},\qquad 1\le i\le t-1,
$$

and one further coordinate form on

$$
(H\setminus\{e_1,e_2\})\cup\{z\}.
$$

The first $t-1$ forms have shadow $f_p(t-1)$. The last form has exactly one deletion already in that shadow, namely $H\setminus\{e_1,e_2\}$, so it adds $p-1$ new dimensions. Therefore

$$
\dim\partial L=f_p(t-1)+p-1=f_p(t)+(t-2).
$$

The first two supports span $H$, and the last adds $z$, so the total support has dimension $p+2$. Hence $L$ is not beta. This proves sharpness of (2) uniformly, without selecting a physical parameter instance.

## Exact recursion at the first gap

Suppose $4\le t\le p+1$, $L$ is not beta, and

$$
\delta_p(L)=t-2.
$$

If $t\le p$, generic contraction is injective. The contracted space cannot be beta: otherwise all forms in $L$ would be decomposable, and a non-beta alpha space would have defect

$$
\frac{(t-1)(t-2)}2>t-2.
$$

The sharp gap for the contracted space and (5) therefore force

$$
\boxed{
\delta_{p-1}(\iota_vL)=t-2,\qquad
\ker[\iota_v:\partial L\to\partial(\iota_vL)]
=\iota_vL.}
\tag{11}
$$

The same conclusion holds at $t=p+1$: generic contraction cannot be noninjective, because (3) and (6) would give the same excessive alpha defect. The contracted space then attains equality in the numerical bound (9).

Iterating (11) takes the first-gap problem down to exterior degree $q=t-2$, with a $t=q+2$-dimensional space attaining

$$
\dim\partial A=\binom{q+1}{2}+q-1.
\tag{12}
$$

At every preceding stage the contraction kernel on the whole shadow is exactly the contracted source. This is a necessary recursive structure on the original subspace, not only on an initial family.

For $t=3$, the alpha space itself has defect one and is an additional possibility. A first-gap space containing a nondecomposable form still propagates through nondecomposable contracted spaces with zero kernel excess, until it reaches a three-space of bivectors with four-dimensional vector support. No exhaustive reconstruction from either terminal space is claimed.

## Scope

Equality is completely classified, and the non-beta deficit $t-2$ is sharp throughout $3\le t\le p+1$. The first-gap recursive condition (11)--(12) is proved, but the complete geometry of all nonmonomial spaces at that gap is not classified here.

These statements concern a pure subspace of $\Lambda^pW^*$. Applying them to the actual graded coefficient response requires an established reduction to the critical slot. The result does not silently remove higher coefficient-dual components or change the actual base quotient.
