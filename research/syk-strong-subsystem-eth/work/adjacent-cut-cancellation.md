# Adjacent spectral cut cancellation

Status: the positive Hessian contribution shared by adjacent Ky Fan cuts can be removed before Gaussian smoothing. This gives a sharper finite-noise and high-chaos bound with an explicit row-susceptibility budget, retaining any singular curvature supported on degeneracies. A separate optimality theorem proves that ordinary convex spectral decompositions, including nonlinear homogeneous ones, cannot achieve this reduction. No polynomial bound on the new budget or strong-ETH conclusion is claimed. The derivation has not received independent review.

The subsequent [frequency-resolution theorem](quartic-susceptibility-resolution.md) controls the exterior row contribution and forces a larger contribution into gaps below $C/(\sqrt N\log N)$. The later [global degeneracy theorem](global-degeneracy-curvature.md) now proves $\sigma_r=0$ for every specified size, extending the earlier ten-Majorana result. Thus the reduced budget below is exactly the expected row susceptibility. A targeted [numerical probe](noise-susceptibility-probe.md) measures that row at $N=10,18,26$; its required small-gap upper bound remains unresolved.

The [entry](../ENTRY.md) was reread in full. The setup and Gaussian notation are those of [quartic-chaos-tail-bound.md](quartic-chaos-tail-bound.md): $H=\sum_IJ_IV_I$, $V_I=\Gamma_I/\sqrt M$, $M=\binom N4$, and the selected-sector dimension is $D$. Eigenvalues are increasing. Put

$$
f_r=-\sum_{i\le r}\lambda_i,
\quad f_0=f_D=0,
\quad B_j=\mathbb E f_{j-1}+\mathbb E f_j,
\quad a_{I,j}=\sqrt M\,\partial_I\lambda_j.
$$

The index $j$ is deterministic unless a simultaneous bound is explicitly stated.

## Exact common curvature

At a simple spectrum and for $i<k$, define the real symmetric matrix on coefficient space

$$
(T_{ik})_{IJ}
=\frac{2\operatorname{Re}(\langle i|V_I|k\rangle\langle k|V_J|i\rangle)}{\lambda_k-\lambda_i}.
\tag{1}
$$

It is positive semidefinite: for real $v$, its quadratic form is $2|\langle i|\sum_Iv_IV_I|k\rangle|^2/(\lambda_k-\lambda_i)$. Exact eigenvalue differentiation gives

$$
\nabla^2f_r=\sum_{i\le r<k}T_{ik}.
\tag{2}
$$

For adjacent cuts define

$$
C_j=\sum_{i<j<k}T_{ik}.
$$

Then, on the simple locus,

$$
\begin{aligned}
\nabla^2f_{j-1}&=C_j+\sum_{i<j}T_{ij},\\
\nabla^2f_j&=C_j+\sum_{k>j}T_{jk},\\
\nabla^2\lambda_j&=\sum_{i<j}T_{ij}-\sum_{k>j}T_{jk}.
\end{aligned}
\tag{3}
$$

The shared positive matrix $C_j$ cancels exactly. The previous bound by $B_j$ paid for it twice.

## A positive measure after subtraction

The convex functions $f_r$ have positive semidefinite distributional Hessian measures $\mathsf H_r$. This follows by taking second directional differences against nonnegative test functions; the resulting positive distributions are measures. On the open simple-spectrum locus their densities are exactly (2). The complement has Lebesgue and Gaussian measure zero by almost-sure simplicity, but it can still carry singular Hessian mass.

Let $\rho_M$ be the standardized Gaussian density. Integration by parts with a smooth cutoff, followed by the Gaussian tail limit, gives

$$
\int\rho_M\,d\operatorname{Tr}\mathsf H_r
=\mathbb E[J\cdot\nabla f_r]
=\mathbb E f_r.
\tag{4}
$$

Global Lipschitz continuity controls the cutoff boundary, and the last equality is positive homogeneity. Thus these weighted positive measures are finite; no a priori inverse-gap integrability is needed.

Set $C_j=0$ on the nonsimple locus and define

$$
\mathsf H_j^+=\mathsf H_{j-1}-C_j(J)\,dJ,
\qquad
\mathsf H_j^-=\mathsf H_j-C_j(J)\,dJ.
\tag{5}
$$

