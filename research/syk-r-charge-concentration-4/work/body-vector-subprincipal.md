# The universal body vector recoupling and its helicity correction

Date: 2026-11-15. Status: the exact vector recoupling coefficients and the bounded-remainder compound expansion below have uniform analytic derivations. They retain arbitrary fixed body multiplicities and do not assume that the body is a scalar polynomial representation. The extra helicity term vanishes in the scalar case but must be retained at positive label.

The [entry](../ENTRY.md) was read in full. The [scalar operator calculation](scalar-subprincipal-operator.md) motivates the expansion, but the derivation here uses the complete rank-one Wigner recoupling, including the body-spin-preserving transition absent from scalar orbital multiplication. No finite physical parameter enumeration or numerical rank calculation is used.

## Complete graded multiplicity coordinate

Let $B=\bigoplus_r B_r$ be a fixed finite graded $\operatorname{SO}_3$ module. Let $x_i:B_r\to B_{r+1}$ be commuting vector operators, so

$$
[L_i,x_j]=i\epsilon_{ijk}x_k,
\qquad [x_i,x_j]=0,
\tag{1}
$$

where $L_i$ is the full body angular momentum, including generator spin. No presentation of $B$ by free polynomial tensors is assumed. In particular (1) can hold directly on an actual quotient.

Decompose every retained grade as

$$
B_r=\bigoplus_{L\ge0}R_L\otimes E_{r,L}.
\tag{2}
$$

Every multiplicity space $E_{r,L}$ is retained. Fix auxiliary spins $h,h$ and a total spin $T$. Couple the auxiliary pair first to $J$, then couple $R_J$ to the body spin $L$ to obtain $R_T$. In the stable range the complete multiplicity space is identified with $B_r$ by

$$
J=T+k,\qquad -L\le k\le L.
\tag{3}
$$

A sufficient stable condition is $T>b$ and $2h-T>b$, where $b$ bounds all body spins in the three grades used. Choose the normalized Clebsch intertwiners with the phase $(-1)^{J+L}$, and identify the resulting vector with $|L,k\rangle\otimes E_{r,L}$. The common factor $(-1)^T$ may equivalently be removed. The auxiliary reduced matrix elements of $\mathbf D=\mathbf J_A-\mathbf J_B$ from $J$ to $J+1$ are chosen positive by fixing the auxiliary-pair basis phases.

This identification is defined on the actual graded body. It neither drops a generator-spin component nor changes a quotient relation. The antisymmetric auxiliary source retains precisely $J$ odd, or

$$
(-1)^{L_z}=(-1)^{1-T}.
\tag{4}
$$

For the intermediate vector map involving $\mathbf D$, the opposite auxiliary exchange parity must also be retained. The final compound returns to (4).

Write $X=x_1$, $Y=x_2$, $Z=x_3$, and define the invariant degree-one operator

$$
\boxed{C=\mathbf L\cdot x=\sum_iL_ix_i=\sum_ix_iL_i.}
\tag{5}
$$

It includes generator spin. Equations (1) imply $[L_i,C]=0$ and $[C,x_i]=0$. On scalar orbital polynomials $C=0$, but that identity is not imposed here.

## Exact contraction with the auxiliary sum

Let $\mathbf S=\mathbf J_A+\mathbf J_B$, and denote the stable matrix of $\mathbf S\cdot x:B_r\to B_{r+1}$ by $\mathcal S_r$. It preserves $J$, hence $k$.

For a body transition $L\to L+1$, its coefficient is the corresponding coefficient of $Z$ multiplied by

$$
\boxed{-\frac12\sqrt{(J+T+1)^2-(L+1)^2}.}
\tag{6}
$$

For $L\to L-1$, replace $(L+1)^2$ by $L^2$. These identities hold for every matrix element between multiplicity spaces: the reduced body vector matrix is a common factor on both sides.

The spin-preserving transition must be added. On the $L\to L$ component, the vector operator has the form $x_i=L_i\otimes A_L$, where $A_L:E_{r,L}\to E_{r+1,L}$. Therefore

$$
\mathcal S_r\big|_{L\to L}
=\frac{T(T+1)-J(J+1)-L(L+1)}2\,A_L.
\tag{7}
$$

This formula is also valid at $L=0$, where the vector component vanishes.

Put

