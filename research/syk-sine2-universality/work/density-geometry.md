# Central boundary value and the \(N=10\) density bound

Status: derivation completed within this exploration, pending independent review. The first result proves existence only as an extended nonnegative number. The second proves finiteness for \(N=10\), not for the asymptotic subsequence.

The later [star Gram theorem](star-gram-density.md) applies the uniform-gradient lemma below at \(N=18\), proving \(0<c_{18}<\infty\). Eventual finiteness along the target sequence remains open.

## Extended boundary-value theorem

Let \(M>1\), let \(A_1,\ldots,A_M\) be fixed Hermitian \(D\times D\) matrices, and let

\[
H(g)=\sum_{a=1}^M g_a A_a,
\qquad g\sim N(0,I_M).
\]

No independence, invertibility, or spanning assumption on the matrices is required. Then the limit

\[
\lim_{\eta\downarrow0}\frac1{\pi D}
\mathbb E\operatorname{Tr}\frac{\eta}{H(g)^2+\eta^2I}
\]

exists in \([0,+\infty]\).

### Angular integral

Write \(g=RU\), where \(R\sim\chi_M\), \(U\) is uniform on \(S^{M-1}\), and the two are independent. Set

\[
a(s)=\frac1D\mathbb E_U\operatorname{Tr}
\frac{s}{H(U)^2+s^2I},\qquad s>0.
\]

We first show that \(a\) is a constructible function in the sense of Cluckers–Miller. This means a finite sum of products of globally subanalytic functions and logarithms of positive globally subanalytic functions.

Partition the sphere, up to sets of surface measure zero, according to the coordinate of largest absolute value and its sign. On each piece, use the remaining \(M-1\) coordinates \(y\) as parameters and write the omitted coordinate as

\[
u_a=\varepsilon\sqrt{1-|y|^2}.
\]

The chart domain is bounded and semialgebraic, with \(|u_a|\ge M^{-1/2}\). Its surface Jacobian is \(1/|u_a|\), hence is bounded and semialgebraic. The trace of the matrix inverse in the definition of \(a(s)\) is a real semialgebraic function of \((s,y)\): its entries are obtained from the adjugate and determinant of the positive definite matrix \(H(U)^2+s^2I\). The integrand on each chart, extended by zero outside its domain, is therefore globally subanalytic. It is integrable for every \(s>0\), because the original normalized trace is between zero and \(1/s\).

