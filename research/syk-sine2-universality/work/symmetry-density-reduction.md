# Symmetry reduction beyond graph modules

Research date: 2026-11-15. Status: exact comparison and obstruction results, pending independent review. They use the actual quartic coefficient geometry. No finite-density bound for the remaining reduced ensembles is claimed.

The later [weighted-remainder analysis](weighted-remainder-bound.md) retains the signed-chi weight, constructs actual defective crossings, and quantifies a joint repair for one coefficient family. It also gives negative coupling moments for independent near-flat cavity vectors, while leaving the full remainder average and adapted Schur response open.

## A nonuniform-cross-commutation rule

The primeness obstruction prevents module substitution, but it does not prevent averaging through a covariance symmetry. Let a compact unitary conjugation group preserve an orthogonal coefficient decomposition

\[
\mathcal V=V\oplus W,
\]

act transitively on the unit sphere of the \(r\)-dimensional space \(V\), and preserve the independent remainder law on \(W\). If

\[
H=\sigma\sum_{a=1}^r g_aA_a+B,
\]

then for every nonnegative spectral functional \(\Psi\),

\[
\mathbb E\Psi(H)
=\mathbb E\Psi(\sigma R A_1+B),
\qquad R\sim\chi_r,
\tag{1}
\]

with independent \(R,B\). A group element can also send \(A_1\) to \(-A_1\), so an independent sign may be attached to \(R\).

The proof averages the remainder before using the group orbit. It never conditions that remainder into an arbitrary deterministic matrix. Nonuniform cross commutation is allowed, provided the full remainder covariance is preserved by the rotation.

The signed chi coefficient density satisfies

\[
h_{r,\sigma}(x)\le K_r\phi_{r\sigma^2}(x),
\qquad
K_r=
\frac{\sqrt{2\pi}\,2^{-r/2}r^{r/2}e^{-(r-1)/2}}
{\Gamma(r/2)}
\sim\sqrt{\frac{er}{2}}.
\tag{2}
\]

The Gaussian variance \(r\sigma^2\) minimizes the comparison constant and preserves the second moment of the removed block. Thus

\[
\mathbb E\Psi(H)
\le K_r\,
\mathbb E\Psi\!\left(\sigma\sqrt r\,gA_1+B\right).
\tag{3}
\]

This includes mean spectral measures, heat kernels, Poisson averages, and all nonnegative count moments. The full proof and the optimal density-ratio calculation are in [nonuniform averaging](nonuniform-averaging.md).

## Application to the actual full quartic ensemble

Fix the triple \(\{1,2,3\}\). Its \(r=N-3\) quartics

\[
Q_{\{1,2,3,j\}},\qquad j=4,\ldots,N,
\]

form a vector representation of spin rotations of the remaining Majoranas. The complement is a direct sum of exterior-power representations, and its original independent equal-variance Gaussian law is invariant under these rotations.

Consequently (3) applies to full SYK, with \(\sigma^2=1/M\), \(M=\binom N4\). The reduced Gaussian model is explicit:

\[
H_N^{\rm red}
=\sqrt{\frac{N-3}{M}}\,g\,Q_{\{1,2,3,4\}}
+\frac1{\sqrt M}
\sum_{\substack{|A|=4\\\{1,2,3\}\not\subset A}}
g_AQ_A.
\tag{4}
\]

All displayed coefficients are independent. The comparison deletes \(N-4\) terms and enlarges one variance. Both ensembles satisfy \(\mathbb E\tau H^2=1\).

For example, \(Q_{\{4,6,7,8\}}\) anticommutes with \(Q_{\{1,2,3,4\}}\) but commutes with \(Q_{\{1,2,3,5\}}\). Thus the selected vector block is not a module. The rotation also mixes the first remainder term with \(Q_{\{5,6,7,8\}}\), and the complete equal-variance remainder law is what makes (1) valid.

A central \(O_N(t)\) mass bound for (4) would imply the same bound for full SYK. Such a bound for (4) has not been proved. The exact signed-chi weight in (1) vanishes at zero; Gaussian domination discards that possible regularization, so the reduced Gaussian problem is a sufficient target rather than an asserted equivalent one.

## Transfer of counting moments

For every deterministic interval \(I\) and fixed \(q\ge1\),

\[
\|\operatorname{Tr}\mathbf1_I(H_N)\|_{L^q}
\le K_{N-3}^{1/q}
\|\operatorname{Tr}\mathbf1_I(H_N^{\rm red})\|_{L^q}.
\tag{5}
\]

The loss is \(O(N^{1/(2q)})\). The same deterministic unfolding must be used on both sides; the comparison does not identify their canonical central densities.

For example, suppose the reduced ensemble satisfied

\[
\left\|\#\{j:|b_N\lambda_j^{\rm red}-u|\le R\}\right\|_{L^q}
\le C_qR
\]

