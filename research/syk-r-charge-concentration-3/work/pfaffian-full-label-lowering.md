# Full-label lowering in the first determinant layer

Date: 2026-10-28. Status: the eta-specific prolongation division and exclusion of every auxiliary component with $\lambda_q=1$ are proved for every odd $q\ge11$, in all polynomial coefficient degrees. The star-linear equations and source-lowering identity hold already for $q\ge7$. Components with $\lambda_q\ge2$, full second-compound injection, and the smaller q thresholds remain unresolved by this argument.

The unit [entry](../ENTRY.md) was reread in full. The completed coefficient, graph, and auxiliary-type notes are inputs and remain unchanged. This note treats arbitrary coefficient degree; it does not advance one isolated degree beyond the completed gap. It does not duplicate the body inverse-system or first-image/conormal analysis.

## The all-degree target

Let $q=2h+1\ge7$, $\dim W=2q+3$, $\dim U=q$, $T=\Lambda^2W$, and $M=H_\eta(W)$ for full generic eta. Let $P$ be the ring of all independent actual-entry coefficients. A polynomial second-compound kernel has an alternating-matrix representative

$$
a\in P_m\otimes\Lambda^2U\otimes M^{q-1},
\qquad
\Omega a\Omega=0\text{ in }M^{q+3}.
\tag{1}
$$

Because the source degree is below $q$, its exterior representatives are unique. The actual equation is

$$
\eta a=0,\qquad
\Omega a\Omega=\eta\Gamma,
\qquad \deg_W\Gamma=3.
\tag{2}
$$

The primitive $\Gamma$ is unique by generic eta injectivity on $\Lambda^3W$. Every coefficient argument below is made either in M or with this primitive retained explicitly.

The [all-degree type theorem](pfaffian-all-coefficient-type.md) forces every auxiliary highest weight to have q rows. The present construction focuses on an arbitrary such highest vector with last part $\lambda_q=1$. It makes no reduction of the components with $\lambda_q\ge2$.

## Exact star-linear shape

Let $v=e_q$ be the last carrier basis vector and write $U=\mathbb Cv\oplus E$, where $\dim E=n=q-1$. A highest vector with $\lambda_q=1$ has total occurrence of index q equal to one, counting both coefficient edges and source indices. Therefore it has the exact block form

$$
\Omega=
\begin{pmatrix}0&s^{\mathsf T}\\-s&B\end{pmatrix},
\qquad
a=
\begin{pmatrix}0&b^{\mathsf T}\\-b&D(s)\end{pmatrix}.
\tag{3}
$$

Here $B$ is the full independent alternating two-form matrix on E; $b\in E\otimes M^{q-1}$ is a coefficient-degree-m polynomial in B alone; and $D(s)$ is an alternating matrix on E, linear in every independent star coefficient. If $\{t_\alpha\}$ is a basis of the actual two-form space T, write

$$
s_j=\sum_\alpha s_{j,\alpha}t_\alpha,
\qquad
D(s)=\sum_{j,\alpha}s_{j,\alpha}D_{j,\alpha}(B).
\tag{4}
$$

Every $D_{j,\alpha}$ has coefficient degree $m-1$, physical degree $q-1$, and is an actual eta-cycle tuple. There are no omitted higher star terms in (3).

Direct block multiplication of (2) gives the complete equations

$$
\boxed{
BD(s)B-Bb\,s^{\mathsf T}-s\,b^{\mathsf T}B
=\eta\Gamma_1(s),}
\tag{5}
$$

$$
\boxed{
s^{\mathsf T}D(s)B-(s^{\mathsf T}b)s^{\mathsf T}
=\eta\gamma_2(s)^{\mathsf T}.}
\tag{6}
$$

The unique cubic eta primitive has a star-linear E-by-E block $\Gamma_1(s)$ and a star-quadratic row $\gamma_2(s)^{\mathsf T}$. Their star degrees also follow from uniqueness of the primitive, so no lower or higher primitive component is suppressed in (5)--(6).

At a single star coefficient, equation (5) is

