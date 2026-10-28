# The actual endpoint tensor and its determinantal locus

Date: 2026-10-28. Status: the primitive-target factorization, incidence criterion, residual product relation, and genericity comparison below are proved. They retain the full independent coefficients. Neither the required generic injection nor a generic counterexample has been established. Independent review remains pending.

The unit [entry](../ENTRY.md) and [exact proposition](../input/39-syk-r-charge-concentration.md) were read in full. This exploration follows the actual endpoint reduction in [equation (37) of the Capelli note](universal-capelli-threshold.md#the-all-deficit-obstruction). It uses no finite parameter enumeration or numerical rank calculation. The Markdown style skill is applied.

## Exact setup

Let $q\ge3$ be odd, let $n=3q+2$, and set $E=\Lambda W$ with $\dim W=n$. Let $Y\in E^q$ have full generic coefficients, and work first over their fraction field $K$. Put

$$
H=H_Y,\qquad A=H^{q+1},\qquad J=H^{q+2}.
\tag{1}
$$

The inherited degree-$q$ theorem gives $H^q=0$. In particular $A$ consists of minimal generators. Write $\mathfrak m=E^{>0}$ and define the next minimal-generator piece

$$
Q=(H/\mathfrak mH)^{q+2}=J/(W A).
\tag{2}
$$

For an independently parameterized even form $B\in E^{q-1}$, the actual map is

$$
\beta_B:A\longrightarrow H^{2q}.
\tag{3}
$$

The target is not an arbitrary vector space with independently chosen matrix entries. All maps (3) come from the same exterior-module action on the actual $Y$-cohomology.

The first-wall reduction states that injectivity of the universal version of (3), allowing polynomial dependence on both the $Y$ and $B$ coefficients, is equivalent to universal vanishing at physical degree $q+1$ in dimension $3q+3$. The target here is that exact injection.

## The image lies in the socle

The inherited [generic parameter identity](../../syk-r-charge-concentration/msg/principal-resolution-mechanism.md) gives

$$
E^{\ge q}H=0.
\tag{4}
$$

For clarity, the basic identity can also be seen directly with the full universal coefficients. If $x$ is a universal cycle and $F\in E^q$ is any constant coefficient direction, differentiate $Yx=0$ in that direction:

$$
Fx+Y\partial_Fx=0.
\tag{5}
$$

Thus $Fx$ is a boundary. The calculation works for polynomial universal cycles and, after localization, for rational generic cycles. It does not assert (4) for additional classes appearing only in a special fiber.

Since $vB\in E^q$ for $v\in W$, equation (4) implies

$$
\beta_B(A)\subseteq\operatorname{Soc}_E(H)^{2q},
\qquad
\operatorname{Soc}_E(H)=\{h:Wh=0\}.
\tag{6}
$$

The perfect top-wedge pairing on cohomology identifies the socle with the dual of the minimal-generator quotient:

$$
\operatorname{Soc}_E(H)^r
\simeq
\bigl(H^{n-r}/W H^{n-r-1}\bigr)^*.
\tag{7}
$$

Indeed, an element $h\in H^r$ annihilates $W H^{n-r-1}$ under the top pairing precisely when $vh=0$ for every $v\in W$, by perfect pairing in the adjacent degree. Therefore (3) factors canonically as

$$
\boxed{\beta_B:A\longrightarrow Q^*\hookrightarrow H^{2q}.}
\tag{8}
$$

Injectivity in the original target is exactly injectivity in $Q^*$. The portion of $H^{2q}$ outside its socle cannot help the endpoint map.

## Literal multiplication tensor

Products of two cohomology classes have literal exterior representatives independent of the chosen cycles: a changed representative is a $Y$-boundary and its product with another $Y$-cycle is zero.

For $a,a'\in A$, equation (5) multiplied by a cycle representative of $a'$ gives

$$
Faa'=0\qquad(F\in E^q).
$$

Since $2(q+1)+q=n$, the ambient top pairing is perfect, and hence

$$
AA=0\quad\text{literally in }E^{2q+2}.
\tag{9}
$$

This generic zero-product identity is inherited structure, not a new endpoint multiplicity assertion. It implies $a(va')=0$, so the literal product of $a\in A$ and $j\in J$ descends through (2). The entire endpoint matrix space is therefore the contraction space of the actual tensor

$$
\boxed{
\mathcal T_Y:A\otimes Q\longrightarrow E^{2q+3},
\qquad a\otimes\bar j\longmapsto aj.
}
\tag{10}
$$

After choosing a volume form, $E^{2q+3}\simeq(E^{q-1})^*$, and

$$
\beta_B(a)(\bar j)=\operatorname{vol}(Baj).
\tag{11}
$$

Thus the exact remaining problem is whether a generic contraction of (10) is injective on its first factor. Equations (8)--(11) include all coefficient channels and do not replace $\mathcal T_Y$ by a generic three-factor tensor.

The coefficient directions

$$
\{\iota_fY:f\in W^*\}\subset E^{q-1}
\tag{12}
$$

act trivially, because $m_{\iota_fY}=\iota_fm_Y+m_Y\iota_f$. Thus the actual coefficient map to $\operatorname{Hom}(A,Q^*)$ factors through the quotient by (12). This is an explicit shared-coefficient relation; the quotient may have further kernel.

## Common kernel and generation

Let

$$
P_0=\bigcap_{B\in E^{q-1}}\ker\beta_B.
$$

The perfect pairing $A\times H^{2q+1}\to K$ gives

$$
\boxed{
P_0=(E^{q-1}J)^\perp,
\qquad
P_0^*\simeq H^{2q+1}/(E^{q-1}J).
}
\tag{13}
$$

Indeed, $\beta_B(a)=0$ for every B is equivalent to $\operatorname{vol}(Baj)=0$ for all B and j. This is exactly annihilation of $E^{q-1}J$ in the top degree dual to A.

Consequently, zero common kernel is equivalent to generation of the upper endpoint $H^{2q+1}$ by degree-$(q-1)$ products of $J$. Since $E^qH=0$, the piece A itself cannot generate that endpoint. If the whole module H is generated by $A\oplus J$, then (13) gives $P_0=0$. This conclusion remains weaker than injection for one common B.

The smallest dimension obstruction is also exact: if $\dim Q<\dim A$, no B can inject. No inequality in either direction between these two actual generic dimensions is proved here.

## Determinantal and incidence criterion

This fraction-field test is equivalent to the full universal test, not merely necessary for it. Let $R$ be the Y coefficient ring and $P$ the B coefficient ring. The universal source $\mathcal H_Y^{q+1}$ is torsion-free by the [incoming-cokernel theorem](universal-determinantal-support.md). Therefore $P\otimes\mathcal H_Y^{q+1}$ and its B-kernel are torsion-free over $R\otimes P$. Localization is exact, so this kernel is zero if and only if its localization over $K(B)$ is zero. This remains valid when the universal target has torsion. The polynomial kernel is bigraded in the Y and B coefficient degrees; hence its vanishing is precisely the all-coefficient-degree assertion in the Capelli reduction.

Fix the generic Y and put $L=E^{q-1}$. After choosing bases of A and Q, equation (11) is a matrix linear in the full independent B coordinates. Its universal kernel is zero if and only if some $\dim A$ minor is a nonzero polynomial in those coordinates. Equivalently, there exists one actual B for which $\beta_B$ is injective.

The equivalence retains polynomially varying kernel vectors. If the matrix is not injective over $K(L)$, clearing denominators produces a nonzero polynomial kernel vector. A test only on coefficient-independent $a\in A$ detects $P_0$ and does not detect all such polynomial kernels.

There is a direct criterion in terms of literal exterior products. For $0\ne a\in A$, set

$$
\sigma(a)=\operatorname{rank}\bigl(L\to Q^*,\ B\mapsto\beta_B(a)\bigr)
=\dim(aQ),
\tag{14}
$$

where $aQ$ is the image of (10) at a. The equality follows by dualizing the coefficient contraction. Let

$$
\Sigma_r=\{[a]\in\mathbb P(A):\sigma(a)=r\}.
$$

The bad incidence is

$$
\mathcal I=
\{(B,[a])\in L\times\mathbb P(A):\beta_B(a)=0\}.
\tag{15}
$$

Over $\Sigma_r$, its B-fiber is a linear space of codimension r. Hence

$$
\boxed{
\dim\Sigma_r<r\text{ for every nonempty stratum}
\quad\Longrightarrow\quad
\beta_B\text{ is injective for generic actual B}.
}
\tag{16}
$$

For the proof, the incidence over $\Sigma_r$ has dimension $\dim L+\dim\Sigma_r-r<\dim L$. There are finitely many rank strata. Their images cannot cover L, and the full projection of (15) is closed because its other factor is projective. Its complement is the desired nonempty open. This argument may be made after algebraic closure of K without changing generic rank.

Condition (16) is sufficient. Failure of its numerical inequalities does not prove that the incidence dominates L. In particular, $P_0=0$ rules out only the stratum $r=0$; it gives no bound on the dimensions of the positive-rank strata.

For any subspace $U\subseteq A$, define

$$
L(U)=\operatorname{span}\{\beta_B(u):B\in L,\ u\in U\}\subseteq Q^*.
$$

An actual shrunk subspace, $\dim L(U)<\dim U$, obstructs injection for every B. This is a valid sufficient obstruction expressed in the tensor (10), but no converse from matrix singularity to such a subspace is assumed or needed.

## The residual product relation

Choose $B_0$ of maximal rank inside the actual coefficient family, and put

$$
R=\ker\beta_{B_0},\qquad I=\operatorname{im}\beta_{B_0},
\qquad T=I^\perp\subseteq Q.
$$

For every coefficient direction $B'$, maximality implies

$$
\beta_{B'}(R)\subseteq I.
\tag{17}
$$

To prove this, split the source and target so that $\beta_{B_0}$ has an invertible block of size $\operatorname{rank}\beta_{B_0}$ and zero residual block. The first term of the residual Schur block of $\beta_{B_0}+t\beta_{B'}$ is the induced map $R\to Q^*/I$. If it were nonzero, a larger minor would be nonzero over $K(t)$, contradicting maximal rank in the same linear family.

Pairing (17) with $T$ and using (11) gives $\operatorname{vol}(B'rt)=0$ for every $B'\in E^{q-1}$. The ambient pairing is perfect, so

$$
\boxed{
RT=0\quad\text{literally in }E^{2q+3},
\qquad
\dim T=\dim Q-\dim A+\dim R.
}
\tag{18}
$$

Moreover,

$$
L(R)\subseteq I,
\qquad
\sigma(r)\le\dim A-\dim R\quad(r\in R).
\tag{19}
$$

These restrictions use one shared residual image I for the whole kernel. They are stronger than independently choosing a low-rank coefficient map for each residual vector. They also show exactly what an incidence proof must exclude: an actual generic endpoint subspace R admitting a large literal annihilator T in the next primitive quotient. No exclusion of all such configurations has been obtained.

## Full pair and a fixed power family

On a nonempty common-rank open in the Y coefficient space, the cohomology pieces and the primitive quotient (2) have constant dimension after shrinking the open if necessary. They are vector bundles there, and (8) is a bundle map over its product with the full B coefficient space.

Therefore the following quantifier statement is exact: if an injective pair occurs on this open, the full pair space contains a nonempty open of injective pairs; for Y in a nonempty open subset, its B-fiber contains a nonempty open of injective maps. Conversely, generic full-pair injection gives such generic Y fibers. The linear map

$$
(Y,B)\longmapsto Y+uB
$$

is an isomorphism onto the full odd-form coefficient space on $\mathbb Cu\oplus W$, so this conclusion concerns full generic coefficients.

A specially correlated successful pair can also be a valid witness. In fact, if $H_Y^q=0$ and the actual B action on $H_Y^{q+1}$ is injective at any particular pair, the mapping-cone sequence directly gives $H_{Y+uB}^{q+1}=0$. Upper semicontinuity then gives first-wall generic vanishing, without requiring that pair to be independently generic. Correlation prevents a special failure from disproving generic injectivity; it does not invalidate a verified success.

The distinction matters for the proposed specialization

$$
B=\omega^{(q-1)/2}.
\tag{20}
$$

For $q\ge5$, this is a proper subfamily of the full even coefficient space. Indeed it is the image of the polynomial map $\Lambda^2W\to\Lambda^{q-1}W$, whose image closure has dimension at most $\binom n2$, strictly less than $\binom n{q-1}$ for $n=3q+2$. Thus a generic full-pair theorem would not by itself imply that the fixed-power family meets its success open. Conversely, one successful power pair would suffice as a witness.

For $q=3$, the even coefficient is itself a two-form, and maximal-rank two-forms in odd dimension form one open linear-change-of-basis orbit. The fixed maximal-rank two-form reduction is therefore compatible with full even genericity in that case. No analogous open-orbit reduction is asserted for the higher powers in (20).

The known correlated pair $Y=u_0B_0$ in the [Capelli note](universal-capelli-threshold.md#the-all-deficit-obstruction) has an ambient Lefschetz injection but a nonzero induced kernel. It proves that ambient injectivity alone does not control (8); it says nothing about dominance of the full determinantal failure locus.

## The three-volume seed cannot witness success

One additional actual family considered here is

$$
W=U_1\oplus U_2\oplus U_3\oplus\mathbb C^2,
\qquad \dim U_i=q,
\qquad
Y=\operatorname{vol}_{U_1}+\operatorname{vol}_{U_2}+\operatorname{vol}_{U_3}.
$$

Its cohomology is the tensor product of the three exterior blocks truncated to degrees $1,\ldots,q-1$, tensored with $\Lambda\mathbb C^2$. In particular,

$$
H_Y^1=0,
\qquad
H_Y^q\supseteq
\Lambda^{q-2}U_1\otimes U_2\otimes U_3\ne0.
\tag{21}
$$

The tensor degrees $(q-2,1,1)$ belong to the indicated truncations for every $q\ge3$. The displayed subspace has dimension $\binom q{q-2}q^2$.

Now let B be any actual $(q-1)$-form on W, including one with full independent coefficients, and set $C=Y+uB$. The full mapping-cone sequence at degree $q+1$ is

$$
0\longrightarrow
u\operatorname{coker}\bigl[B:H_Y^1\longrightarrow H_Y^q\bigr]
\longrightarrow H_C^{q+1}
\longrightarrow
\ker\bigl[B:H_Y^{q+1}\longrightarrow H_Y^{2q}\bigr]
\longrightarrow0.
\tag{22}
$$

By (21), its left term is $uH_Y^q$. Therefore

$$
\boxed{
\dim H_{Y+uB}^{q+1}\ge\binom q{q-2}q^2>0
\qquad\text{for every B and every odd }q\ge3.
}
\tag{23}
$$

Thus this seed cannot witness first-wall vanishing, regardless of whether its separate endpoint B action happens to be injective. Symplectic cross terms cannot remove the surviving left cokernel. The hypothesis $H_Y^q=0$ in the successful-pair criterion above is essential.

This is an all-parameter obstruction for the specified special Y family. Even allowing a full generic B keeps Y restricted to that family, so (23) does not establish a defect at the generic point of the full pair space and is not a counterexample to RC.

The completed result is the exact top-layer tensor (10), its determinantal criterion (16), and the residual identity (18), together with the correct specialization quantifiers. The open task is to prove that the actual generic tensor avoids all kernels, or to construct a genuine generic residual satisfying its full shared-coefficient equations.