through the dyadic range needed in [full density criterion](full-density-criterion.md). Then the original ensemble would have that bound with factor \(O(N^{1/(2q)})\). The associated absolute unfolded Stieltjes trace would be

\[
O_{L^q}\!\left(N^{1+1/(2q)}\right).
\]

For every fixed \(q>1\), this is \(o(N^{3/2})\), the stated threshold for the retained coherent-loop term when mobility is bounded below. This is a conditional transfer statement; it does not establish the reduced counting hypothesis.

## A larger fixed-pair reduction

Fix \(\{1,2\}\) instead. The coefficients of \(Q_{\{1,2,i,j\}}\), \(3\le i<j\le N\), form a Gaussian two-form on \(N-2=2\ell\) indices. Its spin orbit brings it to the commuting Cartan family

\[
\sum_{a=1}^{\ell}\lambda_a
Q_{\{1,2,2a+1,2a+2\}}.
\]

The exact signed Cartan density is

\[
Z^{-1}
\prod_{a<b}(\lambda_a^2-\lambda_b^2)^2
\exp\left(-\frac{\|\lambda\|^2}{2\sigma^2}\right),
\qquad \sigma^2=M^{-1}.
\tag{6}
\]

The complete remainder is again independent and invariant. The polynomial factor in (6) can be bounded by an enlarged-variance product Gaussian, with a finite constant, transferring every nonnegative spectral observable as before. Choosing each retained variance to be

\[
(N-3)/M
\]

preserves the second moment of this coefficient block and deletes

\[
\frac{(N-2)(N-4)}2
\]

terms. Unlike the common-triple comparison, no useful polynomial-in-\(N\) bound on the displayed Cartan comparison constant is claimed.

Both reductions require a covariance symmetry. After retaining a distinguished axis or Cartan subspace, the covariance is no longer invariant under the full original rotation group. They cannot be applied independently to every triple or pair; any iteration must use a subgroup preserving the modified support and variances.

## What paired quartics do and do not regularize

A complementary actual decomposition is proved in [paired quartic averaging](paired-quartic-averaging.md). Fix a quartic involution \(P\). For every commuting quartic \(Q\) with support intersection two, \(PQ\) is another quartic. The independent coefficients of \(Q\) and \(PQ\) become independent sums and differences in the two \(P\)-sectors.

Suppressing the common \(M^{-1/2}\) normalization, the Hamiltonian takes the block form

\[
H=
\begin{pmatrix}
g_PI+D_++W_+&V\\
V^*&-g_PI+D_-+W_-
\end{pmatrix},
\tag{7}
\]

where \(W_+,W_-\) are independent Gaussian noises of the form

\[
\sqrt2\sum_{a=1}^3\sum_{u<v}
g_{a,uv}^{\pm}\,
\sigma_a\otimes(i\gamma_u\gamma_v).
\]

The block noises are independent of the shared remaining diagonal coefficients and of \(V\). Thus this decomposition produces genuine independent sector noise despite nonuniform cross commutation.

However, independence alone does not imply an arbitrary-offset spectral-averaging theorem. For every target \(N\ge18\), this sector-noise family has a pure state \(\psi\) with

\[
\langle\psi,W_\pm\psi\rangle=0
\quad\text{for every realization}.
\]

The supporting note constructs it from an outside fermionic stabilizer state with no weight-two stabilizer.

Two rigorous failures follow:

* There is no uniform scalar-regulator Wegner bound over all deterministic traceless Hermitian offsets. Taking an offset of size \(R\) with a simple zero at \(\psi\) makes the first-order random shift vanish and the remaining shift \(O(R^{-1})\). At regulator of order \(R^{-1}\), the expected response grows at least linearly in \(R\).
* There is no uniform operator-valued absorption bound over all positive \(Y\), even with zero Hermitian offset. Taking \(Y_\eta=\eta|\psi\rangle\langle\psi|+\eta^{-1}(I-|\psi\rangle\langle\psi|)\) suppresses coupling to the orthogonal complement and makes the expected imaginary resolvent trace grow at least as \(c/\eta\).

These offsets and absorptions are not asserted to have the actual conditional self-energy law of (7). The result rules out a blanket averaging lemma that ignores that law.

Indeed, Schur complementation gives an absorption involving

\[
\operatorname{Im}
\left[z+V(H_{--}-z)^{-1}V^*\right].
\]

Its correlation with the remaining spectral data cannot be replaced by an arbitrary positive matrix while retaining a uniform bound. An offset-dependent estimate with integrable dependence, or a direct joint average over the true self-energy, remains possible.

## Outcome and remaining step

The orbit comparison is a new analytic reduction across genuinely nonuniform cross commutation, and its common-triple cost is small enough to preserve a useful conditional counting target. The paired-sector calculation supplies independent noise but also identifies why ordinary arbitrary-offset Schur averaging is too strong.

The reduced Gaussian ensembles and the joint actual self-energy still lack a central linear-mass bound. General finite \(c_N\), uniform counting moments, and the Sine₂ limit therefore remain unresolved.
