# The mixed-label ideal obstruction

Date: 2026-10-28. Status: the actual relation-module obstruction, its quotient-annihilator interpretation, and the star-only conditional closure theorem below are proved. They do not prove that the obstruction vanishes. All coefficient degrees and every eta repair remain present.

The unit [entry](../ENTRY.md) was reread in full. This note complements the [rank-two star equations](pfaffian-rank-two-star.md), which own the block polarizations and commuting differential operators. The [ideal-prolongation theorem](pfaffian-ideal-prolongation.md) is applied only after a genuine exterior-linear map has been obtained. No conclusion is drawn from scalar-label restrictions.

## Actual module and grading

Let q=2h+1 be odd and at least seven, let W have dimension N=2q+3, and put

$$
E=\Lambda W,\qquad T=\Lambda^2W,\qquad M=H_\eta(W)
$$

for full generic eta. Let P be the polynomial ring in all independent coefficients of the alternating two-form matrix Omega, and let

$$
\mathcal E=P\otimes E,\qquad
\mathcal A=P\otimes\Lambda^2U\otimes M.
$$

Write

$$
Q(\Omega)a=\Omega a\Omega,
\qquad
\mathcal K_2=\ker Q,
\qquad
\mathcal C_2=\operatorname{coker}Q.
\tag{1}
$$

Q has coefficient degree two and physical exterior degree four. The cokernel is graded by its actual target degree. Let J denote the image of Q with its source grading, so that

$$
0\longrightarrow\mathcal K_2
\longrightarrow\mathcal A
\xrightarrow{Q}J
\longrightarrow0
\tag{2}
$$

is a degree-zero exact sequence. Thus the inclusion of J into the actual target raises coefficient degree by two and physical degree by four.

The proved first-matrix injection through physical degree q implies

$$
\boxed{\mathcal K_2^d=0\qquad(d\le q-2).}
\tag{3}
$$

Indeed, apply first-matrix injectivity to the columns of a Omega in degree d+2, and then to the rows of a in degree d. This is valid over P. The source degree q−1 is exactly the first degree not covered by this two-factor argument.

## A derivative supplies an actual relation-module map

Let a be a polynomial second-compound kernel of coefficient degree m and physical degree q−1. It has literal representatives satisfying

$$
\eta a=0,\qquad Qa=\eta\Gamma,
\qquad\deg_W\Gamma=3.
\tag{4}
$$

For a constant alternating carrier direction L, define

$$
F_L(\beta)=\partial_{L\beta}a,
\qquad
P_La=L a\Omega+\Omega aL.
$$

The labels beta range over all actual two-forms, independently. The differentiated equation is

$$
QF_L(\beta)
=-\beta P_La+\eta\partial_{L\beta}\Gamma.
\tag{5}
$$

The source F_L is linear in beta, has coefficient degree m−1, and takes values in physical degree q−1.

Let

$$
F_0=\mathcal E\otimes T,
\qquad
\epsilon:F_0\longrightarrow\mathcal I_2=P\otimes E_{\ge2},
\qquad
R_1=\ker\epsilon.
\tag{6}
$$

Extend F_L from T to F_0 by exterior-linearity. Equation (5), in actual cohomology, shows that its restriction to R_1 lands in the actual compound kernel:

$$
\boxed{G_L=F_L|_{R_1}:R_1\longrightarrow\mathcal K_2.}
\tag{7}
$$

The module R_1 is generated in exterior degree three. A generating relation has the form

$$
r=\sum_i w_i\otimes\beta_i,
\qquad
\sum_iw_i\beta_i=0.
$$

Its image has physical degree q:

$$
G_L(r)=\sum_iw_i\partial_{L\beta_i}a.
$$

The literal eta repair, with eta written on the left, is

$$
\boxed{
QG_L(r)
=-\eta\sum_iw_i\partial_{L\beta_i}\Gamma.
}
\tag{8}
$$

The minus sign comes from moving the odd eta past w_i. Thus (7) keeps an explicit quartic primitive. Vanishing of G_L means vanishing in eta cohomology; it is not an assertion that its literal degree-q representative is zero.

