# Generating function

Date: 2026-11-15. The entry was reread in full before this continuation. This note gives an exact finite-dimensional determinant-ratio integral, identifies a concrete obstruction to controlling its nonlinear terms by the previously proved quadratic mode sum, and derives the correct macroscopic reference equation. The microscopic Sine$_2$ limit remains unproved.

## Exact integral

Write $H=M^{-1/2}\sum_{a}J_aA_a$ on the positive-parity block, with $M=\binom N4$, $D=2^{N/2-1}$, and Hermitian quartic involutions $A_a$. Fix a finite number $r$ of source channels. For each channel choose $\sigma_\ell\in\{+1,-1\}$ and a denominator spectral parameter $z_\ell$ with $\sigma_\ell\operatorname{Im}z_\ell>0$. Define

\[
Z_N(h;z)=\mathbb E\prod_{\ell=1}^r
\frac{\det(z_\ell+h_\ell-H)}{\det(z_\ell-H)}.
\tag{1}
\]

There is no restriction on the complex numerator sources $h_\ell$. They enter a polynomial. For every fixed $N$, all denominators in (1) stay away from zero and Gaussian integration in the finitely many $J_a$ is well defined.

Introduce bosons $b_\ell\in\mathbb C^D$ and independent Grassmann variables $\chi_\ell,\bar\chi_\ell$. Normalize the bosonic measure by $db_\ell=\prod_jd\operatorname{Re}b_{\ell j}\,d\operatorname{Im}b_{\ell j}/\pi$, and choose the Berezin orientation so that

\[
\int d\bar\chi\,d\chi\,e^{-\bar\chi B\chi}=\det B.
\]

The elementary bosonic and fermionic Gaussian identities then give

\[
\int db\,e^{i\sigma b^*(z-H)b}
=\det[-i\sigma(z-H)]^{-1},
\]

\[
\int d\bar\chi\,d\chi\,e^{i\sigma\bar\chi(z+h-H)\chi}
=\det[-i\sigma(z+h-H)].
\]

The constant determinant factors cancel channel by channel. Put

\[
U_a=\sum_{\ell=1}^r\sigma_\ell
\left(b_\ell^*A_ab_\ell+\bar\chi_\ell A_a\chi_\ell\right).
\]

Averaging the real Gaussian couplings is exact and yields

\[
\boxed{
Z_N(h;z)=\int\prod_{\ell=1}^r db_\ell\,d\bar\chi_\ell d\chi_\ell\,
\exp\left\{
i\sum_\ell\sigma_\ell\left[z_\ell\|b_\ell\|^2+(z_\ell+h_\ell)\bar\chi_\ell\chi_\ell\right]
-\frac1{2M}\sum_a U_a^2
\right\}.
}
\tag{2}
\]

Equation (2) uses only the original real Gaussian integration and ordinary complex bosonic contours. It requires no replica limit, auxiliary-field contour deformation, saddle-point approximation, or full-unitary invariance.

### Convergence

Let $u_a$ be the ordinary commuting part of $U_a$. It is real, so the body of the averaged interaction has modulus $\exp[-\sum_a u_a^2/(2M)]\le1$. The spectral part contributes

\[
\exp\left[-\sum_\ell |\operatorname{Im}z_\ell|\,\|b_\ell\|^2\right].
\]

Berezin integration means extracting a coefficient of a finite Grassmann polynomial. Every such coefficient is a polynomial in the bosons times the preceding decaying factors. Thus (2) is absolutely integrable coefficient by coefficient for every positive denominator height. Before disorder averaging, the same argument bounds the coefficients by a polynomial in $(J,b)$ times the product of the Gaussian disorder density and bosonic regulator. Fubini and Gaussian averaging are therefore justified without a contour prescription beyond the stated half-plane choice.

At $h=0$, the original determinant ratio is identically one, hence $Z_N(0;z)=1$ exactly. Derivatives in distinct source channels give

\[
\left.\partial_{h_1}\cdots\partial_{h_r}Z_N(h;z)\right|_{h=0}
=\mathbb E\prod_{\ell=1}^r\operatorname{Tr}(z_\ell-H)^{-1}.
\tag{3}
\]

Derivatives of $\log Z_N$ give the corresponding connected correlations. Retarded and advanced parameters are obtained by choosing both signs of $\sigma_\ell$.

## Covariance and Fierz transform

Two different linear maps must be kept separate. The covariance of the random matrix as a vector in Hermitian matrix space is

