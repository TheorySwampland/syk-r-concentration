# The truncation conductor and the remaining even intersection

Date: 2026-10-28. Status: the fixed-truncation Tor theorem, scalar-matrix injectivity, unique remainder, actual Cartan transgression, and complete spectator elimination below are proved. The even-sector conductor kernel remains unbounded. Independent mathematical review remains pending.

The unit [entry](../ENTRY.md) was reread in full. This continues the actual [conormal comparison](relative-quadric-conormal-comparison.md), with the collision branch retaining the critical pairing and trace evaluation. The new ordinary Koszul termination theorem was read, but is not imported without a chain identification. The companion [chain-interface note](conormal-koszul-chain-interface.md) records the exact obstruction to the direct proposed identification.

## The actual fixed truncation

Keep $h\ge2$, $q=2h+1$, $r=h+1$, the same relative spin matrix $\Omega_g$, its Pfaffian column P, and

$$
S=\mathbb C[x_1,x_2,x_3],\qquad I=I_g=(P),\qquad
A=S/I,\qquad T=S/\mathfrak m^{2h}.
$$

The proved ideal-square identity is $I^2=\mathfrak m^{2h}$. Put

$$
J=I/\mathfrak m^{2h},\qquad C=J(h+1),\qquad
\mathcal B=\Lambda W=\Lambda Z\oplus z\Lambda Z,
\quad\dim Z=4h+4.
$$

Use physical degrees

$$
d=2h,\qquad n=2h+2,\qquad e=4h+2,\qquad f=6h+4.
\tag{1}
$$

Thus $\operatorname{Tor}_2(C,\mathcal B)_e=\operatorname{Tor}_2(J,\mathcal B)_f$. The scalar inclusion in the conormal ring is the actual short exact sequence

$$
0\longrightarrow J\longrightarrow T\longrightarrow A\longrightarrow0.
\tag{2}
$$

All computations of T below depend only on the fixed body, not on the relative scalar quadric.

## The truncation has only second Tor in the required degree

For a body channel $(a,b)$ write

$$
b=2c+\epsilon,\quad\epsilon\in\{0,1\},\qquad
s=h+1-a-b\ge0.
$$

At even total physical degree f, the even body sector uses $\epsilon=0$, and the spectator sector uses $zM_{a,b}$ with $\epsilon=1$. The complete body resolution has standard S shifts

$$
0,\quad s+1,\quad s+b+2,\quad2s+b+3.
$$

Let $U_i$ denote its actual coefficient representation in homological degree i, including the fixed determinant twists. After removing the bottom body degree and the spectator, the coefficient degrees in $T\otimes$ this resolution are

$$
\begin{array}{c|c}
i&\text{coefficient degree in }T\\\hline
0&3h+2-a-c-\epsilon\\
1&2h+c\\
2&2h-1-c-\epsilon\\
3&h-3+a+c.
\end{array}
\tag{3}
$$

The first two rows are at least $2h$, so their T pieces vanish. The last two rows are below $2h$. Indeed the last differential has degree $s+1$, and its target is row two; both source and target are therefore their unchanged polynomial S pieces. The actual last body map $\alpha_B$ is injective over S. Consequently

$$
\boxed{
\operatorname{Tor}_i^S(T,\mathcal B)_f=0
\quad(i=0,1,3),
}
\tag{4}
$$

and the full second Tor has, channel by channel, the exact description

$$
\boxed{
\mathcal Q_{a,b}:=
\frac{S_{2h-1-c-\epsilon}\otimes U_2}
{\alpha_B(S_{h-3+a+c}\otimes U_3)}
\xrightarrow[\ \mathscr D_B\ \ ]{\sim}
\operatorname{im}\left[
\mathscr D_B:S_{2h-1-c-\epsilon}\otimes U_2
\to S_{2h+c}\otimes U_1\right].}
\tag{5}
$$

Here $\mathscr D_B$ is the actual middle body differential. Negative-degree pieces are zero. The isomorphism uses the exact polynomial identity $\ker\mathscr D_B=\operatorname{im}\alpha_B$; it does not use the image of a map after tensoring. Sum (5) with every fixed $\operatorname{Sp}(E)$ factor and the indicated spectator to obtain $\operatorname{Tor}_2(T,\mathcal B)_f$.

## The scalar matrix is an injective connecting class

