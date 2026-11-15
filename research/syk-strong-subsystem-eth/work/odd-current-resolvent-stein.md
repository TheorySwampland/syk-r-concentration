# Resolvent frame and the operator Stein residual

Status: the mixed Gaussian frame has a global resolvent improvement without a central source projection. A one-sided Gaussian integration-by-parts identity then separates the operator-valued resolvent sandwich into two controlled frame terms and one explicit Gaussian divergence. That divergence is centered before spectral compression, but retains the entire unresolved central two-path tensor at the required scale. Thus the resolvent calculation does not close the full-column maximum. It identifies exactly the random operator discarded by an expectation-only argument. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Use

$$
G=M^{-1/2}\sum_Ig_I\Gamma_I,
\qquad B_I=\partial_{g_I}G,
\qquad V=V_8,
\qquad A_I=\partial_{g_I}V,
\qquad M=\binom L4.
$$

The current $V$ is Hermitian and belongs to pure third Gaussian chaos. For $z=a+i\eta$ with $\eta>0$, set

$$
R_z=(G-z)^{-1},
\qquad
\mathcal F_z=\sum_I A_IR_zB_I,
\qquad
\mathcal S_z=\sum_I B_IR_zA_I,
\qquad
\mathcal Q_z=\sum_I A_IR_zA_I.
$$

The resolvent and every frame depend on the same realized Gaussian coefficients.

## Global resolvent improvement

The [mixed-frame theorem](odd-current-mixed-frame.md) gives

$$
\mathcal C=\sum_I A_IB_I=\sum_I B_IA_I
=\alpha_L(G^2-qI)+(\beta_L-\alpha_L)R_4,
\tag{1}
$$

where $q=\tau G^2$, $R_4=\mathsf P_4G^2$, $\alpha_L=O(L^{-2})$, and $\beta_L=O(L^{-1})$. It also proves, in every fixed finite disorder moment,

$$
\|\mathcal D\|=O(L^{-2}),\qquad
\|\mathcal J\|=O(L^{-1}),
\qquad
\mathcal D=\sum_I A_I^2,\quad
\mathcal J=\sum_I[G,B_I]^\dagger[G,B_I].
\tag{2}
$$

For every fixed $A,p<\infty$, uniformly over deterministic $z$ with $|\operatorname{Re}z|\le A$ and $\eta=\operatorname{Im}z>0$,

$$
\boxed{
\|\mathcal C R_z\|_{L^p(\mathrm{op})}
+\|R_z\mathcal C\|_{L^p(\mathrm{op})}
\le C_{p,A}L^{-3/2}(1+\eta^{-1}),
}
\tag{3}
$$

and

$$
\boxed{
\|\mathcal F_z\|_{L^p(\mathrm{op})}
+\|\mathcal S_z\|_{L^p(\mathrm{op})}
\le C_{p,A}L^{-3/2}(1+\eta^{-1}+\eta^{-2}).
}
\tag{4}
$$

No source projector appears in (3)–(4). To prove (3), the exact division formula is

$$
\mathcal C R_z
=\alpha_L\left[G+zI+(z^2-q)R_z\right]
+(\beta_L-\alpha_L)R_4R_z.
\tag{5}
$$

To keep its bound uniform even for large $\eta$, use the scalar inequality

$$
\frac{x^2}{|x-a-i\eta|}
\le |x|+3|a|+\frac{a^2}{\eta},
\qquad x,a\in\mathbb R.
$$

It follows by expanding $x^2=(x-a)^2+2a(x-a)+a^2$. The established moment bounds $\|G\|_{L^p}=O_p(\sqrt L)$, $\|R_4\|_{L^p}=O_p(L^{-1/2})$, and $\|q\|_{L^p}=O_p(1)$ now prove (3). Adjoints give the reversed order.

Put $K_I=[G,B_I]$. Since $[R_z,B_I]=-R_zK_IR_z$, the exact frame decompositions are

$$
\mathcal F_z=\mathcal C R_z-\sum_I A_IR_zK_IR_z,
\qquad
\mathcal S_z=R_z\mathcal C+\sum_I R_zK_IR_zA_I.
\tag{6}
$$

The $A_I$ are Hermitian and the $K_I$ are anti-Hermitian. Their actual coefficient row and column norms are respectively $\|\mathcal D\|^{1/2}$ and $\|\mathcal J\|^{1/2}$. Consequently

$$
\boxed{
\|\mathcal F_z-\mathcal C R_z\|,
\quad
\|\mathcal S_z-R_z\mathcal C\|
\le\eta^{-2}\|\mathcal D\|^{1/2}\|\mathcal J\|^{1/2}.
}
\tag{7}
$$

Hölder and (2) prove (4). In particular the $G^2$ contribution has not been dropped on the full space, and no inverse energy gap appears in this regularized estimate.

## One-sided operator integration by parts

Let $\mathcal N_g=-\Delta_g+g\cdot\nabla_g$. Its exact action is $\mathcal N_gV=3V$. Gaussian integration by parts applied entry by entry, retaining the written matrix order, gives

$$
\begin{aligned}
3\mathbb E[V R_z V]
&=\mathbb E\sum_I A_I\partial_{g_I}(R_zV)\\
&=\mathbb E\mathcal Q_z-\mathbb E[\mathcal F_zR_zV],
\end{aligned}
\tag{8}
$$

because $\partial_{g_I}R_z=-R_zB_IR_z$. Applying the same argument to the right occurrence of $V$ gives the second exact formula

