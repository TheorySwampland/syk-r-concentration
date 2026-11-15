# Quantitative cutoff for a buffered Gaussian event

Status: a Gaussian event with a controlled Euclidean buffer admits a smooth cutoff with an explicit small absolute-generator cost. Combined with the degeneracy cutoff, this permits a bounded dephased-moment comparison proved only on that event to be integrated, with its probability and buffer losses retained. The lemma applies quantitatively to the actual cubic-norm event. No required moment-drift comparison or strong-ETH conclusion is proved. This derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The preceding [degeneracy cutoff](ou-degeneracy-cutoff.md) removes one boundary without a size-uniform rate. The present question concerns the distinct boundary of a typical-disorder restriction. Small failure probability alone is not sufficient for the conclusion below; the buffer is part of the hypothesis.

## A finite-dimensional Gaussian lemma

Let $\gamma_M$ be standard Gaussian measure on $\mathbb R^M$, with $\mathcal L=\Delta-x\cdot\nabla$. Let $B$ be closed, let $r>0$, and write

$$
B^{(r)}=\{x:\operatorname{dist}(x,B)\le r\},
\qquad p=\gamma_M(B^{(r)}).
$$

Choose $R\ge\max(1,\sqrt M)$, set $q=\gamma_M(\{|x|\ge R\})$, and put

$$
t=\min\left\{\frac14,\frac{r^2}{128M},\frac r{16R}\right\}.
\tag{1}
$$

There is a universal constant $C$ and a function $\chi\in C_c^\infty(\mathbb R^M\setminus B)$ such that

$$
\boxed{
0\le\chi\le1,\qquad
\mathbb E(1-\chi)\le C(p+q),\qquad
\mathbb E|\nabla\chi|^2\le C\left(\frac p t+\frac q{R^2}\right),\qquad
\mathbb E|\mathcal L\chi|\le C\left(\frac{\sqrt p}t+q\right).
}
\tag{2}
$$

The constants do not depend on the geometry or number of components of $B$.

### Semigroup smoothing and saturation

Let $f=\mathbf1_{B^{(r)}}$ and $w=P_tf$, where

$$
P_tf(x)=\mathbb E_Z f(e^{-t}x+\sqrt{1-e^{-2t}}Z).
$$

Then $0\le w\le1$, $\mathbb Ew=p$, and $w$ is smooth. If $x\in B$ and $|x|\le2R$, then on $|Z|\le2\sqrt M$,

$$
|e^{-t}x+\sqrt{1-e^{-2t}}Z-x|
\le2tR+2\sqrt{2tM}<r.
$$

The definitions in (1) ensure this strict inequality. Markov's inequality gives $\Pr(|Z|\le2\sqrt M)\ge3/4$, so $w(x)\ge3/4$ on that part of $B$.

Choose one fixed smooth saturation $g:[0,1]\to[0,1]$ which is zero near zero and one on $[1/2,1]$. Its first two derivatives are bounded, and $g(u)\le Cu$. Set $v=g(w)$. Thus $v=1$ on a neighborhood of $B\cap\overline B_{2R}$, where continuity supplies the neighborhood.

The Gaussian Hermite expansion gives the dimension-independent estimates

$$
\|\mathcal LP_tf\|_2\le\frac C t\|f\|_2=\frac{C\sqrt p}t,
\qquad
\mathbb E|\nabla P_tf|^2\le\frac C t\|f\|_2^2=\frac{Cp}t.
\tag{3}
$$

Indeed the chaos-degree-$k$ multipliers are $ke^{-kt}$ for the first inequality and $ke^{-2kt}$ for the squared gradient. The chain rule therefore yields

$$
\mathbb Ev\le Cp,\qquad
\mathbb E|\nabla v|^2\le Cp/t,\qquad
\mathbb E|\mathcal Lv|\le C(\sqrt p+p)/t.
\tag{4}
$$

Let $\theta_R$ be a smooth radial cutoff equal to one on $B_R$ and zero outside $B_{2R}$. Choose it with $|\nabla\theta_R|\le C/R$ and $|\mathcal L\theta_R|\le C(1+M/R^2)$ on its annular derivative support. The latter is at most a universal constant because $R\ge\sqrt M$. Put $\chi=\theta_R(1-v)$. It has compact support disjoint from $B$.

The deficit and gradient bounds in (2) follow from (4) and the radial tail $q$. For the generator use

$$
\mathcal L\chi=(1-v)\mathcal L\theta_R-\theta_R\mathcal Lv-2\nabla\theta_R\cdot\nabla v.
$$

The cross term has absolute integral at most $C\sqrt{qp/t}/R$, which is absorbed into $C(q+\sqrt p/t)$ by Cauchy–Schwarz and $p,t\le1$. Equations (3)–(4) prove (2). No regularity of the boundary of $B$ is used.

## Integration of a comparison on the good event

