# The next-Tor intersection as an actual corrected-factor kernel

Date: 2026-10-28. Status: the quotient resolution, connecting map, and exact identification with the noncanonical-next intersection below are proved. Their ranks and a uniform bound remain open. Independent review pending.

The unit entry was reread in full. All maps use the same relative spin matrix $\Omega=\Omega_g(B)$ and its Pfaffian vector P. The completed canonical-next gradient and trace analysis is retained; it is not recomputed here.

## Actual maps and grading

Let $h\ge2$, $q=2h+1$, and let $\mathcal B=\Lambda W$ be the complete body, including its spectator. Standard S degree one has physical degree two. Put

$$
d=2h,\qquad n=2h+2,\qquad D=2h+4.
$$

The ordinary compound is $T=\Lambda^2\Omega$, with source body degree d and target body degree D. Let
$c_\Omega=\iota_\Omega$ be contraction on its skew source, and put

$$
\mathcal K=T-\frac1h\,\Omega\,c_\Omega.
\tag{1}
$$

This is the actual corrected middle map of the pure factor $M_{1,g}$, not the ordinary compound itself. Let $\alpha_i=\nabla_\Omega P_i$, and write $\alpha\beta=\sum_i\alpha_i\beta_i$. The accepted polynomial identities are

$$
\boxed{
\mathcal K\alpha=0,\qquad
DP\,\mathcal K=0,\qquad
DP(\Omega)=hP,\qquad
c_\Omega(\alpha_i)=hP_i.}
\tag{2}
$$

They give the useful whole-source identity

$$
\boxed{DP\,T=P\,c_\Omega.}
\tag{3}
$$

Thus every ordinary-compound cycle X satisfies $P\,c_\Omega X=0$, in every primitive body channel.

For later reference set $\mathcal F=M_{1,g}(h-1)$. Its exact free resolution, in the current shifts, is

$$
0\to S(-h-1)\otimes U
\xrightarrow{\alpha}S(-2)\otimes\Lambda^2U
\xrightarrow{\mathcal K}S\otimes\Lambda^2U^*
\xrightarrow{DP}S(h-1)\otimes U
\to\mathcal F\to0.
\tag{4}
$$

The actual corrected map and all these shifts are those of [the pure-factor proof](spin-compound-factor.md). No scalar-apolar replacement of $\mathcal F$ is made.

## A short resolution after removing the scalar torsion

Let $Q=\operatorname{coker}T$ and $A=S/(P)$. The actual torsion embedding is
$A(-1)\to Q$, $1\mapsto[\Omega]$.
Put $R=Q/A(-1)$. A presentation is $(T,\Omega)$, and the triangular column change in (1) replaces it by $(\mathcal K,\Omega)$ without changing R.

There is an exact minimal resolution

$$
\boxed{
0\longrightarrow S(-h-1)\otimes U
\xrightarrow{(\alpha,0)}
\bigl(S(-2)\otimes\Lambda^2U\bigr)\oplus S(-1)
\xrightarrow{(\mathcal K,\Omega)}
S\otimes\Lambda^2U^*
\longrightarrow R\longrightarrow0.}
\tag{5}
$$

Indeed, a polynomial relation
$\mathcal KX+\Omega\chi=0$
gives $hP\chi=0$ after applying DP. Since S is a domain and P is nonzero, $\chi=0$. Exactness of (4) then gives $X=\alpha\beta$. The leftmost map $\alpha$ in (4) is injective, so there is no further kernel at the left of (5). All nonzero entries have positive degree.

At physical degree D the actual first Tor of R is therefore

$$
\boxed{
\mathcal Z:=
\operatorname{Tor}_1^S(R,\mathcal B)_D
=
\frac{\{(X,\chi):
X\in\Lambda^2U\otimes\mathcal B_d,\
\chi\in\mathcal B_n,\
\mathcal KX+\Omega\chi=0\}}
{\{(\alpha\beta,0):\beta\in U\otimes\mathcal B_2\}}.}
\tag{6}
$$

This quotient includes the full independent body fields and every gradient boundary.

## The actual extension connecting map

The short exact sequence $0\to A(-1)\to Q\to R\to0$ has, in this degree, the explicit connecting map