$$
H=h(h+1),\quad t=T(T+1),\quad
\tau=T+\tfrac12,\quad
R^2=4H+1-\tau^2.
\tag{8}
$$

Equations (6) and (7) give, on all body transitions together,

$$
\boxed{\mathcal S_r=-\tau Z-\frac12L_zZ-\frac12C+O_B(\tau^{-1}).}
\tag{9}
$$

The displayed expression is exact on the spin-preserving component. Indeed $J=T+k$ makes (7) equal to $[-\tau k-k^2/2-L(L+1)/2]A_L$. This is the origin of the term $-C/2$; a derivation using only scalar orbital matrix elements cannot detect it.

## Exact contraction with the auxiliary difference

Let $\mathcal D_r$ be the stable matrix of $\mathbf D\cdot x$. The nonzero auxiliary transitions have $J'=J\pm1$, hence $k'=k\pm1$. Put

$$
F_J=4H+1-(J+1)^2.
$$

For $J'=J+1$, the coefficient of $\mathcal D_r$ is the corresponding coefficient of $X$ multiplied by the positive factor in the following table:

| Body transition | Squared factor multiplying the $X$ coefficient |
| --- | --- |
| $L\to L+1$ | $\displaystyle F_J\frac{(J+T+L+3)(J+T+L+2)}{(2J+3)(2J+1)}$ |
| $L\to L$ | $\displaystyle F_J\frac{(J+T+L+2)(J+T-L+1)}{(2J+3)(2J+1)}$ |
| $L\to L-1$ | $\displaystyle F_J\frac{(J+T-L+2)(J+T-L+1)}{(2J+3)(2J+1)}$ |

The statement multiplies the full reduced body vector matrix, so it also applies when a coordinate coefficient or a reduced matrix vanishes. It does not divide an actual body map by a nonzero scalar assumption. The $J'=J-1$ factors follow by reversing the auxiliary and body labels. Equivalently, apply the same identity to the adjoint vector between the reverse grades and then take adjoints; this does not assume that multiplication within $B$ is self-adjoint.

Here is the new middle row explicitly. The scalar product of rank-one tensors has the usual reduced coefficient

