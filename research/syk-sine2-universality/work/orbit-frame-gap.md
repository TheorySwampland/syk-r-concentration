# A conditional gap for equivariant residual frames

Date: 2026-11-15. Status: an exact representation-theoretic Poincaré bound for equivariant vector fields on every regular invariant fiber, pending independent review. This is not a gap for scalar spectral observables and does not imply spectral universality.

## Result

Let \(\Sigma\) be a regular fiber of the five statistics from [one-body control](one-body-control.md), and let \(\mu_\Sigma\) be its conditional Gaussian probability on any connected component. Write \(Q=Q_4\). The conditional Dirichlet form is
\[
\mathcal E_\Sigma(f,f)=\frac12\int_\Sigma
\|Df\,Q\|_{\mathrm{HS}}^2\,d\mu_\Sigma
\]
for a vector-valued function \(f:\Sigma\to V_\mathbb C\), where \(V=\Lambda^4\mathbb R^N\).

Suppose \(f\) is equivariant:
\[
f(gJ)=g f(J),\qquad g\in SO(N).
\tag{1}
\]
Then its conditional mean is zero and
\[
\boxed{\quad
\mathcal E_\Sigma(f,f)\ge
\lambda_\Sigma\|f\|_{L^2(\mu_\Sigma)}^2,\qquad
\lambda_\Sigma=
\frac{N-4}{4M\min\{r,\,4r/N+\sqrt F\}}.
\quad}
\tag{2}
\]
The values \(r,F\) are fixed on the fiber. In particular \(\lambda_\Sigma\ge cN^{-2}\) on the typical invariant-value event of [fiber curvature path](fiber-curvature-path.md). Without a bound for \(F\), the simpler estimate
\[
\lambda_\Sigma\ge\frac{N-4}{4Mr}
\tag{3}
\]
still holds.

