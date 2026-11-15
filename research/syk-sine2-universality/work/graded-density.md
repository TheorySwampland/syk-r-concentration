# Density regularization in the actual quartic space

Research date: 2026-11-15. Status: the statements below have derivations, pending independent review. None proves finite central density for the entire quartic Gaussian ensemble at every sufficiently large \(N\).

## Result of this investigation

The actual graded decomposition from [critical-zero geometry](critical-zero-geometry.md) permits a conditional averaging theorem in its quadratic sector. It also excludes low-rank versions of the earlier Pfaffian obstruction. A separate argument controls a family of possible critical eigenvectors at every sufficiently large target size.

* [Graded Clifford averaging](graded-clifford-averaging.md) proves a uniform density bound for the retained Clifford Gaussian field plus an arbitrary fixed grade-two term. It embeds in the allowed multiplicity-collinear \(\sigma_3\otimes\mathcal C_2\) remainder.
* The same note proves \(\operatorname{rank}H_+\ge D/16\) for every nonzero real quartic Hamiltonian, including a nonzero real symmetric or imaginary part in the actual graded representation.
* [Graded stratum](graded-stratum.md) classifies the full quartic annihilator of explicit product-code states. At every \(N=8k+2\), \(k\ge9\), any simple zero with one of those states as eigenvector has Hessian rank at least \(4000\), hence locally bounded spectral density. Existence of such a simple-zero Hamiltonian is not asserted.
* The Gaussian-overlap inequality below excludes another explicitly quantified region of eigenvector space from causing a central singularity.

The unresolved cases are the full noncollinear grade-two coupling, the grade-three and grade-four terms, general quartic-flat eigenvectors, and multiple-zero boundaries.

## Conditional averaging that uses an allowed grade

Let \(q=N-3\), let \(\Gamma_1,\ldots,\Gamma_q\) be the irreducible retained Clifford generators, and let \(B_2\in\mathcal C_2\) be fixed. For independent standard real Gaussians \(g_i\), put

\[
h=\sigma\sum_{i=1}^qg_i\Gamma_i+B_2,\qquad \sigma>0.
\]

The normalized mean spectral measure satisfies

\[
\mathbb E\tau\mathbf1_I(h)
\le\frac{q^{3/2}}{\sigma\sqrt{2\pi}}|I|.
\tag{1}
\]

The argument is specific to the actual grades. The space \(\mathcal C_1\oplus\mathcal C_2\) is a chiral quadratic Hamiltonian on \(q+1\) Majoranas, with the random coefficients attached to the bilinears \(i\chi_0\chi_i\). A pure Gaussian occupation eigenstate has covariance matrix \(C\) satisfying \(C^2=-I\), and therefore

\[
\sum_{i=1}^q
\bigl|\langle i\chi_0\chi_i\rangle\bigr|^2=1.
\]

This supplies the uniform eigenvalue-gradient bound needed for one-dimensional coarea and determinant root counting. The supporting note treats differentiability and persistent multiplicity explicitly.

For the actual parity block, a remainder \(\sigma_3\otimes B_2\) reduces to the two pencils with \(B_2\) and \(-B_2\); averaging them preserves (1). This is a noncommuting sector of the true coefficient space.

Adding general \(\mathcal C_3\) and \(\mathcal C_4\) terms destroys the quadratic Gaussian-eigenstate premise. Independently averaging those terms is not an established monotonic operation on the mean spectral density, so (1) cannot simply be conditioned or convolved into a theorem for the full ensemble.

## A rank constraint on an allowed remainder

For a homogeneous quartic \(H=\sum_{|A|=4}J_AQ_A\), select \(J_{A_0}\ne0\). Four graded Clifford derivatives, one for each index in \(A_0\), turn \(H\) into a nonzero scalar multiple of the identity:

\[
\delta_i^{(r)}X
=\frac{\gamma_iX-(-1)^rX\gamma_i}{2},
\qquad r=4,3,2,1.
\]

At each step the derivative removes the chosen index and kills monomials that omit it. Each step increases rank by at most a factor of two. Thus, on the full spinor space of dimension \(L\),

\[
\operatorname{rank}H\ge L/16.
\]

The two parity blocks are antiunitarily equivalent for real quartic coefficients in the target subsequence, giving

\[
\operatorname{rank}H_+\ge D/16.
\tag{2}
\]

Complex conjugation in the retained real Clifford representation preserves the actual quartic space. Consequently the real symmetric and imaginary parts of an allowed quartic matrix are themselves allowed real linear combinations of quartics. Every nonzero such part obeys (2).

This rules out low-rank real symmetric terms used in the Pfaffian-square construction once \(D/16\) exceeds their rank. It is stronger than the matrix partial-trace constraint alone. It does not imply a lower bound on the restriction of \(H_\perp^{-1}\) to the polynomial-dimensional quartic tangent span.

## Quantitative exclusion near a Gaussian state

Put \(n=N/2=4k+1\), \(M=\binom N4\), and \(C=\binom n2\). For a normalized positive-parity state \(\psi\), define its Gaussian fidelity

\[
F_{\rm G}(\psi)
=\max_{\Omega\ {\rm pure\ positive\text{-}parity\ Gaussian}}
|\langle\Omega,\psi\rangle|^2.
\]

The maximum exists because the manifold of pure Gaussian states is a compact spin-group orbit. Define the quartic expectation vector by

