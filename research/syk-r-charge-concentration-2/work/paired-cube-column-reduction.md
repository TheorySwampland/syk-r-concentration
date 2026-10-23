# From the paired-cube residual to four columns

Date: 2026-10-23. Author: Lacia research team.

Status: proved ambient four-column boundary alignment for every odd \(q\ge5\), awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank computation was used.

The [paired-cube residual theorem](paired-cube-column-residual.md) concerns a linear coefficient-rank open in the full space of exterior coefficients. This note explains why that open can be intersected with the other generic coefficient opens, even when their intersection with the restricted witness slice has not been proved.

**Theorem.** Let \(q=2s+3\ge5\) be odd and \(\dim W=3q-1\). For a generic actual coefficient \(\beta\in\Lambda^qW\) and a generic quartet \((Q_0,Q_1,Q_2,Q_3)\), with \(Q_0=L\) symplectic, the map

\[
\boxed{\quad
E^{q+1}/\beta W\longrightarrow
\left(E^{2q-2}/\beta E^{q-2}\right)^4,
\qquad
[a]\longmapsto\bigl[L^{s-1}Q_i a\bigr]_{i=0}^3
\quad\text{is injective}.
\quad}
\]

Thus the four induced cohomology columns have zero common kernel. The residual theorem proves the required witness for \(q\ge11\); the [endpoint proof](paired-cube-column-endpoint.md) supplies \(q=5,7,9\).

## Setup

Let

\[
q=2s+3,\qquad \dim W=6s+8,
\qquad W=H\oplus U_1\oplus U_2\oplus U_3,
\]

where \(H\) is symplectic of dimension \(6s+2\) and each \(U_i\) is a symplectic plane. Write

\[
x=\omega_H,\qquad \eta_i=\omega_{U_i},\qquad
L=x+\eta_1+\eta_2+\eta_3,
\qquad D=L^{s-1}.
\]

Here the same letters denote exterior multiplication. Put

\[
I=\bigcap_{i=1}^3\operatorname{Ann}(\eta_i).
\tag{1}
\]

This ideal consists of monomials occupying every \(U_i\) at least once. In particular \(L|_I=x\).

There is a fixed Lefschetz direct sum

\[
E^{2q-4}=D E^{q+1}\oplus T,
\qquad T=\ker[L:E^{2q-4}\to E^{2q-2}],
\tag{2}
\]

and let \(\pi_T\) be its projection. For each actual \(\beta\in E^q\), define

\[
K_\beta=
\left\{(b,r,h)\in I^{q-2}\oplus I^{2q-4}\oplus E^{q-4}:
\beta b=xr,\quad \pi_T(\beta h+r)=0\right\}.
\tag{3}
\]

Every such kernel contains the forced subspace

\[
F_\beta=
\left\{(xz,\beta z,-z+Dv):
z\in I^{q-4},\ v\in W\right\}.
\tag{4}
\]

The parametrization in (4) is injective: \(x\) is injective on the low-degree space \(I^{q-4}\), and \(D\) is injective on \(W\). Hence

\[
\dim F_\beta=\dim I^{q-4}+\dim W
\tag{5}
\]

for every coefficient.

The residual theorem constructs a coefficient for which \(K_\beta=F_\beta\). Since (3) is the kernel of a matrix polynomial in the full coefficient \(\beta\), equality in (5) then holds on a nonempty open of the full space \(E^q\). It is not necessary for any other coefficient open to meet the special witness slice.

## Quotient coefficient injection

We use two additional generic injection conditions:

\[
\begin{aligned}
\beta\eta_i b=0&\ \Longrightarrow\ \eta_i b=0
&&\text{for }b\in E^{q-2},\\
\beta\eta_i\eta_j h=0&\ \Longrightarrow\ \eta_i\eta_jh=0
&&\text{for }h\in E^{q-4},\quad i\ne j.
\end{aligned}
\tag{6}
\]

These conditions are nonempty coefficient opens. Indeed, the first is multiplication by the unrestricted quotient of \(\beta\) on \(W/U_i\), of dimension \(3q-3\), from degree \(q-2\) to degree \(2q-2\). The second is the corresponding quotient on \(W/(U_i+U_j)\), of dimension \(3q-5\), from degree \(q-4\) to degree \(2q-4\).

For completeness, the ordinary exterior tensor

\[
\Lambda^qV\otimes\Lambda^pV\longrightarrow\Lambda^{q+p}V
\]

has generic coefficient injection whenever

\[
\frac{\binom{\dim V}{p}}{\binom{\dim V}{q}}
+\frac{\binom{\dim V}{p}}{\binom{\dim V}{q+p}}<1.
\tag{7}
\]

