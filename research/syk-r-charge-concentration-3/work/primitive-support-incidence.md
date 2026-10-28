# Stratified incidence for the full primitive detector

Date: 2026-10-28. Status: the Lagrangian rank estimates and the source-stratum exclusions below are proved. They do not establish injectivity on the complete primitive source. Independent mathematical review remains pending.

The unit [entry](../ENTRY.md) was reread in full. The exact body, degrees, coefficient space, and absence of an additional source restriction were confirmed with the universal-complex lead before estimating. The structural input is the frozen [full primitive detector](pfaffian-all-primitive-detector.md). This branch uses source-stratum dimensions, not the already excluded comparison with the dimension of the entire projective source. No finite parameter rank calculation or enumeration is used.

## The actual incidence problem

Let $q=2r-1$, let $E$ be symplectic of dimension $2r$, and put

$$
Z=E\otimes H,\qquad\dim H=2,\qquad W=Z\oplus\mathbb Cz.
$$

Fix $2\le k\le r-1$ and write

$$
d=k+1,\qquad s=k-1=d-2,\qquad t=2r-s.
\tag{1}
$$

The actual test space $P_s\subset\Lambda^tZ$ is the full s-fold contraction span of the middle common socle $P_0$. The detector for a full coefficient $\eta\in\Lambda^{2r-1}W$ is

$$
\Phi_{\eta,s}:\Lambda^dW\longrightarrow P_s^*,
\qquad
\Phi_{\eta,s}(\gamma)(u)=\operatorname{top}_W(\eta\gamma u).
\tag{2}
$$

For fixed nonzero $\gamma$, its coefficient-evaluation rank is exactly

$$
R_s(\gamma)=\operatorname{rank}\bigl(\gamma:P_s\to\Lambda^{2r+2}W\bigr).
\tag{3}
$$

If $X\subset\mathbb P(\Lambda^dW)$ is a closed source family and $R_s(\gamma)\ge R>\dim X$ for every $[\gamma]\in X$, the incidence

$$
\{(\eta,[\gamma]):[\gamma]\in X,\ \Phi_{\eta,s}(\gamma)=0\}
$$

has dimension at most $\dim\Lambda^{2r-1}W-R+\dim X$. Its projection is closed because $X$ is projective, and has smaller dimension than the full coefficient space. Therefore a nonempty open of full $\eta$ coefficients has no kernel in $X$. This elementary incidence statement is used separately for each source family below.

## Lagrangian contraction subspaces

For every Lagrangian $F\subset E$, the volume of $F\otimes H$ lies in $P_0$: it is a translate of its displayed highest vector. Contracting that volume in all possible s directions gives

$$
\boxed{\Lambda^t(F\otimes H)\subseteq P_s.}
\tag{4}
$$

This concrete subspace is retained throughout. All rank estimates below come from literal exterior multiplication on (4).

**Avoidance lemma.** If $S_0\subset Z$ has dimension at most r, some Lagrangian $F\subset E$ satisfies $(F\otimes H)\cap S_0=0$.

**Proof.** A nonzero tensor $x\in E\otimes H$ spans in E a subspace $T_x$ of dimension one or two, obtained by contraction with $H^*$. Membership $x\in F\otimes H$ is equivalent to $T_x\subset F$. If $T_x$ is not isotropic, no such F exists. If it is isotropic of dimension $j\in\{1,2\}$, the Lagrangians containing it form a copy of $\operatorname{LGr}(r-j,T_x^\perp/T_x)$ and have codimension

$$
\frac{j(2r-j+1)}2\ge r
$$

in $\operatorname{LGr}(r,E)$. The projective parameter space $\mathbb P(S_0)$ has dimension at most $r-1$. Its incidence of bad Lagrangians therefore has dimension strictly below the Lagrangian Grassmannian. A Lagrangian outside its closed projection has the required property. $\square$

