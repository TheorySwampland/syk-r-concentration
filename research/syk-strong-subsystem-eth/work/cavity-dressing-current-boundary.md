# Cavity dressing and the central imaginary-current boundary

Status: an actual iid calculation shows that a bounded degree-two incident-field filter can destroy the complete complex current-Gram isotropy of independent cavity vectors. The same calculation gives $\|P_A\mathsf P_6Y_{ab}P_A\|\ge1-o_{\Pr}(1)$ for every fixed broad central band. Thus a broad-band operator-smallness argument for the remaining imaginary tensor cannot establish the exact-state matrix-moment target. A separate cutoff-dressing identity shows that a perturbatively small first-order correction cannot reduce the cavity residual below its natural scale. None of these statements supplies a nonthermal exact eigenstate. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The new input is the [uniform cavity-vector square estimate](fixed-probe-noise-square.md), combined with [fixed-probe complex Gram concentration](fixed-probe-current-noise.md) and the retained physical Jacobian strip. No numerical computation or completed diagnostic was rerun.

## Cavity and current

Let $G$ be variance-one quartic SYK on $N$ Majoranas, $K=\sqrt N G$, and fix distinct labels $a,b$. Use

$$
d_c=\tfrac12[\gamma_c,G],\qquad
X_c=\frac{i\sqrt N}{2}d_c=-\frac i4[K,\gamma_c],
\qquad
Y=Y_{ab}=\frac1{2i}[X_a,X_b].
$$

All $X_c$ and $Y$ are Hermitian. For any unit vector, the imaginary current-Gram entry is

$$
\operatorname{Im}\langle X_aX_b\rangle=\langle Y\rangle.
\tag{1}
$$

For an exact state, this is the imaginary entry of the normalized first transfer matrix. The current Gram remains well defined for the other vectors constructed below, but is not identified with their transfer moment at an approximate energy.

Let $G_0$ contain precisely the quartic terms whose supports avoid $\{a,b\}$, and set $K_0=\sqrt N G_0$, $V=K-K_0$. The cavity coefficients and incident coefficients are independent. Choose a positive-parity orthonormal eigenbasis $\phi_j$ of $K_0$, measurably from the cavity alone, and write $K_0\phi_j=\lambda_j\phi_j$. A measurable choice within any degeneracy suffices.

The two retained conditional estimates imply, with failure at most $Ce^{-cN}$, simultaneously over all these basis vectors,

$$
|\langle\phi_j,Y\phi_j\rangle|\le C/N,
\qquad
\left|\|Y\phi_j\|^2-t_N\right|\le C/\sqrt N,
\qquad t_N=1-9/N+O(N^{-2}).
\tag{2}
$$

They hold more generally for any cavity-measurable family of at most $e^{\kappa N}$ vectors. The second assertion uses the exact scalar identity $\mathbb E_{\mathrm{inc}}Y^2=t_NI$, rather than only its normalized trace.

There is a common incident-only event with failure $Ce^{-cN^2}$ on which

$$
\|X_a\|,\|X_b\|\le B,
\qquad \|Y\|\le B^2.
\tag{3}
$$

Here $B$ is fixed and can be enlarged to exceed one. Its proof uses the normalized cubic norm bound and the sharp cubic coefficient Lipschitz constant $C/N$. It is not union-bounded separately over the cavity basis.

## Bounded quadratic dressing creates imaginary bias

Choose a fixed $t$ with $0<t\le(4B^2)^{-1}$, and define

$$
\psi_{j,t}=\frac{(I+tY)\phi_j}{\|(I+tY)\phi_j\|}.
\tag{4}
$$

This is a degree-two Gaussian operator filter before normalization. On (3) its singular values lie in $[3/4,5/4]$, so it has uniformly bounded condition number and preserves parity. The resulting vectors need not be mutually orthogonal.

For $m_k=\langle\phi_j,Y^k\phi_j\rangle$, the exact identity is

$$
\langle\psi_{j,t},Y\psi_{j,t}\rangle
=\frac{m_1+2tm_2+t^2m_3}{1+2tm_1+t^2m_2}.
\tag{5}
$$

By (3), $|m_3|\le B^2m_2$. Equation (2) gives $m_1=O(N^{-1})$ and $m_2=1+O(N^{-1/2})$, uniformly in $j$. The numerator is at least

