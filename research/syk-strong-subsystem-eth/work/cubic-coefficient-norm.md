# A sharper cubic Clifford coefficient bound

Status: complete elementary derivation and its Gaussian consequences, not independently reviewed. The cubic-specific bound improves the previously used general odd-degree reduced-density-matrix estimate. It strengthens the source response and sparse coherent-state concentration, but does not restore the false uniform resonant-window invertibility claim.

The later [conditional observability calculation](conditional-observability.md) sharpens the independent-basis intensity error further to $O(N^{-1})$ by using the exact degree-two Gaussian variance, rather than the Lipschitz bound alone. Its sparse-support consequence is recorded below.

## Exact square identity

Let $\gamma_1,\ldots,\gamma_d$ be Hermitian Majoranas, $d\ge3$, and write a Hermitian cubic with real coefficients as

$$
Q=\sum_{|S|=3}c_S\Gamma_S,
\qquad \Gamma_S=i\gamma_{s_1}\gamma_{s_2}\gamma_{s_3},
\qquad |c|^2=\sum_Sc_S^2.
$$

An overall sign convention on the cubic monomials is immaterial. Define the Hermitian quadratic contractions

$$
D_i=\frac12\{\gamma_i,Q\}.
$$

Only supports containing $i$ contribute, and $D_i$ uses the other $d-1$ Majoranas. If $c^{(i)}$ denotes its quadratic coefficient vector, then

$$
\sum_i|c^{(i)}|^2=3|c|^2.
\tag{1}
$$

The following operator identity is exact:

$$
\boxed{\sum_{i=1}^dD_i^2=Q^2+2|c|^2I.}
\tag{2}
$$

To see it, cubic monomials with support intersection size zero or two anticommute, so their symmetrized contribution to $Q^2$ vanishes. A diagonal pair has intersection size three and contributes $c_S^2I$ to $Q^2$ and $3c_S^2I$ to the sum on the left. A distinct pair with intersection size one commutes. Its common index $i$ is the only contribution to the left; each cubic commutes with $\gamma_i$, so

$$
(\gamma_i\Gamma_S)(\gamma_i\Gamma_T)=\Gamma_S\Gamma_T.
$$

Thus every off-diagonal surviving term agrees on the two sides. This proves (2) without an expectation or a state assumption.

## Optimal power of the dimension

A Hermitian quadratic on $d-1$ Majoranas can be put in canonical form

$$
D_i=\sum_{a=1}^{k_d}\sigma_{i,a}\,i\eta_{2a-1}\eta_{2a},
\qquad k_d=\left\lfloor\frac{d-1}{2}\right\rfloor.
$$

Its commuting summands give

$$
\|D_i\|^2\le\left(\sum_a|\sigma_{i,a}|\right)^2
\le k_d\sum_a\sigma_{i,a}^2
=k_d|c^{(i)}|^2.
$$

Combining this with the positive identity (2) and (1) proves

$$
\boxed{\|Q\|^2\le(3k_d-2)|c|^2.}
\tag{3}
$$

In particular, the coefficient-to-operator norm is $O(\sqrt d)$, rather than the $O(d^{3/4})$ bound obtained by applying a general odd-degree estimate.

The power $\sqrt d$ cannot be improved uniformly in the coefficients. Take $k=\lfloor(d-1)/2\rfloor$ mutually commuting cubics with one common Majorana,

$$
Q=i\gamma_1\sum_{a=1}^k\gamma_{2a}\gamma_{2a+1}.
$$

The quadratic factor has operator norm $k$, and multiplication by $\gamma_1$ preserves that norm. Its cubic coefficient norm is $\sqrt k$. Thus the ratio is $\sqrt k$. No optimal constant in (3) is claimed.

For complex coefficients, split real and imaginary parts. The triangle inequality and Cauchy–Schwarz give

$$
\left\|\sum_Sz_S\Gamma_S\right\|^2
\le2(3k_d-2)\sum_S|z_S|^2.
\tag{4}
$$

By duality, every pair of unit spinors, with no independence assumption, satisfies

$$
\boxed{\sum_{|S|=3}|\langle v,\Gamma_Su\rangle|^2
\le2(3k_d-2)=O(d).}
\tag{5}
$$

These estimates apply to any representation of the Majorana algebra and to parity-to-opposite-parity blocks. Restricting the support family only improves the bound.

## Normalized Gaussian cubic map

On $L$ bath Majoranas let $M_3=\binom L3$ and

$$
Q_x=M_3^{-1/2}\sum_Sg_{x,S}\Gamma_S,
\quad Q_y=M_3^{-1/2}\sum_Sg_{y,S}\Gamma_S,
\quad C=\frac{Q_x+iQ_y}{\sqrt2},
$$

with independent real standard Gaussian coefficient families. For the combined real coefficient vector $\xi=(g_x,g_y)$, (3) implies

