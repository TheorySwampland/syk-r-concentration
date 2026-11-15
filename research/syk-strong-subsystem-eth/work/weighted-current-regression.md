# A positive regression hierarchy for exact diagonal moments

Status: the iid Gaussian current regression extends to every bounded spectral weight and every bounded function of the exact squared local diagonal. It therefore applies directly to the hard central band and arbitrarily high exact diagonal moments, without differentiating a band selector. The regression coefficients form a positive measure. Their finite-resolution error has explicit moment-dependent bounds, and the entire higher-moment first-chaos hierarchy has total energy $O(N^{-1})$. These are estimates and exact reductions for the original iid law; no closed upper bound on the worst eigenstate amplitude is obtained. The derivation has not received independent review.

The [entry](../ENTRY.md) was reread in full. This extends [regularized-coherent-current.md](regularized-coherent-current.md), retaining its dominant higher Gaussian-chaos remainder rather than replacing the full current by its first regression.

## Exact diagonal and bounded weighted current

Work in positive parity, with $D=2^{N/2-1}$, normalized trace $\tau$, and

$$
H=\sum_IJ_IV_I,\quad V_I=\Gamma_I/\sqrt{\binom N4},
\quad A=i\gamma_1\gamma_2,
\quad B=\mathcal D_H(A)=\sum_ja_jP_j,
\quad x_j=a_j^2\in[0,1].
$$

The exact diagonal $B$ is used throughout. For $\eta>0$, retain only the regularization of the inverse Liouvillian:

$$
K_\eta=\frac{\operatorname{ad}_H}{\operatorname{ad}_H^2+\eta^2}A,
\qquad
B_\eta=\frac{\eta^2}{\operatorname{ad}_H^2+\eta^2}A.
\tag{1}
$$

Let $0\le w\le1$ be any deterministic real Borel spectral weight, and let $h:[0,1]\to\mathbb R$ be bounded and Borel. Define

$$
W_{w,h}=w(H)h(B^2),
\qquad
Q_{w,h,\eta}=\frac12(W_{w,h}K_\eta+K_\eta W_{w,h}).
\tag{2}
$$

The two factors in $W_{w,h}$ commute. The current $Q$ is anti-Hermitian and

$$
\|Q_{w,h,\eta}\|_{2,\tau}\le\frac{\|h\|_\infty}{2\eta},
\qquad
\|Q_{w,h,\eta}\|_{\mathrm{op}}\le\frac{\|h\|_\infty}{\eta}.
$$

The first bound uses the scalar multiplier norm on Hilbert–Schmidt space. For the operator bound, use $K_\eta=\int_0^\infty e^{-\eta t}\sin(t\operatorname{ad}_H)A\,dt$ and the unitary-conjugation bound on the sine. Consequently the Gaussian first chaos is well defined even when $w$ and $h$ are discontinuous. In particular, $w=\mathbf1_{[-1,1]}$ is allowed. No derivative of a band indicator or a threshold selector is used below.

## A positive measure of regression coefficients

Write

$$
\kappa_N=\sum_I\|[V_I,A]\|_{2,\tau}^2
=\frac{32(N-4)}{N(N-1)}.
$$

Define the annealed squared-diagonal measure

$$
\nu_w=\mathbb E\frac1D\sum_jw(E_j)\delta_{x_j}.
\tag{3}
$$

For every eigenstate let

$$
R_{j,\eta}=\sum_{k\ne j}
\frac{\eta^2}{(E_j-E_k)^2+\eta^2}|A_{jk}|^2,
\qquad
S_{j,\eta}=1-x_j-R_{j,\eta}.
\tag{4}
$$

The involution row identity gives

$$
0\le R_{j,\eta}\le1-x_j,
\qquad
S_{j,\eta}=\sum_{k\ne j}
\frac{(E_j-E_k)^2}{(E_j-E_k)^2+\eta^2}|A_{jk}|^2\ge0.
$$

Set

$$
\lambda_{w,\eta}
=\mathbb E\frac1D\sum_jw(E_j)S_{j,\eta}\delta_{x_j},
\qquad
\rho_{w,\eta}
=\mathbb E\frac1D\sum_jw(E_j)R_{j,\eta}\delta_{x_j}.
\tag{5}
$$

These are positive measures with the exact relation

$$
\boxed{
\lambda_{w,\eta}+\rho_{w,\eta}=(1-x)\nu_w.
}
\tag{6}
$$

**Proved.** The first Gaussian chaos of (2) is

