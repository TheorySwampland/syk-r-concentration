# Gaussian orbit averaging with nonuniform cross commutation

Date: 2026-11-15. Status: the orbit reduction and positive comparison below are exact, pending independent review. They apply to the actual quartic ensemble and do not require graph modules. The remaining reduced ensemble has not been proved to have finite central density.

## A covariance symmetry criterion

Let a compact group act by unitary conjugation on a finite-dimensional real space of Hermitian matrices. Suppose this coefficient space is an invariant direct sum

\[
V\oplus W,
\]

and the group acts orthogonally and transitively on the unit sphere of \(V\). Fix an orthonormal basis \(A_1,\ldots,A_r\) of \(V\), and let

\[
H=\sigma\sum_{i=1}^r g_iA_i+B,
\qquad g_i\overset{\mathrm{iid}}{\sim}N(0,1).
\]

Assume \(B\) is independent of the \(g_i\), takes values in \(W\), and has a law invariant under the group. An invariant Gaussian law on \(W\) is sufficient.

For every nonnegative unitary-invariant measurable functional \(\Psi\),

\[
\mathbb E\Psi(H)
=\mathbb E\Psi(\sigma R A_1+B),
\qquad R\sim\chi_r,
\tag{1}
\]

with \(R\) independent of \(B\). The equality also holds for any nonnegative functional invariant under this particular conjugation group; full unitary invariance is stronger than necessary.

Indeed, after averaging over \(B\), the function of the vector \((g_1,\ldots,g_r)\) is constant on each sphere: a group element moving one vector to another conjugates the whole matrix, and the law of \(B\) is unchanged. Gaussian polar coordinates then give (1). This argument retains the entire remainder average; it does not condition on an arbitrary deterministic remainder.

The same group can send \(A_1\) to \(-A_1\), so the right side of (1) is also unchanged if \(R\) receives an independent random sign. Its scalar coefficient has density

\[
h_{r,\sigma}(x)
=\frac{2^{-r/2}}{\Gamma(r/2)\sigma^r}
|x|^{r-1}e^{-x^2/(2\sigma^2)}.
\tag{2}
\]

The zero at the origin in (2) is part of the exact reduction and may matter in a later singularity analysis.

## Positive Gaussian domination

The signed chi density satisfies

\[
h_{r,\sigma}(x)
\le K_r\,\phi_{r\sigma^2}(x),
\tag{3}
\]

where \(\phi_v\) is the centered Gaussian density of variance \(v\), and

\[
K_r=
\frac{\sqrt{2\pi}\,2^{-r/2}r^{r/2}
e^{-(r-1)/2}}{\Gamma(r/2)}.
\tag{4}
\]

For \(r=1\), \(K_1=1\). For \(r>1\), divide the two densities. The resulting function is proportional to
\[
|x|^{r-1}\exp\left(-\frac{r-1}{2r\sigma^2}x^2\right),
\]
whose maximum is at \(x^2=r\sigma^2\), giving (4).

The choice \(r\sigma^2\) is the optimal centered Gaussian comparison variance for the smallest pointwise domination constant. For a general comparison variance \(v>\sigma^2\), differentiating the logarithm of the optimized density ratio gives
\[
\frac{r}{2v}-\frac{r-1}{2(v-\sigma^2)};
\]
its unique zero is \(v=r\sigma^2\). This variance also preserves the second moment of the replaced coefficient block.

Stirling's formula gives

\[
K_r\sim\sqrt{\frac{er}{2}}.
\tag{5}
\]

Combining (1)–(3), define the reduced Gaussian ensemble

\[
H_{\mathrm{red}}=\sigma\sqrt r\,gA_1+B,
\qquad g\sim N(0,1),
\]

with \(g\) independent of \(B\). Then

\[
\boxed{\quad
\mathbb E\Psi(H)\le K_r\,\mathbb E\Psi(H_{\mathrm{red}})
\quad}
\tag{6}
\]

for every nonnegative unitary-invariant measurable \(\Psi\).

