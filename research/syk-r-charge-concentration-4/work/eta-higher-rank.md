# The actual response plane of a rank-three source

Date: 2026-11-01. Status: the exact response-sheaf comparison, the sextic identity, and the next Chern obstruction below have complete derivations; independent review is pending. They retain the actual net and its actual body multiplication. They do not exclude every rank-three source or prove the remaining eta incidence inequality.

The [entry](../ENTRY.md) was read in full. The [completed raw-source theorem](positive-label-rank-two.md) removes coefficient ranks one and two for generic actual ternary nets and odd q at least nine. The pinned predecessor's full five-shadow theorem gives quadratic body shadow at least six for every remaining nonzero raw source. The [coefficient-span incidence](../../syk-r-charge-concentration-3/work/eta-coefficient-span-incidence.md) is used as the exact eta interface.

## Same-net response and the complementary coefficient

Let \(A=\Lambda^2U\), let \(T=S_2\) be the six-dimensional space of quadratics in the three body generators, and write a coefficient-rank-three raw source as

\[
x=A_0\otimes\alpha_0+A_1\otimes\alpha_1+A_2\otimes\alpha_2,
\qquad
K=\langle A_0,A_1,A_2\rangle,
\qquad
\mathcal S=\langle\alpha_0,\alpha_1,\alpha_2\rangle.
\tag{1}
\]

The tensor identifies \(K^*\) with \(\mathcal S\). Retain the two actual linear maps

\[
C_K:K\otimes T^*\longrightarrow A^*,
\qquad
m_{\mathcal S}:T\otimes\mathcal S\longrightarrow\Lambda^{q+3}Z.
\tag{2}
\]

The first is the complete quadratic coefficient response of the second compound of the same three alternating matrices. Put

\[
R=\operatorname{im}C_K,\qquad c=\dim R,
\qquad B=\operatorname{im}m_{\mathcal S},\qquad \sigma=\dim B,
\]

\[
J=\ker C_K\subset K\otimes T^*,\qquad
D=\operatorname{im}m_{\mathcal S}^*\subset K\otimes T^*.
\tag{3}
\]

The literal raw equation is exactly \(D\subset J\). In particular

\[
\boxed{\sigma\ge6,\qquad c+\sigma\le18,\qquad c\le12.}
\tag{4}
\]

For \(0\ne\lambda\in K^*\), set

\[
L_\lambda=\ker\lambda\subset K,
\qquad
\alpha_\lambda=\sum_i\lambda(A_i)\alpha_i\in\mathcal S.
\tag{5}
\]

The body coefficient in (5) and the auxiliary plane in (5) are complementary coordinates of the **same tensor**. Projection \(K\otimes T^*\to T^*\), using \(\lambda\), restricts on D to the transpose of \(m_{\alpha_\lambda}:T\to B\). Hence the elementary necessary inequality is

\[
\boxed{\sigma-\operatorname{rank}m_{\alpha_\lambda}
\le12-c(L_\lambda).}
\tag{6}
\]

This follows because the kernel of that projection on D lies in \(J\cap(L_\lambda\otimes T^*)\), which has dimension \(12-c(L_\lambda)\).

## Exact cokernel comparison on the coefficient plane

On \(P=\mathbb P(K^*)\), let \(\mathcal L\) be the universal auxiliary two-plane:

\[
0\longrightarrow\mathcal L\longrightarrow K\otimes\mathcal O_P
\longrightarrow\mathcal O_P(1)\longrightarrow0.
\tag{7}
\]

The actual restricted response is the bundle map

\[
\mathcal C:\mathcal L\otimes T^*\longrightarrow R\otimes\mathcal O_P.
\tag{8}
\]

Projection in (7) gives

\[
\pi_J:J\otimes\mathcal O_P\longrightarrow T^*\otimes\mathcal O_P(1),
\qquad
\pi_D:D\otimes\mathcal O_P\longrightarrow T^*\otimes\mathcal O_P(1).
\tag{9}
\]

The second map is the full transpose body multiplication family \(m_{\alpha_\lambda}^*\). Applying the quotient map to the constant exact sequence

\[
0\longrightarrow J\longrightarrow K\otimes T^*
\xrightarrow{C_K}R\longrightarrow0
\]

gives canonical identifications

\[
\boxed{\ker\mathcal C\simeq\ker\pi_J,
\qquad \operatorname{coker}\mathcal C\simeq\operatorname{coker}\pi_J.}
\tag{10}
\]

One can check (10) without assuming any generic rank. A vector in the first kernel is exactly an element of J whose projection in (7) is zero. For cokernels, quotienting \(K\otimes T^*\) first by J and then by \(\mathcal L\otimes T^*\), or in the reverse order, gives the same sheaf. Thus the statement holds across all rank jumps, including their scheme structure.

Let \(E=J/D\), with

\[
e=\dim E=18-c-\sigma.
\tag{11}
\]

The general comparison retains this excess response kernel:

\[
\boxed{\operatorname{coker}\mathcal C
\simeq
\frac{\operatorname{coker}m_{\alpha_\lambda}^*}
{\operatorname{im}\bigl(E\otimes\mathcal O_P
\longrightarrow\operatorname{coker}m_{\alpha_\lambda}^*\bigr)}.}
\tag{12}
\]

