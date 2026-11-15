# Heat-kernel averaging

Date: 2026-11-15. Status: exact reformulation and a counterexample to sharp or dimension-free Gaussian domination. No finite-family Pauli upper-bound theorem is established.

## Equivalent target

For the normalized mean spectral measure \(\overline\mu_N\), define

\[
Q_N(t)=\mathbb E\tau e^{-tH^2}
=\int_{\mathbb R}e^{-tx^2}\,\overline\mu_N(dx).
\]

Tonelli's theorem gives the exact positive-integrand identity

\[
C_N(\eta)
=\frac{\eta}{\pi}\int_0^\infty
e^{-\eta^2t}Q_N(t)\,dt.
\tag{1}
\]

Consequently, a bound

\[
Q_N(t)\leq A_N(1+t)^{-1/2}
\tag{2}
\]

with finite \(A_N\), even depending arbitrarily on \(N\), implies

\[
\sup_{\eta>0}C_N(\eta)\leq A_N/\sqrt\pi.
\]

Here \((1+t)^{-1/2}\leq t^{-1/2}\), and the resulting Gamma integral in (1) is explicit.

This heat-kernel target is equivalent, up to finite constants and harmless small-\(t\) bounds, to the local linear spectral-mass estimate in [density upper bound](density-upper-bound.md). In one direction,

\[
\overline\mu_N([-u,u])\leq e\,Q_N(u^{-2}).
\]

In the other, if \(F_N(u)=\overline\mu_N([-u,u])\leq K_Nu\) near zero, integration by parts yields

\[
Q_N(t)=\int_0^\infty 2tu e^{-tu^2}F_N(u)\,du
\leq \frac{K_N\sqrt\pi}{2\sqrt t}
+O(e^{-c_Nt}).
\]

Thus (2) is a useful alternate formulation, not an easier theorem already proved.

## Failure of Gaussian domination

The tentative bound \(Q(t)\leq(1+2t)^{-1/2}\) for a variance-one Gaussian sum of Hermitian involutions is false even for four independent Pauli terms.

On two qubits, take

\[
H=\frac12\left(
g_1X\otimes I+g_2Y\otimes I+
g_3I\otimes X+g_4I\otimes Y
\right),
\]

with independent standard Gaussian \(g_i\). Then \(\mathbb E\tau H^2=1\). Its eigenvalues are

\[
\frac{\pm r_1\pm r_2}{2},
\qquad
r_1=(g_1^2+g_2^2)^{1/2},\quad
r_2=(g_3^2+g_4^2)^{1/2}.
\]

The independent radii have density \(f(r)=re^{-r^2/2}\), \(r>0\). Only the two difference branches contribute nonzero density at zero, giving

\[
\rho(0)=\int_0^\infty f(r)^2\,dr
=\frac{\sqrt\pi}{4}
>\frac1{\sqrt{2\pi}}.
\]

The density is continuous at zero. Hence

\[
Q(t)\sim\frac{\pi}{4\sqrt t},
\]

whereas \((1+2t)^{-1/2}\sim1/\sqrt{2t}\). The proposed constant-one Gaussian domination fails at large \(t\).

## No dimension-free replacement

More generally, let \(\Gamma_1,\ldots,\Gamma_k\) be trace-zero Hermitian Clifford generators, and use independent Gaussian families \(g,h\). On the tensor product of two such representations put

\[
H_k=\frac1{\sqrt{2k}}
\left(\sum_{a=1}^kg_a\Gamma_a\otimes I
+I\otimes\sum_{a=1}^kh_a\Gamma_a\right).
\]

Again \(\mathbb E\tau H_k^2=1\), and the eigenvalues are the four sign choices \((\pm r\pm s)/\sqrt{2k}\), with equal multiplicity and independent \(\chi_k\) radii. Their density is

\[
f_k(r)=
\frac{2^{1-k/2}}{\Gamma(k/2)}
r^{k-1}e^{-r^2/2}.
\]

The central density is therefore

\[
\rho_k(0)=\frac{\sqrt{2k}}2
\int_0^\infty f_k(r)^2\,dr
=\sqrt{2k}\,2^{-k}
\frac{\Gamma(k-\tfrac12)}{\Gamma(k/2)^2}
\sim\frac{\sqrt k}{2\sqrt\pi}.
\tag{3}
\]

Every fixed \(k\) has finite density, but (3) rules out a universal constant in a variance-normalized heat bound over all independent Pauli families. In fact \(r/\sqrt k,s/\sqrt k\to1\), so the limiting mean spectral measure has an atom of mass one half at zero, with the remaining mass split between \(\pm\sqrt2\).

Adding independent Pauli directions need not decrease central spectral mass: one anticommuting block has vanishing central density for \(k>1\), while adding an independent commuting block produces (3). Thus a monotonicity argument that discards many quartic directions requires a proof beyond independence.

This family is not full quartic SYK, and its large-\(k\) atom does not refute the specified proposition.

## Dependence on the commutation graph

There is an exact reduction for mean spectral moments. Suppose \(A_1,\ldots,A_m\) are Hermitian involutions with

\[
A_iA_j=\varepsilon_{ij}A_jA_i,\qquad
\varepsilon_{ij}\in\{-1,1\},
\]

and let \(H=\sum_i\sigma_i g_iA_i\), with independent centered Gaussian \(g_i\). In the expansion of \(\mathbb E\tau H^{2\ell}\), only words with every label occurring an even number of times survive. Every such word can be reordered using the signs \(\varepsilon_{ij}\), and then reduced with \(A_i^2=I\). Its normalized trace is exactly a sign determined by the pairwise commutation relations. Thus all averaged moments depend only on \((\varepsilon_{ij})\) and \((\sigma_i^2)\).

These moments determine the mean measure. Indeed, \(\|H\|\leq\sum_i|\sigma_i g_i|\) gives finite exponential moments, so moment indeterminacy does not arise. One may therefore replace the original representation by the universal finite twisted group algebra of these involutions, equipped with normalized regular trace, without changing the Gaussian mean density of states. Additional algebraic relations of a particular representation do not change the Gaussian-averaged moments.

This observation may help formulate a finite-family theorem in terms of the commutation graph. It does not establish (2), and neither a proof nor a finite independent-Pauli counterexample to (2) was obtained in this investigation.
