# Elimination of the paired-cube column residual

Date: 2026-10-23. Author: Lacia research team. Status: uniform theoretical deduction, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

This note proves the residual-rank assertion used in the [full column reduction](paired-cube-column-reduction.md). It extends the actual [paired-cube coefficient slice](paired-cube-zero-compatibility-witness.md) to independent column primitives. The crucial new input is the [upper mixed primitive row](paired-cube-upper-mixed-injection.md). The proof is a rank-open statement in the full coefficient space; it does not assume that any unrelated generic quotient condition meets the witness slice.

The proof below covers $s\ge4$. The [endpoint argument](paired-cube-column-endpoint.md) proves the same residual conclusion for $s=1,2,3$, so together the two notes cover every odd $q\ge5$.

## Residual theorem

Let

$$
q=2s+3,\qquad s\ge4,\qquad
W=H\oplus U_1\oplus U_2\oplus U_3,
\qquad \dim H=6s+2,\quad\dim U_i=2.
$$

Write $x$ for the symplectic form on $H$, $\eta_i$ for the volume form of $U_i$, and

$$
\omega=x+\eta_1+\eta_2+\eta_3,\qquad L=\omega\wedge-.
$$

Let

$$
I=\bigcap_{i=1}^3\operatorname{Ann}(\eta_i)\subset\Lambda W.
$$

Thus every monomial in $I$ contains at least one vector from each $U_i$, and multiplication by $L$ on $I$ is multiplication by $x$. As before,

$$
\Lambda^{2q-4}W
=L^{s-1}\Lambda^{q+1}W\oplus T,
\qquad
T=\ker L|_{\Lambda^{2q-4}W}=L^{s-2}P_W^{q+3},
$$

and $\pi_T$ denotes projection along this direct sum.

For a coefficient $\beta\in\Lambda^qW$, consider the actual linear solution space

$$
\begin{aligned}
\mathcal K_\beta
=\{(b,r,h)\in&
I^{q-2}\oplus I^{2q-4}\oplus\Lambda^{q-4}W:\\
&\beta b=xr,\qquad \pi_T(\beta h+r)=0\}.
\end{aligned}
\tag{1}
$$

It always contains the subspace

$$
\mathcal F_\beta
=
\left\{
(xz,\beta z,-z+L^{s-1}v):
z\in I^{q-4},\ v\in W
\right\}.
\tag{2}
$$

**Theorem.** A nonempty Zariski open in the full space $\Lambda^qW$ satisfies

$$
\boxed{\qquad \mathcal K_\beta=\mathcal F_\beta.\qquad}
\tag{3}
$$

In particular every solution of (1) has $b\in xI^{q-4}$. No cycle assumption on a preimage under $L^{s-1}$ is used.

## Actual witness and gauge

Use the same affine coefficient slice as in the zero-compatibility witness:

$$
\beta=x\gamma_0+\eta_1\gamma_1+\eta_2\gamma_2+\eta_3\gamma_3
+\sum_\sigma t_\sigma\delta_\sigma,
\qquad
\gamma_i\in P_H^{2s+1},\quad
\delta_\sigma\in P_H^{2s}.
\tag{4}
$$

The eight $t_\sigma$ contain one basis vector from each $U_i$. Every occurrence of each coefficient in the following equations is retained.

The transformation

$$
(b,r,h)\longmapsto
(b-xz,\ r-\beta z,\ h+z),
\qquad z\in I^{q-4},
\tag{5}
$$

preserves (1). We call (5) the residual gauge. Adding or subtracting $L^{s-1}v$ from $h$ also preserves (1).

Fix the set of planes contributing a single vector. If their number is $k$, an element of $I$ has a paired factor in each of the other $3-k$ planes. Its $H$-degrees in $b$ and $r$ are

$$
2s-5+k,\qquad 4s-4+k,
\tag{6}
$$

respectively. The degree-three part of (4) kills every $I$ sector with a paired plane. Only the $k=3$ sector can feed the $k=0$ sector through that coefficient part.

For a sector with a paired plane, the first equation of (1) consequently gives, after a fixed exterior sign is absorbed,

$$
r=\gamma_0b+\rho,\qquad x\rho=0.
\tag{7}
$$

