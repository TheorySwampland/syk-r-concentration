# The explicit first relation of the square-null annihilator

Date: 2026-11-15. Status: the canonical lift coefficients and complete first relation map below are derived uniformly, pending independent review. The relation retains the actual extension between the two null layers. No mixed-map rank is inferred from it.

The [entry](../ENTRY.md) was reread in full. The actual generator model and first relation degree in [the square-null module](null-square-terminal-module.md), together with the [binary Cartan presentation](body-binary-reduction.md), are accepted inputs. No finite physical parameter instance or numerical rank is used.

## Actual generator and lowering normalization

Put $a=2c$, $A=a+1$, and retain

$$
M=M_{s,2c},\qquad T=\mathbb C[x,Y],\qquad Y=2y,
\qquad N_1=\operatorname{Ann}_M(z),\quad N_2=\operatorname{Ann}_M(z^2).
$$

Choose the standard Cartan weight basis $p_0,\ldots,p_s$ of the generator space $(N_1)_s$, so that $p_0$ is the actual $z$-spin-zero bottom vector and

$$
H_zp_j=jp_j.
\tag{1}
$$

The complete first binary relation of $N_1$ is the coefficient family

$$
\boxed{
r_k=\sum_{j=0}^{s}
\binom{s}{j}\binom{A}{k-j}
x^{A-k+j}Y^{k-j}p_j,
\qquad0\le k\le A+s.
}
\tag{2}
$$

A term is absent unless $0\le k-j\le A$. These are the coefficients of $(x+\tau Y)^A\sum_j\binom{s}{j}\tau^jp_j$. They are independent in the free presentation and vanish in $N_1$.

Let $f_z$ be the actual lowering operator with $[z,f_z]=H_z$, and define $B=[f_z,Y]$. The needed brackets are

$$
[f_z,x]=0,\quad [H_z,Y]=Y,\quad
[z,B]=Y,\quad [B,Y]=-2x,\quad [B,x]=0.
\tag{3}
$$

Their normalization is fixed, for example, by the faithful standard symplectic realization

$$
\begin{aligned}
x&=2u_1\partial_{v_1},&
Y&=2(u_1\partial_{v_2}+u_2\partial_{v_1}),&
z&=2u_2\partial_{v_2},\\
f_z&=\tfrac12v_2\partial_{u_2},&
H_z&=u_2\partial_{u_2}-v_2\partial_{v_2},&
B&=v_2\partial_{v_1}-u_1\partial_{u_2}.
\end{aligned}
$$

Thus (3) is a Lie-algebra identity on every actual body representation, not a selected physical parameter calculation.

Use the following canonical lifts in the generator model of $N_2$:

$$
\boxed{
q_j=\frac1j f_zp_j\quad(1\le j\le s),
\qquad q_*=f_zYp_0=Bp_0.
}
\tag{4}
$$

Then $zq_j=p_j$ and $zq_*=Yp_0$. The $q_j$ have degree $s-1$ and are the unique lifts already identified in the square-null module. The vector $q_*$ has degree $s$; (4) fixes its previously allowed addition of a vector in $(N_1)_s$. Since $p_0$ is $z$-spin zero, $f_zp_0=0$.

## The exact generator correction

The actual degree-zero operator $B$ satisfies

$$
\boxed{
Bp_j=Yq_j-(s+a+j+2)p_{j-1}
\quad(1\le j\le s).
}
\tag{5}
$$

Here is a derivation fixing the coefficient. The difference $Bp_j-Yq_j$ is killed by $z$, has degree $s$, and has $H_z$-weight $j-1$. It is therefore a scalar $\alpha_jp_{j-1}$. Define

$$
D=BH_z-Yf_z.
$$

It preserves $N_1$, commutes with $x$, and obeys

$$
[D,Y]=-2x(H_z+1),\qquad Dp_j=j\alpha_jp_{j-1}.
\tag{6}
$$

Consequently

$$
D(Y^rp_j)
=j\alpha_jY^rp_{j-1}
-r(2j+r+1)xY^{r-1}p_j.
\tag{7}
$$

The operator preserves the first relation space, and its $H_z$-weight is $-1$. Since (2) has one vector in each weight, $Dr_k$ must be a scalar multiple of $r_{k-1}$. Comparing the coefficient of $p_l$ gives, wherever that coefficient is present,

$$
\lambda_k=(s-l)\alpha_{l+1}
-(A-k+l+1)(k+l+1).
\tag{8}
$$

The second term separates into $(l+1)(A+l+1)+Ak-k^2$. Comparing adjacent values of $l$ (take $k=l+2$, so both coefficients are present) shows that

$$
(s-l)\alpha_{l+1}-(l+1)(A+l+1)
$$

is independent of $l$. The endpoint relation $r_{A+s}=Y^Ap_s$ gives

$$
\alpha_s=-(2s+A+1),
$$

