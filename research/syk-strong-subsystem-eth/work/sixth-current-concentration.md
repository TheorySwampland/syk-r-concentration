# Uniform central concentration of the sixth current

Status: the sixth current now has its scalar limit uniformly on every coherent vector in a fixed broad central band: $L^2Q_3\to37888I$, with operator $L^2$ error $O(L^{-1/2})$ after compression. The proof estimates every Gaussian-chaos component and does not replace the current by its disorder mean. This closes the sixth-current target isolated in [sixth-current-hierarchy.md](sixth-current-hierarchy.md). The result and its supporting derivations await independent review. The full cubic sixth transfer moment and strong subsystem ETH remain unresolved.

The [entry](../ENTRY.md) was read in full. This note is the authoritative summary of the completed sixth-current batch; the linked derivations retain the exact algebra, operator estimates, and finite certificates.

## Theorem

Let $G$ be variance-one quartic Gaussian SYK on an even number $L$ of Majoranas. Put

$$
d_i=\frac12[\gamma_i,G],\qquad
y_i=[G,[G,d_i]],\qquad
Q_3=\sum_i y_i^\dagger y_i.
$$

For every fixed $R<\infty$, let $P_R=\mathbf1_{[-R,R]}(G)$. There is a constant $C_R$ such that, for sufficiently large $L$,

$$
\boxed{\quad
\mathbb E\left\|P_R(L^2Q_3-37888I)P_R\right\|_{\rm op}^2
\le \frac{C_R}{L}.
\quad}
\tag{1}
$$

The norm is on the full spin space; the same bound holds in either parity sector. In particular, for every $\epsilon>0$,

$$
\Pr\!\left[
\left\|P_R(L^2Q_3-37888I)P_R\right\|>\epsilon
\right]\le\frac{C_R}{L\epsilon^2}.
\tag{2}
$$

The compression is by a whole fixed band. Thus this controls coherent superpositions of distinct central bath eigenvalues as well as every vector in any one eigenspace.

## Complete chaos estimate

Write $\Pi_j$ for Gaussian chaos projection and $\mathsf P_s$ for Clifford degree. The current is a homogeneous polynomial of degree six in the Gaussian coefficients, and

$$
Q_3=\mathbb EQ_3+\Pi_2Q_3+\Pi_4Q_3+\Pi_6Q_3.
$$

Its Clifford degrees are $0,4,8,12$. The completed bounds are:

| Component | Established bound | Scope and proof |
| --- | --- | --- |
| Scalar Gaussian mean | $\mathbb EQ_3=(37888L^{-2}+O(L^{-3}))I$ | Exact current identity and finite-order rooted moment theorem in [sixth-current-hierarchy.md](sixth-current-hierarchy.md) |
| Second Gaussian chaos | $\|P_R\Pi_2Q_3P_R\|_{L^2(\mathrm{op})}=O_R(L^{-5/2})$ | Broad-central bound in [sixth-current-lower-chaos.md](sixth-current-lower-chaos.md) |
| Fourth Gaussian chaos | $\|P_R\Pi_4Q_3P_R\|_{L^2(\mathrm{op})}=O_R(L^{-5/2})$ | Complete graph and central-lift argument in [sixth-fourth-chaos-operator.md](sixth-fourth-chaos-operator.md) |
| Sixth Gaussian chaos, degree $0,4$ | Operator $L^2$ bounds $O(L^{-6})$, $O(L^{-4})$ | Full-space support count in [sixth-chaos-hessian.md](sixth-chaos-hessian.md) |
| Sixth Gaussian chaos, degree $12$ | $\|\Pi_6\mathsf P_{12}Q_3\|_{L^2(\mathrm{op})}=O(L^{-5/2})$ | Exact Hessian decomposition and sparse Gaussian frames in [sixth-chaos-hessian.md](sixth-chaos-hessian.md) |
| Sixth Gaussian chaos, degree $8$ | $\|\Pi_6\mathsf P_8Q_3\|_{L^2(\mathrm{op})}=O(L^{-5/2})$ | Small degree-three column and complete eight-edge graph bound in [sixth-current-middle-grade.md](sixth-current-middle-grade.md) |

Taking the operator $L^2$ triangle inequality in this decomposition and multiplying by $L^2$ proves (1). Orthogonality of Gaussian chaoses is not assumed to survive the disorder-dependent spectral compression.

### Broad-central fourth chaos

