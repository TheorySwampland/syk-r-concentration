# Positive current hierarchy for transfer moments

Status: exact identities reduce every single-Majorana even transfer moment to a positive current. The subsequent [sixth-current concentration theorem](sixth-current-concentration.md) now proves $\|P_R(L^2Q_3-37888I)P_R\|_{L^2(\mathrm{op})}=O_R(L^{-1/2})$ for every fixed broad central band. That note is the authoritative completed-batch summary, linking the full second-, fourth-, and sixth-chaos estimates and their retained finite certificates. The full cubic sixth transfer moment and the original strong subsystem ETH assertion remain unresolved. All new derivations await independent review.

The [entry](../ENTRY.md) was read in full. The [fourth current limit](fourth-chaos-operator.md), [quartic-square bound](quartic-square-channel.md), and [rooted moment theorem](dynamical-limit.md) are retained inputs.

## Exact current

Let $G$ be variance-one quartic Gaussian SYK on $L$ Majoranas. Write $\delta=\operatorname{ad}_G$, $\mathcal N$ for Clifford degree, $d_i=\tfrac12[\gamma_i,G]$, and $P_E=\mathbf1_{\{E\}}(G)$. Define, for every integer $r\ge1$,

$$
Q_r=\sum_i(\delta^{r-1}d_i)^\dagger(\delta^{r-1}d_i)
=\frac14\sum_i(\delta^r\gamma_i)^\dagger(\delta^r\gamma_i)\ge0.
\tag{1}
$$

In particular,

$$
Q_1=4qI+2R_4,\qquad Q_2=J,
\qquad q=\tau G^2,\quad R_4=\mathsf P_4(G^2),
$$

where $J=\sum_i[G,d_i]^2$ is the previously studied fourth-transfer current.

For $A=G-E$, the degree product rule gives

$$
\mathcal N(A^{2r})=8rA^{2r-1}G
+2\sum_i\sum_{a+b+c=2r-2}A^a d_iA^b d_iA^c.
$$

After compression by $P_E$, only $a=c=0$ survives. Since $d_i^\dagger=-d_i$ and $A^{r-1}d_iP_E=\delta^{r-1}d_iP_E$,

$$
\boxed{\quad
P_E\mathcal N((G-E)^{2r})P_E=-2P_EQ_rP_E.
\quad}
\tag{2}
$$

The single-Majorana conjugation channel satisfies $\Sigma_1=I-2\mathcal N/L$ on the even algebra. Thus (2) is equivalent to

$$
\boxed{\quad
P_E\Sigma_1((G-E)^{2r})P_E=\frac4L P_EQ_rP_E.
\quad}
\tag{3}
$$

These are identities on the whole eigenspace, including degeneracy. They retain the same scalar $E$ before applying the degree operator.

## Uniform current upper bound

Let $T_\rho$ be the unital completely positive Majorana sign-noise map, $T_\rho(\Gamma_S)=\rho^{|S|}\Gamma_S$, for $0\le\rho\le1$. If $Z_i$ are odd Clifford polynomials and $D_{ij}=\partial_jZ_i$, Clifford Euler reconstruction has the exact integral form

$$
Z_{\rm col}=\left(\int_0^1 T_\rho(D)\,d\rho\right)\gamma_{\rm col}.
\tag{4}
$$

A degree-$s$ component of $Z_i$ has derivative degree $s-1$, and its integral coefficient is $\int_0^1\rho^{s-1}d\rho=1/s$. This proves (4), including a mixture of odd degrees. Complete positivity at the block-matrix level implies

$$
\|Z_{\rm col}\|\le\sqrt L\|D\|.
$$

For $Z_i=\delta^r\gamma_i$, the supplied Jacobian convention is $D=(-1)^r r!F_r$. Consequently, on the one event where $\|F_r\|\le\kappa_L^r$ holds simultaneously for all $r\ge1$,

$$
\boxed{\quad
Q_r\le\frac L4(r!)^2\kappa_L^{2r}I,
\qquad
\kappa_L=133\sqrt{\frac{L^3}{6\binom L4}}=O(L^{-1/2}).
\quad}
\tag{5}
$$

That event has failure at most $2e^{-L}$, by the supplied Jacobian theorem already used in [channel-fourth-moment.md](channel-fourth-moment.md). Formula (4) avoids a growing constant from separating the Clifford grades. The companion [exponential-tail argument](channel-exponential-tail.md) applies the same reconstruction to the cubic product.

For the sixth current specifically,

$$
0\le Q_3\le9L\kappa_L^6I=O(L^{-2})I.
\tag{6}
$$

This is a full-space operator upper bound, not just a trace estimate. It does not identify its scalar limiting value.

## Exact scalar mean

Let $m_{L,1,2r}$ be the annealed single-Majorana moment of $\operatorname{ad}_{\sqrt L G}$. Wick contraction makes $\mathbb E Q_r$ scalar: every interaction support occurs an even number of times in a paired word, so the final Clifford product in each summand of (1) is scalar. Taking the normalized trace and using label symmetry gives the exact identity

$$
\boxed{\quad
\mathbb E Q_r=\frac{m_{L,1,2r}}{4L^{r-1}}I.
\quad}
\tag{7}
$$

