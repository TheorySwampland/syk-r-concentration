# A uniform bound on the linear annihilator

Date: 2026-10-20. Author: Lacia research team.

Status: new exploratory proof, not independently reviewed. This note gives a full-coefficient incidence bound for cycles with many simultaneous exterior factors at the first even seed. Combined with the exact intrinsic-annihilator identification in [the linear-annihilator note](uniform-wall-linear-annihilator.md), it bounds the degree-one cohomological annihilator of every nonzero bottom class on one common open. It gives no new RC parameter.

The unit [entry](../ENTRY.md) was read in full. Only integer binomial arithmetic and an explicit polynomial expansion were used; no exterior matrix computation or repeated review of an accepted result was performed.

## Result

Let \(q\ge3\) be odd, \(n=3q+1\), and \(\beta\in\Lambda^q V\), where \(\dim V=n\). For a nonzero class \(a\in H_\beta^{q+1}\), write

\[
L_a=\{v\in V:[va]=0\}.
\]

There is a nonempty open in the full coefficient space, meeting the accepted lower-gap open, on which every nonzero class satisfies

\[
\boxed{\quad
\dim L_a\le
\begin{cases}
3,&q=5,\\[2pt]
(q-1)/2,&q\ge7.
\end{cases}
\quad}
\tag{1}
\]

The result is uniform over classes. In particular it does not assert only that a general class has a small annihilator.

More generally, for \(1\le k\le q+1\), define

\[
\Delta(q,k)=
\binom{2q}{q}
-k(3q+1-k)
-\binom{3q+1-k}{q+1-k}+1.
\tag{2}
\]

If \(\Delta(q,k)>0\), the coefficients admitting any nonzero degree-\(q+1\) cycle divisible by the determinant of a \(k\)-plane form a proper closed subset of codimension at least \(\Delta(q,k)\). Hence, on the lower-gap open, the locus where some nonzero class has \(\dim L_a\ge k\) lies in that same proper closed subset.

| \(q\) | Excluded factor dimension \(k\) | \(\binom{2q}{q}\) | Parameter dimension | Codimension lower bound \(\Delta(q,k)\) |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 4 | 252 | 113 | 139 |
| 7 | 4 | 3432 | 3131 | 301 |
| 9 | 5 | 48620 | 33763 | 14857 |
| 11 | 6 | 705432 | 376907 | 328525 |
| 13 | 7 | 10400600 | 4272278 | 6128322 |
| 15 | 8 | 155117520 | 48903795 | 106213725 |

“Parameter dimension” means \(k(3q+1-k)+\binom{3q+1-k}{q+1-k}-1\). The larger codimension bounds concern the full coefficient space, not the projective class space.

## Coefficient rank of a fixed factor

We first use an elementary exterior-rank fact. For a nonzero form \(\eta\in\Lambda^e W\), with \(\dim W=m\), multiplication has rank

\[
\operatorname{rank}\!\left(
\eta:\Lambda^q W\longrightarrow\Lambda^{q+e}W
\right)
\ge \binom{m-e}{q}.
\tag{3}
\]

Choose an exterior monomial order and let \(x_I\) be the leading monomial of \(\eta\), with \(|I|=e\). For every \(q\)-subset \(J\) disjoint from \(I\), the leading monomial of \(\eta x_J\) is \(x_Ix_J\), up to its nonzero coefficient and sign. These leading monomials are distinct. The corresponding images are therefore independent, giving (3).

This is a bound for the actual exterior multiplication map. No independence of unrelated matrix entries is assumed.

Fix a \(k\)-plane \(L\subset V\), set

\[
W=V/L,\qquad m=n-k,\qquad e=q+1-k,
\]

and take nonzero \(\eta\in\Lambda^e W\). The expression

\[
\alpha=(\det L)\eta
\]

denotes the canonical nonzero \(L\)-divisible element of \(\Lambda^{q+1}V\), up to the choice of a nonzero generator of \(\det L\). It is a \(\beta\)-cycle precisely when

\[
(\beta\bmod L)\eta=0.
\tag{4}
\]

Restriction \(\Lambda^qV\to\Lambda^qW\) is surjective. For the fixed pair \((L,[\eta])\), equation (4) therefore imposes at least

\[
\binom{m-e}{q}=\binom{2q}{q}
\tag{5}
\]

