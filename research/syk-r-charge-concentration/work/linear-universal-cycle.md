# Linear universal cycle

This note is an independent elementary calculation for the fixed RC problem. It classifies polynomial cycles homogeneous of coefficient degree one. It neither proves nor refutes generic concentration.

## Statement

Let \(V\) be a complex vector space of dimension \(N\), let \(q\geq1\) be odd, and let \(0\leq p<N-q\). Suppose that a complex-linear map

\[
T:\Lambda^qV\longrightarrow\Lambda^pV
\]

satisfies

\[
C\wedge T(C)=0\qquad\text{for every }C\in\Lambda^qV.
\]

Then there is a fixed \(\beta\in\Lambda^{p-q}V\) such that

\[
T(C)=C\wedge\beta\qquad\text{for every }C.
\]

The exterior power is interpreted as zero when \(p<q\), so in that case \(T=0\). Conversely every map of the displayed form is a universal cycle because \(q\) is odd. For \(p\geq q\), the element \(\beta\) is unique in the stated range.

## Proof

Fix an ordered basis \(e_1,\ldots,e_N\). For a subset \(I\subseteq\{1,\ldots,N\}\), let \(e_I\) be its increasing-order exterior monomial. Polarization of the hypothesis gives

\[
e_I\wedge T(e_J)+e_J\wedge T(e_I)=0
\tag{1}
\]

for all \(q\)-subsets \(I,J\). This follows by evaluating at \(e_I+e_J\) and subtracting the two evaluations at \(e_I\) and \(e_J\).

First fix \(I\), and suppose that a \(p\)-subset \(K\) misses some \(i\in I\). Since \(N\geq p+q+1\), there is a \(q\)-subset \(J\) disjoint from \(K\cup\{i\}\). Inspect the coefficient of \(e_{J\cup K}\) in (1). Every nonzero monomial of the first term \(e_I\wedge T(e_J)\) contains \(i\), whereas \(J\cup K\) does not contain \(i\). Its contribution is therefore zero. In the second term, the only monomial of \(T(e_I)\) contributing to this coefficient is \(e_K\): any contributing \(p\)-subset must be disjoint from \(J\) and have union \(J\cup K\) with \(J\), hence must equal \(K\). Its coefficient is multiplied by a sign \(\pm1\). Equation (1) forces that coefficient of \(T(e_I)\) to be zero.

Consequently every monomial occurring in \(T(e_I)\) contains \(I\). This proves \(T=0\) when \(p<q\). For \(p\geq q\), put \(r=p-q\). There is a unique \(\beta_I\in\Lambda^r\langle e_j:j\notin I\rangle\) such that

\[
T(e_I)=e_I\wedge\beta_I.
\tag{2}
\]

Uniqueness here means that all monomials of \(\beta_I\) are required to avoid \(I\); any sign needed to pass from the increasing-order monomial in (2) is incorporated in its coefficient.

If \(I\) and \(J\) are disjoint, substitution in (1), together with oddness of \(q\), gives

\[
0=e_I\wedge e_J\wedge\beta_J+e_J\wedge e_I\wedge\beta_I
=e_I\wedge e_J\wedge(\beta_J-\beta_I).
\tag{3}
\]

Fix an \(r\)-subset \(R\). For \(I\cap R=\varnothing\), write \(b_{I,R}\) for the coefficient of \(e_R\) in \(\beta_I\). If \(I\) and \(J\) are disjoint from each other and from \(R\), the coefficient of \(e_{I\cup J\cup R}\) in (3) shows that \(b_{I,R}=b_{J,R}\).

The graph whose vertices are the \(q\)-subsets of the \(N-r\) indices outside \(R\), with an edge for a disjoint pair, is connected. Here

\[
N-r=N-p+q\geq2q+1.
\]

For completeness, any two \(q\)-subsets can be joined by a sequence of replacements of one element at a time. If \(I\) and \(I'\) differ by one replacement, their union has size \(q+1\). Its complement among the \(N-r\) indices has size at least \(q\), so it contains a \(q\)-subset \(J\) disjoint from both. Thus the replacement step can be replaced by the two graph edges \(I,J,I'\). This proves connectivity without an external graph theorem.

It follows that \(b_{I,R}\) depends only on \(R\); denote it by \(b_R\). Set

\[
\beta=\sum_{|R|=r}b_R e_R.
\]

For every \(I\), the terms of this sum meeting \(I\) vanish after exterior multiplication by \(e_I\), while the remaining terms reproduce \(\beta_I\). Equation (2) now gives \(T(e_I)=e_I\wedge\beta\), hence the result by linearity. Finally, if \(C\wedge\beta=0\) for every \(C\), then each nonzero coefficient of \(\beta\) can be isolated by multiplying by a disjoint \(q\)-monomial. Such a monomial exists because \(N-r\geq2q+1\). Thus \(\beta=0\), establishing uniqueness.

## Application and limit

Every lower degree requested by GCW satisfies \(p<(N-q)/2\), hence \(p<N-q\). Therefore no failure of generic GCW in a requested lower degree can be certified by a nonboundary universal cycle that is linear in the coefficients of \(C\).

The degree qualifier matters. A generic rank defect yields a nonzero cohomology class over the rational function field of the coefficient space: one computes the kernel and image of the universal matrix over that field. A rational representative can be cleared of denominators to give a polynomial cycle whose class remains nonzero over the rational function field. Splitting that polynomial into homogeneous coefficient-degree components preserves the cycle equation, since multiplication by the universal \(C\) raises coefficient degree by one. At least one component still represents a nonzero rational cohomology class, because otherwise their finite sum would be a rational boundary.

The constant component is zero in the present degree range. Indeed, if \(\alpha\in\Lambda^pV\) is nonzero and \(p+q\leq N\), choose a monomial of \(\alpha\) with nonzero coefficient and a disjoint \(q\)-monomial \(e_J\); its contribution to the corresponding union monomial of \(e_J\wedge\alpha\) cannot cancel. The coefficient-degree-one component is a boundary by the theorem. Hence a generic defect, if it exists, admits a polynomial representative with a nonboundary homogeneous component of coefficient degree at least two. This is only a lower bound on the necessary coefficient degree, not an exclusion of higher-degree cycles.

## Provenance

The derivation was made directly from the defining equation in the fixed conjecture, before comparison with upstream detailed attempts. It invokes no external classification or computational rank assertion. The companion message [generic obstruction](../msg/generic-obstruction.md) records the wider obstruction search; [linear syzygy audit](../msg/linear-syzygy-audit.md) records a separate agent's audit when available.