$$
\boxed{
BD_{j,\alpha}B
-t_\alpha\bigl(Bb\,e_j^{\mathsf T}+e_jb^{\mathsf T}B\bigr)
=\eta\Gamma_{j,\alpha}.}
\tag{7}
$$

For any two full actual star directions $x,y\in E^*\otimes T$, polarization of (6) gives

$$
\begin{aligned}
x^{\mathsf T}D(y)B+y^{\mathsf T}D(x)B
&-(x^{\mathsf T}b)y^{\mathsf T}
-(y^{\mathsf T}b)x^{\mathsf T}\\
&=\eta\gamma_2(x,y)^{\mathsf T}.
\end{aligned}
\tag{8}
$$

Thus every actual two-form label is retained. In particular, the lower-degree tensors $D_{j,\alpha}$ satisfy the forced equation (7), not an unforced second-compound kernel equation.

## Highest-weight covariance gives a genuine lowering identity

For $i\in E$, let $B_i=(B_{ij})_j$ denote the formal label-valued row of B. The positive auxiliary root sending $v$ to $e_i$ sends each star coefficient $s_{j,\alpha}$ to $B_{ij,\alpha}$, fixes the B-only coefficient ring, and sends the source term $v\wedge b$ to $e_i\wedge b$. Since the section is a highest vector, its root response is zero. Hence

$$
\boxed{D(B_i)=-e_i\wedge b\qquad(i\in E).}
\tag{9}
$$

This is an exact polynomial covariance identity. The substitution in (9) is on coefficient labels; it does not replace formal label contraction by exterior multiplication.

Contract by $e_i^*$ and sum over i. For a vector $b\in E$, one has $\sum_i\iota_i(e_i\wedge b)=(n-1)b$. Expanding (9) using (4) therefore yields

$$
\boxed{
b=-\frac1{n-1}
\sum_{i,j,\alpha}
B_{ij,\alpha}\,\iota_iD_{j,\alpha}.}
\tag{10}
$$

Consequently the full degree-m source section is generated coefficient-linearly by degree-$(m-1)$ tensors:

$$
\boxed{
a=
\sum_{j,\alpha}s_{j,\alpha}D_{j,\alpha}
-\frac1{n-1}
v\wedge\sum_{i,j,\alpha}
B_{ij,\alpha}\,\iota_iD_{j,\alpha}.}
\tag{11}
$$

The first sum is regarded as its $\Lambda^2E$ source component. Formula (11) is valid in every coefficient degree m for this entire auxiliary class. It is a coefficient-lowering identity for the source, not yet a generation identity for the kernel module.

## The covariance directions give no further quadratic exclusion

The exact quadratic-star equation has a useful separation of its already determined directions. Substitute the row direction $x=B_i$ into (5). Using (9), its left side is identically zero, before passing to cohomology. Since eta is injective on three-forms,

$$
\Gamma_1(B_i)=0.
\tag{12}
$$

Next substitute $x=B_i$ into the polarized equation (8). Because $x=-Be_i$ as a column and $x^{\mathsf T}=e_i^{\mathsf T}B$, and because $D(B_i)=-e_i\wedge b$, its left side reduces exactly to

$$
e_i^{\mathsf T}
\bigl(BD(y)B-Bb\,y^{\mathsf T}-y\,b^{\mathsf T}B\bigr).
$$

Thus (8) in this direction is just row i of (5). Uniqueness of the eta primitive gives the exact repair identity

$$
\gamma_2(B_i,y)^{\mathsf T}=e_i^{\mathsf T}\Gamma_1(y).
\tag{13}
$$

In particular the quadratic repair vanishes when both arguments are row directions. After localization in the even coefficient ring, these row directions are independent: one scalar label slice of B is an invertible even skew matrix on a nonempty coefficient open. The genuinely new star directions therefore lie in

$$
\mathcal N_B=(E^*\otimes T)/\operatorname{span}\{B_i:i\in E\}.
\tag{14}
$$

