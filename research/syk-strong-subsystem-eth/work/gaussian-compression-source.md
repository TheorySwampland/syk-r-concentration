# Gaussian comparison for a compressed cubic map

Status: a primary-source singular-value theorem has the desired free-model lower bound, but its comparison error is exponentially large for the SYK compression. Small rank-one variances cannot replace that error parameter. An exact CAR example below demonstrates this distinction. This is a theorem-applicability diagnostic, not a counterexample to the independent quartic SYK proposition.

The complete unit entry and input authority statement were read. The source check was performed on 2026-11-02. No independent review has been performed.

## Available theorem

For a rectangular jointly Gaussian matrix $X$, define

$$
\sigma(X)^2=\|\mathbb EX^\dagger X\|\vee\|\mathbb EXX^\dagger\|,
\qquad
\sigma_*(X)^2=\sup_{\|u\|=\|v\|=1}\mathbb E|\langle v,Xu\rangle|^2,
$$

$$
v(X)^2=\|\operatorname{Cov}(\operatorname{vec}X)\|.
$$

Here entry covariance and vectorization use the usual, unnormalized matrix Hilbert–Schmidt norm. Replacing its trace by normalized trace would change the theorem's parameter.

[Bandeira–Boedihardjo–van Handel, *Matrix Concentration Inequalities and Free Probability*, Theorem 3.14 and Lemma 3.15](https://web.math.princeton.edu/~rvan/mconcfree-230228.pdf) imply

$$
\Pr\!\left[
s_{\min}(X)<\sqrt{\lambda_{\min}(\mathbb EX^\dagger X)}
-\sqrt{\|\mathbb EXX^\dagger\|}
-C\sqrt{v(X)\sigma(X)}\,[\log(d+m)]^{3/4}
-C\sigma_*(X)t
\right]\le e^{-t^2}.
$$

The first two terms bound the smallest singular value of the associated free Gaussian model. The error compares the actual correlated matrix with that model. The distinction between $v$ and $\sigma_*$ is essential: $\sigma_*$ controls Gaussian fluctuations, while $v$ controls this comparison bias.

The later [Bandeira–Cipolloni–Schröder–van Handel, *Matrix Concentration Inequalities and Free Probability II*, Theorem 2.2](https://web.math.princeton.edu/~rvan/freeultra251111.pdf) gives two-sided spectral comparison, retaining the same $\sqrt{v\sigma}$ parameter. The [Brailovskaya–van Handel universality theorem, Theorem 3.16](https://web.math.princeton.edu/~rvan/tuniv240625.pdf), extends singular-value comparison to independent matrix sums; it does not remove this Gaussian covariance requirement.

## The SYK parameter obstruction

Let $r=\binom L3$, let $d=2^{L/2-1}$ be a bath parity-sector dimension, and normalize the complex cubic map as

$$
C=\frac1{\sqrt r}\sum_{|T|=3}z_T\Gamma_T,
\qquad \mathbb E|z_T|^2=1.
$$

Fix a projection $P$, independent of the cubic coefficients, with rank $R$. Regard $X=CP$ as a $d\times R$ matrix by choosing an isometry from $\mathbb C^R$ onto $\operatorname{ran}P$. Then

$$
\mathbb EX^\dagger X=I_R,
\qquad
\mathbb EXX^\dagger=\Sigma_3(P),
\qquad
\sigma(X)=1,
$$

because the cubic conjugation channel is positive and unital. The coefficient estimate already established in [cubic-frame-concentration.md](cubic-frame-concentration.md) gives $\sigma_*(X)^2\le C L^{-3/2}$.

Nevertheless,

$$
\boxed{\qquad v(X)^2\ge\frac Rr.\qquad}
$$

Indeed, the entry-covariance matrix has trace

$$
\operatorname{Tr}\operatorname{Cov}(\operatorname{vec}X)
=\mathbb E\|X\|_{\mathrm{HS}}^2=R,
$$

and rank at most $r$, since $X$ uses only $r$ complex Gaussian coefficients. Its largest eigenvalue is at least its trace divided by its rank. Equivalently, each coefficient matrix $\Gamma_TP/\sqrt r$ has squared unnormalized Hilbert–Schmidt norm $R/r$.

For a hypothesized resonant bath window with $R\asymp d/\sqrt L$, the comparison error is therefore at least a constant multiple of

$$
\left(\frac Rr\right)^{1/4}[\log(d+R)]^{3/4}
\asymp d^{1/4}L^{-1/8}.
$$

It diverges exponentially. This calculation is conditional on the stated window rank; it does not assume a local law proving that rank at scale $L^{-1/2}$. More generally, the covariance-rank obstruction applies to every projection of rank $R$, independently of its origin.

Thus even a new estimate $\|\Sigma_3(P)\|<1$ would not make this available free-comparison theorem effective. The favorable fluctuation scale $\sigma_*\sqrt{\log d}=O(L^{-1/4})$ cannot be substituted for its comparison error.

## Why the small rank-one parameter is insufficient

The first source's Section 8.1 proves that its covariance parameter cannot in general be replaced by $\sigma_*$ in norm estimates. The following independent derivation gives a directly relevant smallest-singular-value diagnostic with a small row covariance as well.

Let $a_1,\ldots,a_r$ be fermionic annihilation operators on $r$ complex modes. With independent standard complex Gaussians $z_j$, define

$$
X=\frac1{\sqrt{r-1}}\sum_{j=1}^r z_j a_j:
\Lambda^{r-1}\mathbb C^r\longrightarrow\Lambda^{r-2}\mathbb C^r.
$$

The input dimension is $r$, and the output dimension is $r(r-1)/2$. The CAR and fixed particle number give

$$
\mathbb EX^\dagger X=I_r,
\qquad
\mathbb EXX^\dagger=\frac2{r-1}I,
\qquad
\sigma_*(X)^2\le\frac1{r-1}.
$$

For the last inequality, use $\|\sum_j c_ja_j\|\le\|c\|_2$ and duality in the coefficient vector. Therefore both $\|\mathbb EXX^\dagger\|$ and $\sigma_*\sqrt{\log(d+r)}$ tend to zero.

Despite this, $X$ has a one-dimensional kernel for every nonzero Gaussian coefficient vector: contraction by that vector annihilates the top exterior power of its orthogonal complement. Consequently,

$$
s_{\min}(X)=0\quad\text{almost surely}.
$$

The nonzero singular values are all $\|z\|_2/\sqrt{r-1}$; the only failure is a coherent direction selected by the Gaussian coefficients. The entry covariance detects it: its nonzero eigenvalues are exactly $1$, since the coefficient matrices $a_j/\sqrt{r-1}$ are orthonormal in the unnormalized Hilbert–Schmidt inner product. Thus $v(X)=1$.

One can also reproduce the polynomial-coefficient, exponential-space scaling by tensoring this example with an identity. Take $r\asymp L^3$ and an identity factor of dimension $n\asymp e^{cL}/r$. The input dimension is then $rn\asymp e^{cL}$, while

$$
\sigma_*\le(r-1)^{-1/2},
\qquad \|\mathbb EXX^\dagger\|=2/(r-1),
$$

remain unchanged, and the kernel has rank fraction $1/r$. Tensor invariance of the stated $\sigma_*$ bound follows directly from $\|\sum_j c_j(a_j\otimes I_n)\|\le\|c\|_2$. This construction is not quartic SYK and is used only to test a proposed general Gaussian theorem.

## Remaining usable direction

The desired lower bound requires information beyond the two covariance norms and the largest rank-one variance. The primary comparison proof allows a refinement through its amplified matrix-alignment parameter (Remark 5.6 of the first source), but no bound for that parameter on the resonant cubic compression has been established here. Its definition involves four interlaced coefficient matrices and arbitrary intermediate unitaries, so it cannot be inferred from the one-step channel norm alone.

A successful argument must therefore retain additional structure linking the quartic bath projection to the cubic coefficient family. The exact covariance formulas remain useful inputs, but neither a generic iid Gordon bound nor the available general Gaussian free-comparison theorem currently supplies the required exceptional-direction control.
