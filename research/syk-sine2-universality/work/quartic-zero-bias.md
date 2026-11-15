# Quartic zero-bias identity

Date: 2026-11-15. The entry was reread in full. This note proves an exact positive-transport identity for the original deterministic quartic covariance. It gives an energy-independent conditional transfer variance and a uniform crossing estimate. It does not apply automatically to the adaptive coherent direction $W$, and does not extend the known real-time Fourier decay beyond order $\sqrt N$.

## Setup

Let $M=\binom N4$, $D=2^{N/2-1}$, and

\[
H=M^{-1/2}\sum_AJ_AQ_A,\qquad
\tau=D^{-1}\operatorname{Tr}_+.
\]

Use the original quartic transition matrix

\[
T_{ij}=\frac1M\sum_A|\langle u_i,Q_Au_j\rangle|^2,
\]

and define the probability measures

\[
\rho_N=\mathbb E\frac1D\sum_i\delta_{\lambda_i},\qquad
\pi_N=\mathbb E\frac1D\sum_{i,j}T_{ij}\delta_{(\lambda_i,\lambda_j)}.
\]

The measure $\pi_N$ is symmetric, with both marginals $\rho_N$. Write $(\lambda,\mu)\sim\pi_N$, and independently sample $U$ uniformly on $[-1,1]$. Set

\[
c=\frac{\lambda+\mu}{2},\qquad d=\frac{\lambda-\mu}{2},\qquad X=c+Ud.
\]

Thus, conditional on unequal endpoints, $X$ is uniform on the interval joining them; for equal endpoints, $X$ equals that endpoint. Let $\sigma_N$ be its law.

The exact quartic covariance relation is

\[
T\lambda=\kappa_4\lambda,\qquad \kappa_4=1-2\alpha,
\quad
\alpha=\frac{4\binom{N-4}{3}+4\binom{N-4}{1}}M.
\]

In particular $\alpha\sim16/N$. Also $\rho_N$ is symmetric, with variance one and fourth moment $3-2\alpha$.

## Exact conditional variance

For every bounded Borel function $g$,

\[
\boxed{\quad
\mathbb E[(d^2-\alpha)g(X)]=0.
\quad}
\tag{1}
\]

Equivalently, $\mathbb E[d^2\mid X]=\alpha$ for $\sigma_N$-almost every energy. This is an exact finite-$N$ assertion, without a mesoscopic restriction or a hypothesis on the unweighted central density.

### Gaussian identity

For a smooth function $f$ with bounded derivative, Gaussian integration by parts gives

\[
\int x f(x)\,\rho_N(dx)
=\frac1M\sum_A\mathbb E\tau\bigl(Q_A Df(H)[Q_A]\bigr)
=\int f^{[1]}(\lambda,\mu)\,\pi_N(d\lambda,d\mu),
\tag{2}
\]

where $f^{[1]}(a,b)=(f(a)-f(b))/(a-b)$, with value $f'(a)$ on the diagonal. In the eigenbasis, the Fréchet derivative multiplies the $(i,j)$ matrix element by this divided difference, giving exactly the nonnegative weight $T_{ij}$.

The fundamental theorem of calculus gives

\[
f^{[1]}(\lambda,\mu)=\mathbb E_U f'(c+Ud).
\]

Consequently $X$ is the zero-bias law of the mean spectral variable $\Lambda\sim\rho_N$:

\[
\mathbb E[\Lambda f(\Lambda)]=\mathbb E f'(X).
\tag{3}
\]

### Regression identity

Symmetry of $\pi_N$ and $T\lambda=\kappa_4\lambda$ give

\[
\begin{aligned}
\mathbb E_{\pi_N}[(\lambda-\mu)(f(\lambda)-f(\mu))]
&=2(1-\kappa_4)\mathbb E[\Lambda f(\Lambda)]\\
&=4\alpha\,\mathbb E[\Lambda f(\Lambda)].
\end{aligned}
\tag{4}
\]

Combine (2) and (4) to obtain

\[
\mathbb E_{\pi_N}[((\lambda-\mu)^2-4\alpha)f^{[1]}(\lambda,\mu)]=0.
\]

Substituting the uniform-interval representation and choosing $f'=g$ proves (1) first for smooth bounded $g$. Approximation, or equality of the resulting finite measures, extends it to bounded Borel tests. Finiteness follows from $\mathbb E_{\pi_N}(\lambda-\mu)^2=4\alpha$.

### Second-moment check

Put $K=\kappa_4$, $m_4=\mathbb E\Lambda^4=2+K$, and $J=\mathbb E_{\pi_N}\lambda^2\mu^2$. Regression gives $\mathbb E_{\pi_N}\lambda^3\mu=Km_4$, and direct expansion gives

\[
\mathbb E d^2c^2=\frac{m_4-J}{8},\qquad
\mathbb E d^4=\frac{(1-4K)m_4+3J}{8}.
\]

Therefore

\[
\mathbb E[d^2X^2]
=\mathbb E[d^2(c^2+d^2/3)]
=\frac{(1-K)m_4}{6}
=\alpha\frac{m_4}{3}
=\alpha\mathbb E X^2,
\]

as required by (1). The unknown mixed moment $J$ cancels.

## Positive occupation density

Equation (3) determines the density of $\sigma_N$:

\[
\boxed{\quad
\sigma_N(dx)=q_N(x)\,dx,
\qquad q_N(x)=\int_x^\infty y\,\rho_N(dy).
\quad}
\tag{5}
\]

