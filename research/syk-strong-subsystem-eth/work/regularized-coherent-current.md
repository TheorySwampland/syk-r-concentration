# Gaussian regression of the regularized coherent current

Status: the actual iid Gaussian law gives an exact first-chaos regression and a positive averaged current comparison for a regularized inverse Liouvillian. At the already controlled logarithmic frequency resolution, higher Gaussian chaos carries almost all of this current's Hilbert–Schmidt energy. These estimates retain the quartic covariance and every coherent response, while keeping all quantities integrable at positive regularization. They do not prove damping of the largest exact diagonal or justify an unregularized squared-gap limit. The derivation has not received independent review.

The [entry](../ENTRY.md) was reread in full. This continues [dephased-convex-flow.md](dephased-convex-flow.md) and [dephased-noise-comparison.md](dephased-noise-comparison.md) through a finite-resolution variational identity, rather than a pointwise macroscopic damping assertion.

## Regularized variational problem

Use the selected positive-parity sector, normalized trace $\tau$, and Hilbert–Schmidt inner product $\langle X,Y\rangle=\tau(X^\dagger Y)$. Let

$$
H=\sum_IJ_IV_I,\qquad V_I=\Gamma_I/\sqrt M,\qquad M=\binom N4,
\qquad A=i\gamma_1\gamma_2,
\qquad \mathscr L=\operatorname{ad}_H.
$$

The superoperator $\mathscr L$ is self-adjoint on complex Hilbert–Schmidt space. For $\eta>0$, define

$$
K_\eta=\frac{\mathscr L}{\mathscr L^2+\eta^2}A,
\qquad
B_\eta=\frac{\eta^2}{\mathscr L^2+\eta^2}A,
\qquad
f_\eta=\langle A,B_\eta\rangle.
\tag{1}
$$

Here $K_\eta$ is anti-Hermitian, $B_\eta$ is Hermitian, and

$$
B_\eta=A-\mathscr L K_\eta,
\qquad \mathscr L B_\eta=\eta^2K_\eta,
\qquad
f_\eta=\|B_\eta\|_2^2+\eta^2\|K_\eta\|_2^2\in[0,1].
\tag{2}
$$

Equivalently,

$$
f_\eta=\min_{K^\dagger=-K}
\left(\|A-[H,K]\|_2^2+\eta^2\|K\|_2^2\right),
\tag{3}
$$

with unique minimizer $K_\eta$. These functions are smooth on the entire coefficient space, including degenerate spectra. Resolvent derivative bounds make every expression below integrable for each fixed $N$ and $\eta>0$.

As $\eta\downarrow0$ at fixed $N$, $f_\eta\downarrow\tau\mathcal D_H(A)^2$ almost surely and in expectation. No convergence of $K_\eta$ in Gaussian $L^2$ is asserted.

## Exact averaged comparison with no inverse gap singularity

For a Hermitian perturbation $V$, set $W_V=[V,K_\eta]$ and let $K'_V$ be the directional derivative of $K_\eta$. Differentiating its defining equation gives

$$
(\mathscr L^2+\eta^2)K'_V
=[V,B_\eta]-\mathscr L W_V.
\tag{4}
$$

The variational envelope identity and its second derivative are

$$
f'_\eta[V]=-2\operatorname{Re}\langle B_\eta,W_V\rangle,
$$

$$
\boxed{
f''_\eta[V,V]
=2\|W_V\|_2^2
-2\|\mathscr L K'_V\|_2^2
-2\eta^2\|K'_V\|_2^2.
}
\tag{5}
$$

For the second formula, differentiate $B_\eta=A-\mathscr LK_\eta$, insert (4), and use self-adjointness of the commutator superoperators. This retains the response of the inverse operator itself.

Let $\mathcal L_J=\Delta_J-J\cdot\nabla_J$ be the actual coefficient OU generator. The radial derivative is now nonzero:

$$
J\cdot\nabla_J f_\eta=-2\eta^2\|K_\eta\|_2^2.
$$

Gaussian stationarity of the globally smooth bounded function $f_\eta$ therefore proves

$$
\boxed{
\mathbb E\sum_I\left(
\|\mathscr L\partial_IK_\eta\|_2^2
+\eta^2\|\partial_IK_\eta\|_2^2\right)
=\mathbb E\sum_I\|[V_I,K_\eta]\|_2^2
+\eta^2\mathbb E\|K_\eta\|_2^2.
}
\tag{6}
$$

All terms are finite at positive $\eta$. The independent Gaussian coordinates enter through their stationary generator; no independent-entry matrix noise replaces $V_I$.

