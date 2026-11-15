# Regulator displacement and the first-moment target

Research date: 2026-11-15. Status: the identities and sufficient bounds below are derived, pending independent review. The required averaged Lipschitz bound has not been proved for the full orthogonal Pauli pencil.

## A target without an eigenbasis condition number

Use the exact chiral reduction from [orthogonal-pencil density](orthogonal-pencil-density.md):

\[
B(t)=tI_n+A,\qquad
A=\sum_i\sigma_i g_iC_i,
\]

with independent Gaussian coefficients and the specified orthogonal symmetric/skew Pauli matrices \(C_i\). The independent scalar \(t\) has density \(f_0\). Set

\[
I_\eta(A)=
\int_{\mathbb R}
\eta\,\operatorname{Tr}
\bigl(B(t)B(t)^*+\eta^2I\bigr)^{-1}\,dt.
\tag{1}
\]

The conditional central Poisson average obeys

\[
q_\eta(A)\le\frac{\|f_0\|_\infty}{\pi n}I_\eta(A).
\tag{2}
\]

Define the \(2n\times2n\) matrix

\[
Z_\eta(A)=
\begin{pmatrix}
-A&-i\eta I\\
-i\eta I&-A^*
\end{pmatrix},
\qquad
S_\eta(A)=\sum_{\zeta\in\operatorname{spec}Z_\eta}
|\operatorname{Im}\zeta|,
\tag{3}
\]

counting eigenvalues algebraically. Then

\[
I_\eta(A)=\frac{\pi}{2}\,\partial_\eta S_\eta(A),
\qquad \eta>0.
\tag{4}
\]

There is also the estimate

\[
I_\eta(A)\le
\frac{\pi}{\eta}\bigl(S_\eta(A)-S_0(A)\bigr).
\tag{5}
\]

Consequently the concrete averaged Lipschitz estimate

\[
\mathbb E\bigl[S_\eta(A)-S_0(A)\bigr]\le L_N\eta
\qquad (0<\eta<\eta_N)
\tag{6}
\]

would give

\[
\sup_{0<\eta<\eta_N}\mathbb E q_\eta(A)
\le\frac{\|f_0\|_\infty L_N}{n}.
\tag{7}
\]

Any finite constants \(L_N,\eta_N>0\) would suffice for the finite-density clause at that size. This target includes all complex eigenvalues approaching the real axis and requires no exchange of conditional boundary limits.

## Derivation of the displacement identity

Put

\[
F_\eta(A)=
\int_{\mathbb R}
\log\frac{\det(B(t)B(t)^*+\eta^2I)}
{\det(B(t)B(t)^*)}\,dt.
\tag{8}
\]

The logarithmic singularities at real eigenvalues are integrable, including at defective eigenvalues. At infinity the integrand is \(O_A(\eta^2/t^2)\), so (8) is a finite nonnegative number for each fixed matrix and regulator.

The block determinant identity gives

\[
\det(tI_{2n}-Z_\eta)
=
\det\begin{pmatrix}
tI+A&i\eta I\\
i\eta I&tI+A^*
\end{pmatrix}
=\det(B(t)B(t)^*+\eta^2I).
\tag{9}
\]

The polynomial on the right is strictly positive for real \(t\) when \(\eta>0\). Thus \(Z_\eta\) has no real eigenvalue. Its characteristic polynomial has real coefficients, and its roots come in conjugate pairs.

For two monic polynomials whose root sums agree, the convergent real-line logarithmic integral equals \(\pi\) times the change in the sum of absolute imaginary parts of their roots. Here the common root sum is \(-2\operatorname{Re}\operatorname{Tr}A\). This elementary identity follows by factoring the polynomials and using

\[
\int_{\mathbb R}
\log\frac{(t-a)^2+b^2}{(t-a)^2+c^2}\,dt
=2\pi(|b|-|c|),
\]

with the same conclusion for translated centers after cancellation of the common asymptotic terms. Applying it to (9) and its \(\eta=0\) value gives

\[
F_\eta(A)=\pi\bigl(S_\eta(A)-S_0(A)\bigr).
\tag{10}
\]

In particular,

\[
S_0(A)=2\sum_{\lambda\in\operatorname{spec}A}
|\operatorname{Im}\lambda|.
\]

Differentiating (8) for \(\eta>0\) yields

\[
\partial_\eta F_\eta(A)=2I_\eta(A),
\]

which proves (4). The derivative exists even at collisions inside either half-plane: the sum of the eigenvalues in that half-plane is given by a Riesz contour trace, while (9) excludes crossings of the real line for positive \(\eta\).

## Why displacement controls the derivative

An upper bound on an arbitrary function does not control its derivative. Here the required implication follows from concavity in the squared regulator.

