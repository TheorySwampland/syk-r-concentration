# Primitive exclusion from a two-step symplectic injection

Date: 2026-10-27. Author: Lacia research team.

Status: a new uniform full-map injection, awaiting independent review. It excludes the entire symplectic-multiple sector from the residual endpoint source kernel. The remaining primitive source and its alternating Schur pairing are not shown to have bounded nullity.

The unit entry was reread in full. No finite \((q,N)\) instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

## Statement

Let \(p\ge3\) be odd, let \(H\) have dimension \(3p+1\), and let \(\omega\in\Lambda^2H\) be symplectic.

**Theorem.** For fixed \(\omega\), a generic actual coefficient \(\beta\in\Lambda^pH\) makes

\[
\boxed{
\omega^2\beta:\Lambda^{p-2}H\longrightarrow\Lambda^{2p+2}H
\quad\text{injective}.
}
\tag{1}
\]

Writing

\[
\theta_p=
\frac{(p-1)(3p+2)}{(2p+2)(2p+3)}<\frac34,
\]

the bad coefficient locus has codimension at least

\[
(1-\theta_p)\binom{2p-1}{p}+1.
\tag{2}
\]

For every odd \(p\ge7\), one nonempty Zariski open subset of \(\Lambda^pH\) satisfies (1) simultaneously for every symplectic \(\omega\).

In particular, on the intersection with the rectangular-injection open from [the symplectic endpoint algebra](alternating-endpoint-symplectic-quadratic-presentation.md), the residual source space

\[
K_{\beta,\omega}
=\ker\bigl(\omega\beta:\Lambda^pH\to\Lambda^{2p+2}H\bigr)
\]

has dimension

\[
\binom{3p+1}{p}-\binom{3p+1}{p-1}
\]

and satisfies

\[
\boxed{K_{\beta,\omega}\cap\omega\Lambda^{p-2}H=0.}
\tag{3}
\]

Consequently its projection to the primitive quotient

\[
\Lambda^pH/\omega\Lambda^{p-2}H\cong P_H^p
\]

is injective. For odd \(p\ge7\), the same generic \(\beta\) has these properties for every symplectic \(\omega\).

## Actual tensor

Put

\[
X=\Lambda^pH,
\qquad Z=\Lambda^{p-2}H,
\qquad Y=\Lambda^{p-1}H,
\]

and write their dimensions as \(b,d,c\), respectively. The multiplication in (1), paired with \(Y\), is the actual tensor

\[
T(\beta,z,y)=\int_H\omega^2\beta z y.
\tag{4}
\]

Let \(p=2m+1\), so the symplectic rank is \(h=3m+2\). Its primitive decompositions are

\[
\begin{aligned}
X_i&=L^iP_H^{p-2i},&&0\le i\le m,\\
Z_k&=L^kP_H^{p-2-2k},&&0\le k\le m-1,\\
Y_j&=L^jP_H^{p-1-2j},&&0\le j\le m,
\end{aligned}
\tag{5}
\]

where \(L=\omega\wedge-\). In particular, \(Z_k\) and \(X_{k+1}\) are isomorphic primitive representations and have the same dimension.

Two sets of actual tensor blocks suffice for balancing:

\[
\begin{aligned}
X_0\otimes Z_k\otimes Y_0&\quad\text{for every }k,\\
X_i\otimes Z_{i-1}\otimes Y_j&\quad\text{for }1\le i\le m,
\quad j\ge f(i):=\max(0,2i-m-1).
\end{aligned}
\tag{6}
\]

Every block in (6) is nonzero. For the second line, its primitive degrees and its total Lefschetz power are exactly those of the nonzero diagonal block used in the earlier rectangular theorem.

For the first line, the primitive degrees are \(p,p-2-2k,p-1\). Choose disjoint sets of symplectic pair indices \(A,B,C\) with

\[
|A|=m-k,\qquad |B|=m+1+k,\qquad |C|=m-1-k.
\]

The primitive forms

\[
e_Ae_B,\qquad f_Ae_C,\qquad f_Bf_C
\]

have precisely those degrees. Their product fills \(3m-k\) pair planes, and the remaining \(2+k\) pair factors are supplied by the actual total Lefschetz power in (4). The resulting top product is nonzero.

## A simultaneous transport coupling

Use the desired normalized primitive-block dimensions

\[
\mu_i=\frac{\dim X_i}{b},
\qquad
\xi_k=\frac{\dim Z_k}{d},
\qquad
\nu_j=\frac{\dim Y_j}{c}.
\tag{7}
\]

The leading primitive fractions satisfy

\[
\nu_0>\mu_0.
\tag{8}
\]

Indeed,

\[
\mu_0=1-\frac{\binom{3p+1}{p-2}}{\binom{3p+1}{p}},
\qquad
\nu_0=1-\frac{\binom{3p+1}{p-3}}{\binom{3p+1}{p-1}},
\]

and the ratio \(\binom{N}{k-2}/\binom{N}{k}\) is strictly increasing in \(k\) in the range in use.

First assign mass \(\mu_0\xi_k\) to the actual block \((X_0,Z_k,Y_0)\) for every \(k\). This fills the entire \(X_0\) margin and uses \(\mu_0\) of the \(Y_0\) margin. The remaining \(Y\) masses are

