# Pauli averaging

Date: 2026-11-15. Status: a general sufficient theorem is proved for a class of commutation graphs, but its hypothesis fails for the full quartic SYK family. The required general-\(N\) central upper bound remains unresolved.

The later [four-path conditioning theorem](orthogonal-exception.md) handles the noncograph \(P_4\) in the orthogonal scalar-shift formulation, including every symmetric/skew signature. It goes beyond the recursion below but does not extend it to an arbitrary larger graph containing a path.

## Mean-law reduction

Consider a finite family of Hermitian involutions satisfying scalar commutation relations

\[
A_iA_j=\epsilon_{ij}A_jA_i,\qquad \epsilon_{ij}\in\{-1,1\},
\]

and the Gaussian sum

\[
H=\sum_{i=1}^m\sigma_i g_iA_i,
\qquad \sigma_i>0,\quad g_i\sim N(0,1)
\]

with independent coefficients. The mean spectral measure depends only on the signs \(\epsilon_{ij}\) and the variances \(\sigma_i^2\). It does not depend on additional relations in a chosen finite-dimensional representation.

The proof and a heat-kernel reformulation are in [heat-kernel averaging](heat-kernel-averaging.md). Briefly, after expanding any averaged matrix moment, a surviving Gaussian word has every index occurring evenly. Commuting equal letters together reduces it to a scalar sign times \(I\). Consequently

\[
\mathbb E H^k=m_kI
\]

for every \(k\), and these scalar moments are fixed by \(\epsilon\) and \(\sigma\). The Gaussian moment bound implies determinacy, so the full averaged operator spectral measure is scalar as well:

\[
\mathbb E f(H)=\left(\int f\,d\mu_H\right)I
\tag{1}
\]

for bounded Borel \(f\). This identity is stronger than scalar trace invariance and is useful when combining independent subfamilies.

## Exact commuting recursion

Partition the indices into two nonempty groups and write \(H=H_1+H_2\), with independent coefficients in the two groups. Suppose every term in one group commutes with every term in the other. Then \(H_1,H_2\) commute for every realization. Conditional functional calculus and (1) give

\[
\mu_H=\mu_{H_1}*\mu_{H_2}.
\tag{2}
\]

One can also verify (2) by the binomial moment expansion and moment determinacy. This remains true when the two groups act on the same Hilbert space and their finite-dimensional representations have shared algebraic relations.

## Exact anticommuting recursion

If instead every term in the first group anticommutes with every term in the second, then

\[
H_1H_2=-H_2H_1,\qquad H^2=H_1^2+H_2^2.
\]

The squares commute. For \(t\geq0\), independence and (1) imply

\[
\mathbb E e^{-tH^2}
=\mathbb E[e^{-tH_1^2}e^{-tH_2^2}]
=Q_1(t)Q_2(t)I,
\tag{3}
\]

where \(Q_i(t)=\int e^{-tx^2}\mu_{H_i}(dx)\). Therefore, if \(X_1,X_2\) are independent real variables with laws \(\mu_{H_1},\mu_{H_2}\), then the squared mean spectral law of \(H\) is the law of \(X_1^2+X_2^2\).

Every Gaussian-sum mean law is symmetric, by negating all coefficients. Thus

\[
\mu_H=\operatorname{Law}\left(S\sqrt{X_1^2+X_2^2}\right),
\tag{4}
\]

where \(S\) is an independent uniform sign. No assertion of sample-by-sample spectral independence is involved.

## A bounded-density theorem

Define the anticommutation graph to have an edge between \(i,j\) exactly when \(\epsilon_{ij}=-1\). Suppose this graph can be built from single vertices by repeatedly taking either a disjoint union or a complete join of two graphs. Such graphs are called cographs; the recursive description is the hypothesis used here.

Then the mean spectral measure has a density satisfying a global Gaussian envelope

\[
0\leq\rho_H(x)\leq B_H e^{-a_Hx^2},
\qquad B_H,a_H>0.
\tag{5}
\]

The constants are finite and can be computed recursively. They need not be uniform in the number of terms.

For one vertex, the mean law is \(N(0,\sigma_i^2)\), regardless of the multiplicities of the eigenvalues \(+1,-1\) of \(A_i\), because the coefficient is symmetric. Thus

\[
B_i=(2\pi\sigma_i^2)^{-1/2},
\qquad a_i=(2\sigma_i^2)^{-1}.
\]

For a disjoint union, (2) and Gaussian integration give

\[
\rho_H(x)
\leq B_1B_2\sqrt{\frac{\pi}{a_1+a_2}}
\exp\left(-\frac{a_1a_2}{a_1+a_2}x^2\right).
\tag{6}
\]