Both residual measures are positive semidefinite, by (3); all singular parts are retained. Their difference is still $\nabla^2\lambda_j$. Define the reduced positive budget

$$
\boxed{
\mathcal B_j
=\int\rho_M\,d\operatorname{Tr}(\mathsf H_j^++\mathsf H_j^-)
=B_j-2\mathbb E\operatorname{Tr}C_j,
\qquad 0\le\mathcal B_j\le B_j.
}
\tag{6}
$$

Every quantity in (6) is finite, as follows from positivity and (4). This is an actual subtraction of common curvature before taking a positive norm, not a formal cancellation of divergent integrals.

To identify the remaining regular part, put

$$
c_{ik}=\sum_I|\langle i|V_I|k\rangle|^2,
\qquad
\sigma_r=\int\rho_M\,d\operatorname{Tr}(\mathsf H_r)_{\mathrm{sing}}\ge0.
$$

Equations (1)–(6) give the exact formula

$$
\boxed{
\mathcal B_j
=2\mathbb E\sum_{k\ne j}\frac{c_{jk}}{|\lambda_j-\lambda_k|}
+\sigma_{j-1}+\sigma_j.
}
\tag{7}
$$

In particular the displayed weighted first inverse-gap moment is integrable at every fixed $N$. No assertion about unweighted inverse gaps, squared inverse gaps, or vanishing singular mass follows. Almost-sure simplicity alone does not set $\sigma_r$ to zero.

## Improved finite noise and chaos estimate

**Proved.** All of the non-radial finite-noise and high-chaos bounds in the preceding record remain valid with $B_j$ replaced by $\mathcal B_j$. In particular, if $J_t=e^{-t}J+\sqrt{1-e^{-2t}}J'$ and $C_{a,j}(t)=\mathbb E[a_{I,j}(J)a_{I,j}(J_t)]$, then

$$
\boxed{
0\le C_{a,j}(0)-C_{a,j}(t)
\le\sqrt{\frac2\pi}\arccos(e^{-t})\mathcal B_j,
}
\tag{8}
$$

and

$$
\boxed{
\sum_{p\ge L+1}p\,\|\lambda_j^{[p]}\|_2^2
\le C\frac{\mathcal B_j}{\sqrt L},
\qquad L\ge1.
}
\tag{9}
$$

Here is the required smoothing argument. For a matrix-valued Hessian measure $\nu$, define

$$
\mathcal M_s\nu(x)
=e^{-2s}\int p_s(x,y)\,\nu(dy),
$$

where $p_s$ is the Ornstein–Uhlenbeck transition density relative to Lebesgue measure. Integration by parts in the kernel gives $\nabla^2P_sf=\mathcal M_s(\nabla^2f)$. The map preserves positivity and coefficient symmetry, and stationarity gives

$$
\mathbb E\operatorname{Tr}\mathcal M_s\nu
=e^{-2s}\int\rho_M\,d\operatorname{Tr}\nu.
$$

Write $Q_\pm=\mathcal M_s\mathsf H_j^\pm$, $R=Q_++Q_-$, and $Q=Q_+-Q_-=\nabla^2P_s\lambda_j$. Since $Q_\pm\ge0$,

$$
Q^2\le(\operatorname{Tr}R)R.
$$

For example, on the range of $R$ write $Q=R^{1/2}KR^{1/2}$ with $\|K\|\le1$, and use $KRK\le\|R\|I$. The same inequality follows by continuity when $R$ is singular. Coefficient-permutation symmetry gives $\mathbb E R_{II}=M^{-1}\mathbb E\operatorname{Tr}R$. Therefore

$$
\mathbb E|Qe_I|
\le\frac{e^{-2s}}{\sqrt M}\mathcal B_j,
\qquad
\mathbb E|\nabla P_sa_{I,j}|\le e^{-s}\mathcal B_j.
$$

The Gaussian-angle interpolation and the positive chaos expansion from the preceding record now prove (8)–(9), with no change in their constants.

There is also a simultaneous finite-noise statement. For any deterministic index set $\mathcal J$ and $\epsilon>0$, Markov's inequality and a union bound give

$$
\boxed{
\Pr\!\left[\max_{j\in\mathcal J}|a_{I,j}(J_t)-a_{I,j}(J)|>\epsilon\right]
\le\frac{2\sqrt{2/\pi}}{\epsilon^2}\arccos(e^{-t})
\sum_{j\in\mathcal J}\mathcal B_j.
}
\tag{10}
$$