The corresponding $\rho$ lies in $I\cap T$. Its primitive representative has only single-vector carrier factors, so it belongs to the common contraction kernel $J$ from the zero-compatibility witness. Hence the necessary projected equation outside $J$ is

$$
\pi_T(\beta h+\gamma_0b)=0\pmod{I\cap T}.
\tag{8}
$$

This use of (7) does not cancel $x$ in a high exterior degree.

## Removal of the one-pair sector

First set all $\delta_\sigma$ to zero and consider $k=2$. There is one paired plane, with form $\eta$. Write the $h$ component as $h_0+\eta h_1$, and write $b$ for its coefficient in the top paired position.

The same $P_H^{2s+2}$ channel as in the previous witness now gives

$$
\Pi\!\left[
\gamma_0\bigl(xh_1+b-(s-1)h_0\bigr)+\gamma_1h_0
\right]=0,
\tag{9}
$$

where $\Pi$ extracts $x^{s-2}P_H^{2s+2}$. The previously proved two-row injection forces

$$
h_0=0,\qquad b=-xh_1.
\tag{10}
$$

Thus $b$ is in $xI^{q-4}$ and the gauge removes this sector. Its remaining $h$ and $r$ vanish by the corresponding zero-compatibility sector argument.

## Removal of the two-pair sector

For $k=1$, use paired forms $\eta_a,\eta_b$ and write

$$
h=h_0+\eta_ah_a+\eta_bh_b+\eta_a\eta_bh_{ab}.
$$

Let $b$ again denote its top-paired residual coefficient. Put $A=s-1$. The lower primitive channel $P_H^{2s+1}$ adds $xb$ to the first source expression from the earlier three-row calculation. Its three expressions are therefore

$$
\begin{aligned}
H_0&=sA h_0-Ax(h_a+h_b)+x^2h_{ab}+xb,\\
H_a&=-Ah_0+xh_b,\\
H_b&=-Ah_0+xh_a.
\end{aligned}
\tag{11}
$$

The three-row injection gives

$$
h_0=xv,\qquad h_a=h_b=Av,\qquad
xh_{ab}+b=A(s-2)v,
\qquad v\in\Lambda^{2s-4}H.
\tag{12}
$$

Here only low-degree injectivity of $x$ is used.

The upper channel antisymmetric in the two paired planes has no contribution from the added top-paired term $\gamma_0b$. Since $(\eta_a-\eta_b)(\eta_a+\eta_b)=0$, it gives

$$
\Pi_{\mathrm{asym}}\bigl((\gamma_a-\gamma_b)v\bigr)=0,
\tag{13}
$$

where $\Pi_{\mathrm{asym}}$ extracts $x^{s-3}P_H^{2s+3}$.

The actual one-row tensor

$$
P_H^{2s+1}\otimes
\left(\Lambda^{2s-4}H/\mathbb Cx^{s-2}\right)
\longrightarrow P_H^{2s+3}
\tag{14}
$$

is generically injective in its second slot. Every retained primitive block couples nontrivially: on $x^{s-2-j}P_H^{2j}$, $1\le j\le s-2$, the usual highest-weight construction uses $j-1$ paired contractions. If $R=\binom{6s+2}{2s+1}$, the source dimension is less than $R/32$, the coefficient dimension is greater than $3R/4$, and the target dimension is greater than $R$ for $s\ge4$. Its balanced rank-stratum slope is therefore less than $7/96$.

It follows that $v\in\mathbb Cx^{s-2}$. Equation (12) now gives $b\in xI^{q-4}$. After the gauge, the earlier zero-compatibility sector injection again removes the remaining source, apart from the fixed $L^{s-1}U_i$ direction.

Thus at $\delta_\sigma=0$ the entire $\{k=1,2\}$ block of (1) has exactly its universal solution subspace from (2). Its dimension is constant, and the defining matrix depends polynomially on all coefficients. This minimal-kernel condition is therefore a nonempty rank open in the full slice (4), and remains available when the $\delta_\sigma$ vary.

## The all-single residual

It remains to analyze the $\{k=0,3\}$ block. Write the zero-single part of $h$ as

$$
h=\sum_{I\subseteq\{1,2,3\}}\eta_Ih_I,
\qquad
x_I=x^{|I|}h_I\in\Lambda^{2s-1}H.
\tag{15}
$$

