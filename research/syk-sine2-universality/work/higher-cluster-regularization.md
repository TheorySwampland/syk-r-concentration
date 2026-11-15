# Local density through a higher collision

Date: 2026-11-15. The entry and the double-zero note were reread in full. Status: this note proves a local bounded-density theorem under a full kernel-compression rank condition. It controls the entire collision, including nearby repeated eigenvalues, without assuming separation into two-level encounters. The rank condition has not been proved for every multiple-zero stratum of quartic SYK.

## Actual quartic hypothesis

Suppose \(H(J^0)\) has an isolated zero cluster of dimension \(m\geq2\), with kernel

\[
\mathcal K=\mathbb C\psi\oplus\mathcal K_1,
\qquad \dim\mathcal K_1=m-1.
\]

All eigenvalues outside this cluster are assumed separated from zero. Let \(\psi\) be quartic-flat, and let \(\Pi_1\) denote the projection onto \(\mathcal K_1\). Assume the real-linear map

\[
\boxed{
A\in\mathcal V_4
\longmapsto
\left(
\Pi_1A\psi,\,
\Pi_1A\Pi_1|_{\mathcal K_1}
\right)
\in
\mathbb C^{m-1}\oplus\operatorname{Herm}(m-1)
\text{ is onto}.
}
\tag{1}
\]

The target has real dimension \(m^2-1\). Since \(\langle\psi,A\psi\rangle=0\), condition (1) says that the actual quartic kernel compression supplies every Hermitian entry except the \(\psi\psi\) diagonal entry.

Then a full ambient coefficient neighborhood \(\mathcal U\) of \(J^0\) has a bounded local mean spectral density near zero. Precisely, for every bounded nonnegative coefficient density supported compactly inside a sufficiently small such neighborhood, there are finite constants \(C,E_*>0\) such that

\[
\int_{\mathcal U}
\operatorname{Tr}\mathbf1_I(H(J))\,f(J)\,dJ
\leq C|I|
\tag{2}
\]

for every interval \(I\subset(-E_*,E_*)\). The constants are local and may depend on \(N,m\), the compression map, the outside spectral gap, and the density bound.

The theorem applies to the original Gaussian coefficient density after localization. It does not impose a stabilizer or block-product condition on nearby eigenvectors.

## Exact cluster coordinates

The analytic spectral-projection construction in [double-zero regularization](multiple-zero-regularization.md) works for any finite isolated cluster. It gives an exact analytic Hermitian matrix \(F(J)\) of size \(m\), whose spectrum is the cluster spectrum and whose derivative at \(J^0\) is the kernel compression of \(dH\).

The inverse function theorem and (1) therefore supply real coefficient coordinates \((z,B,w)\), with

\[
F(z,B,w)=
\begin{pmatrix}
a(z,B,w)&z^*\\
z&B
\end{pmatrix},
\quad
z\in\mathbb C^{r},\quad
B\in\operatorname{Herm}(r),\quad r=m-1.
\tag{3}
\]

Here \(B\) and the real and imaginary parts of every component of \(z\) are independent coordinates. Only the real entry \(a\) is an analytic function of these coordinates and the remaining parameters \(w\).

At the base point, \(a=z=B=0\), and flatness gives \(da=0\). The proof below in fact only needs bounded first and second derivatives of \(a\); it does not use \(da=0\) after the coordinates have been constructed.

Choose a compact parameter box inside the analytic chart, with \(z\) in a small ball, the real coordinates of \(B\) in a sufficiently small rectangle, and \(w\) in a compact box. Take a slightly larger \(z\)-ball on which the same derivative bounds hold. The coordinate Jacobian is bounded, so a bounded original density is dominated by a constant times Lebesgue measure on this box. It suffices to prove (2) for that Lebesgue measure.

## First retain the spectral weight of \(\psi\)

Let \(P_0\) be the projection onto the first coordinate of (3). For fixed \(B,z,w\), its spectral measure is

\[
\mu_0(dE)=
\sum_j|\langle e_0,u_j\rangle|^2\delta_{\lambda_j}(dE).
\]

For \(E\notin\operatorname{spec}B\), define the scalar Schur function

\[
q_E(z,B,w)
=a(z,B,w)-E-z^*(B-EI)^{-1}z.
\tag{4}
\]

Its derivative with respect to energy is exactly

\[
\partial_Eq_E
=-1-z^*(B-EI)^{-2}z.
\tag{5}
\]

At an eigenvalue with nonzero first-coordinate weight, the eigenvector equation gives

\[
|\langle e_0,u_j\rangle|^2
=\left(1+z^*(B-\lambda_jI)^{-2}z\right)^{-1}.
\]

Consequently, as a measure in energy away from the poles of \(B\),

\[
\mu_0(dE)=\delta(q_E(z,B,w))\,dE.
\tag{6}
\]

This identity retains the spectral weight. An unweighted determinant sublevel estimate would lose precisely the cancellation between (5) and the eigenvector weight.

The finite set \(\operatorname{spec}B\) causes no atom after averaging over \(z\). If \(E\in\operatorname{spec}B\) and an eigenvector of \(F\) at \(E\) has nonzero first component, projection of its second block equation onto \(\ker(B-EI)\) forces

\[
\operatorname{proj}_{\ker(B-EI)}z=0.
\]

