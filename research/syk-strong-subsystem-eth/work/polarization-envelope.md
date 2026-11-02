# A uniform one-mode polarization ceiling

Status: complete proposed consequence of the positive-density virial theorem and orthogonal invariance, not independently reviewed. It gives a nonzero upper ceiling for the worst exact-eigenstate polarization of a fixed mode. The ceiling is strictly below $1/\sqrt2$, but does not tend to zero; the strong subsystem ETH proposition remains unresolved.

## Result

The [positive-density exclusion](positive-density-virial.md) supplies a fixed constant $0<\rho<1$ such that, with failure at most $Ce^{-cN}$, every exact eigenstate has covariance matrix satisfying

$$
\|\Gamma\|_{\mathrm{op}}\le1,
\qquad
\operatorname{Tr}(\Gamma^{\mathsf T}\Gamma)\le\rho N.
\tag{1}
$$

The first inequality follows from state positivity; the second is the new fractional covariance deficit. Define

$$
\mathsf D(\rho\Vert x)
=\rho\log\frac\rho x+(1-\rho)\log\frac{1-\rho}{1-x},
$$

and, for $0<\epsilon<1$,

$$
x_\rho(\epsilon)
=\frac{\rho+\sqrt{\rho^2+4(1-\rho)\epsilon^2}}2,
$$

$$
\mathcal I_\rho(\epsilon)
=\frac12\left[
\mathsf D(\rho\Vert x_\rho(\epsilon))
-\log\left(1-\frac{\epsilon^2}{x_\rho(\epsilon)}\right)
\right].
\tag{2}
$$

There is a unique $\epsilon_\rho\in(0,1)$ with $\mathcal I_\rho(\epsilon_\rho)=(\log2)/2$. It satisfies

$$
\epsilon_\rho<\frac1{\sqrt2}.
$$

For every fixed $\epsilon>\epsilon_\rho$, the actual quartic ensemble obeys

$$
\boxed{\Pr[\Delta_{N,1}>\epsilon]\longrightarrow0.}
\tag{3}
$$

The same conclusion holds simultaneously for all the $N/2$ fixed Jordan–Wigner modes, or for any deterministic family of $\exp(o(N))$ mode planes. It is not uniform over mode planes chosen after observing the disorder.

Without the positive-density theorem, state positivity and orthogonal invariance alone give the weaker ceiling $1/\sqrt2$. No numerical value for the improvement in (3) is asserted, because the virial constant determining $\rho$ was not optimized.

## Tail for one covariance matrix

Fix a real antisymmetric matrix $\Gamma$ satisfying (1), and draw a Haar orthogonal frame $(u,v)$ of two unit vectors. Since $\Gamma u\perp u$, conditional on $u$,

$$
|u^{\mathsf T}\Gamma v|\ \stackrel d=\ \sqrt X\,|Y|,
\qquad X=\|\Gamma u\|^2,
$$

where $Y$ is one coordinate of a uniform unit vector in dimension $N-1$. Its conditional distribution is independent of $u$. For $0<y<1$, the sphere-coordinate density gives

$$
\Pr(|Y|>y)\le C\sqrt N(1-y^2)^{(N-4)/2}.
\tag{4}
$$

For example, integrate its density proportional to $(1-y^2)^{(N-4)/2}$ over a set of length at most two; the normalizing factor is $O(\sqrt N)$. Only the exponential rate matters below.

### Quadratic-form tail

Let $q_1,\ldots,q_N\in[0,1]$ be the eigenvalues of $\Gamma^{\mathsf T}\Gamma$, with $\sum_iq_i\le\rho N$. Write $u=g/\|g\|$ for independent standard real Gaussian coordinates. For $x>\rho$ and $0<t<[2(1-x)]^{-1}$,

$$
\begin{aligned}
\Pr(X\ge x)
&=\Pr\left(\sum_i(q_i-x)g_i^2\ge0\right)\\
&\le\prod_i[1-2t(q_i-x)]^{-1/2}\\
&\le\left[(1-2t(1-x))^\rho(1+2tx)^{1-\rho}\right]^{-N/2}.
\end{aligned}
$$

The last step uses convexity of $q\mapsto-\log(1-2t(q-x))$: its chord between zero and one dominates it, and the chord slope is positive. Choosing

$$
t=\frac{x-\rho}{2x(1-x)}
$$

proves the exact uniform bound

$$
\boxed{\Pr(X\ge x)\le
\exp\left[-\frac N2\mathsf D(\rho\Vert x)\right],\qquad x>\rho.}
\tag{5}
$$

For $x\le\rho$, the bound one is sufficient.

### Combining the two fluctuations

