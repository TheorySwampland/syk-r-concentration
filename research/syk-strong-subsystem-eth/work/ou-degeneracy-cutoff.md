# Gaussian diffusion cutoff at spectral degeneracy

Status: the proved codimension-two bound permits smooth cutoffs whose Gaussian generator has vanishing absolute integral. They remove the degeneracy boundary from the cutoff mean drift of every bounded observable smooth on the simple-spectrum locus. They also prove that coefficient Ornstein–Uhlenbeck paths never hit a degeneracy when started outside it. No integrability of squared inverse gaps or separate positive dephased-current terms is assumed or inferred. The derivation has not received independent review.

The [entry](../ENTRY.md) was reread in full. The geometric input is [global-degeneracy-curvature.md](global-degeneracy-curvature.md): for each fixed $N=8k+2$, the closed real algebraic degeneracy set $\mathcal Z\subset\mathbb R^M$, $M=\binom N4$, has dimension at most $M-2$. Everything below is at fixed finite $N$; no size-uniform cutoff rate is claimed.

The companion [buffered Gaussian-event theorem](buffered-gaussian-cutoff.md) handles a distinct typical-event restriction with an explicit probability-versus-buffer cost. It combines with these degeneracy cutoffs without requiring inverse-gap integrability; it does not eliminate the need to prove the quantitative moment comparison on that event.

Write $\gamma_M$ for standardized Gaussian measure and

$$
\mathcal L=\Delta-J\cdot\nabla,
\qquad
\mathcal E_1(u)=\int(|\nabla u|^2+u^2)\,d\gamma_M.
$$

## The cutoff theorem

**Proved.** There are $\chi_k\in C_c^\infty(\mathbb R^M\setminus\mathcal Z)$ such that

$$
\boxed{
0\le\chi_k\le1,
\quad \chi_k\longrightarrow1\quad\gamma_M\text{-almost everywhere},
\quad
\int(1-\chi_k)\,d\gamma_M
+\int|\nabla\chi_k|^2\,d\gamma_M
+\int|\mathcal L\chi_k|\,d\gamma_M
\longrightarrow0.
}
\tag{1}
$$

The last assertion is stronger than small Dirichlet energy alone. It is the input that allows the generator to be moved twice by integration by parts against a merely bounded observable.

## Small energy near a compact algebraic set

First, if $K\subset\mathcal Z$ is compact, then for every $\varepsilon>0$ there is a nonnegative $\psi\in C_c^\infty(\mathbb R^M)$, equal to at least one on a neighborhood of $K$, with $\mathcal E_1(\psi)<\varepsilon$.

To verify this without assuming a capacity theorem, stratify the semialgebraic set into finitely many smooth strata and cover each stratum by countably many compact coordinate patches. Each patch has codimension $c\ge2$. On a relatively compact tubular chart, let $r$ be normal distance and use a smoothed version of

$$
q_\delta(r)=
\begin{cases}
1,&r\le\delta,\\
\displaystyle\frac{\log(r_0/r)}{\log(r_0/\delta)},&\delta<r<r_0,\\
0,&r\ge r_0,
\end{cases}
$$

with a fixed tangential cutoff equal to one on the patch. Smoothing the two junctions preserves the bounds below up to fixed chart constants. The normal contribution to the energy is bounded by

$$
\frac{C}{\log(r_0/\delta)^2}
\int_\delta^{r_0}r^{c-3}\,dr.
$$

It is $O(1/\log(r_0/\delta))$ at the critical codimension $c=2$, and tends to zero even faster for $c>2$. The squared function and its tangential-gradient contribution tend to zero by dominated convergence. Smooth chart Jacobians and the Gaussian density are bounded on the compact support, so the same statements hold for $\mathcal E_1$.

For the countable patch cover, choose the $\ell$th cutoff with Gaussian $W^{1,2}$ norm at most $\varepsilon^{1/2}2^{-\ell-2}$. Their neighborhoods cover $K$. Compactness supplies a finite subcover, and the sum of those finitely many cutoffs is at least one near $K$ and has arbitrarily small $\mathcal E_1$ by the norm triangle inequality. This proves the assertion, including singular strata. It is precisely the logarithm in the normal cutoff that handles codimension two.

## Turning small energy into a small absolute generator

The following variational step avoids estimating the absolute Laplacian of the logarithmic chart cutoffs themselves. Choose $\psi$ as above, put $U=\{\psi>1/2\}$, and minimize $\mathcal E_1(u)$ over Gaussian $W^{1,2}$ functions satisfying $u\ge1$ almost everywhere on $U$. The admissible set is nonempty, closed, and convex; $2\psi$ is a competitor. The unique minimizer obeys

