# Quartic insertion profile

Date: 2026-11-15. Status: a new mesoscopic profile and covariance lower bound, with derivations below; pending independent review. The result does not establish microscopic constancy of the mode or the Sine₂ limit.

## Result

Let \(N=8k+2\ge18\), \(M=\binom N4\), \(D=2^{N/2-1}\), \(H=M^{-1/2}\sum_AJ_AQ_A\), and \(\tau=D^{-1}\operatorname{Tr}_{+}\). Write

\[
B_4=\mathcal P_4(H^2),\qquad
Y=\tau B_4^2,\qquad
\ell=6\binom{N-4}{2},\qquad
y_N=\mathbb EY=\frac{2\ell}{M}\sim\frac{144}{N^2}.
\]

The weighted spectral measure \(\tau[B_4\mathbf1_{dE}(H)]\), after division by \(y_N\), has the mesoscopically averaged profile

\[
\boxed{\qquad
\frac12\rho_G''(E)\,dE
=\frac12(E^2-1)\rho_G(E)\,dE,
\qquad \rho_G(E)=\frac{e^{-E^2/2}}{\sqrt{2\pi}}.
\qquad}
\tag{1}
\]

Both its mean and its fluctuations are controlled at polynomial resolution. In particular, for any fixed \(0<\delta<1/5\), \(r_N=N^{-\delta}\), and any fixed nonzero nonnegative \(\varphi\in C_c^\infty((-1,1))\),

\[
\frac{\tau[B_4\varphi(H/r_N)]}{y_Nr_N}
\longrightarrow
-\frac{\rho_G(0)}2\int\varphi
\quad\text{in }L^2.
\tag{2}
\]

The same limit holds with \(B_4\) replaced by the radius-orthogonal insertion

\[
W=B_4-\frac{F}{R^2}H,\qquad F=\tau H^3,\qquad R^2=\tau H^2.
\]

Combining this with [quartic norm concentration](quartic-norm-concentration.md) proves a central, shrinking-window covariance lower bound. Define normalized nonnegative weights

\[
p_i=\frac{\varphi(\lambda_i/r_N)}{D\,\tau\varphi(H/r_N)}.
\]

Their denominator is positive with probability tending to one, their sum is one, and they are supported in \(|\lambda_i|<r_N\). Then

\[
\boxed{\qquad
p^\top(K-K^{\mathrm{rad}})p
\ge\frac{y_N}{4M}\bigl(1+o_{\mathbb P}(1)\bigr)
=\frac{864+o_{\mathbb P}(1)}{N^6}.
\qquad}
\tag{3}
\]

The inequality means that its right side is a lower bound with a random relative error tending to zero; equivalently, for every fixed \(\varepsilon>0\), the probability that the left side is at least \((864-\varepsilon)N^{-6}\) tends to one. This proves that a nonradial coherent covariance is visible in a central mesoscopic window. It does not say that its diagonal profile is flat on individual neighboring levels.

## Double Gaussian integration

Let \(G(z)=(H-z)^{-1}\), \(m_N(z)=\mathbb E\tau G(z)\), and let \(m_G\) denote the Stieltjes transform of \(\rho_G\). Use

\[
\alpha=\frac{4\binom{N-4}{3}+4(N-4)}M=\frac{16}{N}+O(N^{-2}).
\]

The quartic component of \(H^2\) is exactly

\[
B_4=\frac1M\sum_{\substack{A,B\text{ quartic}\\|A\cap B|=2}}
J_AJ_BQ_AQ_B,
\tag{4}
\]

where the pairs are ordered. There are \(M\ell\) such pairs. Their two monomials commute, and their product is a sign times another quartic monomial.

For every pair in (4), \(A\ne B\), so Gaussian integration by parts twice gives

\[
\begin{aligned}
\mathbb E\tau(B_4G)
=\frac1{M^2}\sum_{|A\cap B|=2}\mathbb E\tau\bigl[
Q_AQ_B(GQ_AGQ_BG+GQ_BGQ_AG)\bigr].
\end{aligned}
\tag{5}
\]

For a Clifford involution \(Q_C\), put \(G_C=Q_CGQ_C\); write \(G_{AB}=Q_AQ_BGQ_BQ_A\). Commutativity of \(Q_A,Q_B\) turns the two traces in (5) into

\[
\tau(G_{AB}G_BG),\qquad \tau(G_{AB}G_AG).
\tag{6}
\]

Replacing both conjugated resolvents by \(G\) would give \(2\tau G^3\). The leading coefficient in (5) is consequently \(2M\ell/M^2=y_N\).

### Error from one replacement

For any quartic \(C\), let

