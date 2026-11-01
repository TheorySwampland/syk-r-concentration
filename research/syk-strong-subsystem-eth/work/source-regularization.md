# Source regularization and its curvature cost

Status: a positive absolute-curvature bound cannot close the source argument at the natural $N^{-1/2}$ source width. This is proved for the actual quartic ensemble, using its small local commutator and uniform source-odd spectral bound. Source smoothing does give a uniform estimate for signed averaged slopes, but transferring it to the unperturbed exact slope still requires microscopic cancellation. The new derivations have not received independent review.

The [entry](../ENTRY.md) was read in full. The source-response estimate is used at its improved scale $\delta_N=C/N$, supplied by the exact [cubic coefficient bound](cubic-coefficient-norm.md) and recorded in [local-source-spectral-flow.md](local-source-spectral-flow.md).

## Setup

Let $A=i\gamma_1\gamma_2$, $H_t=H+tA$, and let $\lambda_j(t)$ be the ordered positive-parity eigenvalues. On a simple branch, put

$$
a_j(t)=\lambda_j'(t),\qquad
\chi_j(t)=\sum_{k\ne j}
\frac{|A_{jk}(t)|^2}{|\lambda_j(t)-\lambda_k(t)|}.
$$

Define the positive triangular curvature cost

$$
\mathcal C_j(h)=\frac1h\int_{-h}^h(h-|t|)\chi_j(t)\,dt.
$$

The exact slope criterion previously obtained is

$$
|a_j(0)|\le\frac{\delta_N}{2h}+\mathcal C_j(h)
$$

when $|\lambda_j(h)-\lambda_j(-h)|\le\delta_N$. Changing the fixed constant in $\delta_N$ gives the version used in the earlier record.

## A uniform susceptibility lower bound

With probability at least $1-Ce^{-cN}$,

$$
\|[H,A]\|\le\frac K{\sqrt N}
\tag{1}
$$

for a fixed constant $K$. This is the same cubic-operator estimate used in the one-mode removal theorem: only quartics intersecting $\{1,2\}$ in exactly one label contribute, and they form two normalized odd-cubic bath sums with prefactors of order $N^{-1/2}$.

The commutator is unchanged by the source:

$$
[H_t,A]=[H,A].
$$

For every simple eigenstate of every $H_t$, write $w_{jk}=|A_{jk}(t)|^2$. The involution identity and (1) give

$$
m_j:=\sum_{k\ne j}w_{jk}=1-a_j(t)^2,
\qquad
\sum_{k\ne j}w_{jk}(\lambda_j-\lambda_k)^2
\le\frac{K^2}{N}.
$$

Hölder's inequality, applied as

$$
m_j=\sum_{k\ne j}
\left(\frac{w_{jk}}{|\lambda_j-\lambda_k|}\right)^{2/3}
\left(w_{jk}(\lambda_j-\lambda_k)^2\right)^{1/3},
$$

therefore yields the exact useful lower bound

$$
\boxed{\quad
\chi_j(t)\ge
\frac{\sqrt N}{K}\bigl(1-a_j(t)^2\bigr)^{3/2}.
\quad}
\tag{2}
$$

The estimate is simultaneous over source values and eigenstates on the event (1). It is not a replacement of microscopic denominators by a mean spacing: it follows from their exact weighted second moment.

## Failure of positive curvature control at the natural source width

**Proved.** Suppose the source-odd bound

$$
|\lambda_j(t)-\lambda_j(-t)|\le\delta_N
$$

holds for $|t|\le h$, and the branch is simple there. If $\delta_N/h\le1/4$, then on event (1),

$$
\boxed{\quad
\mathcal C_j(h)\ge
\min\left\{\frac1{16},
\frac{(3/4)^{3/2}}{2K}\,h\sqrt N\right\}.
\quad}
\tag{3}
$$

To prove it, let $I_h=[-h/2,h/2]$. Since the triangular weight is at least $1/2$ there,

$$
\int_{I_h}\chi_j(t)\,dt\le2\mathcal C_j(h).
$$

The exact curvature formula gives $|a_j'|\le2\chi_j$, so the total variation of $a_j$ on $I_h$ is at most $4\mathcal C_j(h)$. Its mean on this interval is

$$
\frac1h\int_{-h/2}^{h/2}a_j(t)\,dt
=\frac{\lambda_j(h/2)-\lambda_j(-h/2)}h,
$$

whose absolute value is at most $\delta_N/h\le1/4$. If $\mathcal C_j(h)<1/16$, every value of $a_j$ on $I_h$ therefore has absolute value at most $1/2$. Equation (2) then gives

$$
\mathcal C_j(h)\ge\frac12\int_{I_h}\chi_j(t)\,dt
\ge\frac{(3/4)^{3/2}}{2K}h\sqrt N.
$$

This proves (3).

The improved iid source theorem gives $\delta_N=C/N$ on a common exponentially high-probability event. Hence, at every width $h_N\ge c_0N^{-1/2}$ with fixed $c_0>0$, the positive curvature cost is bounded below by a fixed positive constant for every relevant simple branch. It cannot tend to zero. If the necessary simple-branch interval does not exist, the previous sufficient curvature criterion already lacks its stated hypothesis.

Thus the natural-width secant estimate cannot be converted to exact slopes by discarding the sign of the curvature. This obstruction is compatible with strong ETH: it does not imply that $a_j(0)$ is large.

The full absolute-curvature strategy is not ruled out. Combining (3) with the requirement $\delta_N/h_N\to0$ restricts any remaining attempt of that type to

$$
\boxed{N^{-1}\ll h_N\ll N^{-1/2}.}
$$

The alternative is to retain and estimate the source-odd cancellation in $\lambda_j''(t)-\lambda_j''(-t)$. No such microscopic cancellation bound is established here.