$$
\boxed{
Q_{w,h,\eta}^{[1]}(J)
=\alpha_{w,h,\eta}[H(J),A],
\qquad
\kappa_N\alpha_{w,h,\eta}=\int h(x)\,d\lambda_{w,\eta}(x).
}
\tag{7}
$$

In particular $\alpha_{w,h,\eta}\ge0$ whenever $h\ge0$, and

$$
\mathbb E\|Q_{w,h,\eta}^{[1]}\|_{2,\tau}^2
=\frac1{\kappa_N}\left(\int h\,d\lambda_{w,\eta}\right)^2.
\tag{8}
$$

The symmetry argument from the unweighted record applies without a smoothness assumption. Under Majorana sign changes, $w(H)$ transforms covariantly and $h(B^2)$ has no source sign, while $K_\eta$ has the same source sign as $A$. Thus $\mathbb E[J_IQ]$ has only Clifford support $I\triangle\{1,2\}$. The particle-hole antiunitary sends $Q$ to $-Q$ and eliminates the anti-Hermitian degree-two and degree-six possibilities. Signed permutations and rotations preserving the source plane identify a common coefficient on the surviving degree-four commutators. The argument can be carried out on the full Clifford space and then restricted to positive parity, as in the unweighted proof.

For its normalization, $W_{w,h}$ commutes with $H$. Therefore

$$
[H,Q]=\tfrac12\{W_{w,h},A-B_\eta\}.
$$

Taking its Hilbert–Schmidt pairing with $A$ gives, exactly in the energy basis,

$$
\langle A,[H,Q]\rangle
=\frac1D\sum_jw(E_j)h(x_j)
\left[1-\sum_k\frac{\eta^2|A_{jk}|^2}{(E_j-E_k)^2+\eta^2}\right]
=\frac1D\sum_jw(E_j)h(x_j)S_{j,\eta}.
$$

On the other hand, Gaussian first-chaos projection and the linear expansion of $H$ give

$$
\mathbb E\langle A,[H,Q]\rangle
=\sum_I\langle[V_I,A],\mathbb E[J_IQ]\rangle
=\kappa_N\alpha_{w,h,\eta}.
$$

This proves (7). No integration by parts across a spectral or threshold discontinuity occurs.

## Uniform error for every exact moment order

Let

$$
m_{p,w}=\int x^p\,d\nu_w
=\mathbb E\frac1D\sum_jw(E_j)a_j^{2p},
\qquad p\ge0,
$$

and put $\alpha_{p,w,\eta}=\alpha_{w,x^{p-1},\eta}$ for $p\ge1$. Equation (6) gives

$$
\boxed{
\kappa_N\alpha_{p,w,\eta}
=m_{p-1,w}-m_{p,w}-e_{p,w,\eta},
\qquad
e_{p,w,\eta}=\int x^{p-1}\,d\rho_{w,\eta}\ge0.
}
\tag{9}
$$

Define $\delta_{w,\eta}=\rho_{w,\eta}([0,1])$. With $\overline f_\eta$ from the unweighted current record and $m_1=m_{1,1}$,

$$
\boxed{0\le\delta_{w,\eta}\le\delta_{1,\eta}=\overline f_\eta-m_1.}
\tag{10}
$$

All orders, including orders depending on $N$, satisfy

$$
\boxed{
e_{p,w,\eta}\le
\min\left\{
\delta_{w,\eta},\,
m_{p-1,w}-m_{p,w},\,
\gamma_p,\,
\sqrt{\delta_{w,\eta}(m_{2p-2,w}-m_{2p-1,w})}
\right\},
}
\tag{11}
$$

where $\gamma_1=1$ and $\gamma_p=(p-1)^{p-1}/p^p\le1/p$ for $p\ge2$.

The first two bounds follow from positivity and (6). The third uses $R_{j,\eta}\le1-x_j$ and the maximum of $x^{p-1}(1-x)$. For the fourth, apply Cauchy–Schwarz to

$$
x_j^{p-1}R_{j,\eta}
=x_j^{p-1}\sqrt{1-x_j}\,
\frac{R_{j,\eta}}{\sqrt{1-x_j}},
$$

with the quotient defined as zero at $x_j=1$. Its second squared factor is at most $R_{j,\eta}$, which proves (11) after averaging with $w(E_j)$.

As $\eta\downarrow0$ at fixed $N$, monotone convergence gives

$$
\kappa_N\alpha_{p,w,\eta}\uparrow m_{p-1,w}-m_{p,w}.
\tag{12}
$$

