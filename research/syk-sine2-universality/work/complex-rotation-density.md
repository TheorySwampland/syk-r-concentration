# Complex rotation and projector integrability

Date: 2026-11-15. Status: an exact obstruction to a proposed complex-rotation proof is established, pending independent review. The required first-moment condition-number bound for a general orthogonal Pauli family remains open.

## Question

The [orthogonal-pencil bound](orthogonal-pencil-density.md) reduces the finite-density clause to an integrable diagonalizing condition number, or to a weaker direct bound uniform in the regulator. Splitting a real pencil into symmetric and skew-symmetric coefficients gives

\[
A=S+K,\qquad S^T=S,\quad K^T=-K.
\]

The rotated matrix \(S+iK\) is Hermitian. It is tempting to transfer the trivial Hermitian spectral-projector bound to \(S+K\) by complex rotation, possibly first estimating squared projector norms.

The squared-norm step is false already inside the exact orthogonal, pairwise scalar-commutation class. It cannot be used as an intermediate estimate for the desired first moment.

## Exact second-moment obstruction

Let

\[
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]

Both are real orthogonal, \(X\) is symmetric, \(J\) is skew-symmetric, and \(XJ=-JX\). For independent standard Gaussians \(x,y\), set

\[
A=xX+yJ
=\begin{pmatrix}0&a\\b&0\end{pmatrix},
\qquad a=x+y,\quad b=x-y.
\tag{1}
\]

The variables \(a,b\) are independent \(N(0,2)\). Away from \(ab=0\), the matrix is diagonalizable. Its optimally scaled diagonalizing condition number is

\[
\kappa_*(A)
=\sqrt{\max\{|a/b|,\ |b/a|\}}.
\tag{2}
\]

To see optimality, take the two eigenvectors proportional to
\((\sqrt a,\sqrt b)^T\) and \((\sqrt a,-\sqrt b)^T\), with complex square roots when needed. They have equal norm. Their normalized overlap has absolute value
\[
c=\frac{\bigl||a|-|b|\bigr|}{|a|+|b|}.
\]
The optimal condition number for a two-vector eigenbasis is
\(\sqrt{(1+c)/(1-c)}\), obtained by equal column normalization, which gives (2).

The rotational symmetry of the independent pair \(a,b\) now gives

\[
\mathbb E\,\kappa_*(A)^p
=\frac4\pi\int_0^{\pi/4}(\cot\phi)^{p/2}\,d\phi.
\tag{3}
\]

Consequently

\[
\mathbb E\,\kappa_*(A)^p<\infty
\quad\Longleftrightarrow\quad p<2.
\tag{4}
\]

In particular the first moment needed by the sufficient density theorem is finite here, but the second moment is infinite.

The rank-one spectral projectors \(P_\pm\) satisfy

\[
\|P_\pm\|_{\mathrm{op}}
=\frac{|a|+|b|}{2\sqrt{|ab|}}
=\frac{\kappa_*(A)+\kappa_*(A)^{-1}}2.
\tag{5}
\]

Thus their squared operator norms also have infinite expectation. The projector version of the sufficient theorem must keep the square root inside the expectation. Replacing it by a Cauchy–Schwarz or Jensen bound involving
\(\mathbb E\sum_\lambda\|P_\lambda\|_{\mathrm{op}}^2\)
loses the result even for (1).

This is not a counterexample to finite Pauli density. It is a counterexample to a stronger moment estimate that could otherwise be silently inserted into a proof.

## The complex rotation has a logarithmic second-moment boundary

Keep the same independent Gaussian \(x,y\), and rotate only the skew coefficient:

\[
A_\theta=xX+e^{i\theta}yJ.
\]

At \(\theta=\pm\pi/2\), \(A_\theta\) is Hermitian and its projectors have norm one. Its eigenvalues satisfy

\[
\lambda_\pm^2=q_\theta=x^2-e^{2i\theta}y^2.
\]

At a nonexceptional point,

\[
P_\pm(\theta)
=\frac12\left(I\pm\frac{A_\theta}{\sqrt{q_\theta}}\right).
\]

Since these projectors have rank one, their operator and Frobenius norms agree. Direct multiplication yields

\[
\|P_\pm(\theta)\|_{\mathrm{op}}^2
=\frac12+\frac{x^2+y^2}{2|x^2-e^{2i\theta}y^2|}.
\tag{6}
\]

Write \(x=r\cos\phi,\ y=r\sin\phi\). The radial variable cancels, and

\[
\frac{|q_\theta|^2}{r^4}
=1-\cos^2\theta\,\sin^2(2\phi).
\]

Define the complete elliptic integral directly by

\[
\mathsf K(k)=\int_0^{\pi/2}
\frac{du}{\sqrt{1-k^2\sin^2u}}.
\]

Angular integration in (6) gives the exact identity

\[
\mathbb E\,\|P_\pm(\theta)\|_{\mathrm{op}}^2
=\frac12+\frac1\pi\mathsf K(|\cos\theta|).
\tag{7}
\]

Near \(\theta=0\), the singular part of the defining integral comes from \(u\) near \(\pi/2\), where the denominator is comparable to
\(\sqrt{(\pi/2-u)^2+\sin^2\theta}\).
Hence

\[
\mathbb E\,\|P_\pm(\theta)\|_{\mathrm{op}}^2
=\frac1\pi\log\frac1{|\theta|}+O(1).
\tag{8}
\]

There is therefore no uniform squared-projector estimate when rotating from the Hermitian form to the real orthogonal pencil.

By contrast, (6) is pointwise bounded above by its value at \(\theta=0\), and (3)–(5) show that every projector moment of order \(p<2\) is uniformly integrable in this particular rotation. The failure occurs specifically at the squared norm; it does not justify concluding that the first moment must diverge.

## Why a strip argument cannot ignore exceptional points

For fixed nonzero \(x,y\), the equation

\[
x^2-e^{2i\theta}y^2=0
\]

has complex-\(\theta\) solutions with real part zero and imaginary part determined by \(\log|x/y|\). They lie inside the strip between the two Hermitian lines \(\operatorname{Re}\theta=\pm\pi/2\). The individual projectors have branch singularities there.

Thus a three-lines argument treating the projectors as bounded holomorphic functions on the entire strip has a false hypothesis. Hermitian bounds on the two boundary lines do not eliminate the interior exceptional set. Gaussian contour rotation would likewise have to account for those singularities and for the resulting integrability, rather than merely replacing the skew coefficient by its imaginary multiple.

## Remaining requirement

The example uses independent coefficients and the exact orthogonal Pauli relations, so the obstruction cannot be dismissed as a fixed-remainder or Toeplitz artifact. It establishes that second-moment projector control and an unqualified holomorphic-strip continuation are unavailable as general proofs.

It does not settle the actual first-moment target. A successful complex-rotation method must control the exceptional contributions in an \(L^1\) or another genuinely subcritical norm, uniformly over the remaining coefficient directions, and then supply the all-regulator bound. No such theorem for a general orthogonal Pauli commutation graph was obtained here.