The conormal comparison supplies the actual truncation resolution

$$
0\to S(-2h-2)\otimes\Lambda^2U
\xrightarrow{X\mapsto[X\Omega]}
S(-2h-1)\otimes(\operatorname{End}U/\mathbb CI)
\xrightarrow{[Z]\mapsto\Omega Z-Z^{\mathsf T}\Omega}
S(-2h)\otimes\operatorname{Sym}^2U
\xrightarrow{S_0\mapsto P^{\mathsf T}S_0P}S\to T\to0.
\tag{6}
$$

Its basis of products is the actual isomorphism $\operatorname{Sym}^2\operatorname{span}(P)\cong S_{2h}$.

Let

$$
\mathcal P_n=\{\chi\in\mathcal B_n:P\chi=0\},\qquad
\mathcal C=\operatorname{Tor}_2(C,\mathcal B)_e.
$$

The scalar Pfaffian resolution identifies
$\mathcal P_n=\operatorname{Tor}_3(A,\mathcal B)_f$.
The connecting morphism of (2) is exactly

$$
\iota:\mathcal P_n\longrightarrow\mathcal C,\qquad
\chi\longmapsto[\chi I_U].
\tag{7}
$$

One direct chain verification uses the conormal resolution from the preceding note, shifted back to J. Its map to (6) has components $v\mapsto P^{\mathsf T}v$, $(u,S_0)\mapsto S_0$, $Z\mapsto-[Z]$, and $X\mapsto-X$. The scalar third-resolution generator lifts in its mapping cone to $\chi I_U$, proving (7) with all maps retained.

Equation (4) and the long exact sequence of (2) now give

$$
\boxed{\iota\text{ is injective for every relative }g.}
\tag{8}
$$

In particular the actual scalar-inverse equation

$$
X\Omega=\lambda I_U,
\quad X\in\Lambda^2U\otimes\mathcal B_d,
\quad\lambda\in\mathcal B_n,
\tag{9}
$$

forces $X=0$ and $\lambda=0$. Indeed (9) is precisely a third cycle of (6) in degree f, so (4) gives $X=0$. This conclusion is about the actual complete body and does not require a positive middle pairing.

## A unique scalar remainder

Keep the next scalar Tor in row convention,

$$
\mathcal V=
\frac{\{Y\in\operatorname{End}U\otimes\mathcal B_n:Y\Omega=0\}}
{\{vP^{\mathsf T}:v\in U\otimes\mathcal B_2\}}.
$$

There is a well-defined actual map to the fixed truncation Tor,

$$
\boxed{
\nu_g:\mathcal V\longrightarrow\operatorname{Tor}_2(T,\mathcal B)_f,
\qquad [Y]\longmapsto[Y^{\mathsf T}\bmod\mathbb CI_U].}
\tag{10}
$$

The cycle equation follows from $Y\Omega=0$. A canonical change transposes to
$Pv^{\mathsf T}=\alpha_v\Omega+(P^{\mathsf T}v)I_U$,
so it changes (10) by a boundary of (6). The chain map above also shows that $\nu_g=-2\rho\theta$, where $\rho:\mathcal C\to\operatorname{Tor}_2(T,\mathcal B)_f$ is induced by $J\to T$ and $\theta[Y]=[(Y^{\mathsf T}-\operatorname{tr}Y,I_U)/2]$.

Put $\mathcal J_g=\ker\nu_g$. For every representative of a class in $\mathcal J_g$, exactness of (6) gives

$$
\boxed{Y^{\mathsf T}=X\Omega+\lambda I_U.}
\tag{11}
$$

Both $X\in\Lambda^2U\otimes\mathcal B_d$ and $\lambda\in\mathcal B_n$ are unique by (9). Under a canonical change $Y\mapsto Y+vP^{\mathsf T}$ they change by

$$
X\mapsto X+\alpha_v,\qquad
\lambda\mapsto\lambda+P^{\mathsf T}v.
\tag{12}
$$

Thus the scalar remainder defines an actual linear map

$$
\boxed{
\lambda_g:\mathcal J_g\longrightarrow
\mathcal A_n=(A\otimes_S\mathcal B)_n,
\qquad[Y]\longmapsto[\lambda].}
\tag{13}
$$

The complete residual intersection from the conormal comparison is exactly