## A stronger susceptibility lower bound at zero source

The independent calculation in [susceptibility-lower-bound.md](susceptibility-lower-bound.md) proves, for any fixed nonzero smooth $0\le f\le1$ supported inside $(-1,1)$,

$$
\frac1D\sum_j f(E_j)^2\chi_j(0)
\ge c_f\sqrt N\log N
$$

with probability tending to one. Its finite-$N$ proof uses an exact Clifford-character inequality and a positive reciprocal-gap kernel; it explicitly subtracts the exact diagonal pole. In particular, the maximum central susceptibility cannot be $O(\sqrt N)$.

This does not disprove the remaining sufficient hypothesis $B_N=o(N)$. Nor does a lower bound at one source point imply persistence throughout a source interval: that would again require microscopic stability. If one uses a uniform upper bound $\chi_j(t)\le B_N$ to estimate the remainder by $h_NB_N$, the lower bound requires $B_N\gtrsim\sqrt N\log N$ and hence a useful choice would have to satisfy $h_N\ll(\sqrt N\log N)^{-1}$. The interval between this scale and $N^{-1}$ is still nonempty.

## What source smoothing actually controls

Let $\rho$ be a smooth even probability density supported in $[-1,1]$, and put $\rho_\sigma(t)=\sigma^{-1}\rho(t/\sigma)$. Ordered eigenvalues are globally one-Lipschitz in $t$, so their derivatives exist almost everywhere even without simplicity on the entire interval. Define the signed regularized slope

$$
\overline a_{j,\sigma}
=\int\rho_\sigma(t)\lambda_j'(t)\,dt.
$$

Integration by parts and oddness of $\rho_\sigma'$ give

$$
\overline a_{j,\sigma}
=-\frac12\int\rho_\sigma'(t)
\bigl(\lambda_j(t)-\lambda_j(-t)\bigr)\,dt.
$$

Therefore, simultaneously for all indices on the source-response event,

$$
\boxed{\quad
\max_j|\overline a_{j,\sigma}|
\le\frac{\|\rho'\|_1}{2}\frac{\delta_N}{\sigma}
=O\!\left(\frac1{N\sigma}\right).
\quad}
\tag{4}
$$

This is a bound for the signed average of slopes. It is not a bound for the average absolute slope or for the probability of a large slope at a randomly chosen source.

For a standard Gaussian source $T=\sigma Z$, the corresponding formula is

$$
\mathbb E_Z\lambda_j'(\sigma Z)
=\frac1{2\sigma}\mathbb E_Z\!\left[
Z\bigl(\lambda_j(\sigma Z)-\lambda_j(-\sigma Z)\bigr)\right].
$$

If the odd-response bound is known on $[-h_0,h_0]$, using $|\lambda_j(t)-\lambda_j(-t)|\le2|t|$ outside that interval gives

$$
\max_j\left|\mathbb E_Z\lambda_j'(\sigma Z)\right|
\le C\frac{\delta_N}{\sigma}
+\mathbb E\left[Z^2\mathbf1_{\{|Z|>h_0/\sigma\}}\right].
\tag{5}
$$

The last term is exponentially small in $h_0^2/\sigma^2$ when $\sigma\to0$.

On a simple branch the exact error in removing the compact regularization is

$$
\overline a_{j,\sigma}-a_j(0)
=\int_0^\sigma
\left(\int_s^\sigma\rho_\sigma(t)\,dt\right)
\bigl(\lambda_j''(s)-\lambda_j''(-s)\bigr)\,ds.
\tag{6}
$$

Thus smoothing changes the kernel of the same source-odd curvature problem. It does not remove that problem. The box density reproduces the symmetric-secant identity exactly.

## Why source randomness cannot be silently transferred to pure SYK

For the bilinear $A=i\gamma_1\gamma_2$, Clifford orthogonality in the selected sector gives

$$
\tau_+(AH)=0
$$

for every pure quartic realization, whereas

$$
\tau_+(A(H+TA))=T.
$$

Consequently, adding any nondegenerate continuous random bilinear source produces a law mutually singular with the pure quartic law, for every finite $N$, even when its width tends to zero. Operator-norm closeness of the matrices does not supply a change-of-measure argument for exact eigenvector slopes.

There is a useful comparison for a quartic observable $A=\Gamma_I$ that is already a coupling direction. A Gaussian source $T\sim N(0,\sigma^2)$ changes the single standardized coupling $J_I$ from variance $1$ to variance $1+M\sigma^2$. This is contiguous to the original one-coordinate Gaussian law when $M\sigma^2$ remains bounded, and converges in total variation when $M\sigma^2\to0$. If $M\sigma^2\to\infty$, the laws are asymptotically singular: a growing interval that still has width $o(\sqrt{M}\sigma)$ has probability tending to one under the original coefficient and zero under the broadened one.

Thus the natural change-of-measure source width is at most order $M^{-1/2}\asymp N^{-2}$. In contrast, (4) or (5) becomes small using the present source theorem only when $\sigma\gg N^{-1}$. These scales do not overlap. Even for an observable already in the quartic coefficient space, Gaussian source averaging at the available useful scale cannot be identified with the original disorder law.

These facts do not prohibit an analytic regularization proof with a separate stability estimate. They identify precisely which stability or microscopic curvature input such a proof would still need.

## Remaining source problem

Uniform ordered source secants now vanish down to widths larger than $N^{-1}$. The positive-curvature replacement fails at widths comparable to or larger than $N^{-1/2}$, and random-source smoothing controls only signed averaged slopes under a different source law. The exact task therefore remains to control source-odd microscopic curvature, or an equivalent unregularized spectral response, without replacing the pure quartic ensemble by a source-randomized one.