$$
\boxed{
\delta:\mathcal Z\longrightarrow(A\otimes_S\mathcal B)_n,
\qquad
[(X,\chi)]\longmapsto
\left[\chi-\frac1h c_\Omega X\right].}
\tag{7}
$$

To derive it, lift the relation in (6) to the presentation of Q. Equation (1) gives

$$
\mathcal KX+\Omega\chi
=TX+\Omega\left(\chi-\frac1h c_\Omega X\right).
$$

The last term is exactly the torsion generator $[\Omega]$ times the displayed scalar. Under the boundary $(\alpha\beta,0)$ this scalar changes by $-P^{\mathsf T}\beta$, so its class in $A\otimes\mathcal B$ is unchanged.

The vanishing condition has a literal source repair. If
$\chi-c_\Omega X/h=P^{\mathsf T}\beta$, then

$$
X'=X+\alpha\beta
\quad\text{satisfies}\quad
c_\Omega X'/h=\chi,\qquad TX'=0.
\tag{8}
$$

Conversely, an ordinary-compound cycle X defines the R cycle
$(X,c_\Omega X/h)$, whose connecting class is zero. Thus (7) retains precisely the gradient correction needed to return to an actual ordinary-compound cycle.

On the common generic open of the frozen [product](spin-compound-product-kernel.md) and [trace](spin-compound-trace.md) notes, the canonical-next subkernel modulo the canonical Pfaffian image is exactly the injected
$\operatorname{Tor}_1^S(A,\mathcal B)_n$.
The long exact sequence of the same torsion extension now gives

$$
\boxed{
\mathcal T_{\rm alt}\cong\ker\delta.}
\tag{9}
$$

Here $\mathcal T_{\rm alt}$ is exactly the noncanonical-next intersection of product-kernel equation (18). All canonical and scalar-gradient classes have already been removed. Outside that common open, (7) remains an exact connecting map, but the identification (9) is not asserted without the corresponding canonical-next classification.

## Explicit map back to the next scalar Tor

The isomorphism in (9) also has a direct product representative. Choose the invariant orthogonal spin basis in which $\Omega$ and X are skew matrices. For an R cycle define

$$
r(X,\chi)=\chi-\frac1h c_\Omega X,\qquad
Y(X,\chi)=-X\Omega+r(X,\chi)I_U.
\tag{10}
$$

Then

$$
\Omega Y
=TX+\Omega r
=\mathcal KX+\Omega\chi
=0.
$$

Thus every column of Y lies in the next first-order kernel. The one-factor Pfaffian identity
$\alpha_i\Omega=P e_i^{\mathsf T}-P_iI_U$
shows that adding a boundary $(\alpha\beta,0)$ changes Y by

$$
Y(X+\alpha\beta,\chi)-Y(X,\chi)=-P\beta^{\mathsf T}.
\tag{11}
$$

This is a next canonical kernel vector. Consequently (10) defines a canonical map

$$
\Upsilon:\mathcal Z\longrightarrow
\operatorname{Tor}_2^S(A,\mathcal B)_{4r}\otimes U.
\tag{12}
$$

For a class in $\ker\delta$, choose the repair (8). Its actual first-factor image is

$$
-X'\Omega=Y-P\beta^{\mathsf T},
$$

so (12) is precisely the next-Tor class of that ordinary-compound cycle. Different repairs differ by a canonical-next gradient class and give the same next-Tor element. Therefore, on the same generic open,

$$
\boxed{
\Upsilon|_{\ker\delta}:
\ker\delta\xrightarrow{\sim}\mathcal T_{\rm alt}.}
\tag{13}
$$

This is the induced first-image and antisymmetry obstruction requested by the product factorization: the scalar identity term in (10) can be absorbed by an actual gradient repair exactly when its class (7) vanishes. Neither the first image nor the next kernel is treated as a generic subspace.

## Separation of the pure-factor and connecting contributions

The remaining kernel can be separated into two exact actual obligations. Put

$$
\mathcal P_n=\{\chi\in\mathcal B_n:P\chi=0\}.
$$

For $\chi\in\mathcal P_n$, the vector $\Omega\chi$ lies in the DP kernel by (2). Define

