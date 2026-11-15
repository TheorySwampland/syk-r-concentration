# Central density: finiteness route and obstruction

Date: 2026-11-15. This note records exploration of the finite-N density clause of [the specified proposition](../input/05-syk-sine2-universality.md). The microscopic Sine₂ assertion is separate.

Status: the derivations are complete as research notes and remain pending independent review. General-N finiteness is unresolved.

## Current result

The useful positive result is developed in [density geometry](density-geometry.md): the central Poisson limit exists as an extended nonnegative real number for a homogeneous Gaussian Hermitian pencil, and the \(N=10\) quartic SYK block has a bounded mean spectral density. Together with the transverse Cartan crossing in [the finite-N foundation](finite-n-foundation.md), this gives \(0<c_{10}<\infty\), and \(c_N\in(0,\infty]\) for every \(N=8k+2\ge10\). The missing finite-N assertion is exclusion of \(c_N=+\infty\) for all sufficiently large \(N\).

The following proposed shortcut is invalid: condition on most SYK coefficients, retain several mutually anticommuting quartic directions, and apply an assumed uniform bounded-density theorem for a Clifford Gaussian perturbation of an arbitrary Hermitian matrix. Anticommutation alone does not supply such a theorem.

## Clifford direction

Write \(A_I=-\gamma_{i_1}\gamma_{i_2}\gamma_{i_3}\gamma_{i_4}\). The \(N-3\) matrices

\[
A_j=-\gamma_1\gamma_2\gamma_3\gamma_j,\qquad 4\le j\le N,
\]

are Hermitian involutions and mutually anticommute. They preserve the parity block. Conditioning on all other coefficients leaves

\[
B+M^{-1/2}\sum_{j=4}^N g_j A_j,\qquad M=\binom N4.
\]

For a unit vector \(u\), the vectors \(A_j u\) are orthonormal for the real inner product \(\operatorname{Re}\langle\cdot,\cdot\rangle\). This gives many independent first-order directions for the eigenvector equation. It does not force an eigenvalue branch to have a nonzero first derivative, or a nondegenerate quadratic term, at a zero eigenvalue. In particular, the quadratic eigenvalue Hessian involves the inverse of the restriction of \(B\) to \(u^\perp\), whose form can be indefinite on the span of the \(A_j u\).

## Conditional Clifford counterexample

This is an auxiliary matrix example, not a SYK counterexample.

Use

\[
\mathcal H=\mathbb C^2\otimes\mathbb C^2\otimes\mathbb C^2,
\qquad \Gamma_i=\sigma_i\otimes I\otimes I,\quad i=1,2,3.
\]

Thus \(\{\Gamma_i,\Gamma_j\}=2\delta_{ij}I\). On the first two tensor factors, let \(P_s\) and \(P_t\) be the orthogonal projections onto the spin singlet and triplet. Fix real \(m>0\), \(b\ne0\), and arbitrary real \(a\), and set

\[
S=\begin{pmatrix}0&0\\0&m\end{pmatrix},\qquad
T=\begin{pmatrix}a&b\\b&0\end{pmatrix},\qquad
B=P_s\otimes S+P_t\otimes T.
\]

The zero eigenvalue of \(B\) is simple, because \(S\) has exactly one zero eigenvalue and \(T\) is invertible. Simultaneous spin rotations on the first two factors preserve \(B\) and rotate the vector \(x\) in

\[
B(x)=B+\sum_{i=1}^3x_i\Gamma_i.
\]

Consequently its simple eigenvalue near zero depends only on \(r=|x|\). Rotate \(x\) to the third axis. The singlet and the zero-magnetic-quantum-number triplet form a four-dimensional invariant subspace, on which the matrix is

\[
C(r)=\begin{pmatrix}S&rI_2\\rI_2&T\end{pmatrix}
=\begin{pmatrix}
0&0&r&0\\
0&m&0&r\\
r&0&a&b\\
0&r&b&0
\end{pmatrix}.
\]

Its determinant is exactly \(r^4\). At \(r=0\), the product of its three nonzero eigenvalues is \(m\det T=-mb^2\). Analytic perturbation of the isolated simple eigenvalue, and the symmetry under \(r\mapsto-r\), therefore give

\[
\lambda(r)=-\frac{r^4}{mb^2}+O(r^6).
\]

The remaining magnetic triplet sectors are \(T+rI_2\) and \(T-rI_2\); their eigenvalues stay separated from zero for sufficiently small \(r\).

Let \(x\) have three independent standard Gaussian coordinates. Its radial measure is a positive smooth multiple of \(r^2\,dr\) near zero. Hence the contribution of this one eigenvalue to the central Poisson density is comparable, as \(\eta\downarrow0\), to

\[
\int_0^\epsilon \frac{\eta r^2}{r^8+\eta^2}\,dr
=\eta^{-1/4}\int_0^{\epsilon\eta^{-1/4}}
\frac{t^2}{1+t^8}\,dt.
\]

The last integral tends to a positive finite constant, so this contribution diverges like \(\eta^{-1/4}\). Even three independent Clifford Gaussian directions can produce an infinite central mean density after conditioning on a deterministic remainder.

This example only excludes a theorem based on three directions and arbitrary \(B\). A subsequent [Clifford averaging obstruction](clifford-averaging-obstruction.md) excludes arbitrary-remainder averaging even with all \(N-3\) retained directions and a traceless remainder. The actual quartic remainder has stronger constraints, identified in [full-space geometry](critical-zero-geometry.md), and its full Gaussian average remains unresolved.

## Remaining approach

At a simple eigenvalue, Hellmann–Feynman gives

\[
\partial_{J_I}\lambda=M^{-1/2}\langle u,A_Iu\rangle.
\]

A uniform lower bound on \(\sum_{|I|=4}\langle u,A_Iu\rangle^2\) yields a finite-N Wegner bound by one-dimensional coarea and the degree of \(\det(H(x)-EI)\). This works at \(N=10\), as proved in the geometry note. A large-N extension must replace this uniform lower bound with control over the probability and singularity order of eigenvectors with very small quartic expectation. Pointwise eigenvector delocalization in a fixed deterministic direction does not supply that control.

Another possible route is to retain a sufficiently rich conditional Gaussian subspace and prove a nonuniform density bound whose constant is integrable over the conditioned remainder. The example above identifies a real obstruction to replacing that integrability problem with an arbitrary-remainder estimate.
