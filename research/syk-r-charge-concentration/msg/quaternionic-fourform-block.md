# Quaternionic four-form block

Date: 2026-10-06. This is a direct algebraic calculation, with the mixed sign and horizontal spectrum independently derived by a delegated reviewer. No numerical computation or literature lookup is used.

## Convention

Let \(W=\mathbb H^m\) have its Euclidean metric, and let the orthogonal complex structures satisfy

\[
I_aI_b=-\delta_{ab}+\varepsilon_{abc}I_c,
\qquad
\omega_a(x,y)=\langle I_ax,y\rangle.
\]

Put \(V=W\oplus Z\), where \(Z=\mathbb R^3\) has oriented orthonormal coframe \(z_1,z_2,z_3\). Define

\[
\Phi=\frac12\sum_{a=1}^3\omega_a^2,\qquad
\Psi=z_2z_3\omega_1+z_3z_1\omega_2+z_1z_2\omega_3.
\]

For a four-form \(\Theta\), define the self-adjoint operator \(B_\Theta\) by

\[
\langle B_\Theta\alpha,\beta\rangle
=\langle\Theta,\alpha\wedge\beta\rangle,
\qquad \alpha,\beta\in\Lambda^2V,
\tag{1}
\]

using the metric wedge basis as orthonormal. All signs and scalar factors below refer to this convention.

## Result

For every \(m\geq1\), \(B_{a\Phi+b\Psi}\) is invertible exactly when \(ab\neq0\). Its determinant is

\[
\boxed{
\det B_{a\Phi+b\Psi}
=(-1)^{m+1}3^{m(2m+1)}2^{4m+3}m^3
a^{(2m+1)(4m-3)}b^{12m+6}.
}
\tag{2}
\]

Its complete spectrum consists of

| Eigenvalue | Multiplicity |
| --- | ---: |
| \(-3a\) | \(m(2m+1)\) |
| \(a\) | \(3(m-1)(2m+1)\) |
| \(-2b\) | \(4m\) |
| \(b\) | \(8m\) |
| \(\bigl((2m+1)a+\sqrt{(2m+1)^2a^2+8mb^2}\bigr)/2\) | \(3\) |
| \(\bigl((2m+1)a-\sqrt{(2m+1)^2a^2+8mb^2}\bigr)/2\) | \(3\) |

For real parameters the square root is the ordinary nonnegative root. Over \(\mathbb C\), the block description below gives the determinant without choosing a square-root branch.

## Horizontal block

On \(\Lambda^2W\), put \(T_a(u\wedge v)=I_au\wedge I_av\). Direct expansion of \(\omega_a^2/2\) gives

\[
B_\Phi=\sum_a\bigl(\omega_a\otimes\omega_a-T_a\bigr),
\qquad
\langle\omega_a,\omega_b\rangle=2m\delta_{ab}.
\tag{3}
\]

The \(T_a\) are commuting orthogonal involutions, with \(T_1T_2=T_3\). Their common fixed subspace is the space \(\mathfrak{sp}(m)\) of skew operators commuting with all three complex structures. It is orthogonal to the \(\omega_a\). On this subspace, \(\sum T_a=3\), so (3) has eigenvalue \(-3\).

Every other simultaneous character has one plus sign and two minus signs; therefore \(\sum T_a=-1\) on the orthogonal complement of \(\mathfrak{sp}(m)\). The three \(\omega_a\) lie in these nontrivial character spaces. Equation (3) has eigenvalue \(2m+1\) on their span, and eigenvalue \(1\) on its orthogonal complement there.

The dimensions can be recovered without a representation formula. Since \(\operatorname{tr}I_a=0\) and \(I_a^2=-1\),

\[
\operatorname{tr}T_a
=\frac{(\operatorname{tr}I_a)^2-\operatorname{tr}(I_a^2)}2
=2m.
\]

The common-fixed projector is \((1+T_1+T_2+T_3)/4\), so

\[
\dim\mathfrak{sp}(m)
=\frac{\binom{4m}{2}+6m}{4}
=m(2m+1).
\]

Subtracting this and the three \(\omega_a\) directions gives the complementary dimension \(3(m-1)(2m+1)\).

## Mixed block

Identify \(W\otimes Z\) with \(W\wedge Z\) by \(u\otimes z_r\mapsto u^\flat\wedge z_r\). Direct evaluation in this order gives

\[
\langle B_\Psi(u\wedge z_r),v\wedge z_s\rangle
=-\sum_a\varepsilon_{ars}\langle I_au,v\rangle.
\tag{4}
\]

The minus sign comes from moving the middle \(z_r\) past \(v\). If \(L_az_r=\sum_s\varepsilon_{ars}z_s\) denotes the cross-product operator, then

\[
B_\Psi|_{W\otimes Z}=-\sum_a I_a\otimes L_a.
\tag{5}
\]

There is a direct diagonalization requiring no Clebsch–Gordan convention. Define

\[
F:W\longrightarrow W\otimes Z,\qquad
F(u)=(I_1u,I_2u,I_3u).
\]

The quaternion relations give

\[
F^*(v_1,v_2,v_3)=-\sum_a I_av_a,\qquad
F^*F=3\,\mathrm{Id},\qquad
B_\Psi=\mathrm{Id}-FF^*.
\tag{6}
\]

Thus \(B_\Psi=-2\) on \(F(W)\), of dimension \(4m\), and \(B_\Psi=1\) on \(\ker F^*\), of dimension \(8m\). This verifies both the sign and the absence of a mixed-block kernel.

## Coupled block

Let \(\zeta_1=z_2z_3\), \(\zeta_2=z_3z_1\), and \(\zeta_3=z_1z_2\). The only coupling of \(\Lambda^2Z\) to \(\Lambda^2W\) is

\[
\langle B_\Psi\omega_a,\zeta_b\rangle=2m\delta_{ab}.
\]

For each \(r=1,2,3\), the orthonormal basis \((\omega_r/\sqrt{2m},\zeta_r)\) therefore gives the block

\[
\begin{pmatrix}
(2m+1)a&\sqrt{2m}\,b\\
\sqrt{2m}\,b&0
\end{pmatrix},
\qquad \det=-2mb^2.
\tag{7}
\]

There are no other couplings, by horizontal and vertical degree. Multiplying the determinants of (7), the mixed block, and the two remaining horizontal blocks yields

\[
(-3a)^{m(2m+1)}
a^{3(m-1)(2m+1)}
(-2b)^{4m}b^{8m}
(-2mb^2)^3,
\]

which simplifies to (2). The exponents sum to \(\binom{4m+3}{2}\), as required.

## Sign check

At \(m=1\), orient \((e,Ie,Je,Ke)\) positively. Then

\[
\omega_1=e^{01}+e^{23},\quad
\omega_2=e^{02}-e^{13},\quad
\omega_3=e^{03}+e^{12}.
\]

Hence \(\Phi=3\,\mathrm{vol}_W\) and \(B_\Phi=3*\), giving the predicted horizontal eigenvalues \(-3\) and \(3\). Directly,

\[
B_\Psi(e^0z_1)=e^2z_3-e^3z_2,
\]

which agrees with (4)–(6).

This establishes nonsingularity only for the degree-two paired operator (1); it does not supply a statement for higher exterior degrees.