$$
\kappa:\mathcal P_n\longrightarrow
\operatorname{Tor}_1^S(\mathcal F,\mathcal B)_D,
\qquad
\chi\longmapsto[\Omega\chi].
\tag{14}
$$

Projection of (6) onto $\chi$ gives

$$
\boxed{
0\longrightarrow
\operatorname{Tor}_2^S(\mathcal F,\mathcal B)_D
\longrightarrow\mathcal Z
\longrightarrow\ker\kappa
\longrightarrow0.}
\tag{15}
$$

The first map is $[X]\mapsto[(X,0)]$. Conversely, $\chi\in\ker\kappa$ is exactly the condition that some X solve $\mathcal KX+\Omega\chi=0$. All boundaries in (6) have zero second component, proving exactness.

On the pure-factor summand the connecting map is minus the actual contraction map

$$
\ell:
\operatorname{Tor}_2^S(\mathcal F,\mathcal B)_D
\longrightarrow(A\otimes\mathcal B)_n,\qquad
[X]\longmapsto[c_\Omega X/h].
\tag{16}
$$

It is well-defined because contraction of $\alpha\beta$ is $hP^{\mathsf T}\beta$.

For $\chi\in\ker\kappa$, choose X with
$\mathcal KX+\Omega\chi=0$.
The class

$$
\bar\delta(\chi)=
[\chi-c_\Omega X/h]
\quad\text{in}\quad
(A\otimes\mathcal B)_n/\operatorname{im}\ell
\tag{17}
$$

is independent of the choice, since two choices differ by a pure-factor second-Tor class. Equations (9) and (15) give the exact remaining decomposition

$$
\boxed{
0\longrightarrow\ker\ell
\longrightarrow\mathcal T_{\rm alt}
\longrightarrow\ker\bar\delta
\longrightarrow0.}
\tag{18}
$$

Thus the noncanonical-next source consists of a trace-free part of the actual pure $M_1$ second Tor and a separate inhomogeneous connecting contribution. Computing only the pure-factor Tor, or only its contraction, would omit the second contribution.

No rank or dimension bound for either term in (18) is proved here. The maps are nevertheless explicit: $\mathcal K$ is the corrected compound, $\kappa$ multiplies by the same $\Omega$, $\ell$ contracts by it, and (17) retains the same source lift. The new inverse-system realization of $M_1$ may be used to evaluate these maps, but it does not permit replacing their images by arbitrary subspaces.

## A symmetric quotient form in the even body sector

Restrict this section to $\mathcal B=\Lambda Z$, with $\dim Z=4h+4=2n$. At the critical degree D, the four body spaces of (4) have degrees

$$
2,\qquad 2h,\qquad 2h+4,\qquad 4h+2.
$$

Their complementary degrees pair under the exterior Frobenius form. The outer differentials $\alpha$ and DP are transpose, and $\mathcal K^{\mathsf T}=\mathcal K$. Thus the complete finite body complex is selfdual and gives a perfect pairing

$$
\operatorname{Tor}_2^S(\mathcal F,\Lambda Z)_D
\times
\operatorname{Tor}_1^S(\mathcal F,\Lambda Z)_D
\longrightarrow\mathbb C.
\tag{19}
$$

Also the dual of
$\mathcal A_n=(A\otimes\Lambda Z)_n$
is precisely
$\mathcal P_n=\{\chi\in\Lambda^nZ:P\chi=0\}$.
Indeed $\mathcal A_n$ is the quotient by $P\Lambda^2Z$, and its Frobenius annihilator is that displayed common kernel.

The actual maps (14) and (16) are adjoint:

$$
\boxed{\langle\kappa\chi,[X]\rangle
=h\langle\chi,\ell[X]\rangle.}
\tag{20}
$$

Both sides are the top body coefficient of $\chi\,c_\Omega X$. Hence
$\mathcal A_n/\operatorname{im}\ell$ is canonically dual to $\ker\kappa$.

For $\chi\in\ker\kappa$, choose an actual lift $X_\chi$ with
$\mathcal KX_\chi=-\Omega\chi$.
Under this duality the remaining map $\bar\delta$ is the symmetric bilinear form

$$
\boxed{
\mathscr B(\psi,\chi)
=\int_Z\psi\chi
+\frac1h\langle X_\psi,\mathcal KX_\chi\rangle,
\qquad \psi,\chi\in\ker\kappa.}
\tag{21}
$$

