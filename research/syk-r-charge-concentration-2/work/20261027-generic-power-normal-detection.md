# Generic power detection of the bottom normal class

Date: 2026-10-27. Author: Lacia research team.

Status: the detection statement and coefficient-rank bound below are proved uniformly for $p\ge3$. A generic second power detects the bottom source class that the entire moment plane annihilates. The result does not prove injectivity of one normal map on its full source, nor injectivity of the shared-source pencil.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank computation is used. This note continues the [moment-power normal-kernel theorem](20261027-moment-power-normal-kernel.md) and uses the [explicit power-kernel operator](20261025-two-power-kernel-operator.md).

## Statement

Put $n=3p$, $p\ge3$, and $T=\mathbb C[z_1,\ldots,z_n]/(z_i^2)$. Initially let

$$
L=\sum_i z_i,\qquad A=\sum_i a_i z_i,
$$

with generic nonzero weights. Let $R_A:T_{p-2}\to T_{p-1}$ be the power-kernel operator. For a coefficient $\beta\in T_p$, retain the actual normal map

$$
N_\beta(w)=[\beta R_Aw]\in
Q:=\frac{T_{2p-1}}{L^{p-1}T_p+A^pT_{p-1}}.
\tag{1}
$$

For the bottom source $w_0=A^{p-2}$, the coefficient map satisfies, on a nonempty generic weight open,

$$
\boxed{
\operatorname{rank}\bigl(T_p\longrightarrow Q,
\ \beta\longmapsto N_\beta(w_0)\bigr)
\ge \binom{3p-1}{p-3}+1.
}
\tag{2}
$$

The same lower bound holds for Zariski-generic $w\in T_{p-2}$, with the weights fixed in that open. In particular, a generic linear form $B$ satisfies

$$
\boxed{N_{B^p}(A^{p-2})\ne0.}
\tag{3}
$$

The second form in (3) is necessarily outside $\langle A,A^{[2]}\rangle$, since the moment-plane theorem annihilates this class throughout that plane.

## Actual dual constraint

Rescale $x_i=a_i z_i$ and retain the name $A$ for $\sum_i x_i$. Set

$$
C=\sum_i a_i x_i=A^{[2]},\qquad
f_0=\sum_i\partial_{x_i},\qquad
F=\sum_i a_i\partial_{x_i},\qquad
H_C=[F,A],\qquad c_0=\sum_i a_i.
\tag{4}
$$

Here the derivatives are Boolean lowering operators. The original lowering operator for $L$ is $F$. On real weights, $F$ is the adjoint of multiplication by $C$ for the standard monomial inner product. All displayed identities also hold after complexification with the corresponding bilinear pairing.

Write $P_j=\ker(f_0:T_j\to T_{j-1})$ and

$$
\rho_j=\dim P_j=\binom nj-\binom n{j-1}.
$$

Top pairing identifies the dual of the actual quotient (1) with

$$
\mathcal H=\ker F\cap\ker A^p\subset T_{p+1}.
\tag{5}
$$

Both annihilator conditions are retained. Standard $A$-Lefschetz decomposition gives the unique expression

$$
v=x+Ay,\qquad x\in P_{p+1},\quad y\in P_p,
\qquad(v\in\ker A^p).
$$

Because $f_0F=Ff_0$ and $f_0Ay=py$, the condition $Fv=0$ is equivalent to

$$
Fy=0,\qquad Fx=-H_Cy.
\tag{6}
$$

Define the actual projection image

$$
Y=\{y\in P_p: Fy=0\text{ and there exists }x\in P_{p+1}
\text{ with }Fx=-H_Cy\}.
\tag{7}
$$

Thus $\mathcal H\to Y$, $x+Ay\mapsto y$, is surjective by definition. The compatibility condition involving $x$ is not discarded.

## Dimension bound for the projection image

The exact generic power-kernel dimension gives

$$
\dim\mathcal H=\rho_{p+1}-\rho_{p-1}+1.
\tag{8}
$$

Let $D_p(C):P_p\to P_{p+1}$ be multiplication by $C$ followed by primitive projection. Its adjoint is $F:P_{p+1}\to P_p$. The kernel of $\mathcal H\to Y$ is precisely $\ker(F|_{P_{p+1}})$. Hence

$$
\boxed{\dim Y=\operatorname{rank}D_p(C)-\rho_{p-1}+1.}
\tag{9}
$$

To bound this rank, specialize only the fixed-space map $D_p(C)$ to $C=x_n$. Its cokernel in degree $p+1$ is the corresponding piece of

