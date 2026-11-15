# Quartic norm concentration

Date: 2026-11-15. Status: direct Gaussian and Clifford calculations, pending independent review. This strengthens the global mode in [coherent mode](coherent-mode.md) and supplies a normalization input for [quartic insertion](quartic-insertion.md). It does not establish microscopic spectral statistics.

## Coefficient matching

Use \(N=8k+2\ge18\), \(M=\binom N4\), \(H=M^{-1/2}\sum_AJ_AQ_A\), and \(\tau=D^{-1}\operatorname{Tr}_{+}\). Write

\[
B_4=\mathcal P_4(H^2)=\sum_A b_AQ_A,\qquad
Y=\tau B_4^2=\sum_A b_A^2,\qquad
\ell=6\binom{N-4}{2},\qquad y_N=\frac{2\ell}{M}.
\]

For each quartic label \(A\), define a real symmetric \(M\times M\) matrix, indexed by quartic labels \(B,C\),

\[
(\mathsf T_A)_{BC}=\tau(Q_AQ_BQ_C).
\]

Since three quartic supports have total size at most twelve, no nonempty parity-volume trace occurs at these \(N\). A nonzero entry requires \(C=A\triangle B\) and \(|A\cap B|=2\). It is then a sign, and all three monomials commute. The tensor is fully symmetric in \(A,B,C\).

Thus \(\mathsf T_A\) is a signed matching on the \(\ell\) labels \(B\) that intersect \(A\) in two indices. It has zero diagonal, and

\[
b_A=M^{-1}J^\top\mathsf T_AJ,\qquad
\mathsf T_A^2=\mathsf P_A,
\]

where \(\mathsf P_A\) is the diagonal projection onto those labels. In particular,

\[
\operatorname{Tr}\mathsf T_A^2=\ell,\qquad
\operatorname{Tr}(\mathsf T_A\mathsf T_B)=\ell\,\delta_{AB},
\qquad
\sum_A\mathsf T_A^2=\ell I_M.
\tag{1}
\]

The off-diagonal trace in (1) vanishes because two distinct matching shifts cannot return a label to itself. Each label belongs to exactly \(\ell\) matching supports. Consequently

\[
\sum_{A,B}\operatorname{Tr}(\mathsf T_A^2\mathsf T_B^2)=M\ell^2,
\qquad
\sum_{A,B}\bigl(\operatorname{Tr}\mathsf T_A\mathsf T_B\bigr)^2=M\ell^2.
\tag{2}
\]

## Relative variance

For centered real Gaussian quadratic forms \(Q_S=J^\top SJ-\operatorname{Tr}S\) and \(Q_T\), Wick contraction gives

\[
\operatorname{Cov}(Q_S^2,Q_T^2)
=8(\operatorname{Tr}ST)^2
+32\operatorname{Tr}(S^2T^2)
+16\operatorname{Tr}(STST).
\tag{3}
\]

For clarity, the last two terms are the joint fourth cumulant: in the six cyclic words beginning with \(S\), four have trace \(\operatorname{Tr}S^2T^2\) and two have trace \(\operatorname{Tr}STST\), each with cumulant coefficient eight. The first term is twice the square of \(\operatorname{Cov}(Q_S,Q_T)=2\operatorname{Tr}ST\).

For real symmetric \(S,T\), Hilbert–Schmidt Cauchy–Schwarz gives
\(|\operatorname{Tr}(STST)|\le\operatorname{Tr}(S^2T^2)\).
Using (1)–(3),

\[
\mathbb EY=\frac{2\ell}{M}=y_N,\qquad
\operatorname{Var}Y
\le\frac{56\ell^2}{M^3}
=\frac{14}{M}y_N^2.
\tag{4}
\]

Therefore

\[
\boxed{\quad
\left\|\frac{Y}{y_N}-1\right\|_{L^2}\le\sqrt{\frac{14}{M}},
\qquad y_N=\frac{12\binom{N-4}{2}}M\sim\frac{144}{N^2}.
\quad}
\tag{5}
\]