$$
\boxed{\mathcal T_{\rm alt}\cong\ker\lambda_g\subseteq\ker\nu_g}
\tag{14}
$$

on the common open where it is identified with the noncanonical-next kernel.

To verify (14) without deleting the inhomogeneous correction, transpose (11), use $Y\Omega=0$, and put

$$
\chi=\frac{\lambda-\operatorname{tr}Y}{2}
=c_\Omega X-h\lambda.
\tag{15}
$$

Then $\Lambda^2\Omega\,X=\lambda\Omega$. Applying the literal identity
$DP(\Lambda^2\Omega X)=P c_\Omega X$
gives $P\chi=0$. The actual corrected-factor lift is

$$
\mathcal K(hX)=-\Omega\chi,
\qquad
\delta[(hX,\chi)]=\chi-c_\Omega X=-h\lambda.
\tag{16}
$$

Equations (12) give exactly the incoming gradient boundary. They also leave the literal $\chi$ in (15) unchanged. Hence (13) retains the full lift equation, and (16) proves (14). If $\lambda=P^{\mathsf T}\beta$, the actual ordinary-compound repair is $X-\alpha_\beta$, since its compound image is zero. No cohomology class is inferred from an unlifted scalar divisibility condition.

## The polynomial Cartan-jet test for eligibility

The target model (5) has a concrete transgression, so (10) need not be treated as an abstract derived map. Fix one channel $(a,b)$ and retain $b=2c+\epsilon$. Its bottom representation is $U_0$, its first-relation representation is $U_1$, and its first map is $R_B$ of degree $s+1$.

Lift a next-kernel matrix Y from the body quotient to

$$
\widetilde Y\in
\operatorname{End}U\otimes S_j\otimes U_0,
\qquad j=h+1-a-c-\epsilon.
$$

The equation $Y\Omega=0$ ensures that the symmetric matrix
$\Omega\widetilde Y^{\mathsf T}-\widetilde Y\Omega$
is a body relation. There is a unique actual first Cartan lift

$$
L_Y\in\operatorname{Sym}^2U\otimes S_c\otimes U_1,
\qquad
\boxed{R_B L_Y=\Omega\widetilde Y^{\mathsf T}-\widetilde Y\Omega.}
\tag{17}
$$

Uniqueness follows from the next body syzygy: its additional degree is $b+1=2c+\epsilon+1>c$. Thus no second body-resolution term can enter this lifting degree.

Define the auxiliary-scalar polynomial

$$
\boxed{\mathscr J_{g;a,b}(Y)=P^{\mathsf T}L_YP
\in S_{2h+c}\otimes U_1.}
\tag{18}
$$

It is independent of the polynomial lift. Indeed a change of $\widetilde Y$ is $R_BH$ with H of coefficient degree $c-1$; by uniqueness, it changes $L_Y$ by $\Omega H^{\mathsf T}-H\Omega$, which (18) kills. Canonical scalar-Tor boundaries also give zero change, by $\Omega P=P^{\mathsf T}\Omega=0$.

Moreover $R_B\mathscr J(Y)=0$, so polynomial exactness gives a lift

$$
\mathscr D_B F_Y=\mathscr J(Y),
\qquad F_Y\in S_{2h-1-c-\epsilon}\otimes U_2,
\tag{19}
$$

unique modulo the last Cartan image in (5). With total differential $d_T+(-1)^i d_B$ on bidegree $(i,j)$, the channel image of $\nu_g[Y]$ is exactly $-[F_Y]$.

Here is the chain identification. Resolve T by (6) and the body by its actual Cartan resolution. Starting from the lift $z_{20}$ of $Y^{\mathsf T}$, equation (17) supplies $z_{11}$ with $d_Bz_{11}=d_Tz_{20}$. Applying $d_T$ again gives exactly (18), and equation (19) supplies $z_{02}=F_Y$ with $d_Bz_{02}=d_Tz_{11}$. Then $z_{20}+z_{11}-z_{02}$ is a cycle for the displayed total differential. Projection to the two resolved tensor models yields the original class and $-[F_Y]$, respectively. Since both resolutions are free and every lift uses an actual differential, this is the canonical Tor comparison with all boundaries retained.

Consequently eligibility has the exact scalar-jet criterion

$$
\boxed{
[Y]\in\ker\nu_g
\quad\Longleftrightarrow\quad
\mathscr J_{g;a,b}(Y)=0
\text{ in every actual body channel}.}
\tag{20}
$$