Indeed $q_N$ is integrable with integral one, and integration by parts against a smooth compactly supported $f$ gives (3). Its nonnegativity for negative $x$ follows from the zero mean of $\rho_N$. Symmetry of $\rho_N$ makes $q_N$ even and nonincreasing on $[0,\infty)$.

The spectrum has no atom at any fixed real energy: $\det(H-EI)$ is a polynomial in the Gaussian coefficients and is not identically zero, as is seen by choosing a multiple $tQ_A$ with $t\ne\pm E$. Thus $q_N$ is continuous. Hölder's inequality and the fourth-moment bound give

\[
\frac1{\sqrt3}\le\mathbb E|\Lambda|\le1,
\qquad
\frac1{2\sqrt3}\le q_N(0)=\frac12\mathbb E|\Lambda|\le\frac12.
\]

Moreover $q_N(0)-q_N(x)\le |x|/2$. Consequently

\[
0\le q_N(x)\le\frac12\quad\text{for every }x,
\qquad
q_N(x)\ge\frac1{4\sqrt3}
\quad\text{if }|x|\le\frac1{2\sqrt3}.
\tag{6}
\]

These bounds concern interval occupation, not the density of $\rho_N$ itself.

## Crossing flux and diagonal caveat

Let $C_x$ denote the event $\min(\lambda,\mu)<x<\max(\lambda,\mu)$, and write $\Delta=\lambda-\mu$. Equation (1) multiplies the interval occupation by $d^2=\Delta^2/4$; this annihilates the diagonal part. It therefore gives the exact positive flux formula

\[
\boxed{\quad
q_N(x)=\frac1{4\alpha}\mathbb E_{\pi_N}[|\Delta|\mathbf1_{C_x}].
\quad}
\tag{7}
\]

Initially this equality holds almost everywhere. Both sides are continuous: for the right side, use dominated convergence, integrability of $|\Delta|$, and absence of atoms in the endpoint marginals. Hence it holds at every real $x$.

The reciprocal-gap occupation must retain its diagonal term. Define

\[
h_N(x)=\mathbb E_{\pi_N}\left[\frac{\mathbf1_{C_x}}{|\Delta|}\right],
\qquad
\zeta_N(B)=\mathbb E\frac1D\sum_iT_{ii}\mathbf1_{\lambda_i\in B}.
\]

The positive measure decomposition is

\[
q_N(x)\,dx=h_N(x)\,dx+\zeta_N(dx).
\tag{8}
\]

The equality of the diagonal part with the displayed $i=j$ expression holds almost surely because the selected block has simple spectrum, as established in [finite-$N$ foundation](finite-n-foundation.md). More generally, at a degenerate eigenvalue one would include every pair of equal-energy indices in the diagonal occupation.

In particular $h_N\le q_N$ almost everywhere and $\zeta_N(dx)\le\tfrac12dx$. The function $h_N$ is lower semicontinuous by Fatou's lemma, since a strict open-interval indicator is lower semicontinuous in $x$. Continuity of $q_N$ therefore promotes $h_N(x)\le q_N(x)$ to every energy.

Cauchy–Schwarz on the crossing event now gives

\[
\boxed{\quad
\pi_N(C_x)^2
\le\mathbb E[|\Delta|\mathbf1_{C_x}]
\mathbb E[|\Delta|^{-1}\mathbf1_{C_x}]
=4\alpha q_N(x)h_N(x)
\le4\alpha q_N(x)^2.
\quad}
\]

Thus the original quartic transition has the uniform crossing estimate

\[
\pi_N(C_x)\le2\sqrt\alpha\,q_N(x)\le\sqrt\alpha=O(N^{-1/2}).
\tag{9}
\]

For the projection $P_x=\mathbf1_{H<x}$, this implies

\[
\mathbb E\tau\bigl(P_x(I-\mathcal S)(P_x)\bigr)
=\frac12\pi_N(C_x)\le\frac{\sqrt\alpha}{2}.
\tag{10}
\]

No approximation of the discontinuous spectral projection is left in (10), and no endpoint density bound is assumed. The direct uncut bound $\zeta_N(I)\le|I|/2$ from (8) is a simple mobility-weighted one-level estimate at every interval scale. It is not the best available order in $N$; [weighted density on a circle](weighted-density-circle.md) gives a sharper estimate by a different method.

## Real-time implication and limit

For the actual characteristic function $\varphi_N(t)=\mathbb E e^{it\Lambda}$, (3) gives

\[
\varphi_N'(t)=-t\,\mathbb E[e^{itc}\operatorname{sinc}(td)],
\qquad
\varphi_N(t)=\mathbb E[e^{itc}\cos(td)].
\]

These exact identities avoid choosing a logarithm of $\varphi_N$. They nevertheless do not supply a positive damping kernel: the phase $e^{itc}$ and the sinc factor retain signs, and (1) fixes only a conditional second moment under interval occupation. It does not factor the joint law of $c,d$ or identify all its conditional higher moments.

The proved new control is therefore (1), (7), and (9), including positivity and regularity of the interval occupation at every energy. It does not establish decay for $|t|\gg\sqrt N$, regularity of the unweighted spectral density at zero, or microscopic covariance matching. In particular, replacing $T$ by a transition built from the adaptive matrix $W$ would require a new regression and integration-by-parts calculation; the exact quartic eigenoperator identity used in (4) is specific to the original deterministic quartic directions.
