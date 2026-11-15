# Switching surface contribution to selector noise

Status: at each fixed $N$, the hard bad-state selector has an exact small-OU-time noise coefficient determined entirely by its switching surfaces. The normalized squared Hilbert–Schmidt jump is $1/D$ when a selected state appears or disappears and $2/D$ when the selected eigenstate changes. Smooth eigenprojector motion contributes only $o(\sqrt s)$, even without a finite squared-derivative integral. Threshold averaging gives a separate coarea upper bound. These statements have no size-uniform remainder and do not prove strong ETH. The derivation has not received independent review.

The [entry](../ENTRY.md) was reread in full. Let $W=W_{N,m,\epsilon}$ be exactly the rank-one-or-zero selector in [two-time-spectral-selector.md](two-time-spectral-selector.md), including its central band, least-index convention, strict defect threshold, and coefficient-norm cutoff. Write

$$
J_s=e^{-s}J+\sqrt{1-e^{-2s}}G,
\qquad
\tau=D^{-1}\operatorname{Tr},
\qquad
U_\epsilon(s)=D\,\mathbb E\|W(J_s)-W(J)\|_{2,\tau}^2.
$$

Time is coefficient OU time. The [global degeneracy theorem](global-degeneracy-curvature.md) is used only to exclude codimension-one eigenvalue-degeneracy faces.

## Semialgebraic selector geometry

At fixed $N$, ordered eigenvalues and their simple-spectrum projectors are semialgebraic functions of the real coefficients. One explicit projector expression is

$$
P_j=\prod_{k\ne j}\frac{H-\lambda_kI}{\lambda_j-\lambda_k}.
$$

Partial trace is linear, and the trace norm of a fixed-size Hermitian matrix is semialgebraic through its ordered real eigenvalues. Consequently the subsystem defect

$$
\delta_j(J)=\left\|\operatorname{Tr}_{\bar A}P_j(J)-2^{-m}I\right\|_1
$$

and the entire selector $W$ are semialgebraic after arbitrary semialgebraic definitions on the null degeneracy set. The norm and band cutoffs preserve this property.

A finite smooth semialgebraic stratification supplies one-sided traces on each codimension-one switching face. Count every such face once, regardless of orientation, and denote the resulting jump set by $\mathcal J_W$. At almost every point of a face the spectrum is simple, so its two traces are either zero or projectors of that same Hamiltonian. Lower-dimensional face intersections and degeneracies do not contribute hypersurface measure.

Let $S_{01}$ be the faces where the traces are zero and one rank-one projector, and let $S_{11}$ be those where they are two distinct selected-sector eigenprojectors. Define Gaussian surface area by

$$
\mathcal P_\gamma(S)=\int_S\rho_M(J)\,d\mathcal H^{M-1}(J).
$$

The areas occurring below are finite. They can include threshold faces, band faces, index-switch faces, and the coefficient-norm boundary; faces on which the two traces agree are omitted.

## Exact square root coefficient

**Proved.** At every fixed $N,m,\epsilon$,

$$
\boxed{
\lim_{s\downarrow0}\frac{U_\epsilon(s)}{\sqrt s}
=\frac2{\sqrt\pi}\left[
\mathcal P_\gamma(S_{01})+2\mathcal P_\gamma(S_{11})
\right].
}
\tag{1}
$$

More generally, for any bounded semialgebraic function $F$ from Gaussian coefficient space into a finite-dimensional real Hilbert space,

$$
\boxed{
\lim_{s\downarrow0}\frac{\mathbb E\|F(J_s)-F(J)\|^2}{\sqrt s}
=\frac2{\sqrt\pi}
\int_{\mathcal J_F}\|F^+-F^-\|^2\rho_M\,d\mathcal H^{M-1}.
}
\tag{2}
$$

