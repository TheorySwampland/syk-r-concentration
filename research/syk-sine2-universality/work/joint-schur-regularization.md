# Joint Schur regularization

Research date: 2026-11-15. Status: the normalized Schur criterion, actual pole-response estimate, and comparison-model Wegner theorem are derived, pending independent review. The balanced contribution of the full quartic ensemble remains unbounded by current arguments.

## A positive finite-regulator criterion

Write the actual paired-sector Hamiltonian as

\[
H=\begin{pmatrix}B_+&V\\V^*&B_-\end{pmatrix},
\qquad z=E+i\eta,
\]

with both sectors of dimension \(d=D/2\). Put

\[
G_-=(B_--z)^{-1},\quad L=VG_-,
\quad Z=I+LL^*,\quad C=Z^{-1/2},
\]

and define the Hermitian normalized Schur matrix

\[
F_\eta
=C\left[B_+-E-\operatorname{Re}(VG_-V^*)\right]C.
\tag{1}
\]

The ordinary Schur complement is
\(S=Z^{1/2}(F_\eta-i\eta)Z^{1/2}\).
Let

\[
A_\eta=\operatorname{Im}\operatorname{Tr}G_-,
\qquad
B_\eta=\operatorname{Im}\operatorname{Tr}(F_\eta-i\eta)^{-1},
\qquad
C_\eta^{\rm full}=\operatorname{Im}\operatorname{Tr}(H-z)^{-1}.
\]

An exact resolvent identity gives

\[
C_\eta^{\rm full}=A_\eta+B_\eta+\mathcal E_\eta,
\qquad
|\mathcal E_\eta|\le2\sqrt{A_\eta B_\eta}.
\tag{2}
\]

Therefore

\[
C_\eta^{\rm full}\le2(A_\eta+B_\eta),
\qquad
B_\eta\le2C_\eta^{\rm full}+2A_\eta.
\tag{3}
\]

The actual bare block has its independent scalar Gaussian pivot, so its normalized mean Poisson trace is uniformly bounded. Consequently the full central-density upper bound is equivalent, up to finite constants and this controlled bare term, to

\[
\sup_{\eta\downarrow0}
\mathbb E\frac1d\operatorname{Tr}
\frac{\eta}{F_\eta^2+\eta^2I}<\infty.
\tag{4}
\]

This criterion keeps the correlated Hermitian and imaginary Schur parts together. It does not ask for the impossible inverse-absorption estimate.

### The cancellation in (2)

The block trace identity is

\[
\operatorname{Tr}(H-z)^{-1}
=\operatorname{Tr}G_-+
\operatorname{Tr}\!\left[
S^{-1}(I+VG_-^2V^*)\right].
\]

Writing \(T=CL\), one has \(TT^*\le I\). The difference between
\(I+VG_-^2V^*\)
and \(Z\) produces

\[
\mathcal E_\eta
=2\eta\,\operatorname{Re}
\operatorname{Tr}\!\left[
(F_\eta-i\eta)^{-1}T G_-T^*
\right].
\]

Hilbert–Schmidt Cauchy–Schwarz and the two Ward identities give the bound in (2). No independence assumption is used in this calculation.

## Normalization removes the bare-pole norm blowup

The normalized matrix is an actual Hermitian compression. With
\(J=CVG_-\), one has \(CC^*+JJ^*=I\), and

\[
F_\eta
=[C,J]\,
\operatorname{diag}(B_+-E,E-B_-)\,
[C,J]^*.
\tag{5}
\]

Thus

\[
\|F_\eta\|_{\rm op}
\le\max\{\|B_+-E\|_{\rm op},\|B_--E\|_{\rm op}\},
\tag{6}
\]

uniformly in \(V\) and \(\eta\). In the normalized SYK ensemble these norms have \(O_{L^p}(\sqrt N+|E|)\) bounds for every fixed \(p\).

Equivalently, with the isometry

\[
U=\begin{pmatrix}
C\\-(B_--\overline z)^{-1}V^*C
\end{pmatrix},
\]

