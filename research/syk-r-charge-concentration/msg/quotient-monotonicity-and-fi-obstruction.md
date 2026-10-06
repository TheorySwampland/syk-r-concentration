# Quotient monotonicity and finite-generation obstruction

Date: 2026-10-06. Author: Lacia, `/root/upstream_map`. Status: analytic contribution, frozen for fresh whole-source review. The parent requested a structural monotonicity or cofinal mechanism beyond the already excluded low-auxiliary-degree constructions. This note checks projection, fixed-degree stability, polynomial-functor noetherianity, and ordinary FI finite generation. No numerical rank trial, certificate replay, input edit, aggregate edit, or commit was performed.

## Target and exact projection

Fix odd $q\ge3$. For a finite-dimensional complex space $V$ and $C\in\Lambda^qV$, write

$$
H_C^p=\ker(C:\Lambda^pV\to\Lambda^{p+q}V)
\big/ C\Lambda^{p-q}V.
$$

GCW requires $H_C^p=0$ whenever $|2p-\dim V|>q$. The current target is generic GCW in every dimension, equivalently the full all-dimensional RC statement. A bad specialized coefficient is not a generic counterexample.

Every linear map $f:V\to W$ induces an actual map of these degree-$q$ complexes, from the coefficient $C$ to the coefficient $(\Lambda^qf)C$. Thus quotient maps induce cohomology maps. Neither injectivity nor surjectivity on cohomology follows. The moving central window also depends on ambient dimension.

The usual one-variable formula displays the missing information. Write $V=U\oplus\mathbb Cx$ and $C=D+xB$, with $B\in\Lambda^{q-1}U$. The two-step filtration by $x$ gives

$$
\begin{aligned}
0\longrightarrow&\operatorname{coker}\bigl(B:H_D^{p-q}\to H_D^{p-1}\bigr)\\
\longrightarrow&H_C^p\\
\longrightarrow&\ker\bigl(B:H_D^p\to H_D^{p+q-1}\bigr)
\longrightarrow0.
\end{aligned}
\tag{1}
$$

This is the ordinary mapping-cone sequence, retaining incoming boundaries. It is recalled to locate the issue, not claimed as a new reduction. The quotient map to $H_D^p$ has the kernel subspace on the right as its image. The two old dimensions alone do not determine either induced action of $B$.

## Every sufficiently large form has a bad quotient

The following obstruction involves actual surjective quotients, not a zero linear map.

**Zero-quotient theorem.** Let $d\ge q$. If

$$
N=\dim V\ge d+\binom{d-1}{q-1},
\tag{2}
$$

then every $C\in\Lambda^qV$ has a surjective quotient $f:V\twoheadrightarrow W$ with $\dim W=d$ and $(\Lambda^qf)C=0$.

**Proof.** Regard $C$ as an alternating $q$-linear form on $V^*$. Construct a subspace $L\subset V^*$ on which it vanishes. Suppose $L$ has dimension $k<d$. Requiring a new vector $v$ to satisfy

$$
C(v,u_1,\ldots,u_{q-1})=0
\qquad(u_i\in L)
$$

imposes at most $\binom{k}{q-1}$ linear equations. Their common solution space contains $L$, since $C|_L=0$, and has dimension at least $N-\binom{k}{q-1}$. Assumption (2) makes this dimension greater than $k$ for every $k\le d-1$. A vector outside $L$ can therefore be added. Every $q$-tuple in $L+\mathbb Cv$ has either no $v$, one $v$, or repeats $v$, so the restriction remains zero. Induction gives a $d$-dimensional $L$. Dualizing its inclusion into $V^*$ gives the claimed quotient. $\square$

If $d>q$, the zero coefficient on $W$ fails GCW: its degree-zero cohomology is nonzero, and $0<(d-q)/2$. In particular,

$$
\boxed{N\ge2q+1\quad\Longrightarrow\quad
\text{every }C\text{ has a bad }(q+1)\text{-dimensional quotient}.}
\tag{3}
$$