The linear repair $\Gamma_1$ factors through this quotient. The mixed part of $\gamma_2$ involving a row direction is fixed by (13). Consequently applying auxiliary covariance again, or testing (8) only on the row directions, cannot remove the forcing in (7). The full-label argument below uses the normal-normal equations, with their cubic eta repairs retained.

## Removing a linear moving-multiplier kernel

From this point assume $h\ge5$, equivalently $q\ge11$. The extended socle range $\operatorname{Soc}(M)^d=0$ for $d\le3h$ was proved explicitly in [critical coefficient exclusion](pfaffian-critical-coefficient-exclusion.md). It implies joint four-form separation on $M^{q+1}$, since $q+4=2h+5\le3h$.

We use the following elementary commuting-action lemma. If a linear map $F:T\to M^{q+1}$ satisfies $\beta F(\beta)=0$ for every beta, then $F=0$. Write $F(\beta)=\sum_i\beta_i y_i$ in a basis $t_i$ of T. Polarization gives $t_i y_j=-t_j y_i$. Commutativity of the even actions then yields

$$
t_it_jy_k=-t_it_ky_j=t_kt_jy_i=-t_jt_iy_k,
$$

so every product of two elements of T kills every coefficient $y_k$. Those products span $\Lambda^4W$, and the stated joint separation gives $y_k=0$.

For a scalar carrier vector $u\in E^*$, denote by $D_u(\beta)$ the value of $D(s)$ at $s=u\beta$. Equation (6), in cohomology, has the form $\beta F_u(\beta)=0$ for

$$
F_u(\beta)=u^{\mathsf T}D_u(\beta)B
-\beta(u^{\mathsf T}b)u^{\mathsf T}.
$$

This map is linear in beta and has coefficients in $M^{q+1}$. The lemma therefore gives

$$
\boxed{
u^{\mathsf T}D_u(\beta)B
=\beta(u^{\mathsf T}b)u^{\mathsf T}.}
\tag{15}
$$

Polarize (15) in carrier vectors u and w, and compare it with (8) evaluated at $x=u\beta$, $y=w\gamma$. Subtracting gamma times the carrier polarization gives

$$
u^{\mathsf T}\bigl(\beta D_w(\gamma)-\gamma D_w(\beta)\bigr)B=0.
$$

As u is arbitrary,

$$
\boxed{
\beta\bigl(D_w(\gamma)B\bigr)
=\gamma\bigl(D_w(\beta)B\bigr)
\qquad(\beta,\gamma\in T).}
\tag{16}
$$

This is an actual full-label prolongation identity, not a replacement of the label action by independent linear maps.

## Eta-specific division of a two-form prolongation

The following division statement is the intrinsic eta input needed to use (16):

> If $F:T\to M^{q+1}$ is linear and $\beta F(\gamma)=\gamma F(\beta)$ for every beta and gamma, then there is a unique $g\in M^{q-1}$ such that $F(\beta)=\beta g$.

The proof works already for $q\ge9$. Write $\mathscr E=\Lambda W$ and $I=\mathscr E_{\ge2}$. First, F extends to a degree-$(q-1)$ $\mathscr E$-linear map $\phi:I\to M$. To check the generating relations, take $\sum_i w_i\beta_i=0$ in $\Lambda^3W$. For every $\delta\in T$,

$$
\delta\sum_iw_iF(\beta_i)
=\sum_iw_i\beta_iF(\delta)=0.
$$

The sum has physical degree $q+2$. Joint two-form separation in that degree follows from socle vanishing through $q+3\le3h$ when $h\ge4$. Thus the sum is zero. These are all generating relations of the ideal I, as the following resolution also makes explicit.

The ideal I has a linear free resolution whose first three free modules have generator degrees $2,3,4$:

$$
F_0=\mathscr E\otimes\Lambda^2W,
\qquad
F_1=\mathscr E\otimes\mathbf S_{(2,1)}W,
\qquad
F_2=\mathscr E\otimes\mathbf S_{(3,1)}W.
\tag{17}
$$