\[
\mathcal C(X)=\frac1M\sum_a A_a\operatorname{Tr}(A_aX)=\frac DM\mathcal P_4(X),
\]

where $\mathcal P_4$ is orthogonal projection onto the quartic span in normalized Hilbert–Schmidt inner product. Its rank is $M$. The map diagonalized by Clifford degree is instead

\[
\mathcal S(X)=\frac1M\sum_a A_aXA_a.
\]

They correspond to different index arrangements of the same covariance tensor. Positivity of $\mathcal C$ as a quadratic form does not make every eigenvalue $\kappa_p$ of $\mathcal S$ positive.

Take a Hermitian Clifford basis $T_\mu$ of block operators with $D^{-1}\operatorname{Tr}(T_\mu T_\nu)=\delta_{\mu\nu}$ and $\mathcal S(T_\mu)=\kappa_\mu T_\mu$. The exact index identity is

\[
\frac1M\sum_a(A_a)_{ij}(A_a)_{kl}
=\frac1D\sum_\mu\kappa_\mu(T_\mu)_{il}(T_\mu)_{kj}.
\tag{4}
\]

For the commuting part of (2), define the $r\times r$ matrices $(Q_\mu)_{\ell m}=b_\ell^*T_\mu b_m$ and $\Sigma=\operatorname{diag}(\sigma_1,\ldots,\sigma_r)$. Rearranging (4) gives

\[
\frac1M\sum_a u_a^2
=\frac1D\sum_\mu\kappa_\mu\operatorname{Tr}(\Sigma Q_\mu\Sigma Q_\mu).
\tag{5}
\]

The left side is nonnegative. The expression on the right is nonnegative only on the constrained collection of matrices arising from common boson vectors; its individual summands need not be nonnegative. Some $\kappa_\mu$ are negative, and the retarded/advanced metric introduces further indefiniteness. Treating the $Q_\mu$ as independent unrestricted variables discards these constraints.

