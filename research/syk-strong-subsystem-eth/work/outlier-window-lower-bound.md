# Conditional outlier concentration in actual coherent energy windows

Status: complete proposed iid implication, awaiting independent review. The physical Jacobian bound controls the commutator of energy with the realized cubic singular-value intensity. If that intensity has an eigenvalue a fixed distance inside its outlier region, positive energy filtering produces an almost fully outlying vector in some central bath window, and also in some central full-Hamiltonian window. The window half-width is $r/\sqrt L$ and its outlier-weight loss is $O(r^{-2})$. The probability that such a deeper outlier exists remains unknown. No exact-eigenstate counterexample or mass-balance conclusion is claimed.

The [entry](../ENTRY.md) was read in full. This result uses the actual iid Jacobian event and the actual mixed-bath independence, rather than another non-iid comparison. It changes the role of the broad coherent-window condition suggested after [cavity-imaginary-time-localization.md](cavity-imaginary-time-localization.md): a vanishing norm on windows with $r\to\infty$ would require the deeper cubic outlier itself to disappear.

## Actual energy and intensity

Use $L=N-2$, the physical full Hamiltonian $K=\sqrt L H_N$, its first-mode pinching $K_0$, and the physical coupling $V=K-K_0$ from the preceding imaginary-time note. In the positive-parity cavity decomposition,

$$
V=\sqrt{Lv_N}\begin{pmatrix}0&C\\C^*&0\end{pmatrix},
\qquad
v_N=\frac{8(N-4)}{N(N-1)}.
$$

Define the full intensity and its block restrictions by

$$
\mathsf S=\frac{V^2}{Lv_N}
=\operatorname{diag}(S_+,S_-),
\qquad S_+=CC^*,\quad S_-=C^*C.
\tag{1}
$$

The diagonal bath operator in the original normalization is

$$
B_0=K_0/\sqrt L=\operatorname{diag}(A,D),
\qquad A=(H_0+K_{\rm b})_+,\quad D=(H_0-K_{\rm b})_-.
$$

The cubic draw, and hence $\mathsf S$, is independent of $(H_0,K_{\rm b})$. For $0<\delta<\delta+\zeta<1$, let

$$
P_\delta^\pm=\mathbf1_{\{\operatorname{dist}(S_\pm,\{0,2\})>\delta\}},
\qquad \mathsf P_\delta=\operatorname{diag}(P_\delta^+,P_\delta^-).
\tag{2}
$$

The deeper event is $P_{\delta+\zeta}^\pm\ne0$. The estimates below do not establish its probability.

## Uniform realized commutator

On the one iid Jacobian event of probability at least $1-2e^{-N}$, the previous note proves

$$
\|V(s)\|\le B,\qquad V(s)=e^{-sK}Ve^{sK},
\qquad |\operatorname{Re}s|\le s_0/2,
$$

for fixed $s_0,B$ independent of $N$. Cauchy differentiation at zero gives

$$
\|[K,V]\|=\|V'(0)\|\le2B/s_0.
$$

Since $[V,V^2]=0$,

$$
[K_0,\mathsf S]=[K,\mathsf S]
=\frac{[K,V]V+V[K,V]}{Lv_N}.
$$

The factor $Lv_N$ is bounded above and below by positive constants for $N\ge10$. Therefore

$$
\boxed{
\|[K_0,\mathsf S]\|=\|[K,\mathsf S]\|\le C_*,
\qquad
\|[B_0,\mathsf S]\|,\ \|[H_N,\mathsf S]\|
\le C_*/\sqrt L.
}
\tag{3}
$$

In particular $\|[A,S_+]\|$ and $\|[D,S_-]\|$ have the same bound. This is an operator estimate for the realized joint disorder, not a conditional mean channel. The equality of the full and pinched commutators uses exactly the coupling-invariant intensity (1).

## Central mass for a cubic-selected vector

Fix a nonempty bounded open interval $J$ whose closure lies in $(-1,1)$. Choose $0\le\chi\le1$, nonzero and smooth, with compact support strictly inside $J$. Let $d_J>0$ be smaller than its distance to the complement of $J$.

On the deeper event, select a normalized eigenvector $u_+(C)$ of $S_+$ with eigenvalue $\lambda_+$ satisfying $\operatorname{dist}(\lambda_+,\{0,2\})>\delta+\zeta$. Use any measurable deterministic tie rule. If the event is empty, select a fixed vector instead; the eventual implication only uses the first case. Define $u_-(C)$ similarly when needed. These vectors are independent of both actual diagonal bath blocks.

