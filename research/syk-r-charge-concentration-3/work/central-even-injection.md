# Central even injection

Date: 2026-10-28. Status: the generic injection, stronger preimage theorem, and universal polynomial injection below have complete algebraic proofs; independent review remains pending. They do not prove the full RC proposition or the remaining odd-dimensional matrix injection.

The unit [entry](../ENTRY.md) was reread in full during this continuation. This proof concerns the actual exterior differential and a fixed even multiplier. It uses no finite $(q,N)$ rank calculation or enumeration.

## Theorem

Let $q\ge5$ be odd, let $\dim W=2q+3$, and fix a maximal-rank two-form $\beta\in\Lambda^2W$. Then a nonempty Zariski-open subset of $\eta\in\Lambda^qW$ satisfies

$$
\boxed{
\beta\wedge-:H_\eta^q(W)\longrightarrow H_\eta^{q+2}(W)
\text{ is injective}.}
\tag{1}
$$

In fact, the same open set satisfies the stronger preimage identity

$$
\boxed{
\{b\in\Lambda^2W:\eta\wedge b\in
\beta\wedge\Lambda^qW\}
=\mathbb C\beta.}
\tag{2}
$$

Consequently $(\eta\wedge\Lambda^2W)\cap(\beta\wedge\Lambda^qW)=\mathbb C(\beta\wedge\eta)$. Thus this result controls a single fixed multiplier on every class simultaneously. It is stronger than saying that no fixed nonzero class is killed by all even multipliers.

## Primitive quotient

Put $n=q+1\ge6$ and choose

$$
W=\mathbb Cz\oplus Z,\qquad
\dim Z=2n,\qquad
\beta=\omega\in\Lambda^2Z
$$

with $\omega$ nondegenerate. Write $L=\omega\wedge-$ and let $\Lambda$ be its symplectic contraction. For $k\le n$, put

$$
P^kZ=\ker(\Lambda:\Lambda^kZ\longrightarrow\Lambda^{k-2}Z).
$$

