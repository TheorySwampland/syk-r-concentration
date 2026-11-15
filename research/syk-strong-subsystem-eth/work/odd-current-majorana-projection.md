# Majorana projection and a sharper positive-current bound

Status: an exact projection in the current's auxiliary column space improves the uniform central upper bound for the positive odd-current square from $1024$ to $768$. The estimate preserves the full column and applies to a fixed broad coherent source band. It does not prove that the square vanishes. The derivation uses completed current estimates and no new coefficient diagnostic; it awaits independent review.

The [entry](../ENTRY.md) was read in full. Write

$$
\Gamma=(\gamma_i)_i,
\qquad D=(d_i)_i,
\qquad X=(x_i)_i,
\qquad d_i=\frac12[\gamma_i,G],
\qquad x_i=[G,d_i],
$$

as columns from the physical spin space into its tensor product with $\mathbb C^L$. Keep

$$
Q_1=D^\dagger D=-\sum_i d_i^2,
\qquad J=X^\dagger X=\sum_i x_i^2,
\qquad K_3=\sum_i d_ix_i=-D^\dagger X.
$$

The [odd-current decomposition](odd-transfer-current.md) isolates the Hermitian degree-eight current $V_8$ from $K_3$.

## Exact column projection

The Euler identity for a quartic Clifford polynomial gives

$$
\Gamma^\dagger\Gamma=LI,
\qquad \Gamma^\dagger D=D^\dagger\Gamma=4G.
\tag{1}
$$

The next overlap is also exact:

$$
\boxed{\qquad \Gamma^\dagger X=X^\dagger\Gamma=-2Q_1.\qquad}
\tag{2}
$$

Indeed, $\gamma_iG=G\gamma_i+2d_i$, so

$$
\sum_i\gamma_i[G,d_i]
=G\sum_i\gamma_id_i+2\sum_id_i^2
-\left(\sum_i\gamma_id_i\right)G
=-2Q_1.
$$

Let $\mathsf P_\Gamma=\Gamma\Gamma^\dagger/L$, the orthogonal projection onto the full range of the Majorana column, and define

$$
D_\perp=(I-\mathsf P_\Gamma)D,
\qquad X_\perp=(I-\mathsf P_\Gamma)X.
$$

Equations (1)–(2) give three operator identities:

$$
\begin{aligned}
D_\perp^\dagger D_\perp&=Q_1-\frac{16}{L}G^2,\\
X_\perp^\dagger X_\perp&=J-\frac4LQ_1^2,\\
K_3&=-D_\perp^\dagger X_\perp+\frac8L GQ_1.
\end{aligned}
\tag{3}
$$

The order $GQ_1$ in the last line is retained. The subtraction removes a known component of $X$ before applying row-column Cauchy–Schwarz.

## Uniform central estimate

For fixed $A<\infty$, put $P_A=\mathbf1_{[-A,A]}(G)$. The existing estimates are

$$
Q_1=4I+O_{L^p}(L^{-1/2}),
\qquad
[G,Q_1]=O_{L^p}(L^{-1}),
\qquad
P_A(LJ-256I)P_A=O_{L^2,A}(L^{-1/2}).
\tag{4}
$$

The first is full-space concentration, the second follows from $Q_1=4qI+2R_4$ and the [completed $[G,R_4]$ estimate](sixth-second-degree-remainder.md), and the last is the [fourth-current theorem](fourth-chaos-operator.md). The established current-column estimate also gives $\|X\|_{L^p}=O_p(L^{-1/2})$ on the full space for every fixed finite $p$.

The positive first identity in (3) implies

$$
\|D_\perp\|^2\le\|Q_1\|=4+O_{L^p}(L^{-1/2}).
\tag{5}
$$

The second gives the smaller central current Gram operator

$$
P_A\bigl(LX_\perp^\dagger X_\perp-192I\bigr)P_A
=O_{L^2,A}(L^{-1/2}),
\tag{6}
$$

because $L X_\perp^\dagger X_\perp=LJ-4Q_1^2$ and $4Q_1^2=64I+O_{L^p}(L^{-1/2})$.

The remaining column in (3) is small on the whole source band:

$$
\left\|\frac8L GQ_1P_A\right\|_{L^p}
\le\frac8L\left(A\|Q_1\|_{L^p}+\|[G,Q_1]\|_{L^p}\right)
=O_{p,A}(L^{-1}).
\tag{7}
$$

Apply row-column Cauchy–Schwarz to $D_\perp^\dagger X_\perp P_A$. If $\epsilon_L=|\|Q_1\|-4|$, its Gram operator is at most $4P_AX_\perp^\dagger X_\perp P_A+\epsilon_L\|X_\perp\|^2P_A$. Equation (6) handles the first term, while $\epsilon_L=O_{L^4}(L^{-1/2})$ and the full current-column bound handle the second by Hölder. This gives the upper bound $768/L+O_{L^2,A}(L^{-3/2})$. The cross terms with (7), after multiplication by $L$, have norm $O_{L^2,A}(L^{-1/2})$ as well. Consequently there is a nonnegative scalar random variable $r_{L,A}=O_{L^2,A}(L^{-1/2})$ such that

$$
\boxed{\qquad
0\le L P_AK_3^\dagger K_3P_A
\le(768+r_{L,A})P_A.
\qquad}
\tag{8}
$$

The [full odd-current estimate](odd-transfer-current.md) is

$$
\left\|K_3-\frac{j_L}{2}G-V_8\right\|_{L^p}
=O_p(L^{-1}),
\qquad j_L=O(L^{-1}).
$$

Since $\|GP_A\|\le A$, it gives $\|(K_3-V_8)P_A\|_{L^p}=O_{p,A}(L^{-1})$. Factoring the difference of the two Gram operators in (8) therefore proves

$$
\boxed{\qquad
0\le L P_AV_8^2P_A
\le(768+\widetilde r_{L,A})P_A,
\qquad \widetilde r_{L,A}=O_{L^2,A}(L^{-1/2}).
\qquad}
\tag{9}
$$

This is a bound on $(V_8P_A)^\dagger(V_8P_A)$, including output energies outside the band. Restricting (9) to any exact eigenspace gives the same uniform bound there. No passage from diagonal matrix elements to the full column is used.

## Consequence for the two transfer laws

Combining (9) with the [cubic sixth-transfer formula](cubic-sixth-transfer-reduction.md) replaces its upper constant $3280896$ by

$$
2297856+960\cdot768=3035136.
$$

Thus, with one scalar $O_{L^2,A}(L^{-1/2})$ error uniform over all exact $|E|\le A$,

$$
(2297856-r_L)P_E
\le L^3P_E\Sigma_3((G-E)^6)P_E
\le(3035136+r_L)P_E.
\tag{10}
$$

The [eighth-current theorem](eighth-current-reduction.md) similarly gives on the broad coherent band

$$
(10485760-s_L)P_A
\le L^3P_AQ_4P_A
\le(13434880+s_L)P_A,
\qquad s_L=O_{L^2,A}(L^{-1/2}),
\tag{11}
$$

where $13434880=10485760+3840\cdot768$.

These are stricter positive bounds, not scalar limits. The projection leaves an unconstrained overlap $D_\perp^\dagger X_\perp$ whose known central scale is still $L^{-1/2}$. Neither the projection identity nor the shared eighth-current correction supplies an additional vanishing factor for that overlap. The full odd-current column target, and hence strong subsystem ETH, remains unresolved.