one has \(F_\eta=U^*(H-E)U\). The isometry depends on the opposite block and the coupling, and hence cannot be treated as an independent random compression.

Conditionally on those variables, the independent sector noise appears as \(CW_+C\). The covariance and offset remain correlated through \(C\). Bounded operator norm in (6) is not a density bound.

## Real crossings: only the balanced region has a large pivot cost

Use the actual scalar pivot

\[
B_+(t)=tI+A,\qquad B_-(t)=-tI+C_0.
\]

At a real Schur zero, assume \(B_-(t)-E\) is invertible and let \(u\) be a unit Schur-kernel vector. Put

\[
w=\|(B_-(t)-E)^{-1}V^*u\|^2.
\]

The energy and pivot derivatives of the real Schur matrix are

\[
\partial_E S=-\left[I+V(B_--E)^{-2}V^*\right],
\qquad
\partial_t S=I-V(B_--E)^{-2}V^*.
\]

After normalizing the corresponding full eigenvector,

\[
\frac{d\lambda_{\rm full}}{dt}
=\frac{1-w}{1+w}.
\tag{7}
\]

The Gaussian pivot coarea weight is therefore

\[
f_t(t)\frac{1+w}{|1-w|}.
\tag{8}
\]

In particular the ratio is at most \(3\) when \(w\le1/2\) or \(w\ge2\). Large virtual norm near a bare pole cancels between the energy and pivot Jacobians. It does not itself produce a divergent density cost.

The direct full-matrix Hellmann–Feynman formula extends the unbalanced estimate through points not covered by this Schur chart. One-dimensional root counting proves that the spectral contribution of eigenvectors with sector imbalance at least \(1/3\) has mean density bounded by

\[
3\sqrt{\frac{M}{2\pi}}.
\tag{9}
\]

The remaining root weight is concentrated near \(w=1\), or equivalently near equal norms of the two sector components. If \(\Pi_\delta=\mathbf1_{[E-\delta,E+\delta]}(B_-)\), a balanced root with \(w\le2\) necessarily obeys

\[
\|\Pi_\delta V^*u\|\le\sqrt2\,\delta.
\]

Thus a root close to a bare pole must select a weakly coupled resonant direction. Treating that selected vector as independent of \(V\) would remove an essential correlation. The full derivation and the exact normalized form of (3) are in [joint Schur coarea](joint-schur-coarea.md).

## An actual averaged bound on resonant pole directions

Isolate a bare opposite-sector eigenpair \(B_-v_j=\mu_jv_j\), and put \(w_j=Vv_j\). Remove its pole from the remaining self-energy and call the resulting plus-sector resolvent \(G_0\). It has nonnegative imaginary part. If
\(\alpha=w_j^*G_0w_j\),
Woodbury gives

\[
w_j^*G_{++}w_j
=\frac{\alpha(\mu_j-z)}{\mu_j-z-\alpha}.
\]

Passivity implies the exact estimate

\[
0\le
\operatorname{Im}(w_j^*G_{++}w_j)
\le\frac{|\mu_j-z|^2}{\eta}.
\tag{10}
\]

Hence for \(|\mu_j-E|\le L_0\eta\), the right side is at most
\((1+L_0^2)\eta\),
although the bare self-energy pole itself has size \(1/\eta\). All other bare poles remain in \(G_0\); they are not discarded.

The vector \(h_j=w_j/\|w_j\|\) depends on \(V\). Nevertheless (10) is pointwise. For a bare eigenvector, the common-triple Gaussian frame gives

\[
\mathbb E_V\|Vv_j\|^{-2}\le\frac M{q-2},
\qquad q=N-4,
\]

without a flatness assumption. Averaging the independent scalar pivot then gives the actual joint estimate

\[
\frac1d\mathbb E
\sum_{j:\,|\mu_j-E|\le L_0\eta}
\operatorname{Im}\langle h_j,G_{++}h_j\rangle
\le
\frac{2L_0(1+L_0^2)}{\sqrt{2\pi}}
\frac{M^{3/2}}{q-2}\eta^2.
\tag{11}
\]

