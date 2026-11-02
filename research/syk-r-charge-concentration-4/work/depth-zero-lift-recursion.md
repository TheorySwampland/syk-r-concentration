# An exact triangular recurrence for the actual depth-zero lift

Date: 2026-11-01. Status: the complete lift recurrence and the retained cokernel construction below have uniform algebraic derivations. They give the actual critical lift at every matched crossed root, with every representation boundary retained. They do not yet prove that the resulting actual self-normal is nonzero.

The [entry](../ENTRY.md) was reread in full. The [formal highest family](depth-zero-formal-highest.md), [universal crossing](depth-zero-formal-crossing.md), and [actual parity theorem](depth-zero-lift-parity.md) are established inputs. All recurrences keep $c,h,T$ symbolic; there is no finite physical-parameter table.

## Convention and the corrected grid matrix

Use the complete basis $\Phi_{ij}^{d,q}$ from the formal-family note, with $d+q=2c$ and

$$
n=2h,\qquad m=n+c-T,\qquad \ell=i+j.
$$

At the matched point, the exact $A$ first factor is

$$
\boxed{
\begin{aligned}
\Omega_A\Phi_{ij}^{d,q}
={}&(d-i)(h-j)\Phi_{i,j}^{d-1,q+1}\\
&-i(h+d-i+1)\Phi_{i-1,j+1}^{d-1,q+1}\\
&-(m-i-j)(d-i)\Phi_{i,j+1}^{d-1,q+1}.
\end{aligned}}
\tag{1}
$$

The $+1$ in the second coefficient is essential. It comes from differentiating the highest-covariance identity before eliminating the auxiliary derivative; the formal-family note records the corresponding commutator.

For a source coefficient array $z$, write $z_i^\ell=z_{i,\ell-i}$. If $\Omega_Az=b$, define

$$
a_i^\ell(d)=(d-i)(h-\ell+i),
\qquad
\beta_i(d)=-i(h+d-i+1),
$$

$$
r_i^\ell=b_{i,\ell-i}
+(m-\ell+1)(d-i)z_{i,\ell-i-1}.
\tag{2}
$$

A coefficient outside its source rectangle is zero. The entire equation at grade $\ell$ is the bidiagonal recurrence

$$
\boxed{
a_i^\ell(d)z_i^\ell+\beta_{i+1}(d)z_{i+1}^\ell=r_i^\ell.}
\tag{3}
$$

The forcing term only uses the preceding grade. Every divisor used below is a nonzero factor depending on $h,c,i,j$; none depends on $T$.

## The complete next-kernel vector

Let $y$ denote the actual middle embedding $Y_Aw_T$, where

$$
w_T=[AB]^{n-T}a_0^Tb_0^T.
$$

The middle body has $(d,q)=(c,c)$. The next-kernel equation and the complete normalization are

$$
\Omega_Ay=0,\qquad
y_{ij}=0\quad(i+j<c),
$$

$$
\boxed{y_{0,c}=(-1)^c(h+1)_c.}
\tag{4}
$$

The normalization is the literal embedding coefficient: at $A=(1,0)$ and $E=(1,0)$, the product $Y_A$ is $(-u_1)^c(h+1)_c$ on the leading auxiliary monomial.

At grade $\ell=c$, equation (3) gives

$$
\boxed{
y_{i,c-i}
=\binom ci\,
\frac{(h-c)_i}{(h+c)_{\underline i}}\,
y_{0,c},
\qquad0\le i\le c.}
\tag{5}
$$

Here $(x)_i$ and $x_{\underline i}$ are rising and falling factorials. In particular every denominator is positive in the physical range $h\ge2c-1$.

For each subsequent grade $c+1\le\ell\le2c$, put $L=\ell-c$. The source indices are $L,\ldots,c$ and the target indices are $L-1,\ldots,c-1$. In (2), take $b=0$ and $d=c$. Then set

$$
y_L^\ell=\frac{r_{L-1}^\ell}{\beta_L(c)},
$$

$$
\boxed{
y_{i+1}^\ell
=\frac{r_i^\ell-a_i^\ell(c)y_i^\ell}{\beta_{i+1}(c)},
\qquad L\le i\le c-1.}
\tag{6}
$$

Equations (4)–(6) construct every middle coefficient. Since the formal next kernel is exactly one dimensional and the normalized product embedding is nonzero, this is the full actual embedding, not a selected body-spin component.

## The actual critical inverse

Let $\mathsf R_{d,q}$ be the normalized exchange matrix. On coefficient arrays it is

