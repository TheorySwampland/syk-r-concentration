# Rank-two star and actual coefficient-relation kernels

Date: 2026-10-28. Status: the rank-two coefficient equations, commuting balance operators, mixed-minor forcing identity, and conditional all-degree lowering theorem below are proved. Vanishing of the derivative-generated relation kernels is not proved. Full mixed-label balancedness and the second-compound theorem remain open.

The unit [entry](../ENTRY.md) was reread in full. The completed first-layer proof is an input and is not re-reviewed. All physical degrees, coefficient degrees, and eta repairs are retained. No finite parameter matrix calculation is used.

## Full rank-two coefficient expansion

Let $q=2h+1\ge7$, $\dim W=2q+3$, and $M=H_\eta(W)$ for full generic eta. Choose the distinguished carrier vertex $e_\bullet$ and write $U=\mathbb Ce_\bullet\oplus E$. For an auxiliary highest vector with last part ell, use the exact [higher-star form](pfaffian-higher-star-system.md)

$$
\Omega(s)=\begin{pmatrix}0&s^{\mathsf T}\\-s&B\end{pmatrix},
\qquad
a(s)=\begin{pmatrix}0&b(s)^{\mathsf T}\\-b(s)&D(s)\end{pmatrix}.
$$

The star degrees are $\ell-1$ for b and ell for D; their physical degree is $q-1$. Restrict only the star to

$$
s=t\,u\beta+z\,v\gamma,
\tag{1}
$$

where u and v are independent scalar carrier covectors and beta and gamma are independent actual two-form labels. Write the ordinary coefficient expansions, absorbing binomial factors into the coefficients,

$$
b(s)=\sum_{k=0}^{\ell-1}t^{\ell-1-k}z^k b_k,
\qquad
D(s)=\sum_{k=0}^{\ell}t^{\ell-k}z^k D_k.
\tag{2}
$$

Every coefficient is an eta-cycle tuple in physical degree $q-1$ and can depend polynomially on every complementary B coefficient. Set coefficients outside the displayed ranges equal to zero.

The actual equation $\Omega a\Omega=\eta\Gamma$ gives, for $0\le k\le\ell$,

$$
\boxed{
BD_kB
-\beta\bigl(Bb_k u^{\mathsf T}+u b_k^{\mathsf T}B\bigr)
-\gamma\bigl(Bb_{k-1}v^{\mathsf T}+v b_{k-1}^{\mathsf T}B\bigr)
=\eta G_k,}
\tag{3}
$$

and, for $0\le k\le\ell+1$,

$$
\begin{aligned}
\beta u^{\mathsf T}D_kB+\gamma v^{\mathsf T}D_{k-1}B
&-\beta^2(u^{\mathsf T}b_k)u^{\mathsf T}\\
&-\beta\gamma\bigl[(u^{\mathsf T}b_{k-1})v^{\mathsf T}
+(v^{\mathsf T}b_{k-1})u^{\mathsf T}\bigr]\\
&-\gamma^2(v^{\mathsf T}b_{k-2})v^{\mathsf T}
=\eta R_k^{\mathsf T}.
\end{aligned}
\tag{4}
$$

The matrices $G_k$ and rows $R_k^{\mathsf T}$ have physical degree three and are the coefficients of the unique cubic eta repair. Equations (3)--(4) retain every mixed coefficient of the rank-two restriction. The coefficients for the swapped star $t\,u\gamma+z\,v\beta$ are generally different; they cannot be identified by a scalar-line test.

## An exact commuting balance operator

It is convenient to use the matrix convention

$$
Q(\Omega)a=\Omega a\Omega.
$$

This differs from the standard second-compound convention only by the fixed transpose sign. For any constant scalar alternating carrier matrix L, let $\partial_{L\beta}$ mean coefficient differentiation in the actual direction $L\beta$. Define

$$
P_L(\Omega)a=L a\Omega+\Omega aL,
\qquad
\partial_{L\beta}Q=\beta P_L.
\tag{5}
$$

The coefficient differential operator

$$
\boxed{
K_{L;\beta,\gamma}
=\beta\partial_{L\gamma}-\gamma\partial_{L\beta}}
\tag{6}
$$