One can obtain this without a regularity assumption. The Cartan resolution of the trivial exterior module has terms $\mathscr E\otimes\operatorname{Sym}^iW$. Its tail resolves the maximal ideal $\mathfrak m$, while tensoring that resolution with W resolves $\mathfrak m/\mathfrak m^2=W$. The chain map lifting $\mathfrak m\to W$ is polarization

$$
\operatorname{Sym}^{i+1}W
\hookrightarrow\operatorname{Sym}^iW\otimes W.
$$

It is injective in characteristic zero and is an isomorphism at $i=0$. Its cokernel complex has only homology I in degree one. Shifting gives a resolution of I with terms $\mathscr E\otimes\mathbf S_{(i+1,1)}W$ in degree i, generated in degree $i+2$, proving (17).

Now lift phi on $F_0$ to actual eta-cycle representatives $f_0:F_0\to\operatorname{Ann}(\eta)\subset\mathscr E$. On generators they have degree $q+1$. Since the relation map vanishes in M,

$$
f_0d_1=\eta g_1,
$$

where $g_1$ on the generators of $F_1$ takes values in $\Lambda^2W$. These primitives are unique. On $F_2$, the equation $\eta g_1d_2=0$ has primitive degree three, so injectivity of eta on $\Lambda^3W$ forces $g_1d_2=0$. The maps here use graded $\mathscr E$-linearity; $g_1$ has internal degree minus one.

The exterior algebra is injective over itself: its perfect top-wedge pairing identifies it, up to shift, with its vector-space dual, and $\operatorname{Hom}_{\mathscr E}(-,\mathscr E^*)\cong\operatorname{Hom}_{\mathbb C}(-,\mathbb C)$ is exact. Thus $\operatorname{Ext}^1_{\mathscr E}(I,\mathscr E)=0$. There is a degree-minus-one map $g_0:F_0\to\mathscr E$ with $g_0d_1=g_1$. Consequently

$$
f_0-\eta g_0
$$

descends to an $\mathscr E$-linear map $I\to\mathscr E$ that still lands in $\operatorname{Ann}(\eta)$. This is the actual lift through eta boundaries; self-injectivity is not being applied to M.

Extend this lifted map to $\mathscr E$. It is multiplication by some $g\in\Lambda^{q-1}W$. Since every beta kills $\eta g$ and $\deg(\eta g)=2q-1=\dim W-4$, exterior separation forces $\eta g=0$. Hence g represents a class in M and

$$
\boxed{F(\beta)=\beta g\quad\text{in }M^{q+1}.}
\tag{18}
$$

Uniqueness follows from maximal-rank beta injection on $M^{q-1}$. The proof is linear in F and therefore also applies coefficientwise to polynomial coefficient families. It retains the incoming eta one-form ambiguity of F throughout the lift.

## The distinguished label becomes actual exterior multiplication

Apply (18) entrywise to (16). For every carrier vector w there is a matrix $G_w$ with entries in $M^{q-1}$ such that

$$
D_w(\beta)B=\beta G_w.
$$

All these matrices remain polynomial in the independent B coefficients. Consider the right-matrix cokernel $C_B$ on M. The even B matrix acts injectively in every physical degree at most q: specialize it to a constant invertible alternating matrix times a maximal-rank two-form, and then use generic and polynomial injectivity. The [matrix quotient socle argument](pfaffian-second-variation.md) therefore gives $\operatorname{Soc}(C_B)^d=0$ for $d\le q$, also over the polynomial B ring.

Each row of $G_w$ has degree $q-1$, and every two-form multiple lies in the right B image. Its cokernel class is thus annihilated by $\Lambda^2W$. Its vector descendants lie in the zero socle degree q, so the original class is itself zero. There is therefore a unique polynomial matrix $A_w$ with entries in $M^{q-3}$ such that $G_w=A_wB$. Right B injection in degree $q-1$ now gives

$$
\boxed{D_w(\beta)=\beta A_w.}
\tag{19}
$$