This is a proper complex linear condition on the freely varying \(z\), hence a Lebesgue-null set. Eigenvectors with zero first component carry no \(\mu_0\) mass. Thus controlling (6) almost everywhere in energy controls the entire averaged weighted measure.

## Uniform weighted density bound

Fix \(B,w\) and diagonalize \(B\) unitarily. Rotate \(z\) by the same unitary. This preserves its Lebesgue measure and ball, and preserves uniform bounds on the real Hessian of \(a\) in \(z\).

Write the eigenvalues of \(B\) as \(b_i\). For \(E\notin\operatorname{spec}B\), fix all complex components of \(z\) except one, \(\zeta=z_i\), and put \(c=b_i-E\neq0\). Up to an additive constant independent of \(\zeta\), (4) is

\[
a(\zeta,\ldots)-\frac{|\zeta|^2}{c}.
\]

If \(\|\nabla_\zeta^2a\|\leq M\), choose the \(B\)-box and energy interval so that \(|c|M\leq1\). Then one of the signs of \(q_E\) has real Hessian at least

\[
|c|^{-1}I_2
\tag{7}
\]

in the two real coordinates of \(\zeta\).

The critical point is uniformly inside a slightly larger \(\zeta\)-disk. Indeed, its distance from the origin is bounded by a constant times \(|c|\sup|\nabla_\zeta a|\); shrinking the \(B\)-box and energy interval makes this smaller than the available disk radius. This choice is compatible with an open, although possibly anisotropic, coefficient neighborhood.

The two-dimensional strongly convex band estimate therefore gives

\[
\int \delta(q_E(z,B,w))\,d^2\zeta
\leq 2\pi |c|.
\tag{8}
\]

The integral over the original slice is bounded by the integral over the larger disk. Formula (8) can equivalently be obtained by bounding the area of every level band of width \(2\epsilon\) by \(4\pi|c|\epsilon\) and then taking the density bound.

All \(|b_i-E|\) are bounded by the size of the chosen \(B\)-box plus \(E_*\). Integrating (8) over the other \(z\)-coordinates, and then over \(B,w\), yields a finite constant \(C_0\) with

\[
\int
\bigl(\mathbf1_I(F)\bigr)_{00}\,dz\,dB\,dw
\leq C_0|I|.
\tag{9}
\]

The estimate is uniform throughout the whole collision. It does not require a lower bound on distances between the \(b_i\), or between an energy \(E\) and those eigenvalues. As \(c\to0\), the upper bound in (8) decreases.

## Recover the unweighted spectral count

It remains to control the other \(r\) diagonal spectral weights. Let \(g\geq0\) be a smooth function supported in \(I\), with \(g\leq1\), and let \(\Phi\) be a primitive satisfying \(0\leq\Phi\leq|I|\).

For the independent diagonal coordinate \(b_{kk}\) of \(B\), differentiation of a trace spectral function gives

\[
\frac{\partial}{\partial b_{kk}}
\operatorname{Tr}\Phi(F)
=\bigl(g(F)\bigr)_{kk}
+\frac{\partial a}{\partial b_{kk}}
\bigl(g(F)\bigr)_{00}.
\tag{10}
\]

This is an exact identity. It follows first for smooth spectral functions by diagonalization and then by standard smooth approximation; repeated eigenvalues do not invalidate the trace derivative.

Integrate (10) over the fixed interval of \(b_{kk}\), holding all other coordinates fixed. Its boundary term has absolute value at most \(m|I|\), because each value of \(\operatorname{Tr}\Phi(F)\) lies between zero and \(m|I|\). If \(|\partial a/\partial b_{kk}|\leq A\), then

\[
\int \bigl(g(F)\bigr)_{kk}\,db_{kk}
\leq m|I|
+A\int\bigl(g(F)\bigr)_{00}\,db_{kk}.
\tag{11}
\]

Integrating the remaining coordinates, and using (9), bounds each diagonal weight by a finite constant times \(|I|\). Summing over \(k\) and the first coordinate proves (2), by approximation of the interval indicator.

No monotonicity of every eigenvalue in \(b_{kk}\) was assumed. The possibly negative contribution from the nonlinear missing entry \(a\) is controlled by its already bounded weighted spectral measure.

## What the hypothesis excludes

Condition (1) is substantially stronger than pairwise nonzero transitions.

* It requires real rank \(m^2-1\) of the actual quartic compression map. At a nonzero coefficient vector \(J^0\), the direction \(J^0\) itself compresses to zero, so necessarily \(m^2-1\leq M-1\), or \(m^2\leq M=\binom N4\).
* It cannot hold if the kernel contains a second quartic-flat vector orthogonal to \(\psi\), because the target includes an arbitrary diagonal entry on that vector. The double-zero theorem can cover some such both-flat collisions with its weaker transition-rank condition; the present argument does not extend that weaker hypothesis to arbitrary \(m\).
* Existing simple-zero witnesses and block-sum constructions do not by themselves verify (1) at their higher resonances. Locality can eliminate matrix elements between product states that differ across too many blocks.

Thus the theorem supplies a complete local regularity result on an explicitly specified higher-multiplicity stratum. Establishing that every relevant multiple-zero configuration satisfies it, or controlling the remaining deficient compression maps, is still necessary for a global finite-\(c_N\) proof.
