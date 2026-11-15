# Critical stratum and spectral resolution

Research date: 2026-11-15. Status: the reductions and elementary estimates below are derived; the required inequalities for every quartic SYK stratum remain unproved. This note does not establish general-\(N\) finiteness.

## Resolve each spectral branch

Let \(M=\binom N4\), \(D=2^{N/2-1}\), and restrict the coefficient vector to \(S^{M-1}\). Denote the angular eigenvalues by \(\lambda_1(u),\ldots,\lambda_D(u)\), with the normalization of the problem. The remaining upper bound can be stated as

\[
G(t):=\frac1D\int_{S^{M-1}}\sum_{j=1}^D
\mathbf1_{\{|\lambda_j(u)|\le t\}}\,d\sigma(u)=O(t).
\tag{1}
\]

Angular and Gaussian finiteness are equivalent here: the radial identity and extended-limit argument in [density geometry](density-geometry.md) multiply a finite angular boundary value by the finite positive factor \(\mathbb E\chi_M^{-1}\).

There is an exact local resolution criterion for (1), including multiple zero eigenvalues. The characteristic polynomial on any analytic sphere chart is a hyperbolic polynomial in the spectral variable. [Kurdyka–Paunescu, *Hyperbolic polynomials and multiparameter real analytic perturbation theory*](https://arxiv.org/abs/math/0602538), proves that its roots become locally analytic after a locally finite composition of real blowups with smooth centers. The polynomial theorem applies directly to the real characteristic polynomial of a Hermitian pencil; no real-symmetric matrix representation is needed.

On the compact coefficient sphere, take finitely many relevant local charts. Further resolve the product of the analytic eigenvalue branches together with the exceptional divisor. On a sufficiently small coordinate box in each resulting chart, every nonvanishing branch and the pulled-back volume density have the form

\[
\lambda_j\circ\pi(y)=u_j(y)\prod_{\nu=1}^r y_\nu^{a_{j\nu}},
\qquad
\pi^*(d\sigma)=v(y)\prod_{\nu=1}^r|y_\nu|^{b_\nu}\,dy,
\tag{2}
\]

where \(u_j\) and \(v\) are bounded away from zero in absolute value, \(a_{j\nu},b_\nu\) are nonnegative integers, and the volume density is positive off the exceptional set. Branches bounded away from zero contribute nothing for small \(t\). An identically zero branch on an open coefficient set is absent because the pencil has invertible members, and its determinant is a nonzero polynomial.

For one branch with some \(a_\nu>0\), define

\[
\alpha=\min_{a_\nu>0}\frac{b_\nu+1}{a_\nu},
\qquad
m=\#\left\{\nu:\frac{b_\nu+1}{a_\nu}=\alpha\right\}.
\tag{3}
\]

Its contribution on a full small box centered at the relevant exceptional stratum is comparable to

\[
t^\alpha\bigl(\log(1/t)\bigr)^{m-1}.
\tag{4}
\]

The comparison constants may depend on the box and on \(N\). To prove (4), bounded analytic units reduce the calculation to

\[
\int_{[0,1]^r}\mathbf1_{\{\prod y_\nu^{a_\nu}\le t\}}
\prod y_\nu^{b_\nu}\,dy.
\]

Coordinates with \(a_\nu=0\) integrate out. Substitute \(z_\nu=-a_\nu\log y_\nu\). The integral becomes a constant times the tail, at \(\log(1/t)\), of a sum of independent exponential variables whose rates are \((b_\nu+1)/a_\nu\). The least rate gives the exponential factor, and its multiplicity gives the polynomial factor in the tail. This proves the two-sided order in (4).

Consequently the local contribution is \(O(t)\) precisely when

\[
\alpha>1
\quad\text{or}\quad
\alpha=1,\ m=1.
\tag{5}
\]

A finite cover of the compact resolved sphere turns (5), for every branch at every real accessible stratum, into (1). Conversely, any chart with \(\alpha<1\), or with \(\alpha=1,m\ge2\), contributes a positive divergent ratio \(G(t)/t\), provided the chart meets the real locus as in (2). Finite overlap causes no cancellation because all spectral masses are nonnegative.

This gives a precise task for the quartic Clifford structure: prove that every real spectral branch has \(a_{j\nu}\le b_\nu+1\), and exclude intersections of two equality divisors for that same branch. The ordinary regular zero has one exponent \(a=1,b=0\), so equality itself is necessary and harmless. No all-stratum SYK proof of these conditions is presently available.

## The determinant loses the needed weight

Replacing the individual eigenvalues in (2) by \(\det H\) is invalid for this purpose. It replaces each \(a_{j\nu}\) by the sum over all branches. Even the diagonal pencil \(\operatorname{diag}(x,y)\) has a bounded mean spectral density under independent smooth coefficient laws, while its determinant \(xy\) has sublevel volume of order \(t\log(1/t)\).

The mismatch is severe at the coefficient origin. The determinant has homogeneous degree \(D\), so its radial integrability exponent is at most \(M/D\). Individual eigenvalues are homogeneous of degree one, and the coefficient ball \(\|J\|\le Ct\) has Gaussian mass \(O(t^M)\). Thus a small determinant threshold can reflect many ordinary eigenvalues becoming small together, without a singular mean spectral density.

The appropriate algebraic object, if using an incidence variety, is

\[
\mathcal X=\{(J,E):p(J,E)=\det(H(J)-EI)=0\},
\]

projected to \(E\), with the spectral weight. At a simple root,

\[
|\partial_E p|=\prod_{\ell\ne j}|\lambda_\ell-\lambda_j|,
\qquad
|\nabla_Jp|=|\partial_Ep|\,|\nabla_J\lambda_j|.
\]

The factor \(|\partial_Ep|\) cancels the product of the other eigenvalues in the coarea density. An unweighted determinant-fiber estimate drops exactly this cancellation.

There are general continuity theorems for pushforwards under flat maps with rational-singularity fibers; see [Reiser, *Pushforwards of Measures on Real Varieties under Maps with Rational Singularities*](https://arxiv.org/abs/1807.00079). Applying such a theorem here would require verifying its hypotheses for the actual weighted spectral incidence, or for resolved eigenvalue branches. It is not supplied by the rational singularities of the unrestricted determinant variety, nor by high rank of the original coefficient matrices.

## A structural Gram restriction

Suppose a unit spinor \(\psi\) is quartic-flat:

\[
\langle\psi,Q_A\psi\rangle=0\qquad\text{for all }|A|=4.
\]

The real Gram matrix

\[
\mathcal G_{AB}=\operatorname{Re}\langle Q_A\psi,Q_B\psi\rangle
\]

has diagonal entries one. For distinct \(A,B\), its entry vanishes whenever \(A\cap B\ne\varnothing\). If the intersection has odd size, \(Q_AQ_B\) is anti-Hermitian. If it has size two, the product is a signed quartic and its expectation vanishes. Thus the only possible off-diagonal entries are between disjoint tetrads; \(\mathcal G-I\) is supported on the Kneser graph \(KG(N,4)\).

In particular, the vectors \(Q_A\psi\) for all tetrads containing one fixed Majorana index are real-orthonormal. Therefore

\[
\operatorname{rank}_{\mathbb R}
\{Q_A\psi:|A|=4\}\ge\binom{N-1}{3}.
\tag{6}
\]

This improves the lower bound obtained from one anticommuting family. It still does not make the general Hessian estimate in [density upper bound](density-upper-bound.md) effective once \(D\) is much larger than \(M\). The weighted Kneser structure is additional information not used by that dimension-only Hessian estimate.

## High rank of the moment map does not close the argument

For unnormalized \(H(J)=\sum_AJ_AQ_A\), orthogonality and the triangle inequality give

\[
\operatorname{Tr}H(J)^*H(J)=D\|J\|^2,
\qquad
\|H(J)\|_{\mathrm{op}}\le\sqrt M\,\|J\|,
\]

and hence every nonzero complex linear combination has rank at least \(D/M\). This does make the quadratic moment map

\[
\mu(\psi)=\bigl(\psi^*Q_A\psi\bigr)_{|A|=4}
\]

high rank as a system of real quadratic forms. A direct probabilistic consequence is available. Let \(\psi\) be a standard complex Gaussian vector in \(\mathbb C^D\). Its moment-map characteristic function is

\[
\widehat\nu(J)=\mathbb E_\psi e^{iJ\cdot\mu(\psi)}
=\det(I-iH(J))^{-1}.
\]

At least \(D/(2M)\) eigenvalues of \(H(J)\) have squared magnitude at least \(\|J\|^2/2\): otherwise the total squared magnitude, using the operator-norm bound for the remaining eigenvalues, would be below \(D\|J\|^2\). Therefore

\[
|\widehat\nu(J)|
\le\left(1+\frac{\|J\|^2}{2}\right)^{-D/(4M)}.
\tag{7}
\]

If \(D/(2M)>M+s\), Fourier inversion implies that \(\nu\) has a bounded \(C^s\) density. This condition holds for each fixed \(s\) at all sufficiently large \(N\).

However, (7) concerns a Gaussian vector independent of the Hamiltonian. Spectral criticality samples the much smaller incidence set on which \(H(J)\psi=0\) and \(\mu(\psi)=0\). Regularity of the unconstrained moment-map law does not bound the spectral coarea weight \(1/|\nabla_J\lambda|\) on this incidence set. A separate transversality statement is still needed.

The principal missing step remains an inequality on the spectral exponents in (2), or an equivalent local integrability estimate that uses the full quartic coefficient structure.