The function $K_\eta(J)$ is odd under $J\mapsto-J$, so its Gaussian Hermite expansion has only odd degrees. Write

$$
k_{\eta,p}=\mathbb E\|K_\eta^{[p]}\|_2^2,
\qquad p=1,3,5,\ldots.
$$

The Gaussian gradient identity in (6) gives the exact positive difference

$$
\boxed{
\begin{aligned}
&\mathbb E\sum_I\|[V_I,K_\eta]\|_2^2
-\mathbb E\sum_I\|\mathscr L\partial_IK_\eta\|_2^2\\
&\qquad=\eta^2\sum_{p\ge3,\ p\mathrm{\ odd}}(p-1)k_{\eta,p}
\ge2\eta^2\mathbb E\|K_\eta-K_\eta^{[1]}\|_2^2.
\end{aligned}
}
\tag{7}
$$

This is an iid averaged comparison of two specified positive currents. It is not the unregularized positive-square comparison needed for amplitude damping; taking $\eta\to0$ in its separate currents would require additional control.

## The first Gaussian chaos is determined exactly

Put

$$
\kappa_N=\sum_I\|[V_I,A]\|_2^2
=2(1-\mu_2)
=\frac{32(N-4)}{N(N-1)},
\qquad \overline f_\eta=\mathbb E f_\eta.
$$

**Proved.** For every $\eta>0$,

$$
\boxed{
K_\eta^{[1]}(J)=\alpha_\eta[H(J),A],
\qquad
\alpha_\eta=\frac{1-\overline f_\eta}{\kappa_N},
\qquad
k_{\eta,1}=\frac{(1-\overline f_\eta)^2}{\kappa_N}.
}
\tag{8}
$$

Here is an explicit symmetry proof. Initially regard $K_\eta$ as an operator on the full Clifford Hilbert space, and set $Q_I=\mathbb E[J_IK_\eta]$. Covariance under all Majorana sign changes forces $Q_I$ to have the single Clifford support $I\triangle\{1,2\}$. This follows by applying the sign character both to $J_I$ and to the fixed source $A$. Its possible degrees are therefore two, four, and six.

The particle-hole antiunitary $\mathcal C$ commutes with every Majorana and with $H$, but sends $A$ to $-A$. Thus $\mathcal C Q_I\mathcal C^{-1}=-Q_I$. On the anti-Hermitian degree-$s$ basis $i\Gamma_R$, the same antiunitary acts by $(-1)^{s/2+1}$. It eliminates the degree-two and degree-six possibilities. Therefore $Q_I=0$ unless $|I\cap\{1,2\}|=1$, and otherwise it is a real multiple of $[V_I,A]$.

Signed permutations and rotations preserving the oriented source plane act transitively on these remaining supports. Equivariance makes the multiple the same for all of them. Restriction to positive parity preserves this identity. The particle-hole map also makes the two sector values of $f_\eta$ identical, so its coefficient can be computed with either normalized trace.

Finally, the linear dependence of $H$ on the actual independent coefficients gives

$$
1-\overline f_\eta
=\mathbb E\langle A,\mathscr LK_\eta\rangle
=\sum_I\langle[V_I,A],\mathbb E[J_IK_\eta]\rangle
=\alpha_\eta\kappa_N.
$$

Gaussian first-chaos orthogonality proves the last identity in (8). The explicit value of $\kappa_N$ can also be counted directly: precisely $2\binom{N-2}{3}$ quartics anticommute with $A$, and each contributes $4/M$.

Thus the entire mean mass outside the regularized dephasing filter is encoded in the first Gaussian chaos of its inverse-Liouvillian solution. The remaining corrector energy can nevertheless be much larger than that first chaos, as quantified below.

At fixed $N$, (8) has a well-defined limit as $\eta\downarrow0$ even if the full corrector does not converge in Gaussian $L^2$. The established weak bilinear bound $\mathbb E\tau\mathcal D_H(A)^2\le1/(N-1)$ implies

$$
\alpha_0=\frac N{32}+O(1),
\qquad
\lim_{\eta\downarrow0}k_{\eta,1}=\frac N{32}+O(1)
\tag{9}
$$

as $N\to\infty$. This statement concerns the regression coefficient and its first-chaos energy, not the full inverse-gap norm.

## Quantitative higher chaos at the controlled resolution

Let

$$
C_N(t)=\mathbb E\tau\bigl(Ae^{it\sqrt N H}Ae^{-it\sqrt N H}\bigr).
$$

The established [two-root comparison](two-root-factorization.md) supplies fixed $a,\beta>0$ such that