The established finite-order rooted estimate gives $m_{L,1,2r}=16^r a_r+O_r(L^{-1})$ for fixed $r$, with $a_1=1$, $a_2=4$, and $a_3=37$. Hence

$$
\mathbb E Q_3=
\left(\frac{37888}{L^2}+O(L^{-3})\right)I,
\qquad 37888=\frac{37\cdot16^3}{4}.
\tag{8}
$$

The scalar mean is compatible with substantial realization-dependent operator fluctuations. No replacement of $Q_3$ by (8) inside a disorder-dependent eigenspace has been made.

## Positive central lower bound

There is an exact operator-valued moment constraint. Define the columns

$$
V_0=(d_iP_E)_i,\qquad V_2=((G-E)^2d_iP_E)_i.
$$

Their Gram matrix is positive and, using (1), equals

$$
\begin{pmatrix}
P_EQ_1P_E&P_EQ_2P_E\\
P_EQ_2P_E&P_EQ_3P_E
\end{pmatrix}\ge0.
\tag{9}
$$

When $P_EQ_1P_E$ is invertible on $\operatorname{Ran}P_E$, its Schur complement yields

$$
\boxed{\quad
P_EQ_3P_E\ge
(P_EQ_2P_E)(P_EQ_1P_E)^{-1}(P_EQ_2P_E).
\quad}
\tag{10}
$$

The established estimates give, uniformly over $|E|\le R$ for each fixed $R$,

$$
P_EQ_1P_E=4P_E+O_{\Pr}(L^{-1/2}),\qquad
LP_EQ_2P_E=256P_E+O_{\Pr,R}(L^{-1/2}).
$$

Thus there are random $\epsilon_L=O_{\Pr,R}(L^{-1/2})$ such that, simultaneously on every such eigenspace,

$$
\boxed{\quad
L^2P_EQ_3P_E\ge(16384-\epsilon_L)P_E.
\quad}
\tag{11}
$$

The coefficient is $256^2/4=16384$. By (3), the corresponding single-Majorana sixth transfer moment is at least $(65536-o_{\Pr}(1))/L^3$, uniformly in those eigenspaces. The limiting scalar moment suggested by (8) is the larger value $151552/L^3$.

More generally, the scalar measure associated with any unit vector in a central eigenspace and the positive operator-valued measure $P_E\Sigma_1(E_G(d\lambda))P_E$ obeys the usual positive-moment log-convexity. Combining its second and fourth moment limits gives, for every fixed $r\ge2$,

$$
L^{r-1}P_EQ_rP_E\ge
\bigl(4\cdot64^{r-1}-o_{\Pr,R}(1)\bigr)P_E.
\tag{12}
$$

For clarity, this follows pointwise for every unit vector from
$m_{2r}\ge m_4^{r-1}/m_2^{r-2}$, then uses the uniform operator estimates for $m_2$ and $m_4$. It does not invoke operator convexity of arbitrary powers.

## Sixth current derivative

Put $x_i=[G,d_i]$, $y_i=[G,x_i]$, and $H_{ij}=\partial_jd_i$. The new positive current is $Q_3=-\sum_i y_i^2$. Its exact derivative is

$$
\boxed{\quad
\partial_j y_i
=2\{d_j,x_i\}+\{d_i,x_j\}+[G,[G,H_{ij}]].
\quad}
\tag{13}
$$

Indeed $\partial_jx_i=\{d_j,d_i\}+[G,H_{ij}]$, and differentiating the next commutator adds $\{d_j,x_i\}$ before applying $\operatorname{ad}_G$ to that expression. Equation (13) exhibits the second Hessian current and the mixed gradient-current anticommutator that replace the preceding fourth-order Hessian structure.

The operators $y_i$ are real anti-Hermitian Clifford polynomials of degrees three and seven. Therefore $Q_3$ has Clifford degrees zero, four, eight, and twelve, and Gaussian chaoses zero, two, four, and six. The desired central limit, now established by the [complete concentration proof](sixth-current-concentration.md), is

$$
\sup_{E\in\operatorname{spec}(G)\cap[-R,R]}
\|P_E(L^2Q_3-37888I)P_E\|\longrightarrow0
\tag{14}
$$

in probability, with the stronger broad-band operator $L^2$ rate stated at the start. The Jacobian bound alone only controls the natural $L^{-2}$ size. The completed proof separately bounds all nonconstant Gaussian chaoses, using the fourth-chaos central lift, sparse Gaussian frames, and the finite eight-edge tensor contraction certificate. None is discarded merely because its disorder mean vanishes.

## Cubic sixth-moment interface

For the cubic channel, its first degree-operator term is exactly $12P_EQ_3P_E/L$. The proved limit (14) fixes its contribution to the rescaled sixth moment at $454656$. The scalar convolution target is

$$
m_6(\mu^{*3})
=3(151552)+90(1024)(16)+90(16)^3
=2297856.
$$

The [subsequent full cubic sixth-transfer calculation](cubic-sixth-transfer-reduction.md) now controls both remaining degree terms. It retains the positive correction $960L P_EK_3^\dagger K_3P_E$ above the scalar value $2297856$, where $K_3=\sum_i d_i[G,d_i]$. Proving its uniform central column decay is a new requirement; the normalized trace bound alone does not supply it. The scalar cubic sixth-moment limit and the original exact-eigenstate subsystem assertion therefore remain unresolved.