\[
\mu_4(\psi)_A=\langle\psi,Q_A\psi\rangle.
\]

Then

\[
\|\mu_4(\psi)\|_2
\ge
\frac{\sqrt C}{n}
\max\{0,(n+1)F_{\rm G}(\psi)-1\}.
\tag{3}
\]

### Proof

Fix a pure positive-parity Gaussian state \(\Omega\). Choose a rotated Majorana frame in which commuting bilinears \(Z_1,\ldots,Z_n\) obey \(Z_r\Omega=\Omega\) and \(\prod_rZ_r=P\). The operator

\[
B_\Omega=C^{-1}\sum_{r<s}Z_rZ_s
\]

is a normalized real quartic operator. On a simultaneous \(Z\)-eigenstate with signs \(z_r\), its eigenvalue is

\[
\frac{(\sum_rz_r)^2-n}{n(n-1)}.
\]

Since \(n\) is odd, this is at least \(-1/n\), while \(B_\Omega\Omega=\Omega\). Hence

\[
B_\Omega
\ge |\Omega\rangle\langle\Omega|
-\frac1n\left(I-|\Omega\rangle\langle\Omega|\right),
\]

and

\[
\langle\psi,B_\Omega\psi\rangle
\ge\frac{(n+1)|\langle\Omega,\psi\rangle|^2-1}{n}.
\tag{4}
\]

The coefficient vector of \(B_\Omega\) in the orthonormal quartic Clifford basis has Euclidean norm \(C^{-1/2}\). This is immediate in the chosen Cartan frame and is preserved by the orthogonal action on four-forms. Cauchy–Schwarz bounds the absolute value of the left side of (4) by \(C^{-1/2}\|\mu_4(\psi)\|_2\). Maximize over \(\Omega\) to obtain (3).

In particular, every quartic-flat state obeys

\[
F_{\rm G}(\psi)\le\frac1{n+1}.
\tag{5}
\]

Thus a simple critical zero cannot have an eigenvector with Gaussian fidelity greater than \(1/(n+1)\).

### Restricted spectral-mass bound

Fix \(\epsilon>0\). Count only simple eigenvectors satisfying

\[
F_{\rm G}(u_j)\ge\frac{1+\epsilon}{n+1}.
\]

The normalized Hamiltonian has

\[
\|\nabla_J\lambda_j\|_2
=M^{-1/2}\|\mu_4(u_j)\|_2
\ge\frac{\epsilon\sqrt C}{n\sqrt M}.
\]

The coarea/root-count argument from [density geometry](density-geometry.md), restricted to these eigenvalue branches, therefore gives

\[
\frac1D\mathbb E\sum_j
\mathbf1_I(\lambda_j)
\mathbf1_{\{F_{\rm G}(u_j)\ge(1+\epsilon)/(n+1)\}}
\le
\frac{nM^2}{\epsilon\sqrt{2\pi C}}|I|.
\tag{6}
\]

Almost-sure simplicity suffices to define the restricted count; the selection depends measurably on the eigenprojection. No derivative of the indicator is taken.

The estimate is deliberately crude. It does not claim that typical central SYK eigenvectors lie in this region: small overlap with all Gaussian states is compatible with the remaining difficult regime.

## An actual critical family at every large target size

The construction in [graded stratum](graded-stratum.md) uses a direct sum of one or more length-24 Golay codes, length-32 self-dual Reed–Muller codes \(\mathrm{RM}(2,5)\), and a final length-two repetition block. Both types of large block have minimum weight eight.

For every \(k\ge9\), choose nonnegative integers \(a,b\) with \(k=3+3a+4b\), and use

\[
C_{24}^{\oplus(a+1)}
\oplus\mathrm{RM}(2,5)^{\oplus b}
\oplus\{00,11\}.
\]

This gives a positive-parity pure state with all quartic expectations zero. Real linear relations among its quartic error vectors can only involve disjoint tetrads whose union is a weight-eight codeword. Every such word lies within one code block. The last-pair relation changes phase by \(i\) and cannot cancel real Hamiltonian coefficients.

It follows that every full quartic Hamiltonian annihilating this state is a sum of Hamiltonians supported inside the separate code blocks. If the zero is simple, fixing all blocks except one Golay block and the last pair gives a reducing \(4096\)-dimensional slice. Its quartic tangent rank is \(6095\), so the full eigenvalue Hessian has rank at least

\[
2(6095)-2(4095)=4000.
\]

Morse splitting proves locally \(O(t)\) spectral mass at every such simple zero, and spin conjugation preserves the conclusion. This controls a family of possible critical states at all sufficiently large sizes. It neither proves that its simple-zero annihilator is nonempty nor controls arbitrary quartic-flat states or boundaries where the zero becomes multiple.

## Remaining obstruction

The general finite-density claim still requires a local estimate near every real zero stratum of the full quartic family. The present results identify three safe regions or mechanisms: a conditional quadratic sector, eigenvectors with sufficiently large Gaussian fidelity, and the specified product-code simple-zero strata.

No integrable bound has been obtained for arbitrary graded remainders after joint Gaussian averaging of the symmetric grade-three and grade-four components. The unresolved inverse-Hessian or resolved-eigenbranch estimate must use more than the rank constraint, partial trace, or regularity of an independent-spinor moment map.