The matrix $A_w$ is alternating, since every $D_w(\beta)$ is alternating and beta is injective on $M^{q-3}$. It is linear in w and has coefficient degree $m-1$. This is the needed corrected lowering: the distinguished label has become actual exterior multiplication on a lower physical-degree eta cycle.

Write $A_j=A_{e_j}$. Highest-weight covariance (9) now becomes the literal exterior identity

$$
\sum_jB_{ij}A_j=-e_i\wedge b.
\tag{20}
$$

Both sides have physical degree $q-1<q$, so their cohomological equality has no incoming eta ambiguity. In components, (20) says that every skew constant matrix applied to b lies in the B image from physical degree $q-3$.

Substitute $D_u(\beta)=\beta A_u$ into the quadratic-star equation (6), and use beta squared injection on $M^{q-1}$. Transposing the resulting row identity gives

$$
\boxed{B A_u u=(u^{\mathsf T}b)u.}
\tag{21}
$$

Polarizing u shows that every symmetric constant matrix applied to b also lies in that same B image. In particular, (20)--(21) together imply that each vector $e_i b_j$ has a unique polynomial preimage in $E\otimes M^{q-3}$.

## The lowered data form a forbidden first-matrix kernel

For each j, collect those preimages as the columns of a matrix $C_j$. Then

$$
\boxed{BC_j=b_j I.}
\tag{22}
$$

This identity is literal, because its physical degree is $q-1<q$. The entries of $C_j$ have degree $q-3$ and are eta cycles. Transposing (22) gives $C_j^{\mathsf T}B=-b_jI$. Hence

$$
B(C_j+C_j^{\mathsf T})B=0.
$$

First apply left B injection to the entries of $(C_j+C_j^{\mathsf T})B$, in physical degree $q-1$. Then apply right B injection in degree $q-3$. It follows that $C_j$ is alternating.

Return to the full independent odd matrix (3). The polynomial vector

$$
\boxed{x_j=\begin{pmatrix}b_j\\C_js\end{pmatrix}}
\tag{23}
$$

has physical degree $q-1$ in every component, is eta-closed, and satisfies

$$
\Omega x_j=
\begin{pmatrix}s^{\mathsf T}C_js\\-sb_j+BC_js\end{pmatrix}=0.
$$

The first entry vanishes because $C_j$ is alternating and its even entries commute with the even star entries. The second is zero by (22). Thus (23) is an actual polynomial first-compound kernel of the full independent family. The proved lower-range first-matrix injection forces $x_j=0$, in particular $b_j=0$ for every j.

With $b=0$, equation (5) says that $D(s)$ is a second-compound kernel for the independent even B matrix. That even compound is polynomially injective on $M^{q-1}$: the specialization $B=J\beta$ has invertible scalar $\Lambda^2J$ and injective beta squared. Hence $D=0$, and the original highest vector a is zero.

## Completed all-degree consequence

We have proved

$$
\boxed{
q\ge11:\quad
\text{no polynomial second-compound kernel has an auxiliary component with }\lambda_q=1,
\text{ in any coefficient degree}.}
\tag{24}
$$

Combining this with the accepted determinant support, every remaining auxiliary component has $\lambda_q\ge2$. Since $|\lambda|=2m+2$ and there are q rows, the coefficient consequence is $m\ge q-1$ for any remaining kernel. This is a consequence of the all-degree determinant-layer exclusion, not a separate check of finitely many degrees.

All arguments work over the generic eta coefficient field and retain polynomial dependence on every actual-entry coefficient. For sections also polynomial in eta, source torsionfreeness in physical degree $q-1<q$ descends the vanishing before eta localization. The proof never assumes M itself is injective over the exterior algebra and never discards the cubic eta repairs in (2), (5), or (6).

The next unresolved auxiliary layer has $\lambda_q\ge2$; the degree-$q-1$ determinant-square path/cycle type is allowed. Extending (18) to higher truncated ideals is a separate lifting problem whose eta primitive degrees must be tracked. The present argument does not claim arbitrary-star-degree lowering, full second-compound injection, or full RC.
