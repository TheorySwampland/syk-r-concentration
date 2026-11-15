# Density through an orthogonal matrix pencil

Research date: 2026-11-15. Status: an all-regulator sufficient theorem and exact boundary formula are established, pending independent review. Integrability of the required condition number for the full orthogonal Pauli family remains unproved. No counterexample within that family was found.

Subsequent [regulator-displacement analysis](regulator-displacement.md) gives a direct alternative target, proves the sharper bound \(\kappa_*\le\sum_\lambda\|P_\lambda\|_{\rm op}\), and records why second-moment conditioning is too strong even inside the orthogonal Pauli class. The original all-regulator theorem below remains valid.

## Exact target

The universal chiral construction in [Pauli density bridge](pauli-density-bridge.md) preserves the mean spectral law of the full independent Gaussian Pauli sum and reduces its central density to

\[
B=tI_n+A(y),\qquad
A(y)=\sum_{i=1}^{m-1}\sigma_i y_iC_i.
\]

The scalar \(t\) is an independent centered Gaussian with density \(f_0\). Each real coefficient \(C_i\) is orthogonal, is symmetric or skew-symmetric, and commutes or anticommutes with every other coefficient. The central Poisson average is

\[
q_\eta(A)
=\frac1{\pi n}\int_{\mathbb R}
f_0(t)\sum_{j=1}^n
\frac{\eta}{s_j(tI+A)^2+\eta^2}\,dt.
\tag{1}
\]

The original mean density is \(\mathbb E_yq_\eta(A(y))\). The normalized trace of the Hermitian chiral matrix agrees with the average over these \(n\) singular values.

The independent scalar shift in (1) acts on a generally nonnormal matrix. Ordinary Hermitian spectral averaging therefore does not apply.

## A sufficient theorem uniform in the regulator

For a diagonalizable complex matrix \(A\), define

\[
\kappa_*(A)
=\inf_{A=V\Lambda V^{-1}}
\|V\|_{\rm op}\|V^{-1}\|_{\rm op},
\]

where \(\Lambda\) is diagonal. Then, for every \(\eta>0\),

\[
q_\eta(A)\le\|f_0\|_\infty\,\kappa_*(A).
\tag{2}
\]

Consequently

\[
\boxed{\quad
\mathbb E_y\kappa_*(A(y))<\infty
\quad\Longrightarrow\quad
\sup_{\eta>0}\mathbb E_yq_\eta(A(y))<\infty.
\quad}
\tag{3}
\]

Combined with the already established positive extended boundary limit, (3) would prove finite positive central density for the full quartic ensemble. The constants may depend on \(N\).

### Proof of the bound

Fix a diagonalization with condition number \(\kappa\). Singular-value inequalities give, with consistent ordering,

\[
s_j(tI+A)\ge\kappa^{-1}s_j(tI+\Lambda).
\]

Sum before integrating; the ordering of the numbers \(|t+\lambda_j|\) may change with \(t\). This yields

\[
q_\eta(A)
\le\frac{\|f_0\|_\infty}{\pi n}
\sum_{j=1}^n
\int_{\mathbb R}
\frac{\kappa^2\eta}
{(t+\operatorname{Re}\lambda_j)^2
+(\operatorname{Im}\lambda_j)^2+\kappa^2\eta^2}\,dt.
\]

Each integral is

\[
\frac{\pi\kappa^2\eta}
{\sqrt{(\operatorname{Im}\lambda_j)^2+\kappa^2\eta^2}}
\le\pi\kappa.
\]

Taking the infimum over diagonalizations proves (2).

This argument supplies the uniform integrability that a pointwise conditional boundary formula alone does not provide.

## Generic diagonalizability is available

Generic diagonalizability itself is not the missing hypothesis in (3).

Let \(\mathcal L_{\mathbb C}\) be the complex span of the \(C_i\). Its Hermitian real form is obtained by assigning real coefficients to the symmetric \(C_i\) and purely imaginary coefficients to the skew-symmetric \(C_i\). That real form is Zariski dense in \(\mathcal L_{\mathbb C}\), and every matrix in it is diagonalizable.

The diagonalizable locus is constructible: it is the projection of the algebraic conditions \(AV=V\Lambda\), with \(\Lambda\) diagonal and \(\det V\ne0\). A dense constructible subset contains a nonempty Zariski-open subset. Hence diagonalizable matrices contain a nonempty Zariski-open subset of \(\mathcal L_{\mathbb C}\).

The original real span of the \(C_i\) is also Zariski dense in this complex span. Its Gaussian measure therefore assigns zero mass to the algebraic complement. Thus \(A(y)\) is diagonalizable almost surely, although its diagonalizing condition number can diverge near the exceptional set.

The construction and its role in (3) are detailed further in [scalar-shift density](scalar-shift-density.md).

## Exact conditional boundary value

Suppose \(A\) is real and all its real eigenvalues are semisimple. Let \(P_\lambda\) be the spectral projector of a real eigenvalue \(\lambda\), and let \(\|\cdot\|_*\) denote nuclear norm. Then

\[
\lim_{\eta\downarrow0}q_\eta(A)
=\frac1n\sum_{\lambda\in\operatorname{spec}(A)\cap\mathbb R}
f_0(-\lambda)\|P_\lambda\|_*.
\tag{4}
\]