Theorem 1.3 of [Cluckers–Miller, *Stability under integration of sums of products of real globally subanalytic functions and their logarithms*](https://rcluckers.perso.math.cnrs.fr/prints/MillerStab.pdf), Duke Mathematical Journal 156 (2011), states that constructible functions are stable under parameterized Lebesgue integration. Applying it on each chart proves that \(a(s)\) is constructible.

Constructible functions are definable in \(\mathbb R_{\mathrm{an},\exp}\), which is o-minimal; see [van den Dries–Macintyre–Marker, *The elementary theory of restricted analytic fields with exponentiation*](https://www.math.ens.psl.eu/~zchatzid/papiers/o-min-21/DMM.pdf), Annals of Mathematics 140 (1994). The one-variable monotonicity theorem therefore implies that \(a(s)\) has an extended limit

\[
L=\lim_{s\downarrow0}a(s)\in[0,+\infty].
\]

This step supplies the nonoscillation needed for existence. It supplies no upper bound on \(L\).

### Radial average

Homogeneity gives

\[
\frac1D\mathbb E\operatorname{Tr}
\frac{\eta}{H(g)^2+\eta^2I}
=\mathbb E_R\left[R^{-1}a(\eta/R)\right].
\]

If \(L<\infty\), then \(a\) is bounded on \((0,\infty)\): it is bounded near zero by convergence and away from zero by \(a(s)\le1/s\). Since

\[
\mathbb E R^{-1}
=\frac{\Gamma((M-1)/2)}{\sqrt2\,\Gamma(M/2)}<\infty,
\]

dominated convergence yields

\[
\lim_{\eta\downarrow0}\frac1{\pi D}\mathbb E\operatorname{Tr}
\frac{\eta}{H(g)^2+\eta^2I}
=\frac{\Gamma((M-1)/2)}{\pi\sqrt2\,\Gamma(M/2)}L.
\]

If \(L=+\infty\), Fatou's lemma applied along every sequence \(\eta\downarrow0\) gives divergence to \(+\infty\). This completes the proof.

For SYK take \(M=\binom N4\) and include \(M^{-1/2}\) in the coefficient matrices. Thus the central boundary value cannot fail to exist through oscillation. The general-\(N\) finiteness question remains.

## Uniform eigenvalue-gradient lemma

Consider \(H(g)=\sum_{a=1}^M g_a A_a\), with every \(A_a\) invertible. Assume that its spectrum is simple for almost every \(g\), and that every normalized eigenvector at a simple eigenvalue satisfies

\[
\sum_{a=1}^M|\langle\psi,A_a\psi\rangle|^2\ge\kappa^2>0.
\]

Then its normalized mean spectral measure obeys

\[
\frac1D\mathbb E\operatorname{Tr}\mathbf1_I(H)
\le \frac{M^{3/2}}{\kappa\sqrt{2\pi}}|I|
\tag{1}
\]

for every bounded interval \(I\).

To prove this, order the eigenvalues and use Hellmann–Feynman away from the degeneracy set. For every pair \((g,j)\), some coordinate obeys

\[
|\partial_{g_a}\lambda_j(g)|\ge\delta,
\qquad\delta=\kappa/\sqrt M.
\]

Partition such pairs measurably according to the first coordinate with this property. Fix \(a\) and all other coefficients \(y\). On the \(g_a=x\) line, apply the one-dimensional area formula to the Lipschitz eigenvalue branches, restricted to the selected pieces. The Gaussian density in \(x\) is at most \(1/\sqrt{2\pi}\), and the selected derivative has absolute value at least \(\delta\).

For any fixed energy \(E\), the roots in \(x\), summed across the eigenvalue branches, are at most \(D\), counting algebraic multiplicity. Indeed,

\[
\det\bigl(xA_a+H(y)-EI\bigr)
\]

is a degree-\(D\) polynomial whose leading coefficient is \(\det A_a\ne0\). Hence the contribution for coordinate \(a\), after integrating the Gaussian law of \(y\), is at most

\[
\frac{D|I|}{\delta\sqrt{2\pi}}.
\]

Sum over \(a\) and divide by \(D\). The ambient degeneracy set has measure zero by the hypothesis and contributes nothing. This proves (1). In particular, the mean spectral measure has an essentially bounded density. Combining (1) with the extended boundary-value theorem makes the central limit finite.

## Application to \(N=10\)

Now \(M=210\), \(D=16\), and write

\[
Q_I=-\gamma_{i_1}\gamma_{i_2}\gamma_{i_3}\gamma_{i_4},
\qquad B_{ij}=i\gamma_i\gamma_j,
\]

restricted to positive parity. The set consisting of the identity, the \(45\) bilinears \(B_{ij}\), and the \(210\) quartics \(Q_I\) is an orthonormal basis for the real vector space of Hermitian \(16\times16\) matrices, for the inner product \(D^{-1}\operatorname{Tr}(AB)\). Orthogonality follows from Clifford trace identities: the product of two distinct basis elements has even grade strictly between zero and ten, so both its full trace and its parity-weighted full trace vanish. The number of elements is \(1+45+210=256=D^2\).

For any normalized chiral spinor \(\psi\), apply Parseval to the rank-one projection \(|\psi\rangle\langle\psi|\):

\[
\sum_{i<j}|\langle B_{ij}\rangle_\psi|^2
+\sum_{|I|=4}|\langle Q_I\rangle_\psi|^2
=D-1=15.
\tag{2}
\]

The antisymmetric real covariance matrix \(C_{ij}=\langle i\gamma_i\gamma_j\rangle_\psi\), \(i\ne j\), has all its five singular-value pairs bounded by one. This follows from positivity of the Gram matrix \(G_{ij}=\langle\gamma_i\psi,\gamma_j\psi\rangle=\delta_{ij}-iC_{ij}\), whose eigenvalues in each pair are \(1\pm s_r\). Consequently

\[
\sum_{i<j}|\langle B_{ij}\rangle_\psi|^2
=\sum_{r=1}^{5}s_r^2\le5.
\]

Equation (2) implies the uniform lower bound

\[
\sum_{|I|=4}|\langle Q_I\rangle_\psi|^2\ge10.
\tag{3}
\]

For the normalized SYK Hamiltonian, \(A_I=Q_I/\sqrt M\), so (3) gives \(\kappa^2=10/M\). Each \(A_I\) is invertible.

### Generic simplicity and a regular zero

Let \(Z_r=-i\gamma_{2r-1}\gamma_{2r}\), \(1\le r\le5\). Products \(Z_rZ_t\) are quartics, so the SYK coefficient space contains the commuting family

\[
T(x)=\sum_{r<t}x_{rt}Z_rZ_t.
\]

In positive parity its eigenvalues are \(x\cdot w_s\), where \(s\in\{\pm1\}^5\), \(\prod_rs_r=1\), and \((w_s)_{rt}=s_rs_t\). Distinct allowed \(s\) have distinct \(w_s\): equality would force the two sign vectors to differ by a global sign, which changes parity because five is odd. Thus generic \(x\) gives a simple spectrum. The discriminant of the full SYK pencil is a nonzero polynomial, and the spectrum is almost surely simple.

For a fixed \(s_0\), no other \(w_s\) is proportional to \(w_{s_0}\). The only remaining possibility after equality is ruled out is \(w_s=-w_{s_0}\), but the product of the three pair coordinates on any triangle is \(+1\) for both vectors, whereas global negation changes this product to \(-1\). Hence one can choose \(x\in w_{s_0}^{\perp}\) outside all the other eigenvalue-zero hyperplanes. At this point there is exactly one zero eigenvalue, and it crosses zero with nonzero derivative along a suitable quartic direction.

A neighborhood of this point has positive Gaussian coefficient density. The implicit-function theorem and change of variables in the crossing direction therefore yield a continuous, strictly positive contribution to the mean spectral density in a neighborhood of zero. This proves a strictly positive lower bound on the Poisson-kernel average as \(\eta\downarrow0\).

### Conclusion for the first member

Applying (1) gives the explicit, deliberately crude bound

\[
\frac1{16}\mathbb E\operatorname{Tr}_{+}\mathbf1_I(H_{10,+})
\le\frac{210^2}{\sqrt{20\pi}}|I|.
\]

The extended-limit theorem, this density bound, and the regular zero imply

\[
0<c_{10}\le\frac{210^2}{\sqrt{20\pi}}<\infty.
\]

This is a finite-size result. For \(N>10\), higher Clifford grades enter the chiral operator basis, so equation (2) no longer exhausts the pure-state norm. No lower bound analogous to (3) has been proved here, and the displayed constant does not extend to the asymptotic sequence.

## Remaining geometric issue

At a simple zero eigenvalue with normalized eigenvector \(\psi\), the problematic event is

\[
\langle\psi,Q_I\psi\rangle=0\quad\text{for every quartic }I.
\]

Nonzero gradient would allow a local coarea argument; a uniform nonzero gradient gives the global lemma above. General-\(N\) finiteness needs control of neighborhoods where these gradients become small, including possible critical zero eigenvalues and degenerate spectra. Gaussian coefficients alone do not justify smoothness of a mean density at zero. Neither the angular constructibility argument nor generic simplicity supplies the missing upper bound.

### A quartic-flat pure state at \(N=26\)

There is no analogue of (3) valid for every pure positive-parity state along the entire subsequence. An exact counterexample at \(N=26\) comes from a binary stabilizer construction.

Over \(\mathbb F_2\), take the polynomial

\[
g(x)=x^{11}+x^9+x^7+x^6+x^5+x+1.
\]

Use its twelve shifts \(x^jg(x)\), \(0\le j<12\), as length-23 binary words, and append a parity coordinate to make each word even. Their span \(C_{24}\) has dimension twelve, is self-orthogonal, and has weight enumerator

\[
1+759z^8+2576z^{12}+759z^{16}+z^{24}.
\]

These finite identities are checked exactly by [golay-quartic-flat.py](golay-quartic-flat.py), using integer bit operations and enumeration of all \(4096\) codewords. The check was executed successfully on 2026-11-15. The twelve extended generator words, in hexadecimal, are

    800ae3 8015c6 802b8c 805718 80ae30 815c60
    82b8c0 857180 8ae300 95c600 ab8c00 d71800

Set \(C=C_{24}\oplus\operatorname{span}\{11\}\subset\mathbb F_2^{26}\). Then \(C\) is a dimension-thirteen self-dual even binary code, contains the all-ones word, and contains no word of weight four.

Associate to each independent code generator the corresponding even Majorana monomial with a Hermitian phase. Self-orthogonality makes these thirteen involutions commute. Their joint eigenspaces have dimension one: the joint spectral projector has trace \(2^{13}/2^{13}=1\), because every nonidentity stabilizer monomial has zero trace. Since the all-ones word is in \(C\), the total parity is a product of stabilizers up to a real sign. Choose the eigenvalue signs to obtain total parity \(+1\), and call the resulting state \(\psi\).

For every quartic support \(I\), its incidence word is outside \(C=C^\perp\). Thus some stabilizer codeword has odd intersection with \(I\), and the associated even Majorana monomial anticommutes with \(Q_I\). Since \(\psi\) is its eigenvector,

\[
\langle\psi,Q_I\psi\rangle=0
\qquad\text{for every }|I|=4.
\]

This proves failure of a uniform quartic-gradient lower bound over all pure states. It does **not** prove that such a state occurs as a simple eigenvector of a nonzero quartic Hamiltonian, nor that it causes an infinite central density. The gradient lemma only needs a bound on eigenvectors, so that narrower possibility remains open.

The same construction gives infinitely many examples in the target subsequence: use \(C_{24}^{\oplus \ell}\oplus\operatorname{span}\{11\}\) at \(N=24\ell+2\), \(\ell\ge1\). It is self-dual and even, contains the all-ones word, and has no weight-four word because each nonzero length-24 component has weight at least eight. The preceding stabilizer argument is unchanged.