$$
0\le u\le1,
\qquad u=1\text{ almost everywhere on }U,
\qquad \mathcal E_1(u)\le4\mathcal E_1(\psi),
\tag{2}
$$

because clipping to $[0,1]$ lowers the energy and preserves admissibility.

For every nonnegative smooth compactly supported test function $\varphi$, the perturbation $u+t\varphi$ is admissible for $t\ge0$. Its first variation yields

$$
\int(\nabla u\cdot\nabla\varphi+u\varphi)\,d\gamma_M\ge0.
$$

Thus the distribution $(1-\mathcal L)u$, interpreted in the Gaussian pairing, is a positive measure $\mu$. Test with radial cutoffs tending to one. The gradient term tends to zero by Cauchy–Schwarz, giving

$$
\mu(\mathbb R^M)=\int u\,d\gamma_M\le\mathcal E_1(u)^{1/2}.
\tag{3}
$$

Variations of either sign outside $\overline U$ also show that $\mu$ is supported in $\overline U$. Since $U$ is bounded, this measure is compactly supported. In particular

$$
\|\mathcal Lu\|_{\mathrm{TV}(\gamma_M)}
\le2\int u\,d\gamma_M
\le2\mathcal E_1(u)^{1/2},
\tag{4}
$$

where the left side denotes total variation of the signed Gaussian distribution $u\,d\gamma_M-\mu$.

Let $P_s$ be the Gaussian Ornstein–Uhlenbeck semigroup and set $w=P_su$. Positivity, self-adjointness, and commutation with the generator give

$$
0\le w\le1,
\qquad
\int|\mathcal Lw|\,d\gamma_M\le2\mathcal E_1(u)^{1/2},
\qquad
\int|\nabla w|^2\,d\gamma_M\le\mathcal E_1(u).
\tag{5}
$$

For example, $(1-\mathcal L)w=P_s\mu\ge0$ and $P_s\mu$ has integral $\mu(\mathbb R^M)$, proving the generator bound. The gradient bound follows from $\nabla P_su=e^{-s}P_s\nabla u$ and Jensen's inequality.

The compact set $K$ has positive distance from $U^c$. Since $u=1$ almost everywhere on $U$, the explicit Gaussian kernel shows that $P_su\to1$ uniformly on a neighborhood of $K$ as $s\downarrow0$. Choose $s>0$ so small that $w\ge3/4$ there. Let $g\in C^\infty(\mathbb R)$ take values in $[0,1]$ on $[0,1]$, vanish near zero, and equal one on $[1/2,1]$. Its first two derivatives are bounded by fixed constants. Then $v=g(w)$ is smooth, $0\le v\le1$, and $v=1$ near $K$. The chain rule and (5) give

$$
\boxed{
\int v\,d\gamma_M\le C\mathcal E_1(u)^{1/2},
\quad
\int|\nabla v|^2\,d\gamma_M\le C\mathcal E_1(u),
\quad
\int|\mathcal Lv|\,d\gamma_M
\le C\bigl[\mathcal E_1(u)^{1/2}+\mathcal E_1(u)\bigr].
}
\tag{6}
$$

This is the smooth neighborhood cutoff with small absolute generator that was needed. All choices remain available with arbitrarily small right sides.

## Exhaustion of coefficient space

Choose a radial $\eta_R\in C_c^\infty$ equal to one on $B_R$, supported in $B_{2R}$, and taking values in $[0,1]$. Its derivative bounds imply

$$
\int(1-\eta_R)\,d\gamma_M
+\int|\nabla\eta_R|^2\,d\gamma_M
+\int|\mathcal L\eta_R|\,d\gamma_M\longrightarrow0.
$$

Apply (6) to $K=\mathcal Z\cap\overline B_{2R+1}$ and put $\chi=\eta_R(1-v)$. Then $\chi\in C_c^\infty(\mathbb R^M\setminus\mathcal Z)$. The product rule gives

$$
\mathcal L\chi=(1-v)\mathcal L\eta_R-\eta_R\mathcal Lv-2\nabla\eta_R\cdot\nabla v.
$$

Cauchy–Schwarz controls the last term by the product of the two Dirichlet-energy square roots. The corresponding deficit and gradient bounds are immediate. Choose $R_k\to\infty$ and then the energy in (2) small enough that all three quantities in (1) are at most $2^{-k}$. The deficits are summable, so $\chi_k\to1$ almost everywhere. This proves (1).

## Bounded observables have no residual cutoff drift

Let $\Phi$ be bounded and $C^2$ on $\mathbb R^M\setminus\mathcal Z$. For each cutoff, both integrations by parts take place on a compact subset of that open set. Hence

$$
\boxed{
\int\chi_k\mathcal L\Phi\,d\gamma_M
=\int\Phi\mathcal L\chi_k\,d\gamma_M
\longrightarrow0.
}
\tag{7}
$$

