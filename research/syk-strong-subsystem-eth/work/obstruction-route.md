# Obstruction route

This note records original deductions for the [specified proposition](../input/63-syk-strong-subsystem-eth.md). The quartic proposition is not settled here. The deductions below identify a valid simplification, an invalid strengthening of the target, and a sharp free-model control. They have not received independent review.

## Almost-sure simplicity in the selected sector

For every fixed $N=8k+2$, the restriction of $H_N$ to positive parity has simple spectrum almost surely.

**Proof.** Write $n=N/2$, which is odd. The quartic family contains every diagonal operator

$$
H_{\mathrm{diag}}=\sum_{1\leq j<\ell\leq n}c_{j\ell}Z_jZ_\ell,
$$

because $\gamma_{2j-1}\gamma_{2j}\gamma_{2\ell-1}\gamma_{2\ell}=-Z_jZ_\ell$. Its positive-parity basis is labeled by $z\in\{\pm1\}^n$ with $\prod_jz_j=1$. If $z_jz_\ell=z'_jz'_\ell$ for every pair, then $z'=z$ or $z'=-z$: put $r_j=z'_j/z_j$, so $r_jr_\ell=1$ forces all $r_j$ equal. The second possibility reverses parity because $n$ is odd. Thus distinct positive-parity basis vectors have distinct vectors of pair products. Each possible equality of two diagonal energies excludes just one proper hyperplane in the coefficient vector $c$. Choose $c$ outside their finite union. This supplies a quartic Hamiltonian whose positive-parity spectrum is simple.

The characteristic-polynomial discriminant of the positive-parity block is a polynomial in the real coupling coordinates. The example proves that polynomial is not identically zero. Its zero set has Lebesgue measure zero, hence has Gaussian measure zero. This proves the assertion.

Consequently the eigenspace supremum in the problem equals a maximum over eigenvector rays almost surely at every $N$ in the specified subsequence. This removes accidental degeneracy as a possible counterexample mechanism; it provides no eigenvector thermalization bound.

## Central-band compression retains local polarization

Let $\Pi_N=\mathbf1_{[-1,1]}(H_N)$ restricted to positive parity, and let $Z_1=Z\otimes I$. Then

$$
\Pr\!\left[\|\Pi_NZ_1\Pi_N\|=1\right]\longrightarrow1.
$$

In fact both extremal eigenvalues $+1$ and $-1$ occur with probability tending to one. Thus the target cannot be proved by establishing $\|\Pi_NZ_1\Pi_N\|=o(1)$: that stronger statement is false for the actual quartic ensemble.

### Dimension proof for the specified band

This sharper argument was supplied by the team's numerical route. Put $D=2^{n-1}$, the positive-parity dimension. The parity-sector Gaussian global law gives

$$
\frac{\operatorname{rank}\Pi_N}{D}\xrightarrow{\Pr}
\Pr(|G|\leq1)\approx0.6827>\frac12,
\qquad G\sim\mathcal N(0,1).
$$

Inside positive parity each eigenspace of $Z_1$ has dimension $D/2$. Whenever $\operatorname{rank}\Pi_N>D/2$, elementary dimension counting gives a nonzero intersection of the band subspace with each of those eigenspaces. Any normalized vector in the two intersections is an exact $+1$ or $-1$ eigenvector of $\Pi_NZ_1\Pi_N$. This proves the claim. These vectors need not be eigenvectors of $H_N$.

### Quasimode proof for narrower windows

The following independent construction also applies to bands of limiting spectral mass below $1/2$ and to shrinking windows. For the specified band it gives the weaker but quantitative approach to full polarization from a particular bath eigenvector.

Put $M=\binom N4$ and separate

$$
H_N=H_0+V,
\qquad
H_0=-M^{-1/2}\sum_{A\subset\{3,\ldots,N\},\ |A|=4}J_A\gamma_A.
$$

Under the fixed Jordan–Wigner representation, $H_0=I_2\otimes H_{\mathrm b}$, where

$$
H_{\mathrm b}\overset{\mathrm{law}}=
\sqrt{\frac{\binom{N-2}4}{\binom N4}}\,\widetilde H_{N-2}
$$

and $\widetilde H_{N-2}$ is a variance-one normalized quartic SYK Hamiltonian on the remaining modes. The parity-sector Gaussian global law guarantees, with probability tending to one, an eigenvalue $E_0\in[-a,a]$ of $H_{\mathrm b}$ in positive bath parity, for any fixed $0<a<1$. This is the only spectral input used here; it is among the supplied reference results. Choose a normalized eigenvector $\phi$ measurably using only bath couplings and set $\psi=|0\rangle\otimes\phi$. Then $P_N\psi=\psi$, $Z_1\psi=\psi$, and $H_0\psi=E_0\psi$.

The coupling families in $H_0$ and $V$ are independent. Since each quartic Clifford monomial is a Hermitian involution,

