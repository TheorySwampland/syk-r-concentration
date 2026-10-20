# Rank-locus obstruction and the independent primary plane

Date: 2026-10-20. Author: Lacia research team.

Status: new exploratory deduction, not independently reviewed. This note continues [the two-variable incidence theorem](uniform-wall-bootstrap.md). Its quantitative transfer and odd-dimensional raw-kernel targets remain unchanged. The unrestricted rank-locus condition proposed there cannot hold along the whole even-dimensional induction chain: for every odd \(q\ge5\), a dimension obstruction already appears at the second seed, \(n=3q+3\). This is an obstruction to that sufficient criterion, not to RC or to the actual two-variable extension.

A refined sufficient criterion below removes the component over dependent primary coefficients. It tests only classes whose annihilator contains an independent primary plane. No claim that the remaining physical rank-locus bounds hold is made.

The unit [entry](../ENTRY.md) was read in full. Existing cohomology and correction results are used at their accepted status; no independent proof review or exterior multiplication computation was performed. The table uses only integer binomial arithmetic.

## Universal coefficient budget

Let \(q\ge3\) be odd, let \(n=2p+q-1\) be even, and fix \(\beta\in\Lambda^q\mathbb C^n\) with

\[
H_\beta^j=0\qquad(j<p).
\tag{1}
\]

Duality makes its full support lie in \([p,p+q-1]\), so its bottom dimension

\[
h=h_\beta^p
\]

is fixed by the residue Euler index. It cannot be reduced by choosing a better coefficient satisfying the same lower gap.

Write

\[
M_1=\binom n{q-1},\qquad M_2=\binom n{q-2}.
\]

The actual action ranks

\[
\sigma_1(a)
=\operatorname{rank}(A\mapsto[Aa]),\qquad
\sigma_2(a)
=\operatorname{rank}(D\mapsto[Da])
\]

always satisfy

\[
\sigma_1(a)\le M_1,\qquad \sigma_2(a)\le M_2.
\tag{2}
\]