This is quantitative regularization of the coupled Hermitian and imaginary Schur terms under their true law. A matrix version controls a whole resonant coupling range. It does not control the full trace in directions outside that range, and the vectors \(h_j\) are not an orthonormal basis.

The exact matrix inequality and averaging proof are in [joint Schur pole](joint-schur-pole.md).

## A larger comparison class where the joint estimate closes

There is a uniform finite-dimensional theorem for complete Gaussian cross-block noise. Let

\[
\mathcal H=
\begin{pmatrix}
tI_k+A&X\\
X^*&-tI_\ell+B
\end{pmatrix},
\]

where \(A,B\) are arbitrary fixed Hermitian matrices, \(t\) is Gaussian, and every real and imaginary part of \(X_{ij}\) is an independent Gaussian. Suppose their standard deviations are at least \(\sigma_{\min}>0\), and put \(m=1+2k\ell\).

For a normalized eigenvector \((u,v)\), the unscaled derivative identity is

\[
(\|u\|^2-\|v\|^2)^2
+4\sum_{i,j}|u_i|^2|v_j|^2=1.
\tag{12}
\]

Thus the Gaussian-coordinate eigenvalue gradient is uniformly at least \(\sigma_{\min}\). Coarea and polynomial root counting give the offset-independent Wegner estimate

\[
\frac1{k+\ell}\mathbb E\operatorname{Tr}\mathbf1_I(\mathcal H)
\le
\frac{(k+\ell+4k\ell)\sqrt m}
{(k+\ell)\sigma_{\min}\sqrt{2\pi}}\,|I|.
\tag{13}
\]

The rank-two nature of an off-diagonal coefficient does not invalidate root counting: for fixed other coefficients, the determinant polynomial can be identically zero only at finitely many exceptional energies. At all other energies its degree in that coefficient is at most two. Persistent multiplicities are handled through almost-everywhere differentiability of the ordered eigenvalues.

This theorem treats arbitrary block dimensions and arbitrary fixed offsets while preserving the joint Schur correlation. Its proof is included in the pole note.

## Why the comparison frame cannot hold uniformly for full q4

Replacing complete cross-block Gaussian noise by actual quartic noise would require a suitable real bilinear frame bound on balanced sector vectors. The relevant derivatives are

\[
2\operatorname{Re}\langle u,T_Av\rangle,
\]

because the quartic coefficients are real. One cannot replace their squares by full complex modulus squares without establishing independent imaginary directions.

A uniform positive frame bound is false for the actual ensemble. The [exact stabilizer certificates](stabilizer-rank-witness.md) prove quartic-flat simple critical zeros at \(N=26\). The [Reed–Muller lift](rm32-rank-lift.md), combined with Golay blocks, proves such genuine simple critical zeros at every target \(N=8k+2\) with \(k\ge6\).

At each such state, every quartic expectation vanishes. For any quartic pivot, its two sector weights are therefore exactly \(1/2\), and every actual off-diagonal first derivative vanishes. The same is true of the independent sector-noise derivatives. These are actual balanced critical points, not merely pure vectors that were never shown to be eigenstates.

Whenever the chosen bare block is invertible, (7) places the witness at \(w=1\). Bare-block invertibility is not asserted for every certificate and every pivot; the full-matrix sector balance and vanishing-gradient statements do not require it.

The certified examples have high-rank Hessians and are locally integrable by their separate proofs. They refute uniform first-order exclusion, not density finiteness. The actual route must average neighborhoods of degenerate balanced crossings rather than assume that the comparison-model frame survives.

## Remaining target

The positive criterion (4) removes unbounded bare-pole offsets, and (11) controls the actual response along resonant coupling directions. The unbalanced part already has the explicit bound (9).

What remains is the mean near-zero spectral mass of the normalized Schur compression in the balanced region, including directions not controlled by the resonant coupling range. Current estimates neither bound that contribution nor its neighborhoods near multiple zeros. General finite \(c_N\) and the Sine₂ limit remain unresolved.
