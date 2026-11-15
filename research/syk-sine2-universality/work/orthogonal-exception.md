# Angular conditioning for the four-path pencil

Research date: 2026-11-15. Status: the global angular integrability argument below is complete as a research derivation, pending independent review. It proves the condition-number criterion for the four-vertex path anticommutation graph, with every symmetric/skew signature and fixed positive Gaussian variances. It does not prove the criterion for arbitrary Pauli graphs or the full quartic SYK family.

## Theorem and normal form

Suppose four real orthogonal coefficient matrices have anticommutation graph \(P_4\): consecutive matrices anticommute, and all other pairs commute. Each coefficient is symmetric or skew-symmetric. For independent nondegenerate real Gaussian coefficients, their sum \(A\) satisfies

\[
\mathbb E\,\kappa_*(A)<\infty.
\tag{1}
\]

Thus the independent scalar-shift pencil \(tI+A\) has a bounded central Poisson average uniformly in its regulator, by [scalar-shift density](scalar-shift-density.md).

After multiplying skew generators by \(i\), the Hermitian involution algebra has the two-qubit normal form

\[
P_1=X\otimes I,\quad P_2=Z\otimes I,\quad
P_3=X\otimes X,\quad P_4=I\otimes Z.
\]

Its sixteen monomials give the full \(4\times4\) matrix algebra. Every representation is a unitary direct sum of copies. Hence it suffices to treat

\[
A=aP_1+bP_2+cP_3+dP_4,
\tag{2}
\]

where each of \(a,b,c,d\) is either a real coordinate or \(i\) times a real coordinate. Their squares are real with prescribed signs. Unitary equivalence and direct sums do not increase the diagonalization bound used below.

Because \(\kappa_*\) is homogeneous of degree zero, it suffices to prove its integrability on the real coefficient sphere

\[
|a|^2+|b|^2+|c|^2+|d|^2=1.
\]

Any fixed positive Gaussian variances induce a bounded smooth angular density relative to this sphere.

## Exact spectral algebra

Direct multiplication gives

\[
A^2=RI+2M,\qquad
R=a^2+b^2+c^2+d^2,
\]

where

\[
M=ac(I\otimes X)+ad(X\otimes Z)+bd(Z\otimes Z).
\]

The three displayed Pauli matrices anticommute pairwise. Therefore

\[
M^2=TI,\qquad
T=a^2c^2+a^2d^2+b^2d^2,
\]

and

\[
\det(\lambda I-A)=\lambda^4-2R\lambda^2+\Delta,
\qquad
\Delta=R^2-4T.
\tag{3}
\]

Away from \(T\Delta=0\), the four spectral projectors are

\[
P_{\epsilon,\delta}
=\frac14
\left(I+\frac{\delta A}{\sqrt{R+2\epsilon\sqrt T}}\right)
\left(I+\frac{\epsilon M}{\sqrt T}\right),
\qquad \epsilon,\delta\in\{\pm1\}.
\tag{4}
\]

All square-root choices merely permute the projectors. Set

\[
L(R,T)=\frac{\sqrt{|R|+\sqrt{|T|}}}{\sqrt{|R^2-4T|}},
\qquad
\Phi(R,T)=\frac{L(R,T)}{\sqrt{|T|}}.
\]

Since the operator norm of \(A\) is bounded on the coefficient sphere, (4) and the spectral-projector criterion give

\[
\kappa_*(A)
\le C\left[
1+L(R,T)
+\frac{\|M\|}{\sqrt{|T|}}
+\|M\|\Phi(R,T)
\right].
\tag{5}
\]

Indeed, the two squared eigenvalues have product \(\Delta\) and maximum modulus at most \(|R|+2\sqrt{|T|}\), giving the factor \(L\). The exceptional algebraic set itself has surface measure zero.

## Two elementary integral bounds

First, \(\Phi\) is locally integrable as a function of the two real variables \(R,T\).

In the region \(|T|<R^2/8\),

\[
\Phi(R,T)\le C|T|^{-1/2}|R|^{-1/2},
\]

whose integral in \(T\) up to \(R^2/8\) is \(O(|R|^{1/2})\). In the complementary region put \(R=\sqrt{|T|}\,u\), with \(u\) bounded. The integrand times \(dR\) is bounded by