Equations (4)–(5) imply, uniformly over all matrices obeying (1),

$$
\limsup_{N\to\infty}\frac1N
\log\Pr(|u^{\mathsf T}\Gamma v|>\epsilon)
\le-\frac12\inf_{x\in[\max(\rho,\epsilon^2),1]}
\left[\mathsf D(\rho\Vert x)
-\log(1-\epsilon^2/x)\right].
\tag{6}
$$

One way to justify the uniform exponential bound is to partition the possible values of $X$ into intervals of fixed small length. In each interval use (5) at its lower endpoint and (4) at its upper endpoint, with threshold $\epsilon/\sqrt X$. Values below $\rho$ have their best cap bound at $\rho$, so need no separate minimizer. Sum the finitely many interval bounds, first let $N\to\infty$, and then shrink the interval length. The objective diverges at the relevant boundary $x=\epsilon^2$ and at $x=1$ when $\rho<1$, so this passage preserves the interior minimum. Polynomial sphere prefactors contribute $o(N)$ to the logarithm.

Differentiating the objective at an interior minimum gives

$$
x^2-\rho x-(1-\rho)\epsilon^2=0.
$$

Its positive root is precisely $x_\rho(\epsilon)$, which lies strictly between $\max(\rho,\epsilon^2)$ and one. Thus the right side of (6) is $-\mathcal I_\rho(\epsilon)$.

This rate is attained at the level of a single covariance matrix by taking $\Gamma$ to have approximately $\rho N/2$ unit canonical blocks and the remaining blocks zero. Then $X$ has the corresponding beta distribution; its large-deviation cost is $\mathsf D(\rho\Vert x)/2$, and the independent sphere coordinate gives the second term. No assertion that exponentially many such extremizing covariances occur in the SYK eigenbasis is needed or made.

## Union over the actual eigenstate family

The selected positive-parity spectrum is almost surely simple. Condition on a quartic realization on the event (1), and independently conjugate it by a Haar spin rotation from $SO(N)$. This preserves both the parity sector and the spectrum, and preserves the Gaussian quartic law. Its finite covariance family rotates as $\Gamma_j\mapsto R\Gamma_jR^{\mathsf T}$.

There are at most $D_N=2^{N/2-1}$ eigenstates in the sector. For every fixed $\epsilon$ with $\mathcal I_\rho(\epsilon)>(\log2)/2$, (6) and a union bound give

$$
\Pr_R\left[
\max_j|(R\Gamma_jR^{\mathsf T})_{12}|>\epsilon
\ \middle|\ H\right]
\le\exp\left[-N\left(\mathcal I_\rho(\epsilon)
-\frac{\log2}{2}-o(1)\right)\right].
\tag{7}
$$

The $o(1)$ is uniform in the conditioned family. Remove the conditioning, add the exponentially small failure of (1), and use rotation invariance. For a parity eigenstate the first-mode discrepancy is exactly $|\Gamma_{12}|$. Finally add the probability of an empty central band, which tends to zero by the supplied sector global law. This proves (3), with the empty-band convention in the original problem retained.

A deterministic family of $\exp(o(N))$ tested mode planes only adds $o(N)$ to the union-bound exponent. This includes the original fixed tensor-mode family, but does not include the continuum of disorder-optimized planes.

## Size and limit of the ceiling

For $\rho=1$, $X\le1$ alone gives the rate

$$
\mathcal I_1(\epsilon)=-\frac12\log(1-\epsilon^2),
$$

whose union threshold is $1/\sqrt2$. For every fixed $\rho<1$, the objective in (6) has its minimum at $x<1$, and its value is strictly larger than $-\log(1-\epsilon^2)$. Hence $\mathcal I_\rho(\epsilon)>\mathcal I_1(\epsilon)$ for every $\epsilon>0$, proving $\epsilon_\rho<1/\sqrt2$.

The function $\mathcal I_\rho$ is continuous and strictly increasing from zero to infinity, so the threshold in (2) is unique. One can also see why this route cannot establish ETH even if the covariance-density upper bound were improved arbitrarily far: as $\rho\downarrow0$,

$$
x_\rho(\epsilon)\longrightarrow\epsilon,
\qquad
\mathcal I_\rho(\epsilon)\longrightarrow-\log(1-\epsilon).
$$

The resulting threshold is $1-2^{-1/2}>0$, matching the rank-two obstruction in [orientation-criterion.md](orientation-criterion.md). A bound on covariance size and an exponential union alone therefore leave a nonzero polarization ceiling. Suppression to zero still requires information on eigenstate covariance geometry, exceptional-state counts, or the exact energy-diagonal equation beyond the global deficit.
