# Positivity and the loop bootstrap

Date: 2026-11-15. The entry was reread in full, together with the current stationary-window, projected-loop, residual-contact, coherent-drift, and resolvent-mass results. This note adds an exact positive-measure representation of the annealed coherent insertion, bounds its noncentral contribution, and gives precise counterexamples to two proposed positivity bootstraps. Neither counterexample is the iid quartic SYK ensemble.

The subsequent [coherent-transfer estimate](coherent-transfer.md) uses the actual \(W\) field to prove endpoint \(L^2\) domination, a polynomially shrinking central-mass bound, and nontrivial interval-length spread. Those estimates improve on positivity alone but remain insufficient for the exponential microscopic amplification.

## Annealed coherent insertion as a measure derivative

Use the coherent-drift notation

\[
W=P_4(H^2)-\frac{\tau H^3}{R^2}H,\quad X=\tau W^2,\quad
Z_W=VW-(S_N+V\log X)W,
\]

\[
A_N=\frac{\chi_NZ_W+(V\chi_N)W}{X},\qquad
P_W=\frac{VV^\top}{MX}.
\tag{1}
\]

Here $\chi_N$ is the smooth fixed-fraction cutoff, chosen in $[0,1]$, and $dH[V]=W$. Its coherent contribution to the first normalized loop equation is

\[
\mathcal C^{W,\chi}_{N,1}(w)
=\frac{D}{a_NMb_N}\mathbb E\operatorname{Tr}(A_NR_w),
\quad R_w=(b_NH-w)^{-1}.
\tag{2}
\]

For every smooth scalar function $f$ of sufficiently controlled growth,

\[
\boxed{\quad
\mathbb E\tau[A_Nf(H)]
=-\mathbb E\frac{\chi_N}{DX}\sum_{i,j}|W_{ij}|^2
f^{[1]}(\lambda_i,\lambda_j),
\quad}
\tag{3}
\]

where $W_{ij}=\langle u_i,Wu_j\rangle$ and $f^{[1]}(x,y)=(f(x)-f(y))/(x-y)$, extended by $f'(x)$ on the diagonal.

To prove (3), use the general adaptive projection IBP with $P=\chi_NP_W$. It satisfies $PJ=0$ and its drift matrix is $-A_N/M$. Gaussian integration by parts against the vector with components $\tau[Q_Bf(H)]$ gives

\[
\mathbb E\tau[A_Nf(H)]
=-\mathbb E\frac{\chi_N}{X}\tau\{W\,Df(H)[W]\}.
\]

The Fréchet derivative of a scalar matrix function has entries $Df(H)[W]_{ij}=f^{[1]}(\lambda_i,\lambda_j)W_{ij}$, proving (3). The cutoff makes this argument legitimate without an inverse-$X$ estimate.

Since

\[
f^{[1]}(x,y)=\int_0^1f'((1-t)x+ty)\,dt,
\]

define the positive measure

\[
\nu_N=\mathbb E\left[
\frac{\chi_N}{DX}\sum_{i,j}|W_{ij}|^2
\int_0^1\delta_{(1-t)\lambda_i+t\lambda_j}\,dt
\right].
\tag{4}
\]

It has total mass $\mathbb E\chi_N\le1$, and (3) becomes