Consequently the rank locus \(\Sigma_{M_1,M_2}\) from [the preceding note](uniform-wall-bootstrap.md#rank-locus-version) is all of \(\mathbb P(H_\beta^p)\). Its sufficient condition

\[
\dim\Sigma_{u,v}<2u+v
\tag{3}
\]

is therefore impossible whenever

\[
h-1\ge2M_1+M_2.
\tag{4}
\]

This obstruction uses only the actual dimensions of the coefficient spaces. No generic independent matrix model is involved.

There is a sharper bound for a concise coefficient. Put

\[
J_\beta=\{\iota_\xi\beta:\xi\in(\mathbb C^n)^*\}
\subset\Lambda^{q-1}\mathbb C^n.
\]

For a cycle \(a\), contraction of \(\beta a=0\) gives

\[
(\iota_\xi\beta)a=\beta\,\iota_\xi a.
\tag{5}
\]

Thus \(J_\beta\) acts trivially on all cohomology. If \(\dim J_\beta=n\), then

\[
\sigma_1(a)\le M_1-n,\qquad
\Sigma_{M_1-n,M_2}=\mathbb P(H_\beta^p),
\]

and (3) already fails when

\[
h-1\ge2(M_1-n)+M_2.
\tag{6}
\]

Concision is generic at all dimensions used here. The nonconcise forms are supported on some hyperplane, and their incidence has dimension at most

\[
\binom{n-1}{q}+n-1
<\binom nq
\qquad(n\ge q+3).
\]

The difference is \(\binom{n-1}{q-1}-(n-1)>0\). Thus a generic coefficient has \(\dim J_\beta=n\). The weaker obstruction (4), which will suffice below, needs no concision assumption.

## Exact obstruction at the second step

At the first even seed

\[
n_0=3q+1,\qquad p_0=q+1,
\]

the Euler index is

\[
h_0
=\binom{n_0}{q+1}-\binom{n_0}{q}-3q
=2\binom{n_0}{q-1}-(n_0-1).
\tag{7}
\]

Hence the excess over the sharper budget is exactly

\[
(h_0-1)
-\left[2\!\left(\binom{n_0}{q-1}-n_0\right)
+\binom{n_0}{q-2}\right]
=n_0-\binom{n_0}{q-2}.
\tag{8}
\]

For \(q=3\), this is zero: the unrestricted criterion has an unavoidable equality obstruction already at the seed \(n_0=10\). For every odd \(q\ge5\), it is negative. Thus this particular dimension obstruction does not exclude the first step \(3q+1\to3q+3\) at those orders. Whether the smaller rank loci satisfy (3) there remains unresolved.

Now take the next even seed

\[
n=3q+3,\qquad p=q+2.
\]

If it has the lower gap (1), its bottom Euler index is

\[
h
=\binom n{q+2}-\binom n{q+1}-\binom n2+n.
\tag{9}
\]

The four residue degrees are \(2,q+2,2q+2,3q+2\). Put \(M=\binom n{q-1}\). Direct binomial ratios give

\[
\binom n{q+2}-\binom n{q+1}
=\frac{2(2q+3)}{q+1}\,M,
\qquad
\binom n{q-2}=\frac{q-1}{2q+5}\,M.
\tag{10}
\]

Subtracting even the larger, unquotiented coefficient budget gives

\[
\begin{aligned}
h-1-(2M_1+M_2)
={}&
\left(2+\frac2{q+1}-\frac{q-1}{2q+5}\right)M
-\binom n2+n-1.
\end{aligned}
\tag{11}
\]

The coefficient of \(M\) is strictly greater than \(3/2\). Since \(q\ge3\) and \(n=3q+3\), unimodality gives \(M\ge\binom n2\). Therefore

\[
h-1-(2M_1+M_2)
>\frac12\binom n2+n-1>0.
\tag{12}
\]

This proves:

\[
\boxed{\quad
\text{For every odd }q\ge3,\text{ condition (3) is impossible at }
(n,p)=(3q+3,q+2)
\text{ for every }\beta\text{ satisfying (1).}
\quad}
\tag{13}
\]

In particular, even if (3) proves the first missing step \(3q+1\to3q+3\), it cannot then prove the next step \(3q+3\to3q+5\). The claimed all-step hypothesis in the preceding note is unattainable. This does not affect that note's quantitative transfer, its conditional raw-kernel targets, or the logical sufficiency of (3) at a parameter where it holds.

The following exact values use the sharper budget

\[
G(n,q)=2\!\left(\binom n{q-1}-n\right)+\binom n{q-2}
\]

on the generic concise locus.

| \(q\) | First obstructed seed \(n\), starting at \(3q+1\) | Bottom degree \(p\) | Forced \(h\) | \(G(n,q)\) | \(h-1-G(n,q)\) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 10 | 4 | 81 | 80 | 0 |
| 5 | 18 | 7 | 13125 | 6900 | 6224 |
| 7 | 24 | 9 | 571781 | 311648 | 260132 |
| 9 | 30 | 11 | 24581880 | 13741590 | 10840289 |
| 11 | 36 | 13 | 1059111306 | 602516920 | 456594385 |
| 13 | 42 | 15 | 45812197717 | 26396795068 | 19415402648 |

For odd \(q\ge5\), the first row of the chain \(n=3q+1\) has negative excess by (8), and the immediately following row \(n=3q+3\) has positive excess by (12). Thus these thresholds do not rely on an asymptotic estimate or a search over large dimensions.

## Actual success despite failure of the test

The septic example is an actual exterior-algebra demonstration that (3) is only sufficient. The accepted [coverage table](upstream-synthesis.md#main-result) includes RC at both \(n=24\) and \(N=26\). At the seed \(n=24,p=9\), (13) shows that (3) fails for every coefficient with the required lower gap. Nevertheless generic actual extensions

\[
F=\beta+xA+yB+xyD
\]

on 26 variables do satisfy RC.

To make the genericity statement precise, restriction onto the first 24 variables identifies the full coefficient space in dimension 26 with

\[
\Lambda^7\mathbb C^{24}
\oplus(\Lambda^6\mathbb C^{24})^{\oplus2}
\oplus\Lambda^5\mathbb C^{24}.
\]

The accepted RC open on 26 variables intersects the preimage of the accepted RC open on 24 variables. Its projection contains a nonempty open of \(\beta\)'s; for such a \(\beta\), its fiber is a nonempty open of actual triples \((A,B,D)\). Thus the successful extensions and the unavoidable failure of (3) concern the same physical coefficient family. The analogous cubic \(10\to12\) example realizes the equality obstruction in (8).

The dimension count fails because large parts of the bad incidence can lie over exceptional coefficient choices. For example, \(A=B=D=0\) leaves every class untouched; all contraction directions in (5) create additional primary degeneracies. Large projective class fibers above such choices increase the dimension of the total incidence without forcing its projection to dominate the coefficient space. Criterion (3) discards that distinction.

## Independent primary plane

There is a concrete refinement that removes one such exceptional part. Continue with fixed \(\beta\) satisfying (1), and choose a vector-space complement

\[
\Lambda^{q-1}\mathbb C^n=J_\beta\oplus\mathcal A_0,
\qquad m_0=\dim\mathcal A_0.
\tag{14}
\]

Equation (5) means that the primary action ranks computed on \(\mathcal A_0\) are exactly the original \(\sigma_1\). Assume \(m_0\ge2\), and restrict \(A,B\) to the nonempty open set of linearly independent ordered pairs in \(\mathcal A_0\). This is independence modulo the universal contraction directions.

For fixed \(a\), let

\[
L_a=\ker\!\left(\mathcal A_0\to H_\beta^{p+q-1},
\ A\mapsto[Aa]\right).
\]

If \(u=\sigma_1(a)\), then \(\dim L_a=m_0-u\). There is no allowed primary pair killing \(a\) unless

\[
u\le m_0-2.
\tag{15}
\]

If (15) holds, the independent ordered pairs in \(L_a\) have dimension \(2(m_0-u)\). Their codimension in the independent-pair parameter space is exactly \(2u\).

It follows that the following strictly more selective test is sufficient:

\[
\boxed{\quad
\dim\Sigma_{u,v}<2u+v
\quad\text{for every nonempty }\Sigma_{u,v}
\text{ with }0\le u\le m_0-2
\quad\Longrightarrow\quad
H_F^p=0\text{ for generic allowed }(A,B,D).
\quad}
\tag{16}
\]

Here \(v\) ranges over the possible secondary ranks, and \(D\) ranges over the full physical space \(\Lambda^{q-2}\mathbb C^n\).

For proof, stratify classes by their exact pair \((u,v)\). Strata with \(u\ge m_0-1\) have no bad incidence over an independent primary pair. On every other stratum, the primary equations have codimension \(2u\) as just proved. After those equations, the canonical secondary map is the actual affine family

\[
a\longmapsto[Da+Ac-Bb].
\]

For each fixed class and primary pair, its zero condition either is inconsistent or has codimension \(v\) in the \(D\)-space. Thus the bad incidence over that stratum has dimension at most

\[
2m_0+M_2+\dim\Sigma_{u,v}-2u-v.
\]

Under (16), this is smaller than the parameter-space dimension. The incidence is closed relative to the independent-pair open times the projective class space, by the same actual primitive-lifting construction as in the preceding note. Its projection is therefore a proper closed subset of that open parameter space. This supplies one simultaneous actual choice of \(A,B,D\), and cohomology semicontinuity gives a full-coefficient open.

The restriction to \(\mathcal A_0\) loses no ability to construct a physical witness. In addition, the accepted [shear formula](induction-route.md#shear-direction) explains its geometric meaning: subtracting contraction components from \(A,B\) changes \(D\) by a specified affine expression and corresponds to a linear change of the ambient variables. The secondary correction in (16) is retained throughout; no independent entries replace it.

The inevitable full locus \(\Sigma_{m_0,M_2}=\mathbb P(H)\), responsible for the previous budget obstruction, is absent from this test. Classes of primary rank \(m_0\) have only contraction directions in their primary annihilator; classes of rank \(m_0-1\) have only one additional direction. Neither permits an independent primary plane modulo \(J_\beta\).

This is not a proof that (16) holds physically. Its remaining loci consist of nonboundary classes with at least two independent annihilating primary coefficient directions beyond the universal contractions. If those loci are themselves large, their incidence may still need a further analysis of which primary planes occur. The total dimension of a class locus can again overcount families lying above a proper set of primary planes.

## Scope for continuation

The unrestricted rank-locus test cannot provide a universal induction. Its failure already occurs at known septic and cubic RC parameters, so it is a limitation of the counting argument rather than evidence against concentration.

The first even step \(n=3q+1\to3q+3\), for odd \(q\ge7\), remains unresolved by this investigation. Its largest-rank dimension budget is compatible with both tests, but no sufficient bound for its smaller physical rank loci has been established.

The refined test (16) isolates a more useful target: control the class loci admitting an independent annihilating primary plane, or directly control the image of those planes in \(\operatorname{Gr}(2,\mathcal A_0)\). Such a bound must retain whether a component dominates the actual coefficient parameter space. The original uniform action lower bounds alone provide neither this image control nor the required class-locus dimension bounds.