Return to the actual quartic coefficient space, and let $\mathcal Z$ be its degeneracy set. Suppose $\Phi$ is smooth on $\mathbb R^M\setminus\mathcal Z$, with $0\le\Phi\le1$. Assume a local-generator comparison holds on $B^c\setminus\mathcal Z$:

$$
\mathcal L\Phi\le-\kappa\Phi+h,
\qquad \kappa>0,\qquad h\ge0,\quad h\in L^1(\gamma_M).
\tag{5}
$$

Use the cutoff $\chi$ above and the degeneracy cutoffs $\zeta_k$ from [ou-degeneracy-cutoff.md](ou-degeneracy-cutoff.md). Twice integrating by parts on the support of $\chi\zeta_k$ gives

$$
\mathbb E[\chi\zeta_k\mathcal L\Phi]
=\mathbb E[\Phi\mathcal L(\chi\zeta_k)]
\longrightarrow\mathbb E[\Phi\mathcal L\chi].
\tag{6}
$$

The term containing $\mathcal L\zeta_k$ vanishes in absolute integral, the cross-gradient term vanishes by the energy bound and Cauchy–Schwarz, and the remaining term converges by dominated convergence. No gradient or inverse-gap integrability of $\Phi$ is required. Combining (5)–(6) yields

$$
\boxed{
\mathbb E\Phi
\le \frac{\mathbb E(\chi h)}\kappa
+C(p+q)
+\frac C\kappa\left(\frac{\sqrt p}t+q\right).
}
\tag{7}
$$

This is a quantitative control of the typical-event boundary, conditional on the actual comparison (5). If $\Phi=D^{-1}\sum_j f(E_j)a_j^{2s}$, with smooth $0\le f\le1$ equal to one on the target band, then

$$
\Pr\left[\max_{|E_j|\le1}|a_j|>\epsilon\right]
\le D\epsilon^{-2s}\mathbb E\Phi.
\tag{8}
$$

The smooth energy weight avoids a new hard band-selector boundary. A finite local-observable union gives the corresponding subsystem criterion. Neither the comparison (5) nor a forcing term small enough for (8) is asserted here.

## Actual cubic norm event

The [cubic norm theorem](cubic-coupling.md) gives, for the two normalized Hermitian cavity cubics $X,Y$ on $L=N-2$ bath Majoranas,

$$
\mathbb E\|X\|,\mathbb E\|Y\|\le c_0,
\qquad c_0=\sqrt{7+6\sqrt2},
\qquad
\Pr(\|X\|>c_0+u)\le e^{-(L-2)u^2/2},
\tag{9}
$$

and each norm is $(L-2)^{-1/2}$-Lipschitz in its standardized Gaussian coefficient block. They are disjoint blocks of the original standardized iid quartic vector, so the same Lipschitz bound holds in its entire ambient coefficient space.

For fixed $u>0$, define

$$
B=\{\max(\|X\|,\|Y\|)\ge c_0+2u\},
\qquad r=u\sqrt{L-2}.
$$

Lipschitz continuity implies

$$
B^{(r)}\subseteq\{\max(\|X\|,\|Y\|)\ge c_0+u\},
\qquad p\le2e^{-(L-2)u^2/2}.
\tag{10}
$$

Only $m=2\binom L3$ independent coefficient coordinates enter this event. Apply the finite-dimensional lemma in those coordinates, take $R=2\sqrt m$, and lift its cutoff to the full coefficient space by making it independent of the other coordinates. The lift is bounded and smooth rather than compactly supported in the full space; multiplying it by the degeneracy cutoffs still justifies (6), since its gradient is square integrable and its generator is integrable. A Gaussian-radius Chernoff bound in this block gives $q\le e^{-cm}$, and (1) gives $t^{-1}=O_u(m/L)=O_u(N^2)$. Consequently there are cutoffs supported in the actual event $\max(\|X\|,\|Y\|)<c_0+2u$ with

$$
\boxed{
\mathbb E(1-\chi)\le C_u e^{-c_uN},
\qquad
\mathbb E|\mathcal L\chi|
\le C_uN^2e^{-(L-2)u^2/4}+C_ue^{-cm}.
}
\tag{11}
$$

Thus this concrete norm restriction has an exponentially small boundary cost with only a polynomial prefactor. Increasing its fixed norm threshold increases the available exponential rate. The same reasoning applies to a finite collection of globally Lipschitz Gaussian norm statistics when their weaker-threshold event supplies (10). The infinite-order Jacobian event or a microscopic-gap event is not automatically covered by this example; its own buffer must be justified.

## Resolution of the boundary issue

The loss $t^{-1}\sqrt p$ is explicit. When $r$ is small relative to $\sqrt M$, it is of order $M\sqrt p/r^2$, up to the drift constraint in (1). An exponentially thin buffer can therefore erase an exponentially small failure probability. A local law or a high-probability event alone does not supply a negligible generator boundary.

The available conclusion is positive for buffered norm restrictions and conditional for a future iid comparison region. It separates the remaining task into the quantitative drift estimate and an explicit probability-versus-buffer calculation. The original exact-eigenstate supremum remains unresolved.