Define \(G_A(s)=F_{\sqrt s}(A)\). Each integrand
\(\log\det(BB^*+sI)-\log\det(BB^*)\)
is increasing and concave in \(s\). Hence \(G_A\) is concave, \(G_A(0)=0\), and

\[
sG_A'(s)\le G_A(s).
\]

Since \(I_\eta(A)=\eta G_A'(\eta^2)\), this proves (5).

The bounds are valid pointwise and can be averaged by Tonelli. For the Gaussian pencil, \(I_\eta\) has a finite expectation at every fixed \(\eta>0\): split the \(t\)-integral at \(2\|A\|+2\eta\), use the trivial inverse bound on the compact part and \(s_{\min}(tI+A)\ge |t|-\|A\|\) on the tails.

Conversely, if \(\mathbb EI_\eta\le K_N\) uniformly for small regulators, then integrating (4) gives

\[
\mathbb E(S_\eta-S_0)\le\frac{2K_N}{\pi}\eta.
\]

Thus (6) is equivalent, up to constants, to a uniform bound on the *unweighted* scalar-shift integral (1). It is a sufficient condition for the Gaussian-weighted density; no equivalence with that weaker weighted condition is asserted.

## A sharper first-moment projector bound

The condition-number route can also be kept strictly at first moment. For any diagonalizable matrix with distinct spectral projectors \(P_1,\ldots,P_r\), write
\(k_j=\|P_j\|_{\rm op}\). Then

\[
\boxed{\qquad
\max_j k_j\le\kappa_*(A)\le\sum_{j=1}^r k_j.
\qquad}
\tag{11}
\]

For the upper bound, use the positive metric

\[
G=\sum_j k_j^{-1}P_j^*P_j.
\]

Weighted Cauchy–Schwarz and \(\sum_jP_j=I\) imply

\[
\frac1{\sum_jk_j}I\le G\le\left(\sum_jk_j\right)I.
\]

The eigenspaces are orthogonal in this metric, so \(G^{1/2}AG^{-1/2}\) is normal. Its similarity condition number is at most \(\sum_jk_j\). The lower bound follows from \(P_j=V\Pi_jV^{-1}\) in any diagonalization.

At fixed dimension, angular \(L^1\) integrability of \(\kappa_*\) is therefore equivalent to that of the sum of all projector norms. No squared-projector expectation is needed. Bound (11) improves the dimension factor in the earlier sufficient estimate, but does not establish the expectation for the actual ensemble.

## Why the complex-rotation shortcut stops at \(L^2\)

[Complex-rotation density](complex-rotation-density.md) gives a counterexample to an \(L^2\) intermediate estimate **inside** the orthogonal Pauli class. Take independent standard Gaussians \(x,y\) and

\[
A=xX+yJ,\qquad
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\quad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]

Both coefficients are orthogonal and anticommute. With \(a=x+y\), \(b=x-y\),

\[
\kappa_*(A)
=\sqrt{\max\{|a/b|,|b/a|\}},
\]

so \(\mathbb E\kappa_*^p<\infty\) exactly for \(p<2\). In particular the first moment is finite while the second is infinite.

Rotating the skew coefficient to \(e^{i\theta}yJ\) reaches a Hermitian pencil at \(\theta=\pi/2\), but the squared projector expectation grows logarithmically as \(\theta\to0\). Interior exceptional points obstruct an unqualified holomorphic-strip or three-lines argument. Hermitian endpoint conditioning does not supply a uniform \(L^2\) boundary estimate.

This example does not refute the first-moment theorem needed for finite density. It shows why squaring projector norms and then using Jensen or Cauchy–Schwarz can lose the required integrability.

## The remaining algebraic and averaging gap

[Condition-number angular analysis](condition-number-angular.md) adds two restrictions on possible persistent spectral factors. In a genuinely anticommuting independent Pauli family there is no eigenvalue that is a linear form in all coefficients. A centered quadratic spectral factor also imposes a strong partition condition on the commutation graph. These restrictions exclude some repeated-path mechanisms but do not control higher-degree exceptional strata.

No proof was obtained that the independent symmetric/skew Gaussian coefficients imply (6), or that their spectral projector norms have an integrable angular first moment. The new displacement formulation avoids unnecessary eigenbasis squaring and retains all near-real complex modes; it does not replace that missing estimate with a claimed bound.

The separate [four-path theorem](orthogonal-exception.md) proves the first-moment condition-number bound for the anticommutation graph \(P_4\). That complete local-stratum calculation is restricted to its four-generator algebra; no implication for arbitrary graphs is being used here.

The universal chiral representation can be large, but its dimension is irrelevant to a fixed-\(N\) existence argument so long as the resulting constant is finite. No computation in that representation is proposed or claimed here. Uniform microscopic counting moments remain a further problem even if (6) is eventually proved with arbitrary \(N\)-dependent constants.