The images of higher relations of R_1 satisfy their actual exterior compatibility automatically because G_L is the restriction of an exterior-linear map on F_0. This is stronger than a collection of unrelated rank-two coefficient equations.

## Rank-two balance detects the same relation obstruction

The rank-two balance defect is

$$
H_{L;\beta,\gamma}
=\beta F_L(\gamma)-\gamma F_L(\beta).
\tag{9}
$$

It has physical degree q+1 and coefficient degree m−1. Since

$$
\beta\otimes\gamma-\gamma\otimes\beta\in R_1,
$$

equation (9) is a value of the same relation-module map G_L in exterior input degree four. The [commuting-operator identity](pfaffian-rank-two-star.md) gives

$$
QH_{L;\beta,\gamma}
=
\eta\bigl(
\beta\partial_{L\gamma}\Gamma
-\gamma\partial_{L\beta}\Gamma
\bigr).
\tag{10}
$$

In particular this defect is an actual raised-degree kernel, with its degree-five eta repair retained.

Conversely, suppose H vanishes in cohomology for all beta and gamma. For a first relation r as above and every delta in T,

$$
\begin{aligned}
\delta G_L(r)
&=\sum_iw_i\delta F_L(\beta_i)\\
&=\sum_iw_i\beta_iF_L(\delta)=0.
\end{aligned}
$$

The actual two-form family jointly separates M in degree q. This follows from the inherited socle vanishing through degree 3h, since q+1 is at most 3h. Hence G_L(r)=0. The first relations generate R_1, so G_L=0.

We have proved the exact equivalence

$$
\boxed{
H_{L;\beta,\gamma}=0\text{ for all }\beta,\gamma
\quad\Longleftrightarrow\quad
G_L=0
\quad\Longleftrightarrow\quad
F_L\text{ descends to }\mathcal I_2\to\mathcal A.
}
\tag{11}
$$

Thus full rank-two balance really does detect the needed exterior relations in this derivative problem. A test on a common scalar label does not establish the left condition in (11).

The mixed-minor derivative from the companion note satisfies

$$
Q\Delta_{u,v;\beta,\gamma}a
=
\eta\Delta_{u,v;\beta,\gamma}\Gamma
-P_{J_u}H_{J_v;\beta,\gamma}
+P_{J_v}H_{J_u;\beta,\gamma}.
\tag{12}
$$

The two forcing terms in (12) are values of the actual obstruction (7), not independent errors that can be dropped by taking a two-row Cauchy component. If (11) holds, the companion divisibility identity and maximal-rank beta injection already force the mixed-minor source to vanish. No such vanishing is inferred before (11).

## The exact polynomial extension class

Equation (5) supplies a genuine map

$$
\theta_L:\mathcal I_2\longrightarrow J.
\tag{13}
$$

Its composition with the actual target inclusion of J is multiplication by minus P_La. On generators it is the class of F_L(beta) modulo the kernel of Q. The map has coefficient degree m−1 and internal exterior shift q−3 in the source grading of J.

Its connecting class in (2) is

$$
\boxed{
\mathfrak o_L(a)=\delta\theta_L
\in
\operatorname{Ext}^1_{\mathcal E}
(\mathcal I_2,\mathcal K_2)_{(m-1,q-3)}.
}
\tag{14}
$$

The first index records coefficient degree and the second internal exterior shift. Using the free presentation (6), this class is represented exactly by G_L:

$$
\operatorname{Ext}^1_{\mathcal E}
(\mathcal I_2,\mathcal K_2)
=
\frac{\operatorname{Hom}_{\mathcal E}(R_1,\mathcal K_2)}
{\operatorname{im}\operatorname{Hom}_{\mathcal E}(F_0,\mathcal K_2)}.
\tag{15}
$$

This is a polynomial extension class. Localizing the Omega coefficient ring and splitting a map there does not prove that (14) vanishes in its displayed graded polynomial component.

There are no genuinely balanced maps into this kernel in the same shift:

$$
\boxed{
\operatorname{Hom}_{\mathcal E}^{\,q-3}
(\mathcal I_2,\mathcal K_2)=0.
}
\tag{16}
$$

To prove this, compose such a map with the inclusion into A. The ideal-prolongation theorem gives its values as beta g for a polynomial class g of physical degree q−3. Since all beta g lie in the compound kernel, every beta kills Qg in physical degree q+1. Joint two-form separation in that degree follows from socle vanishing through q+2, valid for q at least seven. Hence Qg=0. Equation (3) gives g=0.

Equation (16) proves uniqueness of an ideal lift when it exists. It does not imply that the Ext group in (14) is zero.

## The quotient-annihilator interpretation

Put

$$
z_L=[P_La]\in\mathcal C_2^{q+1}.
$$

Differentiation gives the actual annihilator condition

$$
\boxed{Tz_L=0.}
\tag{17}
$$

The extension obstruction vanishes exactly when this class vanishes:

$$
\boxed{\mathfrak o_L(a)=0\quad\Longleftrightarrow\quad z_L=0.}
\tag{18}
$$

If z_L=0, write P_La=Qg with g of physical degree q−3. Then the map beta to minus beta g is an ideal lift of theta_L.

Conversely, if theta_L lifts to an exterior-linear map into A, the ideal-prolongation theorem writes that lift as beta g. Equation (5) then gives

$$
\beta(Qg+P_La)=0\qquad(\beta\in T).
$$

Joint two-form separation on M of degree q+1 gives Qg+P_La=0. Therefore z_L=0.

The construction works for any class in the same quotient annihilator, not just derivative classes. It gives a natural injection, with the coefficient shift determined by Q,

$$
\operatorname{Ann}_{\mathcal C_2}(T)^{q+1}_{t}
\hookrightarrow
\operatorname{Ext}^1_{\mathcal E}
(\mathcal I_2,\mathcal K_2)_{(t-2,q-3)}.
\tag{19}
$$

Changing a representative by a Q-image changes the lifted map by an actual ideal lift, so the class is well defined.

This identifies the precise failure of attempting to apply ideal prolongation directly to F_L. Its target is not yet an exterior-ideal map into M; the obstruction is the actual class z_L.

## The present socle estimate stops before this class

Equation (3) and the usual quotient Koszul-division argument give

$$
\boxed{\operatorname{Soc}_{E}(\mathcal C_2)^d=0\qquad(d\le q).}
\tag{20}
$$

For a socle relation v x=Q y(v) in degree d+1, the source degrees needed for uniqueness and Koszul division are d−3 and d−2. Equation (3) covers both exactly when d is at most q. The latter degree is below q, so the key exterior equality is literal, with no incoming eta boundary.

The derivative class z_L sits in degree q+1 and is killed by two-form actions. It is outside the proved range (20). Extending the same argument by one degree would require compound injection in physical degree q−1, which is the unresolved theorem. Thus (17) cannot be converted to z_L=0 by reusing (20).

There is a related obstruction to transporting the completed first determinant-layer proof to G_L. Its source physical degree is q, so its matrix-quotient step would need first-matrix cokernel socle control through q+1. The existing argument gives control only through q; extending it by that method would require first-matrix injection in physical degree q+1, where source and target dimensions rule out injectivity. The physical shift in (7) is therefore material.

## Star-only conditional closure

Let a be a highest vector with last carrier part ell at least two, in the exact block form

$$
\Omega=
\begin{pmatrix}0&s^{\mathsf T}\\-s&B\end{pmatrix},
\qquad
a=
\begin{pmatrix}0&b(s)^{\mathsf T}\\-b(s)&D(s)\end{pmatrix}.
$$

Then b has star degree ell−1, D has star degree ell, and highest-weight covariance gives

$$
\partial_{B_i}b=0.
\tag{21}
$$

**Proposition.** If the star balance defects H_{J_u;beta,gamma} vanish for every scalar carrier vector u and every pair of actual two-forms, then a=0.

By (11), every star derivative is a genuine ideal map. The ideal-prolongation theorem gives unique polynomial classes g_u such that