This limit is well defined without assuming convergence of the weighted current in Gaussian $L^2$.

At the controlled resolution $\eta_N=r_N/\sqrt N$, $r_N=b\log\log N/\log N$ from the unweighted record, the actual iid estimate there and $m_1=O(N^{-1})$ give

$$
\delta_{1,\eta_N}=g r_N+o(r_N),
\qquad g=\int_0^\infty c(t)^2\,dt>0.
\tag{13}
$$

Thus (9)–(11) give a quantitative finite-resolution approximation to every central-band moment decrement simultaneously. At orders $p\asymp N$, the universal $1/p$ bound is smaller than the logarithmic-resolution total mass, while the final bound retains any additional high-moment decay. Neither bound is automatically small enough to absorb the exponential eigenvalue count.

## A summable bound for the whole higher moment regression

The established iid weak bilinear estimate gives $m_{1,w}\le m_1\le1/(N-1)$. Positivity of the regression measure makes this a collective estimate on every order $p\ge2$, rather than only a separate bound at each order:

$$
\begin{aligned}
\kappa_N\sum_{p=2}^\infty\alpha_{p,w,\eta}
&=\int_{[0,1)}\frac{x}{1-x}\,d\lambda_{w,\eta}(x)\\
&\le\int x\,d\nu_w(x)=m_{1,w}.
\end{aligned}
$$

The measure $\lambda_{w,\eta}$ has no atom at $x=1$ because its row weight is at most $1-x$. Therefore

$$
\boxed{
\sum_{p=2}^\infty\alpha_{p,w,\eta}
\le\frac{N}{32(N-4)},
\qquad
\sum_{p=2}^\infty
\mathbb E\|Q_{w,x^{p-1},\eta}^{[1]}\|_2^2
\le\frac{N}{32(N-4)(N-1)}.
}
\tag{14}
$$

The second inequality uses (8) and $\sum\alpha_p^2\le(\sum\alpha_p)^2$. Both estimates are uniform in $\eta>0$, in the bounded spectral weight $0\le w\le1$, and in the number of moment orders retained. In particular the total first-chaos energy of the entire higher-moment hierarchy is $O(N^{-1})$, in contrast to the order-$N$ first-chaos energy of the unweighted current $p=1$ at small resolution.

These bounds control the regression components only. They neither bound nor discard the higher Gaussian-chaos part of any weighted current.

## A direct threshold formulation

Equation (7) also permits $h=\mathbf1_{[\epsilon^2,\rho]}$ for $0<\epsilon^2<\rho<1$. For the hard band weight $w=\mathbf1_{[-1,1]}$,

$$
\nu_w([\epsilon^2,\rho])
\le\frac1{1-\rho}
\left[
\kappa_N\alpha_{w,\mathbf1_{[\epsilon^2,\rho]},\eta}
+\rho_{w,\eta}([\epsilon^2,\rho])
\right].
\tag{15}
$$

Consequently, writing the maximum over an empty band as zero for this auxiliary statement,

$$
\begin{aligned}
\Pr\left[\max_{|E_j|\le1}|a_j|>\epsilon\right]
\le{}&\Pr\left[\max_{|E_j|\le1}a_j^2>\rho\right]\\
&+\frac D{1-\rho}
\left[
\kappa_N\alpha_{w,\mathbf1_{[\epsilon^2,\rho]},\eta}
+\rho_{w,\eta}([\epsilon^2,\rho])
\right].
\end{aligned}
\tag{16}
$$

The original task's empty-band failure probability must still be added when translating this auxiliary maximum to its discrepancy convention; that probability is already known to vanish. The point of (15)–(16) is that a hard central band and a hard amplitude interval enter an exact iid regression without generating a selector-derivative boundary. A useful bound on the threshold regression and a sufficiently small weighted residual are still required.

The current advance is the positive measure hierarchy (6)–(9), its simultaneous resolution error (11)–(13), and the collective iid estimate (14). It connects the exact high moments to bounded finite-resolution currents while keeping the necessary remainder visible. It does not turn the available logarithmic trace resolution into control of the eigenstate supremum.

The subsequent [finite coefficient-noise comparison](finite-noise-dephasing.md) keeps the full threshold current and positive residual, including all higher chaos, and proves exponential relative-energy contraction after dephasing in a sufficiently refreshed Hamiltonian. It allows selection using the original disorder. It does not compare the two adaptive selectors or reduce the residual's trace in the original Hamiltonian.