\[
\Delta_C=H-Q_CHQ_C
=\frac2{\sqrt M}\sum_{B:\,Q_BQ_C=-Q_CQ_B}J_BQ_B.
\]

The resolvent identity gives \(G_C-G=G_C\Delta_CG\). When one of the three resolvents in (6) is replaced, its error is a trace with four resolvents and one \(\Delta_C\) insertion. Gaussian integration by parts removes the coupling from that insertion. There are \(\alpha M\) allowed labels, each derivative contributes \(M^{-1/2}\), and it can hit four resolvents. The derivative of a conjugated resolvent has the same form, with a conjugated unitary monomial between its two resolvents. Therefore, with \(\eta=\operatorname{Im}z>0\), each replacement contributes at most

\[
2\alpha\cdot4\eta^{-5}=8\alpha\eta^{-5}
\tag{7}
\]

in absolute expectation. This uses only normalized trace bounded by the product of operator norms; no eigenvector assumption is involved.

There are two replacements in each of the two terms in (6). Hence

\[
\boxed{\quad
\left|\mathbb E\tau[B_4G(z)]-\frac{y_N}{2}m_N''(z)\right|
\le16y_N\alpha\eta^{-5}.
\quad}
\tag{8}
\]

This estimate holds for every \(\eta>0\), without a local-law hypothesis.

## Gaussian mean profile

The supplied mean local law gives \(|m_N-m_G|\le C\alpha\eta^{-2}\) when \(\alpha\le c\eta^2\), uniformly on bounded energy sets; it also holds at nearby points needed for Cauchy estimates. Thus

\[
|m_N''-m_G''|\le C\alpha\eta^{-4}
\]

whenever \(\eta\ge C_0\sqrt\alpha\). At smaller \(\eta\), use the elementary bounds \(|m_N''|\le2\eta^{-3}\) and \(|m_G''|\le2\eta^{-3}\). Since \(\eta^2\le C_0^2\alpha\), this crude bound is at most \(C\alpha\eta^{-5}\). Combining the two regimes with (8), for \(0<\eta\le1\),

\[
\boxed{\quad
\left|\mathbb E\tau[B_4G(E+i\eta)]
-\frac{y_N}{2}m_G''(E+i\eta)\right|
\le C_Ly_N\alpha\eta^{-5},\qquad |E|\le L.
\quad}
\tag{9}
\]

The bound is useful relative to \(y_N\) when \(\alpha\eta^{-5}=o(1)\), in particular at \(\eta=N^{-\delta}\), \(\delta<1/5\). Its validity below that range is a bound only and does not supply a small error.

Because

\[
m_G''(z)=\int\frac{\rho_G''(x)}{x-z}\,dx,
\]

(9) identifies the Hermite-two profile (1). At the center, \(\pi^{-1}\operatorname{Im}m_G''(i\eta)\to\rho_G''(0)=-\rho_G(0)\), so the mean central Poisson insertion is negative with size \(y_N\).

## Insertion concentration

For completeness, the coefficient-matching structure from [quartic norm concentration](quartic-norm-concentration.md) is briefly recalled. Define real symmetric \(M\times M\) matrices

\[
(\mathsf T_A)_{BC}=\tau(Q_AQ_BQ_C).
\]

A nonzero entry requires \(C=A\triangle B\) with \(|A\cap B|=2\); it is a sign. All three monomials then commute, so the tensor is fully symmetric in its three labels. Each \(\mathsf T_A\) is a signed partial matching, and

\[
b_A=\tau(Q_AH^2)=M^{-1}J^\top\mathsf T_AJ,
\qquad \sum_A\mathsf T_A^2=\ell I_M.
\tag{10}
\]