Let $b_0\in\Lambda^{2s-5}H$ be the coefficient of the all-paired part of $b$. Let

$$
b_\sigma\in\Lambda^{2s-2}H,\qquad
h_\sigma\in\Lambda^{2s-4}H
$$

be the all-single parts of $b$ and $h$. Set

$$
g_\sigma=xh_\sigma+b_\sigma,\qquad
z=x^3h_{123}+x^2b_0.
\tag{16}
$$

These combinations are invariant under the residual gauge in their corresponding sectors.

The $k=0$ part of $\beta b=xr$ has the form

$$
xr_0=x\gamma_0b_0+\sum_\sigma\delta_\sigma b_\sigma,
\tag{17}
$$

after fixed complementary-pairing signs are absorbed into the eight coefficient labels. In the projected equation, the contribution of $r_0$ combines with that of the degree-three coefficient acting on $h$ as

$$
x^{-1}\sum_\sigma\delta_\sigma(xh_\sigma+b_\sigma)
=x^{-1}\sum_\sigma\delta_\sigma g_\sigma.
\tag{18}
$$

Equation (18) means division on each relevant nonzero $H$-Lefschetz string component. The ambiguity is a vector in $\ker x$, whose contribution belongs to $I\cap T$ and is discarded only after passing to that quotient. Existence of $r_0$ is supplied by (17), not assumed for arbitrary right sides.

### Middle-channel difference

The two differences in the $P_H^{2s+2}$ channel do not involve the top all-paired amplitude. They are therefore unchanged by either term in (16). The four-row primitive injection gives

$$
x_i=A x_\varnothing\quad(i=1,2,3),\qquad
x_{12}=x_{13}=x_{23}=y,
\qquad A=s-1.
\tag{19}
$$

In particular $x_\varnothing$ is divisible by $x$. Define

$$
v=x^{-1}x_\varnothing,\qquad
w=x^{-1}y,\qquad
t=x^{-1}z.
\tag{20}
$$

All three are honest forms in $\Lambda^{2s-3}H$: from (15)--(16), $y$ is divisible by $x^2$ and $z$ by $x^2$. Only inverse maps on injective low-degree powers are used in (20).

### Upper-channel difference

The $P_H^{2s+4}$ channel has only paired degrees two and three. Its quotient relation is that the degree-three amplitude equals $(s-3)$ times each degree-two amplitude. Substituting (19) gives, for every pair $\{i,j\}$,

$$
\Pi_{\mathrm{up}}\!\left[
\gamma_0\bigl(t-(A-2)w\bigr)
+\Gamma w
-A(A-2)(\gamma_i+\gamma_j)v
+\sum_\sigma\delta_\sigma g_\sigma
\right]=0,
\qquad \Gamma=\gamma_1+\gamma_2+\gamma_3.
\tag{21}
$$

All products in (21) have degree $4s-2$ on $H$, and $\Pi_{\mathrm{up}}$ extracts their $x^{s-3}P_H^{2s+4}$ component.

Subtract two equations in (21). The entire degree-three coefficient row cancels, along with the $\gamma_0$ and $\Gamma$ terms. Since $A(A-2)\ne0$ for $s\ge4$, this gives

$$
\Pi_{\mathrm{up}}\bigl((\gamma_i-\gamma_j)v\bigr)=0.
\tag{22}
$$

The upper one-row injection from the preceding witness applies to

$$
P_H^{2s+1}\otimes
\left(\Lambda^{2s-3}H/x^{s-2}H\right)
\longrightarrow P_H^{2s+4}.
$$

For a generic actual difference $\gamma_i-\gamma_j$, it follows that $v\in x^{s-2}H$. Consequently

$$
x_\varnothing\in x^{s-1}H.
\tag{23}
$$

Subtract the corresponding forced source $L^{s-1}v_0$ from $h$. This preserves (1) and makes $x_\varnothing=x_i=0$. The variables $y,z,w,t$ are understood henceforth after this subtraction.

### The upper mixed row

Equation (21) now becomes the single actual mixed row

