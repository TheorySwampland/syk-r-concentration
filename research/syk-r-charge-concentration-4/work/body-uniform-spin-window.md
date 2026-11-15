# An explicit uniform spin window for every body label

Date: 2026-11-15. Status: the same-auxiliary singular-value estimate and the uniform spin window below have complete analytic derivations, pending independent review. Their constants depend polynomially on the total body label. They refine the earlier fixed-body estimate without replacing an actual body quotient by its free presentation.

The [entry](../ENTRY.md) was reread in full. Inputs are the complete compact Lefschetz normalization in [the primitive Frobenius theorem](body-primitive-frobenius-sign.md) and the elementary coherent product estimate in [the earlier spin-floor note](body-coherent-spin-floor.md). No finite physical parameter enumeration or numerical rank is used.

## Use the actual graded map before invariant normalization

Let $M=M_{s,2c}$, $s,c\ge0$, $m=s+c\ge1$, and put

$$
\mathcal B=M_{m-1},\qquad
\mathcal B_+=M_{m+1},\qquad
B=m(m+1),\qquad b=s+2c-1.
$$

Use the positive compact symplectic norm on every actual grade. Write

$$
A_{ij}=m_{x_ix_j}:\mathcal B\longrightarrow\mathcal B_+,
\qquad A_{ij}=A_{ji},\qquad
Q_0=\sum_iA_{ii}.
$$

These are the full quotient multiplication maps. No inverse of $Q_0$ is taken. Every critical body spin is at most $b\le2m-1$.

For each real unit $n$, nonnull Lefschetz identifies

$$
a(n)=m_{(n\cdot x)^2}
$$

between the complete critical grades. A Lefschetz spin $r$ contributing to weight $-1$ has $1\le r\le m$. In the fixed normalization $E=2m_{n\cdot x}$, the two-step singular value from weight $-1$ to weight $+1$ is $r(r+1)/4$. Hence

$$
\boxed{\sigma_{\min}(a(n))\ge\tfrac12,\qquad
a(n)^\dagger a(n)\ge\tfrac14 I.}
\tag{1}
$$

Both one-step maps used in $A_{ij}$ have norm at most $\sqrt B/2$, so

$$
\boxed{
\|A_{ij}\|\le B/4,\qquad
\sum_{i,j}\|A_{ij}\|\le9B/4,\qquad
\|Q_0\|\le3B/4.
}
\tag{2}
$$

These estimates include all Lefschetz strings and all their multiplicities. They hold for scalar and positive generator labels alike.

## A uniform coherent singular-value bound

Let $\mathsf T_h$ denote coherent compression on the auxiliary spin $h$. It acts on rectangular symbols between the two body grades as well as on square ones. The exact positive compression defect and the polynomial product estimate give

$$
0\le
\mathsf T_h(a^\dagger a)-\mathsf T_h(a)^\dagger\mathsf T_h(a),
\qquad
\|\mathsf T_h(a^\dagger a)-\mathsf T_h(a)^\dagger\mathsf T_h(a)\|
\le\frac{L_a^2}{h+1}.
$$

Here $a(n)=\sum_{i,j}n_in_jA_{ij}$, and its degree-weighted coefficient norm satisfies $L_a\le9B/2$ by (2). Positivity and (1) therefore imply

$$
\boxed{
\mathsf T_h(a)^\dagger\mathsf T_h(a)
\ge\left[\frac14-\frac{81B^2}{4(h+1)}\right]I.
}
\tag{3}
$$

In particular,

$$
\boxed{h+1\ge108B^2\quad\Longrightarrow\quad
\sigma_{\min}(\mathsf T_h(a))\ge\tfrac14.}
\tag{4}
$$

This proves the finite compression bound from a pointwise lower singular value and a controlled defect. It does not assume that pointwise inversion commutes with compression.

The exact second coherent moment yields the actual same-auxiliary square

$$
\begin{aligned}
S_h&=\sum_{i,j}J_iJ_j\otimes A_{ij}\\
&=\frac{(h+1)(2h+3)}2\,\mathsf T_h(a)
-\frac{h+1}2\,I\otimes Q_0.
\end{aligned}
\tag{5}
$$