independent linear conditions on the full coefficient \(\beta\). The equality \(m-e=2q\) is the reason the same lower bound works for every factor dimension \(k\).

## Incidence over the factor space

The pairs \((L,[\eta])\) form the projective bundle

\[
\mathbb P(\Lambda^e Q)\longrightarrow\operatorname{Gr}(k,V),
\]

where \(Q\) is the universal quotient. Its dimension is

\[
k(n-k)+\binom{n-k}{q+1-k}-1.
\tag{6}
\]

The incidence defined by (4) is closed in this projective parameter space times the affine full coefficient space. Every coefficient fiber over a parameter pair has codimension at least (5). Consequently its total dimension is at most

\[
\dim\Lambda^qV
+k(n-k)+\binom{n-k}{q+1-k}-1
-\binom{2q}{q}.
\tag{7}
\]

Projection onto the coefficient space is closed because the parameter space is projective. The image therefore has codimension at least \(\Delta(q,k)\) whenever that number is positive.

This excludes cycles themselves, including boundary cycles. To apply it to a cohomological annihilator, use the exact simultaneous-factor statement from [the linear-annihilator note](uniform-wall-linear-annihilator.md): under \(H_\beta^j=0\) for \(j<q+1\), if \(L\subset L_a\), then \(a\) has a representative divisible by \(\det L\). A representative of a nonzero class is nonzero. Thus \(\dim L_a\ge k\) would produce a point of the excluded cycle incidence.

The exclusion open intersects the accepted lower-gap open because both are nonempty opens in the same irreducible full coefficient space. No separate assumption about the cohomology of every moving quotient is made.

## Uniform binomial inequality

At \(q=5,k=4\), formula (2) gives directly

\[
\Delta(5,4)=252-48-66+1=139>0.
\]

For every odd \(q\ge7\), put

\[
q=2r+1,\qquad k=r+1,\qquad r\ge3,
\]

and abbreviate

\[
R_r=\binom{4r+2}{2r+1},\qquad
B_r=\binom{5r+3}{r+1},\qquad
G_r=(r+1)(5r+3).
\]

It suffices to prove \(R_r>B_r+G_r-1\).

The ratio \(R_r/B_r\) is strictly increasing. Indeed,

\[
\frac{R_{r+1}/R_r}{B_{r+1}/B_r}
=
\frac{16(r+2)(4r+3)^2(4r+5)^2}
{(5r+4)(5r+5)(5r+6)(5r+7)(5r+8)}.
\tag{8}
\]

The numerator minus the denominator in (8) equals

\[
971r^5+5826r^4+12457r^3+11738r^2+4600r+480,
\]

which is positive for \(r\ge0\). Therefore, for \(r\ge3\),

\[
\frac{R_r}{B_r}\ge\frac{3432}{3060}=\frac{286}{255}.
\tag{9}
\]

Unimodality also gives \(B_r\ge\binom{5r+3}{4}\). Thus

\[
\begin{aligned}
\frac{B_r}{G_r}
&\ge
\frac{(5r+2)(5r+1)(5r)}{24(r+1)}
\\
&\ge
\frac{17\cdot16\cdot(15/4)}{24}
=\frac{85}{2}.
\end{aligned}
\tag{10}
\]

In the second inequality, each of \(5r+2\), \(5r+1\), and \(5r/(r+1)\) is increasing for \(r\ge3\). Combining (9) and (10),

\[
R_r-B_r
\ge\frac{31}{255}B_r
\ge\frac{31}{6}G_r
>G_r-1.
\tag{11}
\]

This proves \(\Delta(q,(q+1)/2)>0\) for every odd \(q\ge7\), and hence (1).

## Scope

The accepted [line-class construction](uniform-wall-line-class.md) shows that nonzero degree-one annihilators cannot be excluded altogether. The present result instead bounds their largest possible dimension on one common full-coefficient open. The exact identification with quotient cycles makes the bound intrinsic to cohomology.

Together with the linear-annihilator note's primary-plane image bound, this removes all bad primary planes arising solely from multiplication by degree-one annihilators. A primary coefficient can still annihilate a class through a cohomological relation even when it does not belong to the exterior ideal generated by \(L_a\). Neither the dimension nor the parameter image of those additional primary directions is controlled here. The independent-primary-plane criterion therefore remains unproved, and no new RC coverage is claimed.