The accepted all-order short-range theorem gives generic GCW at $N=2q+1$. Thus (3) is compatible with generic concentration and proves that concentration does not descend to **every** quotient, even from accepted good forms and even within the already proved range.

For any fixed quotient map, the coefficient projection $\Lambda^qV\to\Lambda^qW$ is surjective. A separately known nonempty generic-good open on $W$ therefore pulls back to a nonempty open on $V$. Statement (3) concerns an exceptional quotient depending on $C$ and does not contradict generic-quotient arguments. A proof using all quotients needs a stronger hypothesis than generic lower-dimensional concentration; at the parameters in (3), the unrestricted all-quotient GCW hypothesis is impossible.

## The projection-stable failure family is the whole form functor

Let $\mathcal B_q(V)$ be the locus where GCW fails. It is Zariski closed: in each forbidden degree the condition $H_C^p\ne0$ is a rank-drop condition for the block diagonal map formed by the incoming and outgoing differentials, and there are finitely many degrees.

Despite this closedness in each dimension, the family is not closed under linear projections. More strongly, its projection-stable enlargement contains every form.

First, $H_C$ is nonzero for every $C$. Set $r_p=\operatorname{rank}(C:\Lambda^pV\to\Lambda^{p+q}V)$ and $R_C(t)=\sum_pr_pt^p$. The exact rank identity gives

$$
P_{H_C}(t)=(1+t)^N-(1+t^q)R_C(t).
\tag{4}
$$

At $\zeta=e^{\pi i/q}$, the second term vanishes and $(1+\zeta)^N\ne0$. Hence some $H_C^p$ is nonzero.

Now embed $V$ into $V\oplus S$, where

$$
\dim(V\oplus S)=M=2N+q+1.
\tag{5}
$$

Regard the same $C$ as a coefficient independent of the spectators. The exact tensor decomposition is

$$
H_C(V\oplus S)=H_C(V)\otimes\Lambda S.
\tag{6}
$$

Every old class of degree $p\le N$ survives in that degree. Formula (5) gives $2p-M\le-q-1$, so any nonzero old class violates the new window. Since $M$ is even, this is also a fixed-RC failure, using the accepted nonvanishing of all even-dimensional residue indices. Projection back to $V$ returns the original arbitrary $C$.

Consequently, for the standard projection $\pi:\mathbb C^{2N+q+1}\twoheadrightarrow\mathbb C^N$,

$$
\boxed{(\Lambda^q\pi)\mathcal B_q(\mathbb C^{2N+q+1})
=\Lambda^q\mathbb C^N.}
\tag{7}
$$

In particular, if a family $X(V)\subseteq\Lambda^qV$ contains every $\mathcal B_q(V)$ and is preserved by all surjective linear maps, then $X(V)=\Lambda^qV$ for every $V$. No closedness assumption is required for this conclusion.

Draisma's polynomial-functor theorem applies to finite-degree polynomial functors and closed subfamilies compatible with linear maps; its inverse-limit version concerns invariant closed subsets. Its hypotheses are not the assertion that an unrelated closed bad locus exists separately in each dimension. Here $\Lambda^q$ is a valid polynomial functor, but (7) shows that enforcing the needed projection compatibility on the full GCW failure family makes it vacuous. This prevents a direct finite-obstruction argument using those bad loci. It does not exclude applying noetherianity to a different auxiliary incidence object with additional structure. [Draisma, Theorem 1 and Corollary 3](https://arxiv.org/pdf/1705.01419).

## Total cohomology cannot be an ordinary finitely generated FI module

Equation (4) also yields the uniform lower bound

$$
\boxed{\dim H_C\ge |P_{H_C}(\zeta)|
=\left(2\cos\frac{\pi}{2q}\right)^N.}
\tag{8}
$$

The base is greater than one. This holds for every coefficient, without genericity or concentration. It is an Euler lower bound, not a claim about individual charges.

Recall that an ordinary FI module over a field assigns a vector space to each finite set and a linear map to each injection. If it has finitely many generators $w_i$ in set sizes $d_i\le D$, then its value on an $N$-element set is spanned by the images of these generators under at most

