# A correlated second normal-test family

Date: 2026-10-28. Status: the nonzero correlated raw family, its eta transfer, exact first-normal pairing, and actual adjoint blind-source criterion below are proved. The criterion has not been shown to detect the whole first ideal layer.

The unit [entry](../ENTRY.md) was reread in full. The input source is the full ideal-multiple raw kernel from [the adjacent primitive theorem](spin-compound-adjacent-primitive.md). The [entrywise annihilator obstruction](pfaffian-normal-annihilator-obstruction.md) remains unchanged: the present construction imposes a correlated cubic matrix equation instead of requiring each coefficient to be annihilated by three body forms.

## The nonzero primitive coefficient space

Let q=2h+1 be odd and at least nine, put r=h+1, and let

$$
W=Z\oplus\mathbb Cz,\qquad
\dim Z=4r=2q+2,\qquad
\mathcal L=(B_+,B_0,B_-).
$$

Let Omega be an actual height-three framed ternary net with entries in this fixed body space. Work on the common generic-net and eta opens already retained.

The primitive coefficient space is

$$
P3\subset\Lambda^{q-2}Z,
\qquad
\mathcal L^4P3=0.
\tag{1}
$$

It is the three-contraction space of the middle body socle. The full body decomposition gives two channels:

$$
\begin{array}{c|c|c|c}
\operatorname{Sp}(E_0)\text{ type}&
\operatorname{Sp}_4\text{ type}&
\text{bottom H type}&
\text{first S-relation degree}\\ \hline
(2^{r-2},1)&(2,1)&H&2\\
(2^{r-3},1^3)&(3,0)&\operatorname{Sym}^3H&1.
\end{array}
\tag{2}
$$

Both bottoms have physical degree q−2 and both tops have physical degree q+4. The first channel has relative level dimensions 2,6,6,2. Its level one is the free space S_1 tensor H. The second channel has level dimensions 4,6,6,4 and has an actual relation already at level one.

These are the actual modules from [the body presentation](spin-body-decomposition.md). In particular L cubed does not kill P3. That distinction is essential.

## The correlated cubic kernel

For a matrix X with entries in P3 define

$$
L_\Omega(X)=\Omega X+X^{\mathsf T}\Omega,
\qquad
\mathscr C_\Omega(X)=Q_0L_\Omega(X),
\qquad Q_0b=\Omega b\Omega.
$$

Thus

$$
\boxed{
\mathscr C_\Omega(X)
=\Omega^2X\Omega+\Omega X^{\mathsf T}\Omega^2.
}
\tag{3}
$$

The proposed raw dual family is

$$
\boxed{
\mathcal B_3=
L_\Omega\bigl(\ker\mathscr C_\Omega\bigr)
\subset
\ker\left[
Q_0:\Lambda^2U\otimes\Lambda^qZ
\to\Lambda^2U^*\otimes\Lambda^{q+4}Z
\right].
}
\tag{4}
$$

All products in (3) use the same actual Omega. A vector in (4) can be nonzero because (3) permits cancellations between its auxiliary terms. No entrywise common triple-annihilator is imposed.

Both channels in (2) are retained in (3)--(4). A kernel of L_Omega itself contributes zero to (4); it is not counted as a dual vector.

## A uniform nonzero family in the (2,1) channel

On the retained height-three net open the maximal Pfaffian coordinates P_i are linearly independent. The scalar congruence derivative identity is

$$
DP\bigl(\Omega X+X^{\mathsf T}\Omega\bigr)
=(\operatorname{tr}X)P-XP.
\tag{5}
$$

For a constant scalar matrix X, if L_Omega(X)=0, equation (5) and independence of the P_i imply

$$
X=(\operatorname{tr}X)I.
$$

Taking the trace gives (q−1) tr X equal to zero, hence X=0.

The (2,1) body's level one is free S_1 tensor H. Therefore the same argument applies separately to each bottom H coefficient and proves

$$
L_\Omega:
\operatorname{Mat}(U)\otimes H
\hookrightarrow
\Lambda^2U^*\otimes(S_1\otimes H)
\tag{6}
$$

on its actual multiplicity space.

The domain of the correlated cubic map in this channel has dimension 2q squared. Its target is Lambda squared U dual tensor the top H, of dimension q(q−1). Thus

$$
\dim\ker\mathscr C_\Omega\ge 2q^2-q(q-1)=q(q+1).
$$

By (6), these vectors give distinct nonzero raw duals. Restoring the complete symplectic multiplicity gives

$$
\boxed{
\dim(\mathcal B_3)_{(2,1)}
\ge q(q+1)\,
\dim V_{\operatorname{Sp}(E_0)}(2^{r-2},1).
}
\tag{7}
$$

