# Finite-N foundation

Research date: 2026-11-15. Status: the arguments below establish elementary finite-dimensional facts and an exact reduction. They do not establish the Sine₂ limit. New arguments remain subject to a separate review.

## Convention

Write \(N=8k+2\geq10\), \(n=N/2\), \(M=\binom N4\), and \(D=2^{n-1}\). On the positive-parity space put

\[
Q_A=-\prod_{a\in A}\gamma_a,
\qquad H(J)=M^{-1/2}\sum_{|A|=4}J_AQ_A,
\qquad \tau=D^{-1}\operatorname{Tr}_{+}.
\]

The product is ordered increasingly. Each \(Q_A\) is a Hermitian involution, and

\[
\tau(Q_A)=0,\qquad \tau(Q_AQ_B)=\delta_{AB}.
\]

Indeed, an even Clifford monomial has zero positive-block trace unless its support is empty or all \(N\) indices: insert \((I+P)/2\) in the full-space trace. Here the products have support at most eight, strictly less than \(N\). In particular,

\[
\tau H=0,\qquad \tau H^2=M^{-1}\sum_AJ_A^2.
\]

Let \(\overline\mu_N=\mathbb E[D^{-1}\sum_j\delta_{\lambda_j}]\) and let

\[
C_N(\eta)=\frac1\pi\int\frac{\eta}{x^2+\eta^2}\,\overline\mu_N(dx).
\]

The problem's \(c_N\) is the boundary value of this function, provided it is finite and exists.

## A commuting subspace

Set \(Z_a=-i\gamma_{2a-1}\gamma_{2a}\), for \(1\leq a\leq n\). These are commuting Hermitian involutions with \(P=\prod_a Z_a\). Their joint eigenvectors in the selected block are indexed by

\[
\mathcal S_+=\{s\in\{-1,1\}^n:\prod_as_a=1\}.
\]

The Hamiltonian subspace contains every

\[
H_a=\sum_{a<b}a_{ab}Z_aZ_b,
\]

since \(Z_aZ_b=Q_{\{2a-1,2a,2b-1,2b\}}\). Its eigenvalues are the linear forms

\[
\ell_s(a)=\sum_{a<b}a_{ab}s_as_b.
\]

The feature vectors \(v_s=(s_as_b)_{a<b}\) are distinct on \(\mathcal S_+\). Equality \(v_s=v_t\) forces \(s=t\) or \(s=-t\); the latter changes parity because \(n\) is odd. Moreover no two feature vectors are negatives: the product of their three coordinates on any triangle is \(1\), whereas negating all three changes it to \(-1\).

## Generic simplicity and absence of an atom

A coefficient vector outside the finite union of hyperplanes \(\ell_s=\ell_t\) gives a simple-spectrum \(H_a\). Thus the discriminant of the characteristic polynomial of the full pencil \(H(J)\) is not the zero polynomial. Its zero set has Gaussian measure zero. The selected block has simple spectrum almost surely for every permitted \(N\).

Likewise, one nonzero quartic coefficient gives an invertible matrix. The polynomial \(\det H(J)\) is therefore nonzero, and \(\mathbb P(\det H=0)=0\). This proves \(\overline\mu_N(\{0\})=0\); it alone does not prove a finite density at zero.

## A positive contribution at the center

Choose \(s_*=(1,\ldots,1)\in\mathcal S_+\). On the hyperplane \(\ell_{s_*}(a)=0\), every other \(\ell_s\) is a nonzero linear functional: \(v_s\) is not proportional to \(v_{s_*}\), by the feature-vector argument. Choose \(a^0\) on that hyperplane but outside the finitely many other zero hyperplanes. Then \(H_{a^0}\) has exactly one zero eigenvalue, carried by \(s_*\).

View this as a coefficient vector \(J^0\in\mathbb R^M\). In a neighborhood of \(J^0\), the isolated eigenvalue has a real-analytic branch \(\lambda(J)\). For \(A_0=\{1,2,3,4\}\), the Hellmann–Feynman formula gives

\[
\partial_{J_{A_0}}\lambda(J^0)
=M^{-1/2}\langle s_*|Z_1Z_2|s_*\rangle=M^{-1/2}>0.
\]

Shrink the neighborhood so that the map \(J\mapsto(\lambda(J),J_{A\ne A_0})\) is a diffeomorphism there. Choose a smooth nonnegative cutoff \(\chi\leq1\), compactly supported in that neighborhood and positive at \(J^0\). Pushing the measure

\[
\chi(J)(2\pi)^{-M/2}e^{-|J|^2/2}\,dJ
\]

through \(\lambda\) produces a smooth density \(g\) with \(g(0)>0\). The change-of-variables formula supplies the positive Jacobian factor \(|\partial_{J_{A_0}}\lambda|^{-1}\); a small open set in the remaining coordinates contributes at zero. The normalized mean spectral measure dominates \(D^{-1}g(E)\,dE\).