This does not assert that $\mathcal L\Phi$ is absolutely integrable. If it is not, the left side is a specified cutoff limit, not an ordinary expectation of a conditionally convergent difference.

In particular, suppose an exact simple-spectrum calculation gives $\mathcal L\Phi=P-Q$ with $P,Q\ge0$, as in [dephased-convex-flow.md](dephased-convex-flow.md). Then

$$
\int\chi_kP\,d\gamma_M-\int\chi_kQ\,d\gamma_M\longrightarrow0.
\tag{8}
$$

If either $P$ or $Q$ is integrable, the other is integrable and their expectations are equal. For example, if $P\in L^1$, dominated convergence fixes the limit of the first integral; (8) and Fatou give $\mathbb EQ\le\mathbb EP<\infty$, and a second dominated-convergence step yields equality. When both expectations are infinite, (8) remains a cutoff balance and does not justify subtracting them as finite quantities.

## A direct comparison criterion

Suppose $0\le\Phi\le C$ is smooth off $\mathcal Z$ and, throughout that locus,

$$
\mathcal L\Phi\le-\kappa\Phi+r,
\qquad \kappa>0\text{ deterministic},
\qquad r\in L^1(\gamma_M).
$$

Multiplying by $\chi_k$, using (7), and applying dominated convergence to the right side proves

$$
\boxed{\mathbb E\Phi\le\frac{\mathbb Er}{\kappa}.}
\tag{9}
$$

No separate integrability of the positive forms making up $\mathcal L\Phi$ is required.

For a fixed Hermitian local involution $A$, let $a_j=\langle\psi_j,A\psi_j\rangle$ and $\Phi_p=D^{-1}\sum_ja_j^{2p}$. This is smooth on the simple locus and lies in $[0,1]$. If the comparison hypothesis holds for it, then

$$
\boxed{
\Pr\!\left[\max_j|a_j|>\epsilon\right]
\le D\epsilon^{-2p}\frac{\mathbb Er}{\kappa}.
}
\tag{10}
$$

The maximum over central-band indices is bounded by this full-spectrum maximum. The actual comparison inequality and a sufficiently small forcing term remain unproved; (9)–(10) specify what would be sufficient without an additional degeneracy-boundary estimate.

If a comparison is known only on a separate typical-disorder event, its boundary or the complementary contribution still needs control. Likewise a discontinuous adaptive selector can have switching boundaries away from $\mathcal Z$; the cutoffs constructed here do not remove those boundaries. Finite even moments avoid such selector discontinuities.

## Polarity for the coefficient diffusion

Consider $dJ_t=-J_t\,dt+\sqrt2\,dB_t$, initially in its stationary Gaussian law. Put $u_k=1-\chi_k$. Then $0\le u_k\le1$ and $u_k=1$ on $\mathcal Z$. Itô's formula gives

$$
u_k(J_t)=u_k(J_0)+M_t+\int_0^t\mathcal Lu_k(J_s)\,ds,
\qquad
\mathbb E|M_T|^2=2T\int|\nabla\chi_k|^2\,d\gamma_M.
$$

If the path hits $\mathcal Z$ by time $T$, then at least one of its initial value, maximal martingale absolute value, or accumulated absolute drift is at least $1/3$. Markov's inequality and the $L^2$ martingale maximal inequality yield

$$
\Pr[\exists t\le T:J_t\in\mathcal Z]
\le3\int(1-\chi_k)\,d\gamma_M
+72T\int|\nabla\chi_k|^2\,d\gamma_M
+3T\int|\mathcal L\chi_k|\,d\gamma_M.
$$

Letting $k\to\infty$ proves zero hitting probability. This also holds from every deterministic $J_0\notin\mathcal Z$: at every positive deterministic time the OU law has a density, and path continuity gives a strictly positive first hitting time when the initial point has positive distance from the closed set. Apply the stationary almost-everywhere conclusion after times $1/n$ and take their countable union.

Thus, almost surely, every finite path interval remains in the simple-spectrum locus. Continuity and compactness then make the minimum spectral gap on that interval strictly positive for that path. Eigenprojector perturbation formulas and their stopped stochastic equations therefore extend pathwise along the whole finite interval. This does not provide a uniform gap bound or an expectation of inverse-gap squares; rare paths can have arbitrarily small positive minima. The linear two-level example in [codimension-and-squared-gap.md](codimension-and-squared-gap.md) gives an explicit codimension-two setting with divergent squared-gap response, clarifying this limitation.

The result closes the qualitative degeneracy cutoff issue in the exact dephased flow. The quantitative comparison of its weighted positive forms remains the obstacle to the original all-eigenstate amplitude bound.