Decoupling the original $M$ real squares in (2) is always safe, but simply restores the original Gaussian disorder. Decoupling (5) into independent Clifford-mode fields is a separate transformation that needs its own domain and convergence argument before boson integration is interchanged with it. The mode-moment estimates in [collective-mode-sum.md](collective-mode-sum.md) do not provide this argument. General superbosonization formulas, such as the invariant-setting exposition of [Littelmann–Sommers–Zirnbauer](https://arxiv.org/abs/0707.2929), are useful methodology; the required hypotheses and field domains cannot be inferred merely from the diagonalization of $\mathcal S$.

### Retarded/advanced flat direction

Already in (2), a retarded/advanced pair has a large flat locus in its quartic bosonic body. For $\sigma_+=1$, $\sigma_-=-1$, take $b_-=e^{i\theta}b_+$. Then $u_a=0$ for every quartic $a$, at every common amplitude. Therefore the interaction alone gives no coercive bound along this locus. The finite imaginary parts still ensure convergence, but their control weakens as the regulators tend to zero. This observation is not a divergence claim for (2); it prevents a uniform-convexity argument that would ignore the retarded/advanced geometry.

## Nonlinear obstruction

The proved quadratic sum is

\[
\frac1{D^2}\sum_{\mu\ne0}\left(\frac{\kappa_\mu}{1-\kappa_\mu}\right)^2
\sim M^{-1}.
\tag{6}
\]

It does not bound nonlinear contractions of different modes. The companion [nonlinear-obstruction.md](nonlinear-obstruction.md) gives the full derivation and the precise context of the following identities.

Write $\chi(A,B)=(-1)^{|A\cap B|}$ and let $A_1,\ldots,A_r$ be independent uniform quartic subsets. For an external even set $B$ of grade $p$, define

\[
F_r(B)=\mathbb E\left[
\prod_{1\le i<j\le r}\chi(A_i,A_j)
\prod_{i=1}^r\chi(A_i,B)
\right].
\tag{7}
\]

Set $\alpha=\mathbb P(\chi(A_1,A_2)=-1)=16/N+O(N^{-2})$. A union bound on the anticommuting pairs gives

\[
|F_r(B)-\kappa_p^r|\le2\binom r2\alpha.
\tag{8}
\]

For every fixed $r$ and fixed $p$, $F_r(B)\to1$. In particular,

\[
F_2(\varnothing)=\kappa_4=1-2\alpha\longrightarrow1.
\tag{9}
\]

These are strongly correlated signs, rather than independent centered signs. The fixed-order sign average appearing in the linearized nonlinear contraction in equation (45) of [Altland–Bagrets](https://arxiv.org/html/1712.05073) is of this form. Its claimed random-sign suppression does not follow for fixed low external grades. This finding concerns that estimate and approximation, not a refutation of the physical universality prediction.

There is an exact expression for the crossed fourth-moment contraction in mode variables:

\[
\kappa_4=\frac1{D^2}\sum_{\mu,\nu}
\kappa_\mu\kappa_\nu\chi(\mu,\nu),
\qquad
\frac1{D^2}\sum_\mu\kappa_\mu^2=\frac1M.
\tag{10}
\]

The first quantity tends to one while the second tends to zero. Thus even the exact small diagonal second moment cannot control this bilinear contraction. Interacting-mode estimates need the actual index constraints and signs; a scalar estimate of the form (6) is insufficient.

## Correct macroscopic reference

The simplest exact spectral check is the fourth moment. Gaussian Wick contraction gives

\[
\mathbb E\tau(H^4)=2+\frac1{M^2}\sum_{a,b}\tau(A_aA_bA_aA_b)
=2+\kappa_4\longrightarrow3,
\tag{11}
\]

where $\tau=D^{-1}\operatorname{Tr}$. A variance-one semicircle has fourth moment two. Consequently a scalar semicircle saddle with only vanishing corrections cannot approximate the whole one-point theory. This discrepancy is order one even though (6) is small.

There is also an exact equation identifying the appropriate Gaussian macroscopic background. For $z\in\mathbb C_+$ put $G=(H-z)^{-1}$ and $m_N(z)=\mathbb E\tau G$. Differentiation gives $m_N'(z)=\mathbb E\tau G^2$. Gaussian integration by parts in each coupling gives

\[
1+zm_N(z)=-\frac1M\sum_a\mathbb E\tau(A_aGA_aG)
=-\mathbb E\tau[\mathcal S(G)G].
\tag{12}
\]

Since

\[
\tau[A_a,G]^2=2\tau(A_aGA_aG)-2\tau G^2,
\]

equation (12) becomes

\[
\boxed{\quad m_N'(z)+zm_N(z)+1
=-\frac1{2M}\sum_a\mathbb E\tau[A_a,G]^2.\quad}
\tag{13}
\]

The commutator square on the right is an algebraic square, not a positive square; the following estimate uses its absolute value. With $\eta=\operatorname{Im}z$,

\[
[A_a,G]=-G[A_a,H]G,
\qquad \|G\|\le\eta^{-1},
\]

and Gaussian trace orthogonality gives

\[
\mathbb E\tau([A_a,H]^*[A_a,H])=4\alpha.
\]

Therefore

\[
\left|m_N'(z)+zm_N(z)+1\right|\le2\alpha\eta^{-4}.
\tag{14}
\]

For any fixed positive smoothing height, the residual tends to zero. The limiting equation $m'+zm+1=0$, with the Stieltjes normalization, is the equation of the standard Gaussian density. This is consistent with the more refined differential-equation approach in the supplied [local-law source](../input/arxiv-2608.03771v3/source/main.tex).

Equation (13) also explains why scalarization is the wrong macroscopic closure. Replacing $\mathcal S(G)$ by $m_NI$ leads to a quadratic semicircle equation. Replacing it by $G$ gives the Gaussian differential equation and is consistent with the near-commutativity of fixed-degree quartic interactions. The exact commutator remainder specifies what such a replacement costs.

## Route after this obstruction

A plausible reorganization would first retain or resum the order-one contractions responsible for the Gaussian one-point profile, then estimate the remaining retarded/advanced coupling around that background. Equation (13) supplies an exact identity that any such reorganization must preserve. The companion nonlinear calculation shows why a fixed-order expansion justified only by random-sign suppression cannot perform the required resummation.

No bound presently controls the resummed determinant-ratio integral uniformly when $\eta$ and the source separation are of order $D^{-1}$. The elementary bound (14) grows as $\alpha D^4$ there. The finite-$N$ convergence proof for (2) also contains no uniform microscopic estimate. Moreover, a full point-process conclusion would require all relevant local counting statistics or an applicable characterization theorem, not only the two-point function generated by two source channels.

The precise progress is therefore an exact, convergent generating function and a proved obstruction to the proposed small nonlinear correction argument. The Gaussian-reference identity gives a better constrained next formulation; it is not yet a controlled microscopic resummation.
