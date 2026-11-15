# Scalar-shift density and nonnormal conditioning

Research date: 2026-11-15. Status: exact boundary formula and a sufficient uniform-integrability criterion are proved below, pending independent review. The required condition-number integrability for every orthogonal Pauli pencil is not proved.

## Setting

The chiral reduction in [Pauli density bridge](pauli-density-bridge.md) gives

\[
B=tI_n+A,\qquad
A=\sum_{\alpha=1}^m \sigma_\alpha g_\alpha C_\alpha,
\]

where \(t\) is an independent Gaussian with variance \(\sigma_0^2>0\), each \(C_\alpha\) is real orthogonal, and

\[
C_\alpha^T=\epsilon_\alpha C_\alpha,\qquad
C_\alpha C_\beta=\epsilon_{\alpha\beta}C_\beta C_\alpha,
\qquad \epsilon_\alpha,\epsilon_{\alpha\beta}\in\{\pm1\}.
\]

Write \(f_0(t)=(2\pi\sigma_0^2)^{-1/2}e^{-t^2/(2\sigma_0^2)}\). For fixed \(A\), the conditional central Poisson average of the normalized chiral Hermitian matrix is

\[
q_\eta(A)
=\frac1{\pi n}\int_{\mathbb R}f_0(t)
\operatorname{Tr}\frac{\eta}{B(t)B(t)^T+\eta^2I}\,dt.
\tag{1}
\]

The normalization \(1/n\), rather than \(1/(2n)\), already includes the paired singular values of the \(2n\)-dimensional chiral matrix.

## Conditional boundary formula

Assume first that every real eigenvalue of \(A\) is semisimple. Let \(P_\lambda\) be its algebraic spectral projector. Then

\[
\lim_{\eta\downarrow0}q_\eta(A)
=
\frac1n\sum_{\lambda\in\operatorname{spec}(A)\cap\mathbb R}
f_0(-\lambda)\,\|P_\lambda\|_*,
\tag{2}
\]

where \(\|\cdot\|_*\) denotes the nuclear norm. The sum is over distinct real eigenvalues.

For a simple real eigenvalue, choose unit real right and left eigenvectors \(r_\lambda,l_\lambda\). Then

\[
\|P_\lambda\|_*
=\frac1{|l_\lambda^Tr_\lambda|}
=:\kappa_\lambda,
\]

so (2) becomes the scalar Gaussian density weighted by the ordinary eigenvalue condition numbers.

### Proof at a semisimple eigenvalue

Put \(t_0=-\lambda\), and choose matrices \(R,L\) whose columns are orthonormal bases of the right and left kernels of \(B(t_0)\), of common dimension \(r\). Semisimplicity is equivalent to invertibility of

\[
K=L^TR.
\]

Indeed, singularity of this overlap matrix would give a nonzero right kernel vector in the range of \(B(t_0)\), hence a nontrivial Jordan chain.

Use orthonormal completions of \(R,L\). In the resulting two-sided block coordinates,

\[
B(t_0+u)=
\begin{pmatrix}
uK&uK_{12}\\
uK_{21}&B_{22}+uK_{22}
\end{pmatrix},
\]

with \(B_{22}\) invertible. Schur elimination by matrices tending to the identity shows that its \(r\) small singular values satisfy

\[
s_j(B(t_0+u))
=|u|\,s_j(K)+O(u^2).
\]

Each contributes

\[
\lim_{\eta\downarrow0}
\int f_0(t_0+u)
\frac{\eta}{s_j(B(t_0+u))^2+\eta^2}\,du
=\frac{\pi f_0(t_0)}{s_j(K)}.
\]

The projector is \(P_\lambda=R K^{-1}L^T\), so its nonzero singular values are those of \(K^{-1}\). Summing gives (2). Away from the finitely many real eigenvalues, the integrand tends to zero; on the tails, \(s_{\min}(tI+A)\ge |t|-\|A\|\) gives an integrable bound.