$$
-O(N^{-1})+(2t-t^2B^2)(1-O(N^{-1/2})),
$$

whereas the denominator is at most $(5/4)^2$. Thus, for sufficiently large $N$, one has simultaneously for every cavity basis vector

$$
\boxed{\qquad
\operatorname{Im}\langle\psi_{j,t},X_aX_b\psi_{j,t}\rangle
=\langle\psi_{j,t},Y\psi_{j,t}\rangle\ge t/4.
\qquad}
\tag{6}
$$

The original vectors have imaginary entry $O(N^{-1})$, but their bounded quadratic dressings have a fixed positive entry. Replacing $t$ by $-t$ gives a fixed negative entry. Hence the conditional theorem is not stable under unrestricted bounded finite-degree incident-field dressing. This is an actual iid construction; no correlated comparison Hamiltonian is introduced.

## Residual at the physical scale

The same common Jacobian event gives constants depending only on the two fixed probes such that

$$
\|V\|+\|[K,Y]\|+\|[K_0,Y]\|\le C.
\tag{7}
$$

Here is the normalization and dependence check. On the even quartic algebra, removing every coefficient meeting $\{a,b\}$ is the finite pinching

$$
K_0=\frac14\sum_{T\subset\{a,b\}}U_T K U_T^\dagger,
\qquad U_T=\prod_{c\in T}\gamma_c.
$$

The retained imaginary-time strip bounds each conjugated Majorana, hence every $U_T$, and its first two physical commutators by Cauchy differentiation. Since

$$
K-U_TKU_T^\dagger=[K,U_T]U_T^\dagger,
$$

this bounds $V$. Also $X_c=-i[K,\gamma_c]/4$, so $[K,X_c]$ and then $[K,Y]$ are bounded. Finally $[K_0,Y]=[K,Y]-[V,Y]$. These are bounds on the actual same-disorder operators.

The eigenvalue equation for the cavity seed gives

$$
(K-\lambda_j)(I+tY)\phi_j
=V\phi_j+t[K_0,Y]\phi_j+tVY\phi_j.
$$

Consequently

$$
\boxed{\qquad
\|(G-\lambda_j/\sqrt N)\psi_{j,t}\|\le C_tN^{-1/2}
\qquad}
\tag{8}
$$

uniformly over the cavity basis. The construction does not improve that residual. In particular, (6) is not a counterexample for exact eigenstate matrix moments.

## The sextic tensor is large in a central compression

The square estimate in (2) gives a stronger operator consequence without using the biased filter (4). Fix $A>0$ and put $P_A=\mathbf1_{[-A,A]}(G)$. On an event of probability tending to one, the independent cavity has an eigenvalue with

$$
E_j=\lambda_j/\sqrt N\in[-A/2,A/2].
$$

This follows from the retained macroscopic Gaussian spectral law for the quartic bath; its variance differs from one by $O(N^{-1})$. All estimates (2) and (7) already hold uniformly over the full basis, so the selected index may depend on the cavity spectrum.

Both $\phi_j$ and $Y\phi_j$ have variance-one residual $O(N^{-1/2})$ at $E_j$. For the second vector,

$$
(G-E_j)Y\phi_j=Y(G-E_j)\phi_j+[G,Y]\phi_j,
$$

and (3), (7) give the claim. The distance $A/2$ to the full-band complement therefore implies

$$
\|(I-P_A)\phi_j\|+\|(I-P_A)Y\phi_j\|
\le C_A N^{-1/2}.
\tag{9}
$$

It follows that

$$
\|P_AYP_A\|
\ge\|P_AYP_A\phi_j\|
\ge\|Y\phi_j\|-C_A N^{-1/2}
\ge1-C_A N^{-1/2}
\tag{10}
$$

on the common event, for a changed constant. The last step uses (2) and $t_N=1+O(N^{-1})$.

The [global fixed-root estimate](fixed-probe-current-noise.md) gives $\|\mathsf P_2Y\|=O_{\Pr}(N^{-1/2})$, while $Y$ has only Clifford degrees two and six. Thus

$$
\boxed{\qquad
\|P_A\mathsf P_6Y_{ab}P_A\|\ge1-o_{\Pr}(1)
\qquad(A>0\text{ fixed}).
\qquad}
\tag{11}
$$