$$
\mathbb E_V[V^2]=v_N I,
\qquad
v_N=1-\frac{\binom{N-2}4}{\binom N4}
=\frac{8}{N}+O(N^{-2}).
$$

Conditionally on the bath and its chosen vector,

$$
\mathbb E_V\|(H_N-E_0)\psi\|^2=v_N.
$$

By the spectral theorem, with $q_N=\|(I-\Pi_N)\psi\|^2$,

$$
q_N\leq\frac{\|(H_N-E_0)\psi\|^2}{(1-a)^2}.
$$

On the bath-band existence event this gives $q_N=O_{\Pr}(N^{-1})$. For $q_N<1$ put $\chi=\Pi_N\psi/\sqrt{1-q_N}$ and $Q_-=(I-Z_1)/2$. Because $Q_-\psi=0$,

$$
\|Q_-\chi\|^2
=\frac{\|Q_-(\Pi_N-I)\psi\|^2}{1-q_N}
\leq\frac{q_N}{1-q_N}.
$$

Therefore

$$
\langle\chi,Z_1\chi\rangle
\geq1-\frac{2q_N}{1-q_N}.
$$

The upper bound is $1$ because $\|Z_1\|=1$, proving convergence. More explicitly, conditionally on any bath realization with a suitable eigenpair, for every $t\in(0,1)$,

$$
\Pr_V\!\left[
\lambda_{\max}(\Pi_NZ_1\Pi_N)<1-\frac{2t}{1-t}
\right]
\leq\frac{v_N}{t(1-a)^2}.
$$

The same construction works for a window $[E_0-w_N,E_0+w_N]$, with leakage $O_{\Pr}(1/(Nw_N^2))$. Every scale $w_N\gg N^{-1/2}$ therefore admits a nearly fully polarized vector in that random window. Such a vector is a superposition of eigenstates, so this is fully compatible with the strong *diagonal* ETH proposition.

The construction also explains why a small residual, or a perturbation small in normalized Hilbert–Schmidt norm, does not give a counterexample made of exact eigenstates. The residual scale $N^{-1/2}$ is much larger than the exponentially small many-body level spacing.

### Source scope

The parity-sector global law used above is stated in the supplied [Benigni–Cipolloni source](../input/arxiv-2608.03771v3/source/main.tex), introduction and the parity-sector local-law/counting result. No microscopic spacing estimate is required in this proof; the reference to level spacing explains the failed inference and is not used as a theorem.

## Sharp quadratic control

Consider instead

$$
H_N^{(2)}=\binom N2^{-1/2}\sum_{a<b}J_{ab}\,i\gamma_a\gamma_b.
$$

Define $\Delta_{N,1}^{(2)}$ using the same positive-parity central band and one-mode trace-norm discrepancy as in the question. The following strengthening of the problem statement's diagnostic holds:

$$
\Delta_{N,1}^{(2)}\xrightarrow{\Pr}\frac12.
$$

In particular central-band one-mode thermalization fails with probability tending to one, not merely with probability bounded away from zero.

### Polarization optimization

Let $A$ be the real antisymmetric matrix with $A_{ab}=J_{ab}$ for $a<b$. Choose its canonical form

$$
O^TAO=\bigoplus_{j=1}^{n}
\begin{pmatrix}0&\lambda_j\\-\lambda_j&0\end{pmatrix},
\qquad\lambda_j>0,
$$

and put $a_j=\lambda_j/\sqrt{\binom N2}$. Orthogonal invariance allows $O$ to be Haar, independently of the singular values, with the redundant within-plane rotations randomized. The normal-mode occupation signs $s_j\in\{\pm1\}$ give exact eigenstates with

$$
E(s)=\sum_j a_js_j,
\qquad
\langle Z_1\rangle_s=-\sum_j b_js_j,
\qquad
b_j=O_{1,2j-1}O_{2,2j}-O_{1,2j}O_{2,2j-1}.
$$

The unconstrained maximum polarization is $S_N=\sum_j|b_j|$, achieved at $s_j^*=-\operatorname{sgn}(b_j)$. If $g,h$ are independent standard Gaussian vectors in $\mathbb R^N$, the first two Haar rows can be generated by Gram–Schmidt. Their block determinants satisfy the exact identity

$$
S_N=
\frac{\sum_{j=1}^{n}|g_{2j-1}h_{2j}-g_{2j}h_{2j-1}|}
{\|g\|\,\|h-(g\cdot h)g/\|g\|^2\|}.
$$

The determinants in the numerator are independent and identically distributed with mean absolute value $1$. To see the mean, condition on the first two-dimensional Gaussian vector: the determinant is normal with standard deviation equal to that vector's Euclidean norm, so its mean absolute value is $\sqrt{2/\pi}\,\mathbb E\chi_2=1$. The strong law and norm concentration give $S_N\to1/2$ in probability. The usual Gaussian maximum estimate in this same representation gives

