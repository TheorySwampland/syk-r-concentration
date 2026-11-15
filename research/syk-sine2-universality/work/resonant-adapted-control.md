# Resonant averaging and adapted subspace control

Research date: 2026-11-15. Status: new weighted-Gram identities, restricted inverse-moment bounds, and an actual-law obstruction are derived, pending independent review. They do not yet prove the central density bound.

## Outcome

Two previous gaps can now be stated more sharply.

* Adapted vector selection is allowed inside a sufficiently small subspace chosen independently of the selected Gaussian couplings. The inverse-coupling cost has only polynomial dependence on the conditioned remainder, so that cost is integrable under its actual Gaussian law.
* The actual scalar pivot gives exact resonant weighted-Gram averages, even for a bare eigenvector sharing the outside disorder with the opposite block.

The second result cannot be converted into unconditional inverse-damping control. At fixed \(N\), the actual self-energy absorption is \(O(\eta)\) on a positive-probability event, uniformly over every unit vector, including adapted ones. A density proof must therefore retain the relation between small Hermitian Schur eigenvalues and the absorption.

## Actual scalar-pivot averaging of the weighted Gram

Use the paired-sector notation

\[
B_+=tI+B_{0,+},\qquad
B_-=-tI+B_{0,-},\qquad
t\sim N(0,M^{-1}),
\]

where \(t\) is independent of \(B_{0,+},B_{0,-}\). The two unshifted blocks may share their outside quartic coefficients.

For a vector \(\psi\) and selected error map \(T_\psi\), both independent of \(t\), functional calculus gives

\[
\eta\,\mathbb E_t
T_\psi^*\bigl[(B_--E)^2+\eta^2\bigr]^{-1}T_\psi
=
\pi T_\psi^*
(P_\eta*\phi_{1/M})(B_{0,-}-E)T_\psi.
\tag{1}
\]

Here \(P_\eta(x)=\pi^{-1}\eta/(x^2+\eta^2)\), and \(\phi_v\) is the Gaussian density of variance \(v\). In particular,

\[
\eta\,\mathbb E_t
T_\psi^*\bigl[(B_--E)^2+\eta^2\bigr]^{-1}T_\psi
\le
\pi\sqrt{\frac M{2\pi}}\,T_\psi^*T_\psi.
\tag{2}
\]

On \(\|B_{0,-}-E\|\le L\), for \(0<\eta\le1\), the left side of (1) is also at least

\[
\frac\pi2\phi_{1/M}(L+1)\,T_\psi^*T_\psi.
\tag{3}
\]

The lower constant is positive for fixed \(N,L\), but may be very small. It is a mean estimate.

### The bare on-shell version

Choose \(B_{0,+}\psi_j=\varepsilon_j\psi_j\). This eigenbasis is independent of \(t\), while its bare energy is \(E_j=t+\varepsilon_j\). Then

\[
B_--E_j=B_{0,-}-\varepsilon_j-2t.
\]

Consequently the exact on-shell identity is

\[
\eta\,\mathbb E_t
T_{\psi_j}^*\bigl[(B_--E_j)^2+\eta^2\bigr]^{-1}T_{\psi_j}
=
\pi T_{\psi_j}^*
(P_\eta*\phi_{4/M})(B_{0,-}-\varepsilon_j)
T_{\psi_j}.
\tag{4}
\]

This remains valid despite the shared outside disorder: condition on both unshifted blocks before averaging the independent pivot. Its upper constant is \(\pi\sqrt{M/(8\pi)}\). The derivation and related conditional twirls are in [resonant Gram](resonant-gram.md).

## Why inverse absorption cannot be bounded on its own

For every fixed \(N,E\), \(B_--E\) is invertible almost surely, because of its independent scalar Gaussian shift. There are fixed \(\delta,L>0\) for which

\[
\operatorname{dist}(E,\operatorname{spec}B_-)\ge\delta,
\qquad \|V\|\le L
\]

has positive probability. On this event,

\[
Y_+(E+i\eta)
=\eta I+
\eta V\bigl[(B_--E)^2+\eta^2\bigr]^{-1}V^*
\le
\eta(1+L^2/\delta^2)I.
\]

Thus for any possibly fully adapted unit vector \(\psi\), and every \(p>0\),

\[
\mathbb E\langle\psi,Y_+\psi\rangle^{-p}
\ge c_{N,E,p}\eta^{-p}.
\tag{5}
\]

This obstruction uses the actual Schur law, rather than a freely chosen positive matrix regulator.

Likewise, a bounded interval may contain no eigenvalue of \(B_-\) with positive probability. The corresponding projected Gram matrix is then zero. Its unconditional inverse moments cannot be finite. As a fixed-\(N\) window shrinks, the empty-window probability tends to one.

These facts are consistent with the positive mean in (1): rare scalar-pivot resonances dominate that mean. For a fixed vector independent of the bare block, the full product-group symmetry also gives a scalar annealed resolvent, and the bare mean density is the positive smooth convolution
\(\phi_{1/M}*\mu_{B_{0,-}}\).
Such an averaged identity does not supply a typical or inverse-moment lower bound.

## Adapted vectors in an independent subspace

The independence requirement in the earlier single-vector estimates can be weakened.