For a complete join, (4) and polar coordinates give the density

\[
\rho_H(x)=\frac{|x|}{2}
\int_0^{2\pi}
\rho_{H_1}(x\cos\theta)\rho_{H_2}(x\sin\theta)\,d\theta.
\tag{7}
\]

Writing \(a=\min(a_1,a_2)\),

\[
\rho_H(x)\leq\pi B_1B_2|x|e^{-ax^2}
\leq\frac{\pi B_1B_2}{\sqrt{ae}}e^{-(a/2)x^2}.
\tag{8}
\]

Equations (6) and (8) close the induction and prove (5). In particular, every such family has a finite central Poisson boundary value. The recursion supplies a continuous density: convolution preserves continuity here, and the radial density (7) tends to zero at the origin and is continuous elsewhere by dominated convergence.

This proof uses the complete Gaussian averaging. It does not assert a density bound after conditioning on an arbitrary deterministic remainder.

## Why this does not prove the SYK clause

The full quartic family does not satisfy this recursive graph hypothesis. Already the four supports

\[
A=\{3,4,5,6\},\quad B=\{1,4,5,6\},\quad
C=\{1,2,5,6\},\quad D=\{1,2,3,6\}
\]

give an induced four-vertex path in the anticommutation graph:

\[
A-B-C-D.
\]

Consecutive supports intersect in three indices, whereas every nonconsecutive pair intersects in two. Quartic Clifford monomials anticommute exactly for an odd intersection.

A four-vertex path has no nontrivial partition with all cross-pairs commuting and no nontrivial partition with all cross-pairs anticommuting. It cannot arise as an induced subgraph of a recursively constructed disjoint-union/complete-join graph, since this recursive class is closed under induced subgraphs. The same obstruction is present for every target \(N\geq10\).

Failure of this sufficient hypothesis says nothing against finite central SYK density. Even the four-path family can be treated by direct algebra; what is missing is a general rule handling its coupling to the rest of the quartic graph without conditioning away the regularizing variables.

## Sharp Gaussian domination is false

The attractive stronger conjecture

\[
\mathbb E\tau e^{-tH^2}\leq(1+2t)^{-1/2},
\qquad \sum_i\sigma_i^2=1,
\]

is false even within the graph class above. The [heat-kernel note](heat-kernel-averaging.md) computes a four-Pauli example with central density \(\sqrt\pi/4>(2\pi)^{-1/2}\). Two commuting Clifford blocks of increasing size also rule out a dimension-free upper constant.

The remaining candidate lemma is instead family-dependent:

\[
\mathbb E\tau e^{-tH^2}\leq C_{\epsilon,\sigma}(1+t)^{-1/2},
\qquad t\geq0.
\tag{9}
\]

For the quartic family, a proof of (9), with any finite constant for each \(N\), would close the finite-density clause when combined with the already established positive extended limit. Neither a proof of (9) for all Pauli commutation graphs nor a counterexample was obtained in this exploration.

## Integration-by-parts limitation

For SYK let \(G=(H-z)^{-1}\), \(m(z)=\mathbb E\tau G\), and

\[
\mathcal S[X]=M^{-1}\sum_AQ_AXQ_A.
\]

Gaussian integration by parts gives the exact identity

\[
1+zm(z)=-\mathbb E\tau\bigl(\mathcal S[G]G\bigr).
\tag{10}
\]

At \(z=i\eta\), write \(G=X+iY\), with \(X,Y\) Hermitian and \(Y\geq0\). Symmetry gives \(m(i\eta)=iy(\eta)\), and the imaginary cross term vanishes after expectation. Thus

\[
1-\eta y(\eta)
=\mathbb E\tau\bigl(\mathcal S[Y]Y\bigr)
-\mathbb E\tau\bigl(\mathcal S[X]X\bigr).
\tag{11}
\]

Although \(\mathcal S\) is completely positive, its Hilbert–Schmidt quadratic form is not positive on all Hermitian inputs: its Clifford-grade eigenvalues can be negative. More fundamentally, quartic-flat pure states make \(\tau(\mathcal S[P]P)=0\) for nonzero rank-one \(P\). Therefore a uniform lower estimate of that first quadratic term by a positive multiple of \((\tau Y)^2\) cannot hold for arbitrary positive \(Y\). Equation (11) alone supplies no bound uniform in \(\eta\). Exploiting that \(X,Y\) are spectral functions of this same random \(H\), rather than arbitrary inputs, is an additional unresolved step.
