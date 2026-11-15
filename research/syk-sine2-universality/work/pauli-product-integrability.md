# Local integrability of the nine-Pauli critical point

Date: 2026-11-15. The entry was reread in full. Status: the previously unresolved nine-Pauli example has a bounded local mean spectral density at its Hessian-rank-one point. This is a local result for that complete nine-parameter pencil, not a proof of central density finiteness for all Pauli families or full quartic SYK.

## Result

The example in [Pauli density bridge](pauli-density-bridge.md) has a simple critical zero with a rank-one positive Hessian and a nonzero cubic product on its quadratic nullspace. Its exact determinant, including every coefficient direction, admits local analytic coordinates in which

\[
\det H=z^2+\alpha bc.
\tag{1}
\]

The coefficient density remains smooth and bounded under this coordinate change. The pushforward of bounded density on a compact coordinate neighborhood through (1) has a bounded density. Since the seven other eigenvalues stay separated from zero, the simple eigenvalue has a local linear small-ball bound. In particular, this point does not give an infinite central Poisson boundary value.

## Full coefficient chart

Retain the Pauli convention and ordered labels from the bridge note:

\[
P(x,z)=i^{|x\cap z|}X^xZ^z,
\]

\[
(6,6),(6,0),(5,5),(5,0),(3,0),(3,4),(4,1),(4,0),(4,3).
\]

Use all nine independent real coefficients, parameterized by

\[
(p,\ a+p,\ q,\ b+q,\ c-r,\ r,\ u,\ d-u-v,\ v).
\tag{2}
\]

This is an invertible linear coordinate change. The four variables \(a,b,c,d\) are precisely the couplings from the basis vector \(|000\rangle\) to the four bit-flip channels. The five remaining variables are independent annihilator directions.

The critical point is

\[
a=b=c=d=0,\qquad
(p,q,r,u,v)=(-2,-3,-3,1,-4).
\tag{3}
\]

Order the computational basis as

\[
(0,1,2,7;\ 3,4,5,6).
\]

The matrix has the exact block form

\[
H=
\begin{pmatrix}
A&D^\top\\D&B
\end{pmatrix},
\]

where

\[
A=
\begin{pmatrix}
0&0&0&0\\
0&0&c&a\\
0&c&0&b\\
0&a&b&0
\end{pmatrix},
\]

\[
D=
\begin{pmatrix}
c&0&0&d-2u\\
d&b+2q&a+2p&c-2r\\
b&d-2u-2v&0&0\\
a&0&d-2v&0
\end{pmatrix},
\]

\[
B=
\begin{pmatrix}
0&0&a+2p&b+2q\\
0&0&0&0\\
a+2p&0&0&c-2r\\
b+2q&0&c-2r&0
\end{pmatrix}.
\tag{4}
\]

Thus the cubic product is part of the complete pencil, not an artifact of a specially chosen four-dimensional slice.

## Exact determinant identity

Define

\[
s_1=a(a+2p),\qquad
s_2=b(b+2q),\qquad
s_3=c(c-2r),
\]

\[
\begin{aligned}
L_1&=d^2-2d(u+v)+2u(u+v),\\
L_2&=d^2-2d(u+v)+2uv,\\
L_3&=d^2-2d(u+v)+2v(u+v),
\end{aligned}
\]

and the quartic polynomial

\[
\begin{aligned}
P={}&s_1^2+s_2^2+s_3^2
-2(s_1s_2+s_1s_3+s_2s_3)\\
&-2(s_1L_1+s_2L_2+s_3L_3)
+d(d-2u)(d-2v)(d-2u-2v).
\end{aligned}
\tag{5}
\]

Direct expansion of (4) yields

\[
\boxed{
\det H=P^2+abcR,\qquad
R=-64(a+2p)(b+2q)(c-2r)(d-u-v)^2.
}
\tag{6}
\]

This polynomial identity is verified over all nine symbolic variables in [pauli-product-integrability.py](pauli-product-integrability.py). The script also constructs the matrix directly from the Pauli labels, so the block convention is tied to the original coefficient family rather than inferred from the Taylor jet.

The persisted symbolic check completed successfully with exit code zero. Reproduce it from the repository root with:

~~~sh
uv run --with sympy python research/syk-sine2-universality/work/pauli-product-integrability.py
~~~

Its assertions verify the full determinant identity and the three constants below; no numerical approximation or random sampling is used.

At (3),

\[
P=0,\qquad
\partial_dP=-96,\qquad
R=-82944.
\tag{7}
\]

The restriction of \(H\) to \(|000\rangle^\perp\) has determinant \(331776\), so the zero eigenvalue is simple there.

## Exact local normal form

Keep \(b,c,p,q,r,u,v\) as coordinates, and replace \(a,d\) by