For either block $B=A$ or $D$ and any fixed unit vector $u$, the function

$$
(H_0,K_{\rm b})\longmapsto\langle u,\chi(B)u\rangle
$$

is $C_\chi/L$-Lipschitz in the joint standard Gaussian coefficient vector. Indeed, Fourier functional calculus gives

$$
\|\chi(B)-\chi(B')\|
\le\frac1{2\pi}\int |t\widehat\chi(t)|dt\,\|B-B'\|,
$$

and the deterministic quartic coefficient norm proved in [small-rank-bath-leakage.md](small-rank-bath-leakage.md) gives a $C/L$ operator Lipschitz constant in this normalization. The quadratic block has the smaller $CL^{-3/2}$ constant.

Spin invariance and irreducibility of either parity representation imply $\mathbb E\chi(B)=\mu_LI$. The pure quartic Gaussian global law, the factor $\binom L4/\binom N4\to1$, and $\|K_{\rm b}\|\to0$ in probability give

$$
\mu_L\longrightarrow\int\chi(x)\rho_G(x)\,dx>0.
$$

Gaussian concentration therefore supplies $c_J>0$ such that, uniformly in the conditioned cubic draw and in its selected vector,

$$
\Pr_{H_0,K_{\rm b}}\big[\langle u_\pm(C),\chi(B)u_\pm(C)\rangle<c_J\mid C\big]
\le Ce^{-c_\chi L^2}
\tag{4}
$$

for all sufficiently large $L$. A two-event union handles both blocks, regardless of their mutual dependence.

For the embedded full-sector vector $u=(u_+,0)$ or $(0,u_-)$, central mass also holds for the full Hamiltonian on the Jacobian event. Since $\|H_N-B_0\|=\|V\|/\sqrt L\le B/\sqrt L$,

$$
\|\chi(H_N)-\chi(B_0)\|\le C_\chi B/\sqrt L.
$$

Thus $\langle u,\chi(H_N)u\rangle\ge c_J/2$ for sufficiently large $L$. The full Hamiltonian is not being treated as independent of $u$; this last step is an operator comparison with the independent diagonal bath.

## A positive energy-filter identity

The following deterministic calculation applies to any self-adjoint $B,S$ and any eigenvector $Su=\lambda u$. Fix a real $h\in C_c^\infty((-1,1))$ with $\int h^2=1$, and use $\widehat h(t)=\int e^{-itx}h(x)dx$. For $w>0$ put

$$
F_{e,w}=w^{-1/2}h((B-e)/w).
$$

Functional calculus gives $\int F_{e,w}^2de=I$, and $F_{e,w}u$ belongs to the exact energy window $\mathbf1_{|B-e|\le w}$. Hilbert-valued Plancherel in the center variable gives the exact formula

$$
\int_{\mathbb R}\|[S,F_{e,w}]u\|^2de
=\frac w{2\pi}\int_{\mathbb R}|\widehat h(wt)|^2
\|[S,e^{itB}]u\|^2dt.
$$

Duhamel and $\|[S,e^{itB}]\|\le|t|\|[S,B]\|$ imply

$$
\boxed{
\int\|[S,F_{e,w}]u\|^2de
\le\frac{\|h'\|_2^2}{w^2}\|[S,B]\|^2.
}
\tag{5}
$$

Let $P_\delta=\mathbf1_{\{\operatorname{dist}(S,\{0,2\})>\delta\}}$. If $\operatorname{dist}(\lambda,\{0,2\})>\delta+\zeta$, the spectrum on $I-P_\delta$ is at distance at least $\zeta$ from $\lambda$. Since $(S-\lambda)F_{e,w}u=[S,F_{e,w}]u$,

$$
\boxed{
\int\|(I-P_\delta)F_{e,w}u\|^2de
\le\frac{\|h'\|_2^2}{\zeta^2w^2}\|[S,B]\|^2.
}
\tag{6}
$$

No sharp-projector commutator or denominator at the outlier cutoff is used. The fixed separation $\zeta$ belongs to the chosen eigenvalue, and all filtered vectors remain actual coherent energy-window vectors.

If $w\le d_J$, every spectral point in the support of $\chi$ receives its entire filter normalization from centers $e\in J$. Hence

$$
\int_J\|F_{e,w}u\|^2de\ge\langle u,\chi(B)u\rangle.
\tag{7}
$$

Combining (6) with positive central mass in (7), some center $e\in J$ with $F_{e,w}u\ne0$ satisfies

$$
\frac{\|(I-P_\delta)F_{e,w}u\|^2}{\|F_{e,w}u\|^2}
\le\frac{\|h'\|_2^2\|[S,B]\|^2}
{\zeta^2w^2\langle u,\chi(B)u\rangle}.
\tag{8}
$$

## Actual iid window lower bound

Intersect the Jacobian event with the two central-mass events (4). Their common failure probability is at most $Ce^{-cL}$. On that event, use $w=r/\sqrt L$ in (8) and apply (3).

For the actual diagonal baths, simultaneously for every $r>0$ with $r/\sqrt L\le d_J$,

$$
\boxed{
P_{\delta+\zeta}^+\ne0
\ \Longrightarrow\
\sup_{e\in J}\left\|P_\delta^+\mathbf1_{|A-e|\le r/\sqrt L}\right\|^2
\ge1-\frac{C_J}{\zeta^2r^2},
}
\tag{9}
$$

and the same assertion holds with $(P^+,A)$ replaced by $(P^-,D)$. The lower bound is useful once $r$ exceeds a fixed constant. The constants are uniform in the cubic-selected eigenvector, its eigenvalue, all energy centers and all admissible widths.

For the full Hamiltonian, the embedded vector is an eigenvector of $\mathsf S$, the commutator is the second one in (3), and the full central mass follows after (4). Therefore, on the same event and with a changed constant,

$$
\boxed{
\mathsf P_{\delta+\zeta}\ne0
\ \Longrightarrow\
\sup_{e\in J}\left\|\mathsf P_\delta\mathbf1_{|H_N-e|\le r/\sqrt L}\right\|^2
\ge1-\frac{C_J}{\zeta^2r^2}.
}
\tag{10}
$$

Thus, for any prescribed $r_L\to\infty$ with $r_L=o(\sqrt L)$, a deeper outlier produces a central coherent energy-window vector with outlier weight $1-o(1)$. For example $r_L=\log L$ gives residual at most $\log L/\sqrt L$ and outlier-weight loss $O((\log L)^{-2})$. These are conditional coherent quasimodes. Neither (9) nor (10) asserts the existence of a deeper outlier with probability bounded away from zero.

## Necessary consequence of a vanishing window norm

Suppose a proposed estimate made the left-hand supremum in (9) tend to zero in probability for one fixed $\delta$ and one sequence $r_L\to\infty$, $r_L=o(\sqrt L)$. Equation (9) would force

$$
\Pr[P_{\delta+\zeta}^+\ne0]\longrightarrow0
\qquad\text{for every fixed }\zeta>0\text{ with }\delta+\zeta<1.
\tag{11}
$$

The corresponding implication holds for $D$ or for the full window norm in (10). In particular, proving such avoidance at every fixed outlier threshold would require uniform operator-level collapse of the cubic squared singular spectrum toward $\{0,2\}$, rather than merely an exponentially small outlier rank. That collapse is not established by the retained moment bounds.

The implication is intentionally one-way at a fixed threshold: unknown outlier existence is not replaced by an asserted nonzero limit. It identifies an additional necessary input hidden in the broad coherent-window proposal.

## Exact eigenstates remain distinct

The physical Jacobian estimate is positive information about the actual interacting iid Hamiltonian. Here it gives slow original-normalization variation of the cubic intensity, allowing a sufficiently wide physical energy filter to preserve a vector well inside an outlier region. That is precisely why it cannot by itself make every coherent window avoid the outlier.

An exact full eigenvector may still have vanishing outlier weight while coherent superpositions in nearby windows have nearly unit weight. The new lower bound neither contradicts the proved individual-bath dressing theorem nor the weighted resolvent theorem at their stated quantifiers. It supplies no polarization or block-mass imbalance for an exact full eigenvector.

The next exact-state argument must therefore retain a genuinely diagonal or joint compressed-spectrum mechanism, or first prove that all deeper cubic outliers disappear in operator norm. Positive-fraction leakage and spin orientation alone do not settle that alternative.