$$
\boxed{
(\mathsf R_{d,q}z)_{rs}
=(-1)^{r+s}
\sum_{i=r}^{d}\sum_{j=s}^{q}
\binom ir\binom js\,z_{ij}.}
\tag{7}
$$

It squares to the identity and conjugates the $A$ first factor to the $B$ first factor. To solve the actual critical equation

$$
\Omega_BX=Y_Aw_T,
$$

put

$$
b=\mathsf R_{c,c}y,\qquad
\Omega_Az=b,\qquad
X=\mathsf R_{c+1,c-1}z.
\tag{8}
$$

Use $d=c+1$ in (2)–(3).

For $0\le\ell<c$, source and target indices are $0,\ldots,\ell$. Start with $z_{\ell+1}^\ell=0$ and solve backwards:

$$
\boxed{
z_i^\ell
=\frac{r_i^\ell-\beta_{i+1}(c+1)z_{i+1}^\ell}
{a_i^\ell(c+1)},
\qquad i=\ell,\ell-1,\ldots,0.}
\tag{9}
$$

All these first-band denominators are positive.

At $\ell=c$, the source indices are $1,\ldots,c$ and target indices are $0,\ldots,c$. Use

$$
z_1^c=\frac{r_0^c}{\beta_1(c+1)},
$$

$$
z_{i+1}^c
=\frac{r_i^c-a_i^c(c+1)z_i^c}{\beta_{i+1}(c+1)},
\qquad1\le i\le c-1.
\tag{10}
$$

The remaining row is the single compatibility condition

$$
\boxed{
\rho_A(b):=r_c^c-a_c^c(c+1)z_c^c=0.}
\tag{11}
$$

At a crossed root, the exact crossing theorem proves this condition for the right side in (8). It is the full image condition, rather than an equation imposed after deleting a target component.

For $c+1\le\ell\le2c$, put $L=\ell-c+1$. The source indices are $L,\ldots,c+1$ and the target indices are $L-1,\ldots,c$. Solve

$$
z_L^\ell=\frac{r_{L-1}^\ell}{\beta_L(c+1)},
$$

$$
\boxed{
z_{i+1}^\ell
=\frac{r_i^\ell-a_i^\ell(c+1)z_i^\ell}{\beta_{i+1}(c+1)},
\qquad L\le i\le c.}
\tag{12}
$$

Equations (4)–(12) therefore give an explicit rational coefficient array for the unique actual critical lift. At physical roots the resulting formal expression is polynomial: the already-proved actual lift exists, embeds into the formal family, and uniqueness forces it to equal this array. No separate regularity assumption is needed at a representation boundary.

## The retained product cokernel

The residual $\rho_A$ in (11), constructed by the same recursion for an arbitrary middle right side, is a nonzero linear functional with

$$
\ker\rho_A=\operatorname{im}
\bigl(\Omega_A:\mathcal V_T^{c+1,c-1}\to\mathcal V_T^{c,c}\bigr).
$$

It is normalized to take value one on the omitted target basis vector $\Phi_{c,0}^{c,c}$. Define

$$
\boxed{\rho_B=\rho_A\mathsf R_{c,c}.}
\tag{13}
$$

Thus $\rho_B$ is the complete critical $B$ cokernel row.

An explicit right inverse $S_A$ of the next $A$ map is obtained from (3) with $d=c$ and arbitrary target right side. For $\ell<c$, use the backward solve (9). At $\ell=c$, set the free source coordinate $z_{0,c}=0$ and solve forwards using the second band. For $\ell>c$, use the forward solve (6). Every selected denominator is nonzero, so

$$
\Omega_AS_A=I.
$$

At a crossed root, $\rho_By=0$. Therefore

$$
\boxed{L=\rho_BS_A}
\tag{14}
$$

is a nonzero cokernel row of the entire product $K=\Omega_A\Omega_B$. Indeed $S_A\Omega_A$ differs from the identity only by a map into the next-kernel line $\mathbb Cy$, which $\rho_B$ annihilates. Consequently $L\Omega_A=\rho_B$, and $LK=0$. If $L$ vanished, this same identity would force $\rho_B=0$.

Changing the right inverse changes $S_A$ only by a map into $\mathbb Cy$, so (14) is independent of that choice. In particular the retained normal calculation below tests the full product cokernel.

This row also remains nonzero on the actual polynomial target at a physical root. Indeed $\rho_B$ is a nonzero scalar multiple of the universal row $Q_B$ on the formal middle space. The universal right inverse of $Q_B$ preserves polynomial auxiliary coefficients at the matched point, so $\rho_B$ is nonzero on the physical middle space. The identity $L\Omega_A=\rho_B$ then shows that $L$ is nonzero on the physical target, even if the chosen formal right inverse $S_A$ does not itself preserve the polynomial subspace. Thus the equivalence with the actual self-normal below has no vanishing boundary normalization.