Thus a bounded mean spectral density, a heat-kernel estimate, or any nonnegative spectral-moment estimate for the reduced ensemble transfers to the original ensemble with the same finite factor. In particular, for any fixed interval \(I\) and \(q\ge1\),

\[
\left\|\operatorname{Tr}\mathbf1_I(H)\right\|_{L^q}
\le K_r^{1/q}
\left\|\operatorname{Tr}\mathbf1_I(H_{\mathrm{red}})\right\|_{L^q}.
\tag{7}
\]

The comparison concerns the same deterministic energy interval in both ensembles. It does not identify their central densities or transfer a point-process limit by itself.

## Common-triple reduction for full quartic SYK

Fix the Majoranas \(1,2,3\), put \(r=N-3\), and use

\[
A_j=-\gamma_1\gamma_2\gamma_3\gamma_j,\qquad 4\le j\le N.
\]

These form a Clifford vector under the spin rotations of the remaining \(N-3\) Majoranas. This rotation group acts transitively on its coefficient sphere and preserves the positive-parity block.

The remaining quartic coefficient space \(W\) is invariant. Sorting supports by how many of \(1,2,3\) they contain gives exterior-power representations of the remaining orthogonal group. Independent Gaussians of the common SYK variance are isotropic on each such subspace, so the complete remainder law is invariant and independent of this vector block.

Consequently, with \(M=\binom N4\), the full ensemble has exactly the same spectral expectations as

\[
\frac{R}{\sqrt M}\,Q_{\{1,2,3,4\}}+B,
\qquad R\sim\chi_{N-3},
\tag{8}
\]

or its signed-radius version. Here \(B\) contains all original quartic terms whose support does not contain the full triple \(\{1,2,3\}\), with their original independent \(N(0,M^{-1})\) coefficients.

The reduced Gaussian ensemble in (6) is therefore explicit:

* retain \(Q_{\{1,2,3,4\}}\) with coefficient variance \((N-3)/M\);
* delete the other \(N-4\) terms containing \(\{1,2,3\}\);
* retain every other original quartic coefficient, independently, with variance \(1/M\).

The coefficient second-moment sum, and hence \(\mathbb E\tau H^2\), remains one. The comparison cost is

\[
K_{N-3}=O(\sqrt N).
\]

For fixed-window count moments, the loss in (7) is only \(O(N^{1/(2q)})\).

### Why this is not a graph-module rule

For example, \(Q_{\{4,6,7,8\}}\) anticommutes with \(Q_{\{1,2,3,4\}}\) but commutes with \(Q_{\{1,2,3,5\}}\). Thus the retained vector block has nonuniform cross commutation with the remainder.

A rotation of Majoranas \(4,5\) mixes this remainder term with \(Q_{\{5,6,7,8\}}\). Both terms occur with independent equal-variance Gaussian coefficients, so their joint law is preserved. It is the inclusion of the complete covariance orbit that validates (8), despite the failure of the module condition.

## A larger Cartan reduction from a fixed pair

There is a related reduction that deletes more coefficients, at the cost of a less favorable comparison constant. Fix the Majoranas \(1,2\), set \(n=N-2=2\ell\), and collect the terms

\[
H_{\mathrm{pair}}(Y)
=\sum_{3\le i<j\le N}Y_{ij}Q_{\{1,2,i,j\}},
\]

where \(Y\) is a real antisymmetric \(n\times n\) Gaussian matrix with independent upper-triangular entries of variance \(\sigma^2=1/M\).

Spin rotations of the remaining \(n\) Majoranas act by orthogonal conjugation on \(Y\). The remainder \(B\), consisting of terms with zero or one of the fixed indices, has an invariant independent Gaussian law.

For generic \(Y\), an \(SO(n)\) rotation brings it to signed skew-diagonal form with Cartan coordinates \(\lambda_1,\ldots,\lambda_\ell\). The corresponding quartic Hamiltonian is