This is a dimension-forced correlated raw family for the actual net. It is not a finite matrix-rank calculation, a surjectivity assertion for the cubic map, or a statement that this family exhausts the raw dual kernel.

For the (3,0) channel, the first-level Cartan relation remains in the definitions (3)--(4). Equation (6) is not asserted there.

## General eta transfer for raw normal tests

Let

$$
\mathcal R=
\ker\left[
Q_0:\Lambda^2U\otimes\Lambda^qW
\to\Lambda^2U^*\otimes\Lambda^{q+4}W
\right]
$$

be the complete raw dual kernel, and let

$$
\mathcal P=\Lambda^2U\otimes P1^-
\subset\mathcal R
$$

be the old standard raw family. The strong cubic detector makes the actual map

$$
\eta:\mathcal P\longrightarrow
\Lambda^2U\otimes\Lambda^{2q}W
$$

onto. Therefore every b in R has a correction rho in P satisfying

$$
\eta\rho=\eta b,\qquad
\widehat b=b-\rho,\qquad
\eta\widehat b=0,\qquad Q_0\widehat b=0.
\tag{8}
$$

Different choices of rho differ by

$$
\mathcal P_\eta=\mathcal P\cap\ker\eta.
$$

This gives the exact raw sequence

$$
0\longrightarrow\mathcal P_\eta
\longrightarrow\mathcal R\cap\ker\eta
\longrightarrow\mathcal R/\mathcal P
\longrightarrow0.
\tag{9}
$$

The general correction construction is also recorded in [the higher-family analysis](pfaffian-higher-normal-family.md). Here its effect on actual normal pairings is decisive.

Every remaining source a belongs to the full ideal generated by the three body forms. For a normal direction D xi,

$$
Q_1a=\xi(Da\Omega+\Omega aD)
$$

has at least two body factors. Since L squared kills P1, its literal pairing with every rho in P is zero. Hence

$$
\boxed{
\langle\widehat b,Q_1a\rangle
=\langle b,Q_1a\rangle.
}
\tag{10}
$$

Thus the entire raw family B3 in (4) can be used for actual cohomological normal tests after correction, without restricting its coefficient X to eta cycles. In particular the condition eta X equal to zero is neither assumed nor needed.

Equivalently, every first-normal cohomological relation on the remaining source,

$$
\eta a_1=0,\qquad
Q_0a_1+Q_1a=\eta\gamma_1,
$$

has gamma_1 equal to zero. Pairing against the full raw standard family kills both terms on the left, and the strong cubic detector kills the primitive. This does not make a raw solution a_1 eta-closed: the actual cycle-lifting condition remains.

## Incoming eta constants do not erase the corrected raw family

On the same open,

$$
\boxed{\mathcal R\cap\eta(\Lambda^2U)=0.}
\tag{11}
$$

Indeed, if eta C is a raw dual cycle for a constant alternating auxiliary matrix C, then eta Q_0C=0. Generic eta multiplication is injective on exterior degree four, so Q_0C=0 literally.

The invariant body's S-degree-two part has no relation. Thus this is the scalar polynomial identity

$$
\Lambda^2\Omega(x)\,C=0.
$$

At a generic scalar point x, the height-three net has rank q−1 and its compound kernel is P(x) wedge U. Hence P(x) wedge C is zero. The Pfaffian values span U, by independence of their coordinate polynomials, so every vector wedges C to zero. Since two is below q, C=0.

Consequently the eta-closed raw duals in (9) inject into actual degree-q eta cohomology. There is no incoming constant eta boundary hidden in that injection.

The symplectic body types of B3 are those in (2), distinct from the type (2 to the r−1,1) of P1. Therefore B3 intersects P trivially. Its eta-corrected classes give an injective copy of B3 modulo the old subspace P_eta. In particular the lower bound (7) is a genuine new cohomological dual dimension modulo that old family. It is still not a normal-rank bound.

## The exact first-normal pairing through X

Let a be a literal even eta-closed ordinary-compound source, and let b_X=L_Omega(X) belong to B3. Use the half-trace alternating pairing

$$
\langle b,y\rangle
=\frac12\operatorname{top}_W\operatorname{tr}(b^{\mathsf T}y).
$$

For any actual normal direction D xi, direct transpose and cyclic trace give

$$
\boxed{
\langle\widehat b_X,Q_1a\rangle
=
-\operatorname{top}_W
\left[
\xi\,\operatorname{tr}
X^{\mathsf T}
\bigl(\Omega Da\Omega+\Omega^2aD\bigr)
\right].
}
\tag{12}
$$

