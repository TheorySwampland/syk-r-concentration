# What the BGG endpoint map loses under pushforward

Date: 2026-10-28. Status: the coefficient-kernel interpretation and the BGG pushforward theorem below are proved; independent review is pending. The actual universal endpoint injection remains open. The result excludes a specific cohomological shortcut and does not supply a generic counterexample.

The [entry](../ENTRY.md) was read in full. This note uses [the actual hyperplane reduction](exterior-bgg-support.md) as setup, without re-reviewing it. It concerns the new full-coefficient endpoint map in [the universal Capelli reduction, equation (37)](universal-capelli-threshold.md#the-all-deficit-obstruction). It does not repeat the inherited quadratic transfer or the coefficient-saturation route.

## Exact endpoint to retain

Let $q\ge3$ be odd and put

$$
n=\dim W=3q+2,\qquad p=q+1,\qquad e=q-1.
\tag{1}
$$

Let $\mathcal Y\in\Lambda^qW\otimes R_1$ and $\mathcal B\in\Lambda^eW\otimes P_1$ be the independently parameterized universal forms, where

$$
R=\operatorname{Sym}((\Lambda^qW)^*),\qquad
P=\operatorname{Sym}((\Lambda^eW)^*).
\tag{2}
$$

For each $k\ge0$, retain the entire actual exterior module

$$
M_k=\bigoplus_r\mathcal H_Y^{k,r}.
\tag{3}
$$

It is finite-dimensional over $\mathbb C$ and retains polynomial $\mathcal Y$-coefficient dependence of degree $k$. Multiplication by a vector in $W$ preserves $k$, so (3) is a graded $\Lambda W$-module.

The inherited universal mapping-cone identity is

$$
\mathcal H_C^{s+k,p}[-s]
\simeq
\ker\left[
\mathcal B:P_s\otimes M_k^p
\longrightarrow P_{s+1}\otimes M_k^{p+e}
\right],
\qquad p+e=2q.
\tag{4}
$$

Here $\mathcal C=\mathcal Y+u\mathcal B$ is the full universal $q$-form on $\mathbb Cu\oplus W$. The use of (4) includes the already proved universal vanishing in physical degree $q$ that removes its left cokernel. No arbitrary matrix replaces the actual even action in (4).

## The coefficient projective space retains every polynomial kernel

Set $Q=\mathbb P(\Lambda^eW)$. For fixed $k$, define the actual kernel sheaf

$$
\mathscr K_k=
\ker\left[
M_k^p\otimes\mathcal O_Q
\xrightarrow{\mathcal B}
M_k^{2q}\otimes\mathcal O_Q(1)
\right].
\tag{5}
$$

Left exactness of global sections gives, for every $s\ge0$,

$$
H^0(Q,\mathscr K_k(s))
=
\ker\left[
P_s\otimes M_k^p
\longrightarrow P_{s+1}\otimes M_k^{2q}
\right].
\tag{6}
$$

Consequently all the maps in (4), for this $k$ and every $s$, are injective if and only if

$$
\mathscr K_k=0.
\tag{7}
$$

One can see the reverse implication without any saturation theorem. The aggregate polynomial kernel is a graded submodule of the free $P$-module $P\otimes M_k^p$. If its sheafification is zero, each element is annihilated by a power of the irrelevant ideal. This is impossible for a nonzero element of a free module over the polynomial domain $P$. Equivalently, the condition is injectivity after passing to the fraction field of $P$; clearing denominators recovers a polynomial kernel whenever a rational one exists.

Thus projectivizing the independent $B$ coefficients does not discard the polynomial dependence allowed in (4). Its unresolved content is the actual kernel sheaf (5). The $s=0$ test only checks $H^0(\mathscr K_k)$; a nonzero kernel can have its first section at a positive twist.

The desired sheaf injection is also weaker than an injection on every fiber. It allows fiber rank drops on a proper closed subset of $Q$. A Chern-class argument that requires the cokernel in (5) to be locally free therefore imposes an additional, unnecessary condition.

## The physical BGG space behaves differently

Let $S=\operatorname{Sym}(W^*)=\mathbb C[z_1,\ldots,z_n]$, with basis $w_1,\ldots,w_n$ of $W$. For any graded exterior module $M$, use the positive-degree linear complex

$$
L(M)^r=S(r)\otimes M^r,
\qquad
\delta=\sum_i z_i m_{w_i},
\tag{8}
$$

and its sheafification $\mathcal L(M)$ on $X=\mathbb P(W)$. This is the explicit BGG construction, with the exterior grading reversed from [Eisenbud–Fløystad–Schreyer, Section 2](https://arxiv.org/pdf/math/0104203v2#page=7).

The variables $z_i$ in (8) are auxiliary physical BGG coordinates. They are separate from both the coefficients of $\mathcal Y$ and the independent coefficients of $\mathcal B$.

An even form $B\in\Lambda^eW$, $e>0$, gives a genuine degree-zero chain map

$$
g_B:L(M)\longrightarrow L(M)[e](-e),
\tag{9}
$$

whose component on $M^r$ is actual multiplication $m_B:M^r\to M^{r+e}$. Since $e$ is even, the cohomological shift introduces no differential sign in (9).

The following theorem describes exactly what is lost on taking BGG cohomology or global pushforwards.

**Theorem.** Let $e>0$ be even. Multiplication by any $B\in\Lambda^eW$ induces zero on every cohomology module of the polynomial BGG complex (8), and hence on every cohomology sheaf of (9). More strongly, for the full universal $\mathcal B$ and $\pi:X\times Q\to Q$, the actual map

$$
\Phi_{\mathcal B}:\mathcal L(M)
\longrightarrow
\mathcal L(M)[e](-e)\boxtimes\mathcal O_Q(1)
\tag{10}
$$

satisfies

$$
\boxed{
\mathbf R\pi_*\bigl(\Phi_{\mathcal B}(t)\bigr)=0
\quad\text{for every integer }t.
}
\tag{11}
$$

The zero in (11) is a zero morphism in the derived category over $Q$, not only a zero map between its cohomology groups. The theorem applies to each actual $M_k$ in (3). It also applies over the full coefficient ring $R$, with the homotopy $R$-linear and preserving every $\mathcal Y$-coefficient degree.

### Explicit homotopy

Write

$$
B=\sum_I b_I w_{i(I)}B'_I,
\qquad \deg B'_I=e-1,
\tag{12}
$$

by choosing one factor of each exterior monomial. Let $\partial_i$ differentiate only the BGG variable $z_i$, and define

$$
h_B=-\sum_I b_I\,\partial_{i(I)}m_{B'_I}.
\tag{13}
$$

The operator $h_B$ raises the physical module degree by $e-1$ and lowers the $S$-coefficient degree by one. It therefore has cohomological degree $-1$ relative to the target complex in (9), and preserves the internal grading required for that homotopy.

Because $e-1$ is odd,

$$
\delta m_{B'_I}=-m_{B'_I}\delta,
\qquad
[\partial_i,\delta]=m_{w_i}.
\tag{14}
$$

It follows directly that

$$
\boxed{\delta h_B+h_B\delta=m_B.}
\tag{15}
$$

This is a linear homotopy over the physical coefficient ring and over $\mathbb C$, but it is not $S$-linear. Equation (15) nevertheless proves that the $S$-linear map (9) induces the zero map on every cohomology module. Sheafification preserves that conclusion for cohomology sheaves.

For (11), use the standard affine cover of $X$. The derivations $\partial_i$ extend to every homogeneous localization $S_{z_{j_0}\cdots z_{j_a}}$ and commute with the localization maps. After taking the homogeneous component corresponding to any twist $t$, (13) is thus defined on every term of the Čech complex. The usual Čech calculation applies because all finite intersections are affine; see [Stacks Project, Section 30.2](https://stacks.math.columbia.edu/tag/01X8).

Give the Čech double complex total differential $\delta+(-1)^r d_{\mathrm{Cech}}$, where $r$ is the physical BGG degree. The homotopy raises $r$ by the odd number $e-1$ and commutes with Čech restriction, so its two Čech cross terms cancel. Equation (15) holds on the total complex.

For universal $\mathcal B$, the coefficients $b_I$ in (13) are the tautological sections of $\mathcal O_Q(1)$. No derivative is taken in them. The total Čech homotopy is therefore $\mathcal O_Q$-linear from source to target, proving (11). If the module is defined over $R$, no derivative is taken in an $R$ coefficient either. This proves the relative and coefficient-preserving assertions without localization in $R$ or a choice of polynomial cohomology representatives.

## Exact consequence for the derived cone

Let

$$
\mathcal F_{\mathcal B}
=\operatorname{Cone}(\Phi_{\mathcal B}).
\tag{16}
$$

Since (10) induces zero on cohomology sheaves, its long exact sequence gives

$$
0\longrightarrow
\mathcal H^{r+e}(\mathcal L(M))(-e)\boxtimes\mathcal O_Q(1)
\longrightarrow\mathcal H^r(\mathcal F_{\mathcal B})
\longrightarrow\mathcal H^{r+1}(\mathcal L(M))
\longrightarrow0.
\tag{17}
$$

The extensions in (17) can retain the multiplier. They are not asserted to split on $X\times Q$.

After every twisted pushforward they do split at the derived-complex level:

$$
\boxed{
\begin{aligned}
\mathbf R\pi_*\bigl(\mathcal F_{\mathcal B}(t)\bigr)
\simeq{}&
\mathbf R\Gamma\bigl(X,\mathcal L(M)(t-e)\bigr)[e]
\otimes\mathcal O_Q(1)\\
&\oplus
\mathbf R\Gamma\bigl(X,\mathcal L(M)(t)\bigr)[1]
\otimes\mathcal O_Q.
\end{aligned}}
\tag{18}
$$

The explicit homotopy supplies this splitting. In particular, these pushed-forward complexes, their cohomology dimensions, and their numerical tables contain no distinction between the endpoint ranks of different $B$ actions. Formula (18) is valid for each actual universal module $M_k$, before specializing $\mathcal Y$ or forgetting any polynomial $B$ dependence.

The cone in (16) is the BGG cone of the actual map on $M_k$. It is not being identified with the full $\Lambda(W\oplus\mathbb Cu)$-module $H_{\mathcal Y+u\mathcal B}$: the hyperplane transfer in the preceding note only supplies a $\Lambda(u)$-linear splitting, not a $\Lambda W$-linear one. Equation (4) is the justified endpoint bridge to that principal differential.

## Why the derived map itself need not vanish

The distinction between a differential-operator homotopy and an $\mathcal O_X$-linear homotopy is essential. It can be seen uniformly, without any finite parameter calculation.

Take an exterior algebra on $W=\mathbb Cu\oplus W'$ and the graded module $M=\Lambda W/(u)=\Lambda W'$. For any nonzero even $B\in\Lambda^eW'$ with $0<e\le\dim W'$, the physical BGG differential is the Koszul differential in the coordinates dual to $W'$. At the projective point $[u]$, its derived fiber has zero differential, whereas the fiber of (9) is the nonzero map $m_B$, already nonzero on $1\in M^0$.

Thus (9) is a nonzero derived morphism: a zero derived morphism would remain zero after derived pullback to $[u]$. Nevertheless (11) and the zero cohomology-sheaf action still hold. This is a general statement about the BGG functor, not a model for generic $H_Y$, and is not used as an RC counterexample.

There is also a direct explanation for where the endpoint information survives in the polynomial complex. At the affine origin $z=0$,

$$
L(M)\otimes_S^{\mathbf L}\mathbb C
=\bigoplus_r M^r[-r]
\quad\text{with zero differential},
\tag{19}
$$

because (8) is a complex of free $S$-modules. The fiber of (9) is literally the family $m_B:M^r\to M^{r+e}$. Its component at $r=p$ is exactly the map in (5). Passing only to BGG cohomology or to the pushforwards (11) loses this map; it is not recovered by observing that those induced maps vanish.

## Boundary of the deduction

The result rigorously excludes the following route: replace the actual endpoint map in (4) by its action on linear BGG cohomology sheaves or on all twisted global BGG cohomology groups, then try to infer its injection from those induced maps or their cone tables. Those induced maps vanish for every multiplier, and the cone pushforwards always have the split form (18). The vanishing is formal and has no genericity content.

The full derived morphism, its extension classes in (17), and the literal coefficient-kernel sheaf (5) remain available. A successful proof must control one of those structures before taking the information-losing pushforward. Nothing here excludes such a finer BGG argument.

The derivative in (13) acts only on auxiliary physical BGG variables. It is unrelated to differentiating a generic cohomology section in the physical $Y$ coefficients and does not invoke Hartogs extension, reflexive hulls, or saturation of polynomial representatives. The inherited [principal quadratic transfer](../../syk-r-charge-concentration-2/work/principal-quadratic-bgg-transfer.md) and [coefficient-saturation limitation](../../syk-r-charge-concentration-2/work/continuation-20261022-saturation.md) therefore remain separate results.

The outstanding endpoint assertion is still $\mathscr K_k=0$ for every $k$ in (5), equivalently the full actual universal $B$-injectivity in (4). No new generic kernel class or proof of that injection has been obtained here.

## Faithfulness before pushforward at a generic coefficient

The full derived morphism retains more than its pushforwards. The following degree bound removes the usual ambiguity from maps factoring through free exterior modules. This section concerns fixed generic actual cohomology modules; it does not impose their support band on the universal coefficient-degree modules $M_k$.

**Proposition.** Let $E=\Lambda W$ with $\dim W=n$, and let $M$ be a finite graded $E$-module supported in $[L,U]$. Suppose

$$
E^{\ge q}M=0,
\qquad 1\le q\le n.
\tag{20}
$$

Every homogeneous $E$-linear map $M\to M$ of degree $a$ that factors through a finite graded free $E$-module is zero if

$$
\boxed{a<n-q+1-(U-L).}
\tag{21}
$$

If the support bounds are selfdual, $U=n-L$, the threshold in (21) is

$$
2L-q+1.
\tag{22}
$$

**Proof.** First,

$$
\operatorname{Ann}_E(E^{\ge q})=E^{\ge n-q+1}.
\tag{23}
$$

The inclusion from right to left is the degree bound. Conversely, if a homogeneous $x\in E^r$ has $r\le n-q$ and is killed by all $q$-forms, it is killed by all $(n-r)$-forms, because products of a $q$-form and an $(n-r-q)$-form span $E^{n-r}$. Nondegeneracy of top-wedge pairing then gives $x=0$.

Consider one free summand $E(-d)$, whose generator has degree $d$, in a factorization

$$
M\xrightarrow{f}E(-d)\xrightarrow{g}M,
\qquad \deg f=0,\quad\deg g=a.
\tag{24}
$$

Any homogeneous factorization can be written this way by incorporating the degree of its first map into the free shift. By (20), the image of $f$ is annihilated by $E^{\ge q}$. If $f$ is nonzero on $M^r$, (23) gives

$$
r-d\ge n-q+1,
\qquad\text{hence}\qquad
d\le U-n+q-1.
\tag{25}
$$

The map $g$ is determined by its value on the free generator. If $g\ne0$, that value belongs to $M^{d+a}$, so

$$
d\ge L-a.
\tag{26}
$$

Equations (25)--(26) are incompatible under (21). Thus at least one map in each free-summand factorization vanishes. Summing over the free summands proves the assertion. Substitution of $U=n-L$ gives (22). $\square$

### Application to actual generic cohomology

For clarity, the annihilation condition needed here follows directly from genericity in the full coefficient space. Choose a point $Y_0$ on the common maximal-rank open for all multiplication maps. Every class of $H_{Y_0}^r$ admits a cycle representative $\alpha(Y)$ regular in a neighborhood of $Y_0$: on this open the cycle spaces form a vector bundle, and a vector in its fiber extends to a local section. For any $D\in\Lambda^qW$, differentiate

$$
Y\wedge\alpha(Y)=0
\tag{27}
$$

in the coefficient direction $D$. At $Y_0$ this gives

$$
D\wedge\alpha(Y_0)
=-Y_0\wedge\partial_D\alpha(Y_0).
\tag{28}
$$

Thus every $q$-form acts by zero on $H_{Y_0}$, and the ideal it generates gives $E^{\ge q}H_{Y_0}=0$.

Intersect this maximal-rank open with the inherited generic lower-gap open where $H_Y^r=0$ for $r\le q$. Top-wedge duality then puts $M=H_Y$ in the band

$$
[L,U]=[q+1,n-q-1].
\tag{29}
$$

The lower-gap input is the same one used in the [first-wall universal reduction](universal-capelli-threshold.md#the-all-deficit-obstruction), together with the inherited lower-degree exactness; it is not a new RC assertion.

At $n=3q+2$, this is $[q+1,2q+1]$, of width $q$. At $n=3q+3$, it is $[q+1,2q+2]$, of width $q+1$. In either case (22) equals $q+3$. In particular,

$$
\boxed{
\text{A degree-}(q-1)\text{ endomorphism of }H_Y
\text{ factoring through graded free }E\text{ is zero.}
}
\tag{30}
$$

In these two bands the conclusion is actually valid for every degree: degrees below $q+3$ are excluded by (21), while a degree at least $q+3$ cannot map the support band to itself at all. This is a fixed-generic-module assertion. The support bound (29) is not asserted for every $M_k$ in (3), whose coefficient-torsion behavior must remain in the universal problem.

### Exact BGG consequence

The needed primary theorem is [Coandă, Theorem 4.4](https://arxiv.org/pdf/0811.3854v5#page=18). It proves that sheafified BGG induces an equivalence from the stable category of finite graded exterior modules to the bounded derived category of coherent sheaves on projective space. Its proof explicitly identifies the kernel on module morphisms as the maps factoring through graded free modules. The paper uses the same positive exterior grading as (8).

Writing $M(a)^r=M^{r+a}$, the proposition therefore gives, whenever (21) holds, an isomorphism

$$
\boxed{
\operatorname{Hom}_E^{a}(M,M)
\xrightarrow{\ \sim\ }
\operatorname{Hom}_{D^b(X)}
\bigl(\mathcal L(M),\mathcal L(M)[a](-a)\bigr).
}
\tag{31}
$$

Here the usual shift sign is included when $a$ is odd; the application $a=q-1$ is even and has exactly the convention in (9).

For fixed generic $Y$ in dimension $3q+2$, (31) applies to the actual multiplication action

$$
\Lambda^{q-1}W\longrightarrow
\operatorname{Hom}_E^{q-1}(H_Y,H_Y).
\tag{32}
$$

Two such actual actions have the same full derived BGG morphism if and only if they are the same graded endomorphism. In particular, a nonzero actual even action cannot disappear by factoring through a projective exterior module. Equation (11) still kills all its twisted pushforwards. The information loss occurs at that pushforward, not at passage to the full derived morphism in this generic degree range.

This faithfulness does not establish injectivity on the endpoint $H_Y^{q+1}$. A nonzero endomorphism can still have a nonzero kernel there. It shows that the complete derived map retains exactly the action whose endpoint rank must be proved, while the cohomology and pushforward shortcuts above do not. No conclusion about the universal sheaves $\mathscr K_k$ is obtained by silently replacing them with fixed generic fibers.
