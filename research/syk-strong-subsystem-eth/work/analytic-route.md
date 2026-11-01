# Analytic route

The proposition in [the authoritative problem](../input/63-syk-strong-subsystem-eth.md) remains unresolved. This note records a quantitative interaction-specific result, its relation to the stationary hierarchy, and an exact example showing why the result is insufficient by itself.

The derivation is original work in this exploration. The claims marked proved below have complete arguments here; the finite example is additionally certified by exact integer computation. No independent review has been commissioned.

## Convention

Let $\tau=2^{-N/2}\operatorname{Tr}$ on the full spin space, $\mathcal V_s$ be the span of Clifford monomials of degree $s$, and $P_s$ the orthogonal projection in $L^2(\tau)$ onto $\mathcal V_s$. Hermitian Clifford monomials are chosen with unit square, so their coefficient Euclidean norm equals their $L^2(\tau)$ norm.

Write

$$
M=\binom N4,\qquad H=M^{-1/2}\sum_{|I|=4}J_I\Gamma_I,
\qquad \mathscr L(B)=[H,B].
$$

The sign choice for $\Gamma_I$ absorbs the minus sign in the problem's Hamiltonian. The commutator $\mathscr L$ is self-adjoint on the complex Hilbert space $L^2(\tau)$, and $\mathscr L^2$ is positive.

## Projected bilinear coercivity

**Proved.** Set

$$
d=\binom N2,\qquad
\lambda_2=\frac{8\binom{N-2}{3}}{M}
=\frac{32(N-4)}{N(N-1)}.
$$

For Gaussian quartic SYK,

$$
\left\|P_2\mathscr L^2P_2-\lambda_2 I_{\mathcal V_2}\right\|_{2\to2}
=O_{\Pr}\!\left(\frac{\lambda_2}{\sqrt N}\right).
$$

One can choose a fixed constant in this estimate so that failure probability is at most $2e^{-d}$. The norm here acts on Clifford coefficient vectors; it is not the physical operator norm on spinors.

Consequently, with probability tending to one, there is no nonzero quadratic conserved observable. More quantitatively, uniformly over Hermitian bilinears $B$,

$$
\|[H,B]\|_{2,\tau}^2
=\lambda_2\bigl(1+O(N^{-1/2})\bigr)\|B\|_{2,\tau}^2.
$$

### Derivation

For a real coefficient vector $a=(a_{ij})_{i<j}$ with $\|a\|_2=1$, let

$$
B_a=\sum_{i<j}a_{ij}\,i\gamma_i\gamma_j.
$$

Commuting a quartic monomial with a bilinear gives another quartic monomial or zero. On the real space of quartic coefficients, $i[B_a,\cdot]$ is therefore a real skew-symmetric matrix $R_a$. Up to an irrelevant sign,

$$
\|[H,B_a]\|_{2,\tau}^2=M^{-1}\|R_aJ\|_2^2.
$$

Let $C_a$ be the real antisymmetric $N\times N$ matrix with entries $(C_a)_{ij}=a_{ij}$ for $i<j$. Its operator norm is at most $1$, since its paired singular values satisfy $\sum_{r=1}^{N/2}\sigma_r(C_a)^2=\sum_{i<j}a_{ij}^2=1$. The action $R_a$ on $\Lambda^4\mathbb R^N$ is twice the exterior-power infinitesimal action of $C_a$, hence

$$
\|R_a\|\le8.
$$

Also,

$$
\operatorname{Tr}(R_a^TR_a)=8\binom{N-2}{3}=:t_N.
$$

To check the latter identity directly, a coordinate bilinear $i\gamma_i\gamma_j$ acts with coefficient of magnitude $2$ on precisely $2\binom{N-2}{3}$ quartic monomials, namely those containing exactly one of $i,j$. Distinct coordinate bilinears are orthogonal in this matrix Hilbert–Schmidt inner product: their actions change a quartic support by different two-element symmetric differences. The trace formula then follows by summing $a_{ij}^2$.

For fixed $a$, set $K_a=R_a^TR_a$. Thus

$$
\operatorname{Tr}K_a=t_N,
\qquad \|K_a\|\le64,
\qquad \operatorname{Tr}K_a^2\le64t_N.
$$

Diagonalizing $K_a$ and applying the Gaussian quadratic-form exponential-moment bound gives, for $x>0$,

$$
\Pr\!\left[
\left|J^TK_aJ-t_N\right|
>16\sqrt{t_Nx}+128x
\right]\le2e^{-x}.
$$

For completeness, if the eigenvalues are $\mu_j\ge0$, the logarithmic moment-generating function of $\sum_j\mu_j(g_j^2-1)$ is

$$
\frac12\sum_j\bigl[-\log(1-2\theta\mu_j)-2\theta\mu_j\bigr]
\le \frac{\theta^2\sum_j\mu_j^2}{1-2\theta\max_j\mu_j}
$$

for $0<\theta<(2\max_j\mu_j)^{-1}$. Exponential Markov and optimization give upper deviation $2\sqrt{x\sum_j\mu_j^2}+2x\max_j\mu_j$; the lower deviation needs only the first term. The displayed bound follows from the preceding estimates.

Take a $1/4$-net of the real unit sphere in dimension $d$ with at most $9^d$ points. For any symmetric matrix $F$, its operator norm is at most twice the maximum of $|a^TFa|$ on this net. A union bound, with $x=d\log9+u$, therefore gives

$$
\Pr\!\left[
\left\|\lambda_2^{-1}P_2\mathscr L^2P_2-I\right\|_{2\to2}
>32\sqrt{\frac{d\log9+u}{t_N}}
+256\frac{d\log9+u}{t_N}
\right]\le2e^{-u}.
$$