\[
\sum_{a=1}^{\ell}\lambda_a
Q_{\{1,2,2a+1,2a+2\}}.
\tag{9}
\]

The quartics in (9) commute. After averaging over the invariant remainder, orbit integration gives the exact joint density

\[
\rho_{\ell,\sigma}(\lambda)
=Z_{\ell,\sigma}^{-1}
\prod_{a<b}(\lambda_a^2-\lambda_b^2)^2
\exp\left(-\frac{\|\lambda\|^2}{2\sigma^2}\right)
\tag{10}
\]

on all of \(\mathbb R^\ell\), where \(Z_{\ell,\sigma}\) is its finite positive normalizing integral. Signed coordinates account for the Pfaffian-sign distinction between \(SO(n)\) orbits.

The Jacobian in (10) can be seen directly. Linearize the orbit map at
\(T=\bigoplus_a\lambda_a\begin{pmatrix}0&1\\-1&0\end{pmatrix}\).
For each pair of two-dimensional coordinate planes, the off-diagonal rotation block has four real parameters. The commutator map with \(T\) has factors \(\lambda_a-\lambda_b\) and \(\lambda_a+\lambda_b\), each twice. Its determinant is
\((\lambda_a^2-\lambda_b^2)^2\).
Multiplication over pairs and the Gaussian Frobenius norm give (10); the orbit-volume constant is absorbed into \(Z_{\ell,\sigma}\).

For every \(\tau^2>\sigma^2\), there is a finite constant \(L_{\ell,\sigma,\tau}\) such that

\[
\rho_{\ell,\sigma}(\lambda)
\le
L_{\ell,\sigma,\tau}
\prod_{a=1}^{\ell}\phi_{\tau^2}(\lambda_a).
\tag{11}
\]

Indeed, the ratio is a polynomial times a strictly decaying Gaussian. Explicitly, put
\[
d_\ell=2\ell(\ell-1),\qquad
b=\frac1{2\sigma^2}-\frac1{2\tau^2}>0.
\]
Since
\(\prod_{a<b}(\lambda_a^2-\lambda_b^2)^2\le\|\lambda\|^{d_\ell}\),
one valid bound is

\[
L_{\ell,\sigma,\tau}
\le
\frac{(2\pi\tau^2)^{\ell/2}}{Z_{\ell,\sigma}}
\left(\frac{d_\ell}{2be}\right)^{d_\ell/2}.
\tag{12}
\]

Thus every nonnegative spectral functional of the full model is bounded by this constant times the expectation in a Gaussian model retaining only the \(\ell\) commuting terms (9) from the fixed-pair block, with independent variance \(\tau^2\), and keeping the complete original remainder \(B\).

Choosing
\[
\tau^2=(2\ell-1)\sigma^2=(N-3)/M
\]
preserves the total coefficient second moment of that block. The number of deleted coefficients is

\[
\binom{N-2}{2}-\frac{N-2}{2}
=\frac{(N-2)(N-4)}2.
\]

The exact correlated Cartan density (10) contains additional repulsion factors. Domination by independent Gaussians loses those factors; it is a sufficient comparison rather than an assertion of independent Cartan eigenvalues.

## Iteration and the remaining gap

These reductions use simultaneous rotation of the selected coefficient block and its complete Gaussian remainder. They cannot be applied independently to every triple or pair.

After the first Gaussian replacement, a distinguished retained axis has enlarged variance and other directions have been deleted. The full original rotation group no longer preserves that covariance. Only a subgroup preserving the modified coefficient support and variances may be used for a further step. Any iteration must verify that smaller invariance group and account for the accumulated comparison constants.

The common-triple reduction proves a polynomial-cost transfer of arbitrary nonnegative spectral expectations across genuinely nonuniform cross commutation. The fixed-pair reduction gives a larger exact orbit quotient and a finite Gaussian domination. Neither currently closes the density problem, because the corresponding reduced large Pauli ensembles have not yet been given an \(O_N(t)\) central mass bound.
