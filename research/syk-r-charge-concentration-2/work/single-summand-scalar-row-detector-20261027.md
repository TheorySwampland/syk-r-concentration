# Single-summand scalar row detector

Date: 2026-10-27. Author: Lacia research team.

Status: an exact scalar detector equation for the paired constant row, realized by one coefficient in a single Lefschetz irreducible summand. Its kernel is not determined. The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Coefficient and source

Let

\[
q=2s+3\ge5,\qquad n=3s+3,\qquad
z_i=e_if_i,\qquad L=\sum_i z_i,\qquad D=L^s,
\]

and choose the positive distinct-weight power coefficient

\[
A=\sum_i\lambda_i z_i,\qquad \alpha=A^{s+1},\qquad
\mu_i=\lambda_i^{-1}.
\tag{1}
\]

Write \(T_I=\mathbb C[z_i:i\in I]/(z_i^2)\), and let \(T=T_{[n]}\). This note restricts the source and its even companion to

\[
u\in T_s,\qquad t\in T_{s+1},\qquad
\alpha u=Dt.
\tag{2}
\]

The companion \(t\) is unique, since multiplication by \(L^s\) is injective in exterior degree \(2s+2\). The retained row is

\[
\Phi_\beta(u)=\alpha M(\beta u)-\beta t,
\qquad
M=(L^s:\Lambda^{2s+3}W\longrightarrow\Lambda^{4s+3}W)^{-1}.
\tag{3}
\]

The scalar source \(u=L^s\), \(t=A^{s+1}\) is always killed. The question here is whether a restricted actual coefficient detects every other paired source satisfying (2).

This is a restriction of the remaining problem. A general zero-primitive forced solution has \(\alpha u-\beta w=Dr\); it need not satisfy (2), and its source need not be paired. Neither reduction is assumed for the full forced branch.

## Single-summand positivity

