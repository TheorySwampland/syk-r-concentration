# A nonradial covariance mode

Date: 2026-11-15. Status: exact algebra and moment bounds derived in this exploration, pending independent review. The result identifies a further global covariance direction after removing the radius. It does not locate that direction at the spectral center or prove a local translation-noise decomposition.

Subsequent work proves [relative norm concentration](quartic-norm-concentration.md) and locates this contribution in a [shrinking central mesoscopic window](quartic-insertion.md). The microscopic neighboring-level profile remains open.

## Projection

Use \(N=8k+2\ge18\), \(M=\binom N4\), \(D=2^{N/2-1}\), \(\tau=D^{-1}\operatorname{Tr}_{+}\), and the notation of [microscopic route](microscopic-route.md). Write

\[
H^2=R^2I+B_4+B_8,\qquad R^2=\tau H^2,\qquad F=\tau H^3.
\]

Let

\[
W=B_4-\frac{F}{R^2}H,\qquad X=\tau W^2
=\tau B_4^2-\frac{F^2}{R^2}.
\tag{1}
\]

These quantities are defined almost surely because \(R>0\). The equality follows from \(\tau B_4H=\tau H^3=F\). Thus \(W\) is the quartic part of \(H^2\) with its component along \(H\) removed. In particular \(\tau W=0\) and \(\tau WH=0\).

For eigenvectors \(u_i\), set \(w_i=\langle u_i,Wu_i\rangle\). The noise vectors whose Gram matrix is \(K\) are

\[
g_i=M^{-1/2}(\langle u_i,Q_Au_i\rangle)_A.
\]

Project their coefficient-space directions first onto \(J/|J|\), then onto the normalized coefficient vector of \(W\). These directions are orthogonal. The first gives \(K^{\mathrm{rad}}_{ij}=\lambda_i\lambda_j/(MR^2)\); the second gives the exact positive-matrix bound

\[
\boxed{\quad K-K^{\mathrm{rad}}\succeq
\frac{ww^\top}{MX}\quad}
\tag{2}
\]

whenever \(X>0\). Also \(w\perp\mathbf1\) and \(w\perp\lambda\). If \(X=0\), omit the second projection.

## Observable identity

Clifford projection gives a direct way to see this direction:

\[
K\lambda^2=\frac DM\operatorname{diag}B_4.
\tag{3}
\]

Here \(\lambda^2\) denotes componentwise square. Indeed
\(\sum_j\langle u_j,Q_Au_j\rangle\lambda_j^2
=D\tau(Q_AH^2)\).

Put

\[
f_i=\lambda_i^2-R^2-\frac{F}{R^2}\lambda_i,\qquad
V=\tau H^4-R^4-\frac{F^2}{R^2}.
\]

Then \(f\perp\mathbf1,\lambda\), \(\|f\|^2=DV\), and

\[
Kf=\frac DMw,\qquad f\cdot w=DX.
\]

The subspace orthogonal to \(\mathbf1,\lambda\) is invariant under \(K\), because \(K\mathbf1=0\) and \(K\lambda=(D/M)\lambda\). Whenever \(X>0\), necessarily \(V>0\), and the Rayleigh quotient proves

\[
\boxed{\quad
\lambda_{\max}\!\left(K|_{\{\mathbf1,\lambda\}^{\perp}}\right)
\ge\frac{DX}{MV}.
\quad}
\tag{4}
\]

This is a covariance direction detected by the centered quadratic spectral statistic. Its local shape has not been identified.

## Cubic trace fluctuation

The cubic trace \(F\) lies entirely in the third Gaussian chaos. In its coupling polynomial, any term with two repeated labels has trace \(\tau Q_A^2Q_B=\tau Q_B=0\); the same holds for three repeated labels. Consequently no first-chaos contraction survives, and \(\mathbb EF=0\).

Differentiation gives

\[
\partial_{J_A}F=\frac3{\sqrt M}\tau(Q_AH^2),\qquad
\|\nabla_JF\|^2=\frac9M\tau B_4^2.
\]

For third Gaussian chaos, \(\mathbb E\|\nabla F\|^2=3\mathbb EF^2\). Combining this with the already derived
\(\mathbb E\tau B_4^2=12\binom{N-4}{2}/M\) yields

\[
\boxed{\quad
\mathbb EF^2=\frac{36\binom{N-4}{2}}{M^2}
=\frac{10368}{N^6}+O(N^{-7}).
\quad}
\tag{5}
\]

The radial decomposition also gives an exact expectation for \(X\). If \(H=R\widehat H\), the radius and fixed-radius matrix are independent and \(F=R^3\tau\widehat H^3\). Since
\(\mathbb ER^4/\mathbb ER^6=(1+4/M)^{-1}\),

\[
\mathbb E\frac{F^2}{R^2}
=\frac{\mathbb EF^2}{1+4/M}
=\frac{36\binom{N-4}{2}}{M(M+4)}.
\]

Therefore

\[
\boxed{\quad
\mathbb EX
=\frac{12\binom{N-4}{2}}M\,\frac{M+1}{M+4}
=\frac{144}{N^2}+O(N^{-3}).
\quad}
\tag{6}
\]

## A probabilistic lower bound

The scale in (6) does not come solely from a vanishingly rare event. Let \(Y=\tau B_4^2\). Each Clifford coefficient of \(B_4\) is a centered real Gaussian quadratic form. For \(q=g^\top Ag-\operatorname{Tr}A\), Wick contraction gives
\(\mathbb Eq^2=2\operatorname{Tr}A^2\) and
\(\mathbb Eq^4=12(\operatorname{Tr}A^2)^2+48\operatorname{Tr}A^4\le15(\mathbb Eq^2)^2\).
Cauchy–Schwarz for pairs of coefficients therefore gives \(\mathbb EY^2\le15(\mathbb EY)^2\), and in particular the looser bound used below,

\[
\mathbb EY^2\le81(\mathbb EY)^2.
\]

Since \(0\le X\le Y\) and \(\mathbb EX\ge(\mathbb EY)/2\), Paley–Zygmund gives

\[
\mathbb P\{X\ge\tfrac12\mathbb EX\}\ge\frac1{1296}.
\]

Also \(0\le V\le\tau H^4\) and \(\mathbb E\tau H^4=2+\kappa_4\le3\). Markov's inequality shows that \(V\le7776\) except on an event of probability at most \(1/2592\). Hence, with probability at least \(1/2592\), (4) yields

\[
\lambda_{\max}\!\left(K|_{\{\mathbf1,\lambda\}^{\perp}}\right)
\ge\frac{D\binom{N-4}{2}}{2592M^2}
=\left(\frac19+o(1)\right)\frac{D}{N^6}.
\tag{7}
\]

The constants are intentionally crude. This proves an additional large global eigenvalue of the covariance after the radial direction is removed, with a probability bounded below independently of \(N\).

## Microscopic implication still missing

Neither (2) nor (7) proves that \(w_i\) is approximately constant on central neighboring levels. A small central value, strong sign variation, or concentration at other energies remains possible. The identity \(f\cdot w=DX\) only fixes a global weighted correlation.

A plausible next estimate is a mesoscopic, then microscopic, description of \(\operatorname{diag}B_4\) against the centered quadratic spectral profile. If it produces an almost common translation on a central window, the combined signed loop hierarchy may cancel its contribution through a translation Ward identity, as described in [the covariance probe](covariance-probe.md). Separate absolute defect estimates could then be unnecessarily strong. Establishing that local shape or cancellation is an open step; the finite-size probe is not its proof.