Let \(\mathcal L\) be a complex subspace of dimension at most \(\ell\), selected from all coefficients except a chosen Gaussian family. Let \(\mathcal E_{\mathcal L}\) be a phase-invariant eligible subset of its unit sphere. Suppose every eligible vector has a selected real Gram matrix bounded below by \(cI_r\). Write the coupling as selected Gaussian noise plus the conditioned mean \(V_0\).

Then, for

\[
0<p<\frac r2-\ell+1,
\]

one has the conditional bound

\[
\mathbb E_{\rm selected}
\left[
\inf_{\psi\in\mathcal E_{\mathcal L}}
\|V^*\psi\|
\right]^{-2p}
\le
C_{N,p,\ell,c}
(1+\|V_0\|)^{2\ell-2}.
\tag{6}
\]

The infimum over an empty eligible set is \(+\infty\). The constant is uniform in the orientation of \(\mathcal L\) and in the eligible subset.

In particular the vector minimizing the coupling may depend on the selected coefficients. What must remain independent is the enclosing subspace and the definition of its eligible set.

### Proof mechanism

The fixed-vector Gaussian small-ball bound is \(Ct^r\), uniformly in the conditioned mean. A projective \(\epsilon\)-net inside the eligible set has at most

\[
\left(\frac{16}{3\epsilon^2}\right)^{\ell-1}
\]

points. On an operator-norm truncation, taking \(\epsilon\) proportional to \(t/\|V\|\) gives

\[
\mathbb P\left(
\inf_{\psi\in\mathcal E_{\mathcal L}}\|V^*\psi\|\le t
\right)
\le
C(1+\|V_0\|)^{2\ell-2}
t^{r-2\ell+2}
\bigl(1+\log(1/t)\bigr)^{\ell-1}
\]

with an additional higher-power tail term. Gaussian operator-norm tails supply the truncation. Integrating this estimate proves (6); the strict exponent condition is necessary for this argument.

The complete argument, including a version that separates the polynomial mean cost from the logarithmic integral, is in [adapted cavity subspace](adapted-cavity-subspace.md).

Since the actual conditioned mean is a Gaussian matrix series, it has every polynomial operator-norm moment. Thus the right side of (6) remains integrable after restoring the full remainder average, even when \(\mathcal L\) depends on all those remaining coefficients.

### Actual quartic choices

Select one fixed inside triple and vary the outside index. The \(q=N-4\) resulting off-diagonal quartics anticommute pairwise, so their real Gram matrix is \(I_q\) for every unit sector vector. No flatness assumption is needed. Therefore all adapted vectors inside any independent complex subspace of dimension

\[
\ell<q/2
\]

have an integrable inverse-squared restricted coupling.

If the sector-flatness criterion is imposed throughout the eligible set, the selected rank improves to \(4q\). For the stronger full-cavity near-flat criterion, it improves to \(r_*=\binom q3+3q\). These extensions use the previously proved Gram identities but control an entire continuum of vector choices, rather than only a fixed eigenbasis.

## A pointwise criterion requiring no vector independence

There is also a deterministic control of cancellation between overlap-three and overlap-one couplings. Write their unnormalized Gaussian coefficient vectors as \(g_3,g_1\), and let \(F_s(\psi)\) be the sector Pauli–bilinear expectation norm. Define

\[
F_{\rm out}(\psi)^2
=\sum_{\substack{|C|=4\\C\subset S^c}}
|\langle\psi,I_2\otimes Q_C\psi\rangle|^2.
\]

The cross Gram matrix between the two coupling families satisfies

\[
\|\mathcal C_{31}(\psi)\|_{\rm F}^2
=4(q-2)F_s(\psi)^2+16F_{\rm out}(\psi)^2.
\tag{7}
\]

Consequently, for every sector unit vector, including one selected from all coefficients,

\[
\begin{aligned}
\|V^*\psi\|^2\ge \frac1M\Big[
&(1-\sqrt8F_s(\psi))\|g_3\|^2\\
&-2\sqrt{4(q-2)F_s(\psi)^2+16F_{\rm out}(\psi)^2}
\,\|g_3\|\,\|g_1\|
\Big].
\end{aligned}
\tag{8}
\]

The remaining overlap-one squared norm is nonnegative and has been discarded. Thus sufficiently small sector and outside quartic expectations give an adaptive lower bound without conditioning on the vector.

For example, if both expectation norms vanish, then
\(\|V^*\psi\|^2\ge M^{-1}\|g_3\|^2\)
pointwise. More generally, Gaussian coefficient-norm bounds turn (8) into simultaneous estimates on an explicitly defined strong near-flat class. The full criticality conditions do not imply the required smallness of each sector's outside-quartic polarization.

## Remaining joint estimate

The new bounds remove vector adaptivity in two precise regimes: an independent low-dimensional enclosing subspace, or the pointwise moment condition in (8). They control total coupling and have an integrable actual Gaussian remainder cost.

Neither argument yet localizes a full Schur-resolvent vector into such a subspace at the required spectral scale, nor supplies the needed lower bound after resonant projection. Equations (1)–(5) show that an unconditional inverse-damping strategy cannot fill that gap.

A valid central-density estimate must retain the joint event that the Hermitian Schur part is close to zero and its correlated absorption is small. No bound for that joint event, and no general finite \(c_N\) conclusion, is claimed here.