$$
\boxed{
\|C(\xi)-C(\xi')\|
\le\sqrt{\frac{3k_L-2}{M_3}}\,|\xi-\xi'|
\le\frac{C_0}{L}|\xi-\xi'|.
}
\tag{6}
$$

The factor $1/\sqrt2$ in the complex combination cancels the Cauchy–Schwarz factor from its two real coefficient vectors. Both $\|Cu\|$ for a fixed unit vector and $s_{\min}(C|_{\operatorname{Ran}P})$ for a fixed nonzero projection are therefore $C_0/L$-Lipschitz. Gaussian concentration gives conditional tails

$$
\Pr_\xi(|f-\mathbb E_\xi f|>t)
\le2e^{-cL^2t^2}.
\tag{7}
$$

The projection or vector may depend on an independent quartic bath and quadratic cavity term; the estimate is conditional on them. It cannot be applied after selecting a vector using the cubic coefficients.

The conditional covariance satisfies $\mathbb E_\xi C^\dagger C=I$. With $f=\|Cu\|$, Gaussian Poincaré gives $\operatorname{Var}f\le C/L^2$, and hence

$$
\sqrt{1-C/L^2}\le\mathbb E f\le1.
$$

Thus for $0<\delta<1$ and sufficiently large $L$ depending on $\delta$,

$$
\Pr\left(\left|\|Cu\|^2-1\right|>\delta\right)
\le2e^{-c\delta^2L^2}.
\tag{8}
$$

## Uniform basis and sparse coherent direction

Condition on any orthonormal basis $\{e_j\}_{j=1}^{d_L}$ independent of the cubic draw, with $d_L\le2^{L/2}$. Applying (7) to its exponentially many vectors gives, with failure at most $Ce^{-cL}$,

$$
\boxed{\max_j|\|Ce_j\|^2-1|\le CL^{-1/2}.}
\tag{9}
$$

For the actual cavity, both diagonal bath eigenbases are independent of the cubic coupling, so a finite union gives (9) simultaneously in both directions. Multiplying by the physical variance $v_N$ improves the relative total-coupling error in [cubic-frame-concentration.md](cubic-frame-concentration.md) from $O(N^{-1/4})$ to $O(N^{-1/2})$.

For every fixed $0<\delta<1$, there is $c_\delta>0$ such that, with failure at most $Ce^{-c\delta^2L^2}$,

$$
\boxed{
(1-\delta)\|u\|^2\le\|Cu\|^2\le(1+\delta)\|u\|^2
}
\tag{10}
$$

simultaneously for all vectors supported on at most $\lfloor c_\delta L\rfloor$ coordinates of that independent basis. One can take $c_\delta=c\delta^2$ for a sufficiently small absolute $c$.

For completeness, for a fixed support of size $r$ choose a $1/4$-net of its complex unit sphere, with at most $9^{2r}$ elements. Apply (8) at error $\delta/2$. The Hermitian quadratic-form net bound then gives $\|C_S^\dagger C_S-I\|\le\delta$ on that support. The logarithm of the total number of supports and net points is at most

$$
\log\binom{d_L}{r}+2r\log9\le C rL.
$$

For $r\le c\delta^2L$, this is absorbed by the exponent in (8). Smaller supports can be included in a support of size $r$. This proves (10) without a net on an exponentially dimensional resonant window and without conditioning on cubic-dependent vectors.

This extends the sparse-superposition exclusion in [resonant-exception.md](resonant-exception.md) from order $\sqrt N$ bath eigenvectors to order $N$. The near-dark directions in [resonant-kernel-obstruction.md](resonant-kernel-obstruction.md) and [quasimode-multiplicity.md](quasimode-multiplicity.md) remain compatible with it: their coherent support can be much larger.

### Variance refinement

The exact covariance decomposition in [conditional-observability.md](conditional-observability.md) gives, uniformly for every independent unit vector,

$$
\Pr\left[|\|Cu\|^2-1|>
C\left(\sqrt{x/L^3}+x/L^2\right)\right]\le2e^{-x}.
$$

The same support/net argument, now taking $x=K rL$ with sufficiently large fixed $K$, proves

$$
\|C_S^\dagger C_S-I\|
\le\frac{C(\sqrt r+r)}L\le\frac{C' r}L
$$

simultaneously for every support of size at most $r$, for $1\le r\le cL$, with failure at most $Ce^{-crL}$. A union over these integer values of $r$ retains failure $Ce^{-cL}$. Thus the independent-basis error improves from (9) to $O(L^{-1})$, and the uniform sparse distortion can be taken $O(r/L)$. The support-size power in (10) remains linear in $L$.

## Improved local-source scale

For the incident quartic block from [local-source-spectral-flow.md](local-source-spectral-flow.md), coefficient differences factor as a fixed phase times $\gamma_r$ times a real Hermitian cubic on the other $N-1$ Majoranas, divided by $\sqrt{\binom N4}$. Equation (3) therefore gives

$$
\operatorname{Lip}_g(H_r)\le CN^{-3/2}.
$$

Conditional antiunitary symmetry still centers the source-odd ordered response. The same union over $D_N=e^{O(N)}$ eigenvalues and a polynomial source grid now proves, for every fixed source interval and fixed nontrivial even local Clifford observable,

$$
\boxed{
\sup_{|t|\le h_0}\max_j
|\lambda_j(H+tA)-\lambda_j(H-tA)|\le\frac CN
}
\tag{11}
$$

with failure at most $Ce^{-cN}$. All symmetric secant slopes at $h\asymp N^{-1/2}$ are consequently $O(N^{-1/2})$. Slopes at zero still require the source-curvature remainder. The sharper coefficient bound improves a quantitative input; it does not justify differentiating a uniform spectral error through microscopic avoided crossings.