$$
\max_j|b_j|=O_{\Pr}(\log N/N).
$$

### Energy correction at negligible polarization cost

The signs of $b_j$ are independent symmetric signs, conditionally on the absolute values and the singular values. Indeed independently reflecting one column in any canonical pair preserves Haar law, reverses exactly that $b_j$, and leaves all $|b_\ell|$ unchanged. Hence

$$
\mathbb E_O[E(s^*)^2\mid(\lambda_j)_j]
=\sum_j a_j^2,
\qquad
\sum_j a_j^2
=\binom N2^{-1}\sum_{a<b}J_{ab}^2
\xrightarrow{\Pr}1.
$$

Thus $E(s^*)=O_{\Pr}(1)$. Also $\max_j a_j=O_{\Pr}(N^{-1/2})$. An elementary proof of the latter uses a constant-resolution net of the complex unit sphere for $iA$: each fixed unit-vector Rayleigh quotient is a centered real Gaussian of variance at most $1$, and the net has cardinality $\exp(O(N))$. A Gaussian tail bound and the standard Hermitian net estimate give $\|iA\|\leq C\sqrt N$ with probability tending to one exponentially fast for some fixed $C$.

These facts imply that there are constants $c,p>0$ such that at least $pN$ indices obey $a_j\geq c/\sqrt N$, with probability tending to one. For example, on $\sum a_j^2\geq3/4$ and $\max a_j\leq C/\sqrt N$, choose $c$ with $c^2/2<1/4$; the small coefficients contribute at most $c^2/2$, so the remaining count is at least $N/(2C^2)$. Independent signs imply that a positive fraction of this set has each occupation sign, with probability tending to one.

If $E(s^*)>0$, successively flip positive signs from that set until the energy crosses zero; if $E(s^*)<0$, flip negative signs instead. Every flip moves the energy toward zero by at least $2c/\sqrt N$ and at most $2C/\sqrt N$. Available indices number order $N$, while the number required is $O_{\Pr}(\sqrt N)$. The final energy has absolute value at most $2C/\sqrt N$, and the polarization loss is at most

$$
2\,O_{\Pr}(\sqrt N)\max_j|b_j|
=O_{\Pr}(\log N/\sqrt N)=o_{\Pr}(1).
$$

Parity imposes one constraint on the product of normal-mode signs (including the orientation factor of $O$). If it is not satisfied, flip one additional occupation. This changes energy by $O_{\Pr}(N^{-1/2})$ and polarization by $O_{\Pr}(\log N/N)$. The resulting positive-parity exact eigenstate lies in $[-1,1]$ with probability tending to one and has polarization $1/2-o_{\Pr}(1)$.

For a fixed-parity state the one-mode reduced density matrix is diagonal, so its trace-norm discrepancy is exactly $|\langle Z_1\rangle|$. Almost surely no two different occupation configurations have the same energy: a nontrivial signed linear relation between the continuously distributed positive singular values has probability zero. Every exact eigenstate is therefore an occupation state, and its polarization is bounded above by $S_N$. Together with the constructed lower bound, this proves $\Delta_{N,1}^{(2)}\to1/2$ in probability.

## Consequence for the quartic route

Neither degeneracy nor central-band emptiness supplies a viable quartic counterexample. Orthogonal invariance, near-optimal fixed-direction delocalization, and polarized quasimodes all coexist with the sharp quadratic failure above, so they do not isolate the needed interaction mechanism. A quartic proof needs control after exact energy dephasing, at a resolution capable of distinguishing eigenstates; full central-band operator compression cannot provide the required bound.

For completeness, approximate conservation already appears in an exact normalized Hilbert–Schmidt identity. Write $\tau_+(X)=2^{1-n}\operatorname{Tr}_{P_N=+1}X$ and $\|X\|_{2,+}^2=\tau_+(X^\dagger X)$. For $N\geq10$,

$$
\|[H_N,Z_1]\|_{2,+}^2
=\frac4{\binom N4}
\sum_{|A|=4,\ |A\cap\{1,2\}|=1}J_A^2,
\qquad
\mathbb E\|[H_N,Z_1]\|_{2,+}^2
=\frac{32(N-4)}{N(N-1)}.
$$

Here the selected quartic terms anticommute with $Z_1$, the others commute, and distinct quartic monomials are orthogonal in the selected-sector trace because their product has degree at most $8<N$. Duhamel's formula and unitary invariance of the norm imply

$$
1-\operatorname{Re}\tau_+\!\left(e^{itH_N}Z_1e^{-itH_N}Z_1\right)
\leq\frac{t^2}{2}\|[H_N,Z_1]\|_{2,+}^2.
$$

Thus the normalized infinite-temperature local autocorrelation tends to $1$ for every deterministic $t_N=o(\sqrt N)$. This uses the variance-one normalization in the problem and does not contradict ETH: exact energy dephasing is an infinite-time operation, and the relevant limits do not commute.
