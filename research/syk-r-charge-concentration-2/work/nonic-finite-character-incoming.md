# Finite-character incoming injection

Status: proved analytically. In the full space of \(G\)-invariant nine-forms for the elementary abelian group \(G\cong(\mathbb Z/2)^{11}\) specified below, multiplication
\[
C:\Lambda^2V\longrightarrow\Lambda^{11}V
\]
has generic rank \(\binom{31}{2}=465\). An explicit coefficient attaining this rank is a product of three disjoint Fano cubics. No wall-rank assertion is made for that particular coefficient.

## Finite group

Write
\[
V=W_1\oplus W_2\oplus W_3\oplus W_4\oplus S,
\qquad \dim W_i=7,\quad\dim S=3.
\]
Label the seven coordinates of each \(W_i\) by the nonzero elements \(a\in\mathbb F_2^3\).

* In \(W_1,W_2\), retain the full \(\mathbb F_2^3\) character label.
* In \(W_3,W_4\), project the labels to \(\mathbb F_2^2\) by dropping one coordinate. This leaves one neutral variable and two variables in each of the three nonzero characters.
* In \(S\), two coordinates have the nontrivial character of an additional \(\mathbb F_2\), while the third coordinate is neutral.

The acting sign group has rank \(3+3+2+2+1=11\). All statements concern the full linear space
\[
\mathcal C=(\Lambda^9V)^G
\]
of invariant physical nine-forms.

## Local Fano cubic

On one seven-dimensional block, let \(e_a\), \(a\in\mathbb F_2^3\setminus\{0\}\), denote the exterior generators. Fix any ordering of the seven labels. The seven Fano lines are the unordered triples
\[
\ell=\{a,b,a+b\}
\]
of distinct nonzero labels. Choose a nonzero scalar \(c_\ell\) for every line and define
\[
\phi=\sum_{\ell=\{a<b<c\}}c_\ell e_ae_be_c.
\]
Every monomial has total character zero, so \(\phi\) is invariant under the full local sign group and under every quotient of that group. In particular, the same construction is invariant in all four blocks of the specified family.

With the usual binary labels \(1,\ldots,7\), the all-one choice is
\[
\phi=e_1e_2e_3+e_1e_4e_5+e_1e_6e_7
+e_2e_4e_6+e_2e_5e_7+e_3e_4e_7+e_3e_5e_6.
\]

### Degree-two invertibility

For every nonzero character \(v\in\mathbb F_2^3\), the degree-two weight space has three basis monomials. Their unordered coordinate pairs are
\[
P_1,P_2,P_3,\qquad P_j=\{a,a+v\}.
\]
These three disjoint pairs partition the six nonzero labels other than \(v\).

The determinant character of the seven-dimensional representation is zero, since the sum of all seven nonzero labels is zero. Therefore the exterior product pairing identifies the degree-five weight-\(v\) space with the dual of the degree-two weight-\(v\) space.

Under this pairing, multiplication by \(\phi\) corresponds to
\[
B_\phi(\alpha,\beta)=\operatorname{top}(\phi\alpha\beta).
\]
This form is symmetric because \(\alpha,\beta\) have even degree. In the three-pair basis its matrix is
\[
\begin{pmatrix}
0 & a & b\\
a & 0 & c\\
b & c & 0
\end{pmatrix},
\]
where \(a,b,c\) are nonzero signed line coefficients.

Indeed, a diagonal entry is zero because the same pair is repeated. Two distinct pairs are disjoint, and the complementary three labels are the remaining pair together with \(v\). They form a Fano line, because the remaining pair has character \(v\). The corresponding off-diagonal entry is therefore nonzero.

The determinant is \(2abc\), which is nonzero over every field of characteristic different from two. The seven nonzero characters exhaust \(\Lambda^2W\), so
\[
\phi:\Lambda^2W\overset{\sim}{\longrightarrow}\Lambda^5W.
\]
For the all-one line coefficients, each of the seven character blocks has determinant \(\pm2\), and the full determinant has absolute value \(2^7\).

### Lower-degree injection

Multiplication by \(\phi\) is also injective in degree one. If \(\phi\alpha=0\) for some \(\alpha\in W\), then
\[
\phi(\alpha\beta)=0
\]
for every \(\beta\in W\). Degree-two injectivity forces \(\alpha\beta=0\) for every \(\beta\), hence \(\alpha=0\). Degree-zero injectivity is immediate from \(\phi\ne0\).

Thus the three maps
\[
\phi:\Lambda^dW\longrightarrow\Lambda^{d+3}W,\qquad d=0,1,2,
\]
are all injective.

## Global witness