Equation (10) justifies replacing the corrected vector by the raw one in this formula. It retains the actual correlated cubic condition on X.

The family B3 is entirely nonspectator. Hence a normal xi in Lambda squared Z has zero pairing in (12) for dimension reasons. For a spectator normal xi=zv, choose the top convention top_W(z alpha)=top_Z(alpha). Moving v past the odd X gives

$$
\boxed{
\langle\widehat b_X,Q_1a\rangle
=
\operatorname{top}_Z
\operatorname{tr}
\left[
X^{\mathsf T}v
\bigl(\Omega Da\Omega+\Omega^2aD\bigr)
\right].
}
\tag{13}
$$

Thus this family tests the full space of independent spectator normal entries. It is not asserted to test the nonspectator normal rows.

If a is an entrywise L-squared multiple, the product in (12) contains four body-form factors against X. Equation (1) kills it. Therefore

$$
\boxed{
K_0\cap
\bigl(\Lambda^2U\otimes\mathcal L^2\Lambda^{q-5}Z\bigr)
\quad\text{is blind to this family.}
}
\tag{14}
$$

The new family may therefore observe L modulo L squared. No equality of its blind source with (14) has yet been proved.

## An exact adjoint criterion for the raw blind source

Let P3_top denote the direct sum of the actual tops of the two channels (2), in degree q+4. Top-wedge duality pairs P3 with P3_top perfectly. Write pi_top for the corresponding body projection, defined equivalently by its pairings with all elements of P3.

Regard the correlated map as

$$
\mathscr C_\Omega:
\operatorname{Mat}(U)\otimes P3
\longrightarrow
\Lambda^2U^*\otimes P3_{\mathrm{top}}.
$$

With the full trace pairing on the matrix source and the half-trace pairing on the alternating target, its actual transpose is

$$
\boxed{
\mathscr C_\Omega^*(c)=\Omega^2c\Omega,
\qquad
c\in\Lambda^2U\otimes P3.
}
\tag{15}
$$

The sign in (15) uses the odd exterior degrees of X and c. Explicitly,

$$
\frac12\operatorname{top}_Z
\operatorname{tr}\bigl(c^{\mathsf T}\mathscr C_\Omega(X)\bigr)
=
\operatorname{top}_Z
\operatorname{tr}\bigl(X^{\mathsf T}\Omega^2c\Omega\bigr).
$$

For the actual source a, define

$$
F_a(D,v)
=
\pi_{\mathrm{top}}
\left[
v\bigl(\Omega Da\Omega+\Omega^2aD\bigr)
\right].
$$

Finite-dimensional annihilator duality applied to the actual cubic map gives the following exact blind-source criterion:

$$
\boxed{
a\text{ pairs trivially with every corrected B3 test and every normal}
\quad\Longleftrightarrow\quad
F_a(D,v)\in
\{\Omega^2c\Omega:c\in\Lambda^2U\otimes P3\}
\text{ for every }D,v.
}
\tag{16}
$$

Every map in (16) is formed from the same actual net and the actual body projection. No claim that the auxiliary matrices span a freely chosen operator space is used. The condition keeps the full correlated kernel, rather than replacing it by an entrywise annihilator.

Equation (16) is a concrete quotient-image test on the first ideal layer. Its satisfaction has not been classified on the remaining ordinary-compound source.

## Both primitive channels are needed for a full first-layer question

At physical source degree q−1, the first ideal quotient comes from body bottoms of degree q−3. Its three possible symplectic types and body modules are

$$
\begin{array}{c|c}
\operatorname{Sp}(E_0)\text{ type}&\operatorname{Sp}_4\text{ type}\\ \hline
(2^{r-2})&(2,2)\\
(2^{r-3},1^2)&(3,1)\\
(2^{r-4},1^4)&(4,0).
\end{array}
\tag{17}
$$

Only types valid for the stated r are present. In the current q range they all occur.

The vector v in (13) couples these source types to the P3 bottom types. The (2,1) test channel can reach the first two rows of (17). The third row instead needs the (3,0) test channel; the latter can also couple to the middle row. This is a representation-support statement, not an assertion that the correlated auxiliary maps have full rank on those supports.

Accordingly the dimension lower bound (7) alone does not cover the full first ideal layer. The actual cubic constraint and the quotient-image condition (16) must be solved in both body channels, with their different first relation degrees retained.

The completed gain is a genuinely nonzero correlated family, its lossless eta transfer on the remaining source, and the exact normal pairing and blind-source condition. Whether it detects every nonzero class of the remaining source modulo L squared is open. No injective normal compression, full raw-dual spanning statement, or second-compound vanishing is claimed.