Complex matrices are treated as a real Hilbert space with the prescribed Hilbert–Schmidt inner product. The scalar indicator normalization agrees with the Gaussian perimeter formula in Ambrosio, Miranda, and Pallara, [*Some fine properties of BV functions on Wiener spaces*, Section 3](https://cvgmt.sns.it/media/doc/paper/2601/finepropertiesfin.pdf). The following finite-dimensional argument derives the weighted squared-jump version needed here.

### Rotation and one dimensional variation

Put $\theta=\arccos(e^{-s})$ and, for a fixed pair $(J,G)$, consider the periodic curve

$$
f_{J,G}(t)=F(\cos t\,J+\sin t\,G),\qquad 0\le t<2\pi.
$$

The substitution $q=\tan(t/2)$ expresses this curve semialgebraically on two charts. Semialgebraic monotonicity gives a finite number of continuity and monotonicity pieces, bounded uniformly over the parameter pair $(J,G)$ for the fixed function $F$. Applying this to each real coordinate shows that the curve has uniformly bounded total variation. Its jumps are finite in number.

For any bounded periodic vector-valued curve $f$ with these properties,

$$
\lim_{h\downarrow0}\frac1h\int_0^{2\pi}\|f(t+h)-f(t)\|^2dt
=\sum_{t\in\mathcal J_f}\|f(t+)-f(t-)\|^2.
\tag{3}
$$

Each jump contributes on an interval of length $h$. The remaining continuous bounded-variation contribution tends to zero: its squared-increment integral divided by $h$ is bounded by its modulus of continuity times its total variation. Splitting off finitely many jumps proves (3). The universal bound

$$
\frac1h\int_0^{2\pi}\|f(t+h)-f(t)\|^2dt
\le2\|f\|_\infty\operatorname{Var}(f)
$$

permits dominated convergence over $(J,G)$.

Gaussian rotation invariance gives

$$
\mathbb E\|F(J_s)-F(J)\|^2
=\frac1{2\pi}\mathbb E\int_0^{2\pi}
\|f_{J,G}(t+\theta)-f_{J,G}(t)\|^2dt.
\tag{4}
$$

### Counting face crossings

Let $X_t=\cos t\,J+\sin t\,G$ and $Y_t=-\sin t\,J+\cos t\,G$. For every fixed $t$, these are independent standardized Gaussian vectors. On a smooth jump face with unit normal $\nu$, the crossing velocity is $Y_t\cdot\nu$ and has mean absolute value $\sqrt{2/\pi}$.

The one-dimensional coarea formula on the curve, followed by Gaussian integration, therefore yields

$$
\frac1{2\pi}\mathbb E\sum_{t\in\mathcal J_{f_{J,G}}}
\|f_{J,G}(t+)-f_{J,G}(t-)\|^2
=\sqrt{\frac2\pi}
\int_{\mathcal J_F}\|F^+-F^-\|^2\rho_M\,d\mathcal H^{M-1}.
\tag{5}
$$

This may be obtained in a face chart by writing it as $h(X_t)=0$, integrating $\delta(h(X_t))|\nabla h(X_t)\cdot Y_t|$, and applying ordinary coarea. Almost every Gaussian curve is transverse to the smooth faces and misses their codimension-at-least-two exceptional sets. Semialgebraic dimension counting proves the latter assertion; it does not require a uniform separation from those sets. The bounded crossing count also proves finiteness of the weighted integral.

Combining (3)–(5), then using $\theta/\sqrt s\to\sqrt2$, proves (2) and its constant $2/\sqrt\pi$.

For the selector,

$$
\|P_j-0\|_{2,\tau}^2=\frac1D,
\qquad
\|P_i-P_j\|_{2,\tau}^2=\frac2D\quad(i\ne j),
$$

because different exact eigenprojectors at the same simple Hamiltonian are orthogonal. Substituting these jumps in (2) proves (1).

## What the smooth eigenprojector derivative misses

For a deterministic ordered index $j$, the projector $P_j$ has no codimension-one jump: it is analytic off the degeneracy set, which has codimension at least two. Formula (2) consequently gives

$$
\mathbb E\|P_j(J_s)-P_j(J)\|_{2,\tau}^2=o(\sqrt s)
\quad\text{at fixed }N.
\tag{6}
$$

No square-integrability of its derivative is used. The continuous part can still have an infinite unsmoothed Dirichlet energy, as illustrated by the separate two-level example in [codimension-and-squared-gap.md](codimension-and-squared-gap.md).

In contrast, if the right side of (1) is positive, then

$$
\frac1s\mathbb E\|W(J_s)-W(J)\|_{2,\tau}^2\longrightarrow+\infty.
\tag{7}
$$

Thus $W$ is not Gaussian $W^{1,2}$, and differentiating only the selected projector on the open selection cells cannot represent its whole noise energy. This is an additional switching contribution, not an inverse-gap effect. The elementary example $F(J)=P\,\mathbf1_{\{J_1>0\}}$, with a fixed rank-one projector $P$, has zero projector derivative but a strictly positive coefficient in (2).

The coefficient-norm cutoff in the actual $W$ has a concrete independent surface: $|J|=2\sqrt M$. Its switching contribution is at most the Gaussian area of that sphere, which is $e^{-cM}$ for a fixed $c>0$ and sufficiently large $M$, by the chi-density formula and Stirling's bound. This does not bound the threshold or band surfaces.

## Threshold averaging by coarea

Separate amplitude-threshold faces from band and norm faces, assigning overlaps only once. Let $\mathcal S_{\mathrm{amp}}(\epsilon)$ denote their contribution to the bracket on the right of (1), so a state-to-state jump has weight two. For almost every $\epsilon\in(a,b)\subset(0,2)$,

$$
\mathcal S_{\mathrm{amp}}(\epsilon)
\le2\sum_j
\int_{\substack{\delta_j=\epsilon\\|\lambda_j|<1,\ |J|^2<4M}}
\rho_M\,d\mathcal H^{M-1}.
$$

Multiple indices causing the same face only overcount this upper bound. Coarea gives

$$
\boxed{
\int_a^b\mathcal S_{\mathrm{amp}}(\epsilon)\,d\epsilon
\le2\sum_j\mathbb E\!\left[
\mathbf1_{\{a<\delta_j<b,\ |\lambda_j|<1,\ |J|^2<4M\}}
|\nabla\delta_j|
\right].
}
\tag{8}
$$

The derivatives here are ordinary derivatives almost everywhere. Bounded semialgebraic scalar functions have finite Gaussian variation: restrictions to coordinate lines have uniformly finitely many monotone pieces, each with variation bounded by the function's range, and Gaussian-weighted slicing is finite. Moreover $\delta_j$ is locally Lipschitz off the codimension-two degeneracy set. Its possible singular derivative is therefore supported on a set of zero $(M-1)$-dimensional Hausdorff measure, which a bounded-variation derivative cannot charge. Hence $\delta_j$ belongs to Gaussian $W^{1,1}$, and (8) is finite at each fixed size.

There is an exact-eigenvector upper bound on its integrand. With $V_I=\partial_{J_I}H$, put

$$
\zeta_j=\sum_{k\ne j}\frac{c_{jk}}{(\lambda_j-\lambda_k)^2},
\qquad c_{jk}=\sum_I|\langle k|V_I|j\rangle|^2.
$$

The trace norm is one-Lipschitz in trace norm, partial trace contracts the trace norm of Hermitian matrices, and the derivative of a pure projector has trace norm $2\|Q_j\partial\psi_j\|$. Consequently

$$
|\nabla\delta_j|\le2\sqrt{\zeta_j},
$$

and (8) implies

$$
\boxed{
\int_a^b\mathcal S_{\mathrm{amp}}(\epsilon)\,d\epsilon
\le4\sum_j\mathbb E\!\left[
\mathbf1_{\{a<\delta_j<b,\ |\lambda_j|<1,\ |J|^2<4M\}}
\sqrt{\zeta_j}
\right].
}
\tag{9}
$$

The right side is finite: the same bounded semialgebraic slicing applied to all entries of $P_j$ makes its Gaussian first-derivative norm integrable, and $\sqrt{2\zeta_j}$ is the Frobenius norm of that full derivative. This does not assert $\mathbb E\zeta_j<\infty$.

Band faces at $\lambda_j=\pm1$ remain separate in (8)–(9). So do index-switch surfaces for other selection rules, such as maximizing the defect rather than taking the least bad index. Averaging only the defect threshold does not remove those costs.

## Scope of the asymptotic

Formula (1) identifies the leading small-time contribution of the actual hard selector, including the exact $D^{-1}$ normalization. It provides a finite-size geometric obstruction to replacing its smoothed Dirichlet energy by smooth eigenprojector derivatives alone.

The limit is taken with $N,m,\epsilon$ fixed. No bound on the remainder uniform in $N$ is established, so one cannot substitute the ETH comparison scale $s_N\asymp\log N/N$ without another estimate. The [local-motion obstruction](local-motion-selector-gap.md) shows why this distinction matters: along suitable size-dependent OU times, exact eigenprojectors can rotate substantially while their fixed-subsystem reductions move little. The $o(\sqrt s)$ continuous term in the fixed-size theorem therefore cannot be discarded in that joint limit. Controlling the Gaussian switching area and the continuous remainder at the comparison scale remains necessary for the two-time criterion. No amplitude or strong-ETH conclusion is claimed from this jump formula.