The displayed map from E is well-defined because changing a lift in J changes its projection by the image of D. It is not replaced by zero. When e=0, equation (12) is an actual isomorphism of cokernel sheaves, so all their Fitting ideals agree.

## The response-twelve case has one correlated sextic

If c=12, equation (4) forces \(\sigma=6\) and \(e=0\). Thus \(J=D\), and (10) becomes

\[
\operatorname{coker}\mathcal C\simeq
\operatorname{coker}m_{\alpha_\lambda}^*.
\tag{13}
\]

Both maps are square: (8) has rank twelve on both sides, and the transpose body map has rank six on both sides. Their determinant line bundles are both \(\mathcal O_P(6)\). Indeed \(\det\mathcal L=\mathcal O(-1)\), so

\[
\det(\mathcal L\otimes T^*)\simeq\mathcal O(-6)
\]

up to a constant one-dimensional vector space, while the target of the body transpose is \(T^*\otimes\mathcal O(1)\).

After constant determinant-line choices, one has the exact polynomial identity

\[
\boxed{\det\bigl(C_K|_{L_\lambda\otimes T^*}\bigr)
=\kappa\det(m_{\alpha_\lambda}),\qquad \kappa\ne0.}
\tag{14}
\]

It follows either from (13) and the zeroth Fitting ideal, or from the complementary-minor identity for the constant exact sequence with kernel D. It retains multiplicities, repeated components, and points where the corank is greater than one. More strongly, (13) identifies the complete local cokernel modules, rather than only the reduced determinant loci.

If the polynomial in (14) is nonzero, its vanishing scheme is a degree-six plane curve. If it is identically zero, every coefficient direction is singular. These are separate alternatives.

Consequently every rank-three raw source contains an auxiliary two-plane with response at most eleven. When c is at most eleven this is immediate from inclusion of images. When c=12 it follows from the positive determinant degree in (14). This necessary condition is not an additional dimension gain beyond the response bound alone; the new content is the exact correlation with the body determinant and its scheme structure.

An auxiliary rank-drop plane on this sextic is not itself a rank-two raw source. Its response kernel consists of quadratic relation vectors. Converting such a relation into a physical body tensor would require an additional lift satisfying the actual raw equation. The completed rank-two exclusion cannot be applied to the determinant curve without that missing lift.

## The next balanced case has a Chern obstruction

If \((c,\sigma)=(11,7)\), again e=0, so (10) identifies the restricted auxiliary response cokernel with the cokernel of

\[
m_{\alpha_\lambda}^*:B^*\otimes\mathcal O_P
\longrightarrow T^*\otimes\mathcal O_P(1),
\qquad \dim B=7.
\tag{15}
\]

Some nonzero \(\alpha\in\mathcal S\) must have quadratic rank at most five. Otherwise the dual map would be a subbundle injection

\[
T\otimes\mathcal O_P(-1)\longrightarrow B\otimes\mathcal O_P
\]

with a line-bundle quotient. Its Chern class would have to be

\[
(1-H)^{-6}=1+6H+21H^2
\quad\text{in }\mathbb Z[H]/(H^3),
\]

which is impossible for a line bundle because its second Chern class is zero. At that coefficient, (6) gives an auxiliary plane with response at most ten. The equality of cokernel sheaves again retains the full degeneracy scheme. No assertion that this scheme has the expected codimension is needed for the existence argument.

More generally, if every auxiliary two-plane in K has response at least eleven, (6) gives \(\sigma\le7\). In the case \(\sigma=7\) it would force every nonzero body coefficient to have quadratic rank six, contradicting the same Chern argument. Therefore

\[
\boxed{c(L)\ge11\text{ for every }L\in\operatorname{Gr}(2,K)
\quad\Longrightarrow\quad\sigma=6.}
\tag{16}
\]

The strict case \((c,\sigma)=(11,6)\) has e=1. Its actual extra constant line in (12) can change the auxiliary cokernel at the body sextic, and is retained. It is not identified with the balanced case (13).

## Eta incidence after rank-two exclusion

The eta equation is governed by the full exterior evaluation rank

\[
R_\eta(\mathcal S)=
\dim(\mathcal S\wedge\Lambda^4Z)
+\dim(\mathcal S\wedge\Lambda^3Z),
\tag{17}
\]

which differs from the quadratic body shadow \(\sigma\). For fixed net, let \(\Sigma_{t,r}\) be the actual image of coefficient spans of raw sources of coefficient rank t and eta rank r. The sufficient incidence condition remains exactly

\[
\dim\Sigma_{t,r}<r.
\tag{18}
\]

The accompanying [three-space exterior-shadow theorem](eta-rank-three-shadow.md) improves the evaluation-rank budget for every remaining t at least three. The accompanying [rank-space limitation](eta-rank-space.md) proves why absence of ranks one and two does not itself give the needed upper bound on the image dimension.

Equations (10)–(16) give an actual, lower-dimensional target for the rank-three span problem: the low-response auxiliary plane locus and its correlated body degeneration. They have not yet supplied an upper bound on that locus, a lift turning its relations into forbidden rank-two sources, or the dimension inequality (18). All eta boundaries, spectator terms, and the inherited cubic-primitive reduction remain required in the cohomological application.
