# Condition number in the orthogonal pencil

Date: 2026-11-15. Status: exact local criteria and a limit-exchange obstruction, pending independent review. This investigation did not establish finite expected real-eigenvalue condition number for every orthogonal Pauli pencil, and did not find a counterexample inside that class.

## Exact class

The [universal chiral reduction](pauli-density-bridge.md) gives

\[
B(x,y)=xI+C(y),\qquad
C(y)=\sum_{i=1}^{m}\sigma_i y_iC_i,
\]

where all scalar coefficients are independent real Gaussians, every \(C_i\) is orthogonal and either symmetric or skew-symmetric, and every pair commutes or anticommutes. The scalar \(x\) has variance \(\sigma_0^2>0\).

The desired conclusion is a linear expected singular-value small-ball estimate. The question considered here is whether the real eigenvalues of \(C(y)\), with their nonnormal condition numbers, provide such an estimate.

## Fixed-matrix boundary formula

Suppose \(C\) is a fixed real matrix with simple real eigenvalues. For a real eigenvalue \(\lambda\), choose real unit right and left eigenvectors \(v,u\), and set

\[
\kappa(\lambda,C)=\frac1{|u^Tv|}.
\]

At \(x=-\lambda\), the matrix \(xI+C\) has corank one. Its vanishing singular value has expansion

\[
s_{\min}(xI+C)
=\frac{|x+\lambda|}{\kappa(\lambda,C)}
+O((x+\lambda)^2).
\tag{1}
\]

The other singular values stay separated from zero locally. If \(\varphi_{\sigma_0}\) denotes the density of \(x\), then the normalized signed-singular-value measure has conditional central density

\[
\frac1n
\sum_{\lambda\in\operatorname{spec}(C)\cap\mathbb R}
\varphi_{\sigma_0}(-\lambda)\,\kappa(\lambda,C).
\tag{2}
\]

Here \(n\) is the size of \(C\); signed singular values mean that each singular value receives equal mass at its two signs. The factor in (2) follows because the absolute small-ball probability for one crossing is
\(2t\,\varphi_{\sigma_0}(-\lambda)\kappa+o(t)\).

Formula (2) concerns a fixed matrix with simple real roots. Persistent multiplicity, exceptional points, and passage to the average over \(y\) require additional arguments.

## Weighted determinant coarea

Let

\[
p(z,y)=\det(zI-C(y)),\qquad
A(z,y)=\operatorname{adj}(zI-C(y)).
\]

At a simple real root \(z=\lambda\), the spectral projection is \(A/\partial_zp\). Since it has rank one, its Frobenius norm equals the eigenvalue condition number. Therefore

\[
\kappa(\lambda,C(y))
=\frac{\|A(\lambda,y)\|_{\mathrm F}}
{|\partial_zp(\lambda,y)|}.
\tag{3}
\]

For nonnegative weights \(f(z)\) and \(w(y)\), the simple-root contribution consequently has the exact coarea form

\[
\begin{aligned}
&\int
w(y)\sum_{\lambda\in\operatorname{spec}(C(y))\cap\mathbb R}^{\mathrm{simple}}
f(\lambda)\kappa(\lambda,C(y))\,dy\\
&\qquad =
\int w(y)f(z)\,
\delta(p(z,y))\,\|A(z,y)\|_{\mathrm F}\,dz\,dy.
\end{aligned}
\tag{4}
\]

The right side is interpreted first on compact subsets of the simple-root set and then by monotone exhaustion. This definition avoids assuming that an unweighted distribution \(\delta(p)\) exists at every singular point.

The adjugate factor in (4) matters. At a multiple-kernel point it vanishes and can compensate determinant singularity. A bare determinant sublevel estimate discards this factor and is not equivalent to the condition-number question.

### A local sufficient criterion

Suppose \(z_0I-C(y_0)\) has corank one. Its adjugate is then nonzero. If some coefficient direction satisfies

\[
\partial_{y_i}p(z_0,y_0)\ne0,
\tag{5}
\]

the implicit-function theorem makes \(p\) a local coordinate in \(y_i\). Equation (4), with all other variables restricted to a sufficiently small compact neighborhood, is bounded by an ordinary integral of
\(\|A\|_{\mathrm F}/|\partial_{y_i}p|\).
Both numerator and reciprocal denominator are locally bounded. Hence this neighborhood contributes finitely to the expected weighted condition number.

This applies even when \(\partial_zp=0\), so it covers defective real eigenvalues with a transverse determinant unfolding. In fact it also yields a local singular-value small-ball bound directly: at a corank-one point the nonvanishing singular values are uniformly bounded above and below, making the small singular value comparable to \(|p|\); (5) then gives local \(O(t)\) mass by one-dimensional coarea.

For a size-\(r\) Jordan block with a genuine bottom-left transverse perturbation, the characteristic equation has the local model \(s^r-t\). Its real roots have condition number of order \(|t|^{-(r-1)/r}\), an integrable singularity. This is another description of the cancellation already present in (4).

### Exact unresolved condition

At a corank-one point write the adjugate as \(a\,vu^T\), with \(a\ne0\). Then

\[
\partial_zp=a\,u^Tv,\qquad
\partial_{y_i}p=-a\sigma_i u^TC_iv.
\]

Thus both simple-root regularity in \(z\) and parameter transversality fail precisely when

\[
u^Tv=0,\qquad
u^TC_iv=0\quad\text{for every coefficient direction }i.
\tag{6}
\]

The orthogonality and commutation assumptions on the \(C_i\) have not been shown to exclude (6), or to provide an integrable higher-order unfolding at every point satisfying it. The nine-Pauli critical example in the bridge note is a reason not to assume that first or second derivatives settle all such strata.

## Why expected conditional density is not yet an upper bound

Even proving finiteness of the expectation of (2) would not by itself justify interchanging the regulator limit with the \(y\) average. Fatou's lemma provides a lower bound on the full boundary value by the expected conditional boundary value, not an upper bound.

A uniform-integrability estimate is still needed for the regulated singular-value density, especially near exceptional points where a complex-conjugate pair approaches the real axis. The issue is logical, independently of whether it occurs for the orthogonal Pauli class.

For example, outside the linear orthogonal class, let

\[
C(y)=\begin{pmatrix}0&1\\-y^2&0\end{pmatrix},
\qquad
B(x,y)=xI+C(y).
\]

For every \(y\ne0\), \(C(y)\) has no real eigenvalue, so (2) is zero. Near \((x,y)=(0,0)\), however, the larger singular value of \(B\) stays bounded away from zero and

\[
\det B=x^2+y^2.
\]

Its smaller singular value is comparable to \(x^2+y^2\). Independent smooth positive densities for \(x,y\) therefore give a positive finite central contribution of order \(t\), invisible in the almost-everywhere fixed-\(y\) boundary limits.

This example is nonlinear in \(y\) and is not a Pauli counterexample. It shows why an expectation bound on real-root condition numbers must be accompanied by a regulated bound or a proof that the exceptional contribution vanishes.

## Remaining result

The orthogonal commutation structure has been preserved throughout the exact reduction. It has not yet supplied the missing higher-order estimate at (6), a bound on all multiple-kernel strata, or uniform integrability of the regulated average.

The transpose-stable Toeplitz counterexample recorded in the bridge note remains outside this class: its shift coefficients are not orthogonal. It cannot be used to refute the general Pauli statement. Conversely, generic Jordan transversality cannot be substituted for a proof that every relevant exceptional stratum of the orthogonal pencil has that transversality.

No finite-density theorem for the full quartic ensemble follows from the present condition-number analysis.