$$
\boxed{
3\mathbb E[V R_z V]
=\mathbb E\mathcal Q_z-\mathbb E[\mathcal F_zR_zV]
=\mathbb E\mathcal Q_z-\mathbb E[V R_z\mathcal S_z].
}
\tag{9}
$$

In particular the two mixed expectations coincide. Formula (9) is an identity of matrices, without a normalized trace. It does not require differentiating the whole product with $\mathcal N_g$ or introducing the resulting resolvent self-energy term. The Gaussian integrals are justified directly: at fixed $\eta>0$, every differentiated resolvent has bounded operator norm times a fixed-degree polynomial in the coefficients.

Both sides have positive imaginary parts before the mixed term is separated:

$$
\operatorname{Im}(V R_zV)=V(\operatorname{Im}R_z)V\ge0,
\qquad
\operatorname{Im}\mathcal Q_z=\sum_I A_I(\operatorname{Im}R_z)A_I\ge0.
$$

The controlled terms obey

$$
\|\mathcal Q_z\|_{L^p(\mathrm{op})}\le C_pL^{-2}\eta^{-1},
\qquad
\|\mathcal F_zR_zV\|_{L^p(\mathrm{op})}
\le C_{p,A}L^{-2}(\eta^{-1}+\eta^{-2}+\eta^{-3}).
\tag{10}
$$

Here the first estimate uses the coefficient row and column of $A_I$, while the second combines (4), $\|R_z\|\le\eta^{-1}$, and $\|V\|_{L^p}=O_p(L^{-1/2})$. Thus (9) yields an operator-valued positive expectation bound, but not a bound on the norm of the realized positive matrix. The estimate does not improve its power of $L$ beyond the trace scale. Ensemble covariance also makes these matrix expectations scalar, so their operator formulation by itself does not remove the distinction between an average and an adapted source maximum.

## The retained random operator

For a matrix-valued Gaussian vector field $Y=(Y_I)$, define its divergence in the written order by

$$
\delta_gY=\sum_I\left(g_IY_I-\partial_{g_I}Y_I\right).
$$

The exact random remainder in (9) is

$$
\mathcal Z_z=\delta_g\bigl((A_IR_zV)_I\bigr).
$$

Since $\delta_g(A_I)_I=\mathcal N_gV=3V$, the product rule gives the pointwise identity

$$
\boxed{
3V R_zV=\mathcal Q_z-\mathcal F_zR_zV+\mathcal Z_z,
\qquad \mathbb E\mathcal Z_z=0.
}
\tag{11}
$$

This is the operator relation that survives before expectation. At fixed $\eta>0$, its established full norm bound is only $\|\mathcal Z_z\|_{L^p}=O_{p,A,\eta}(L^{-1})$, from $\|V\|^2=O(L^{-1})$ and (10). The centered divergence cannot be discarded after multiplication by a random spectral projection. For a differentiable matrix-valued source factor $W(g)$, the exact duality instead reads

$$
\mathbb E[W\mathcal Z_zW]
=\mathbb E\sum_I\left[
(\partial_{g_I}W)A_IR_zVW
+WA_IR_zV(\partial_{g_I}W)
\right].
\tag{12}
$$

For a Hermitian source one can use $W$ on both sides as displayed; the analogous formula with $W^\dagger$ retains its adjoint derivatives. In particular the spectral dependence is not free. At an exact isolated eigenspace its derivative contains reduced resolvents; at a smooth source filter it incurs the corresponding regularization cost. No vanishing right-hand side of (12) has been established for an exact adapted maximizing source.

## Identification at the anomaly scale

The divergence in (11) retains the known positive correction, rather than merely an unspecified possible error. For $z=iy$ and $y\ge1$, the resolvent expansion $zR_z=-I+GR_z$ gives

$$
\boxed{
z\mathcal Z_z=-3V^2+\mathcal D+\mathcal E_{L,y},
\qquad
\|\mathcal E_{L,y}\|_{L^p(\mathrm{op})}
\le C_pL^{-1/2}y^{-1}.
}
\tag{13}
$$

Indeed, multiply (11) by $z$ and use

$$
zVR_zV=-V^2+VGR_zV,
\qquad
z\mathcal Q_z=-\mathcal D+\sum_I A_IGR_zA_I.
$$

The first error has norm at most $\|V\|^2\|G\|/y=O_{L^p}(L^{-1/2}/y)$. The second is bounded by $\|\mathcal D\|\|G\|/y=O_{L^p}(L^{-3/2}/y)$. Finally, the direct frame estimate $\|\mathcal F_z\|\le\|\mathcal D\|^{1/2}/y$ gives

$$
\|z\mathcal F_zR_zV\|
\le\|\mathcal D\|^{1/2}\|V\|/y
=O_{L^p}(L^{-3/2}/y).
$$

These bounds prove (13).

Let $y_L/\sqrt L\to\infty$. The [two-path reduction](odd-tree-square-reduction.md) gives $V^2=\mathcal T_{16}+O_{L^p}(L^{-2})$, and (2) gives $\mathcal D=O_{L^p}(L^{-2})$. Hence, uniformly over every spectral compression, including all exact central eigenspaces,

$$
\boxed{
L P_E(iy_L\mathcal Z_{iy_L})P_E
=-3L P_E\mathcal T_{16}P_E+o_{L^p}(1).
}
\tag{14}
$$

Equation (14) does not prove that either side stays nonzero. It proves that removing the random Stein residual at the needed operator scale would already solve the original central two-path problem. The expectation identity (9), even with the improved mixed-frame contraction, cannot perform that removal. The remaining full-column maximum therefore remains open.
