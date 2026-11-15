# Mixed resolvent frame for the odd-current square

Status: the noise commutator frame of $V_8$ has full-space norm $O(L^{-3})$, and the Gaussian mixed frame of its square gains a factor $L^{-1/2}$ after broad central compression. Integrating this correlated frame gives a quantitative bound for the regularized mixed projector drift. The estimate loses that gain at the physical transfer resolution and does not control the remaining exact inverse-gap term or the geometric part of the dephased moment flow. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Use

$$
T_I=\partial_{g_I}G=\Gamma_I/\sqrt M,\qquad
V=V_8,\qquad A_I=\partial_{g_I}V,\qquad
X=V^2,\qquad X_I=\partial_{g_I}X=VA_I+A_IV.
$$

Let $P_R=\mathbf1_{[-R,R]}(G)$ and $U_t=e^{itG}$. All moments below have fixed finite order $p$; their constants do not assert uniformity as $p$ grows.

## Positive commutator frame

Define

$$
\mathcal J_V=\sum_I[T_I,V]^\dagger[T_I,V]\ge0.
$$

Let $\Sigma_4(Y)=\sum_IT_IYT_I$, with Clifford-degree multiplier $\lambda_s$. Since $\sum_IT_I^2=I$ and $\Sigma_4(V)=\lambda_8V$, direct expansion gives

$$
\boxed{\qquad
\mathcal J_V=\Sigma_4(V^2)+(1-2\lambda_8)V^2.
\qquad}
\tag{1}
$$

The [tree-square reduction](odd-tree-square-reduction.md) supplies

$$
V^2=\mathcal T_{16}+E_L,
\qquad
\mathcal T_{16}=\Pi_6\mathsf P_{16}(V^2),
\qquad
\|\mathcal T_{16}\|_{L^p}=O_p(L^{-1}),\quad
\|E_L\|_{L^p}=O_p(L^{-2}).
\tag{2}
$$

Only Clifford degrees $0,4,8,12,16$ occur. For fixed degree $s$, the elementary quartic-channel multiplier has expansion

$$
\lambda_s=1-\frac{8s}{L}+O_s(L^{-2}).
$$

Consequently

$$
1-2\lambda_8+\lambda_{16}=O(L^{-2}),
\qquad
1-2\lambda_8+\lambda_s=O(L^{-1})\quad(s=0,4,8,12).
\tag{3}
$$

Fixed-degree Clifford projection is bounded on the operator spaces in use, so (1)–(3) prove

$$
\boxed{\qquad
\|\mathcal J_V\|_{L^p(\mathrm{op})}=O_p(L^{-3}).
\qquad}
\tag{4}
$$

This is a positive frame estimate for the actual current. It is stronger than the bound obtained by separately estimating $T_I$ and $V$. Because every $[T_I,V]$ is anti-Hermitian, the coefficient row and column norms are both $\|\mathcal J_V\|^{1/2}$.

## Correlated square frame

The [mixed-frame theorem](odd-current-mixed-frame.md) gives the Hermitian operator

$$
\mathcal C=\sum_IT_IA_I=\sum_IA_IT_I,
\qquad
\|\mathcal CP_R\|_{L^p}=O_{p,R}(L^{-3/2}).
$$

It also supplies the positive frame

$$
\mathcal J_G=\sum_I[G,T_I]^\dagger[G,T_I],
\qquad \|\mathcal J_G\|_{L^p}=O_p(L^{-1}),
$$

and the Duhamel row estimate

$$
\|([T_I,U_t])_I\|_{\rm row}
\le |t|\|\mathcal J_G\|^{1/2}.
\tag{5}
$$

The current derivative frame is $\mathcal D_V=\sum_IA_I^2$, with $\|\mathcal D_V\|_{L^p}=O_p(L^{-2})$, and $\|V\|_{L^p}=O_p(L^{-1/2})$.

Retain all correlations in

$$
\mathcal E_t=\sum_IT_IU_tX_I.
$$

Its exact decomposition is

$$
\begin{aligned}
\mathcal E_t={}&U_t(V\mathcal C+\mathcal CV)
+\sum_I[T_I,U_t]VA_I\\
&+U_t\sum_I[T_I,V]A_I
+\sum_I[T_I,U_t]A_IV.
\end{aligned}
\tag{6}
$$

The first term, compressed on both sides by $P_R$, has norm at most $2\|V\|\|\mathcal CP_R\|$, since $\mathcal C$ is Hermitian and $P_R$ commutes with $U_t$. The second and fourth terms are bounded by
$|t|\|\mathcal J_G\|^{1/2}\|V\|\|\mathcal D_V\|^{1/2}$.
The third is at most $\|\mathcal J_V\|^{1/2}\|\mathcal D_V\|^{1/2}$.
These are products of actual coefficient rows and columns; no coefficient-independent filter is substituted for $U_t$.