commutes exactly with Q. Indeed, its commutator is $\beta\gamma P_L-\gamma\beta P_L=0$, since the labels are even exterior forms. It also commutes with eta multiplication. All such K operators commute with constant coefficient derivatives and with one another.

Consequently, if $\eta a=0$ and $Qa=\eta\Gamma$, then

$$
\boxed{
H_L:=K_{L;\beta,\gamma}a
\text{ is an actual second-compound cohomology kernel},
\qquad
QH_L=\eta K_{L;\beta,\gamma}\Gamma.}
\tag{7}
$$

For a degree-m source a of physical degree $q-1$, the new kernel has coefficient degree $m-1$, physical degree $q+1$, and an explicit eta primitive of degree five. The primitive is retained even when it is not unique in that higher degree.

For a star direction use

$$
J_u=\begin{pmatrix}0&u^{\mathsf T}\\-u&0\end{pmatrix}.
$$

Then $K_{J_u;\beta,\gamma}$ lowers the last carrier weight by one. It commutes with the positive roots sending $e_\bullet$ into E. Thus any nonzero E-highest component of the resulting family is a genuine lower-last-part kernel, but at the raised physical degree $q+1$. The completed theorem in physical degree $q-1$ cannot be applied to it without another argument.

## The mixed-minor derivative and its forcing

Define the actual mixed-minor coefficient operator

$$
\Delta_{u,v;\beta,\gamma}
=\partial_{J_u\beta}\partial_{J_v\gamma}
-\partial_{J_u\gamma}\partial_{J_v\beta}.
\tag{8}
$$

Since Q is quadratic and the even product $\beta\gamma$ is unchanged by swapping the two labels, $\Delta Q=0$. The cross terms in the product rule remain. Put $H_u=K_{J_u;\beta,\gamma}a$ and $H_v=K_{J_v;\beta,\gamma}a$. Direct differentiation gives

$$
\boxed{
Q\Delta a
=\eta\Delta\Gamma-P_{J_u}H_v+P_{J_v}H_u.}
\tag{9}
$$

The source $\Delta a$ has coefficient degree $m-2$, physical degree $q-1$, and last carrier weight $\ell-2$. Thus it has the desired source degree for lowering, but the two terms involving the actual kernels H cannot be omitted. They have physical degree $q+3$, exactly the compound target degree.

For the polarized D component, (8) is the differential realization of

$$
D_\ell(u\beta,v\gamma,Z)
-D_\ell(u\gamma,v\beta,Z),
\tag{10}
$$

with arbitrary remaining star polarizations Z. The b component has the analogous defect with one fewer star slot. The constants relating (8) and (10) are the usual nonzero homogeneous polarization factors. Equation (9) gives the complete b and eta forcing for the whole source defect, rather than an equation for D alone.

There are also exact divisibility identities

$$
\boxed{
\begin{aligned}
\beta\Delta a&=\partial_{J_u\beta}H_v-\partial_{J_v\beta}H_u,\\
\gamma\Delta a&=\partial_{J_u\gamma}H_v-\partial_{J_v\gamma}H_u.
\end{aligned}}
\tag{11}
$$

For example, if the H sections vanish in cohomology, write $H_u=\eta r_u$, $H_v=\eta r_v$ with actual one-form primitives. Then (9) makes $\Delta a$ a cohomology kernel with corrected cubic primitive $\Delta\Gamma-P_{J_u}r_v+P_{J_v}r_u$. More strongly, (11) and maximal-rank beta injection on $M^{q-1}$ force $\Delta a=0$ whenever beta is of maximal rank. The missing assertion is the vanishing of H, not the bookkeeping of this correction.

## First exterior relations land on the dual side

There is a lower physical-degree defect than H. Fix L and put

$$
F_L(\beta)=\partial_{L\beta}a.
$$

Differentiating the actual equation gives

$$
QF_L(\beta)=\eta\partial_{L\beta}\Gamma-\beta P_La.
\tag{12}
$$

For a genuine first exterior relation $r=\sum_iw_i\otimes\beta_i$ with $\sum_iw_i\beta_i=0$ in $\Lambda^3W$, define

$$
\boxed{\mathcal R_{L,r}=\sum_iw_iF_L(\beta_i).}
\tag{13}
$$

Its source physical degree is q, coefficient degree is $m-1$, and, for a star L, last carrier weight is $\ell-1$. The forcing in (12) cancels by the actual exterior relation. Since eta and $w_i$ are odd,

