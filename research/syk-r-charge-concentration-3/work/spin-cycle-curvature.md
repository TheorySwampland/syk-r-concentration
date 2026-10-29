# The exact cycle Green formula and primitive curvature

Date: 2026-10-28. Status: frozen at the proved ordered curvature expansion, full edge Green factorization, actual signed-Gram identity, and faithful all-word observation on the stated full-cycle open. These results do not yet exclude an actual edge radical. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full. This is a distinct continuation of the frozen [cycle contraction](spin-cycle-lift.md). Keep its actual odd-cycle net, $q=2h+1$, and its even body
$V=\Lambda^{n-2}Z$, $W_0=\Lambda^nZ$, $V'=\Lambda^{n+2}Z$,
where $n=2h+2$. No edge form is treated as a unit of the exterior algebra.

## The exact two-form defect

Fix one nondegenerate reference form L in the fixed body three-space, independently of the edge labels, and put

$$
M=L^2:V\xrightarrow{\sim}V',\qquad
\Pi=1-LM^{-1}L:W_0\to P_L^n.
$$

For each actual edge form $\ell_a$, define

$$
U_a=M^{-1}L\ell_a:V\to V,\qquad
H_{ab}=M^{-1}\ell_a\Pi\ell_b:V\to V.
\tag{1}
$$

Then

$$
\boxed{
M^{-1}\ell_a\ell_b=U_aU_b+H_{ab},\qquad
[U_a,U_b]=H_{ba}-H_{ab}.}
\tag{2}
$$

Indeed $U_aU_b=M^{-1}\ell_a(LM^{-1}L)\ell_b$; subtract it from the first expression. The second identity follows because the original two-form multiplications commute.

Every defect has the literal primitive factorization

$$
H_{ab}=A_aB_b,\qquad
A_a=M^{-1}\ell_a|_{P_L^n},\qquad
B_b=\Pi\ell_b|_V.
\tag{3}
$$

Thus (2) identifies the actual failure of multiplicative localization. It is not a freely assigned commutator. Since $A_L=B_L=0$, these factors depend only on the two directions transverse to the chosen L in the fixed body three-space.

## The ordered actual matching-gradient matrix

Temporarily let $z_0,\ldots,z_{q-1}$ be commuting formal edge variables. Let $K^{\rm cyc}(z)$ be the literal corrected matrix

$$
\Lambda^2\Omega(z)-\Omega(z)c_{\Omega(z)}/h
$$

on the full skew source, and let $\alpha^{\rm cyc}(z)$ be its actual Pfaffian-gradient matrix. They satisfy the polynomial identity

$$
K^{\rm cyc}(z)\alpha^{\rm cyc}(z)=0.
\tag{4}
$$

The corrected matrix is homogeneous quadratic. Each nonzero entry of $\alpha^{\rm cyc}$ is a signed single matching monomial of degree $h-1$. To see the latter, deleting the Pfaffian vertex and the two derivative vertices leaves three paths in the odd cycle. A perfect matching exists exactly when the three cyclic gaps are odd, and is then unique. This retains the actual sparse net and all its fixed volume signs.

Choose the fixed edge order $0<1<\cdots<q-1$. For a commuting monomial define its ordered substitution

$$
\mathsf Q(z_0^{m_0}\cdots z_{q-1}^{m_{q-1}})
=U_0^{m_0}\cdots U_{q-1}^{m_{q-1}},
\tag{5}
$$

and extend this linearly to polynomial matrices. Set

$$
G=\mathsf Q(\alpha^{\rm cyc}):V^{\oplus q}\to
V^{\oplus\binom q2},\qquad E=P_EG,
\tag{6}
$$

where $P_E$ selects the q forward-oriented edge source coordinates. This G is an auxiliary, explicitly ordered source section on the critical degree. It is not the actual incoming gradient map from body degree two, and is not claimed to lie in the corrected kernel.