\[
C|T|^{-1/4}
\frac{\sqrt{|u|+1}}{\sqrt{|u^2-4\operatorname{sgn}T|}}\,du.
\]

The possible singularities at \(u=\pm2\) are ordinary inverse square roots. The remaining \(T^{-1/4}\) is integrable.

Second, on any fixed bounded \(R\)-interval,

\[
\sup_{|T|\le T_0}\int L(R,T)\,dR<\infty.
\tag{6}
\]

For \(|R|\ge4\sqrt{|T|}\), the integrand is \(O(|R|^{-1/2})\). In the remaining region the same substitution gives a bounded \(u\)-integral multiplied by \(|T|^{1/4}\).

We will also use that inverse square roots of nondegenerate real quadratic forms in two variables are locally integrable. The slightly degenerate expression

\[
|u^2\pm v^2w^2|^{-1/2}
\]

is locally integrable in three variables: integrate \(u\) first to obtain \(O(1+\log_+(1/|vw|))\), then integrate \(v,w\).

## The exceptional strata away from a nilpotent axis

The possible exceptional set is \(T\Delta=0\).

### \(T=0\), \(R\ne0\)

Here \(L\) is bounded, so it suffices to integrate \(\|M\|/\sqrt{|T|}\). The gradient of \(T\) can vanish only when \(M=0\). The latter locus is the union of the three coordinate planes

\[
\{a=b=0\},\qquad \{a=d=0\},\qquad \{c=d=0\}.
\tag{7}
\]

At a point of one of these planes with two active coordinates and \(R\ne0\), \(T\) is a nondegenerate quadratic form in the two normal coordinates, with smoothly varying coefficients. At intersections of the planes on a single coordinate axis, \(T\), after multiplication and coordinate changes by nonzero analytic units, has either a nondegenerate two-variable quadratic form or the form \(u^2\pm v^2w^2\). For example, near the \(b\)-axis,

\[
T=(a^2+b^2)d^2+a^2c^2,
\]

and \(a^2+b^2\) stays nonzero. The integral bounds above apply. Thus even the cruder bound \(|T|^{-1/2}\) is locally integrable here.

### \(\Delta=0\), \(T\ne0\)

Here only \(|\Delta|^{-1/2}\) is needed. The exact factorization is

\[
\Delta=(a^2+b^2-c^2-d^2)^2+4b^2c^2.
\tag{8}
\]

After the prescribed Wick signs, this is a sum or difference of two real squares. Away from their common zero, its vanishing is regular. At a common zero with exactly one of \(b,c\) zero, it is a nondegenerate quadratic form in two local coordinates. At \(b=c=0\), use \(u=a^2+b^2-c^2-d^2\) as a coordinate; because \(T\ne0\), both \(a,d\) are nonzero. The local form is \(u^2\pm4v^2w^2\). All cases are covered by the elementary integral bounds.

### \(R=T=0\), \(M\ne0\)

All four coefficients are nonzero at such a point. Moreover \(R,T\) are independent local coordinates. Indeed, dependence of their gradients with all coefficients nonzero would require simultaneously

\[
c^2+d^2=d^2=a^2=a^2+b^2,
\]

which forces \(b=c=0\), a contradiction. If any coefficient were zero on \(R=T=0\), the equations would force \(M=0\).

Thus (5) reduces to local integrability of \(\Phi(R,T)\), already proved.

## Nilpotent-axis intersection

It remains to treat \(R=T=0\) and \(M=0\). On the sphere these points have two active coordinates of opposite Wick-square sign.

### Active middle pair \(b,c\)

Here \(a=d=0\), \(b,c\ne0\), and \(b^2+c^2=0\). Preserve \(\rho=R\) as a coordinate. The quadratic form of \(T\) in the underlying real normal coordinates of \(a,d\) is nondegenerate. Its signature depends on their Wick signs. In the indefinite case, the analytic Morse lemma with parameter \(\rho\) gives coordinates \(u,v\) with

\[
T=uv,\qquad \|M\|\le C(|u|+|v|).
\]

The coordinate Jacobian is bounded above and below. Integrate \(\rho\) first in (5), using (6). The most singular resulting term is bounded by

