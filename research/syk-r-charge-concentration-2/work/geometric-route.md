# Geometric route

Date: 2026-10-20.

This exploration read the unit entry and specified RC proposition in full. It examined a possible instability criterion for the even-degree cycle cone at the first missing wall. The criterion fails: that cone contains full-support, factorless forms whose norm is minimal along their entire special-linear orbit. These forms can also occur as actual nonboundary cycles for special physical coefficients. A separate incidence calculation excludes each fixed orbit from generic coefficients, so this supplies neither a generic counterexample nor a new RC range.

## Actual even-cycle condition

Put

\[
p=q+1,\qquad N=3p,
\]

with \(q\) odd. On the common maximal-rank coefficient open, every literal cycle \(a\in\ker(C\wedge-:\Lambda^pV\to\Lambda^{p+q}V)\) satisfies \(a^2=0\).

Indeed, extend \(a\) to a local analytic section \(a(C)\) of the kernel bundle. Differentiating \(Ca(C)=0\) in an arbitrary coefficient direction \(D\in\Lambda^qV\) gives

\[
Da+C\,\partial_Da=0.
\]

Multiplication by \(a\), using \(Ca=0\), gives \(Da^2=0\) for every \(D\). Since \(2p+q=N-1\), the exterior pairing detects every nonzero \(a^2\), and therefore \(a^2=0\). Polarization gives \(a a'=0\) for every two cycles at the same generic coefficient.

This condition is inherited from the upstream higher-wall analysis. In particular it includes the incoming space \(CV\); it cannot by itself distinguish a physical defect.

## A factorless balanced square-zero family

For every even \(p\ge6\), choose odd integers \(a,b\ge3\) with \(a+b=p\). The choice \(a=3,\ b=p-3\) works uniformly. Split

\[
V=U_1\oplus U_2\oplus U_3
  \oplus W_1\oplus W_2\oplus W_3,
\qquad
\dim U_i=a,\quad\dim W_j=b.
\]

Choose orthonormal volume monomials \(u_i\in\Lambda^aU_i\) and \(w_j\in\Lambda^bW_j\), and set

\[
A=u_1+u_2+u_3,\qquad
B=w_1+w_2+w_3,\qquad
\alpha=A B\in\Lambda^pV.
\tag{1}
\]

Both \(A\) and \(B\) have odd degree, so

\[
\alpha^2=-A^2B^2=0.
\tag{2}
\]

Nevertheless, \(\alpha\) has no linear factor. To prove this, let \(v=v_U+v_W\) satisfy \(v\alpha=0\). The two terms have distinct \(U,W\) bidegrees, so \(v_UA=0\) and \(v_WB=0\). Writing \(v_U=\sum_i v_i\), the terms \(v_i u_j\), for \(i\ne j\), have distinct multidegrees because \(a\ge3\). Therefore every \(v_i=0\). The same argument applies to \(v_W\). A form has a nonzero linear factor precisely when some nonzero vector wedges it to zero, proving the assertion.

The form is also concise: its minimal supporting vector space is all of \(V\). If a covector \(\xi=\xi_U+\xi_W\) contracts \(\alpha\) to zero, the two summands of

\[
\iota_\xi\alpha
=(\iota_{\xi_U}A)B-A(\iota_{\xi_W}B)
\]

again have distinct bidegrees. Every contraction of a disjoint volume sum vanishes only for the zero covector. Thus \(\xi=0\).

The nine monomials in (1) are orthonormal, so \(\|\alpha\|^2=9\). Define its one-particle matrix by

\[
M_{ij}
=\left\langle\iota_{e_i^*}\alpha,\,
                    \iota_{e_j^*}\alpha\right\rangle .
\]

Every basis vector occurs in exactly three of the nine monomials. Distinct monomial supports differ in at least three occupied positions, because \(a,b\ge3\); therefore two distinct contractions cannot produce the same exterior monomial. Consequently

\[
M=3I_N
=\frac{p}{N}\|\alpha\|^2 I_N.
\tag{3}
\]

Equation (3) directly proves that \(\alpha\) is not in the special-linear null cone. For a traceless Hermitian endomorphism \(H\), let

\[
f_H(t)=\|\exp(tH)\alpha\|^2.
\]

Diagonalizing the induced Hermitian action on \(\Lambda^pV\) writes \(f_H\) as a positive sum of exponentials, hence as a convex function. Its derivative at zero is

\[
f_H'(0)=2\operatorname{tr}(HM)=0.
\]

Thus \(f_H(1)\ge f_H(0)=9\). Polar decomposition writes any \(g\in SL(V)\) as \(g=k\exp(H)\), with \(k\) unitary and \(H\) traceless Hermitian. It follows that

\[
\|g\alpha\|\ge3\qquad\text{for every }g\in SL(V).
\tag{4}
\]

In particular \(0\) is not in the orbit closure. This is a complete norm proof of semistability; no general moment-map theorem is needed for the stated conclusion.

Hence, for every odd \(q\ge5\) at the first missing wall, square-zero, no linear factor, full support, and semistability can hold simultaneously.

## Realization as a nonboundary cycle

The preceding forms are not merely abstract points of the square-zero variety. Write \(U=\bigoplus U_i\) and \(W=\bigoplus W_j\), choose arbitrary nonzero

\[
E\in\Lambda^{a-1}U,\qquad
D\in\Lambda^{b-1}W,
\]

and use the actual odd coefficient

\[
C=A D+E B\in\Lambda^{p-1}V.
\tag{5}
\]

Then \(C\alpha=0\), because the two summands contain \(A^2\) and \(B^2\), respectively.

Moreover \(\alpha\notin CV\). Suppose \(C(v_U+v_W)=\alpha\). The term \(ADv_U\) has bidegree \((a+1,b-1)\), while \(EBv_W\) has bidegree \((a-1,b+1)\). These degrees differ from one another and from the bidegree \((a,b)\) of \(\alpha\). The first term forces \(Av_U=0\), and the second forces \(Bv_W=0\). The no-factor argument above gives \(v_U=v_W=0\), a contradiction.

Thus every coefficient (5) has an actual nonzero class in \(H_C^p\), and its representative (1) is semistable and factorless. Since \(N=3p\) and \(q=p-1\),

\[
|2p-N|=p>q,
\]

so this is an off-window class for this special family. The family is proper; no assertion of dominance in the full physical coefficient space is made.

## Why the fixed orbit is not a generic obstruction

For any nonzero \(p\)-form \(\eta\) on \(N\) variables, exterior multiplication in degree \(q\) has rank at least

\[
\operatorname{rank}
\bigl(\eta\wedge-:\Lambda^qV\to\Lambda^{p+q}V\bigr)
\ge\binom{N-p}{q}.
\tag{6}
\]

One proof chooses a leading nonzero monomial of \(\eta\) in a multiplicative exterior term order. Multiplication by all \(q\)-monomials on its complementary variables gives distinct leading monomials.

Apply (6) to the projective \(GL(V)\)-orbit of the fixed \(\alpha\) from (1), with \(N=3p\) and \(q=p-1\). This orbit has dimension at most \(N^2-1\), while the coefficient equation \(C\eta=0\) has codimension at least \(\binom{2p}{p-1}\) for every point of the orbit. Therefore the closure of its incidence image has codimension at least

\[
\binom{2p}{p-1}-(9p^2-1)>0.
\tag{7}
\]

The strict inequality holds at \(p=6\), where \(792>324\), and remains true: the ratio \(\binom{2p}{p-1}/p^2\) strictly increases for \(p>1\). Indeed its successive ratio is

\[
\frac{2p(2p+1)}{(p+2)(p+1)}>1.
\]

For the smallest case \((N,q,p)=(18,5,6)\), (7) gives codimension at least \(469\). Thus a generic physical coefficient has no cycle anywhere in this fixed orbit, even though the orbit contains semistable off-window cycles for (5).

This separates the two conclusions: a blanket instability criterion for even square-zero cycles is false, whereas the constructed orbit does not threaten generic RC. Varying \(A,B\) through substantially larger families would require their actual incidence dimensions; the fixed-orbit bound cannot be transferred to such a union without a new calculation.

## Sheaf-route comparison

The companion [universal sheaf note](geometric-sheaf-note.md) records why the standard incoming codimension and acyclicity argument does not resolve the wall. The incoming quotient is torsion-free, and generic vanishing is equivalent to polynomial exactness, but these properties are already covered by stronger upstream results. The remaining Buchsbaum–Eisenbud condition is the nonvanishing of the target outgoing maximal minor itself.

The new conclusion of this note is the explicit even-degree semistable counterfamily and its actual-cycle realization, together with the fixed-orbit incidence exclusion. It does not construct an endpoint rank witness or prove the required upper bound on generic homology.