The fourth-chaos proof does not use the cancellation $P_E[G,[G,R_4]]P_E=0$. That cancellation would only be available on an exact eigenspace and would not establish (1).

Instead, the [degree-twelve calculation](sixth-fourth-chaos-lift.md) constructs a Hermitian pure-fourth-chaos lift $E_L$ with
$\mathsf P_{12}E_L=\mathsf P_{12}\Pi_4Q_3$
and
$\|P_RE_LP_R\|_{L^2(\mathrm{op})}=O_R(L^{-5/2})$.
The [fourth-chaos operator argument](sixth-fourth-chaos-operator.md) separately controls every degree-eight invariant graph and the degree-eight part introduced by that lift. Its latter bound is $O(L^{-7/2})$. The scalar and degree-four parts are smaller. This is a direct estimate of $\Pi_4Q_3$ under broad compression.

### Highest chaos

The degree-twelve Hessian identity reduces the highest chaos to traces formed from $H=\partial^2G$, $C=[G,H]$, and $E=[G,C]$. The [mixed-current bound](sixth-mixed-current-bound.md) and sparse Hessian frames expose one independent Gaussian slot after exact finite-degree decoupling; their variance is $O(L^{-6})$, giving the $O(L^{-5/2})$ operator bound.

For degree eight, the pure-third-chaos degree-three current column is $O(L^{-3/2})$, so its mixed contribution with degree seven is already negligible. The remaining triple-contraction square of the degree-seven column is $O(L^{-3})$ by [sixth-middle-graph-bound.md](sixth-middle-graph-bound.md). Its exhaustive finite certificate treats all $425$ allowed contraction graphs. The certificate supplies a tensor elimination order; the analytic proof then uses the actual derivative-tensor flattening norms and a sparse Hermitian Gaussian-series bound. It is not a numerical extrapolation of a large-$L$ operator norm.

The separate [weighted Gram estimate](sixth-weighted-gram.md) is a reusable auxiliary result. The shorter decoupling proof suffices for the concentration theorem.

## Exact-eigenspace consequence

For every bath eigenspace $P_E$,

$$
P_E\Sigma_1((G-E)^6)P_E=\frac4L P_EQ_3P_E.
$$

Thus (1) gives the uniform single-Majorana sixth transfer moment

$$
\boxed{\quad
\sup_{E\in\operatorname{spec}(G)\cap[-R,R]}
\left\|L^3P_E\Sigma_1((G-E)^6)P_E-151552P_E\right\|
=O_{L^2}(L^{-1/2}),
\quad}
\tag{3}
$$

where $151552=4\cdot37888=37\cdot16^3$. The supremum includes every normalized vector in every eigenspace. An empty supremum is zero.

There is also a positive regression consequence. With
$a_L=j_L/4=64/L+O(L^{-2})$,
$u_i=\Pi_3y_i=y_i-a_Ld_i$,
and $U=\sum_i u_i^\dagger u_i$,
the exact regression identity gives

$$
P_EQ_3P_E=P_E(U+2a_LJ-a_L^2Q_1)P_E.
$$

The established $LJ\to256I$ and $Q_1\to4I$, together with (1), imply

$$
\boxed{\quad
\sup_{|E|\le R}
\left\|P_E(L^2U-21504I)P_E\right\|
=O_{L^2}(L^{-1/2}).
\quad}
\tag{4}
$$

Equation (4) is stated for exact eigenspaces. A broad-band statement for $U$ would additionally have to retain the double-commutator term in its regression formula.

## Remaining target

For the cubic channel, the first degree-operator contribution to the sixth transfer moment is $12P_EQ_3P_E/L$. Its rescaled limit is therefore proved to be $454656$. The subsequent [full sixth-transfer reduction](cubic-sixth-transfer-reduction.md) controls the second and third falling-factorial contributions and gives $2297856P_E+960L P_EK_3^\dagger K_3P_E+O_{L^2}(L^{-1/2})$. The uniform suppression of this positive odd-current square remains unproved; the scalar value $2297856$ is not yet established uniformly.

Neither one additional current moment nor a finite list of transfer moments yields short-interval operator-valued spectral mass. The original task still asks for the worst exact eigenstate's fixed-subsystem reduction. No implication from (1) to that strong subsystem ETH assertion is claimed.

All fresh exact Clifford diagnostics and finite graph certificates used in this batch are retained with their scripts and data in the supporting notes. Their computations are terminal. Independent review was not commissioned, in accordance with the entry's exploration-first instruction.