\[
\alpha=aR,\qquad z=P.
\tag{8}
\]

At (3), the derivative of \(\alpha\) with respect to \(a\) is \(R=-82944\), and its derivative with respect to \(d\) vanishes because \(a=0\). Together with \(\partial_dP=-96\), this makes the two-by-two coordinate Jacobian invertible.

The real-analytic inverse function theorem therefore applies in a full nine-dimensional neighborhood. Equation (6) becomes exactly

\[
\det H=z^2+\alpha bc,
\]

with no omitted higher-order terms and with all five annihilator parameters retained. The original Gaussian measure transforms to a smooth positive density, bounded on a sufficiently small compact coordinate box.

This removes the ambiguity left by a cubic Taylor jet: the cubic product survives as an exact normal form after multiplication by a nonvanishing analytic factor and a coordinate change.

## Bounded density of a square plus a product

Consider Lebesgue measure on a box \([-\delta,\delta]^4\) with coordinates \((z,\alpha,b,c)\). The pushforward of the last three coordinates by \(q=\alpha bc\) has density

\[
h(q)=2\left(\log\frac{\delta^3}{|q|}\right)^2
\mathbf1_{\{0<|q|<\delta^3\}}.
\tag{9}
\]

For example, (9) follows by taking logarithms of the absolute values of three uniform variables. In particular, \(h\in L^p(\mathbb R)\) for every finite \(p\).

The pushforward of \(z\)-Lebesgue measure by \(s=z^2\) has density

\[
k(s)=s^{-1/2}\mathbf1_{\{0<s<\delta^2\}},
\tag{10}
\]

which belongs to \(L^q\) for every \(1\leq q<2\). The density of \(z^2+\alpha bc\) is \(k*h\). Young's convolution inequality, with exponents \(3/2\) and \(3\), gives

\[
\|k*h\|_\infty
\leq\|k\|_{3/2}\|h\|_3<\infty.
\tag{11}
\]

Any bounded joint weight on the box is dominated by a constant times Lebesgue measure. The five unused coordinates merely contribute a finite volume factor. Therefore the full transformed coefficient measure has

\[
\mathbb P_{\mathrm{local}}\{|\det H-E|\leq t\}
\leq C t
\tag{12}
\]

uniformly in \(E\), for sufficiently small \(t\).

The same elementary argument proves a useful broader lemma: a power \(z^m\), \(m\geq2\), plus a product of finitely many independent coordinate variables has locally bounded pushforward density. The power density belongs to \(L^q\) for \(q<m/(m-1)\), while a coordinate product has only logarithmic singularities and belongs to every finite \(L^p\). Choose conjugate exponents with \(p>m\). This lemma concerns an exact coordinate normal form; a leading Taylor monomial alone does not justify its application.

## Consequence for the small eigenvalue

On a sufficiently small neighborhood of (3), the seven nonzero eigenvalues stay bounded away from zero, while the remaining eigenvalue has a real-analytic branch \(\lambda(J)\). Analytic deflation of the characteristic polynomial gives

\[
\det H(J)=G(J)\lambda(J),
\]

where \(G\) is the analytic nonvanishing product of those seven eigenvalues. At the base point \(G=331776>0\); shrink the neighborhood so \(G>0\). In the coordinates of (8), make the further analytic change

\[
\widehat z=\frac{z}{\sqrt G},\qquad
\widehat\alpha=\frac{\alpha}{G},
\]

leaving all other coordinates fixed. At the base point \(z=\alpha=0\), its two-by-two Jacobian is diagonal with nonzero entries \(G^{-1/2}\) and \(G^{-1}\). It is a local analytic diffeomorphism, and now the eigenvalue itself has the exact normal form

\[
\lambda=\widehat z^{\,2}+\widehat\alpha bc.
\tag{13}
\]

The bounded-density argument therefore applies directly to \(\lambda\), including at every sufficiently nearby energy. In particular,

\[
\mathbb P_{\mathrm{local}}\{|\lambda(J)-E|\leq t\}\leq C_1t
\tag{14}
\]

uniformly in \(E\). The normalized local mean spectral measure has a bounded density and hence a finite central Poisson upper bound. This includes every parameter direction of the nine-Pauli Gaussian ensemble. The second coordinate change is necessary for the full density assertion; comparison of \(|\lambda|\) with \(|\det H|\) alone would establish only the central linear-mass bound.

## Scope

The example still disproves a universal Hessian-rank-three claim. It no longer supplies an unresolved candidate for a divergent local central density: its higher-order structure is now integrated explicitly.

This result does not exclude persistent rank-two product nodes, more singular simple-zero branches, or multiple-zero strata in the full quartic SYK family. It shows that an exact determinant factorization can resolve a low-Hessian-rank point without a global classification or a uniform gradient estimate.
