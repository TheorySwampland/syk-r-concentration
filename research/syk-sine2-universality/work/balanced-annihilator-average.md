# Averaging along a complete annihilator: limit and quotient

Research date: 2026-11-15. Status: the counterexample and Spin-radical identity below are exact derivations, pending independent review. The counterexample is a general linear Hermitian pencil, not a quartic SYK counterexample.

## A high-rank witness does not control every neighborhood

The fixed-state rational-minor argument in [annihilator cubic test](annihilator-cubic-test.md) excludes persistent indefinite rank-two nodes at a state whose complete annihilator contains a high-Hessian-rank witness. It does not imply that every lower-rank point in the same annihilator has a locally bounded spectral density after all coefficients are averaged.

The following homogeneous, traceless, real-symmetric \(16\times16\) pencil proves that stronger claim false. It has:

* a fixed critical state \(\psi\);
* a two-dimensional complete annihilator of \(\psi\);
* Hessian rank three at every simple-zero annihilator member with \(y\ne0\);
* a rank-one point whose every coefficient neighborhood contributes at least \(ct\log(1/t)\) spectral mass.

Thus polynomial nonvanishing of a Hessian minor somewhere on the annihilator does not by itself give an integrable local averaging constant.

## Explicit linear pencil

Let

\[
S=\begin{pmatrix}0&0\\1&0\end{pmatrix},
\qquad e=\begin{pmatrix}0\\1\end{pmatrix},
\qquad
K(y,z)=zI_2-yS,
\]

and define the real-symmetric \(4\times4\) block

\[
D(y,z)=
\begin{pmatrix}
0_2&K(y,z)\\
K(y,z)^T&-z ee^T
\end{pmatrix}.
\tag{1}
\]

For \(z\ne0\), \(K\) and \(D\) are invertible. Put

\[
\mathcal D(y,z)
=
\operatorname{diag}
\left(-z,D(y,z),D(y,z),\frac z2 I_6\right),
\]

which has dimension fifteen. Let \(v(x)\) have three nonzero coordinates: \(x_1\) in the scalar \(-z\) block, and \(x_2,x_3\) in the first coordinate of the upper two-dimensional half of the two \(D\) blocks. Set

\[
\mathcal H(x_1,x_2,x_3,y,z)
=
\begin{pmatrix}
0&v(x)^T\\
v(x)&\mathcal D(y,z)
\end{pmatrix}.
\tag{2}
\]

Every entry is linear in the five real parameters. The trace is

\[
-z-z-z+6(z/2)=0.
\]

Take all five parameters to be independent standard Gaussians, so this is a centered homogeneous Gaussian Hermitian pencil.

Let \(\psi\) be the first coordinate vector. Since
\(\mathcal H\psi=(0,v(x))^T\), its complete annihilator inside this coefficient space is exactly

\[
\mathcal A_\psi=\{x_1=x_2=x_3=0\},
\]

with free coordinates \(y,z\). Every coefficient matrix has zero expectation in \(\psi\). For \(z\ne0\), every member of this annihilator has a simple zero at \(\psi\).

## Exact Schur polynomial

The upper-left block of \(D^{-1}\) is

\[
zK^{-T}ee^TK^{-1}.
\]

Since \(e^TK^{-1}(1,0)^T=y/z^2\), its first diagonal entry is \(y^2/z^3\). Therefore

\[
-v(x)^T\mathcal D(y,z)^{-1}v(x)
=
\frac{x_1^2}{z}
-\frac{y^2(x_2^2+x_3^2)}{z^3}.
\tag{3}
\]

Near

\[
(x_1,x_2,x_3,y,z)=(0,0,0,0,1),
\]

there is one analytic eigenvalue branch \(\lambda\) near zero, while every other eigenvalue stays separated from zero. The determinant Schur formula and division by the product of those nonzero eigenvalues give

\[
\lambda
=
u(x,y,z)
\left[z^2x_1^2-y^2(x_2^2+x_3^2)\right],
\tag{4}
\]

where \(u\) is analytic and bounded away from zero. Thus the exact branch, not just its Taylor polynomial, has the displayed zero geometry.

At an annihilator point with \(z\ne0\), its transverse Hessian is

\[
\operatorname{diag}
\left(\frac2z,-\frac{2y^2}{z^3},-\frac{2y^2}{z^3}\right).
\tag{5}
\]

Its rank is three for \(y\ne0\), while at \(y=0\) it has rank one. In particular there are genuine high-rank witnesses arbitrarily close within the complete annihilator.

## Divergent full-neighborhood mass