Hölder's inequality now gives

$$
\boxed{\qquad
\|P_R\mathcal E_tP_R\|_{L^p(\mathrm{op})}
\le C_{p,R}(1+|t|)L^{-2}.
\qquad}
\tag{7}
$$

One scalar random bound works simultaneously for every real $t$. Equation (7) is a compressed operator bound, rather than a full central column bound. This distinction is needed for the $\mathcal CV$ term in (6).

## Regularized mixed projector drift

For $\eta>0$, define the regularized inverse Liouvillian

$$
\mathcal R_\eta(Y)
=\sum_{j\ne k}\frac{E_j-E_k}{(E_j-E_k)^2+\eta^2}P_jYP_k
=\int_0^\infty e^{-\eta t}\sin(t\operatorname{ad}_G)(Y)\,dt.
\tag{8}
$$

It sends Hermitian matrices to anti-Hermitian matrices. Put

$$
\mathcal H_\eta=\sum_I[T_I,\mathcal R_\eta(X_I)].
\tag{9}
$$

The sine in (8) is the difference of $U_tYU_t^\dagger$ and $U_t^\dagger YU_t$, divided by $2i$. Since the exterior unitaries commute with $P_R$, (7) controls each resulting term in $\sum_IT_I\mathcal R_\eta(X_I)$. The reversed product is its negative adjoint, so no independent row estimate is needed. Integration proves

$$
\boxed{\qquad
\|P_R\mathcal H_\eta P_R\|_{L^p(\mathrm{op})}
\le C_{p,R}L^{-2}(\eta^{-1}+\eta^{-2}).
\qquad}
\tag{10}
$$

For comparison, using only $\sum_IT_I^2=I$ and
$\|\sum_IX_I^2\|^{1/2}\le2\|V\|\|\mathcal D_V\|^{1/2}$
gives $O_p(L^{-3/2}\eta^{-1})$. Taking the better of the two bounds yields

$$
\|P_R\mathcal H_\eta P_R\|_{L^p}
\le C_{p,R}\min\bigl\{
L^{-2}(\eta^{-1}+\eta^{-2}),\ L^{-3/2}\eta^{-1}
\bigr\}.
\tag{11}
$$

Thus the mixed-frame gain survives at coarse fixed regularization, but both bounds give only $O(L^{-1})$ when $\eta\asymp L^{-1/2}$. Neither is $o(L^{-1})$ at that scale. For finer regularization, the direct bound in (11) is preferable but still does not vanish at the scale needed by the current anomaly.

## Place in the exact dephased recursion

The [correlated dephased-square identity](dephased-odd-square-flow.md) sets

$$
B=\mathsf D_G(X),\quad K=\mathcal R(X),\quad
M_I=-\mathcal R[T_I,B],\quad
Z_I=X_I-[T_I,K].
$$

For a convex test function, the coherent residual is

$$
2\sum_I\langle M_I,\mathsf O Z_I\rangle_{\phi,B}
=-2\tau\left[\phi'(B)\sum_I[T_I,\mathcal R(Z_I)]\right].
\tag{12}
$$

Equation (10) bounds the regularized part of the contribution from $X_I$ in (12), after any central trace test supported by $P_R$. The test may depend on the realized coefficients; the bound is already an operator bound. Differentiating a sharp central cutoff inside an OU expectation would introduce its own boundary terms and is not performed here.

Two precise terms remain. First, the exact mixed drift differs from (9) by

$$
\sum_I[T_I,(\mathcal R-\mathcal R_\eta)(X_I)],
\qquad
(\mathcal R-\mathcal R_\eta)(Y)_{jk}
=\frac{\eta^2}{(E_j-E_k)((E_j-E_k)^2+\eta^2)}Y_{jk}.
\tag{13}
$$

Its multiplier is unbounded as a microscopic gap tends to zero. None of the frame estimates above bounds this residual uniformly. Second, the geometric contribution retains

$$
-\sum_I[T_I,\mathcal R([T_I,\mathcal R X])],
\tag{14}
$$

inside the bracket in (12). It has two inverse Liouvillians and is not a Gaussian mixed derivative frame. The positive pair-mixing dissipation in the exact recursion may interact with (14), but (4), (7), or the uninserted frame $\mathcal C$ alone does not establish that comparison.

The new conclusion is the actual positive estimate (4) and its correlated drift bound (10)–(11), together with the exact two unresolved terms (13)–(14). It is not a claim that regularization approximates exact pinching at polynomial resolution, nor a bound on the maximum over exact central eigenspaces.
