# Regularized removal of a growing equivariant family

Date: 2026-11-15. Status: a global smooth covariance decomposition, a centered signed-loop estimate, and an approximate growing chaos gap are derived, pending independent review. No inverse Gram estimate or exceptional-set cutoff is needed. This does not close the microscopic contact comparison.

## Result

Let \(V=\Lambda^4\mathbb R^N\), \(M=\binom N4\), and \(J\sim\gamma_M\). Choose real \(SO(N)\)-equivariant polynomial maps \(U_\alpha:V\to V\), \(\alpha=1,\ldots,r\), orthonormal in \(L^2(\gamma_M;V)\). Choose each column in a pure Gaussian chaos of degree at most \(L\), where \(L\ge1\). Put

\[
U=(U_1,\ldots,U_r),\qquad G=U^\top U,\qquad
P_\varepsilon=U(G+\varepsilon I_r)^{-1}U^\top,\qquad
Q_\varepsilon=I-P_\varepsilon,\quad \varepsilon>0.
\tag{1}
\]

These are global smooth symmetric contractions, even when the columns are pointwise dependent. Let

\[
\delta P_\varepsilon=P_\varepsilon J-\operatorname{div}P_\varepsilon,
\qquad
\mathcal B_\varepsilon=\frac1{\sqrt M}
\sum_A(\delta P_\varepsilon)_A Q_A.
\tag{2}
\]

For every \(q\ge2\),

\[
\boxed{\quad
\|\|\mathcal B_\varepsilon\|\|_{L^q}
\le C\frac N{\sqrt M}
\left[
\frac{\sqrt q\,r}{\sqrt M}
+q(q-1)^{(L-1)/2}\sqrt{\frac{rL}{\varepsilon}}
\right].
\quad}
\tag{3}
\]

Here and below \(\|\mathcal B\|\) is its parity-block operator norm. For the loop statement assume \(D/b_N\) is uniformly bounded, as in the established candidate unfolding. At every fixed loop order \(p\ge1\), the complete \(P_\varepsilon\) contribution, after its real one-point counterterm is retained, therefore has normalized size at most

\[
\boxed{\quad
\frac{C_{p,K}}{a_N}
\left[
\frac r{N^3}
+\frac{p^{(L-1)/2}\sqrt{rL}}{N\sqrt\varepsilon}
\right].
\quad}
\tag{4}
\]

The exact signed identity and counterterm are specified below. This is a bound in the established loop-moment norm, without an assumption that those moments are uniformly bounded.

If the chosen columns form the entire equivariant polynomial space of degree at most \(L\), then for every invariant scalar \(\Psi\) for which \(\Psi q(z)\in L^2\),

\[
\boxed{\quad
\|\Pi_{\le L}[\Psi Q_\varepsilon q(z)]\|_{L^2}
\le\frac{\sqrt\varepsilon}{2}\|\Psi q(z)\|_{L^2}.
\quad}
\tag{5}
\]