This proves relative concentration, stronger than the earlier constant-probability lower bound.

## Radius removal and Rayleigh quotient

Let \(R^2=\tau H^2\), \(F=\tau H^3\), and use

\[
W=B_4-\frac{F}{R^2}H,\qquad
X=\tau W^2=Y-\frac{F^2}{R^2}
\]

from coherent-mode.md. Its exact expectation is

\[
\mathbb EX=y_N\frac{M+1}{M+4}.
\]

Since \(Y-X\ge0\), equation (5) and
\(\mathbb E(Y-X)/y_N=3/(M+4)\)
show that \(X/y_N\to1\) in \(L^1\) and in probability.

For the denominator
\[
V=\tau H^4-R^4-\frac{F^2}{R^2},
\]
Gaussian Poincaré and quartic Parseval give

\[
\operatorname{Var}(\tau H^4)
\le\frac{16}{M}\mathbb E\tau H^6
\le\frac{240}{M}.
\tag{6}
\]

The last bound follows by summing the fifteen sixth-moment Wick pairings, each with normalized trace of absolute value at most one. Since \(\mathbb E\tau H^4=2+\kappa_4\to3\), \(R^4\to1\) in \(L^2\), and \(\mathbb E(F^2/R^2)=3y_N/(M+4)\to0\), one has \(V\to2\) in probability.

For
\[
f_i=\lambda_i^2-R^2-\frac{F}{R^2}\lambda_i,
\]
the exact identity in coherent-mode.md is
\[
\frac{f^\top Kf}{\|f\|^2}=\frac{DX}{MV},\qquad
f\perp\mathbf1,\lambda.
\]
Consequently,

\[
\boxed{\quad
\frac{N^6}{D}\frac{f^\top Kf}{\|f\|^2}
\longrightarrow1728
\quad\text{in probability}.
\quad}
\tag{7}
\]

The exceptional event where the denominator vanishes has probability tending to zero. Thus the nonradial covariance has a global Rayleigh quotient of this scale with probability tending to one. This does not identify its profile on a microscopic central window.

## Gaussian cubic amplitude

There is also a quantitative limit law for the amplitude generating the mode. The polynomial \(F\) belongs to third Gaussian chaos, and

\[
\sigma_N^2=\mathbb EF^2=\frac{3y_N}{M},
\qquad
\|\nabla F\|^2=\frac{9Y}{M}.
\]

With \(Z_N=F/\sigma_N\), Gaussian integration by parts gives the exact scalar Stein identity

\[
\mathbb E[Z_N\varphi(Z_N)]
=\mathbb E\!\left[\frac{Y}{y_N}\varphi'(Z_N)\right].
\tag{8}
\]

For example, (8) follows from the Gaussian generator
\(\Delta-J\cdot\nabla\), which sends the harmonic homogeneous cubic \(F\) to \(-3F\).

The scalar polynomial \(F\) is nonconstant because its variance is positive. A nonzero partial derivative vanishes only on an algebraic null set; one-dimensional change of variables, or coarea, therefore gives absolute continuity of its law. The Gaussian Stein bound in [Nourdin–Peccati, Theorem 3.1, arXiv:0712.2940v5](https://arxiv.org/pdf/0712.2940) applies to (8), and (5) yields

\[
\boxed{\quad
d_{\mathrm{TV}}\bigl(\mathcal L(Z_N),\mathcal N(0,1)\bigr)
\le2\sqrt{\frac{14}{M}}=O(N^{-2}).
\quad}
\tag{9}
\]

This is a law for a cubic global spectral statistic, not a local eigenvalue theorem or an independence statement between that statistic and the microscopic spectrum. The coefficient-space Ward argument in [translation Ward](translation-ward.md) does not require this Gaussian limit; it uses the exact integration-by-parts structure.