Since $t_N\asymp N^3$ and $d\asymp N^2$, choosing $u=d$ proves the claim.

### Meaning and limit

This distinguishes interacting quartic SYK from quadratic SYK, whose normal-mode occupation operators are nonzero bilinear conserved observables. It also locates the defect in replacing the entire double commutator by its Gaussian mean: the restriction to degree two concentrates, but the degree-six output does not.

The complete calculation in [double-commutator.md](double-commutator.md) gives, for a fixed normalized bilinear $B$,

$$
\frac{\mathbb E\|P_6\mathscr L^2B\|_{2,\tau}^2}{\lambda_2^2}
\longrightarrow\frac52,
$$

whereas

$$
\mathbb E\|(P_2\mathscr L^2P_2-\lambda_2I)B\|_{2,\tau}^2
=\frac{21504}{N^4}+O(N^{-5}).
$$

The first estimate is an obstruction to a one-step commutator certificate. It is not an obstruction to a more sophisticated elimination of the higher-degree terms.

## Stationary hierarchy

For a quartic Hamiltonian, the commutator changes even Clifford degree by $+2$ or $-2$: only intersections of sizes one and three contribute. Define $L_{rs}=P_r\mathscr LP_s$.

Let $\rho$ be any density matrix commuting with $H$, including a pure eigenstate, and write $r_s=P_s\rho$. The exact degree-four stationary equation is

$$
L_{42}r_2+L_{46}r_6=0.
$$

Multiplication by $L_{24}=L_{42}^*$ yields

$$
G_{22}r_2+T_{26}r_6=0,
\qquad
G_{22}=L_{24}L_{42},\qquad
T_{26}=L_{24}L_{46}.
$$

The proved coercivity makes $G_{22}$ invertible with norm of inverse $\sim\lambda_2^{-1}$. It does **not** make $G_{22}^{-1}T_{26}r_6$ small. The adjoint $T_{62}$ has order-$\lambda_2$ output even on a fixed bilinear, as the preceding variance shows. General bounds on degree-six coefficients of a pure state provide no vanishing estimate after this division. Moreover $r_6$ depends on the same disorder, so it cannot be treated as independent of $T_{26}$.

The next stationary equation in the same degree chain is

$$
L_{86}r_6+L_{8,10}r_{10}=0,
$$

and this hierarchy continues through coefficient degrees $2,6,10,\ldots$, constrained by commutator degrees $4,8,12,\ldots$. Closing only a finite number of levels has no demonstrated small parameter. A useful continuation would have to control how the operator norm, rather than only the coefficient Hilbert-space norm, grows under elimination.

The full Liouvillian has a large kernel: every spectral projector commutes with $H$. Therefore an unqualified spectral-gap argument for its unrestricted Schur complement cannot work. The needed information is that conserved operators with appreciable bilinear projection require a sufficiently large norm in their higher-degree extension.

## Exact finite example

The script [commutator-example.py](commutator-example.py) constructs an exact quartic Hamiltonian at $N=10$ with both properties:

* The positive-parity vacuum is a zero-energy eigenstate. Its first-mode reduced state is pure, and its trace-norm distance from $I_2/2$ is $1$.
* There is no nonzero quadratic conserved observable.

This Hamiltonian is deliberately conditioned and is not a draw from the independent Gaussian ensemble. It does not disprove the target proposition. It shows that absence of quadratic conserved charges, even strict positivity of $G_{22}$, does not imply eigenstate thermalization on its own.

### Construction and certificate

Every quartic monomial maps the vacuum to one occupation-basis vector with phase $\pm1$ or $\pm i$. Group its real coefficients according to that target vector and phase component. There are $31$ such real constraints at $N=10$. Setting one integer coefficient in each group to cancel the sum of the others makes $H|0\rangle=0$ exactly.

The script uses a fixed integer seed and coefficients, then constructs the $210\times45$ integer matrix of the map

$$
B\in\mathcal V_2\longmapsto[H,B]\in\mathcal V_4.
$$

Gaussian elimination modulo the prime $1000003$ gives rank $45$. Full rank modulo a prime implies full rank over the rational and real numbers, proving the claimed absence of quadratic conserved observables. The vacuum cancellations are also checked in exact integer arithmetic.

The recorded execution returned:

```text
majorana_count = 10
quartic_dimension = 210
vacuum_constraint_count = 31
coefficient_squared_norm = 1524
vacuum_annihilated_exactly = true
rank_mod_prime = 45
prime = 1000003
bilinear_dimension = 45
```

Rescaling the Hamiltonian so that $\tau(H^2)=1$ preserves these facts. An auxiliary floating-point calculation gave the minimum and maximum eigenvalues of its normalized $G_{22}$ as approximately $0.46442$ and $6.69774$; those numerical values are descriptive and are not needed by the exact certificate.

## Remaining opportunity

The promising interaction-specific input is the uniformly coercive random tensor map $L_{42}$, whose proof needs only $O(N^2)$ net entropy against $O(N^3)$ concentration. The unresolved step is to couple that input to state positivity or to a norm-controlled elimination of degree six and higher. Neither a coefficient-norm bound nor absence of a quadratic charge alone supplies that step.

Second-batch update: [positivity-route.md](positivity-route.md) constructs a correlated quartic ensemble with this same near-isometry and an exact polarized central eigenstate, including almost-sure simplicity. Thus adding pure-state positivity or Wick representability to the near-isometry alone cannot close the hierarchy. Any successful continuation must retain more of the independent-coupling law than this projected quadratic block.