Put \(\mathsf T(J)=\sum_AJ_A\mathsf T_A\). The matrix Gaussian-series bound in [Tropp, Theorem 4.1 and §4.4, arXiv:1004.4389v7](https://arxiv.org/html/1004.4389v7#S4) applies in the polynomial dimension \(M\), with variance parameter \(\ell\). It gives

\[
\mathbb E\|\mathsf T(J)\|^2
\le2\ell\log(2eM).
\tag{11}
\]

Indeed, its two-sided tail is bounded by \(2M\exp[-t^2/(2\ell)]\); integrating this tail above \(t^2=2\ell\log(2M)\) proves (11).

For \(Z_f=\tau[B_4f(H)]\), first take real \(f\) with bounded derivative. Let

\[
c_A=\tau[Q_Af(H)],\qquad
d_A=\tau[Q_A\,Df_H(B_4)],
\]

where \(Df_H\) is the Fréchet derivative of matrix functional calculus. Differentiation and the tensor symmetry in (10) give the exact coefficient-space gradient

\[
\nabla_J Z_f=\frac2M\mathsf T(J)c+\frac1{\sqrt M}d.
\tag{12}
\]

Quartic Bessel inequalities imply

\[
\|c\|^2\le\tau f(H)^2\le\|f\|_\infty^2,
\qquad
\|d\|^2\le\tau|Df_H(B_4)|^2
\le\|f'\|_\infty^2Y.
\tag{13}
\]

The last inequality follows in the eigenbasis of \(H\): the derivative multiplies \((B_4)_{ij}\) by the divided difference \((f(\lambda_i)-f(\lambda_j))/(\lambda_i-\lambda_j)\), bounded by \(\|f'\|_\infty\). The trace duality used in (12) is valid because this divided-difference matrix is symmetric.

No independence between \(c\) and \(\mathsf T(J)\) is assumed. The deterministic bound in (13), (11), and Gaussian Poincaré give

\[
\boxed{\quad
\operatorname{Var}Z_f
\le\frac{y_N}{M}
\left[8\log(2eM)\|f\|_\infty^2+2\|f'\|_\infty^2\right].
\quad}
\tag{14}
\]

For the complex resolvent insertion, the same argument uses
\(\|c\|^2\le\eta^{-2}\) and
\(\|d\|^2\le\eta^{-4}Y\), where \(Df_H(B_4)=-GB_4G\). Applying Poincaré to real and imaginary parts yields

\[
\boxed{\quad
\mathbb E\left|\tau(B_4G)-\mathbb E\tau(B_4G)\right|^2
\le\frac{y_N}{M}
\left[8\log(2eM)\eta^{-2}+2\eta^{-4}\right].
\quad}
\tag{15}
\]

For any deterministic bounded energy sequence and \(\eta=N^{-\delta}\), \(\delta<1/5\), equations (9) and (15) imply

\[
\frac{\tau[B_4G(E+i\eta)]}{y_N}
-\frac12m_G''(E+i\eta)\longrightarrow0
\quad\text{in }L^2.
\tag{16}
\]

The estimates are uniform in the spectral parameter over the stated range; this is not a claim about the random supremum over a continuum of parameters.

## Compact central window

Choose fixed nonnegative \(\varphi\in C_c^\infty((-1,1))\), \(\varphi\not\equiv0\), and let \(f_r(x)=\varphi(x/r)\), \(0<r\le1\).

Use a compactly supported almost-analytic extension \(\widetilde\varphi\) of order at least six, and scale it by \(\widetilde f_r(z)=\widetilde\varphi(z/r)\). The Helffer–Sjöstrand representation, applied linearly to the two Stieltjes transforms in (9), gives

\[
\mathbb E\tau[B_4f_r(H)]
=\frac{y_N}{2}\int f_r(x)\rho_G''(x)\,dx
+O_\varphi(y_N\alpha r^{-4}).
\tag{17}
\]

The scaling of the error is explicit: the area measure contributes \(r^2\), \(\partial_{\bar z}\widetilde f_r\) contributes \(r^{-1}\), and the resolvent error \(\eta^{-5}\) contributes \(r^{-5}\). The remaining integral
\(\int|\partial_{\bar z}\widetilde\varphi(z)|\,|\operatorname{Im}z|^{-5}\,d^2z\)
is finite by the extension order. Schwarz reflection handles the lower half-plane.

Also,

\[
\int f_r(x)\rho_G''(x)\,dx
=-\rho_G(0)r\int\varphi+O_\varphi(r^3).
\tag{18}
\]

The concentration estimate (14) becomes

\[
\operatorname{Var}\tau[B_4f_r(H)]
\le C_\varphi\frac{y_N}{M}
\left[\log(2eM)+r^{-2}\right].
\tag{19}
\]

For \(r=r_N=N^{-\delta}\), \(0<\delta<1/5\), the relative bias in (17), measured against \(y_Nr_N\), is \(O(\alpha r_N^{-5})=o(1)\), and the variance in (19) divided by \((y_Nr_N)^2\) is

\[
O\!\left(\frac{\log M}{N^2r_N^2}+\frac1{N^2r_N^4}\right)=o(1).
\]

This proves (2). The known mesoscopic counting law likewise gives

\[
S_N:=\tau f_{r_N}(H)
=\rho_G(0)r_N\int\varphi\,(1+o_{\mathbb P}(1)).
\tag{20}
\]

For example, choose a smoothing scale strictly between \(N^{-1/2}\) and \(r_N\), apply the counting corollary, and approximate \(\varphi\) by finitely many step functions. Its compact support, smoothness, and nonnegativity keep the approximation uniform after division by \(r_N\).

## Radius-orthogonal profile

The cubic fluctuation formula in [coherent mode](coherent-mode.md) gives

\[
\mathbb EF^2=\frac{3y_N}{M}=O(N^{-6}).
\]

The Gaussian radial decomposition, with \(\mathbb ER^2=1\), gives exactly

\[
\mathbb E\frac{F^2}{R^4}
=\frac{\mathbb EF^2}{(1+2/M)(1+4/M)}=O(N^{-6}).
\tag{21}
\]

Since \(f_r\) is supported on \((-r,r)\),

\[
|\tau[Hf_r(H)]|\le r\|\varphi\|_\infty.
\]

Thus the \(L^2\)-norm of the removed radial contribution to \(\tau[Wf_r(H)]\) is \(O_\varphi(N^{-3}r)\), negligible against \(y_Nr\). Equations (2) and (20) imply

\[
\boxed{\quad
\frac{\tau[Wf_{r_N}(H)]}{S_N}
=-\frac{y_N}{2}\bigl(1+o_{\mathbb P}(1)\bigr).
\quad}
\tag{22}
\]

This is a quenched averaged statement on a shrinking central window. It is weaker than a statement about every eigenvector in that window.

## Central covariance consequence

Let \(w_i=\langle u_i,Wu_i\rangle\) and \(X=\tau W^2\). The exact positive covariance projection from coherent-mode.md is

\[
K-K^{\mathrm{rad}}\succeq\frac{ww^\top}{MX}
\]

on \(X>0\). By [quartic norm concentration](quartic-norm-concentration.md), \(X/y_N\to1\) in probability. The normalized weights in (3) satisfy

\[
p\cdot w=\frac{\tau[Wf_{r_N}(H)]}{S_N}.
\]

Substitution of (22) into the projection proves

\[
p^\top(K-K^{\mathrm{rad}})p
\ge\frac{(p\cdot w)^2}{MX}
=\frac{y_N}{4M}\bigl(1+o_{\mathbb P}(1)\bigr),
\]

which is (3). The constant follows from \(y_N\sim144N^{-2}\) and \(M\sim N^4/24\).

The diagonal projection and weighted Cauchy–Schwarz also imply

\[
\sum_i p_i(K_{ii}-K^{\mathrm{rad}}_{ii})
\ge\frac{\sum_i p_iw_i^2}{MX}
\ge\frac{(p\cdot w)^2}{MX}
=\frac{864+o_{\mathbb P}(1)}{N^6}.
\tag{23}
\]

Thus the weighted mean diagonal mobility \(DK_{ii}\) in this shrinking central window eventually has a contribution at least of order \(D/N^6\). Its absence in the small \(N=10,18\) probe does not constrain this asymptotic statement. Equation (23) is still an average over a mesoscopic window, not a bound for every central eigenvalue.

There is also a restricted Rayleigh consequence. Since

\[
\|p\|^2\le\frac{\|\varphi\|_\infty}{DS_N}=O_{\mathbb P}((Dr_N)^{-1}),
\]

the principal block of \(K-K^{\mathrm{rad}}\) on \(|\lambda_i|<r_N\) has an eigenvalue bounded below by a positive constant times \(Dr_N/N^6\), with probability tending to one. Its dimension is exponential. This excludes a uniform operator-norm match to independent noises of variance order \(D^{-1}\) on that entire mesoscopic block, even after the radius is removed.

It does not exclude unitary local gap statistics. A nearly common displacement of a microscopic window can cancel from gaps and from the combined signed loop hierarchy. Determining whether the mode in (22) becomes such a displacement on the mean-spacing scale is the remaining local-shape problem.

## Scope

The proved profile is averaged over a polynomial-width central window containing exponentially many eigenvalues. It locates the previously global covariance mode at the spectral center, but does not control the variation of \(w_i\) between neighboring eigenvectors. In particular it does not yet prove that separate absolute contact defects fail at microscopic arguments, or that their signed contribution cancels by a translation Ward identity.

No finite-N numerical calculation was used in these arguments.

## Source

* [Supplied Benigni–Cipolloni source](../input/arxiv-2608.03771v3/source/main.tex), the mean local law and its counting corollary: Gaussian spectral profile at polynomial resolution.
* [Tropp, *User-friendly tail bounds for sums of random matrices*, arXiv:1004.4389v7](https://arxiv.org/abs/1004.4389v7), Theorem 4.1 and §4.4: the matrix Gaussian-series bound used in (11). Primary text accessed on 2026-11-15.
* [Quartic norm concentration](quartic-norm-concentration.md): signed matching identity, concentration of \(Y\) and \(X\).
* [Coherent mode](coherent-mode.md): exact covariance projection and cubic trace moment.
