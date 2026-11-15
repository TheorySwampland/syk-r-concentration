# Mehler smoothing of the residual frame

Date: 2026-11-15. Status: exact semigroup and Dirichlet estimates, conditional on the low-degree equivariant-module identification in [residual chaos gap](residual-chaos-gap.md) when applied to the actual adaptive frame. These estimates do not prove the microscopic contact comparison.

## Result

Let \(M=\binom N4\), \(\tau=D^{-1}\operatorname{Tr}_+\), and
\[
G_z=(H-z)^{-1},\qquad q_A(z)=\tau(Q_AG_z),\qquad
\mu_N(z)=\mathbb E\operatorname{Im}\tau G_z,
\qquad \eta=\operatorname{Im}z>0.
\]
The Gaussian Ornstein–Uhlenbeck generator and semigroup are normalized as
\[
\mathcal L=\tfrac12(\Delta_J-J\cdot\nabla_J),\qquad
\mathsf P_tf(J)=\mathbb E_{J'}f(e^{-t/2}J+\sqrt{1-e^{-t}}J').
\]
A deterministic Gaussian chaos of degree \(j\) is multiplied by \(e^{-jt/2}\).

For the deterministic tail \(f_z=\sum_{j\ge4}q^{[j]}(z)\),
\[
\mathbb E\|f_z\|^2\le\frac{\mu_N(z)}\eta,\qquad
\mathbb E\|D_Jf_z\|_{\mathrm{HS}}^2
\le\frac{\mu_N(z)}{\eta^3}.
\tag{1}
\]
Consequently,
\[
\|\mathsf P_tf_z\|_{L^2}^2\le e^{-4t}\|f_z\|_{L^2}^2,
\qquad
\|(I-\mathsf P_t)f_z\|_{L^2}^2
\le\frac t2\mathbb E\|D_Jf_z\|_{\mathrm{HS}}^2.
\tag{2}
\]
These formulas can be used before multiplying by the adaptive contraction \(Q_4\), without commuting it through the semigroup.