The residual semigroup \(\mathsf P_t^\Sigma\) preserves equivariance, so
\[
\boxed{\qquad
\|\mathsf P_t^\Sigma f\|_{L^2(\mu_\Sigma)}
\le e^{-\lambda_\Sigma t}\|f\|_{L^2(\mu_\Sigma)}.
\qquad}
\tag{4}
\]
This applies to the actual frames \(\Psi Qq(z)\) and \(\Psi Qq'(z)\), with invariant scalar \(\Psi\). It needs no uniform lower bound for their Gram matrix over the whole fiber.

## Tangent rotation fields

Let \(K_{ij}\) be the real skew matrix acting by
\[
K_{ij}e_j=e_i,\qquad K_{ij}e_i=-e_j,
\]
and zero on the other coordinates. These form an orthonormal basis of \(\mathfrak{so}(N)\) for
\[
\langle S,T\rangle_{\mathfrak{so}}
=\tfrac12\operatorname{Tr}(S^*T).
\]
On four-forms write \(B_{ij}=\rho(K_{ij})\). The induced coefficient vector fields are
\[
\xi_{ij}(J)=B_{ij}J.
\]
All five fiber statistics are \(SO(N)\)-invariant. Hence each \(\xi_{ij}\) is tangent to the fiber and
\[
Q\xi_{ij}=\xi_{ij}.
\tag{5}
\]
Differentiating (1) along the group gives
\[
Df(J)[\xi_{ij}(J)]=B_{ij}f(J).
\tag{6}
\]

The elementary exterior-power Casimir identity is
\[
\sum_{i<j}B_{ij}^*B_{ij}=4(N-4)I_V.
\tag{7}
\]
Indeed, on an increasing wedge basis vector, \(B_{ij}\) changes it with amplitude one precisely when exactly one of \(i,j\) belongs to its four-set. There are \(4(N-4)\) such pairs. Each square is diagonal in that basis, proving (7).

## The orbit covariance bound

Let \(h=J/\sqrt M\), and let \(L_{ij}=\langle\iota_i h,\iota_jh\rangle\). For an arbitrary real skew matrix \(S\), the four-slot representation gives
\[
\|\rho(S)h\|^2
\le4\langle h,\rho(S^*S)h\rangle
=4\operatorname{Tr}(S^*SL)
\le8\|L\|\,\|S\|_{\mathfrak{so}}^2.
\]
Thus the coefficient-space orbit covariance satisfies
\[
A_J:=\sum_{i<j}\xi_{ij}\xi_{ij}^\top
\preceq8M\|L\|\,Q.
\tag{8}
\]
The \(Q\) on the right is justified by the tangency in (5). Also
\[
\|L\|\le \frac{4r}{N}+\sqrt F,\qquad
\|L\|\le r.
\tag{9}
\]
The second bound follows from \(\|\iota_a h\|\le\|h\|\) for every unit one-form \(a\): after rotating \(a\) to a coordinate vector, contraction retains exactly the wedge coefficients containing that coordinate.

Combine (6)–(8), with the Hilbert–Schmidt norm in the vector output:
\[
\begin{aligned}
4(N-4)\|f(J)\|^2
&=\sum_{i<j}\|Df[\xi_{ij}]\|^2\\
&=\operatorname{Tr}(Df\,A_J(Df)^*)\\
&\le8M\|L\|\,\|Df\,Q\|_{\mathrm{HS}}^2.
\end{aligned}
\tag{10}
\]
Dividing by two for the Dirichlet-form normalization and using the fiber-constant bound in (9) proves (2)–(3). This is a pointwise comparison before integration; no concentration, global curvature, or inverse Gram estimate is used.

## Conditional mean and semigroup

The connected group \(SO(N)\) acts within each connected component of \(\Sigma\). The conditional Gaussian measure is invariant under this action, because the ambient Gaussian law, the fiber statistics, and their coarea Jacobian are invariant. Therefore
\[
\int_\Sigma f\,d\mu_\Sigma
=g\int_\Sigma f\,d\mu_\Sigma
\]
for every \(g\in SO(N)\). The representation \(\Lambda^4\mathbb R^N\) has no nonzero invariant vector for \(N\ge18\), so the mean is zero.

The residual generator and semigroup commute with \(SO(N)\), and consequently preserve (1). On a fixed compact regular component, the smooth coefficients justify the energy identity
\[
\frac d{dt}\|\mathsf P_t^\Sigma f\|_2^2
=-2\mathcal E_\Sigma(\mathsf P_t^\Sigma f,\mathsf P_t^\Sigma f).
\]
Apply (2) and integrate to obtain (4). Approximation extends this to the equivariant \(L^2\) subspace. In particular,
\[
\left|
\mathbb E_{\mu_\Sigma}\langle f(J_0),g(J_t)\rangle
\right|
\le e^{-\lambda_\Sigma t}\|f\|_2\|g\|_2
\tag{11}
\]
for stationary residual dynamics and equivariant fields.

At fixed nonreal sources, the resolvent frame and any fixed product of spectral traces are smooth on a compact regular component. Multiplication by an invariant scalar preserves equivariance, so the fields in the statement satisfy the hypotheses.

## Why this is not eigenvalue relaxation

The estimate controls a nontrivial coefficient representation. Scalar spectral observables are invariant under \(SO(N)\); their derivatives along all \(\xi_{ij}\) vanish, so (10) supplies no lower bound for them.

This distinction has an exact model. The pure orbit generator
\[
\mathscr L_{\mathrm{orb}}=\tfrac12\sum_{i<j}\xi_{ij}^2
\]
acts on an equivariant vector field by
\[
\mathscr L_{\mathrm{orb}}f=-2(N-4)f.
\]
Its frame correlations therefore decay exponentially. Nevertheless its paths are Spin conjugations of the initial Hamiltonian, so every eigenvalue is fixed for all time.

Thus covariance-frame orientation can relax even when the spectrum does not move at all. The conditional gap (2) for the full residual process is a valid quantitative statement, but does not identify the same-Hamiltonian scalar contact \(f^\top g\) or give a gap for invariant spectral functions. A universality argument still needs a comparison after this symmetry-driven orientation relaxation has been accounted for.

The Sine₂ and canonical-density requirements remain unresolved.

The subsequent [horizontal diffusion construction](spin-horizontal-diffusion.md) removes the orbit covariance smoothly while preserving the entire eigenvalue-path law. The contact frame is unchanged, but the present orbit-based gap does not transfer to the horizontal form. It therefore isolates the additional invariant-spectral estimate that is still needed.