by comparing its two resulting coefficients with $r_{A+s-1}$. Solving (8) now yields $\alpha_j=-(s+a+j+2)$, proving (5). When $s=0$, there are no such coefficients and no assertion in (5) is needed.

This also gives the complete scalar action on the first binary relation orbit:

$$
Dr_k=(k+s+1)(k-s-a-2)r_{k-1}.
\tag{9}
$$

The convention is $r_{-1}=0$. Equation (9) is not needed to infer a rank; it records the normalization of (5).

## An explicit lowering formula in the free generator module

Let

$$
\mathcal G=
T\otimes\langle p_0,\ldots,p_s\rangle
\oplus T\otimes\langle q_1,\ldots,q_s\rangle
\oplus Tq_*,
$$

with generator degrees as in (4). Define the following linear polynomial operation on the free module $T\otimes\langle p_0,\ldots,p_s\rangle$:

$$
\boxed{
\mathfrak L(gp_0)=g_Yq_*-xg_{YY}p_0,
}
\tag{10}
$$

$$
\boxed{
\mathfrak L(gp_j)
=(jg+Yg_Y)q_j
-(s+a+j+2)g_Yp_{j-1}
-xg_{YY}p_j
\quad(1\le j\le s).
}
\tag{11}
$$

The derivatives in (10)--(11) are ordinary polynomial derivatives in the actual variable $Y$. This operation is not asserted $T$-linear. It is the exact free expression for the action of $f_z$:

$$
f_z(gp_j)=g f_zp_j+g_YBp_j-xg_{YY}p_j,
$$

which follows from (3), including the second commutator $[B,Y]=-2x$. Substitution of (4)--(5) proves (10)--(11). In particular no lower-layer correction remains unspecified.

## The complete first relation map

For $1\le k\le A+s$, put

$$
\boxed{\mathcal R_k=\frac1k\mathfrak L(r_k)\in\mathcal G.}
\tag{12}
$$

Every vector in (12) has actual degree $s+a=s+2c$ and vanishes in $N_2$, since $r_k$ vanishes in the actual body and $\mathfrak L$ expresses its actual $f_z$ action. Formula (12), with the explicit coefficients (2) and polynomial rules (10)--(11), is the desired first relation map. More formally it is the $T$-linear extension

$$
\boxed{
T(-(s+2c))^{s+2c+1}\longrightarrow\mathcal G,
\qquad e_k\longmapsto\mathcal R_k.
}
\tag{13}
$$

For a coefficient-only version, a term of $r_k$ with $j\ge1$ and $r=k-j$ contributes to $k\mathcal R_k$ the vector

$$
\binom{s}{j}\binom{A}{r}x^{A-r}
\left[
kY^rq_j
-(s+a+j+2)rY^{r-1}p_{j-1}
-xr(r-1)Y^{r-2}p_j
\right].
\tag{14}
$$

The $j=0$ term, when $1\le k\le A$, is

$$
\binom{A}{k}x^{A-k}
\left[kY^{k-1}q_*-xk(k-1)Y^{k-2}p_0\right].
\tag{15}
$$

A derivative with exponent zero contributes zero, so no negative polynomial power is used.

To see completeness, apply the formal map $Z:\mathcal G\to T\otimes\langle p_0,\ldots,p_s\rangle$ given by

$$
Zp_j=0,\qquad Zq_j=p_j,\qquad Zq_*=Yp_0.
$$

Equations (10)--(11) give $Z\mathfrak L(r_k)=kr_k$. Hence

$$
\boxed{Z\mathcal R_k=r_k\quad(1\le k\le A+s).}
\tag{16}
$$

The $r_k$ are independent in the free module, so the first relations (12) are independent. Their number is $A+s=s+2c+1$, exactly the complete first-relation dimension supplied by the square-null free-window theorem. They therefore exhaust the whole degree-$s+2c$ relation space, including its actual lower-layer correction. The missing $r_0=x^{a+1}p_0$ is not silently included: its lowering is zero, and it belongs to the next actual degree of the old null-annihilator relation.

## Lift dependence and the remaining mixed calculation

The generators in (4) make the relation coefficients canonical for the chosen Cartan weight basis. If another allowed lift $q_*'=q_*+v$ with $v\in P$ is used, substitute $q_*=q_*'-v$ in (10), (12), or (14)--(15). This is an invertible triangular generator change; it preserves the actual relation subspace and explicitly changes its lower-layer terms. The lifts $q_j$ for $j\ge1$ have no such freedom.

Thus the first boundary of the $z^2$-annihilator now has a polynomial relation map, with all generator and lift correlations retained. It may be substituted into the length-one mixed quotient modulo the detected length-zero image. Nonvanishing of the bare $q_j$ or $q_*$ coefficient is not a rank certificate there: the correction terms in $P$ and the full old mixed image remain part of that calculation.