To derive the weight, choose orthonormal bases \(R,L\) of the right and left eigenspaces of \(\lambda\). Semisimplicity makes \(L^TR\) invertible. The singular values tending to zero at \(t=-\lambda\) have first-order slopes equal to the singular values of \(L^TR\). Integrating each resulting Lorentzian gives the reciprocal slope.

Since

\[
P_\lambda=R(L^TR)^{-1}L^T,
\]

the sum of reciprocal slopes is exactly \(\|P_\lambda\|_*\). For a simple eigenvalue, normalized right and left eigenvectors give

\[
\|P_\lambda\|_*=\kappa_\lambda
=\frac1{|l^Tr|}.
\]

A defective real eigenvalue makes the fixed-\(A\) boundary diverge: a Jordan block of size \(r>1\) produces a singular value of order at most \(|t+\lambda|^r\), whose Poisson integral grows at least as a positive multiple of \(\eta^{1/r-1}\).

Equation (4) is a conditional statement. Integrability of its right side alone does not justify exchanging the limit with the \(y\)-average; exceptional neighborhoods may carry boundary mass that vanishes for each fixed generic \(A\). Bound (2) avoids that issue if its expectation is finite.

## A spectral-projector version of the sufficient hypothesis

If \(A\) has \(r\) distinct eigenvalues, select an orthonormal basis separately in each right eigenspace and concatenate the bases to form \(V\). Then

\[
\|V\|_{\rm op}^2\le r,
\qquad
\|V^{-1}\|_{\rm op}^2
\le\sum_\lambda\|P_\lambda\|_{\rm op}^2.
\]

Therefore

\[
\kappa_*(A)
\le
\left(r\sum_\lambda\|P_\lambda\|_{\rm op}^2\right)^{1/2}
\le\sqrt r\sum_\lambda\|P_\lambda\|_{\rm op}.
\tag{5}
\]

The sum includes nonreal eigenvalues. An integrable bound for all these projectors is sufficient for (3), whereas the real-eigenvalue sum in (4) only describes the pointwise boundary.

The condition number is scale invariant:
\(\kappa_*(rA)=\kappa_*(A)\) for nonzero real \(r\).
Thus its Gaussian expectation reduces to an angular integrability question on the coefficient sphere. The problem is not a Gaussian tail at large coefficient norm; it is the behavior near defective angular strata.

## Weighted coarea identifies the unresolved stratum

There is also a useful local formulation that does not demand a global diagonalization estimate. Put

\[
p(t,y)=\det(tI+A(y)).
\]

At a simple real eigenvalue, the eigenvalue condition number is

\[
\kappa_\lambda
=
\frac{\|\operatorname{adj}(\lambda I-A)\|_{\rm F}}
{|\partial_\lambda\det(\lambda I-A)|}.
\]

Root coarea cancels the denominator. With smooth compactly supported parameter weights, the integrated real-eigenvalue contribution becomes a determinant-zero integral weighted by the Frobenius norm of the adjugate. The exact formula is derived in [orthogonal condition number](orthogonal-condition-number.md).

At a matrix of corank one, the product of the nonzero singular values stays bounded away from zero locally, so the small singular value is comparable to \(|p|\). If any coefficient derivative of \(p\), including the scalar-shift derivative, is nonzero, then \(p\) is a local coordinate. Ordinary change of variables gives local \(O(t)\) small-singular-value mass. This includes a generic Jordan unfolding even when the scalar-shift derivative itself vanishes.

The remaining corank-one obstruction is explicit. If \(u,v\) are left and right nullvectors, it requires

\[
u^Tv=0,\qquad
u^TC_iv=0\quad\text{for every }i.
\tag{6}
\]

At higher corank, the adjugate vanishes and the spectral weight must be retained through resolution. An unweighted determinant threshold remains insufficient, as the actual quartic multiplicity witness in [full density criterion](full-density-criterion.md) already shows.

Neither orthogonality nor pairwise scalar commutation has yet been proved to give integrable estimates on all strata satisfying (6), or on all higher-corank strata. The nine-Pauli critical example prevents replacing this task by a universal Hessian-rank-three assertion.

## What the coefficient structure must accomplish

The transpose-stable Toeplitz pencil from the preceding note fails because the same reverse-path variable controls several links of a Jordan chain. Its condition number has a nonintegrable singularity. Independent Pauli directions do not permit that example to be imported without changing the ensemble.

In elementary Pauli raising/lowering configurations, independent reverse coefficients instead produce several separate square-root singularities, each locally integrable. That observation is consistent with (3), but it is not a proof for a general commutation graph. No theorem showing that every orthogonal Pauli exceptional stratum has sufficient independent unfolding directions was established here.

The actual remaining sufficient statement is now concrete:

\[
\mathbb E\inf_{A(y)=V\Lambda V^{-1}}
\|V\|_{\rm op}\|V^{-1}\|_{\rm op}<\infty
\]

for the specified independent orthogonal coefficient family, or a weaker direct uniform bound on (1). Proving either with arbitrary finite-\(N\) constants would close the finite-density clause. A quantitative microscopic counting theorem would require additional uniform constants and higher count moments.