For a general subspace $S\subset W$ of dimension v, apply the lemma to an r-dimensional subspace of $S\cap Z$ when its dimension is at least r, or to the whole intersection otherwise. It follows that F can be chosen with

$$
\dim\bigl((F\otimes H)\cap S\bigr)\le\delta,
\qquad \delta=\max(v-r,0).
\tag{5}
$$

The spectator causes no additional intersection because $F\otimes H\subset Z$.

## Rank controlled by actual support

Let $\operatorname{supp}(\gamma)$ be the minimal vector subspace S with $\gamma\in\Lambda^dS$, and put $v=\dim S$. Choose F as in (5), and choose a subspace $F_0\subset F\otimes H$ disjoint from S with dimension at least $2r-\delta$.

Multiplication by the fixed nonzero $\gamma\in\Lambda^dS$ is injective on $\Lambda^tF_0$: it is tensor multiplication by a nonzero vector in the direct-sum exterior decomposition for $S\oplus F_0$. Equation (4) therefore gives

$$
\boxed{
R_s(\gamma)\ge
\binom{2r-\delta}{s-\delta},
\qquad\delta=\max(v-r,0),
}
\tag{6}
$$

whenever $\delta\le s$. A binomial with negative lower entry is interpreted as zero. No decomposability of $\gamma$ is used.

The projective variety of degree-d forms with support dimension at most v has dimension at most

$$
v(4r+1-v)+\binom vd-1.
\tag{7}
$$

Indeed it is the image of the projective bundle with fiber $\mathbb P(\Lambda^dS)$ over $\operatorname{Gr}(v,W)$. Combining (6)--(7) proves the explicit support-stratum criterion

$$
\boxed{
\binom{2r-\max(v-r,0)}{d-2-\max(v-r,0)}
>
v(4r+1-v)+\binom vd-1
\ \Longrightarrow\quad
\ker\Phi_{\eta,s}\text{ has no nonzero form of support at most }v
}
\tag{8}
$$

for a nonempty open of full $\eta$ coefficients. The left side decreases as the support bound increases, so it applies simultaneously to every smaller support dimension.

## A uniform exclusion through two extra support dimensions

The criterion already excludes a nondecomposable source family uniformly across growing compound width.

**Theorem.** Suppose $r\ge8$ and $5\le d\le r$. For generic full $\eta$, no nonzero element of $\ker\Phi_{\eta,d-2}$ has support dimension at most $d+2$.

**Proof.** For $d=5,6$, one has $d+2\le r$ and (6) is at least $\binom{2r}{3}$. For $d\ge7$, one has $\delta\le2$ and

$$
R_s(\gamma)\ge\binom{2r-2}{d-4}\ge\binom{2r-2}{3}.
$$

Thus in every case the common lower bound $\binom{2r-2}{3}$ is valid. The support-variety dimension in (7), for $v=d+2\le r+2$, is at most

$$
(r+2)(3r-1)+\binom{r+2}{2}-1
=\frac{7r^2+13r-4}{2}.
$$

The difference from the rank lower bound is

$$
\binom{2r-2}{3}-\frac{7r^2+13r-4}{2}
=\frac{r^2(8r-57)+13r-12}{6}>0
\qquad(r\ge8).
$$

Incidence proves the result. $\square$

For $d=4$, the same conclusion holds for every $r\ge12$. Here $v\le6\le r$, the rank bound is $\binom{2r}{2}$, and the source dimension is at most $24r-16$. Their difference is

$$
2r^2-25r+16=(r-12)(2r-1)+4>0.
$$

The completed [cubic primitive theorem](pfaffian-second-primitive.md) treats $d=3$ on the whole source for its stated range $q\ge9$. Consequently, for every $r\ge12$, one common nonempty full-coefficient open excludes support dimension at most $k+3$ simultaneously for every $2\le k\le r-1$.

This is a support theorem, not an assertion that every low evaluation rank has small support.

## A rank estimate for secant and common-factor strata