If \(A\) has a defective real eigenvalue with a Jordan block of size \(r\ge2\), then (1) diverges. Near the corresponding scalar shift, one singular value is bounded above by \(C|u|^r\). Integration on \(|u|\le c\eta^{1/r}\) gives a lower bound of order \(\eta^{1/r-1}\). Thus defective real eigenvalues are genuinely singular conditional remainders, even though they can occur on a Gaussian-null set of the full coefficient space.

## Generic diagonalizability is available

The symmetric/skew-symmetric decomposition alone ensures that \(A\) is diagonalizable over \(\mathbb C\) for almost every real Gaussian coefficient vector. Pairwise scalar commutation is not needed for this assertion.

To see this, complexify the coefficient space. Multiply the coordinates of skew-symmetric basis matrices by \(i\); the resulting real form consists entirely of Hermitian matrices. It is Zariski dense in the complexified coefficient space. The set of diagonalizable complex matrices is constructible: it is the projection of the algebraic parameter set \(A=V\Lambda V^{-1}\), with \(V\) invertible and \(\Lambda\) diagonal. Hence its pullback to the coefficient space is constructible and Zariski dense, and contains a nonempty Zariski-open subset. Its complement is contained in a proper algebraic set, which has zero measure under the original real Gaussian coefficient law.

Persistent eigenvalue multiplicities are allowed. Formula (2) uses the projector nuclear norm precisely to cover semisimple multiplicity without selecting an arbitrary eigenbasis inside the repeated eigenspace.

Generic diagonalizability does not justify taking the expectation of (2). Near the exceptional algebraic set the condition numbers may be nonintegrable.

## A uniform-integrability bound

For a diagonalizable complex matrix \(A\), define its optimal eigenbasis condition number by

\[
\kappa_*(A)
=
\inf_{A=V\Lambda V^{-1}}
\|V\|_{\mathrm{op}}\|V^{-1}\|_{\mathrm{op}},
\tag{3}
\]

where \(\Lambda\) is diagonal. Then, for every \(\eta>0\),

\[
q_\eta(A)\le \|f_0\|_\infty\,\kappa_*(A).
\tag{4}
\]

### Proof

Fix a diagonalization with condition number \(\kappa\). Singular-value comparison under multiplication by \(V,V^{-1}\) gives, in matching order,

\[
s_j(tI+A)\ge \kappa^{-1}|t+\lambda_j|.
\]

The matching order may depend on \(t\). Sum first to obtain the order-independent inequality

\[
\sum_j\frac{\eta}{s_j(tI+A)^2+\eta^2}
\le
\sum_j\frac{\kappa^2\eta}{|t+\lambda_j|^2+\kappa^2\eta^2}.
\]

Now integrate each term on the right, using any fixed enumeration of the eigenvalues:

\[
\begin{aligned}
\int_{\mathbb R}f_0(t)
\frac{\kappa^2\eta}{|t+\lambda_j|^2+\kappa^2\eta^2}\,dt
&\le
\|f_0\|_\infty
\int_{\mathbb R}
\frac{\kappa^2\eta}
{(t+\operatorname{Re}\lambda_j)^2+
(\operatorname{Im}\lambda_j)^2+\kappa^2\eta^2}\,dt\\
&=
\pi\|f_0\|_\infty
\frac{\kappa^2\eta}
{\sqrt{(\operatorname{Im}\lambda_j)^2+\kappa^2\eta^2}}\\
&\le \pi\|f_0\|_\infty\kappa.
\end{aligned}
\]

Sum over \(j\), divide by \(\pi n\), and take the infimum over diagonalizations.

It follows that the concrete sufficient condition

\[
\mathbb E\,\kappa_*(A)<\infty
\tag{5}
\]

proves uniform integrability of the conditional averages and gives the exact unconditional formula

\[
c=
\frac1n\mathbb E
\sum_{\lambda\in\operatorname{spec}(A)\cap\mathbb R}
f_0(-\lambda)\|P_\lambda\|_*
\le
\frac{\mathbb E\kappa_*(A)}{\sigma_0\sqrt{2\pi}}<\infty.
\tag{6}
\]