Here \(q_A(z)=\tau(Q_A(H-z)^{-1})\), and \(\Pi_{\le L}\) is deterministic Gaussian chaos projection. The same statement holds with \(q'(z)\). In particular this is an estimate for the actual adaptively modified, invariantly weighted frame.

For any fixed \(0<c<1\), one can take

\[
L_N=\left\lfloor\frac{c\log N}{\log\log N}\right\rfloor,\qquad
\varepsilon_N=N^{c-1}.
\tag{6}
\]

The entire module has dimension \(r_{L_N}\le N^{2c+o(1)}\). The centered-loop cost in (4) is then at most
\(a_N^{-1}N^{-(1-c)/2+o(1)}\), and the relative low-chaos leakage in (5) is at most
\(\tfrac12N^{-(1-c)/2}\). This gives a growing subtraction with explicit cost. It does not give an exact moment-conserving diffusion or control the remaining microscopic contact.

## A global matrix differential estimate

The normalization of the columns gives

\[
\mathbb E G=I_r,\qquad
\mathbb E\|DU\|_{\mathrm{HS}}^2
=\sum_\alpha\deg(U_\alpha)\le rL.
\tag{7}
\]

The Hilbert–Schmidt norm sums over the Gaussian input coordinate, coefficient output coordinate, and column index. Hilbert-valued Gaussian hypercontractivity gives

\[
\|\|DU\|_{\mathrm{HS}}\|_{L^q}
\le(q-1)^{(L-1)/2}\sqrt{rL},\qquad q\ge2.
\tag{8}
\]

One may prove the needed vector version by applying scalar hypercontractivity to each coordinate and Minkowski to the sum of squared coordinates. Each differentiated column is a pure chaos of degree one less than that column.

Set \(V_\varepsilon=U(G+\varepsilon I)^{-1}\). Direct differentiation of (1) gives the exact identity

\[
dP_\varepsilon
=Q_\varepsilon(dU)V_\varepsilon^\top
+V_\varepsilon(dU)^\top Q_\varepsilon.
\tag{9}
\]

For a singular value \(s\) of \(U\), the corresponding singular value of \(V_\varepsilon\) is \(s/(s^2+\varepsilon)\le1/(2\sqrt\varepsilon)\). Also \(\|Q_\varepsilon\|\le1\). Consequently

\[
\|DP_\varepsilon\|_{\mathrm{HS}}
\le\varepsilon^{-1/2}\|DU\|_{\mathrm{HS}},
\qquad
\|\|DP_\varepsilon\|_{\mathrm{HS}}\|_{L^q}
\le(q-1)^{(L-1)/2}\sqrt{\frac{rL}{\varepsilon}}.
\tag{10}
\]

All derivatives have finite Gaussian moments: the inverse in (1) is bounded by \(\varepsilon^{-1}\), and its successive derivatives have polynomial numerators. Gaussian integration by parts is therefore legitimate globally.

The same singular-value calculation gives, for every deterministic \(a\in\mathbb C^r\),

\[
\begin{aligned}
Q_\varepsilon Ua&=\varepsilon U(G+\varepsilon I)^{-1}a,\\
\|Q_\varepsilon Ua\|^2
&=\varepsilon^2 a^*(G+\varepsilon I)^{-1}G(G+\varepsilon I)^{-1}a
\le\frac{\varepsilon}{4}\|a\|^2.
\end{aligned}
\tag{11}
\]

This pointwise estimate is independent of both Gram conditioning and the number of columns.

## Gaussian divergence without a dimension loss

The external analytic input is Theorem 1.1 of [Chen, Chewi, Lu and Zhang, *Sharp Gaussian Divergence and Bernstein–Markov Inequalities*, arXiv:2609.32851v1](https://arxiv.org/html/2609.32851v1), checked on 2026-11-15. For a real vector field \(v\in W^{1,q}(\gamma_m;\mathbb R^m)\), \(q\ge2\), it gives

\[
\|\delta v\|_{L^q}
\le\sqrt q\,|\mathbb E v|
+Cq\|\|Dv\|_{\mathrm{HS}}\|_{L^q}.
\tag{12}
\]

The constant is independent of \(m\). Only this stated inequality is imported; the matrix lift and the application to the adaptive field are given here.

Let \(Z\sim\gamma_M\) be independent of \(J\). For fixed \(Z\), apply (12) to \(v(J)=P_\varepsilon(J)Z\). Since \(P_\varepsilon\) is symmetric,

\[
\delta(P_\varepsilon Z)=Z\cdot\delta P_\varepsilon.
\]

Put \(m_q=(\mathbb E|g|^q)^{1/q}\) for a scalar standard Gaussian. If \(A\) maps a Euclidean space into any finite-dimensional real Hilbert space, Minkowski in \(L^{q/2}\), after diagonalizing \(A^*A\), gives

\[
\bigl(\mathbb E_Z\|AZ\|^q\bigr)^{1/q}
\le m_q\|A\|_{\mathrm{HS}}.
\tag{13}
\]

Taking the \(L^q_Z\) norm of (12) and applying (13) to the derivative tensor and to \(\mathbb E P_\varepsilon\), while using equality for the scalar \(Z\cdot\delta P_\varepsilon\), yields

\[
\|\delta P_\varepsilon\|_{L^q(\ell^2)}
\le\sqrt q\,\|\mathbb E P_\varepsilon\|_{\mathrm{HS}}
+Cq\|\|DP_\varepsilon\|_{\mathrm{HS}}\|_{L^q}.
\tag{14}
\]

There is no factor \(\sqrt M\) in this lift.

For \(N>8\), the real \(SO(N)\) representation \(\Lambda^4\mathbb R^N\) is irreducible. Equivariance gives
\(P_\varepsilon(gJ)=gP_\varepsilon(J)g^\top\), so its mean commutes with the representation and is scalar. Since \(0\le P_\varepsilon\le I\) and \(\operatorname{rank}P_\varepsilon\le r\),

\[
\mathbb E P_\varepsilon
=\frac{\mathbb E\operatorname{Tr}P_\varepsilon}{M}I,
\qquad
\|\mathbb E P_\varepsilon\|_{\mathrm{HS}}\le\frac r{\sqrt M}.
\tag{15}
\]

Combining (10), (14), and (15), followed by the established deterministic quartic bound
\(\|\sum_Av_AQ_A\|\le CN\|v\|_{\ell^2}\), proves (3).

There is also an elementary second-moment check requiring no external \(L^q\) theorem. Gaussian integration by parts gives the Skorohod identity for each column of \(P_\varepsilon\); summing and bounding the transposed derivative contraction by its Hilbert–Schmidt norm gives

\[
\mathbb E|\delta P_\varepsilon|^2
\le\mathbb E\|P_\varepsilon\|_{\mathrm{HS}}^2
+\mathbb E\|DP_\varepsilon\|_{\mathrm{HS}}^2
\le r+\frac{rL}{\varepsilon}.
\tag{16}
\]

This verifies the same leading \(L^2\) scale when \(\varepsilon\le1\). The higher-moment input (12) is used to pair the drift with arbitrary fixed-order loop products.

## The signed loop and its retained real term

Use the notation of [projected loop](projected-loop.md): \(R_w=(b_NH-w)^{-1}\), with \(b_N>0\) and \(D/b_N\) uniformly bounded. This includes the specified candidate unfolding in a conditional loop theorem. The canonical choice \(b_N=Dc_N\) additionally requires finite \(c_N\) and a uniform positive lower bound. Let \(\Xi\) be the product of the remaining \(p-1\) unfolded resolvent traces, and let \(\mathcal R_N=\max_{1\le j\le p}|\operatorname{Tr}R_{w_j}|\), as in [background cancellation](background-cancellation.md).

The general symmetric-matrix Gaussian integration-by-parts identity applies to (1), whether or not it is a projection. If \(\mathcal C_{N,p}^\varepsilon\) denotes the complete signed covariance contribution, with the \(T^{P_\varepsilon}\) one-point term and all \(K^{P_\varepsilon}\) contact terms included, then exactly

\[
\mathcal C_{N,p}^\varepsilon
=-\frac{D}{a_Nb_N}
\mathbb E\!\left[\operatorname{Tr}(\mathcal B_\varepsilon R_{w_1})\Xi\right].
\tag{17}
\]

Define the real random counterterm

\[
\gamma_{\varepsilon,N}
=-\frac{D}{a_Nb_N}
\operatorname{Re}\operatorname{Tr}(\mathcal B_\varepsilon R_i).
\tag{18}
\]

The pointwise background-cancellation estimate and Hölder with drift exponent \(p+1\) give

\[
\frac{\left|\mathcal C_{N,p}^\varepsilon-
\mathbb E[\gamma_{\varepsilon,N}\Xi]\right|}
{1+\mathbb E\mathcal R_N^{p+1}}
\le\frac{C_{p,K}}{a_N}
\|\|\mathcal B_\varepsilon\|\|_{L^{p+1}}.
\tag{19}
\]

Substitution of (3), and \(M\asymp N^4\), proves (4). Equation (18) is retained in the complementary \(Q_\varepsilon\) drift through the exact decomposition \(I=P_\varepsilon+Q_\varepsilon\). It is not discarded or claimed small separately.

For every fixed \(\varepsilon>0\), \(Q_\varepsilon\) is a positive smooth covariance with a Gaussian reversible divergence-form generator. Its eigenvalues on the column span are \(\varepsilon/(s^2+\varepsilon)\), so they are positive. Consequently it does not conserve the old spectral moments exactly and is not a diffusion on the previously constructed five-invariant fiber. No fiber gap or fiber curvature statement is transferred to this process.

The ensemble, its eigenvalues, and its unfolding are unchanged: this is a decomposition of their exact Gaussian identity. It can be used as an alternative to the finite exact projection, with the corresponding residual drift always recomputed.

## An approximate gap for the actual weighted frame

Let \(\mathcal E_{\le L}\) be the finite-dimensional space of all real equivariant \(V\)-valued Gaussian polynomials through degree \(L\). The chaos decomposition commutes with \(SO(N)\), so an orthonormal basis can be chosen separately in each pure chaos. Use this basis for \(U\).

If \(\Psi\) is invariant, then
\(F=\Psi Q_\varepsilon q(z)\) is equivariant. Therefore \(\Pi_{\le L}F\) lies in the complexification of \(\mathcal E_{\le L}\). Every unit vector in that Hilbert space is \(Ua\) for a deterministic \(a\in\mathbb C^r\) with \(\|a\|=1\).

By (11), symmetry of \(Q_\varepsilon\), and Cauchy–Schwarz,

\[
\begin{aligned}
|\mathbb E\langle F,Ua\rangle|
&\le\mathbb E\!\left[|\Psi|\,\|q(z)\|\,\|Q_\varepsilon Ua\|\right]\\
&\le\frac{\sqrt\varepsilon}{2}\mathbb E[|\Psi|\|q(z)\|]
\le\frac{\sqrt\varepsilon}{2}\|\Psi q(z)\|_{L^2}.
\end{aligned}
\tag{20}
\]

Taking the supremum over these deterministic test vectors proves (5). This argument allows any invariant scalar product of resolvents satisfying the stated integrability assumption. It never commutes the random matrix \(Q_\varepsilon\) with a deterministic chaos projection.

Let \(T_\rho\) be the Gaussian Mehler operator, multiplying chaos \(j\) by \(\rho^j\), \(0\le\rho\le1\). Since \(\|F\|_{L^2}\le\|\Psi q\|_{L^2}\), (5) gives

\[
\|T_\rho F\|_{L^2}
\le\left(\frac{\sqrt\varepsilon}{2}+\rho^{L+1}\right)
\|\Psi q\|_{L^2}.
\tag{21}
\]

This is a genuine growing-order damping estimate for every fixed \(\rho<1\), subject to the leakage in (5).

## Counting the entire equivariant module

If \(4(L+1)<N\), no orientation tensor occurs in any invariant coefficient tensor for a polynomial map through degree \(L\). A degree-\(j\) map has \(4(j+1)\) orthogonal-vector slots: four output slots and \(4j\) input slots. The first fundamental invariant-tensor theorem for the orthogonal group spans this space by pairings of those slots. Antisymmetry in each quartic block and symmetry of polynomial inputs can only reduce its dimension.

The number of pairings is \((4j+3)!!\). Passing from homogeneous polynomials to their Wick projections introduces no new dimensions. Hence

\[
r_L
\le\sum_{j=0}^L(4j+3)!!
\le(L+1)(4L+4)^{2L+2}.
\tag{22}
\]

Degree zero actually has no equivariant vector, but including it is harmless in this upper bound. The stable-range condition is automatically satisfied for (6). Taking logarithms in (22) gives

\[
r_{L_N}\le N^{2c+o(1)}.
\tag{23}
\]

For every fixed \(p\), \(p^{L_N/2}=N^{o(1)}\). Substituting (6) and (23) into (4) gives

\[
\frac{r_{L_N}}{N^3}
+\frac{p^{(L_N-1)/2}\sqrt{r_{L_N}L_N}}
{N\sqrt{\varepsilon_N}}
\le N^{-(1-c)/2+o(1)}.
\tag{24}
\]

The first term is smaller, since \(2c-3<-(1-c)/2\) for \(0<c<1\). This proves the claimed growth/cost tradeoff. If \(a_N\) has a positive lower bound, the centered-loop error vanishes.

No pointwise algebraic independence of the columns is assumed. Such independence would generally be false: multiplying one covariant by different invariant polynomials creates pointwise collinear columns which can nevertheless be independent in Gaussian \(L^2\). The regularization and estimate (11) handle exactly this issue.

At higher degrees the module need not consist only of invariant gradients. The construction includes all covariants and makes no claim that its columns define a family of conserved scalar functions.

## Why this does not yet reach microscopic noise

The unweighted frame still obeys only the generic derivative estimate at height \(\eta=|\operatorname{Im}z|>0\). Bessel and Ward give

\[
\|q(z)\|\le\eta^{-1},\qquad
\mathbb E\|Dq(z)\|_{\mathrm{HS}}^2\le\eta^{-4}.
\]

Combining these with (10) at \(q=2\),

\[
\mathbb E\|D(Q_\varepsilon q)\|_{\mathrm{HS}}^2
\le2\frac{rL}{\varepsilon}\eta^{-2}+2\eta^{-4}.
\tag{25}
\]

The elementary chaos bound
\((1-\rho^j)^2\le j(1-\rho)\) therefore gives

\[
\|(I-T_\rho)Q_\varepsilon q\|_{L^2}
\le C\eta^{-1}
\sqrt{(1-\rho)\left(\frac{rL}{\varepsilon}+\eta^{-2}\right)}.
\tag{26}
\]

For (6), \(rL/\varepsilon\le N^{1+c+o(1)}\). At a physical mean-spacing height \(\eta\asymp D^{-1}\), the exponential \(\eta^{-2}\) term dominates this available bound. Making (26) small relative to the envelope \(\eta^{-1}\) requires
\(1-\rho=o(D^{-2})\). On that scale \(L_N(1-\rho)\to0\), so the high-chaos factor \(\rho^{L_N+1}\) in (21) tends to one.

This is a limitation of the established stability estimate, not a lower bound on the actual response. Improved signed or energy-local stability could change it. The growing regularized subtraction alone supplies no estimate at time \(D\), no central localization of the residual mobility, and no cancellation of the remaining opposite-half-plane contact.

The [five-cycle witness](remaining-coherent-mobility.md) shows why further coherent subtraction is relevant: the five old directions leave total mobility at least \(cDM^{-17}\). The present theorem supplies a way to enlarge the subtraction at a controlled signed-loop cost. It does not show that the remaining global or central mobility is on the unitary scale, nor that all coherent terms have been exhausted.

## Dependency and remaining scope

* [Projected loop](projected-loop.md): exact identity for an arbitrary symmetric adaptive coefficient field.
* [Background cancellation](background-cancellation.md): the pointwise real-background subtraction used in (19).
* [Mehler bound](mehler-bound.md): the resolvent derivative estimate and the distinction between adaptive and deterministic chaos projections.
* [Residual chaos gap](residual-chaos-gap.md): the earlier exact degree-three module argument.
* [Chen–Chewi–Lu–Zhang, Theorem 1.1](https://arxiv.org/html/2609.32851v1): the dimension-free scalar Gaussian divergence estimate (12).

The invariant pairing argument is the same stable orthogonal-tensor mechanism used in the earlier cubic module classification, now used only as a dimension upper bound. No claim of a minimal generating set or a numerically tractable construction is needed. No new computation or previous certificate replay was performed.

Canonical central-density finiteness for general \(N\), the residual microscopic signed contact, and the Sine₂ limit remain open. In particular, conditional use of \(b_N=Dc_N\) in (17) does not prove that \(c_N\) is finite.
