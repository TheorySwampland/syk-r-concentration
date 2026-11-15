# Removing the coherent cutoff

Date: 2026-11-15. Status: a new lower-tail and microscopic-loop estimate, pending independent review. This closes the fixed-fraction \(X\)-cutoff issue for the bounded projected covariance contractions. It does not prove a microscopic count bound or the residual unitary contact identity.

## Result

Use \(M=\binom N4\), \(D=2^{N/2-1}\), and

\[
X=\tau\left(B_4-\frac{\tau H^3}{R^2}H\right)^2,\qquad
R^2=\tau H^2,\qquad
y_N=\frac{12\binom{N-4}{2}}M.
\]

There are absolute positive constants \(c,C\) such that, for all sufficiently large target \(N\),

\[
\boxed{\qquad
\mathbb P\{X<y_N/16\}\le C e^{-cMy_N}+C e^{-cM}
\le C e^{-cN^2}.
\qquad}
\tag{1}
\]

The exponential \(N^2\) rate is stronger than the polynomial relative-variance estimate. It dominates every fixed power of the Hilbert-space dimension \(D\).

Let \(\chi_N=\chi(X/x_N)\), with \(x_N=y_N/16\), where \(\chi\) vanishes below \(1/2\) and equals one above \(1\). If \(\mathcal C^W_{N,p}\) denotes the full coherent covariance contribution to a fixed-order microscopic loop equation and \(\mathcal C^{W,\chi}_{N,p}\) its cut version, then, uniformly on compact nonreal source sets,

\[
\boxed{\qquad
\frac{|\mathcal C^W_{N,p}-\mathcal C^{W,\chi}_{N,p}|}
{1+\mathbb E\mathcal R_N^{p+1}}
\le\frac{C_{p,K}}{a_N}D^{p+1}e^{-cN^2}
=\frac1{a_N}e^{-cN^2+O_{p,K}(N)}.
\qquad}
\tag{2}
\]

Thus the cutoff is removable in the limiting covariance hierarchy when \(a_N\) is bounded below. No uniform inverse moments of \(X/y_N\) are needed for this conclusion.

## Angular Lipschitz bound

Write \(\mathsf T(J)=\sum_AJ_A\mathsf T_A\). The deterministic [quartic contraction bound](quartic-contraction.md) states

\[
\|\mathsf T(J)\|_{\rm op}\le C_*\|J\|_2,\qquad C_*=6\sqrt2.
\]

For \(J\ne0\), put

\[
t(J)=\frac{J^\top\mathsf T(J)J}{|J|^2},
\qquad
V(J)=M^{-1/2}[\mathsf T(J)J-t(J)J].
\]

The [coherent inverse-moment note](coherent-inverse-moment.md) gives
\(|V|^2=MX\). Here the derivative is needed at every point of a sphere, not only at critical points.

Take \(|J|=\sqrt M\) and a tangent vector \(u\perp J\). Symmetry of the cubic tensor gives

\[
D(\mathsf T(J)J)[u]=2\mathsf T(J)u,\qquad
Dt(J)[u]=\frac{3\langle\mathsf T(J)J,u\rangle}{|J|^2}.
\]

Consequently
\[
|t(J)|\le C_*\sqrt M,\qquad |Dt(J)[u]|\le3C_*|u|,
\]
and
\[
|DV(J)[u]|
\le M^{-1/2}\bigl(2\|\mathsf T(J)\|+|t(J)|+3C_*|J|\bigr)|u|
\le6C_*|u|.
\]

The scalar function
\[
f(J)=\sqrt{X(J)}=\frac{|V(J)|}{\sqrt M}
\]
is therefore \(6C_*/\sqrt M\)-Lipschitz for geodesic distance on the radius-\(\sqrt M\) sphere. This remains true at \(V=0\), by the Lipschitz property of the norm and integration along geodesics. Equivalently, \(u\mapsto f(\sqrt M u)\) on the unit sphere is \(6C_*\)-Lipschitz.

## Spherical lower tail

Let \(U\) be uniform on the sphere of radius \(\sqrt M\). Under the Gaussian polar coupling \(J=RU\), the radius \(R=\chi_M/\sqrt M\) is independent of \(U\), and
\[
X(J)=R^4X(U).
\]

The already proved \(X(J)/y_N\to1\) in probability and \(R^4\to1\) in probability imply \(X(U)/y_N\to1\). Hence every median \(m_N\) of \(f(U)\) is at least \(3\sqrt{y_N}/4\) for all sufficiently large \(N\).

