# Separate quadratic Bethe products in the actual row space

Date: 2026-10-28. Status: complete derivation of the product reduction below; independent review pending. Full linear span of the actual rows, the critical projected-power determinant, and RC remain unresolved.

The previous batch placed the single combination $2T_1^2+(p-1)T_2$ in the actual Bethe row space. For every $p\ge3$, the first and second actual rows together separate its two terms: both $T_1^2$ and $T_2$ individually belong to that linear space. This is a genuine product reduction inside the original degree-$(p-1)$ source budget. It does not assert that all products of actual rows remain actual rows.

## Retained setup

Use the setup and generic coefficient open of [gaudin-row-closure.md](gaudin-row-closure.md). Thus $N=3p-1$, $P_p=\ker f|_{(T_N)_p}$,

$$
h=\pi_p(W^p),\qquad W=\sum_i a_i z_i,\qquad
A_h(\beta)=\pi_p\star(h\beta),\qquad
\mathcal W_h=\operatorname{im}A_h\subseteq P_p.
$$

Put $X_i=\pi_pN_i|_{P_p}$, $S=\sum_i a_i$, $S_2=\sum_i a_i^2$, and

$$
\Theta=\sum_i a_iX_i,\qquad
\Theta_2=\sum_i a_i^2X_i,\qquad
J_3=\sum_i a_i^3G_i,
$$

where $G_i$ is the permutation-normalized Gaudin Hamiltonian. The coefficient form is bilinear. The [constant Bethe overlap](gaudin-mechanism.md) identifies a vector $v\in P_p$ with its normalized functions $\langle v,v(t)\rangle/c$, where $c=(-1)^p(2p)!$ and $v(t)$ ranges over the regular simple Bethe eigenbasis.

The first-row calculation proves $h,\Theta h,\Theta_2h\in\mathcal W_h$. The operator $\Theta$ lies in the commuting Gaudin algebra and has eigenvalue $T_1=\sum_\alpha t_\alpha$. No commutativity of the individual $X_i$ is assumed.

## Two independent actual quadratic combinations

Set

$$
D_p=2p(p+1)(2p-1),\qquad e_2(a)=\sum_{i<j}a_ia_j.
$$

The [first-row identity](bethe-span-bridge.md), multiplied by $a_i^2$ and summed, gives

$$
\boxed{
D_p\Theta_2h=
\left[(p+1)^2\Theta^2-2p(p-1)J_3+C(a)I\right]h,}
\tag{1}
$$

where

$$
C(a)=2p^2S_2+2p(p-1)\bigl((N-1)S_2+e_2(a)\bigr)-p^2S^2.
$$

For a direct algebraic reduction, the established operator-on-$h$ formula is

$$
D_pX_i h=
\left[2p^2I-
\bigl(2p(p-1)a_iI+(p+1)\Theta-pSI\bigr)
(G_i-c_iI)\right]h,
$$

with $c_i=\sum_{j\ne i}(a_i-a_j)^{-1}$. Use

$$
\sum_i a_i^2(G_i-c_iI)=-(p+1)\Theta-pSI,
$$

$$
\sum_i a_i^3(G_i-c_iI)=J_3-\bigl((N-1)S_2+e_2(a)\bigr)I.
$$

All operators in these two sums commute with $\Theta$, which proves (1). Since $\Theta_2h$ and $h$ are actual rows, it follows that

$$
\bigl[(p+1)^2\Theta^2-2p(p-1)J_3\bigr]h\in\mathcal W_h.
\tag{2}
$$

The [second-row contraction](gaudin-mechanism.md#a-second-root-moment-in-the-actual-row-space) already proves, for $p\ge3$,

$$
\bigl[3(p+1)\Theta^2-(p-1)J_3\bigr]h\in\mathcal W_h.
\tag{3}
$$

The determinant of the coefficient matrix of (2)--(3) is

$$
\det\begin{pmatrix}(p+1)^2&-2p(p-1)\\3(p+1)&-(p-1)\end{pmatrix}
=(p-1)(p+1)(5p-1)\ne0.
$$

Therefore

$$
\boxed{\Theta^2h\in\mathcal W_h,\qquad J_3h\in\mathcal W_h
\qquad(p\ge3).}
\tag{4}
$$

The precise conclusion concerns the indicated vectors. It does not remove $h$ from an operator-on-vector identity, and it does not show that $\Theta$ preserves the full image.

## Separate root moments

On a regular Bethe eigenvector the eigenvalue of $J_3$ is

$$
j_3=(2p-2)S_2+e_2(a)+T_1^2-ST_1-(p+2)T_2,
\qquad T_2=\sum_\alpha t_\alpha^2.
\tag{5}
$$

The derivation in the parent note retains the full Bethe equations and all scalar site terms. Equations (4)--(5), together with the known actual constant function and $T_1$, prove

$$
\boxed{1,\ T_1,\ T_1^2,\ T_2\text{ all belong to the actual linear row space}.}
\tag{6}
$$

This statement does not assume these four functions are linearly independent at every parameter. The assertion is their simultaneous membership on the same generic coefficient open.

## Exact moment recurrence and its limit

There is a uniform recurrence containing (1). For integers $m\ge0$, put

$$
\Theta_m=\sum_i a_i^mX_i,\qquad S_m=\sum_i a_i^m,
\qquad \mathsf J_m=\sum_i a_i^m(G_i-c_iI).
$$

Every $\Theta_mh$ is a linear combination of first actual rows. Summing their exact formula gives

$$
\boxed{
D_p\Theta_mh=
\left[2p^2S_mI-2p(p-1)\mathsf J_{m+1}
-\bigl((p+1)\Theta-pSI\bigr)\mathsf J_m\right]h.}
\tag{7}
$$

Thus the displayed combination of a next Gaudin moment and a product with $\Theta$ always belongs to the actual row space. It does not separate those terms without another actual-row identity. For $m=2$, the second-row combination (3) supplies exactly that additional identity. Higher $m$ require corresponding independent higher rows; merely iterating (7) would assume the missing product closure.

The [all-row determinant formula](bethe-row-generating.md) and exact [filtered Bethe algebra](gaudin-row-closure.md) make this a finite degree problem. The noncommuting compressed-number result in [gaudin-product-closure.md](gaudin-product-closure.md) provides a different sufficient closure condition, but its hopping/projection correction is still present.

## Continuation boundary

The gain is separate actual membership of the two quadratic root functions, with a nonsingular symbolic coefficient matrix and no increase of the physical input degree. The next useful target is an all-degree analogue providing enough independent actual combinations to separate every product within the degree-$(p-1)$ source budget. An alternative is injection on the joint primitive source $\ker f\cap\ker f_a$, which would settle the top filtered row layer.

No finite parameter instance or numerical rank was used. The universal RC target and the full projected-power determinant are not settled by (6).