The edge block E is invertible on a nonempty full-cycle open. At $\ell_a=L$ for all a, every $U_a=1$. The matrix E is then the cyclic matching-incidence matrix: its $(a,i)$ entry is one if edge a belongs to the alternating matching for $P_i$, and zero otherwise. Its Fourier factors are a cyclic shift times $1+\zeta^2+\cdots+\zeta^{2h-2}$, so its determinant is $\pm h$. Tensoring with V preserves invertibility. Thus its actual determinant is a nonzero rational function of the edge coefficients.

Intersect this open with the actual nonedge-block open in the cycle contraction. The common-edge point witnesses both nonzero determinant polynomials in the full coefficient space. No assertion that this intersection meets a further constrained chord subfamily is made without an additional witness.

## A finite curvature formula for the full residual

Normalize the true body corrected map by M on its target:

$$
\widehat K=(1\otimes M^{-1})\mathcal K.
$$

Write the actual formal quadratic entries as

$$
K^{\rm cyc}_{AB}(z)=\sum_{a\le b}k_{AB}^{ab}z_az_b.
$$

For a nonzero gradient entry write
$\alpha^{\rm cyc}_{Bi}(z)=\sigma_{Bi}z^{m(B,i)}$,
where $\sigma_{Bi}$ is its fixed sign and $|m(B,i)|=h-1$. Zero entries are omitted. Define

$$
R=\widehat K G.
$$

Equations (2) and (4) give the exact formula

$$
\boxed{
\begin{aligned}
R_{Ai}=\sum_{B,a\le b}k_{AB}^{ab}\sigma_{Bi}\bigl[&
H_{ab}\,U^{m(B,i)}\\
&+U_aU_bU^{m(B,i)}
-U^{m(B,i)+e_a+e_b}\bigr].
\end{aligned}}
\tag{7}
$$

The notation $U^m$ always means the fixed order (5). This identity follows by adding and subtracting the normally ordered degree-$h+1$ monomial. The sum of those normally ordered monomials is exactly zero by the actual polynomial identity (4). No commutativity of the U operators is used.

The last two terms of each bracket have a fully explicit commutator expansion. Bubble-sort the two prefixed letters through the already ordered word $U^m$. At each adjacent interchange use

$$
U_aU_b-U_bU_a=H_{ba}-H_{ab}.
\tag{8}
$$

Retain the prefix and suffix in exactly the order at that step. There are at most $2(h-1)$ such interchanges per bracket. Telescoping the chosen sorting path is an exact operator identity; it leaves no remainder.

Consequently every term in R has exactly one actual primitive defect surrounded by ordered words:

$$
\boxed{R=\sum_\nu C_\nu\,\mathcal U_\nu^{\rm left}
A_{a_\nu}B_{b_\nu}\,\mathcal U_\nu^{\rm right},
\qquad
|\mathcal U_\nu^{\rm left}|+|\mathcal U_\nu^{\rm right}|=h-1.}
\tag{9}
$$

Here $C_\nu$ denotes only the fixed external matrix coefficient and matching sign supplied by (7)–(8). In particular, (9) factors through a finite direct sum of copies of the actual middle primitive space $P_L^n$. Its paths, coefficients, and operator order are determined by the original cycle and the selected sorting convention.

## The full edge Green operator

Split the normalized corrected matrix into its actual edge and nonedge blocks:

$$
\widehat K=
\begin{pmatrix}\widehat A&\widehat B\\
\widehat C&\widehat D\end{pmatrix},\qquad
\widehat D\text{ invertible on the stated open}.
$$

The trace correction is confined to the edge block, so this is the same nonedge inverse used by the ordinary compound. Define the actual Green row

$$
\mathcal G=P_E-\widehat B\widehat D^{-1}P_N.
\tag{10}
$$

There is an exact all-order formula for the complete corrected edge Schur complement:

$$
\boxed{
\widehat K_E
=\left(\widehat A-\widehat B\widehat D^{-1}\widehat C\right)
=\mathcal G R E^{-1}.}
\tag{11}
$$

