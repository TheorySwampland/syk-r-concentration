# Growing Gaussian moment of the odd current

Status: the actual iid quartic model satisfies a sub-Gaussian trace-moment estimate for the degree-eight odd current through moment order proportional to the square of the Majorana count. The estimate gives exponentially small exceptional fractions for the exact-eigenspace column square. It does not control the largest column when the scaled threshold tends to zero. The argument uses the existing Gaussian derivative frame, a new dimension-uniform estimate for its growing moments, and an elementary integration-by-parts recurrence. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Write $M=\binom L4$, let $\tau$ be the full normalized spin trace, and use

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,
\qquad H_{ij}=\partial_j\partial_iG,
\qquad V=V_8=-2\mathsf P_8\sum_{i,j}d_iH_{ij}d_j.
$$

The exterior derivatives defining $d_i=\partial_iG$ and $H_{ij}$ are distinct from the Gaussian-coordinate derivatives below. The operator $V$ is Hermitian and belongs to pure third Gaussian chaos. No spectral projector is differentiated or treated as independent of the Gaussian coefficients.

## Uniform moment bound

There is an absolute constant $C$ such that, for every sufficiently large even $L$ and every integer $m\ge1$,

$$
\boxed{
\mathbb E\tau V^{2m}
\le
\left[
\frac{Cm}{L^2}\left(1+\frac m{L^2}\right)^2
\right]^m.
}
\tag{1}
$$

In particular, throughout $1\le m\le cL^2$ for any fixed $c$, the bracket is at most $C_c m/L^2$. Constants in (1) do not conceal dependence on $m$. The same estimate, with a harmless change of $C$, holds in either parity sector: for an even positive operator its normalized parity trace is at most twice its full normalized trace.

The exact trace mean from [odd-current-trace.md](odd-current-trace.md) fixes the second moment more precisely, $\mathbb E\tau V^2=t_L\sim1536/L^2$. Equation (1) supplies a different piece of information: control while $m$ grows with $L$.

## Hessian concentration

The Hessian block is a linear function of the real Gaussian coefficient vector. Its operator norm has the global Euclidean Lipschitz constant

$$
\boxed{
\|H(g)-H(h)\|\le\sqrt{\frac{6L}{M}}\,\|g-h\|_2.
}
\tag{2}
$$

To prove this, a real quadratic Clifford operator $A$ has an orthogonal normal form with $L/2$ commuting quadratic terms. Cauchy–Schwarz in that normal form gives

$$
\|A\|^2\le\frac L2\,\tau(A^\dagger A).
\tag{3}
$$

For any operator block matrix, its operator norm is bounded by the Frobenius norm of the matrix of its entry norms. Each quartet coefficient occurs in twelve ordered Hessian entries. Consequently

$$
\begin{aligned}
\|H(g)-H(h)\|^2
&\le\sum_{i,j}\|H_{ij}(g)-H_{ij}(h)\|^2\\
&\le\frac L2\sum_{i,j}\tau\bigl[(H_{ij}(g)-H_{ij}(h))^\dagger(H_{ij}(g)-H_{ij}(h))\bigr]\\
&=\frac{6L}{M}\,\|g-h\|_2^2.
\end{aligned}
\tag{4}
$$

This proof does not amplify the scalar quadratic estimate by treating its coefficients as arbitrary auxiliary operators; it applies (3) separately to the actual scalar-coefficient entries and then sums their squared norms.

The supplied Jacobian event, in the [physical Hessian form](derivative-current-flattening.md), gives $\|H\|\le C/\sqrt L$ with probability at least $1-2e^{-L}$. Hence the median of $\|H\|$ is $O(L^{-1/2})$. Gaussian concentration for a Lipschitz scalar function, applied with (2), yields for every real $q\ge1$

$$
\boxed{
\|H\|_{L^q(\mathrm{op})}
\le C\left(L^{-1/2}+\sqrt q\,L^{-3/2}\right).
}
\tag{5}
$$

For clarity, the only concentration fact used here is the standard Gaussian Lipschitz estimate: the $L^q$ distance from a median is at most $C\ell\sqrt q$ for a function with Lipschitz constant $\ell$. Integrating its Gaussian tail proves (5). The supplied event supplies a median bound, so no uncontrolled growing moment on its exceptional set is used.

## Growing derivative frame

Put

$$
\mathcal D=\sum_{|I|=4}(\partial_{g_I}V)^2\ge0.
$$

The [sparse derivative-frame proof](odd-current-lower-chaos-square.md) gives the deterministic inequality

$$
\|\mathcal D\|
\le\frac C M\left(L^3\|b_{\rm col}\|^2+L^2\|d_{\rm col}\|^4\right),
\qquad
b_i=\mathsf P_5\sum_jH_{ij}d_j.
\tag{6}
$$

The fixed Clifford projection is completely bounded, so $\|b_{\rm col}\|\le C\|H\|\|d_{\rm col}\|$. The right exterior Euler identity for the degree-three operator $d_i$ reads

$$
\sum_jH_{ij}\gamma_j=3d_i.
$$

Since the Majorana column has norm $\sqrt L$, it follows deterministically that

$$
\|d_{\rm col}\|\le\frac{\sqrt L}{3}\|H\|.
\tag{7}
$$

Substitution into (6), using $L^4/M\le C$, proves