Without (5) or another uniform-integrability argument, Fatou gives only

\[
c\ge
\frac1n\mathbb E
\sum_{\lambda\in\operatorname{spec}(A)\cap\mathbb R}
f_0(-\lambda)\|P_\lambda\|_*,
\tag{7}
\]

provided the full extended boundary limit is used. Thus an infinite expectation on the right proves divergence, but its finiteness alone does not establish (6).

## A criterion using spectral projectors

Let \(P_1,\ldots,P_r\) be the distinct spectral projectors of a diagonalizable \(A\), including complex eigenvalues. Set

\[
G=\sum_{\nu=1}^rP_\nu^*P_\nu.
\]

The identity \(\sum_\nu P_\nu=I\) gives

\[
r^{-1}I\le G
\le\left(\sum_{\nu=1}^r\|P_\nu\|_{\mathrm{op}}^2\right)I.
\]

In the inner product defined by \(G\), the eigenspaces are mutually orthogonal. Therefore \(G^{1/2}AG^{-1/2}\) is normal, and

\[
\kappa_*(A)
\le
\sqrt{r\sum_{\nu=1}^r\|P_\nu\|_{\mathrm{op}}^2}
\le
\sqrt r\sum_{\nu=1}^r\|P_\nu\|_{\mathrm{op}}.
\tag{8}
\]

For each fixed matrix dimension, integrability of the sum of **all** spectral-projector norms is therefore sufficient for (5). This is stronger than integrability of the weighted real-eigenvalue sum in (7), but it controls contributions near complex eigenvalues approaching a defective real stratum as well.

For a simple eigenvalue, the projector can be written

\[
P_\lambda
=
\frac{\operatorname{adj}(\lambda I-A)}
{\partial_\lambda\det(\lambda I-A)}.
\]

Thus (8) retains the relevant numerator cancellation; an estimate using only inverse discriminants or eigenvalue gaps can be unnecessarily singular.

## The remaining angular singularity test

The quantity \(\kappa_*(A)\) is unchanged by multiplying \(A\) by a nonzero scalar. Writing the nonidentity Gaussian coefficient vector as \(RU\), condition (5) is therefore exactly an angular \(L^1\) condition on the coefficient sphere.

One sufficient geometric test is a finite local cover near the defective set with bounds

\[
\kappa_*(A(U))\le C\,\operatorname{dist}(U,\Sigma)^{-p},
\]

where the relevant stratum has a tubular-volume bound

\[
\sigma\{U:\operatorname{dist}(U,\Sigma)<r\}\le C r^c,
\qquad c>p.
\tag{9}
\]

Layer cake or dyadic shells proves local integrability. A stratified version must control neighborhoods of stratum boundaries too; checking only generic points of the largest strata is insufficient.

A generic transverse square-root collision has projector blowup of order \(\operatorname{dist}^{-1/2}\), which is integrable even at real codimension one. Higher Jordan blocks require their actual unfolding directions. The transpose-stable shift example in [full density criterion](full-density-criterion.md) exhibits the borderline failure: for \(A=xJ+yJ^T\) near \(x=1,y=0\), eigenbasis conditioning grows like \(1/|y|\), and the scalar-shift density diverges.

The orthogonal Pauli coefficients forbid using that example directly, but no general proof of (9) for their defective strata has been obtained. Their independent signed-permutation directions must supply the missing relation between Jordan-chain degeneration and transverse coefficient dimension.

## Quantitative limitation

The criterion (5) would settle finite central density for a fixed orthogonal Pauli family. It does not by itself supply the higher counting moments needed by the microscopic loop argument.

Even its displayed upper constant is crude. Selecting one normalized SYK coefficient gives scalar variance \(1/M_N\), so the prefactor in (6) is \(\sqrt{M_N/(2\pi)}\). Finite expectation with arbitrary dependence on \(N\) does not produce a useful uniform local law or count-moment bound. Those require a further quantitative estimate after the finite-family integrability problem is solved.