Indeed, if $G_N=P_NG$, then
$R_E=\widehat A E+\widehat B G_N$
and
$R_N=\widehat C E+\widehat D G_N$.
Subtracting $\widehat B\widehat D^{-1}R_N$ cancels the entire nonedge candidate source and gives (11). This is the true source repair, not a commutative inverse identity.

Combining (7)–(11), the full edge curvature is a finite sum of actual primitive insertions, propagated through the exact nonedge Green operator and the exact ordered edge-source change. Every inverse has a specified domain, target, and order. Neither $\widehat D^{-1}$ nor $E^{-1}$ is expanded or replaced by commuting rational functions.

Restoring M on the q edge targets gives the requested discrepancy:

$$
\boxed{
S_{\rm cyc}-\frac1h f_Ec_E
=M^{\oplus q}\,\mathcal G R E^{-1}.}
\tag{12}
$$

Setting all primitive defects to zero formally reproduces the scalar fraction-field identity. Equation (12) supplies the complete actual correction rather than importing that scalar conclusion into the exterior body.

## Source control and the remaining trace equation

The incoming body map is still the actual matching-product Jacobian
$J_P(B):U\otimes\mathcal B_2\to V^{\oplus q}$
from the cycle contraction. The auxiliary E in (6) does not replace that image. The identities
$K_EJ_P(B)=0$
and $c_EJ_P(B)=hP^{\mathsf T}$
remain unchanged.

For a corrected lift with edge source a and scalar $\chi$, (12) gives the exact equation

$$
\mathcal G R E^{-1}a=-(M^{-1})^{\oplus q}f_E\chi.
\tag{13}
$$

For an ordinary-compound zero source the equation is instead

$$
\mathcal G R E^{-1}a
=-\frac1h(M^{-1})^{\oplus q}f_Ec_Ea.
\tag{14}
$$

Thus the trace-free part has the actual Green-kernel condition
$\mathcal G R E^{-1}a=0$ together with $c_Ea=0$;
the traceful part retains the right side of (14). The literal scalar remainder and lift pairing from the preceding note continue to use these same repaired sources.

## The signed Gram form retains the nonedge correction

There is an exact Gram expression, but its full weight must be retained. Choose real coefficients in the compact real body three-space fixed by the antiunitary $\tau$ of [the metric note](spin-compound-metric.md), and choose L there as well. The same nonempty full-cycle opens have real points near their coincident-L witness. On each fixed body channel use the actual forms