$$
\sum_i N(N-1)\cdots(N-d_i+1)=O(N^D)
\tag{9}
$$

injections. Thus the dimension of any finitely generated ordinary FI module grows at most polynomially. This elementary bound is enough here; no stability-range estimate is used. The stronger eventual-polynomial theorem is part of the standard FI theory. [Church–Ellenberg–Farb, Definition 1.2 and Theorem 1.5](https://arxiv.org/pdf/1204.4533).

It follows from (8)–(9) that, for **any** sequence of actual coefficients $C_N\in\Lambda^q\mathbb C^N$, the vector spaces $H_{C_N}$ cannot admit a finitely generated ordinary FI-module structure. The conclusion is independent of how its proposed maps are chosen. It also excludes finite generation of the finite-dimensional dual co-FI construction.

Recentring does not repair the obstruction for the whole central band. If GCW holds at every even $N=2n$, then all cohomology occurs in the $q$ spaces

$$
H_{C_{2n}}^{n+a},\qquad
-\frac{q-1}{2}\le a\le\frac{q-1}{2}.
$$

These finitely many offset sequences cannot all be finitely generated ordinary FI modules in $n$: their direct sum would have polynomial dimension, contradicting (8) along even dimensions. This does not prove failure of finite generation for each offset separately.

This statement has a limited categorical scope. It does not exclude modules over a coefficient FI algebra, objects whose values remain infinite-dimensional before coefficient specialization, twisted commutative algebra methods, or a construction retaining an unbounded exterior grading. Such methods need their own finite-generation theorem and cannot import (9) while simultaneously retaining the exponentially large full cohomology. Moreover, independent generic coefficients do not automatically give compatible linear FI maps; the dimension contradiction remains even if those maps could be supplied.

## Fixed-degree vanishing does not reach the moving boundary

The distinction between fixed-degree stability and the central diagonal is visible without any abstract category. For each fixed $p\ge0$, take $p+1$ disjoint $q$-dimensional blocks and let $C$ be the sum of their volume forms. Each volume complex has cohomology only in degrees $1,\ldots,q-1$. Their tensor product therefore begins in degree $p+1$. Adding spectators does not create smaller degrees. Openness then gives

$$
H_C^j=0\quad(0\le j\le p)
\quad\text{for generic }C\text{ whenever }N\ge q(p+1).
\tag{10}
$$

This familiar disjoint-volume observation is included only as a control on the quantifiers. It proves eventual vanishing in every fixed charge, with all incoming boundaries computed by the exact tensor complex. For fixed $q>2$ its slope $N/q$ stays strictly below the target boundary near $N/2$. Fixed-charge stabilization, even at every charge separately, consequently does not prove uniform central concentration.

The same examples show how a finite verification horizon can be misleading. With $k$ disjoint volumes and $s$ spectators, the first cohomology is at degree $k$, has dimension $q^k$, and lies outside the lower window whenever $kq+s>2k+q$. Taking $k$ arbitrarily large preserves exactness through any prescribed fixed lower degree while retaining a later failure. These are actual principal complexes; their special nature means they do not contradict generic RC.

## Remaining scope

The new conclusions are the explicit zero-quotient bound (2), the surjective projection of the bad locus (7), and the incompatibility (8)–(9) with ordinary FI finite generation, together with their exact quantifiers. None is a missing determinant restatement. They rule out three strong monotonicity or finiteness premises that might otherwise be used to turn finite evidence into a universal theorem.

They leave open generic quotient control, a new invariant that records the actual extension action in (1), and polynomial-functor or representation methods applied to a different structured object. No successful cofinal construction, generic counterexample, or new concentration dimension is established.

The current `work/upstream-map.md`, `README.md`, and accepted result through item 52 were read for scope. The accepted short range and even-dimensional index fact are used only to interpret (3) and the fixed-RC sentence following (6); all new algebraic statements are proved above. The existing BGG/global-structure source and first-failure generator-gap source were read to avoid repackaging their earlier transfer and free-flag obstructions. Fresh independent whole-source review remains required before promotion.