There is also a literal divisibility formulation. Because all polynomial relations among the products $P_iP_j$ are generated by the middle map in (6), condition (20) is equivalent to

$$
L_Y=\Omega Z_Y-Z_Y^{\mathsf T}\Omega,
\qquad
Z_Y\in S_{c-1}\otimes(\operatorname{End}U/\mathbb CI_U)\otimes U_1.
\tag{21}
$$

For $c=0$, the right side is absent, and (20) says $L_Y=0$; this uses the actual product isomorphism, not independent Pfaffian coordinates. For higher c, (21) retains the precise relation correction. It does not yet prove that an eligible Y has nonzero scalar remainder in (13).

## Complete spectator elimination

The next scalar Tor in the spectator sector is

$$
\mathcal V_z
=z\,\operatorname{Tor}_2^S(A_g,\Lambda Z)_{4r-1}\otimes U.
\tag{22}
$$

The saved matched body theorem gives zero second Tor below $4r$. In each fixed degree, the relative family has constant graded module dimensions and algebraic differentials. Vanishing is therefore open, and (22) is zero on a nonempty relative open. This uses the exact shifted degree, not a same-degree spectator pairing.

The conormal exact sequence

$$
0\to\mathcal H_{2,z}\to\mathcal V_z
\xrightarrow{\theta}\mathcal C_z
\xrightarrow{\zeta}\mathcal H_{1,z}\to0
$$

then gives $\mathcal H_{2,z}=0$ and $\zeta:\mathcal C_z\xrightarrow{\sim}\mathcal H_{1,z}$. Since (8) gives injective $\iota_z$ and the actual maps satisfy $\kappa_z=h\zeta\iota_z$, one obtains

$$
\boxed{\ker\kappa_z=0,\qquad\mathcal T_{{\rm alt},z}=0.}
\tag{23}
$$

Thus both the pure-factor and inhomogeneous noncanonical spectator contributions vanish. The independent [spectator trace note](spin-compound-spectator-trace.md) records the same degree and open-set consequence. No augmented norm or unproved descent is needed for (23).

## Effect of the larger generic inverse-system family

The truncation theorem (4), the scalar-matrix injection, and the chain comparison are independent of a matched scalar quadratic. They apply to any actual compressed Pfaffian net satisfying $I^2=\mathfrak m^{2h}$ and the stated pure-factor/first-factor opens. The product condition is a nonzero determinant condition with a spin witness; the other required opens likewise have their established spin witnesses. They can be intersected inside the same irreducible framed-net family.

The new [generic-net primitive-jet theorem](spin-net-primitive-jet.md) proves, for $h\ge3$, that the first scalar/body Tor at degree n vanishes on a nonempty open of this larger family. In the even Z sector, scalar/body Frobenius duality pairs that group with $\operatorname{Tor}_2(A,\Lambda Z)_f$, so the latter also vanishes. The exact sequence from (2) therefore sharpens to

$$
\boxed{
0\longrightarrow\mathcal P_n
\xrightarrow{\iota}\mathcal C_Z
\longrightarrow\operatorname{Tor}_2(T,\Lambda Z)_f
\longrightarrow0.}
\tag{24}
$$

It also gives $\operatorname{Tor}_1(C,\Lambda Z)_e=0$, using (4). This removes the outgoing derived correction in the even conormal comparison. It does not prove that the actual map $\nu_g$ has maximal rank, or that the unique remainder (13) is injective on its kernel. The body Cartan maps and the actual Pfaffian products in (17)--(21) remain necessary.

## Remaining even condition

The remaining noncanonical problem is now the even-body kernel in (14): first impose the literal Cartan-jet conditions (20), then test its unique scalar remainder modulo the actual Pfaffian ideal. The collision branch's pairing formulas evaluate that same remainder; no ambient nondegeneracy statement is inferred here.

The ordinary Bessel termination theorem does not apply merely because the words jet or conductor occur in this description. The companion [chain-interface note](conormal-koszul-chain-interface.md) exhibits the missing product relations and the failure of the frozen Bessel operator to preserve them. A different chain identification remains possible, but has not been supplied.

No even-sector upper bound, full second-compound theorem, RC conclusion, finite rank calculation, RESULT edit, or commit is asserted.
