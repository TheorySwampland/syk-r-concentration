# Signed noise contact and time correlation

Date: 2026-11-15. Status: exact signed identities and quantitative noise bounds for the projected frame, pending independent review. The identities give a positive time-domain representation after integration over the full energy axis. They do not establish the fixed central-energy contact criterion.

## Setup

Use the real five-direction coefficient projector \(Q_4(J)\) and a real invariant smooth Gram cutoff \(0\le\chi\le1\) as in [Mehler bound](mehler-bound.md). The cutoff depends on the determinant and trace of the normalized Gram matrix, so it is also even under \(J\mapsto-J\). Define
\[
F_z(J)=\chi(J)Q_4(J)\bigl(\tau Q_A(H-z)^{-1}\bigr)_A,
\qquad
U_t(J)=\chi(J)Q_4(J)\bigl(\tau Q_Ae^{-itH}\bigr)_A.
\tag{1}
\]
The prime on \(F'_z\) always denotes differentiation in its complex source, holding the Gaussian coefficients and cutoff fixed. Let
\[
J_\rho=\rho J+\sqrt{1-\rho^2}J',\qquad 0\le\rho\le1,
\]
where \(J'\) is independent. The Gaussian noise operator is denoted by \(\mathsf T_\rho\).

Both frames have Gaussian chaos gap four by the equivariant-module argument in [residual chaos gap](residual-chaos-gap.md). The proof for \(U_t\) is direct: it is equivariant, bounded in coefficient norm, and pointwise perpendicular to the same complete low-degree module.

## Positive time correlation

For \(\operatorname{Im}z>0\), the resolvent Laplace representation gives
\[
F_z=i\int_0^\infty e^{itz}U_t\,dt.
\tag{2}
\]
Since the coefficient projection and cutoff are real,
\(U_{-t}=\overline{U_t}\) and \(F_{\bar z}=\overline{F_z}\). Define
\[
V_\rho(t)=\mathbb E\bigl[U_t(J)^\top\overline{U_t(J_\rho)}\bigr].
\]
Gaussian chaos orthogonality gives the exact positive expansion
\[
\boxed{\qquad
V_\rho(t)=\sum_{j\ge4}\rho^j\|U_t^{[j]}\|_{L^2}^2\ge0.
\qquad}
\tag{3}
\]
Thus \(V_\rho(t)\) is nondecreasing in \(\rho\), and \(V_\rho(t)\le\rho^4V_1(t)\).

Define the full-energy opposite-half-plane kernel and its source-derivative contact by
\[
\begin{aligned}
\mathcal A_\rho(\eta)
&=\int_{\mathbb R}\mathbb E[F_{E+i\eta}(J)^\top F_{E-i\eta}(J_\rho)]\,dE,\\
\mathcal C_\rho^{\mathrm{opp}}(\eta)
&=\int_{\mathbb R}\mathbb E[F_{E+i\eta}(J)^\top F'_{E-i\eta}(J_\rho)]\,dE.
\end{aligned}
\]
Plancherel applied to (2) yields
\[
\boxed{\quad
\mathcal A_\rho(\eta)=2\pi\int_0^\infty e^{-2\eta t}V_\rho(t)\,dt,
\qquad
\mathcal C_\rho^{\mathrm{opp}}(\eta)
=-2\pi i\int_0^\infty t e^{-2\eta t}V_\rho(t)\,dt
=\frac i2\partial_\eta\mathcal A_\rho(\eta).
\quad}
\tag{4}
\]
These are signed identities. The opposite-half-plane integrated contact is purely negative imaginary, and each Gaussian chaos contributes with the same sign. It is therefore not subject to cancellation between even and odd Gaussian degrees in this integrated sector.

For two sources in the same upper half-plane,
\[
\boxed{\quad
\int_{\mathbb R}\mathbb E[F_{E+i\eta}(J)^\top F_{E+i\eta}(J_\rho)]\,dE=0,
\qquad
\int_{\mathbb R}\mathbb E[F_{E+i\eta}(J)^\top F'_{E+i\eta}(J_\rho)]\,dE=0.
\quad}
\tag{5}
\]
One proof closes the energy contour in the upper half-plane. Another uses (2): the two positive Fourier times occur through their sum, so integration in \(E\) gives no positive-time diagonal. The lower-half-plane versions follow by conjugation.

All formulas concern the full energy axis. The cancellation in (5) is not a pointwise statement at \(E=0\). Likewise, positivity in (4) need not survive multiplication by an arbitrary complex spectral test factor from the full loop hierarchy.

## What the finite subtraction controls in time

Bessel's inequality gives \(\|U_t\|\le1\). The identities in [one-body control](one-body-control.md) show that \(Q_4\) kills each moment frame \((\tau Q_AH^n)_A\) for \(n=0,1,2,3\). Taylor's formula for the scalar unitary exponential, applied through spectral calculus, therefore gives
\[
\|U_t\|^2\le\frac{t^8}{(4!)^2}\tau H^8.
\]
Wick expansion and \(|\tau(Q_{A_1}\cdots Q_{A_8})|\le1\) give the uniform moment bound \(\mathbb E\tau H^8\le7!!=105\). Consequently,
\[
\boxed{\qquad
0\le V_\rho(t)\le\rho^4\min\!\left(1,\frac{105t^8}{(4!)^2}\right).
\qquad}
\tag{6}
\]
In particular,
\[
0\le\mathcal A_\rho(\eta)\le\frac{\pi\rho^4}\eta,
\qquad
0\le-\operatorname{Im}\mathcal C_\rho^{\mathrm{opp}}(\eta)
\le\frac{\pi\rho^4}{2\eta^2}.
\tag{7}
\]
Equation (6) is a concrete short-time gain from the complete finite-dimensional subtraction. At microscopic height \(\eta\asymp D^{-1}\), however, the integrals in (4) sample times as large as order \(D\). The estimate \(V_1(t)\le1\) is all that (6) supplies there. The short-time vanishing does not determine that long-time correlation.

## Linear noise estimate

There is a sharper noise estimate here than the square-root error obtained by comparing two arbitrary frame factors. For the unprojected unitary coefficient vector, Duhamel's formula and Bessel's inequality imply
\[
\mathbb E\left\|D_J(\tau Q_Ae^{-itH})_A\right\|_{\mathrm{HS}}^2\le t^2.
\tag{8}
\]
Indeed each Gaussian derivative inserts \(Q_B/\sqrt M\) into a time integral of length \(|t|\); the normalized Hilbert–Schmidt norm of the inserted unitary product is one. Summation in \(B\) cancels the normalization \(M^{-1}\).

The cutoff-projector derivative estimate from mehler-bound.md and \(\|(\tau Q_Ae^{-itH})_A\|\le1\) then give
\[
\mathbb E\|DU_t\|_{\mathrm{HS}}^2\le C(1+t^2).
\]
Using \(1-\rho^j\le j(1-\rho)\) in the positive expansion (3),
\[
\boxed{\qquad
0\le V_1(t)-V_\rho(t)
\le C(1-\rho)(1+t^2).
\qquad}
\tag{9}
\]
Integrating this identity gives
\[
\begin{aligned}
0\le\mathcal A_1(\eta)-\mathcal A_\rho(\eta)
&\le C(1-\rho)(\eta^{-1}+\eta^{-3}),\\
0\le-\operatorname{Im}\bigl[\mathcal C_1^{\mathrm{opp}}(\eta)-\mathcal C_\rho^{\mathrm{opp}}(\eta)\bigr]
&\le C(1-\rho)(\eta^{-2}+\eta^{-4}).
\end{aligned}
\tag{10}
\]
The error is linear in \(1-\rho\), and its sign is known. Relative to the available contact envelope \(\eta^{-2}\), the small-noise condition remains \(1-\rho=o(\eta^2)\). At microscopic height, the unresolved noise layer therefore still has width of order \(D^{-2}\). This is a limitation of these upper bounds, not a lower bound on the actual response.

## Centered parity identity

The distinction between the two half-plane choices can also be isolated without integrating in energy. Since \(Q_4\) and \(\chi\) are even under \(J\mapsto-J\),
\[
F_{i\eta}(-J)=-\overline{F_{i\eta}(J)}.
\]
Thus its odd Gaussian chaoses are real and its even chaoses are imaginary. Put
\[
a_j(\eta)=\|F_{i\eta}^{[j]}\|_{L^2}^2,\qquad
A_\rho(\eta)=\sum_{j\ge4}\rho^j a_j(\eta),\qquad -1\le\rho\le1.
\]
The exact centered kernels are
\[
\mathbb E[F_{i\eta}(J)^\top F_{-i\eta}(J_\rho)]=A_\rho(\eta),
\qquad
\mathbb E[F_{i\eta}(J)^\top F_{i\eta}(J_\rho)]=-A_{-\rho}(\eta).
\tag{11}
\]
For \(0\le\rho\le1\), their source-derivative contacts satisfy
\[
\mathbb E[F_{i\eta}(J)^\top F'_{-i\eta}(J_\rho)]
=\frac i2\partial_\eta A_\rho(\eta),
\qquad
\mathbb E[F_{i\eta}(J)^\top F'_{i\eta}(J_\rho)]
=\frac i2\partial_\eta A_{-\rho}(\eta).
\tag{12}
\]
The same-half-plane value is therefore an alternating-chaos correlation. A degree-four gap alone supplies no bound on this alternation: all permitted mass could lie in one parity of degrees. In contrast to the full-energy quantity in (4), \(\partial_\eta A_\rho\) at a single energy is not asserted to have a fixed sign.

## Remaining task

The positive result is the exact reduction (4), its monotonicity in the noise correlation, the short-time bound (6), and the signed linear estimate (10). The same-half-plane full-energy cancellation is exact, while the opposite-half-plane contact retains a positive long-time diagonal. Establishing the microscopic fixed-energy criterion requires control of that long-time projected coefficient correlation, together with the prescribed unitary comparison and loop test factors. None of those follows from finite-chaos subtraction or the identities above.