The bracket uses spin contraction and top exterior coefficient. To derive (21), pair (17) with $\psi$ and replace
$\Omega\psi$ by $-\mathcal KX_\psi$. Symmetry follows from
$\mathcal K^{\mathsf T}=\mathcal K$.
If a lift is changed by a $\mathcal K$-cycle, the extra pairing is zero, so this form is independent of every chosen source lift.

Consequently (18) becomes

$$
\boxed{
0\longrightarrow(\operatorname{coker}\kappa)^*
\longrightarrow\mathcal T_{{\rm alt},Z}
\longrightarrow\operatorname{rad}\mathscr B
\longrightarrow0,}
\tag{22}
$$

and in particular

$$
\boxed{
\dim\mathcal T_{{\rm alt},Z}
=\dim\operatorname{coker}\kappa
+\dim\operatorname{rad}\mathscr B.}
\tag{23}
$$

This is an actual even-sector rank criterion: it retains the corrected $M_1$ map, the same $\Omega$ multiplication, and the full lift term in (21). No positive-definiteness assertion is made for the Frobenius form or for $\mathscr B$.

The spectator sector at the stated critical degree uses body degrees shifted down by one. Its dual complex has degrees shifted up by one, so the same-degree selfduality (19) and formula (23) are not transferred to that sector. The general connecting sequence (18) continues to apply to it without alteration.

## An explicit middle symbol from every body resolution

There is a separate actual polynomial available when computing the pure-factor Tor through the body resolution. It is not the corrected map $\mathcal K$ in (1).

For body channel $(a,b)$ put $s=r-a-b$, $c=b/2$, and $J=s+c+1$. The two middle free generators of its completed minimal S-resolution both have spin J, and the middle differential has S degree $b+1=2c+1$. Normalize the linear spin operator $\mathsf J_J(X)$ so that at a semisimple coefficient with $Q_B(X)=t^2$ its eigenvalues are $mt$, $m=-J,\ldots,J$. Then the actual middle body differential is, up to a fixed nonzero scalar,

$$
\boxed{
\mathscr D_{a,b}(X)=
\begin{cases}
\displaystyle
\mathsf J_J(X)
\prod_{j=1}^{c}
\bigl(\mathsf J_J(X)^2-j^2Q_B(X)I\bigr),
&c\in\mathbb Z_{\ge0},\\[6pt]
\displaystyle
\prod_{j=1/2,\,3/2,\,\ldots,\,c}
\bigl(\mathsf J_J(X)^2-j^2Q_B(X)I\bigr),
&c\in\frac12+\mathbb Z_{\ge0}.
\end{cases}}
\tag{24}
$$

Here $Q_B$ is the fixed body quadratic and the spin identification is the actual one used by the Cartan presentation.

For a proof, specialize only symbolically to a nonzero semisimple coefficient. The first Cartan relation map is the maximal-spin coupling of spin $s+1$ with spin c. At weight zero in the coefficient factor, its Clebsch coefficient is nonzero on every target weight $|m|\le c$. Thus exactness of the body resolution forces its middle eigenpolynomial to vanish at all $m=-c,-c+1,\ldots,c$.

Every equivariant polynomial map of degree $2c+1$ between the two spin-J generators is a linear combination of powers of $\mathsf J_J(X)$ times powers of $Q_B$, with the indicated parity. These powers are independent: their eigenpolynomials have distinct degrees, and $2J+1>2c+1$ supplies enough distinct weights. The required $2c+1$ roots therefore force exactly (24). Its scalar is nonzero by exactness away from the coefficient origin. Equivariance and polynomial continuation remove the semisimple specialization.

Formula (24) includes all actual body relations and can be paired with the separate inverse system of $M_{1,g}$ to evaluate the maps in (14)–(23). It does not assert a rank for that paired operator or remove the connecting lift in (17).

This finishes an intrinsic quotient criterion for the whole noncanonical-next intersection, a symmetric lift-independent form for its even sector, and an explicit body differential for its future evaluation. The requested full raw-kernel bound and universal RC remain open. No finite instance, numerical rank certificate, independent audit, RESULT edit, or commit was used.
