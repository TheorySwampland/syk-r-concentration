# Uniform incidence slope for adjacent rotation weight

Date: 2026-10-27. Author: Lacia research team.

Status: the dimension inequality required by the adjacent-weight joint-tensor argument holds uniformly for every odd $q\ge5$, with slope strictly below $499/525$. This note supplies the dimension estimate; applying it to an actual tensor also requires nonzero coupling of every source summand. The actual even coefficient must range over the full primitive rotation-weight-zero space for the coefficient dimension used here.

The [unit entry](../ENTRY.md) was read in full in this batch. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Actual dimension

Let $q=2s+3\ge5$, $n=3s+3$, and let $W=X\oplus Y$ be the rotation eigenspace decomposition, with $\dim X=\dim Y=n$. Normalize the symplectic form $L\in X\otimes Y$ and put $D=L^s$. Rotation weight means $X$ degree minus $Y$ degree.

The even coefficient ranges over the full primitive space of bidegree $(s+1,s+1)$, and the positive-weight odd coefficient ranges over the primitive space of bidegree $(s+2,s+1)$. Their dimensions are

$$
\begin{aligned}
A&=\binom n{s+1}^{\!2}-\binom ns^{\!2},\\
B&=\binom n{s+2}\binom n{s+1}
-\binom n{s+1}\binom ns.
\end{aligned}
\tag{1}
$$

For $0\le l\le s$, the source dimensions at adjacent weights are

$$
U_l=\binom n{s+l}\binom n{s-l},\qquad
u_l=U_l-\mathbf1_{l=0},\qquad
v_l=\binom n{s+l-1}\binom n{s-l}.
\tag{2}
$$

Here $u_l$ is the weight-$2l$ part of $\Lambda^{2s}W/\mathbb CD$, and $v_l$ is the weight-$(2l-1)$ part of $\Lambda^{2s-1}W$. The primitive target of degree $2s+4$ and weight $2l$ has dimension

$$
P_l=\binom n{s+2+l}\binom n{s+2-l}
-\binom n{s+1+l}\binom n{s+1-l}.
\tag{3}
$$

All displayed primitive dimensions follow from the surjective symplectic lowering map in the indicated degrees. In particular, the target is present at $s=1$ as well.

## Coefficient ratio

Write $C=\binom ns$. Binomial log-concavity gives

$$
U_l\le C^2,\qquad
v_l\le\binom n{s-1}C
=\frac{s}{2s+4}C^2<\frac{C^2}{2}.
\tag{4}
$$

The second product is maximal at the adjacent indices $s-1,s$, attained at $l=0$ or $l=1$. The exact coefficient ratios are

$$
\frac A{C^2}
=\left(\frac{2s+3}{s+1}\right)^2-1>3,
\qquad
\frac B{C^2}
=\frac{2s+3}{s+1}
\left(3-\frac2{s+2}\right)>\frac{14}{3}.
\tag{5}
$$

Consequently

$$
\boxed{
\max\left\{\frac{u_l}{A},\frac{v_l}{B}\right\}<\frac13.
}
\tag{6}
$$

## Target ratio

Taking two successive binomial ratios in (3) gives the exact identity

$$
\boxed{
\frac{P_l}{U_l}
=\frac{s(3s+4)\bigl((2s+3)^2-l^2\bigr)}
{\bigl((s+1)^2-l^2\bigr)\bigl((s+2)^2-l^2\bigr)}.
}
\tag{7}
$$

For example, the first upward product ratio is $((2s+3)^2-l^2)/((s+1)^2-l^2)$. The difference between the second upward ratio and one is $s(3s+4)/((s+2)^2-l^2)$, giving (7).

The right side increases with $l^2$ on $0\le l\le s$. Indeed, with $a=(2s+3)^2$, $b=(s+1)^2$, $c=(s+2)^2$, its logarithmic derivative in $t=l^2$ is

$$
-\frac1{a-t}+\frac1{b-t}+\frac1{c-t}>0.
$$

At $l=0$, it factors as

$$
\frac{P_0}{U_0}
=\frac{s(3s+4)}{(s+1)^2}
\left(\frac{2s+3}{s+2}\right)^2
=\left(3-\frac{2s+3}{(s+1)^2}\right)
\left(2-\frac1{s+2}\right)^2.
$$

Both factors increase for real $s\ge1$. Thus

$$
\boxed{\frac{P_l}{U_l}\ge\frac{175}{36}\qquad(s\ge1, 0\le l\le s).}
\tag{8}
$$

Finally,

$$
\frac{v_l}{U_l}=\frac{s+l}{2s+4-l}<2,
$$

so

$$
\boxed{
\frac{u_l+v_l}{P_l}
\le\frac{U_l+v_l}{P_l}<\frac{108}{175}.
}
\tag{9}
$$

## Uniform slope

Combining (6) and (9) proves

$$
\boxed{
\theta_l=
\max\left\{\frac{u_l}{A},\frac{v_l}{B}\right\}
+\frac{u_l+v_l}{P_l}
<\frac13+\frac{108}{175}
=\frac{499}{525}<1.
}
\tag{10}
$$

The quotient by $D$ at weight zero only improves the estimate. Negative output weights also obey it: $U_{-l}=U_l$ and $P_{-l}=P_l$, while

$$
\frac{v_{-l}}{U_l}=\frac{s-l}{2s+4+l}
\le\frac{s+l}{2s+4-l}=\frac{v_l}{U_l}.
$$

At $l=s$, the negative-side odd source is absent, consistently with this formula.

## Tensor use and scope

The [weighted-balance incidence lemma](odd-maximal-power-rank.md#weighted-balance) has precisely the slope (10) when applied to the actual block

$$
(u,\xi)\longmapsto C_\Gamma(u)+C_{\beta_+}(\xi)
$$

at output weight $2l$, provided every irreducible source summand has nonzero actual coupling. The full primitive coefficient spaces in (1) and the primitive target in (3) are irreducible for the stabilizing $\operatorname{GL}(X)$ action. The source Lefschetz summands have distinct highest weights, so the source Gram normalization is available once those couplings are established.

This estimate uses the same coefficient spaces for every output weight. Nonempty block rank opens can therefore be intersected in one actual coefficient space; the estimate does not authorize replacing the coefficients independently across weights.

The value $A$ in (1) is the dimension of the full primitive weight-zero even coefficient space. It is not the dimension of its paired diagonal subspace, so the proof cannot be applied to that smaller family by retaining the same bound. Nor does the dimension estimate alone establish the nonzero coupling, full forced-kernel vanishing, or an RC range.