## An exact normal evaluation interface

Let $\mathcal A_A$ and $\mathcal A_B$ be the total-spin-$T$ projections of the literal axial first-factor variation

$$
\delta\Omega_a=2J_{a,z}S_z
=J_{a,z}(u_0\partial_{e_0}-u_1\partial_{e_1}).
$$

All these maps act between the corresponding complete highest grids. The actual axial kernel-to-cokernel scalar is exactly

$$
\boxed{
\nu=\rho_B\bigl(\mathcal A_BX+
S_A\mathcal A_Ay\bigr).}
\tag{15}
$$

To prove (15), start from
$L(\mathcal A_A\Omega_B+\Omega_A\mathcal A_B)X$,
use $\Omega_BX=y$, and use $L\Omega_A=\rho_B$.

There is also a direct finite differential formula for $\mathcal A_A$ on the chart $A=(1,0)$. Write

$$
\mathsf e=b_0\partial_{b_1}+e_0\partial_{e_1}+u_0\partial_{u_1},
\qquad
\mathsf f=b_1\partial_{b_0}+e_1\partial_{e_0}+u_1\partial_{u_0},
$$

$$
B_z=u_0\partial_{e_0}-u_1\partial_{e_1},
\qquad X_+=u_0\partial_{e_1}.
$$

Then for the chart restriction $F$ of a total-highest vector,

$$
\boxed{
\mathcal A_AF
=hB_zF
-\frac{\mathsf f(B_z\mathsf eF-2hX_+F)}{2T+2}
-\frac{2\mathsf f^2X_+\mathsf eF}{(2T+2)(2T+3)}.}
\tag{16}
$$

The $B$ version is conjugation by (7). Formula (16) retains the actual spin-two variation rather than differentiating the matched scalar polynomial. To derive it, use

$$
[E_{\rm tot},\delta\Omega_A]
=-E_AB_z-2J_{A,z}X_+,
\qquad
[E_{\rm tot},[E_{\rm tot},\delta\Omega_A]]
=4E_AX_+,
$$

and the exact highest projection on the resulting weight-$T$ vector,

$$
1-\frac{F_{\rm tot}E_{\rm tot}}{2T+2}
+\frac{F_{\rm tot}^2E_{\rm tot}^2}
{2(2T+2)(2T+3)}.
$$

The third raising commutator vanishes. On the chart, $J_{A,z}=h$, $E_AF=-\mathsf eF$, and $F_{\rm tot}$ restricts to $\mathsf f$, giving (16).

The independent [invariant normal formula](depth-zero-formal-normal.md) supplies a shorter equivalent interface. Put

$$
U_A=\mathbf J_A\cdot\mathbf J_{\rm tot},\qquad
U_B=\mathbf J_B\cdot\mathbf J_{\rm tot},
$$

$$
V=\Omega_A+\Omega_B+(c+1)D,
\qquad W=U_A\Omega_B+U_B\Omega_A.
$$

The complete kernel-to-cokernel scalar is

$$
\boxed{\nu=\frac{2L V W X}{(T+1)(2T+3)}.}
\tag{17}
$$

Every operator in (17) acts explicitly on the same grid. Besides (1) and (7), one has

$$
D\Phi_{ij}^{d,q}
=(d-i)\Phi_{i,j}^{d-1,q+1}
+i\Phi_{i-1,j+1}^{d-1,q+1},
$$

and on the chart used in (16),

$$
\boxed{
U_A=h(T+1)-\tfrac12\mathsf f\mathsf e,
\qquad
U_B=(T+1)J_{B,z}+\tfrac12\mathsf f E_B.}
\tag{18}
$$

Here $J_{B,z}=(b_0\partial_{b_0}-b_1\partial_{b_1})/2$ and $E_B=b_0\partial_{b_1}$. For example, on a highest vector $U_A=TJ_{A,z}+E_AF_{\rm tot}/2$; commuting $E_A$ through $F_{\rm tot}$ and then using $E_AF=-\mathsf eF$ proves the first identity in (18). The second is identical without eliminating the $B$ raising operator. All these differential expressions have finite support on the grid.

Thus (15), with (4)–(14) and (16), or equivalently (17)–(18), is a complete finite recurrence for the actual self-normal, with no implicit first-factor inverse or discarded cokernel. Its nonvanishing is equivalent to nonvanishing of the reduced spin-two self-normal, up to the nonzero normalization of the chosen kernel and cokernel lines. A uniform nonvanishing or sign proof for this exact recurrence remains outstanding.