We use the elementary symplectic Lefschetz decomposition and the fact that $P^2Z$ is the irreducible symplectic representation with highest vector $e_1e_2$. A source for these standard facts is [Goodman, *Classical Groups, Representations, and Invariants*, Theorem 16.3 and Corollaries 16.4–16.5](https://sites.math.rutgers.edu/~goodman/pub/hklect.pdf), pp. 80–81. The rank computations needed here are proved below.

The map $L:\Lambda^{n-1}Z\to\Lambda^{n+1}Z$ is an isomorphism, while $L:\Lambda^{n-2}Z\to\Lambda^nZ$ is injective. Consequently

$$
\Lambda^{q+2}W/(\omega\wedge\Lambda^qW)
\cong z\wedge P^nZ.
\tag{3}
$$

Let $\pi:\Lambda^nZ\to P^nZ$ be primitive projection and write

$$
\eta=\eta_0+z\wedge\eta_1,
\quad
\eta_0\in\Lambda^{n-1}Z,
\quad
\eta_1\in\Lambda^{n-2}Z.
$$

Every class of $\Lambda^2W/\mathbb C\omega$ has a unique representative $a+z\wedge v$, with $a\in P^2Z$ and $v\in Z$. Since $q$ is odd,

$$
\eta\wedge(a+zv)
=\eta_0a+z(\eta_1a-\eta_0v).
$$

Under (3), multiplication by $\eta$ on this quotient is therefore exactly

$$
F_{\eta_0,\eta_1}:P^2Z\oplus Z\longrightarrow P^nZ,
\qquad
F_{\eta_0,\eta_1}(a,v)=\pi(\eta_1a-\eta_0v).
\tag{4}
$$

Injectivity of (4) is equivalent to the stronger preimage statement (2). It is sufficient for the cohomological injection (1); no converse implication from (1) alone is used.

## Minimum rank for a primitive two-vector

For $0\ne a\in P^2Z$, consider

$$
T_a:\Lambda^{n-2}Z\longrightarrow P^nZ,
\qquad
x\longmapsto\pi(ax).
$$

Define

$$
r_n=\binom{2n-2}{n-2}-\binom{2n-2}{n-4}.
\tag{5}
$$

**Lemma.** Every nonzero $a$ satisfies $\operatorname{rank}T_a\ge r_n$, with equality at the highest isotropic vector $a=e_1e_2$.

**Reduction to the highest vector.** Each locus $\{\operatorname{rank}T_a\le R\}$ is closed and symplectic-group invariant in $\mathbb P(P^2Z)$. Any nonempty such locus contains a Borel-fixed point. Since $P^2Z$ is irreducible, its unique Borel-fixed line is the highest line $[e_1e_2]$. Therefore its rank is no larger than that of any other nonzero $a$.

**Exact highest-vector rank.** Choose a symplectic basis and split

$$
Z=\langle e_1,e_2,f_1,f_2\rangle\oplus X,
\qquad
\dim X=2n-4.
$$

Use a compatible Hermitian product making this basis orthonormal, so primitive projection is orthogonal and $T_{e_1e_2}^*$ extracts the $e_1e_2$ coefficient from a primitive $n$-form. Set

$$
m=n-2,\qquad
Y=\langle f_1,f_2\rangle\oplus X.
$$

Write an $n$-form as

$$
u=u_0+e_1u_1+e_2u_2+e_1e_2y,
\qquad
u_i\in\Lambda Y,\quad y\in\Lambda^mY.
$$

The $e_1e_2$ coefficient of $\Lambda u=0$ is $\Lambda_Xy=0$. Thus extraction has image contained in

$$
K_X=\ker(\Lambda_X:\Lambda^mY\longrightarrow\Lambda^{m-2}Y).
\tag{6}
$$

The reverse inclusion has an explicit primitive correction. Decompose any $y\in K_X$ as

$$
y=y_{00}+f_1y_{10}+f_2y_{01}+f_1f_2y_{11}.
$$

Each $y_{ij}$ is primitive on $X$ and has degree $m-i-j$. With $L_X=\omega_X\wedge-$, define

$$
\begin{aligned}
u_1&=-L_Xy_{01}+\tfrac12 f_1L_Xy_{11},\\
u_2&=L_Xy_{10}+\tfrac12 f_2L_Xy_{11},\\
u_0&=-\tfrac12L_X^2y_{11}.
\end{aligned}
\tag{7}
$$

Then $u=e_1e_2y+e_1u_1+e_2u_2+u_0$ is primitive. Indeed, with $c_i=\iota_{f_i^*}$, the component equations are

$$
\Lambda_Xy=0,\qquad
\Lambda_Xu_1=-c_2y,\qquad
\Lambda_Xu_2=c_1y,\qquad
\Lambda_Xu_0=-c_1u_1-c_2u_2.
$$

They follow from
$\Lambda_XL_Xy_{01}=y_{01}$,
$\Lambda_XL_Xy_{10}=y_{10}$,
$\Lambda_XL_Xy_{11}=2y_{11}$, and
$\Lambda_XL_X^2y_{11}=2L_Xy_{11}$.
Thus extraction is onto (6).

Finally $\Lambda_X:\Lambda^mY\to\Lambda^{m-2}Y$ is surjective. Decomposing by the number $h=0,1,2$ of $f$ factors reduces this to
$\Lambda_X:\Lambda^{m-h}X\to\Lambda^{m-h-2}X$, which is surjective by the Lefschetz decomposition. Therefore

$$
\dim K_X=\binom{2m+2}{m}-\binom{2m+2}{m-2}=r_n.
$$

This proves the lemma, including the exact rank and not only a lower bound.

## Rank for a vector

For $0\ne v\in Z$, let

$$
U_v:\Lambda^{n-1}Z\longrightarrow P^nZ,
\qquad y\longmapsto\pi(yv).
$$

The symplectic group is transitive on nonzero vectors up to scale, so take $v=e_1$ and split
$Z=\langle e_1,f_1\rangle\oplus X$ with $\dim X=2n-2$.
The adjoint extracts the $e_1$ coefficient from a primitive $n$-form. Its image is

$$
\ker\bigl(\Lambda_X:
\Lambda^{n-1}(\mathbb Cf_1\oplus X)
\longrightarrow
\Lambda^{n-3}(\mathbb Cf_1\oplus X)\bigr).
$$

To prove surjectivity onto this kernel, write $y=y_0+f_1y_1$ with both terms primitive on $X$. Then

$$
u=e_1y-L_Xy_1
$$

is primitive and extracts to $y$. Contraction on the displayed source is surjective, so

$$
\operatorname{rank}U_v
=s_n:=\binom{2n-1}{n-1}-\binom{2n-1}{n-3}.
\tag{8}
$$

Pascal's identity gives

$$
s_n-r_n=
\binom{2n-2}{n-1}-\binom{2n-2}{n-3}>0.
\tag{9}
$$

## Incidence estimate

Let

$$
E=\Lambda^{n-1}Z\oplus\Lambda^{n-2}Z,
\qquad
B=P^2Z\oplus Z,
\qquad
\dim B=2n^2+n-1.
$$

For a fixed nonzero $(a,v)\in B$, evaluation

$$
E\longrightarrow P^nZ,\qquad
(\eta_0,\eta_1)\longmapsto F_{\eta_0,\eta_1}(a,v)
$$

has rank at least $r_n$. If $a\ne0$, restrict to variation of $\eta_1$ and apply the first rank lemma. If $a=0$, then $v\ne0$ and the second rank lemma gives the larger value $s_n$.

The required strict inequality holds for all $n\ge6$:

$$
\boxed{r_n>2n^2+n-2=\dim\mathbb P(B).}
\tag{10}
$$

For an elementary proof, $r_6=165>76$. The binomial expression (5) gives

$$
\frac{r_{n+1}}{r_n}
=\frac{2n(2n+1)}{(n-1)(n+3)}>3,
$$

because the difference after clearing denominators is $(n-2)^2+5>0$. In contrast,
$2(n+1)^2+(n+1)-2<3(2n^2+n-2)$ for $n\ge2$. Induction proves (10). This base arithmetic verifies a symbolic inequality, not an exterior matrix rank instance.

Consider the incidence

$$
\mathcal I=\{(\eta,[a:v])\in E\times\mathbb P(B):
F_\eta(a,v)=0\}.
$$

Every fiber over $\mathbb P(B)$ has dimension at most $\dim E-r_n$. Hence

$$
\dim\mathcal I\le\dim E-r_n+\dim\mathbb P(B)<\dim E.
$$

Projection to $E$ is closed because $\mathbb P(B)$ is projective. Its complement is therefore a nonempty Zariski-open subset on which $F_\eta$ is injective. This proves (2) uniformly for all odd $q\ge5$.

## Passage to actual cohomology

The ambient multiplication
$\omega:\Lambda^qW\to\Lambda^{q+2}W$
is injective: on the summand $\Lambda^{n-1}Z$ it is the middle Lefschetz isomorphism, and on $z\Lambda^{n-2}Z$ it is injective.

Let $\alpha$ be an actual $\eta$-cycle of degree $q$ whose class is killed by $\omega$. Then

$$
\omega\alpha=\eta b
\qquad\text{for some }b\in\Lambda^2W.
$$

By (2), $b$ has class zero in $\Lambda^2W/\mathbb C\omega$, so $b=c\omega$. Ambient injectivity now gives $\alpha=c\eta$, which is an incoming boundary. This proves (1).

The proof does not infer cohomological injectivity merely from ambient Lefschetz injectivity. The extra incidence theorem establishes precisely the preimage property that excludes boundary preimages. Conversely, an arbitrary element of $\ker F_\eta$ need not yield a cycle after dividing $\eta b$ by $\omega$, so the stronger statement (2) should not be conflated with a necessary condition for (1).

## Injection through degree q

The same open set and the same fixed $\beta$ satisfy

$$
\boxed{
\beta\wedge-:H_\eta^b(W)\longrightarrow H_\eta^{b+2}(W)
\text{ is injective for every }0\le b\le q.}
\tag{11}
$$

Ambient multiplication by $\beta$ is injective in every such degree, by the same Lefschetz decomposition used above. If $b\le q-3$, the target has no incoming $\eta$-boundaries, so a class in the kernel has representative $\alpha$ with $\beta\alpha=0$, hence $\alpha=0$.

For $b=q-2$, a kernel class would satisfy $\beta\alpha=c\eta$. If $c\ne0$, then $\eta z_2\in\beta\Lambda^qW$ for every $z_2\in\Lambda^2W$, and (2) would force every two-form to be a multiple of $\beta$. Thus $c=0$, and ambient injection again gives $\alpha=0$.

For $b=q-1$, write $\beta\alpha=\eta v$ with $v\in W$. Wedge this identity with any $w\in W$ and apply (2); it gives $v\wedge w\in\mathbb C\beta$. If $v\ne0$, choose $w$ independent of $v$. The nonzero decomposable two-form $v\wedge w$ has rank two, whereas $\beta$ has rank $2n\ge12$, a contradiction. Hence $v=0$ and $\alpha=0$. The case $b=q$ is the theorem already proved.

## Universal polynomial injection

There is also an all-coefficient-degree consequence. Let

$$
S_\eta=\operatorname{Sym}((\Lambda^qW)^*),\qquad
P_\beta=\operatorname{Sym}((\Lambda^2W)^*),
$$

and let $\mathcal H_\eta^b$ be the actual universal cohomology over $S_\eta$. Write $\mathcal B$ for the universal two-form. Then

$$
\boxed{
\mathcal B\wedge-:
P_\beta\otimes\mathcal H_\eta^b
\longrightarrow
P_\beta\otimes\mathcal H_\eta^{b+2}
\text{ is injective for }0\le b\le q.}
\tag{12}
$$

This statement allows arbitrary polynomial dependence on both the $\eta$ coefficients and the two-form coefficients.

First, $\mathcal H_\eta^b$ is torsion-free over $S_\eta$ for every $b\le q$. For $b<q$ there is no incoming module, so it is a submodule of a free module. For $b=q$, it is a submodule of
\[
(S_\eta\otimes\Lambda^qW)/S_\eta\eta.
\]
This quotient is torsion-free because the coordinate entries of the universal vector $\eta$ have greatest common divisor one. Explicitly, if $f x=g\eta$, valuation at each irreducible factor of $f$ shows that $f$ divides $g$, so $x$ is itself a polynomial multiple of $\eta$.

Now localize to $K=\operatorname{Frac}S_\eta$. Cohomology commutes with this flat localization. By (11), specialization of the universal two-form map at the one fixed $\beta$ is injective over $K$. Therefore one of its maximal minors is a nonzero polynomial in the two-form coordinates, and the universal map over $K\otimes P_\beta$ is injective. Any kernel in (12) would thus be $S_\eta$-torsion. Its source is torsion-free over $S_\eta$, so that kernel is zero.


## Scope

The chosen $\omega$ was any fixed maximal-rank two-form; all such forms are conjugate under $\mathrm{GL}(W)$. Thus the theorem supplies an actual fixed multiplier that is injective for generic full coefficients $\eta$ in dimension $2q+3$.

It does not assert injection for every special pair $(\eta,\beta)$, nor for higher powers of $\beta$ on every intermediate cohomological degree. In the first-wall application, the remaining odd-dimensional matrix of two-form multipliers can retain a residual kernel even though each indicated central map is injective. That matrix problem and the full all-$q$, all-$N$ RC proposition remain unresolved.