\[
\nu'_0=\nu_0-\mu_0>0,
\qquad \nu'_j=\nu_j\quad(j\ge1).
\]

For each \(i\ge1\), assign its remaining \(X_i\) mass only to \(Z_{i-1}\), through the second line of (6). The total remaining mass in that row is \(\mu_i\). Since

\[
\mu_i=\frac db\,\xi_{i-1},
\qquad \mu_0+\frac db=1,
\]

this will also fill every \(Z_k\) margin exactly.

It remains to transport the row masses \(\mu_i\), \(1\le i\le m\), to the column masses \(\nu'_j\), using \(j\ge f(i)\). All required tail inequalities are strict. For \(1\le J\le m\), their two sides are

\[
\sum_{i:f(i)\ge J}\mu_i
=\frac{\binom{2h}{p-2I_J}}{\binom{2h}{p}},
\qquad
\sum_{j\ge J}\nu'_j
=\frac{\binom{2h}{p-1-2J}}{\binom{2h}{p-1}},
\]

where \(I_J=\lceil(J+m+1)/2\rceil\). For \(J\le m-1\), \(I_J\ge J+1\), making the first numerator smaller and its denominator larger. For \(J=m\), the first tail is zero. At \(J=0\), the two total masses agree.

The nested-neighborhood transport argument from the rectangular theorem therefore gives positive weights on every allowed remaining edge. Together with the first assignment, all blocks in (6) have strictly positive mass and the three margins are exactly (7).

This supported coupling has full affine dimension in the three-slot margin space. Differences between the first-line blocks vary the \(Z\) coordinate; the blocks with \(i=1\) in the second line meet every \(Y_j\), so they vary all \(Y\) coordinates; comparing the second-line blocks with the corresponding first-line blocks then varies all \(X\) coordinates. These supply all dimensions allowed by the three total-mass constraints.

Consequently the desired margins lie in the interior of the full actual tensor support polytope. Applying the finite-dimensional convex norm-minimization argument from the rectangular theorem gives positive invariant metrics for which the three Gram operators are scalar on the whole slots, with normalized scalars \(1/b,1/d,1/c\). This balances the complete tensor (4), including every actual block outside (6); no coefficient block is discarded or independently replaced.

## Rank-stratum bound

For a source vector \(z\in Z\), let \(M_z:X\to Y^*\) be the slice of (4). On a smooth affine rank-\(r\) stratum \(S\subseteq Z\), differentiation of kernel sections makes the tensor vanish on the tangent space times the right and left kernel. The three-slot projection argument with the balanced Gram operators gives

\[
\frac{\dim S}{d}+\frac{b-r}{b}+\frac{c-r}{c}\le2.
\]

Thus

\[
\dim S\le d\left(\frac1b+\frac1c\right)r
=\theta_p r,
\tag{9}
\]

where adjacent binomial ratios give exactly

\[
\theta_p
=\frac{p(p-1)}{(2p+2)(2p+3)}
+\frac{p-1}{2p+3}
=\frac{(p-1)(3p+2)}{(2p+2)(2p+3)}<\frac34.
\]

The coefficient \(\omega^2z\) is nonzero for every \(z\ne0\), by ambient symplectic Lefschetz injection in degree \(p-2\). Its degree is \(p+2\). The leading-monomial multiplication bound therefore gives

\[
\operatorname{rank}M_z\ge\binom{(3p+1)-(p+2)}p
=\binom{2p-1}{p}.
\tag{10}
\]

Projectivize the source rank strata. A rank-\(r\) slice imposes \(r\) independent linear conditions on the actual coefficient \(\beta\in X\). Equations (9)--(10) bound the bad-pair incidence and give the codimension (2). Projection over \(\mathbb PZ\) is closed, so its complement is a nonempty coefficient open. This proves (1).

## Every symplectic form

The fixed-form codimension is uniform under linear changes of basis. Since \(\theta_p<3/4\), (2) is strictly larger than

\[
\frac14\binom{2p-1}{p}+1
=\frac18\binom{2p}{p}+1.
\]

For \(p\ge7\), this is at least \(\operatorname{Cat}_p+1\). The scalar inequality \(\operatorname{Cat}_p>\binom{3p+1}{2}\), proved by the successive-ratio argument in the rectangular theorem, absorbs the entire projective symplectic-form parameter space. The closure of the union of bad coefficient loci over all symplectic forms is therefore proper. This proves the simultaneous assertion.

## Effect on the residual Schur source

If \(x\in K_{\beta,\omega}\cap\omega\Lambda^{p-2}H\), write \(x=\omega z\). Then

\[
0=\omega\beta x=\omega^2\beta z.
\]

Injection (1) gives \(z=0\), proving (3). The dimension assertion follows from the previous rectangular injection, whose transpose is the surjective map defining \(K_{\beta,\omega}\).

This identifies \(K_{\beta,\omega}\) with a subspace of \(P_H^p\), while retaining its actual dependence on \(\beta\) and \(\omega\). It does not identify it with a generic primitive subspace. The residual endpoint form still uses the actual products \(\int_H\omega\alpha x x'\) on this moving subspace. No nondegeneracy or bounded-corank conclusion for that form is proved here.