$$
(-1)^{J+L'+T}
\left\{\begin{matrix}L'&J'&T\\J&L&1\end{matrix}\right\}
\langle J'\Vert\mathbf D\Vert J\rangle
\langle L'\Vert x\Vert L\rangle.
\tag{10}
$$

For $L'=L$, $J'=J+1$, the Racah sum has the single index $J+L+T+1$. Its square is

$$
\left\{\begin{matrix}L&J+1&T\\J&L&1\end{matrix}\right\}^2
=\frac{2(J+L+T+2)(J+L-T+1)(J+T-L+1)(L+T-J)}
{(2J+3)(2J+2)(2J+1)(2L+2)(2L+1)(2L)}.
\tag{11}
$$

Using $|\langle J+1\Vert\mathbf D\Vert J\rangle|^2=F_J(J+1)$, and first taking $x_i=L_i$, gives

$$
|\langle J+1,L;T|\mathbf D\cdot\mathbf L|J,L;T\rangle|^2
=\frac{F_J(J+L+T+2)(J+L-T+1)(J+T-L+1)(L+T-J)}
{4(2J+3)(2J+1)}.
\tag{12}
$$

The squared coefficient of $L_x$ from $k$ to $k+1$ is $(L-k)(L+k+1)/4$, proving the table's middle row. Multiplicity matrices then factor through unchanged. The other two rows are obtained from the one-term indices $J+L+T+2$ and $J+L+T$, respectively, and agree with the scalar coefficient ratios.

The signs in the table are fixed by (10), the one-term Racah signs, and the phase in (3). With ordinary Cartesian $X=(x_{-1}-x_{+1})/\sqrt2$, the $L+1$, $L$, and $L-1$ transitions all have the same positive ratio to $X$. In contrast, (6) has negative ratio to $Z$. Thus the relative spin-preserving signs are determined, not guessed from squared coefficients.

For fixed body and $\eta\le t/H\le4-\eta$, the three square-root factors have expansions

$$
\begin{aligned}
L'=L+1:\quad& R+\frac R{4\tau}(2L-2k+1)-\frac\tau{2R}(2k+1)+O_{B,\eta}(\tau^{-1}),\\
L'=L:\quad& R-\frac R{4\tau}(2k+1)-\frac\tau{2R}(2k+1)+O_{B,\eta}(\tau^{-1}),\\
L'=L-1:\quad& R-\frac R{4\tau}(2L+2k+1)-\frac\tau{2R}(2k+1)+O_{B,\eta}(\tau^{-1}).
\end{aligned}
\tag{13}
$$

Consequently, writing $\mathcal L^2$ for the full body Casimir,

$$
\mathcal D_r=RX+
\frac R{4\tau}\bigl([L_z,[\mathcal L^2,X]]-\{L_z,X\}\bigr)
-\frac\tau{2R}\{L_z,X\}+O_{B,\eta}(\tau^{-1}).
\tag{14}
$$

The double commutator gives precisely the difference of body Casimirs in (13); it includes the zero difference when $L'=L$. The angular identity

$$
[L_z,[\mathcal L^2,X]]-\{L_z,X\}=-\{Z,L_x\}
\tag{15}
$$

uses only (1), not the scalar identity $C=0$. Hence the complete vector formula is

$$
\boxed{\mathcal D_r=RX-\frac R{4\tau}\{Z,L_x\}
-\frac\tau{2R}\{X,L_z\}+O_{B,\eta}(\tau^{-1}).}
\tag{16}
$$

All operators in (9), (14), and (16) are maps between the indicated actual grades. Anticommutators use the angular momentum on the appropriate side of that graded map.

## Composition on the actual quotient

The literal compound multiplier is

$$
K=4\sum_{i,j}J_{A,i}J_{B,j}x_ix_j.
$$

Commutativity of the $x_i$ gives the exact graded factorization

$$
\boxed{K_r=\mathcal S_{r+1}\mathcal S_r-\mathcal D_{r+1}\mathcal D_r.}
\tag{17}
$$

The intermediate grade is the whole $B_{r+1}$. In the second product its opposite auxiliary exchange sector is included. Thus no compression onto an assumed scalar intermediate image enters (17).

Combining (9) and (16) gives

$$
\boxed{K_r=Hq_{t/H}+K_1(h,T)+O_{B,\eta}(1),
\qquad q_u=uZ^2-(4-u)X^2,}
\tag{18}
$$

with the full general-body first correction

$$
\boxed{
K_1(h,T)=
\frac\tau2\{Z^2+2X^2,L_z\}
+\frac{R^2}{2\tau}\{XZ,L_x\}
+\frac\tau2\{Z,C\}.}
\tag{19}
$$

The last term is new. Since $[C,Z]=0$, it also equals $\tau ZC$. Formula (19) reduces to the scalar formula exactly when $C=0$.

For the remainder, the body spins and all reduced multiplication matrices in the three grades are fixed. In a compact interior Casimir interval, $R$ and $\tau$ are comparable to $\sqrt H$, and the rational factors in the table have uniformly bounded Taylor remainders. The vector errors in (9) and (16) are $O(\tau^{-1})$ in any fixed invariant graded norm. Multiplying by a leading vector factor of norm $O(\tau)$ and retaining the bounded squares of the first corrections gives the uniform $O(1)$ error in (18). This estimate does not require a positive Frobenius metric on the quotient.

## Selection in the actual symplectic body

For $B=M_{s,2c}$, use the actual long-root restriction in [the complete body quadratic spectrum](body-classical-balanced-spectrum.md). Take $a=X+iZ$, $b=X-iZ$. Then $X,Z$ are linear combinations of long-root raising operators, $L_y$ belongs to the long-root subalgebra, and $Y,L_x,L_z$ belong to its four-dimensional $\operatorname{Sym}^1\mathbb C^2\otimes\operatorname{Sym}^1\mathbb C^2$ complement.

Every term of the new operator

$$
C=XL_x+YL_y+ZL_z
$$

therefore contains exactly one complement factor. The same is true of every term in (19). The full order-$\sqrt H$ correction has one-complement selection on the actual body restriction, including its generator spin and all unbalanced chains. In particular its balanced-to-balanced part changes the balanced chain length by one and has zero diagonal chain block.

The complete repeated classical root projection thus kills the first correction after the branchwise source-to-target normalization used in the body spectrum note. This is the required actual operator input for that note's Schur criterion. Endpoint exclusion and the passage from a matched spin gap to a full first-normal theorem remain separate inputs. No conclusion about all growing labels or the full RC proposition is asserted here.