\[
\boxed{\qquad\mathbb E\tau[A_Nf(H)]=-\int f'(x)\,\nu_N(dx).\qquad}
\tag{5}
\]

Thus the annealed signed spectral measure of $A_N$ is the distributional derivative of a positive measure. In particular, (5) is nonpositive for increasing real $f$. The measure $\nu_N$ is even: under $J\mapsto-J$, $H$ changes sign while $W,X,\chi_N$ do not.

There are also pathwise sum rules:

\[
\operatorname{Tr}A_N=0,\qquad \tau(A_NH)=-\chi_N.
\tag{6}
\]

The first follows because every term of $A_N$ is quartic. For the second, differentiate $\tau(WH)=0$ along $V$: $\tau((VW)H)=-\tau W^2=-X$. The other terms in (1) are multiples of $W$ and have zero inner product with $H$.

## What interval averaging controls

Using $f(x)=(b_Nx-w)^{-1}$ in (5) gives the exact first-loop representation

\[
\boxed{\quad
\mathcal C^{W,\chi}_{N,1}(w)
=\frac{D^2}{a_NM}\int\frac{\nu_N(dx)}{(b_Nx-w)^2}.
\quad}
\tag{7}
\]

This also follows directly from

\[
\int_0^1\frac{dt}{[b_N((1-t)x+ty)-w]^2}
=\frac1{(b_Nx-w)(b_Ny-w)}.
\]

Let $K$ be a fixed nonreal compact set and $r\ge2\sup_{w\in K}|w|/b_N$. Since $\nu_N$ has mass at most one and $b_N\asymp D$,

\[
\boxed{\quad
\sup_{w\in K}\left|
\frac{D^2}{a_NM}\int_{|x|\ge r}\frac{\nu_N(dx)}{(b_Nx-w)^2}
\right|\le\frac{C_K}{a_NMr^2}.
\quad}
\tag{8}
\]

For $r=N^{-2+\delta}$ with any fixed $0<\delta<2$, the right side is $O(a_N^{-1}N^{-2\delta})$. Hence an order-one annealed real background must be generated inside a polynomially small central energy window, up to this vanishing error. This localization is unconditional for the retained first-loop contribution. The coherent-cutoff estimate transfers it to the full bounded projected covariance contribution with its already established exponentially small exceptional-event error.

The interval decomposition is more explicit than positivity alone:

\[
\begin{aligned}
\nu_N(dx)=\mathbb E\frac{\chi_N}{DX}\bigg[&
\sum_i |W_{ii}|^2\delta_{\lambda_i}(dx)\\
&+\sum_{i\ne j}\frac{|W_{ij}|^2}{|\lambda_i-\lambda_j|}
\mathbf1_{[\min(\lambda_i,\lambda_j),\max(\lambda_i,\lambda_j)]}(x)\,dx
\bigg].
\end{aligned}
\tag{9}
\]

However, neither the lengths nor the weights of intervals near zero have a suitable bound yet. Short intervals and the diagonal part can retain very fine structure. Positivity does not justify replacing this measure by its mesoscopic or moment approximation.

There is also a direct uncut version. Define \(\widehat\nu_N\) by (4) with \(\chi_N\) replaced by one. On the almost-sure set \(X>0\), the nonnegative weights sum to one because \(\sum_{i,j}|W_{ij}|^2=DX\). Thus \(\widehat\nu_N\) is an even probability measure, and the original bounded covariance expression gives
\[
\mathcal C^W_{N,1}(w)=
\frac{D^2}{a_NM}\int\frac{\widehat\nu_N(dx)}{(b_Nx-w)^2}.
\tag{9a}
\]
This proof uses only the normalized nonnegative weights, not an uncut pointwise drift insertion. Moreover, \(\widehat\nu_N-\nu_N\) is positive with total mass
\[
\mathbb E(1-\chi_N)\le Ce^{-cN^2}.
\]
The far-window estimate (8) therefore applies directly to the full first-loop contribution with \(\widehat\nu_N\), without an exceptional-event term. The missing local regularity is unchanged.

For example,

\[
\int x^2\nu_N(dx)
=\mathbb E\frac{\chi_N}{3X}
\left[2\tau(W^2H^2)+\tau(WHWH)\right].
\tag{10}
\]

This is an exact moment identity, but a finite collection of such global moments does not fix the contribution in (7), as the next construction demonstrates.

## A positive interval mass can carry the missing constant

This example concerns proposed deductions from positivity, interval averaging, and fixed moments; it is not a construction of an SYK covariance.

For simplicity set $b_N=cD$ with a fixed $c>0$, assume $a_N$ is polynomially bounded, and let $M\asymp N^4$. Put

\[
r_D=D^{-1/2},\qquad \varepsilon_N=a_NM/D,
\]

and let $\sigma_D$ be the even probability measure uniform on the two intervals $[r_D,2r_D]$ and $[-2r_D,-r_D]$, with half its mass on each. Add mass $\varepsilon_N\sigma_D$ to a smooth even macroscopic probability density, compensating the total mass in that density. The added mass is exponentially small in $N$.

Its contribution to (7) is exactly

\[
\frac{D^2\varepsilon_N}{a_NM}\,
\frac12\left[
\frac1{(b_Nr_D-w)(2b_Nr_D-w)}
+\frac1{(-2b_Nr_D-w)(-b_Nr_D-w)}
\right]
\longrightarrow\frac1{2c^2}.
\tag{11}
\]

The convergence is uniform on fixed compact sets. Every fixed positive-order derivative in $w$ tends to zero, since the singularities escape to unfolded distances of order $\sqrt D$. Thus the limit is precisely a nonzero real constant invisible to all positive-order distinguished-variable derivatives.

Each fixed global moment changes by at most $O(\varepsilon_N)$. Even finitely many *exact* moments can be kept unchanged. Choose finitely many symmetric macroscopic intervals whose even-moment matrix is invertible, and add signed corrections of size $O(\varepsilon_N)$ there to cancel the moment changes. The matrix is invertible for sufficiently narrow intervals around distinct positive points, by the Vandermonde determinant. A strictly positive base density absorbs the negative corrections for large $N$. These macroscopic corrections contribute $o(1)$ to (7), by (8).

The example is compatible with a positive interval-mixture representation: the special component is already uniform on intervals, and the smooth or piecewise-continuous densities used here admit such representations by decomposing their superlevel sets into intervals, up to boundary sets of measure zero. What is absent is the specific SYK relation between the interval endpoints and their $|W_{ij}|^2$ weights. That relation, rather than interval averaging or finitely many moments by themselves, must be used to exclude (11).

## A Gaussian hierarchy does not automatically bound count moments

A different example shows why the exact Gaussian IBP hierarchy and covariance positivity, without additional quartic information, cannot bootstrap upper microscopic count moments.

Let $m\to\infty$, $L=2^m$, $D=L^2$, and $\epsilon=D^{-3}$. On $\mathbb C^L\otimes\mathbb C^L$ define the commuting Gaussian pencil

\[
\widetilde H_m
=\sqrt{1-\epsilon^2}\,\frac1{\sqrt m}\sum_{j=1}^m g_j Z_j\otimes I
+\epsilon\,\frac1{\sqrt m}\sum_{j=1}^m g'_j I\otimes Z_j,
\tag{12}
\]

with all $g_j,g'_j$ independent standard Gaussians. Its coefficient matrices are Hermitian, traceless, orthogonal, and satisfy $\sum_jB_j^2=I$, so its covariance channel is unital and completely positive. Gaussian integration by parts gives the full resolvent hierarchy exactly. Its eigenvalues are

\[
\lambda_{\sigma,\tau}=X_\sigma+\epsilon Y_\tau,
\quad X_\sigma=\sqrt{1-\epsilon^2}\,m^{-1/2}\sum_j\sigma_jg_j,
\quad Y_\tau=m^{-1/2}\sum_j\tau_jg'_j.
\]

Every individual eigenvalue is exactly standard Gaussian. Thus the exact finite-$D$ mean density is Gaussian, its central value is finite and positive, and the expected number in $[-1/D,1/D]$ stays of order one. The spectrum is simple almost surely because every difference of two distinct sign labels is a nonzero Gaussian linear form.

Its empirical measure also converges to the standard Gaussian in probability. The conditional characteristic function is the product of cosines of the scaled Gaussian coefficients; for each fixed argument, $m^{-1}\sum_jg_j^2\to1$ and $m^{-2}\sum_jg_j^4\to0$ give the Gaussian limit, while the second tensor factor has vanishing width.

Nevertheless, if $n_D$ is its count in $[-1/D,1/D]$, then for every fixed $p>1$,

\[
\boxed{\qquad \mathbb E n_D^p\ge c_pL^{p-1}
=c_pD^{(p-1)/2}.\qquad}
\tag{13}
\]

Indeed, on the independent event $\sum_j(g'_j)^2\le4m$, of probability at least $3/4$, every slow shift satisfies $|\epsilon Y_\tau|\le2\epsilon\sqrt m\le1/(2D)$ for large $D$. Whenever $|X_\sigma|\le1/(2D)$, all $L$ associated eigenvalues then lie in the window. If $C$ is the number of such fast labels, $n_D^p\ge L^p C$ on that event, and

\[
\mathbb EC=\sum_\sigma\mathbb P(|X_\sigma|\le1/(2D))\ge cL/D.
\]

This proves (13). For the unfolded resolvent $\widetilde s_D(i)=\sum_{\sigma,\tau}(D\lambda_{\sigma,\tau}-i)^{-1}$, positivity gives $\operatorname{Im}\widetilde s_D(i)\ge n_D/2$, so the corresponding upper moments diverge as well.

The covariance in this example has $T_{ij}=\delta_{ij}$ and a highly correlated positive $K$. It is not the iid quartic Clifford covariance; in particular its commuting algebra has many conserved directions. Its role is to delimit a bootstrap based solely on the generic Gaussian hierarchy, positivity, global density, and spectral simplicity. Those premises do not supply the desired count bound. A successful SYK bootstrap must make quantitative use of its noncommuting covariance geometry at the relevant energy scales.

## Scope of the advance

The new positive measure (4) gives exact annealed sign and moment identities and localizes the possible coherent first-loop background to $|E|\lesssim N^{-2+\delta}$ via (8). It does not make that background vanish. The interval example shows why positive-order derivatives, interval averaging, and finitely many global moments cannot determine the missing constant. The commuting Gaussian example rules out a general upper-moment bootstrap from Gaussian IBP and positivity alone.

For higher loop orders, inserting resolvent products into the calculation leading to (3) differentiates those products and produces the contact terms. The resulting weighted measures need not be positive. Thus the first-loop transport measure is useful structure, but it cannot be silently applied to every mixed real-background moment in the full hierarchy.
