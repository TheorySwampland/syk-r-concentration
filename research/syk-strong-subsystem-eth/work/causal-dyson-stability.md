# Exponential scalar Dyson response

Status: the limiting scalar response decays exponentially in time, without a sign assumption, and small integrable perturbations of its memory kernel have a quantitative causal stability bound. An exact finite-bath zero-frequency atom prevents uniform global-in-time convergence of the finite-bath scalar Green function to that limit. None of these statements estimates the correlated operator error in the full impurity equation. New deductions await independent review.

## Input

Use the limiting covariance and memory

$$
c(t)=\widehat\mu(t),\qquad \phi(t)=c(t)^3,
\qquad
c'(t)=-16(\phi*c)(t),\quad c(0)=1,
$$

where convolution is causal on $[0,\infty)$. The [global regularity theorem](dyson-global-regularity.md) proves $\phi\in L^1(\mathbb R)$, and that $\nu=\mu^{*3}$ has a continuous density $g$ strictly positive at every real frequency. Define

$$
\Phi(z)=\int_0^\infty e^{-zt}\phi(t)\,dt,
\qquad
G(z)=\int_0^\infty e^{-zt}c(t)\,dt
=\frac1{z+16\Phi(z)},\qquad \operatorname{Re}z>0.
\tag{1}
$$

At this stage the integral for $G$ is justified by $|c|\le1$ and positive damping. Absolute integrability of $c$ is proved below, rather than assumed.

## A causal convolution theorem