Let \(\phi_i\) be the all-one Fano cubic in \(W_i\), and set
\[
C_0=\phi_1\phi_2\phi_3.
\]
This is an actual invariant nine-form. It contains \(7^3=343\) exterior monomials, with no cancellation between different triples of local lines.

Put \(U=W_4\oplus S\), of dimension ten. The domain decomposes by block multidegree:
\[
\Lambda^2V
=\bigoplus_{d_1+d_2+d_3+d_U=2}
\Lambda^{d_1}W_1\otimes
\Lambda^{d_2}W_2\otimes
\Lambda^{d_3}W_3\otimes
\Lambda^{d_U}U.
\]
On each summand, multiplication by \(C_0\), up to the exterior tensor sign, is the tensor product
\[
\mu_{\phi_1,d_1}\otimes
\mu_{\phi_2,d_2}\otimes
\mu_{\phi_3,d_3}\otimes
\operatorname{id}_{\Lambda^{d_U}U}.
\]
Each \(d_i\le2\), so every local factor is injective. Distinct source multidegrees map to distinct target multidegrees, shifted by \((3,3,3,0)\). Consequently no cancellation between summands is possible, and
\[
\boxed{\operatorname{rank}(C_0:\Lambda^2V\to\Lambda^{11}V)=465.}
\]

## Generic consequence

The matrix of incoming multiplication depends linearly on \(C\in\mathcal C\). Since it has full column rank at \(C_0\), some \(465\times465\) minor is a nonzero polynomial on \(\mathcal C\). Its nonvanishing set is a nonempty Zariski-open subset. As \(\mathcal C\) is a linear space, this open subset is dense.

Thus a generic invariant coefficient has incoming rank \(465\), simultaneously in every character sector. No separate intersection or normalizer argument is required for the incoming map, because the explicit coefficient already proves injection on the entire domain.

The witness has deliberately simple support. Its incoming injection supplies the generic boundary dimension; it does not establish a favorable wall kernel for \(C_0\) itself.

## Character normalizer

A sufficient subgroup of the coordinate-permutation normalizer is
\[
N=
\bigl(\operatorname{GL}_3(\mathbb F_2)\wr S_2\bigr)
\times
\bigl(\operatorname{GL}_2(\mathbb F_2)\wr S_2\bigr).
\]
The first factor acts on the two full-character blocks. The second acts on the two projected-character blocks: write their labels as \((c,s)\), with \(c\in\mathbb F_2^2\), and use \((c,s)\mapsto(Ac,s)\). This fixes the unique neutral coordinate and permutes the three nonzero character pairs. The two symmetric groups interchange blocks of the same type.

The normalizer is transitive on the characters with each fixed triple
\[
(a,b,e)\in\{0,1,2\}\times\{0,1,2\}\times\{0,1\},
\]
where \(a\) counts nonzero full-block characters, \(b\) counts nonzero projected-block characters, and \(e\) is the spectator character. Thus there are eighteen canonical character types, with orbit sizes
\[
\binom2a7^a\binom2b3^b.
\]

The total coordinate character is zero. Therefore every element of \(G\) has determinant one. Since every character has order two, the perfect pairing
\[
E^{11}_\chi\times E^{20}_\chi\longrightarrow E^{31}
\]
pairs each character sector with itself. For an invariant nine-form \(C\), the central wall matrix in that sector represents
\[
B_C(u,v)=\operatorname{top}(Cuv),
\]
which is alternating because \(u,v\) both have degree eleven.

If \(g\in N\), then
\[
B_{gC}(gu,gv)=\det(g)\,B_C(u,v).
\]
The determinant sign, including the negative sign from interchanging two seven-dimensional blocks, does not affect rank or parity. The normalizer need not fix the displayed Fano cubic: it preserves the full invariant coefficient space \(\mathcal C\), which is sufficient to transport nonempty rank opens. Such transport establishes generic simultaneous conditions after finite intersection; it does not assert that one fixed coefficient attains every transported rank.

Finally, the incoming image in character \(\chi\) lies in the radical of \(B_C\), since \(C^2=0\). If its rank is \(r_\chi\) and \(n_\chi=\dim E^{11}_\chi\), the induced alternating form on the quotient by incoming boundaries gives
\[
\dim\ker(C:E^{11}_\chi\to E^{20}_\chi)
\ge r_\chi+\bigl((n_\chi-r_\chi)\bmod2\bigr).
\]
At a generic coefficient, the incoming-injection proof gives \(r_\chi=\dim E^2_\chi\). All alternating-form and determinant arguments here use coefficient characteristic different from two; the \(\mathbb F_2\) notation describes character labels only.