There is also a dimension-independent derivative bound for the adaptive projection itself on a fixed well-conditioned Gram cutoff. For an invariant smooth cutoff \(\chi\) of the kind constructed below, the actual frame
\[
F_z^\chi=\chi Q_4q(z)
\]
satisfies
\[
\boxed{\quad
\mathbb E\|D_JF_z^\chi\|_{\mathrm{HS}}^2
\le C\left(\frac{\mu_N(z)}{\eta^3}+\eta^{-2}\right).
\quad}
\tag{3}
\]
The constant is independent of \(N\) and \(\eta\), for fixed cutoff thresholds. At the center \(z=i\eta\), \(0<\eta\le1\), the right-hand side is at most \(C'\mu_N(i\eta)/\eta^3\). Thus differentiating the adaptive projection causes no additional power of \(\eta^{-1}\) or growing dimension factor.

The module identification in residual-chaos-gap.md implies that \(F_z^\chi\) itself has no Gaussian chaos of degree zero through three: the cutoff is a scalar invariant and the frame stays equivariant and pointwise orthogonal to that entire module. With that input, (2) also holds with \(f_z\) replaced by \(F_z^\chi\) and its own Dirichlet energy. This assertion uses the module argument, not a false commutation of \(Q_4\) and \(\mathsf P_t\).

## Resolvent Dirichlet estimate

The quartic matrices are orthonormal for \(\tau\), so Bessel's inequality and the Ward identity give
\[
\sum_A|q_A(z)|^2\le\tau G_z^*G_z
=\frac{\operatorname{Im}\tau G_z}{\eta}\le\eta^{-2}.
\tag{4}
\]
Let \(\mathcal S(X)=M^{-1}\sum_BQ_BXQ_B\), and put \(A=G_z^*G_z\). Differentiating in the independent standard Gaussian coordinates gives
\[
\partial_{J_B}q_A=-M^{-1/2}\tau(Q_AG_zQ_BG_z).
\]
Apply Bessel in the output index, then sum in the input index:
\[
\sum_{A,B}|\partial_{J_B}q_A|^2
\le\tau[A\mathcal S(A)]
\le\tau A^2
\le\frac{\operatorname{Im}\tau G_z}{\eta^3}.
\tag{5}
\]
The middle inequality follows because \(\mathcal S\) is unital, trace preserving, and a contraction in normalized Hilbert–Schmidt norm. Deleting low deterministic chaoses decreases both the Gaussian \(L^2\) norm and the Dirichlet energy. This proves (1).

For a Hilbert-valued chaos expansion \(f=\sum_jf^{[j]}\),
\[
\mathbb E\|Df\|_{\mathrm{HS}}^2=\sum_jj\|f^{[j]}\|_{L^2}^2.
\]
The two estimates in (2) follow termwise from \(j\ge4\) and \((1-e^{-u})^2\le u\). No claim about regularity of a finite-\(N\) mean density is used.

## Adaptive derivative estimate

Use the raw coefficient fields from [one-body control](one-body-control.md), with their deterministic \(L^2\) normalization:
\[
U=\left(\frac h{\sigma_h},\frac b{\sigma_b},
\frac c{\sigma_c},\frac{d_{22}}{\sigma_{22}},\frac{d_F}{\sigma_F}\right),
\qquad \sigma_v^2=\mathbb E\|v\|^2.
\tag{6}
\]
These columns are pure Gaussian chaoses of degrees \(1,2,3,3,3\), respectively. The Gaussian Dirichlet identity therefore gives the exact bound
\[
\mathbb E\|DU\|_{\mathrm{HS}}^2=1+2+3+3+3=12.
\tag{7}
\]
Here the Hilbert–Schmidt norm sums over the Gaussian input coordinate, coefficient output coordinate, and the five columns. Fixed higher moments of \(\|U\|_{\mathrm{HS}}\) and \(\|DU\|_{\mathrm{HS}}\) are bounded uniformly by finite-degree Gaussian hypercontractivity.

Set \(\mathsf G=U^\top U\). On \(\lambda_{\min}(\mathsf G)\ge\kappa>0\), the span projector is
\[
\Pi=U\mathsf G^{-1}U^\top=I-Q_4.
\]
For any differential \(dU\),
\[
d\Pi=(I-\Pi)dU\,U^++(U^+)^\top(dU)^\top(I-\Pi),
\qquad U^+=\mathsf G^{-1}U^\top.
\]
The two displayed terms have orthogonal matrix supports, so
\[
\|d\Pi\|_{\mathrm{HS}}^2
\le\frac2\kappa\|dU\|_{\mathrm{HS}}^2.
\]
In particular,
\[
\boxed{\quad
\mathbb E\!\left[\mathbf1_{\{\lambda_{\min}(\mathsf G)\ge\kappa\}}
\|DQ_4\|_{\mathrm{HS}}^2\right]\le\frac{24}\kappa.
\quad}
\tag{8}
\]
This estimate avoids converting a coefficient-space operator-norm derivative bound into a Hilbert–Schmidt bound with a factor \(\sqrt M\).

The existing joint Gram limit is nondegenerate: after normalization, the only nonvanishing off-diagonal limiting correlation is that of \(c,d_{22}\), equal to \(1/\sqrt2\). Thus a constant \(\kappa\) is appropriate. Choose a smooth scalar cutoff depending on \(\det\mathsf G\) and \(\operatorname{Tr}\mathsf G\), with support where the determinant is bounded below and the trace bounded above by fixed positive constants. Its support is contained in \(\lambda_{\min}(\mathsf G)\ge\kappa\). Since \(\mathsf G\) is invariant under the Spin action, so is \(\chi\). The product rule, (7), and fixed-degree moment bounds give
\[
\mathbb E\|D\chi\|^2\le C.
\tag{9}
\]
One can choose the cutoff equal to one on a smaller well-conditioned set. Comparison with the uncut frame then obeys the explicit estimate
\[
\|F_z^\chi-Q_4q(z)\|_{L^2}^2
\le\eta^{-2}\mathbb P\{\chi\ne1\}.
\tag{10}
\]
An exponentially small exceptional probability should be taken from the established joint good-set estimates, not inferred merely from convergence of the Gram matrix.

Differentiate \(F_z^\chi\). The three product-rule terms are controlled by (5), (8), (9), and \(\|q(z)\|\le\eta^{-1}\), proving (3). At \(z=i\eta\), Jensen's inequality and \(\mathbb E\tau H^2=1\) give
\[
\mu_N(i\eta)=\mathbb E\tau\frac\eta{H^2+\eta^2}
\ge\frac\eta{1+\eta^2}.
\tag{11}
\]
For \(\eta\le1\), the \(\eta^{-2}\) term in (3) is consequently absorbed into \(2\mu_N(i\eta)/\eta^3\).

## Smoothing versus resolution

Write \(B_\eta^2=\mu_N(i\eta)/\eta\). The available bounds for either the deterministic tail or the cutoff adaptive frame have the form
\[
\|F\|_{L^2}\le B_\eta,\qquad
\|\mathsf P_tF\|_{L^2}\le e^{-2t}B_\eta,\qquad
\|(I-\mathsf P_t)F\|_{L^2}\le C B_\eta\frac{\sqrt t}{\eta}.
\tag{12}
\]
A small error relative to this available resolvent envelope is certified only when \(t=o(\eta^2)\). At microscopic height \(\eta\asymp D^{-1}\), this means \(t=o(D^{-2})\), whereas the degree-four damping is then \(e^{-2t}=1-o(1)\). Constant-factor damping requires order-one OU time. Hypercontractivity also needs order-one time to improve \(L^2\) to any fixed \(L^p\), \(p>2\), since its condition in this normalization is \(p-1\le e^t\).

More generally, a chaos gap at degree \(r_N\) gives the factor \(e^{-r_Nt/2}\). Combining useful damping with the generic stability bound in (12) would require \(r_N\eta^2\to\infty\). At microscopic height this asks for a gap much larger than \(D^2\), far beyond removal of finitely many invariant directions.

This is an obstruction to the proposed estimate using only generic Mehler damping and resolvent Dirichlet bounds. It is not a lower bound on the actual response to OU noise, and it does not rule out cancellation in the signed contact functional. The useful gain is that the adaptive frame has a controlled Gaussian Dirichlet energy on invariant cutoffs; the unresolved step remains a specifically microscopic cancellation or comparison estimate for that frame.

## Contact corollary

The same calculation applies to the spectral derivative \(q'_A(z)=\tau(Q_AG_z^2)\). Bessel's inequality gives
\[
\mathbb E\|q'(z)\|^2\le\frac{\mu_N(z)}{\eta^3},\qquad
\mathbb E\|D_Jq'(z)\|_{\mathrm{HS}}^2
\le\frac{4\mu_N(z)}{\eta^5}.
\tag{13}
\]
For the second estimate, differentiate \(G_z^2\) to obtain the two terms \(-M^{-1/2}G_zQ_BG_z^2\) and \(-M^{-1/2}G_z^2Q_BG_z\). Apply the proof of (5) to each term, using \((G_z^*G_z)^2\le\eta^{-2}G_z^*G_z\), and use the quadratic triangle inequality.

The cutoff frame \(F_z^{\chi\prime}=\chi Q_4q'(z)\) consequently has, at \(z=i\eta\), \(0<\eta\le1\),
\[
\|F_z^{\chi\prime}\|_{L^2}^2\le\frac{\mu_N(i\eta)}{\eta^3},\qquad
\mathbb E\|D_JF_z^{\chi\prime}\|_{\mathrm{HS}}^2
\le C\frac{\mu_N(i\eta)}{\eta^5}.
\tag{14}
\]
Its degree-four chaos gap follows by differentiating the same module identity in \(z\). Write \(F=F_{i\eta}^\chi\), \(F'=F_{i\eta}^{\chi\prime}\), and \(\mu=\mu_N(i\eta)\). Cauchy–Schwarz and (12), (14) imply
\[
\mathbb E\left|F^\top F'-(\mathsf P_tF)^\top(\mathsf P_tF')\right|
\le C\frac{\sqrt t\,\mu}{\eta^3},
\qquad
\mathbb E\left|(\mathsf P_tF)^\top(\mathsf P_tF')\right|
\le e^{-4t}\frac\mu{\eta^2}.
\tag{15}
\]
The natural bound on the unsmoothed bilinear contact is \(\mu/\eta^2\), so the same relative cost \(\sqrt t/\eta\) remains. This corollary concerns the unweighted bilinear term. It does not supply the signed cancellation, subtraction of the unitary target, or test-factor estimates required by the full contact hierarchy.