$$
\boxed{
Q\mathcal R_{L,r}
=-\eta\sum_iw_i\partial_{L\beta_i}\Gamma.}
\tag{14}
$$

Thus (13) is an actual degree-q second-compound kernel with an explicit quartic eta repair. This is precisely the kernel dual to the original compound cokernel, because

$$
(2q+3)-(q+3)=q.
$$

It is not a kernel in the already excluded degree $q-1$.

The balance defect H is a degree-one exterior multiple of these first relation defects. For decomposable labels $\beta=xy$, $\gamma=zt$, use the relation notation

$$
\mathcal R_L(x,y,z)=xF_L(yz)-zF_L(xy).
$$

Then

$$
K_{L;xy,zt}a
=t\,\mathcal R_L(y,x,z)-y\,\mathcal R_L(x,z,t).
\tag{15}
$$

Linearity extends this to all labels. Equivalently, the map from the free generators $\Lambda^2W$ to $M^{q-1}$ defined by $F_L$ sends the first relation module of the exterior ideal into the actual degree-q compound kernel. Vanishing of that relation-module map would make $F_L$ a genuine exterior-ideal map.

The immediate self-pairing does not supply that vanishing. Pairing a with the particular dual kernel (13), the eta-variation identity is the derivative of the existing self identity $\sum a_I\Gamma_I=0$: its quartic primitive is exactly the one in (14). Likewise its paired entry-variation identity follows by differentiating the self quadratic identity and summing the exterior relation; the extra differentiated-matrix term is proportional to $\sum_iw_i\beta_i$ and cancels. This observation is restricted to pairing a relation defect back with its originating section. It does not rule out additional constraints from independent sections or higher compatibility.

## A conditional all-degree closure mechanism

The balance defects identify a precise sufficient condition for a full coefficient-lowering theorem. Suppose a polynomial section satisfying (1) also satisfies

$$
K_{L;\beta,\gamma}a=0\text{ in cohomology}
\quad\text{for every constant entry direction L and every }\beta,\gamma\in T.
\tag{16}
$$

Then $\beta\mapsto\partial_{L\beta}a$ is a balanced linear prolongation into $M^{q-1}$. Its first exterior relations vanish: their images have degree q, are killed by every two-form by balancedness, and joint two-form separation in that degree follows from the proved low socle range. Hence this is a genuine map from the exterior ideal, not merely a map on its generating vector space. The eta-specific division argument from [full-label lowering](pfaffian-full-label-lowering.md), or the general [ideal-prolongation theorem](pfaffian-ideal-prolongation.md), gives a unique polynomial $g_L$ with

$$
\partial_{L\beta}a=\beta g_L,
\qquad
g_L\in P_{m-1}\otimes\Lambda^2U\otimes M^{q-3}.
\tag{17}
$$

This division continues in lower physical degrees: the eta primitive degrees decrease, and the necessary low socle separation remains available.

The descendants inherit the same balance-flatness condition. For any other entry direction L prime and any label delta,

$$
\delta K_{L';\beta,\gamma}g_L
=K_{L';\beta,\gamma}(\delta g_L)
=\partial_{L\delta}\bigl(K_{L';\beta,\gamma}a\bigr)=0.
$$

The class $K g_L$ has physical degree $q-1$, where a maximal-rank delta is injective. Hence $K g_L=0$. At every later step that physical degree decreases by two, so the same established lower-range injection applies. Iterating (17) therefore shows that every m-fold coefficient derivative of a is an actual product of m two-form labels times a coefficient-independent class in

$$
M^{q-1-2m}.
\tag{18}
$$

For $m\ge h$, this source is zero. The previously proved coefficient gap treats $m<h$. Thus (16), if proved for actual kernel sections, would give full all-degree second-compound vanishing. This is an explicit differential closure mechanism, not an inference of module generation from auxiliary types or saturation.

No step above proves (16). The actual defects in (7) and (13) live in raised physical degrees, where nonzero kernels are permitted. Controlling those derivative-generated kernels, or extracting a genuine ideal map from the full mixed equations (3)--(4), remains the substantive missing input. Rank-one tests and the vanishing of an isolated mixed-minor symbol do not supply it.