Spherical Lipschitz concentration around a median now gives
\[
\mathbb P\left\{f(U)<\frac{\sqrt{y_N}}2\right\}
\le \frac12\exp\left[-\frac{My_N}{32(6C_*)^2}\right].
\tag{3}
\]

One primary reference for the geodesic version is [Aubrun–Jenkinson–Szarek, Theorem 2, arXiv:2406.13581v2](https://arxiv.org/html/2406.13581v2): a unit-sphere \(L\)-Lipschitz function has one-sided median deviation at most \(\tfrac12e^{-Mt^2/(2L^2)}\). Apply it to \(-f\), with \(t=\sqrt{y_N}/4\). The exact numerical constant is not important here.

If \(R^2\ge1/2\) and \(X(J)<y_N/16\), then \(X(U)<y_N/4\). The chi-square Chernoff bound
\[
\mathbb P(R^2<1/2)\le
\exp[-(\tfrac12\log2-\tfrac14)M]
\]
and (3) prove (1), since \(My_N=12\binom{N-4}{2}\asymp N^2\).

This use of earlier relative concentration is noncircular: the moment calculation only locates the angular median; the deterministic derivative bound and sphere concentration then give the stronger tail.

## Bounded projected covariance on the omitted event

Let \(P(J)\) be any real symmetric coefficient matrix with \(0\le P\le I\). Its projected eigenbasis covariances \(T^P,K^P\) are as defined in [projected loop](projected-loop.md). Positivity gives
\[
T^P_{ij}\ge0,\qquad \sum_jT^P_{ij}\le1,\qquad
K^P_{ii}\le1,\qquad |K^P_{ij}|\le1.
\tag{4}
\]

For example, diagonalize \(P\) and use its square root to form projected noise matrices. The sum of their squared actions on any vector is bounded by
\(M^{-1}\sum_AQ_A^2=I\), proving the row bound and diagonal bound. Cauchy–Schwarz proves the last inequality.

Take \(b_N=\pi Dd_N\), \(h_i(w)=(b_N\lambda_i-w)^{-1}\), and \(s_N(w)=\sum_i h_i(w)\). On a compact \(K\subset\mathbb C\setminus\mathbb R\), put
\(\eta_K=\inf_{w\in K}|\operatorname{Im}w|>0\).
Then, pathwise,
\[
|h_i(w)|\le\eta_K^{-1},\qquad |s_N(w)|\le D\eta_K^{-1}.
\]

For a loop of fixed order \(p\), (4) bounds the normalized one-point contraction, times its \(p-1\) resolvent traces, by \(C_{p,K}D^{p+1}/a_N\). The contact contraction has two index sums and \(p-2\) other traces; its bound is the same. These estimates are deliberately crude but deterministic.

Apply this to
\[
P=(1-\chi_N)P_W,\qquad P_W=\frac{VV^\top}{MX}
\]
on \(X>0\), assigning zero on its null set. The factor \(1-\chi_N\) is supported on \(X<x_N=y_N/16\), and the uncut and cut contractions differ linearly by this projected contribution. Taking expectations, using (1), and dividing by a denominator at least one proves (2). No estimate on microscopic counting moments or inverse powers of \(X\) is hidden in this step.

## Uncut coherent-drift corollary

Combine (2) with [coherent drift](coherent-drift.md), which estimates the retained part for any fixed-fraction threshold \(x_N\asymp y_N\). For each fixed loop order,
\[
\frac{|\mathcal C^W_{N,p}|}{1+\mathbb E\mathcal R_N^{p+1}}
\le
\frac{C_{p,K}}{a_NN^{3/2}}
\left\|\operatorname{Tr}|(b_NH-w_1)^{-1}|\right\|_{L^{p+1}}
+\frac{C_{p,K}}{a_N}e^{-cN^2+C_{p,K}N}.
\tag{5}
\]

Thus the absolute-resolvent-mass hypothesis from that note controls the full coherent contribution, not only its cut version. The weaker signed or mixed-moment alternatives there remain available.

This theorem bypasses, rather than proves, uniform normalized inverse moments. An uncut adaptive drift written pointwise can still require care near \(X=0\). The bounded covariance contraction has no such amplification, which is why its rare-event contribution is controlled directly.

## Remaining target

The fixed-fraction cutoff is no longer an open requirement for the current \(W\)-covariance loop reduction. What remains is the absolute microscopic resolvent-mass bound, or an adequate signed substitute, and the residual unitary contact estimate after coherent directions are removed. General central-density finiteness and canonical unfolding remain separate unresolved parts of the original proposition.