The [compact-orbit positivity theorem](compact-orbit-forced-image-positivity-20261027.md#actual-image-theorem) allows

\[
\beta\in L^rP_L^{q-2r}W
\tag{4}
\]

for any one fixed Lefschetz summand, provided its compact conjugate satisfies

\[
\sigma\beta\in\mathbb C\beta+\rho(\mathfrak{sp}(W))\beta,
\qquad \sigma(e_i)=f_i,\quad\sigma(f_i)=-e_i.
\tag{5}
\]

Primitivity of \(\beta\) itself is unnecessary for that theorem. Its proof only uses the Casimir consequence \(\beta p=(\rho(g)\beta)p=0\) of \(\beta\rho(g)p=0\), since the eigenvalue of (4) is below that of \(P_L^{q+1}W\). The gradient characterization from the primitive-coefficient note is not needed. Combining different summands in (4) is not justified by this argument.

Let

\[
\mathsf J=\sum_i(f_i\partial_{e_i}-e_i\partial_{f_i}).
\]

A coefficient with real Darboux coordinates and \(\mathsf J^2\beta=-\beta\) satisfies

\[
\sigma\beta=\exp(\pi\mathsf J/2)\beta=\mathsf J\beta.
\tag{6}
\]

Thus real rotation-weight \(\pm1\) coefficients in any one summand (4) meet the positivity hypothesis. The row detector below uses the particular summand \(LP_L^{q-2}W\).

## Scalar local equation

Fix a singleton set \(S\) of size \(2s+1\), let \(U=S^c\), so \(|U|=s+2\), and let \(h_S\) be any singleton tensor supported on \(S\). The coefficient

\[
\beta_S=Lh_S=h_SL_U
\tag{7}
\]

is in \(LP_L^{q-2}W\), since a tensor with one generator on each of its singleton pairs is primitive. Define

\[
M_U=(L_U^s:(T_U)_1\longrightarrow(T_U)_{s+1})^{-1},\qquad
B_U=M_U(A_U^{s+1}).
\]

The inverse is central Lefschetz on \(s+2\) Boolean variables. Explicitly,

\[
B_U=\lambda_U\sum_{i\in U}
\left(\sum_{j\in U}\mu_j-(s+1)\mu_i\right)z_i,
\qquad \lambda_U=\prod_{i\in U}\lambda_i.
\tag{8}
\]

Indeed, the coefficient of \(L_U^sB_U\) on \(U\setminus\{h\}\) is \((s+1)!\lambda_{U\setminus\{h\}}\).

Since the source is paired, the row (3) for (7) has the singleton factor \(h_S\) and its neutral part has top Boolean degree \(s+2\). Self-transposition of \(M_U\) gives its scalar coefficient as

\[
\boxed{\qquad
d_U(u,t)=\operatorname{top}_U
L_U\bigl(u|_U B_U-t|_U\bigr).
\qquad}
\tag{9}
\]

In detail, the first row term has scalar coefficient \(\operatorname{top}_U A_U^{s+1}M_U(L_Uu|_U)\), which equals \(\operatorname{top}_U B_UL_Uu|_U\); the second is \(\operatorname{top}_U L_Ut|_U\).

## One actual coefficient

For each ordered set \(S=\{i_1<\cdots<i_{2s+1}\}\), choose

\[
h_S=\operatorname{Re}\left[
\prod_{a=1}^{s+1}(e_{i_a}-if_{i_a})
\prod_{a=s+2}^{2s+1}(e_{i_a}+if_{i_a})
\right],
\tag{10}
\]

with the exterior products in the displayed order. The complex tensor inside brackets has \(\mathsf J\)-eigenvalue \(i\); its real part is nonzero and satisfies \(\mathsf J^2h_S=-h_S\). Set

\[
\boxed{\qquad
\beta_*=L\sum_{|S|=2s+1}h_S.
\qquad}
\tag{11}
\]

This is one real coefficient in \(LP_L^{q-2}W\), and (6) holds for it. Different singleton supports in the row (3) have disjoint exterior output support. Each \(h_S\) is nonzero, so (9) proves

\[
\boxed{\qquad
\Phi_{\beta_*}(u)=0
\quad\Longleftrightarrow\quad
d_U(u,t)=0\text{ for every }|U|=s+2.
\qquad}
\tag{12}
\]

The equations therefore use the same actual coefficient in every row term. Formula (12) realizes the entire scalar detector; it does not prove its injection or any balancedness property of \(\beta_*+z\alpha\).

## Boolean operator identity

Define the algebra automorphism and the two operators

\[
R_\mu(z_I)=\mu_Iz_I,\qquad
L_\mu=\sum_i\mu_i z_i,\qquad
N_\mu=\sum_i\mu_i z_i\partial_i.
\tag{13}
\]

Here \(N_\mu(z_I)=(\sum_{i\in I}\mu_i)z_I\); Boolean lowering is only used to specify this diagonal operator. The scalar equations in (12) are exactly

\[
\boxed{\qquad
L_\mu R_\mu(t)
=L^2N_\mu u-(s-1)LL_\mu u
\quad\text{in }T_{s+2}.
\qquad}
\tag{14}
\]

To prove this, divide (9) by \(\lambda_U\). The companion term becomes the coefficient on \(U\) of \(L_\mu R_\mu(t)\). For a source monomial \(z_I\), \(|I|=s\), inside \(U\), the other term is

\[
u_I\left[2\sum_{i\in I}\mu_i
-(s-1)\sum_{i\in U\setminus I}\mu_i\right].
\]

The first sum is the coefficient contributed by \(L^2N_\mu u\), since the two missing generators occur in two orders. The second is the coefficient contributed by \(-(s-1)LL_\mu u\). This proves (14) coefficient by coefficient, uniformly in \(s\).

The unresolved paired scalar problem is consequently the joint system (2), (14), modulo \((u,t)=(L^s,A^{s+1})\).

## Missing direction and remaining gap

The high-singleton coefficient multiplicity in the unrestricted detector is \((T_U)_1\). Its primitive part is the sum-zero hyperplane, while the summand used here supplies the complementary scalar line \(\mathbb CL_U\). Testing only primitive coefficients forces the transpose defect \(u|_UB_U-t|_U\) to lie in \(\mathbb CL_U^{s+1}\). Testing only the scalar coefficient gives (9), which leaves a codimension-one condition on that defect. Neither family gives the full unrestricted detector. Their sum would combine two different Lefschetz coefficient summands and would lose the single-eigenvalue argument in (4)--(5).

There are two precise obstructions to immediate closure. First, applying \(R_\mu\) to (2) and using (14) yields

\[
L^{s+1}R_\mu(u)
=L^2L_\mu^{s-1}N_\mu u
-(s-1)LL_\mu^su.
\tag{15}
\]

Although every term is divisible by \(L\), cancellation would require injectivity of \(L:T_{2s}\to T_{2s+1}\). This fails for \(s\ge3\), including the range \(s\ge8\) of the existing full raw-linear reduction. Equation (15) therefore supplies no automatic lower-degree identity.

Second, the central Hermitian pairing on the odd companion \(b=M(\beta u)\) is indefinite on the whole \(\Lambda^qW\). On a Lefschetz component \(b=L^rh\), \(h\in P_L^{q-2r}W\),

\[
\operatorname{top}_W(D b\sigma b)
=\operatorname{top}_W(L^{s+2r}h\sigma h)
\]

has sign \((-1)^{s+1-r}\) times a positive norm factor. Adjacent components have opposite signs. The primitive-image positivity theorem does not make this central form definite, and (6) does not force \(M(\beta u)\) into one Lefschetz summand.

No proof that (2), (14) have only the scalar solution is given here. Even that conclusion would first settle this paired constant-row restriction; it would not by itself eliminate the general zero-primitive forced branch or establish RC.