The half-line Paley–Wiener theorem for an integrable convolution kernel states that its causal resolvent $r$, defined by $r+k*r=k$, belongs to $L^1(\mathbb R_+)$ precisely when $1+\widehat k(z)$ has no zero on the closed right half-plane. Here $\widehat k$ denotes the Laplace transform. This is Theorem 2.4.1, printed page 45, of Gripenberg, Londen and Staffans, [*Volterra Integral and Functional Equations*](https://api.pageplace.de/preview/DT0400.9780511831041_A24404801/preview-9780511831041_A24404801.pdf#page=69), Cambridge University Press, 1990.

Take $e(t)=e^{-t}$ and

$$
k=16e*\phi-e.
$$

This is an $L^1$ kernel. Variation of constants in the differential equation gives

$$
c+k*c=e,
\qquad
1+\widehat k(z)=\frac{z+16\Phi(z)}{z+1}.
\tag{2}
$$

For $z=\eta-i\omega$ with $\eta>0$, the positive spectral measure $\nu$ gives $\operatorname{Re}\Phi(z)>0$. Therefore $\operatorname{Re}(z+16\Phi(z))>0$. On the imaginary axis, integrability of $\phi$ gives continuous boundary values and

$$
\operatorname{Re}\Phi(-i\omega)=\pi g(\omega)>0.
$$

Thus the numerator in (2) has no zero anywhere on the closed right half-plane. The causal convolution theorem applies. Its resolvent $r$ is integrable, and the unique local solution of (2) is

$$
c=e-r*e.
$$

Consequently

$$
\boxed{c\in L^1(\mathbb R),\qquad
L:=\int_0^\infty|c(t)|\,dt<\infty.}
\tag{3}
$$

Evenness gives the whole-line assertion. This proof never assumes that $c(t)$ stays nonnegative. This step supplies integrability; the nonlinear bootstrap below gives exponential decay. No numerical upper bound for $L$ is established.

The Volterra equation and Young's inequality also give

$$
c'\in L^1(\mathbb R_+),\qquad
\|c'\|_1\le16\|\phi\|_1L.
$$

For any Banach-space-valued causal forcing $F$ and $1\le p\le\infty$, the scalar response $x=c*F$ therefore obeys the global bound

$$
\boxed{\|x\|_{L^p(\mathbb R_+)}\le L\|F\|_{L^p(\mathbb R_+)}.}
\tag{4}
$$

This is a scalar-memory response estimate. It does not erase a full-system unitary resolvent contained in the forcing.

## Small integrable memory perturbation

Let $\widetilde\phi=\phi+\delta\phi$ with $\delta\phi\in L^1(\mathbb R_+)$, and let $\widetilde c$ solve the corresponding causal initial-value equation with value one at zero. The exact resolvent identity is

$$
\widetilde c=c-16c*\delta\phi*\widetilde c.
$$

If $q=16L\|\delta\phi\|_1<1$, its Neumann series in the causal $L^1$ convolution algebra gives

$$
\boxed{
\|\widetilde c\|_1\le\frac L{1-q},
\qquad
\|\widetilde c-c\|_1
\le\frac{16L^2\|\delta\phi\|_1}{1-16L\|\delta\phi\|_1}.
}
\tag{5}
$$

No positivity assumption on the perturbation is needed for this local stability statement. Applying it to finite baths would require the displayed $L^1$ hypothesis; small error on a logarithmic time interval does not supply it.

## Exponential decay without a sign assumption

The nonlinear relation $\phi=c^3$ improves the integrable response to exponential decay:

$$
\boxed{\text{There exist }\delta,C>0\text{ such that }
\int_0^\infty e^{\delta t}|c(t)|\,dt<\infty,
\qquad |c(t)|\le Ce^{-\delta|t|}.}
$$

The constants are existential. The proof does not assume complete monotonicity, a nonnegative covariance, or a Markov approximation.

Choose a sufficiently large $T_0$ and split

$$
\phi_0=\phi\mathbf1_{[0,T_0]},\qquad
\phi_1=\phi\mathbf1_{(T_0,\infty)}.
$$

Because $\phi\in L^1$ and $c(t)\to0$, choose the same $T_0$ so that

$$
16L\|\phi_1\|_1\le\frac12,
\qquad
\varepsilon:=\sup_{t>T_0}|c(t)|,
\qquad
64(4L)^2\varepsilon^2<1.
$$

Let $c_0$ be the scalar Green function for the compactly supported memory $\phi_0$. Equation (5) gives $\|c_0\|_1\le2L$. Its denominator

$$
D_0(z)=z+16\widehat\phi_0(z)
$$

has no zero on $\operatorname{Re}z\ge0$. For example, factor it as $(z+16\Phi(z))(1-16G(z)\widehat\phi_1(z))$ and use $|G(z)|\le L$ there.

Compact support makes $D_0$ entire. On $\operatorname{Re}z\ge-1$, one has $|\widehat\phi_0(z)|\le e^{T_0}\|\phi_0\|_1$, so zeros in that strip stay in a fixed compact set. Since there are no zeros on the imaginary axis, there is a $\delta_0\in(0,1)$ such that $D_0$ is zero-free throughout $\operatorname{Re}z\ge-\delta_0$.

The preconditioned kernel $k_0=16e*\phi_0-e$ has an exponential tail. Apply the same half-line convolution theorem to $e^{\delta_0t}k_0$, or use its weighted Corollary 2.4.2, to obtain $e^{\delta_0t}c_0\in L^1$. After reducing $\delta_0$ to a positive $\delta$, dominated convergence gives

$$
a:=\int_0^\infty e^{\delta t}|c_0(t)|\,dt\le4L.
$$

The exact causal identity for the actual solution is

$$
c=c_0-16c_0*\phi_1*c.
$$

For finite $T$, put $X_T=\int_0^T e^{\delta t}|c(t)|\,dt$. Since $|\phi_1(t)|\le\varepsilon^2|c(t)|$, the finite-interval convolution inequality gives

$$
X_T\le a+16a\varepsilon^2X_T^2.
$$

This estimate is valid before assuming that the full weighted integral is finite. The quadratic on the right has two distinct positive fixed points because $64a^2\varepsilon^2<1$. The function $X_T$ is continuous, nondecreasing, and starts at zero. The inequality forbids it from entering the interval between those two fixed points. It therefore remains below the smaller one, which is at most $2a$. Letting $T\to\infty$ proves the weighted integrability.

Finally $|c|\le1$ implies $\|e^{\delta\cdot}\phi\|_1\le\|e^{\delta\cdot}c\|_1$. The Volterra equation yields

$$
\int_0^\infty e^{\delta t}|c'(t)|\,dt
\le16\|e^{\delta\cdot}\phi\|_1
\|e^{\delta\cdot}c\|_1<\infty.
$$

Since $c(t)\to0$, integrating its derivative from $t$ to infinity gives the pointwise exponential bound. The limiting spectral density consequently has an analytic continuation to a nonzero strip about the real frequency axis, by the absolutely convergent Fourier integral for $c$.

## A finite-bath zero-frequency obstruction

The specific auxiliary bath for the original subsequence has $n=N-1=8k+1$ Majoranas in the canonical tracial algebra. Let $\mu_n$ be the deterministic annealed spectral measure of one evolved Majorana. Its zero-frequency atom has strictly positive mass

$$
w_n:=\mu_n(\{0\})>0
\tag{6}
$$

for each such finite $n$. No lower bound uniform in $n$ is claimed.

Here is an elementary witness proving positivity. In a single irreducible block of $\mathrm{Cl}_{8k+1}$, the last Majorana is, up to sign, the parity of the first $8k$ Majoranas. On those $8k$ modes choose $k$ disjoint eight-Majorana blocks. Within each block, the four quartic supports

$$
1234,\quad1256,\quad1357,\quad1278
$$

are independent and mutually commuting. Their joint eigenspaces on eight Majoranas have dimension one. Give all $4k$ stabilizers distinct sufficiently separated weights, such as consecutive powers of three. The resulting quartic Hamiltonian has a simple full spectrum and commutes with the last Majorana, whose eigenstate diagonal values are then $\pm1$.

A sufficiently small open coefficient neighborhood retains simplicity and a positive diagonal weight for that Majorana. The iid Gaussian coefficient law assigns positive probability to this neighborhood. Spin invariance transfers the positive averaged weight to any prescribed coordinate Majorana. The two canonical odd-dimensional irreducible blocks contribute the same squared matrix elements, so the conclusion also holds for the canonical trace. This proves (6).

The same witness makes the discriminant nonzero, hence the irreducible bath spectrum is almost surely simple. In that eigenbasis the atom is the averaged diagonal square. Anticommutation gives $\sum_i\langle\psi,\gamma_i\psi\rangle^2\le1$ for every unit vector, so spin invariance also yields $w_n\le1/n$. This upper bound does not locate the time scale associated with the atom.

The finite-bath scalar memory in the impurity equation is

$$
\phi_N(t)=c_{N-1}(a_Nt)^3,
\qquad a_N^2=\frac{N-4}{N-1}.
$$

Its spectral measure has an atom at zero of mass at least $w_{N-1}^3$. For real $\eta>0$, symmetry gives

$$
\Phi_N(\eta)
=\int\frac{\eta}{\eta^2+x^2}\,d\nu_N(x)
\ge\frac{w_{N-1}^3}{\eta}.
$$

Therefore the exact finite-bath scalar transfer function satisfies

$$
\boxed{
0<G_N(\eta)=\frac1{\eta+16\Phi_N(\eta)}
\le\frac{\eta}{16w_{N-1}^3}longrightarrow0
\quad(\eta\downarrow0, N\text{ fixed}).
}
\tag{7}
$$

In contrast, the limiting transfer function has

$$
G(0)=\int_0^\infty c(t)\,dt
=\frac1{16\pi g(0)}>0.
\tag{8}
$$

It follows that convergence of $G_N$ to $G$ cannot be uniform over all positive damping parameters, despite their already proved convergence away from very small damping. More quantitatively, if $g_N(t)$ denotes the finite-bath scalar Green function,

$$
\boxed{
\int_0^\infty|g_N(t)-c(t)|\,dt\ge G(0),
}
\tag{9}
$$

where the left side may be infinite. Indeed, for each $\eta>0$ the transform difference is bounded by that integral, and (7)–(8) give its limiting lower bound. Thus even the scalar comparison cannot converge globally in $L^1$ without separating a finite-size low-frequency contribution.

This does not rule out a uniform bound on $\|g_N\|_1$, nor convergence on a polynomially growing time interval. The mass $w_n$ has no established lower rate here; its upper bound alone cannot locate when (7) becomes significant.

## Exploratory sign diagnostic

The retained [Volterra probe](volterra_probe.py) and [output](volterra-probe.json) explain why the proof avoids a positivity assumption. The script integrates the unit-variance-time equation, with $u=4t$,

$$
\frac{dc}{du}=-\int_0^u c(u-v)c(v)^3\,dv,
$$

using trapezoidal convolution and an implicit trapezoidal time step. Steps $0.01$ and $0.005$ through $u=30$ both first cross below the numerical tolerance near $u=3.65$, with minima approximately $-0.00531$. These are diagnostic values, not certified enclosures of the exact solution. They discouraged a positivity-based proof; neither exponential decay nor integrability above relies on this calculation.

From the repository root, the saved calculation can be reproduced with:

```text
uv run --with numpy research/syk-strong-subsystem-eth/work/volterra_probe.py --step 0.01 0.005 --stop 30
```

No unchanged run was repeated during integration.

## Consequence for the impurity route

The infinite-bath scalar response now has exponential time decay, a genuine $L^1$ convolution bound, and an explicit stable neighborhood in the $L^1$ memory norm. The finite-bath atom shows why those results cannot simply replace the actual finite-bath Green function in an all-time argument. The correlated full Liouvillian factor in [frequency-impurity-route.md](frequency-impurity-route.md) remains an additional unresolved object even on time scales where the scalar comparison is valid.