This is the scalar-Gram rank-stratum argument: the coefficient, source, and target are irreducible unitary representations; normalize the source Gram to the identity, and the other two scalar Grams are the dimension ratios in (7). The tensor has no nonzero identically uncoupled source. The projective rank incidence therefore has positive codimension when (7) holds, exactly as in [primitive row injection](primitive-row-compatibility-injection.md#row-gram-estimate).

The two slopes in (6) are, respectively,

\[
\frac{3q-2}{2(2q-1)}<1,
\qquad
\frac{(q-3)(3q-4)}{4(2q-3)(2q-1)}<1.
\tag{8}
\]

Restriction to either coordinate quotient is surjective on coefficient spaces. Consequently all six conditions in (6) hold on one nonempty open of the original coefficient space. Intersect this with the accepted lower-gap open, on which multiplication by \(\beta\) is injective through degree \(q-1\), and with the residual open \(K_\beta=F_\beta\). All these are opens in the same irreducible full affine coefficient space.

## Gluing the independent primitive

Take \(\beta\) in this intersection. Suppose an arbitrary \(a\in E^{q+1}\) satisfies the four boundary equations

\[
L D a=\beta b_0,
\qquad \eta_i D a=\beta b_i\quad(i=1,2,3),
\qquad b_i\in E^{q-2}.
\tag{9}
\]

The \(b_i\) are initially independent primitives. No common-primitive assertion is assumed.

Multiply the \(i\)-th equation by either basis vector of \(U_i\). Its right side is \(\beta\) times a degree-\((q-1)\) form. The lower gap forces both vector multiples of \(b_i\) to vanish, so

\[
b_i=\eta_i h_i,\qquad h_i\in E^{q-4}.
\]

Comparing the \(i,j\) equations in (9) gives

\[
\beta\eta_i\eta_j(h_i-h_j)=0.
\]

The second condition in (6) makes this a literal relation

\[
\eta_i\eta_j(h_i-h_j)=0.
\tag{10}
\]

These three coordinate relations glue to one \(h\in E^{q-4}\) with \(\eta_i h=\eta_i h_i\). To see this coefficientwise, fix an exterior monomial in degree \(q-4\). Its coefficient in \(h_i\) matters only when the monomial avoids \(U_i\). Whenever it avoids both \(U_i\) and \(U_j\), (10) makes the two relevant coefficients equal. Choose their common value in \(h\); if no index is relevant, choose zero.

Set

\[
r=D a-\beta h,
\qquad b=b_0-Lh.
\tag{11}
\]

The three pair equations give \(r\in I\), and the first equation in (9) gives \(\beta b=Lr=xr\). Multiplying this last equality by \(\eta_i\), followed by the first condition in (6), gives \(\eta_i b=0\). Thus \(b\in I\), and (11) defines an actual element of \(K_\beta\).

Since \(K_\beta=F_\beta\), there are \(z\in I^{q-4}\) and \(v\in W\) such that

\[
b=xz,\qquad r=\beta z,\qquad h=-z+Dv.
\]

Substitution into (11) yields \(D a=D\beta v\). Ambient Lefschetz injectivity of \(D\) in degree \(q+1\) therefore gives

\[
\boxed{\qquad a=\beta v.\qquad}
\tag{12}
\]

This conclusion did not require a separate assumption \(\beta a=0\). It is an ambient four-column boundary-alignment statement, and in particular implies the desired cohomological column injection.

## Passage to a generic quartet

At the special quartet \((L,\eta_1,\eta_2,\eta_3)\), the preceding argument proves injection of

\[
E^{q+1}/\beta W\longrightarrow
\left(E^{2q-2}/\beta E^{q-2}\right)^4,
\qquad
[a]\longmapsto\bigl[D Q_i a\bigr]_{i=0}^3,
\tag{13}
\]

provided the residual theorem is available in the stated range. On the lower-gap coefficient open, the source and target quotients in (13) are vector bundles of constant rank. Injection is consequently a Zariski-open condition on the joint parameter \((\beta,Q_1,Q_2,Q_3)\), with the first symplectic quadric \(L\) fixed.

The special witness proves that this joint open is nonempty. It therefore holds for a generic quartet and a generic actual coefficient, and can be intersected with all previously established quartet and coefficient opens. This passage uses openness of (13), not ambient pair exactness at the special rank-two quadrics.

The [residual theorem](paired-cube-column-residual.md) and [endpoint proof](paired-cube-column-endpoint.md) cover every odd \(q\ge5\), proving the stated theorem. No assertion about the remaining row kernel follows from column injection alone.

## Four actual symplectic powers

**Corollary.** For generic actual symplectic forms \(\Omega_0,\Omega_1,\Omega_2,\Omega_3\) and a generic actual coefficient \(\beta\), the map

\[
E^{q+1}/\beta W\longrightarrow
\left(E^{2q-2}/\beta E^{q-2}\right)^4,
\qquad
[a]\longmapsto[\Omega_i^s a]_{i=0}^3
\]

is injective for every odd \(q=2s+3\ge5\).

At the fixed witness above, take \(\Omega_0=L\) and \(\Omega_i=L+\eta_i\) for \(i=1,2,3\). Each is symplectic, since the coefficient of its distinguished Darboux plane is two and all other plane coefficients are one. As \(\eta_i^2=0\),

\[
(L+\eta_i)^s=L^s+sL^{s-1}\eta_i.
\]

Thus the four actual powers span exactly the four witness multipliers \(L^s,L^{s-1}\eta_1,L^{s-1}\eta_2,L^{s-1}\eta_3\). Their common kernel is zero for the same actual coefficient. Rank openness in the full quadric tuple and coefficient spaces proves the corollary. In particular four actual symplectic powers suffice for the column assertion; this does not supply the separate collective row assertion for those powers.