$$
\mathfrak b_V(u,v)=\int_ZL^2u\,\tau v,
\qquad
\mathfrak b_P(p,p')=\int_Zp\,\tau p'.
$$

The second form is definite on the middle primitive multiplicity of that channel, with the sign proved in [the channel-signature note](spin-compound-channel-spectrum.md). The source form need not be definite. Write $\sharp$ for adjoint in these actual forms. Exterior multiplication and the real coefficients give
$\widehat K^\sharp=\widehat K$
and $\widehat D^\sharp=\widehat D$.

Use the explicit direct-sum factorization supplied by (9):

$$
R=\mathsf A\mathsf B,
\qquad
\mathsf A:\mathcal P\to V^{\oplus\binom q2},\quad
\mathsf B:V^{\oplus q}\to\mathcal P,
\tag{15}
$$

where $\mathcal P$ is the indicated finite direct sum of copies of $P_L^n$. Put

$$
\mathsf A_N=P_N\mathsf A,\qquad
\mathsf C=\mathsf A^\sharp G,\qquad
\mathsf H=\mathsf A_N^\sharp\widehat D^{-1}\mathsf A_N,
\qquad
\mathsf F=\begin{pmatrix}\mathsf B\\\mathsf C\end{pmatrix}.
\tag{16}
$$

The exact Green identity is

$$
E^\sharp\widehat K_EE
=G^\sharp\widehat KG-R_N^\sharp\widehat D^{-1}R_N.
\tag{17}
$$

It follows by expanding the two blocks of G; the cross terms and the complete nonedge candidate-source form cancel. Since $G^\sharp\widehat KG=\mathsf C^\sharp\mathsf B$ is selfadjoint, it equals $\mathsf B^\sharp\mathsf C$. Therefore

$$
\boxed{
E^\sharp\widehat K_EE
=\mathsf F^\sharp
\begin{pmatrix}
-\mathsf H&\tfrac12I\\
\tfrac12I&0
\end{pmatrix}
\mathsf F.}
\tag{18}
$$

This is an actual signed-Gram factorization through the middle primitive space. Its weight includes $\widehat D^{-1}$ exactly. Equivalently, the corrected second observation is $\mathsf C-\mathsf H\mathsf B$; it is $\mathsf A^\sharp$ applied to the fully repaired source, not the unrepaired G.

Even when $\mathfrak b_P$ is definite, the ambient weight in (18) is not a positive matrix. In fact it is congruent to the neutral off-diagonal form:

$$
\begin{pmatrix}I&0\\-\mathsf H&I\end{pmatrix}^{\sharp}
\begin{pmatrix}0&\tfrac12I\\\tfrac12I&0\end{pmatrix}
\begin{pmatrix}I&0\\-\mathsf H&I\end{pmatrix}
=
\begin{pmatrix}-\mathsf H&\tfrac12I\\\tfrac12I&0\end{pmatrix}.
\tag{19}
$$

Thus it has equal positive and negative indices. This does not determine the sign or radical after restriction to the actual image of $\mathsf F$. In particular, channelwise definiteness of the middle primitive form alone does not control the cancellation between the two observations. The identity also has its algebraic bilinear-transpose version at complex edge coefficients; no positivity is then inferred.

## The actual all-word observation has no closed invisible subspace

There is one useful whole-body control statement. Assume the edge forms span the fixed ternary body space, as they do on the arrangement open. If a subspace $W\subseteq V$ is invariant under every $U_a$ and is killed by every $B_a$, then

$$
\boxed{W=0.}
\tag{20}
$$

Indeed, (2)–(3) make the $U_a$ commute on W. A nonzero finite-dimensional W would therefore contain a common eigenvector w. Choose a basis $L,\beta_1,\beta_2$ of the fixed body three-space and take the same linear combinations of the U and B operators. Since $B_{\beta_i}w=0$, the exact decomposition into the L image and middle primitive part gives

$$
\beta_iw=LU_{\beta_i}w=\mu_iLw,
\qquad i=1,2.
$$

Thus both $\beta_i-\mu_iL$ kill w. These are independent two-forms in the fixed ternary space. Its discriminant quadratic is nondegenerate, so their two-dimensional span contains a nondegenerate symplectic form: a two-dimensional subspace cannot be totally isotropic for a nondegenerate ternary quadratic. Wedge multiplication by such a form is injective on $\Lambda^{n-2}Z$, contradicting $w\ne0$. This proves (20) without a positive-pairing assumption.

Equivalently, the family of all actual observations

$$
B_aU_{i_1}\cdots U_{i_m},\qquad m\ge0,
\tag{21}
$$

is jointly injective. On one fixed Sp(E) multiplicity space of dimension d, words of length at most $d-1$ already suffice. If they killed a nonzero vector, its successive word spans would either stabilize inside the common detector kernel or fill that d-dimensional space; both alternatives contradict (20). All operators preserve the fixed Sp(E) factor, so d is the multiplicity dimension, not the dimension of the entire exterior representation.

This statement does not show that the particular right words of length at most $h-1$ in (9) already suffice, nor that their fixed external coefficients remain injective after the Green row and the incoming quotient. An invariant source-control theorem would supply additional information, but no such invariance is assumed here.

The factorization (12) therefore leaves precise rank obligations: the finite primitive detectors must control the relevant source modulo $\operatorname{im}J_P(B)$, the actual Green row must retain their required image, and the traceful equation (14) must exclude the surviving scalar class. The primitive form can be indefinite, so no positive Gram conclusion is inferred from (9). In particular no full even-sector radical exclusion or quartic raw-kernel bound is asserted.

No finite physical instance, numerical rank calculation, generic-matrix replacement, RESULT edit, or commit was used.
