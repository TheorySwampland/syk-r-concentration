# Global diffusion on a regular moment fiber

Date: 2026-11-15. Status: a finite-dimensional completion of the projected-diffusion construction, pending independent review. It gives no uniform mixing estimate and no unitary local-contact theorem.

## Result

For the Gaussian quartic coefficients, almost every initial point lies on a compact regular fiber of
\[
J\longmapsto (R^2,F_3),\qquad
R^2=\tau H^2,\quad F_3=\tau H^3.
\]

On that entire fiber, \(X=\tau W^2\) has a strictly positive minimum. The residual coefficient projection
\[
Q=I-\frac{JJ^\top}{MR^2}-\frac{VV^\top}{MX}
\]
therefore defines a globally existing diffusion on each connected component. Its invariant probability has density proportional to \(X^{-1/2}\) relative to induced surface volume. Each fixed connected component has a positive spectral gap.

All of these statements are at fixed \(N\). The minimum of \(X\), the geometric spectral gap, and the mixing constants may deteriorate with \(N\) and with the chosen fiber.

## Almost-sure regularity of the whole fiber

Use \(N=8k+2\ge18\) and the notation of [projected loop](projected-loop.md). On the coefficient sphere of radius \(\sqrt M\), define
\[
g(U)=\tau H(U)^3.
\]
This is a nonconstant real-analytic function. For example, a single normalized quartic has cubic trace zero, whereas the normalized Cartan sum
\[
H=\frac{Z_1Z_2+Z_2Z_3+Z_1Z_3}{\sqrt3}
\]
has \(R^2=1\) and cubic trace \(2/\sqrt3\).

The angular gradient of \(g\) vanishes precisely when \(V=0\), equivalently \(X=0\). Because \(g\) is nonconstant and analytic, this critical set has sphere measure zero. One may also use the angular critical-rank bound from [coherent inverse moment](coherent-inverse-moment.md).

The distribution of \(g(U)\), for uniform \(U\), is absolutely continuous. To see this, let \(A\subset\mathbb R\) have Lebesgue measure zero. The coarea formula gives
\[
\int_{g^{-1}(A)}|\nabla_{\rm sph}g|\,d\sigma=0.
\]
The gradient is nonzero almost everywhere, so \(\sigma(g^{-1}(A))=0\).

Sard's theorem says that the set of critical values of \(g\) has Lebesgue measure zero. Hence \(g(U)\) is almost surely a regular value, not merely the value at a regular point. Every point of its level set is then regular.

Write Gaussian coefficients as \(J=RU\), with \(R>0\), \(U\) uniform on the radius-\(\sqrt M\) sphere, and independence. Since
\[
F_3(J)=R^3g(U),
\]
the same conclusion applies to the joint fiber of \((R^2,F_3)\) through almost every Gaussian \(J\).

For a realized regular value \((r^2,f)\), let
\[
\Sigma_{r,f}=\{J:R^2(J)=r^2,\ F_3(J)=f\}.
\]
It is a closed subset of a compact sphere, hence compact. The gradient Gram determinant computed in projected-loop.md is
\[
\det\operatorname{Gram}(\nabla R^2,\nabla F_3)
=\frac{36R^2X}{M^2}.
\]
Thus \(\Sigma_{r,f}\) is a smooth manifold of dimension \(M-2\), and \(X>0\) everywhere on it. Compactness gives
\[
\min_{\Sigma_{r,f}}X>0.
\tag{1}
\]

This argument is stronger than the statement that a random initial point has \(X>0\): it controls the entire fiber through that point. It does not supply a quantitative lower bound in (1).

## Global stochastic equation

On the regular domain, consider the Itô equation
\[
dJ_t=Q(J_t)\,dB_t
+\frac12\bigl[\operatorname{div}Q(J_t)-Q(J_t)J_t\bigr]\,dt.
\tag{2}
\]
The diffusion covariance is \(Q\), since \(Q\) is an orthogonal projector. Its generator is
\[
\mathscr L_Qh=\frac12\operatorname{div}(Q\nabla h)
-\frac12J\cdot Q\nabla h.
\]

The identities \(Q\nabla R^2=Q\nabla F_3=0\) show that both functions have zero generator and zero quadratic variation. Therefore they remain constant along (2), up to any possible exit from the regular domain.

For a regular compact fiber, choose a neighborhood where \(R\) and \(X\) are bounded away from zero. The coefficients are smooth there. Extend them smoothly outside a smaller neighborhood using a compact cutoff, and solve the resulting globally Lipschitz equation. The solution cannot exit the original neighborhood: at a first exit, continuity and preservation of both invariants would place it on the compact fiber, which lies inside that neighborhood. Thus (2) exists uniquely for all time on the fiber. Its continuous paths remain in the initial connected component.

No assumption that the process avoids an unknown singular set is needed after this regular-value argument.

## Conditional invariant measure

Gaussian coarea gives the conditional measure on the regular fiber:
\[
d\mu_{r,f}(J)\ \propto\
\frac{M}{6r\sqrt{X(J)}}\,d\operatorname{vol}_{\Sigma_{r,f}}(J).
\tag{3}
\]
The Gaussian factor is constant on the fixed-radius fiber. On each component, the weight in (3) is smooth, positive, and bounded above and below by finite constants.

The Gaussian Dirichlet form disintegrates over the two invariants. Since \(Q\) is the orthogonal tangent projection, its fiber form is
\[
-\int u\,\mathscr L_Qv\,d\mu_{r,f}
=\frac12\int
\langle\nabla_\Sigma u,\nabla_\Sigma v\rangle\,d\mu_{r,f}.
\tag{4}
\]
Equivalently, the fiber generator is the weighted Laplace operator
\[
\frac1{2w}\operatorname{div}_\Sigma(w\nabla_\Sigma),
\qquad w=X^{-1/2},
\]
with an irrelevant constant in \(w\).

On a fixed compact connected component, ellipticity and positivity of the weight give uniqueness of the invariant probability. A positive spectral gap can also be seen directly. If \(\lambda_1>0\) is the first nonzero unweighted Laplace eigenvalue there and \(w_{\min},w_{\max}\) are the extrema of \(w\), comparison of the weighted and unweighted Poincaré inequalities yields the lower bound
\[
\operatorname{gap}(-\mathscr L_Q)
\ge\frac{\lambda_1w_{\min}}{2w_{\max}}>0.
\tag{5}
\]
Different components may carry different invariant probabilities; the original Gaussian disintegration assigns their mixture weights.

## Limitation for microscopic universality

The fixed-dimensional construction does not quantify any of the constants in (1) or (5). It also does not make the instantaneous two-level spectral covariance isotropic. The actual same-fiber examples in [residual contact](residual-contact.md) show that ellipticity in coefficient-space tangent directions can coexist with a rank-one compressed noise frame for a central eigenpair.

Consequently this result establishes the projected dynamics as a legitimate global conditional process for almost every initial coupling sample. A quantitative argument relating its adaptive spectral covariance to the unitary contact term remains necessary.