$$
\Pi_{\mathrm{up}}\!\left[
\gamma_0\bigl(t-(A-2)w\bigr)+\Gamma w
+\sum_\sigma\delta_\sigma g_\sigma
\right]=0.
\tag{24}
$$

The upper mixed injection theorem applies to the two source quotients

$$
\mathcal B_{\mathrm{up}}
=\Lambda^{2s-3}H/x^{s-2}H,
\qquad
\mathcal D_{\mathrm{up}}
=
\Lambda^{2s-2}H/
\left(\mathbb Cx^{s-1}+x^{s-2}P_H^2\right).
\tag{25}
$$

Its coefficient slots are the same actual $\gamma_0,\Gamma,\delta_\sigma$ occurring in (24). Thus

$$
w,\ t-(A-2)w\in x^{s-2}H,
\qquad
g_\sigma\in\mathbb Cx^{s-1}+x^{s-2}P_H^2.
\tag{26}
$$

The second condition and $g_\sigma=xh_\sigma+b_\sigma$ immediately imply $b_\sigma\in x\Lambda H$. No further mixed row is needed to eliminate the all-single primitive residue.

The first condition gives $t\in x^{s-2}H$, hence

$$
z=xt\in x^{s-1}H\subset x^3\Lambda H
\qquad(s\ge4).
\tag{27}
$$

By (16), this means $x^2b_0\in x^3\Lambda H$. Ambient injectivity of $x^2$ on the relevant low exterior degree gives $b_0\in x\Lambda H$ as well.

Together with the $\{k=1,2\}$ block, this proves

$$
\boxed{\qquad b\in xI^{q-4}\qquad}
\tag{28}
$$

for every solution of (1), on a nonempty coefficient open in the slice (4).

## Completion inside the slice

Write $b=xz$. Apply the residual gauge (5), so that $b=0$. The remaining equations are

$$
xr=0,\qquad r\in I,\qquad \pi_T(\beta h+r)=0.
$$

Since $L|_I=x$, one has $r\in I\cap T$, and hence

$$
M_\beta[h]=-r\in I\cap T.
$$

Intersect the coefficient open just obtained with the previously proved strong zero-compatibility witness open in the same affine slice. Its injectivity gives $h\in L^{s-1}W$ and $r=0$. Undoing the gauge proves (3) within that slice.

All coefficient conditions used above are nonempty opens in one irreducible affine space. The upper mixed row uses $(\gamma_0,\Gamma)$, whose dependence on the four $\gamma_i$ is a surjective linear map. The upper difference rows are likewise pullbacks under surjective difference maps. The $\{k=1,2\}$ rank open contains the previously exhibited point with all $\delta_\sigma=0$ and is open in the full slice. Their intersection with the strong zero-compatibility open is therefore nonempty.

## Rank openness in the full coefficient space

The defining matrix of $\mathcal K_\beta$ in (1) is linear in $\beta$. The map in (2) from $(z,v)$ into $\mathcal F_\beta$ is injective for every $\beta$. Indeed, $xz=0$ forces $z=0$, because the $H$-degrees in $I^{q-4}$ are below the injectivity threshold for $x$; then $L^{s-1}v=0$ forces $v=0$. Therefore

$$
\dim\mathcal F_\beta=\dim I^{q-4}+\dim W
$$

is independent of $\beta$ and is a universal lower bound for $\dim\mathcal K_\beta$.

The slice argument exhibits a coefficient attaining that lower bound. Maximal matrix rank is open, so

$$
\{\beta:\dim\mathcal K_\beta=\dim I^{q-4}+\dim W\}
$$

is a nonempty open in the full space $\Lambda^qW$. On that open, the universal inclusion $\mathcal F_\beta\subseteq\mathcal K_\beta$ is equality. This proves (3).

In particular this open can be intersected with generic quotient-injection and lower-gap opens in the full coefficient space. The argument neither asserts nor requires that those other opens meet the special slice (4).

## Scope

The theorem resolves the actual residual system for the special pair quadrics throughout odd $q\ge11$, and the endpoint argument supplies $q=5,7,9$. Its application to full column boundary alignment is recorded separately in the generic quotient-and-gluing reduction. The present proof uses the full independent column primitives through $b$; it does not impose zero compatibility at the start or replace $b$ by a multiple of $\omega$ without proof.