$$
\sup_{0\le t\le T_N}|C_N(t)-c(t)^2|\le CN^{-\beta},
\qquad T_N=a\log N.
\tag{10}
$$

The [global Dyson estimate](dyson-global-regularity.md) gives the finite positive constant

$$
g=\int_0^\infty c(t)^2\,dt\in(0,\infty).
$$

Fix $b$ with $ab>2$, and choose

$$
r_N=b\frac{\log\log N}{\log N},
\qquad \eta_N=\frac{r_N}{\sqrt N}.
\tag{11}
$$

**Proved.** At this deterministic resolution,

$$
\boxed{
\overline f_{\eta_N}=g r_N+o(r_N),
\qquad
\mathbb E\|K_{\eta_N}\|_2^2
=\left(\frac g2+o(1)\right)\frac N{r_N},
\qquad
k_{\eta_N,1}=\left(\frac1{32}+o(1)\right)N.
}
\tag{12}
$$

For the proof, define $F_N(r)=\overline f_{r/\sqrt N}$. The spectral theorem gives the absolutely convergent identities

$$
F_N(r)=r\int_0^\infty e^{-rt}C_N(t)\,dt,
$$

$$
F_N'(r)=\int_0^\infty e^{-rt}(1-rt)C_N(t)\,dt
=\frac{2r}{N}\mathbb E\|K_{r/\sqrt N}\|_2^2.
\tag{13}
$$

On $[0,T_N]$, (10) gives errors bounded by $CN^{-\beta}$ for $F_N$ and $CN^{-\beta}/r$ for its derivative. Since both correlations have modulus at most one, the respective tails beyond $T_N$ are bounded by $2e^{-rT_N}$ and $2(T_N+2/r)e^{-rT_N}$. At (11), these errors are $o(r_N)$ and $o(1)$. Dominated convergence in the limiting integrals gives $F_N(r_N)/r_N\to g$ and $F_N'(r_N)\to g$. Equations (8) and (13) prove (12).

In particular,

$$
\boxed{
\frac{k_{\eta_N,1}}{\mathbb E\|K_{\eta_N}\|_2^2}
=\left(\frac1{16g}+o(1)\right)r_N\longrightarrow0.
}
\tag{14}
$$

Higher Gaussian chaos carries a fraction tending to one of the actual iid corrector energy. Equation (7) also gives the quantitative positive gap

$$
\liminf_{N\to\infty}\frac1{r_N}
\left[
\mathbb E\sum_I\|[V_I,K_{\eta_N}]\|_2^2
-\mathbb E\sum_I\|\mathscr L\partial_IK_{\eta_N}\|_2^2
\right]\ge g.
\tag{15}
$$

The quartic channel further makes this dominance visible in the commutator current itself. Its traceless Hilbert–Schmidt gap gives

$$
\mathbb E\sum_I\|[V_I,K_{\eta_N}]\|_2^2
\ge\kappa_N\mathbb E\|K_{\eta_N}\|_2^2
=\frac{16g+o(1)}{r_N}.
\tag{16}
$$

By contrast, $K_{\eta_N}^{[1]}$ has Clifford degree four, whose channel gap is

$$
1-\mu_4
=\frac{8[\binom{N-4}{3}+N-4]}{\binom N4}
=\frac{32+o(1)}N.
$$

Its mean commutator current is therefore $2(1-\mu_4)k_{\eta_N,1}=2+o(1)$. Orthogonality of Gaussian chaos removes cross terms in this constant channel form. Hence higher Gaussian chaos also supplies a fraction tending to one of the mean quartic commutator current at (11).

## Remaining comparison

Equations (6)–(8) are finite-resolution identities for the original iid law, and (12)–(16) are estimates at the previously established dynamical resolution. They identify the first-chaos response exactly and quantify the large remainder that a coherent-current comparison must retain.

The negative current in (7) contains the full response (4). Neither replacing $K_\eta$ by its first chaos nor commuting the quartic covariance through the regularized Liouvillian preserves that response. The positive averaged difference does not give a negative drift for the bounded diagonal moment.

No uniform estimate as $\eta\downarrow0$ is supplied for the separate current expectations or for their degree-weighted higher-chaos sum. Such an estimate, or another quantitative signed comparison, is still needed to pass from these iid identities to the exact dephased-moment damping criterion and the original eigenstate supremum.

The subsequent [weighted regression hierarchy](weighted-current-regression.md) inserts the exact diagonal and bounded spectral weights, including hard central-band and amplitude selectors. It gives a positive measure identity for every moment decrement and a summable first-chaos energy bound across all orders. The higher-chaos and residual comparisons remain separate.