Consequently there are constants \(b_N,\epsilon_N>0\), with no useful uniform-in-\(N\) bound asserted, such that

\[
\overline\mu_N(B)\geq b_N|B|
\quad\text{for every Borel }B\subset(-\epsilon_N,\epsilon_N).
\]

In particular,

\[
\liminf_{\eta\downarrow0}C_N(\eta)\geq b_N>0.
\]

This proves strict positivity whenever the boundary limit exists, including an extended limit. It does not bound contributions from other coefficient configurations from above.

## Radial averaging

Decompose the standard Gaussian vector as \(J=RU\), with \(R\sim\chi_M\), \(U\) uniform on the unit sphere in \(\mathbb R^M\), and \(R,U\) independent. Define

\[
r=R/\sqrt M,\qquad K(U)=\sum_AU_AQ_A.
\]

Then \(H=rK\) and \(\tau K^2=1\) identically. The matrix \(K\) is the fixed-radius ensemble. The density of \(r\) is

\[
f_M(r)=\frac{2^{1-M/2}M^{M/2}}{\Gamma(M/2)}r^{M-1}e^{-Mr^2/2},\qquad r>0.
\]

Almost every \(U\) gives nonzero eigenvalues \(\nu_j(U)\), since the determinant polynomial is homogeneous and nonzero. Conditional on such a \(U\), \(r\nu_j(U)\) has an absolutely continuous law. Therefore \(\overline\mu_N\) is absolutely continuous on the whole real line. For \(E\ne0\), a canonical density is

\[
\rho_N(E)=\frac1D\mathbb E_U\sum_{j:E\nu_j>0}
\frac1{|\nu_j|}f_M\!\left(\frac{|E|}{|\nu_j|}\right).
\]

This density is smooth separately on \((0,\infty)\) and \(( -\infty,0)\). To justify derivatives, on any compact subset away from zero the derivative of order \(q\geq0\) is bounded by

\[
|E|^{-q-1}\sup_{t>0}t^{q+1}|f_M^{(q)}(t)|<\infty.
\]

The displayed supremum is finite from the explicit polynomial-times-Gaussian formula, including at \(t=0\). Dominated differentiation applies. None of this gives continuity at zero: mixing radial dilations preserves possible angular singularities there.

## Removal of the random radius

For the fixed-radius ensemble define

\[
C_N^{\mathrm{sph}}(\eta)=\frac1\pi\mathbb E_U\tau\frac{\eta}{K(U)^2+\eta^2}.
\]

An exact identity is

\[
C_N(\eta)=\mathbb E_r\left[r^{-1}C_N^{\mathrm{sph}}(\eta/r)\right].
\]

If \(c_N^{\mathrm{sph}}=\lim_{\eta\downarrow0}C_N^{\mathrm{sph}}(\eta)\\) exists and is finite, then

\[
c_N=a_Mc_N^{\mathrm{sph}},\qquad
a_M=\mathbb E r^{-1}
=\sqrt{M/2}\,\frac{\Gamma((M-1)/2)}{\Gamma(M/2)}
=1+\frac{3}{4M}+O(M^{-2}).
\]

For the dominated-convergence step, a finite boundary limit makes \(C_N^{\mathrm{sph}}\) bounded near zero, and the elementary bound \(C_N^{\mathrm{sph}}(\eta)\leq1/(\pi\eta)\) bounds it on the rest of the positive axis. Also \(\mathbb E r^{-1}<\infty\). If the spherical limit instead is \(+\infty\), Fatou's lemma gives \(C_N(\eta)\to+\infty\).

Independently of density existence, \(r\to1\) in probability as \(N\to\infty\): \(\mathbb E r^2=1\) and \(\operatorname{Var}(r^2)=2/M\). The fluctuations have order \(M^{-1/2}=O(N^{-2})\).

For any positive deterministic scale \(b_N\), the Gaussian point measure \(\sum_j\delta_{b_N\lambda_j}\) is the pushforward of \(\sum_j\delta_{b_N\nu_j}\) by dilation by \(r\). Dilation is continuous jointly in a positive dilation parameter and a locally finite measure in the vague topology. Slutsky's theorem therefore proves that either of these point processes converges to a specified locally finite limit if and only if the other does, with the same limit. The reverse implication uses dilation by \(r^{-1}\to1\\); independence is unnecessary for this implication.

When both canonical densities are finite and positive, their own canonical unfoldings differ by the factor \(a_Mr\to1\), so the Sine₂ question is equivalent for the Gaussian and fixed-radius ensembles. This removes radial norm fluctuation as a separate obstruction at the spectral center. It provides no information about the angular spectral correlations.

## Remaining density question

The next issue is an upper bound at zero, rather than absolute continuity, almost-sure simplicity, or a positive contribution. A proof must control all near-critical angular configurations; a local transverse crossing cannot do that. The complementary [central-density investigation]\(central-density.md\) addresses this issue and the existence of an extended boundary limit.