Inside any sufficiently small neighborhood of the rank-one point, restrict \((x_2,x_3)\) to an annulus

\[
0<a\le r:=\sqrt{x_2^2+x_3^2}\le b
\]

and \(z\) to a compact positive interval near one. Such an annulus can be chosen inside every neighborhood, with \(a,b\) depending on that neighborhood. Introduce

\[
\xi=zx_1-r y,\qquad
\zeta=zx_1+r y.
\]

The Jacobian in \((x_1,y)\) has magnitude \(2zr\), bounded above and below on this restricted region, and the bracket in (4) is exactly \(\xi\zeta\).

The Gaussian coefficient density is positive and smooth there. Since \(u\) is a nonvanishing unit, the local spectral mass in \([-t,t]\) is bounded below by

\[
c\,t\log(1/t).
\tag{6}
\]

Equivalently, the central Poisson average diverges logarithmically. The other eigenvalue branches cannot cancel this nonnegative contribution.

The geometry explains the failure. One critical component is the fixed-state annihilator \(x_1=x_2=x_3=0\), generically with Hessian rank three. A second critical component is \(x_1=y=0\), with \((x_2,x_3)\ne(0,0)\). Its eigenvector differs from \(\psi\), and its branch is a persistent product node. The components meet at the rank-one point.

The fixed-state high-rank witness therefore does not control all nearby critical eigenstates. This does not contradict the rational-minor criterion, which excludes persistent rank-two nodes only among simple-zero matrices having the same fixed state \(\psi\).

The coefficient matrices in (2) are not Pauli involutions and do not lie in the full quartic Clifford space. Equation (6) is a counterexample to an overstrong general inference, not a refutation of SYK finiteness.

## Spin directions are an exact radical in the actual quartic problem

There is an additional restriction on a proposed positive-compression criterion in the actual model.

Fix a quartic-flat state \(\psi\) and a simple-zero quartic Hamiltonian \(H\psi=0\). Let

\[
R=(H|_{\psi^\perp})^{-1},\qquad
Ta=\left(\sum_Aa_AQ_A\right)\psi,
\qquad W=\operatorname{im}_{\mathbb R}T.
\]

Let \(\mathcal R_H\) be the radical of the full eigenvalue Hessian, and put

\[
E_H=RT(\mathcal R_H).
\]

Then \(E_H\subset W^{\perp_{\mathbb R}}\), by the Hessian formula.

Take a skew-Hermitian quadratic Spin generator \(X\). The coefficient tangent
\([X,H]\) is quartic and lies in the Hessian radical. Its inverse tangent is

\[
R[X,H]\psi=-P_{\psi^\perp}X\psi.
\]

Thus the projected Spin tangent space

\[
E_{\rm spin}
=
\{P_{\psi^\perp}X\psi:X\text{ a quadratic Spin generator}\}
\]

is contained in \(E_H\).

Now let \(K\in\mathcal A_\psi\), so \(K\psi=0\). Spin closure gives

\[
[X,K]\in\mathcal V_4,
\qquad
[X,K]\psi=-KX\psi\in W.
\]

Since \(K\) kills the component parallel to \(\psi\), for every \(v\in E_H\),

\[
\boxed{\qquad
\operatorname{Re}
\langle v,KP_{\psi^\perp}X\psi\rangle=0.
\qquad}
\tag{7}
\]

Therefore \(E_{\rm spin}\) is in the **real radical** of the compression of every annihilating quartic \(K\) to \(E_H\). This is stronger than a trace cancellation or a single isotropic vector. The compressed forms descend canonically to

\[
E_H/E_{\rm spin}.
\tag{8}
\]

In particular, no \(K\in\mathcal A_\psi\) can be strictly definite on all of \(E_H\) when the projected Spin tangent is nonzero. It is nonzero for a nonzero spinor in the nontrivial irreducible chiral representation: otherwise its line would be invariant under the entire Spin Lie algebra.

## The appropriate extra hypothesis

A positive-annihilator-compression criterion must therefore operate on the intrinsic quotient (8), with the Spin orbit removed from the local coefficient chart. It also needs enough quotient directions and control of the full local parameterization; nonvanishing of one rational Hessian minor is not that hypothesis.

The corrected rank-zero/rank-one quotient criterion is developed in [balanced critical averaging](balanced-critical-average.md). Its role is to identify additional signed curvature information that really yields an integrable local average, while (2)–(6) show why an unspecified high-rank witness cannot replace it.

No universal quotient-definiteness statement for arbitrary quartic-flat critical states is established here. Nearby critical states, lower-rank degenerations, and multiple-zero boundaries remain part of the full density problem.