$$
T/(A,x_n)\cong T_{n-1}/\Bigl(\sum_{i<n}x_i\Bigr).
$$

Since $p\ge3$, ordinary Lefschetz gives

$$
\operatorname{rank}D_p(x_n)
=\binom{n-1}{p}-\binom{n-1}{p-1}
=\binom{n-1}{p-1},
\tag{10}
$$

where the last equality uses $n=3p$. This specialization bounds the rank of a map between fixed primitive spaces; it does not specialize the moving normal quotient or assume that its dimension stays constant. Rank openness, (9), and Pascal's identity yield

$$
\boxed{\dim Y\ge\binom{n-1}{p-3}+1}
\tag{11}
$$

on the intersection with the generic power-kernel open.

## Exact bottom product

In the coordinates (4), the kernel operator is

$$
R_A=C-\frac{AH_C}{p+1}
-\frac{A^2F}{(p+1)(p+2)}.
$$

Its value at $w_0$ is

$$
u_0:=R_AA^{p-2}
=\frac{2p}{(p+1)(p+2)}
A^{p-2}\bigl((2p-1)C-c_0A\bigr).
\tag{12}
$$

For $v=x+Ay\in\mathcal H$, equations (6) give

$$
A^{p-1}v=A^py,
\qquad
A^{p-2}Cv=\frac{A^pH_Cy}{p-1}.
\tag{13}
$$

For the second identity, decompose $Cx$ into its three possible primitive pieces and $Cy$ into its two possible pieces. The identities

$$
f_0^2Cx=-2Fx=2H_Cy,
\qquad f_0Cy=H_Cy,
\qquad f_0^2Cy=-2Fy=0
$$

show that the $A^2P_p$ component of $Cx$ is $A^2H_Cy/[p(p-1)]$, and the $AP_p$ component of $Cy$ is $AH_Cy/p$. The other components vanish after the powers of $A$ in (13). This also covers primitive pieces outside the available degree range, which are zero.

Consequently the bottom product is exactly

$$
\boxed{
u_0v=
\frac{2p}{(p+1)(p+2)(p-1)}
A^p\mathcal Ty,
\qquad
\mathcal T=(2p-1)H_C-(p-1)c_0\operatorname{id}.
}
\tag{14}
$$

On $Y$, the vector $\mathcal Ty$ is still $A$-primitive, since $f_0H_Cy=-2Fy=0$.

## Compatible open and rank

At the uniform coefficient $C=A$, the operator $H_C$ equals $n-2p=p$ on $T_p$, and $c_0=3p$. Therefore

$$
\mathcal T|_{T_p}=p(2-p)\operatorname{id}.
\tag{15}
$$

For $p\ge3$ this is invertible. Thus invertibility of $\mathcal T|_{T_p}$ holds on a nonempty Zariski open, and on a real neighborhood of the uniform positive weights. The rank-floor open from (10), the exact generic power-kernel open, and the distinct nonzero weight condition are dense algebraic opens defined over the reals. Their intersection meets that real neighborhood: a nonzero real polynomial cannot vanish on a Euclidean open. Hence all requirements used in (8), (11), and (14) hold simultaneously, even with positive distinct weights.

Multiplication by $A^p$ is injective on $P_p$. On this common open, (14) therefore factors the product map as the surjection $\mathcal H\to Y$ followed by an injection. It follows that

$$
\operatorname{rank}(\mathcal H\longrightarrow T_{2p},\ v\longmapsto u_0v)
=\dim Y.
\tag{16}
$$

This is the transpose of the coefficient map in (2), under perfect top pairing. Equations (11) and (16) prove (2), including the stronger exact rank description (9).

With the weights fixed, the coefficient-map matrix is linear in $w$. A minor nonzero at $w_0$ remains nonzero on a Zariski open of $T_{p-2}$, proving the asserted generic-source rank floor.

Finally, degree-$p$ powers of linear forms span $T_p$ in characteristic zero. The positive rank in (2) implies that $B\mapsto N_{B^p}(w_0)$ is not identically zero. Its nonvanishing locus is a nonempty Zariski open, proving (3).

## Scope

The theorem gives a coefficient-rank bound at the bottom source and at generic sources, and detection of the bottom source by a generic second power. It does not provide a uniform rank bound over every nonzero source stratum, detect every source with one second power, or establish normal-map or pencil injectivity. No assertion is made here for the specific second form $B=A^{[3]}$. The first-normal obstruction inside $\langle A,A^{[2]}\rangle$ remains intact.