$$
\partial_{J_u\beta}a=\beta g_u,
\qquad
\deg_W g_u=q-3.
\tag{22}
$$

Take the b component and write c_j for the corresponding value at the j-th carrier basis vector. Transporting (21) through (22) gives

$$
\sum_jB_{ij}c_j=0.
\tag{23}
$$

This is an actual polynomial cohomological first-matrix kernel for the even B matrix, in physical degree q−3. That matrix is injective there: specialize B to an invertible scalar alternating matrix times a maximal-rank actual beta, then use the established beta injection and polynomial rank openness. Extra star coefficients do not change the injection. Thus every c_j is zero.

Every star derivative of b is consequently zero. Since b has positive homogeneous star degree ell−1, it is zero. The first block equation now gives BDB=0 in physical source degree q−1. The even second compound is injective in this degree, by the same scalar invertible specialization and the established beta-squared injection. Hence D=0 and a=0.

This proof needs balance only in star directions. It does not require balance in the B-entry directions, an iteration through all coefficients, or a formal inverse of the actual B matrix.

## What minimal coefficient degree adds

Suppose there is a nonzero polynomial source kernel, and let m be its smallest coefficient degree. Choose a highest vector a in that degree. For a star direction L, the denominator in (15), in degree (m−1,q−3), consists of maps whose generator values belong to

$$
(\mathcal K_2^{q-1})_{m-1}=0.
$$

Thus its extension class has a unique relation-map representative, and

$$
\boxed{
\mathfrak o_L(a)=0
\quad\Longleftrightarrow\quad
G_L=0
\quad\Longleftrightarrow\quad
H_{L;\beta,\gamma}=0\text{ for all }\beta,\gamma.
}
\tag{24}
$$

Together with the preceding proposition, this proves:

$$
\boxed{
\begin{gathered}
\text{Every nonzero minimal-coefficient highest kernel with }\ell\ge2\\
\text{has a nonzero star class }
z_{J_u}\in\operatorname{Ann}_{\mathcal C_2}(T)^{q+1}
\text{ for some }u.
\end{gathered}
}
\tag{25}
$$

For q at least eleven, the completed first-layer exclusion ensures that every hypothetical remaining minimal kernel has ell at least two. Thus (25) is a necessary obstruction for every such candidate, in arbitrary coefficient degree. It is not a proof that this annihilator is nonzero or that a source kernel exists.

## Why the raised-degree kernels cannot be declared zero

There is a uniform dimensional reason that the defects in (7) and (9) inhabit allowed kernel degrees. For any odd eta on W, the rank bounds and Frobenius duality give

$$
\begin{aligned}
\dim M^q&\ge\binom Nq-1-\binom N3,
&
\dim M^{q+4}&\le\binom N{q-1},\\
\dim M^{q+1}&\ge\binom N{q+1}-N-\binom N2,
&
\dim M^{q+5}&\le\binom N{q-2}.
\end{aligned}
\tag{26}
$$

For every q at least five, both source lower bounds exceed the corresponding target upper bounds. For the first pair,

$$
\binom Nq-\binom N{q-1}
=\frac4q\binom N{q-1}
\ge\frac4q\binom N4
=2\binom N3.
$$

For the second pair, retain only the first positive consecutive-binomial increment:

$$
\binom N{q+1}-\binom N{q-2}
\ge\frac6{q-1}\binom N{q-2}
\ge\frac6{q-1}\binom N3
>N+\binom N2.
$$

The last inequality follows by inserting N=2q+3. Hence every evaluated Omega has nonzero second-compound kernels on physical degrees q and q+1, independently of any proposed source kernel in degree q−1.

This does not prove that a derivative defect is nonzero. It shows that the full family cannot exclude such defects merely by asserting compound injection in their shifted physical degrees.

The completed result is the exact obstruction (18), its polynomial relation representative (24), and the star-only closure mechanism. The open step is proving that the actual derivative classes z_L vanish, or finding a further identity that removes those classes without assuming the desired compound injection.