This rules out an operator-smallness upgrade on a coherent broad central band for the leading imaginary-current tensor. It leaves the actual target

$$
\sup_{E\in\operatorname{spec}(G)\cap[-A,A]}
\|P_E\mathsf P_6Y_{ab}P_E\|\longrightarrow0
$$

unresolved: a large central off-diagonal operator norm need not give any large exact-energy diagonal.

For completeness, projecting the biased vectors (4) into $P_A$ and normalizing changes their $Y$ expectation by $O_A(N^{-1/2})$, by (8) and the same band-edge argument. Therefore a fixed positive bias in (6) can also be achieved by a vector with exact full central-band support. This remains a coherent-vector assertion.

## First-order cutoff dressing cannot stay perturbatively small

There is a complementary quantitative restriction on the usual first-order resolvent correction. This statement uses the one-Majorana cavity

$$
K_0^{(a)}=\tfrac12(K+\gamma_aK\gamma_a),
\qquad V_a=K-K_0^{(a)}.
$$

For every cavity-measurable orthonormal eigenbasis $K_0^{(a)}\phi_j=\lambda_j\phi_j$, conditional one-probe Gram concentration gives

$$
\|V_a\phi_j\|^2=4+O(N^{-1})
\tag{12}
$$

simultaneously with exponentially small failure. Here $\|V_a\phi\|=2\|X_a\phi\|$. The same analytic strip gives deterministic constants on the common event,

$$
\|V_a\|\le B_0,
\qquad \|[K_0^{(a)},V_a]\|\le C_0.
\tag{13}
$$

Fix one such seed, set $A_j=K_0^{(a)}-\lambda_j$, and for any $\eta>0$ define

$$
P_\eta=\mathbf1_{[-\eta,\eta]}(A_j),\quad
R_\eta=A_j^{-1}(I-P_\eta),\quad
v=V_a\phi_j,\quad \chi=-R_\eta v.
$$

The inverse is only on the displayed spectral complement; its norm is at most $1/\eta$. No gap is assumed. The exact residual identity is

$$
(K-\lambda_j)(\phi_j+\chi)=P_\eta v+V_a\chi.
\tag{14}
$$

Put $\delta=\|\chi\|$ and $\varepsilon=\|(K-\lambda_j)(\phi_j+\chi)\|$. Equation (14) gives $\|P_\eta v\|\le\varepsilon+B_0\delta$. Also

$$
\|(I-P_\eta)v\|^2
=|\langle A_jv,R_\eta v\rangle|
\le C_0\delta,
$$

since $A_jv=[K_0^{(a)},V_a]\phi_j$. Orthogonality of the two spectral pieces proves the uniform inequality

$$
\boxed{\qquad
4-O(N^{-1})
\le C_0\delta+(\varepsilon+B_0\delta)^2.
\qquad}
\tag{15}
$$

In particular $\delta=o(1)$ and $\varepsilon=o(1)$ cannot hold simultaneously, for any choice of cutoff, even one selected using the incident coefficients. If $\delta=o(1)$, normalization of $\phi_j+\chi$ changes its residual only by $1+o(1)$, since $\chi\perp\phi_j$. Thus a perturbatively small first-order dressing cannot yield variance-one residual $o(N^{-1/2})$.

Equation (15) does not exclude an order-one or larger nonperturbative dressing. Equations (4)–(6) explain why that remaining case cannot be handled merely by reusing the independence-based current-Gram estimate: bounded quadratic dependence already produces an order-one imaginary bias. A successful transfer must control the particular correlated resolvent or exact spectral projection, including its dependence on the incident field.

## Scope

The new conclusions are the controlled failure of conditional isotropy under a simple actual-iid dressing, the central operator lower bound (11), and the cutoff-dressing inequality (15). The retained polarized central quasimodes already reach smaller residuals than (8); neither that fact nor the present calculation contradicts exact-state ETH. The distinction is exact energy dephasing, rather than an additional claim that all sufficiently accurate quasimodes are thermal.

No estimate obtained here transfers the independent-cavity complex Gram to every full exact eigenstate. The remaining possible route is a correlated spectral estimate for the specific dressed states or spectral projectors, at a scale where the exact-state distinction is retained.