Equations (2) and (4) give

$$
\sigma_{\min}(S_h)
\ge\frac{(h+1)(2h+3-3B)}8.
$$

The condition in (4) implies $h\ge3B$, since $B\ge2$. Thus

$$
\boxed{\sigma_{\min}(S_h)\ge\frac{h(h+1)}8
\qquad(h+1\ge108B^2).}
\tag{6}
$$

This is a bound on the complete graded source-target map, independent of an invariant-quadratic inverse or the dimension of a chosen presentation.

## Explicit lower and upper kernel-spin bound

Up to the harmless common matched-net normalization, the actual two-auxiliary product is

$$
K_h=\sum_{i,j}J_{A,i}J_{B,j}\otimes A_{ij}.
$$

Let $X\ne0$ be any actual spin-$T$ kernel vector, including an ordinary antisymmetric source. With full body angular momentum $L_j$,

$$
J_{B,j}=J_{{\rm tot},j}-J_{A,j}-L_j.
$$

Using this identity without commuting $L_j$ through a body multiplier, and then (2) and (6), gives

$$
\frac{h(h+1)}8\|X\|
\le h\frac{9B}{4}(T+b)\|X\|.
$$

Therefore

$$
\boxed{T\ge\frac{h+1}{18B}-b.}
\tag{7}
$$

For the opposite endpoint use $J_B=J_A-D$ and

$$
\mathbf D^2=4h(h+1)-(\mathbf J_A+\mathbf J_B)^2.
$$

Auxiliary-pair spin on a total-$T$ source is at least $\tau=\max(0,T-b)$. The same complete norm estimate then gives

$$
\boxed{\tau(\tau+1)\le
4h(h+1)-\frac{(h+1)^2}{324B^2}.}
\tag{8}
$$

Both (7) and (8) hold under the single explicit hypothesis $h+1\ge108B^2$. Their derivation uses all body and auxiliary multiplicities before any kernel constituent is selected.

## A common polynomial interior range

A convenient stronger condition, uniform over every pair with total label $m$, is

$$
\boxed{h\ge10368(m+1)^5.}
\tag{9}
$$

It implies (4), as well as $h+1\ge36Bb$. Equation (7) then yields $T\ge(h+1)/(36B)$ and hence

$$
\frac{T(T+1)}{h(h+1)}\ge\frac1{1296B^2}.
$$

For the upper bound, the source triangle gives $\tau\le2h$. Consequently

$$
T(T+1)\le\tau(\tau+1)+4bh+b(b+1).
$$

Condition (9) implies $h\ge5184(b+1)B^2$ and $h\ge b+1$, since $b+1\le2m$. Thus $4bh+b(b+1)\le5bh$ is at most half of $(h+1)^2/(324B^2)$. Substituting (8) proves the simultaneous interior estimate

$$
\boxed{
\delta_m\le\frac{T(T+1)}{h(h+1)}\le4-\delta_m,
\qquad
\delta_m=\frac1{1296m^2(m+1)^2}.
}
\tag{10}
$$

The slightly stronger upper margin obtained by this proof is not needed. In particular the endpoint constant has an explicit polynomial dependence on $m$, rather than an unspecified dependence on the full body dimension.

The same range puts every actual kernel spin above three and gives

$$
T(T+1)>s(2h-s+1).
\tag{11}
$$

Indeed the left side is at least $h(h+1)/(1296B^2)$, while the right side is at most $2mh$; (9) implies $h+1>2592mB^2$. If $s=0$ the right side is zero. Together with [the quantitative one-site signs](higher-label-eventual-sign.md), (11) makes every positive-label self-normal definite in this explicit range.

The window alone does not separate distinct kernel spins. The [actual all-label recoupling](body-vector-subprincipal.md) and its cluster argument supply that separate mechanism at fixed body. Bounding their remaining constants uniformly in $m$ is a concrete quantitative continuation target. The full RC proposition and the unpruned growing-label region are not settled by (10).