This retains the exact eigenstate indices and their maximum. Its usefulness depends on estimating the reduced budgets; no such estimate of the required strength is presently available.

## Why a cheaper convex spectral function cannot replace this step

The measure subtraction above need not be the Hessian of a convex spectral function. This distinction is essential: the earlier Ky Fan cost is already optimal among all convex homogeneous spectral decompositions.

Let $X$ be a traceless Hermitian $D\times D$ matrix, with increasing eigenvalues $\lambda_i$, and set

$$
F_w(X)=\sum_iw_i\lambda_i(X),
\qquad
f_r(X)=-\sum_{i\le r}\lambda_i(X).
$$

**Proved.** Suppose $F_w=G-H$, where $G,H$ are finite convex, unitarily invariant, positively homogeneous functions on the traceless Hermitian space. Then, pointwise,

$$
\boxed{
G(X)+H(X)\ge\sum_{r=1}^{D-1}f_r(X)|w_{r+1}-w_r|.
}
\tag{11}
$$

Equality is attained simultaneously for every $X$ by the canonical decomposition

$$
G=\sum_r(w_{r+1}-w_r)_+f_r,
\qquad
H=\sum_r(w_r-w_{r+1})_+f_r.
\tag{12}
$$

To prove the lower bound, first work at strictly ordered eigenvalues where the convex spectral functions are differentiable on the trace-zero hyperplane. Write their spectral gradients as $u,v$. Symmetry and convexity force $u_1\le\cdots\le u_D$ and $v_1\le\cdots\le v_D$: applying the subgradient inequality to a transposition of two eigenvalues proves each ordering relation. Since $G-H=F_w$, $u-v=w$ up to an irrelevant constant vector. Positive homogeneity and summation by parts give

$$
G+H=\sum_i\lambda_i(u_i+v_i)
=\sum_{r=1}^{D-1}f_r\bigl[(u_{r+1}-u_r)+(v_{r+1}-v_r)\bigr].
$$

Both increments are nonnegative, so their sum is at least $|w_{r+1}-w_r|$. Also $f_r\ge0$ for a traceless ordered spectrum. This proves (11) on the differentiability locus. Continuity extends it to all spectra. Formula (12) follows from $F_w=\sum_r(w_{r+1}-w_r)f_r$ and proves sharpness.

In particular $w_i=\mathbf1_{i=j}$ gives the exact minimum $f_{j-1}+f_j$. Allowing nonlinear convex homogeneous spectral functions cannot reduce its expected cost below $B_j$.

## A polynomial index window still costs exponential rank

Suppose $w$ is supported on $r$ consecutive central indices and $\sum_iw_i=1$. Its total discrete variation, including the two zero boundary values, satisfies

$$
\sum_i|w_{i+1}-w_i|\ge2\max_i|w_i|\ge\frac2r.
$$

For central cuts $\delta D\le k\le(1-\delta)D$ with fixed $\delta>0$, the supplied Gaussian global law and the exact second-moment bound imply $\mathbb E f_k\ge c_\delta D$ for sufficiently large $N$. One way to see this is to use integrated empirical quantiles: $D^{-1}\mathbb E f_k$ converges uniformly on such a compact quantile interval to $-\int_0^{k/D}\Phi^{-1}(u)\,du>0$. The second moment supplies uniform integrability.

Consequently every convex homogeneous spectral decomposition obeys

$$
\boxed{
\mathbb E(G+H)\ge c_\delta\frac{D}{r}.
}
\tag{13}
$$

Uniform weights on the window attain the same order, since their canonical budget is $(\mathbb E f_{\mathrm{left}-1}+\mathbb E f_{\mathrm{right}})/r$. Thus smoothing over only polynomially many adjacent indices leaves an exponential budget. A signed normalized window cannot avoid the lower bound either.

The new available reduction is instead the shared positive measure in (6). Its regular remainder contains only transitions incident to the selected eigenstate, rather than every pair crossing a macroscopic cut. To turn that cancellation into an asymptotic improvement requires a bound on the row susceptibility and any singular curvature in (7), or a further signed cancellation within those residual measures. The exact cancellation and the optimality theorem do not themselves establish that bound.
