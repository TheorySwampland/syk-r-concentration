# Polynomial universal cycle

This note extends the independently derived [linear universal cycle theorem](linear-universal-cycle.md). The support lemma was independently obtained by both the generic-obstruction route and the uniform-algebra route. The root supplied the complementary-pair coefficient argument in degree two and the robust graph-connectivity estimate used below. These contributions are incorporated into one proof.

## Statement

Let \(q\geq3\) be odd, let \(d\geq1\), and suppose

\[
N\geq 2q+d.
\tag{1}
\]

Every homogeneous polynomial map of coefficient degree \(d\),

\[
T:\Lambda^q\mathbb C^N\longrightarrow\Lambda^q\mathbb C^N,
\]

with

\[
C\wedge T(C)=0\qquad\text{for every }C,
\tag{2}
\]

is of the form

\[
T(C)=f(C)C,
\tag{3}
\]

where \(f\) is a unique homogeneous scalar polynomial of coefficient degree \(d-1\).

The statement concerns polynomial identities on the full coefficient space. A polynomial cycle supported only on a special coefficient subspace is not covered.

## Support lemma

More generally, let \(q\geq1\), let \(T:\Lambda^qV\to\Lambda^pV\) be homogeneous of coefficient degree \(d\geq1\), suppose that \(C\wedge T(C)=0\), and assume

\[
N\geq p+q+d.
\tag{4}
\]

Write \(C=\sum_I c_Ie_I\) in an exterior monomial basis. If a coefficient monomial \(c_{I_1}\cdots c_{I_d}\) has a nonzero \(e_K\)-component in \(T\), then \(K\) contains at least one entire \(I_a\).

To prove this, write \(T(C)=D(C,\ldots,C)\), where \(D\) is its symmetric \(d\)-linear polarization. The characteristic-zero polarization of the cycle equation is

\[
\sum_{a=0}^d X_a\wedge
D(X_0,\ldots,\widehat{X_a},\ldots,X_d)=0.
\tag{5}
\]

Suppose that \(K\) contains none of the \(I_a\). Choose an index \(i_a\in I_a\setminus K\) for each \(a=1,\ldots,d\). Condition (4) guarantees a \(q\)-subset \(J\) disjoint from

\[
K\cup\{i_1,\ldots,i_d\}.
\]

In (5), set \(X_0=e_J\), and \(X_a=e_{I_a}\) for \(a\geq1\). Inspect the coefficient of the exterior monomial \(e_{J\cup K}\). Every term indexed by \(a\geq1\) is zero in this coefficient because its nonzero exterior monomials contain \(i_a\), whereas \(J\cup K\) does not. In the \(a=0\) term, exactly the \(e_K\)-component of \(D(e_{I_1},\ldots,e_{I_d})\) contributes, with a nonzero sign. It must therefore vanish. The coefficients of \(D\) and \(T\) differ only by nonzero integer polarization factors, proving the claim even when some \(I_a\) repeat.

This support lemma does not require oddness of \(q\). If \(p<q\), the asserted containment is impossible, so it implies \(T=0\) under (4).

For \(p=q\), containment forces equality. Every \(e_I\)-component of \(T\) is therefore divisible by \(c_I\), so

\[
T(C)=\sum_I c_I f_I(c)e_I,
\tag{6}
\]

where each \(f_I\) is homogeneous of coefficient degree \(d-1\).

## Coefficient comparison

Choose an arbitrary total order on the \(q\)-subsets. Since \(q\) is odd, substituting (6) in the cycle equation gives

\[
0=C\wedge T(C)
=\sum_{\substack{I<J\\I\cap J=\varnothing}}
\sigma(I,J)c_Ic_J(f_J-f_I)e_{I\cup J},
\tag{7}
\]

where \(\sigma(I,J)\in\{1,-1\}\) is determined by \(e_Ie_J=\sigma(I,J)e_{I\cup J}\).

Fix an ordinary coefficient monomial \(M\) of degree \(d-1\), allowing repeated factors, and let \(a_I(M)\) be its coefficient in \(f_I\). Call a \(2q\)-subset forbidden for \(M\) if it is the union of two disjoint \(q\)-subsets whose coefficient variables both occur in \(M\). The number of distinct forbidden subsets is at most

\[
m=\binom{d-1}{2}.
\tag{8}
\]

Here the right side is zero when \(d=1\) or \(d=2\).

Suppose \(I,J\) are disjoint and \(I\cup J\) is not forbidden. Inspect in (7) the coefficient of the scalar monomial \(c_Ic_JM\) multiplying \(e_{I\cup J}\). The pair \(\{I,J\}\) contributes

\[
\pm\bigl(a_J(M)-a_I(M)\bigr).
\]