\[
C\frac{|u|+|v|}{\sqrt{|uv|}},
\]

which is integrable. In the definite case the normal form is \(T=\pm(u^2+v^2)\); the corresponding quotient \(\|M\|/\sqrt{|T|}\) is bounded. Equation (6) controls that case as well. This also controls the other terms in (5).

### Active endpoint pair \(c,d\)

The reflected case with active \(a,b\) is identical. Now \(a=b=0\), \(c,d\ne0\), and \(c^2+d^2=0\). Let \(x\) be the underlying real coordinate of \(a\), so \(a^2=\delta x^2\), \(\delta\in\{\pm1\}\). Use \(\rho=R\) as another coordinate, and change the underlying real coordinate of \(b\) to \(\beta\) using the nonzero analytic unit \(\sqrt{|d^2-a^2|}\). Then, exactly,

\[
T=\epsilon\beta^2+\delta x^2\rho-x^4,
\qquad
\Delta=(\rho-2\delta x^2)^2-4\epsilon\beta^2,
\tag{9}
\]

with a fixed \(\epsilon\in\{\pm1\}\), and

\[
\|M\|\le C(|x|+|\beta|).
\]

Perform the elementary weighted blowup with weights \((1,2,2)\) for \((x,\rho,\beta)\). Three types of charts, with finitely many sign choices, cover a punctured neighborhood:

\[
\begin{array}{lll}
x=\pm r,&\rho=r^2u,&\beta=r^2v,\\
\rho=\pm r^2,&x=ru,&\beta=r^2v,\\
\beta=\pm r^2,&x=ru,&\rho=r^2v.
\end{array}
\tag{10}
\]

The variables \(u,v\) range over bounded boxes; the absolute Jacobian is a constant times \(r^4\). Equation (5) is bounded by \(Cr^{-2}\) times an angular function. The radial factor is therefore \(r^2\,dr\), which is integrable.

For completeness, every angular intersection is accounted for:

* In the \(x\)-chart, \(\bar R=u\), \(\bar T=\epsilon v^2+\delta u-1\), and \(\bar\Delta=(u-2\delta)^2-4\epsilon v^2\). Zeros of \(\bar T\) are regular. The only critical zero of \(\bar\Delta\) is a nondegenerate quadratic point where \(\bar T=1\). At a common zero, \(u=0\) and \(\epsilon v^2=1\), so \((u,\bar T)\) are independent coordinates. The bound for \(\Phi\) applies there.
* In the \(\rho\)-chart, \(\bar R=s\in\{\pm1\}\), \(\bar T=\epsilon v^2+\delta s u^2-u^4\), and \(\bar\Delta=1-4\bar T\). The two divisors cannot meet. Critical zeros of \(\bar T\) occur only at \(u=v=0\), where its Hessian is nondegenerate. Critical zeros of \(\bar\Delta\) occur only when \(\delta s=1\), \(u^2=1/2\), \(v=0\); the local quadratic form is again nondegenerate.
* In the \(\beta\)-chart, \(\bar R=v\), \(\bar T=\epsilon+\delta u^2v-u^4\), and \(\bar\Delta=(v-2\delta u^2)^2-4\epsilon\). A zero of \(\bar T\) has \(u\ne0\), so it is regular. If \(\epsilon=-1\), \(\bar\Delta\) never vanishes. If \(\epsilon=1\), its two zero curves are disjoint and regular. At a common zero, \(v=0\) and \(u=\pm1\), and \((v,\bar T)\) are independent coordinates.

Thus the angular factors are locally integrable on each compact chart. Combined with the radial \(r^2\,dr\) factor, this closes the endpoint-pair stratum.

## Conclusion and limitation

All exceptional points on the compact coefficient sphere have integrable neighborhoods, so (1) follows. The proof includes the intersections where generic square-root-collision reasoning alone would not suffice.

The four-path graph is not a cograph. This therefore extends the earlier recursive commuting/anticommuting result to an actual noncograph family. It uses its special quartic characteristic polynomial and does not provide an induction that handles a four-path coupled to an arbitrary additional Pauli direction. No all-family condition-number theorem, full-SYK density theorem, or uniform microscopic estimate follows from this finite graph calculation alone.