$$
\boxed{
\|\mathcal D\|\le C\|H\|^4,
\qquad
\|\mathcal D\|_{L^m(\mathrm{op})}
\le\frac C{L^2}\left(1+\frac m{L^2}\right)^2
\quad(m\ge1).
}
\tag{8}
$$

The second inequality follows from (5) at $q=4m$ and $(1+\sqrt x)^4\le4(1+x)^2$. Unlike a fixed-chaos hypercontractive estimate, this remains $O(L^{-2})$ all the way through $m=O(L^2)$.

## Trace integration by parts

Let $\mathcal N_g=-\Delta_g+g\cdot\nabla_g$. Since $\mathcal N_gV=3V$, Gaussian integration by parts and the product rule give the exact recurrence

$$
3\mathbb E\tau V^{2m}
=\sum_{r=0}^{2m-2}\mathbb E\sum_I
\tau\left[(\partial_{g_I}V)V^r(\partial_{g_I}V)V^{2m-2-r}\right].
\tag{9}
$$

The matrix factors retain their written order. To bound each summand, diagonalize $V$ at the fixed coefficient value and put $A_I=\partial_{g_I}V=A_I^\dagger$. For $q=2m-2>0$, the absolute value of its scalar eigenbasis sum is bounded by

$$
\frac1D\sum_{I,a,b}|(A_I)_{ab}|^2|\lambda_b|^r|\lambda_a|^{q-r}
\le\tau(\mathcal D|V|^q).
\tag{10}
$$

Indeed, apply weighted arithmetic–geometric mean to the two eigenvalue magnitudes, and then exchange $a,b$ in one resulting sum. Hermiticity gives $|(A_I)_{ab}|^2=|(A_I)_{ba}|^2$. For $m=1$, (10) is simply $\sum_I\tau A_I^2=\tau\mathcal D$.

Writing $F_m=(\mathbb E\tau|V|^{2m})^{1/(2m)}$, positivity, normalized trace Hölder, and disorder Hölder give

$$
\begin{aligned}
3F_m^{2m}
&\le(2m-1)\mathbb E\bigl[\|\mathcal D\|\,\tau|V|^{2m-2}\bigr]\\
&\le(2m-1)\|\mathcal D\|_{L^m(\mathrm{op})}F_m^{2m-2}.
\end{aligned}
$$

Thus

$$
\boxed{
F_m^2\le\frac{2m-1}{3}\|\mathcal D\|_{L^m(\mathrm{op})}.
}
\tag{11}
$$

Equations (8) and (11) prove (1). This argument is independent of a Wick-pairing estimate. The complementary [coefficient-graph derivation](odd-current-growing-trace-moment.md) provides a direct support-count route for smaller growing moment orders.

## Exact-source consequence and limit

For any spectral subset $\mathcal C$ of $G$, define its positive energy pinching

$$
A_{\mathcal C}=\sum_{E\in\mathcal C}P_EV^2P_E.
$$

Schatten contraction of pinching and compression gives $\tau A_{\mathcal C}^m\le\tau V^{2m}$. This holds realization by realization, with no independence assumption on the exact spectral projections. Therefore

$$
\mathbb E\tau\mathbf1_{\{LA_{\mathcal C}>\epsilon\}}
\le\inf_{m\ge1}
\left[
\frac{Cm}{\epsilon L}\left(1+\frac m{L^2}\right)^2
\right]^m.
\tag{12}
$$

Choose $m=\lfloor c\epsilon L\rfloor$ with a sufficiently small absolute $c$. There are absolute positive constants $c_0,c_1,C_0$ such that

$$
\boxed{
\mathbb E\tau\mathbf1_{\{LA_{\mathcal C}>\epsilon\}}
\le C_0e^{-c_1\epsilon L},
\qquad C_0/L\le\epsilon\le c_0L.
}
\tag{13}
$$

The same bound holds for the fraction of diagonal column squares $L\|V\psi_j\|^2>\epsilon$ in any energy eigenbasis, including a basis selected after seeing the coefficients: scalar Jensen bounds the count by the same trace moment. In a degenerate energy block, (12) directly counts the high eigenvalues of the full Gram compression $P_EV^2P_E$, rather than only a preselected diagonal.

For example, $\epsilon=L^{-\alpha}$ with fixed $0<\alpha<1$ gives an exceptional fraction of order $\exp[-cL^{1-\alpha}]$ in expectation. Markov's inequality gives the same exponent up to a factor of two for a high-probability fraction bound. These fractions are normalized by the full spin dimension, or by a parity dimension when using the parity version of (1); an assertion normalized by a central-band dimension needs its level-count lower bound as well.

The dimension is exponential in $L$. Consequently (13) still leaves exponentially many possible exceptional source directions when $\epsilon\to0$. Even the moment scale $(Cm/L^2)^m$ at all orders optimizes to an order-one upper bound for $L\|A_{\mathcal C}\|$, rather than a vanishing one. The [central moment barrier](odd-current-central-moment-barrier.md) gives the exact pinching argument and a quantitative trace-information example explaining this limitation. No full-column maximum is inferred from (13).

The remaining target is unchanged: central compression of $\mathcal T_{16}=\Pi_6\mathsf P_{16}(V^2)$ at $o(L^{-1})$. The present estimate strengthens iid positive information about its associated Gram square but does not close that target or the scalar cubic-sixth limit.