No different pair \(\{A,B\}\) can contribute. Such a pair would have to be disjoint with \(A\cup B=I\cup J\), and \(c_Ac_B\) would have to divide \(c_Ic_JM\). Two different unordered decompositions of the same \(2q\)-set into disjoint \(q\)-sets share no member: if \(A=I\), necessarily \(B=J\), and similarly for the other possibilities. Therefore both distinct variables \(c_A,c_B\) would have to occur in \(M\). This would make \(I\cup J=A\cup B\) forbidden, a contradiction. The reasoning includes all multiplicities in \(M\): it uses only divisibility of ordinary scalar monomials and never divides by a multiplicity.

It follows that

\[
a_I(M)=a_J(M)
\quad\text{if }I\cap J=\varnothing
\text{ and }I\cup J\text{ is not forbidden for }M.
\tag{9}
\]

## Graph connectivity

Let \(G_M\) be the graph on all \(q\)-subsets of \(\{1,\ldots,N\}\), with an edge when its vertices are disjoint and their union is not forbidden for \(M\). Start from the usual disjointness graph. A fixed forbidden \(2q\)-set removes at most one incident edge at any vertex \(I\): that edge, if it exists, must join \(I\) to its unique complement inside the forbidden set. Hence at most \(m\) incident edges are removed at each vertex.

Suppose \(I,I'\) differ by replacing one element. Their union has size \(q+1\), so they have exactly

\[
\binom{N-q-1}{q}
\tag{10}
\]

common neighbors in the original disjointness graph. At most \(m\) of these neighbors lose their edge to \(I\), and at most \(m\) lose their edge to \(I'\). Therefore, if

\[
\binom{N-q-1}{q}>2m,
\tag{11}
\]

there is a common neighbor \(J\) for which both \(I,J\) and \(J,I'\) are edges of \(G_M\). Every one-element replacement can then be realized by a two-edge path in \(G_M\). Since one-element replacements connect all \(q\)-subsets, \(G_M\) is connected.

Condition (11) follows from (1). Put \(n=N-2q\), so that \(n\geq d\geq1\). For \(q\geq3\),

\[
\binom{N-q-1}{q}
=\binom{q+n-1}{n-1}
\geq\binom{n+2}{3}
=\binom n3+n^2.
\tag{12}
\]

For \(n=1,2\), the last expression is positive, while \((d-1)(d-2)=0\) because \(d\leq n\). For \(n\geq3\),

\[
\binom n3+n^2
>(n-1)(n-2)
\geq(d-1)(d-2)=2m.
\tag{13}
\]

The strict inequality in (13) follows from

\[
\binom n3+n^2-(n-1)(n-2)
=\binom n3+3n-2>0.
\]

This proves connectedness throughout the claimed range.

Consequently (9) makes \(a_I(M)\) independent of \(I\). This is true for every \(M\), so all \(f_I\) in (6) equal a common polynomial \(f\). Equation (3) follows. Uniqueness holds because the coefficient polynomial ring is an integral domain.

## First off-window application

Let \(q\geq3\) be odd, let \(N=3q+1\), and take \(p=q\). This degree is required by RC because

\[
q<\frac{N-q}{2}=q+\frac12,
\]

and \(N\) is even. Condition (1) holds for every \(1\leq d\leq q+1\). Hence every polynomial cycle in this exterior degree with coefficient degree at most \(q+1\) is a polynomial boundary \(f(C)C\).

If the generic \(H_C^q\) were nonzero at this pair, a nonzero cohomology class over the rational coefficient field could be represented by a rational vector in the kernel and then cleared of denominators. At least one homogeneous coefficient-degree component of the resulting polynomial cycle would remain nonzero in rational cohomology. The constant component is zero: a fixed nonzero \(q\)-form cannot be annihilated by every \(q\)-form when \(N\geq2q\). The theorem makes all components of degrees one through \(q+1\) boundaries. Therefore any such generic defect requires a nonboundary polynomial component of coefficient degree at least \(q+2\).

This is a necessary condition for a counterexample, not a generic vanishing theorem. No upper bound on the coefficient degree of a rational kernel representative has been proved.

## General consequence below exterior degree q

For \(p<q\), the support lemma rules out all nonzero homogeneous polynomial cycles of coefficient degrees \(1\leq d\leq N-p-q\). A constant cycle is also zero when \(N\geq p+q\). Thus any hypothetical generic failure of injectivity in such a degree would require a nonzero polynomial cycle of coefficient degree at least \(N-p-q+1\).

The restriction to low coefficient degree remains essential: existence of a nonzero rational kernel is not ruled out merely by excluding polynomial representatives below a finite degree.
