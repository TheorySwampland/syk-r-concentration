# The ordered first-factor recurrence in the repaired chain

Date: 2026-11-01. Status: the exact recurrence, primitive compatibility conditions, and common-frame formula below have complete derivations; independent review is pending. They do not identify the complete star Schur equation with a Hermite interpolation condition.

The [entry](../ENTRY.md) was reread in full. The actual [cross-coefficient chain](diagonal-cross-pfaffian.md) and [graded transfer identities](repaired-star-transfer.md) are accepted inputs. The body depth and auxiliary size remain symbolic; no physical-instance matrix or numerical rank is used.

## The actual rectangular equation

Let $M=M_{s,2c}$, $c\ge1$, with critical degree $d=s+c-1$. Put $\mathcal B=M_d$ and $\mathcal Z=M_{d+1}$. Let

$$
f_i=x+t_i y,\qquad t_i\ne0,
\qquad L_tu_i=f_i e_i+z e_{i+1}\quad(0\le i<h).
$$

The actual first directional map is

$$
L_t^{\mathsf T}:X\otimes\mathcal B\longrightarrow Y\otimes\mathcal Z.
$$

Its literal kernel equations are

$$
\boxed{f_i p_i+z p_{i+1}=0\quad\text{in }\mathcal Z,
\qquad0\le i<h.}
\tag{1}
$$

Each nonnull $f_i$ is injective from $\mathcal B$ to $\mathcal Z$. Its image has the actual middle Lefschetz complement

$$
P_i=\ker(f_i:\mathcal Z\to M_{d+2}),
\qquad \dim P_i=s+1.
$$

Let $\Pi_i$ be projection onto $P_i$ along $f_i\mathcal B$, and define

$$
T_i=(f_i^2)^{-1}f_i z:\mathcal B\to\mathcal B,
\qquad
\nu_i=\Pi_i z:\mathcal B\to P_i.
\tag{2}
$$

These are actual graded maps. The primitive decomposition gives

$$
z p=f_iT_i p+\nu_i p.
$$

Consequently (1) is exactly equivalent to

$$
\boxed{p_i=-T_i p_{i+1},\qquad \nu_i p_{i+1}=0.}
\tag{3}
$$

Thus the complete first-factor kernel is in bijection with the last component $p_h\in\mathcal B$ satisfying the ordered observations

$$
\boxed{
\nu_iT_{i+1}T_{i+2}\cdots T_{h-1}p_h=0,
\qquad0\le i<h.}
\tag{4}
$$

The empty product is the identity. The signs omitted from (4) are nonzero scalars and do not affect its zero equations; the full reconstructed components carry the signs from (3). Formula (4) retains the dependence of every propagated source on all later nodes.

## All nodes in one body frame

Use the degree-zero flavor raising operator $N$ with

$$
[N,y]=x,\qquad[N,x]=0,\qquad[N,z]=2y.
$$

Let $g_i=\exp(N/t_i)$, acting in the relevant body degree. Since

$$
f_i=t_i g_i y g_i^{-1},\qquad
g_i^{-1}zg_i=z-\frac2{t_i}y+\frac1{t_i^2}x,
$$

the actual source transfer is

$$
\boxed{
T_i=\frac1{t_i}g_i
\left(B-\frac2{t_i}I+\frac1{t_i^2}A\right)g_i^{-1},
\quad
A=(y^2)^{-1}xy,\quad B=(y^2)^{-1}yz.}
\tag{5}
$$

For the primitive rows put $P=\ker(y:\mathcal Z\to M_{d+2})$ and $L_x=\Pi_0x$, $L_z=\Pi_0z$. The natural identification $g_i:P\to P_i$ gives

$$
\boxed{g_i^{-1}\nu_i
=\left(L_z+\frac1{t_i^2}L_x\right)g_i^{-1}.}
\tag{6}
$$

The term proportional to $y$ disappears because $\Pi_0y\mathcal B=0$. Equations (5)--(6) use the same node in its transfer, frame change, and primitive row.

For instance, if $a_i=1/t_i$ and $q_i=g_i^{-1}p_i$, the adjacent propagation contains the actual frame factor $\exp((a_{i+1}-a_i)N)$:

$$
q_i=-a_i(B-2a_iI+a_i^2A)
\exp((a_{i+1}-a_i)N)q_{i+1}.
\tag{7}
$$

It cannot be replaced by independent observations of $A$ and $B$ on one unchanged vector. This is exactly the source-dependence that a subsequent word-detector argument must control.

## A uniform dimension obstruction to deleting this kernel

The observation map in (4) has target dimension $h(s+1)$. Therefore

$$
\boxed{
\dim\ker L_t^{\mathsf T}
\ge\max\{\dim\mathcal B-h(s+1),0\}.}
\tag{8}
$$

Distinct nodes do not remove this elementary dimension constraint. In particular, on the entire label-two boundary family $c=1$, $h=s+2$,

$$
\dim\mathcal B=\frac32(s+1)(s+2),
\qquad
\boxed{\dim\ker L_t^{\mathsf T}\ge\frac{(s+1)(s+2)}2.}
\tag{9}
$$

This is a symbolic family satisfying the strict auxiliary margin $h>s+c$. It is not a numerical counterexample to the compound: the mixed top-star block may still detect these first-factor sources. It shows that a proof cannot simply declare (4) injective because the node count exceeds the body depth.

Tensoring any such first-factor source with the untouched auxiliary $Y$ factor gives a cross-block kernel, since the actual cross map factors as $\mathsf T_{L_t}^*\tau_Y\mathsf T_{L_t}$. Those cross classes still have to satisfy the mixed top-star equation before they become full compound classes. The earlier top-only family obstruction is not transferred to this repaired chain.

## The precise Hermite gap

The [jet reconstruction](star-jet-reconstruction.md) supplies actual value-and-derivative conditions for normalized inverse maps coming from one middle-body vector. Equations (3)--(7) supply the exact propagation of a source through the rectangular chain. Neither statement identifies the $2h$ source slots of the complete star Schur operator with a set of those Hermite jets from one common vector.

A valid identification would have to derive the primitive compatibility at every node, the equality of the reconstructed middle vectors, and the remaining top-star equations from the actual Schur rows, including their rank-$s+1$ cocycle defects. That derivation remains open. The current recurrence and dimension constraint are retained as exact inputs and as a limit on a naive node-count argument.