For source families not controlled by small support, use two opposite Lagrangians $F,G\subset E$. Write

$$
W=(F\otimes H)\oplus(G\otimes H)\oplus\mathbb Cz.
$$

Among the nonzero components of $\gamma$, at least one has degree at most $\lfloor d/2\rfloor$ in one of the two Lagrangian halves: otherwise the sum of the two half-degrees would exceed d. Choose that half A and let j be the smallest A degree occurring in $\gamma$. Thus $j\le\lfloor d/2\rfloor$.

A linear functional on the complementary degree-$(d-j)$ factor extracts from that component a nonzero $\alpha\in\Lambda^jA$. On the actual subspace $\Lambda^tA\subset P_s$, the same output projection extracts multiplication by $\alpha$. Every nonzero j-form on a $2r$-space has raw multiplication rank at least $\binom{2r-j}{t}$: choose one nonzero j-set coefficient, restrict input monomials to its complement, and project outputs to those containing the whole chosen set. The selected submatrix is diagonal with that nonzero coefficient.

It follows that

$$
\boxed{
R_s(\gamma)\ge B_{r,d}:=
\binom{2r-\lfloor d/2\rfloor}{\lceil d/2\rceil-2}
\qquad(0\ne\gamma\in\Lambda^dW).
}
\tag{9}
$$

Here $3\le d\le r$ ensures $j\le s$. This estimate is used only against the dimensions of the following proper source families. It is not claimed to exceed the dimension of the full projective source.

Let $\sigma_\ell\operatorname{Gr}(d,W)$ be the $\ell$th Grassmann secant variety, including border points. Its dimension is at most

$$
\ell\bigl[d(4r+1-d)+1\bigr]-1,
$$

by parameterizing $\ell$ decomposable lines and their projective span. Therefore

$$
\boxed{
\ell\bigl[d(4r+1-d)+1\bigr]\le B_{r,d}
\quad\Longrightarrow\quad
\ker\Phi_{\eta,d-2}\cap
\sigma_\ell\operatorname{Gr}(d,W)=\varnothing
}
\tag{10}
$$

on a nonempty generic full-$\eta$ open, where the intersection is projective.

This yields an explicit growing-width range without calculating any finite instance. If $10\le d\le r$, then

$$
B_{r,d}\ge\binom{\lceil3r/2\rceil}{3}\ge\frac{r^3}{4},
\qquad
d(4r+1-d)+1\le4r^2.
$$

Thus every $\ell\le\lfloor r/16\rfloor$ satisfies (10), uniformly for all these d. The exact binomial criterion (10) is stronger; at $d=r$ its numerator is at least $3^{\lceil r/2\rceil-2}$, so it excludes an exponentially growing secant range after division by the quadratic Grassmannian dimension.

There is a complementary common-factor criterion. The family of forms divisible by some decomposable a-form has dimension at most

$$
a(4r+1-a)+\binom{4r+1-a}{d-a}-1,
\tag{11}
$$

by the corresponding projective bundle over $\operatorname{Gr}(a,W)$. Hence comparison of (9) with (11) excludes this family whenever the former is strictly larger. This addresses high-dimensional vector annihilators even when the residual form has large support.

No converse relating evaluation rank, support, or secant rank has been used. In particular, these exclusions do not classify the remaining low-rank locus.

## Remaining source geometry

The complete primitive source still includes forms with support at least $k+4$, outside all secant and common-factor ranges certified by (8), (10), and (11). Their incidence is not controlled here. There is no implication that such a source exists in a generic detector kernel, only that the proved exclusions leave it possible.

The companion [quotient Lefschetz note](primitive-quotient-lefschetz.md) records the exact differential-power annihilator interface and the obstruction to a proposed fourth-quadric specialization. Neither route currently proves the full-width generic detector.

All estimates above retain the actual $P_s$, the full body and spectator, and unrestricted $\eta$. They use no numerical matrix rank, finite parameter enumeration, RESULT edit, or commit.
