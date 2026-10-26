# Coordinate primitive alignment and Schubert union exclusion

Date: 2026-10-27. Author: Lacia research team. Status: new uniform actual branch exclusion, awaiting independent review. The unit entry was read in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

For a generic balanced coefficient, the actual boundary primitives align on every coordinate monomial subspace of the multiplier kernel, including monomial subspaces with nonlinear relations. This excludes the entire low-rank branch in which the actual kernel is monomial in some basis. It also gives a new exclusion for unions of two Schubert compression families. Two full exterior-power blocks cannot have support sum of codimension at most four; at codimension five, their support intersection becomes a literal common factor of a normalized cycle representative.

## Actual primitive

Let $q\ge5$ be odd, $n=3q-2$, $t=q-3$, and $E=\Lambda R$, where $\dim R=n$. Let $\gamma\in E_q$ be balanced, choose $0\ne b\in H_\gamma^{q+1}$ and a cycle representative $\widetilde b$, and put

$$
J=\ker(E_t\xrightarrow{\ b\ }H_\gamma^{2q-2}),
\qquad r=\rho(b)=\operatorname{codim}J.
$$

The same coefficient determines the unique linear primitive map

$$
F\widetilde b=\gamma P(F),\qquad P:J\longrightarrow E_{t+1}.
\tag{1}
$$

Work on the nonempty coefficient open from [decomposable primitive gluing](20261025-decomposable-primitive-gluing.md#decomposable-cycle-exclusion), on which there is no nonzero decomposable $\gamma$-cycle of degree at most $2q-5$. This open is independent of $b$ and of every basis or support subspace below. It can be intersected with the balanced open and any fixed surjective-column open.

For a decomposable $F\in J$ with support $L_F$, balanced injectivity in degree $q-1$ gives

$$
P(F)=Fu_F,
\qquad u_F\in R/L_F.
\tag{2}
$$

Indeed, $xF=0$ for $x\in L_F$ implies $\gamma(xP(F))=0$, so $xP(F)=0$.

For two such multipliers $F,G$, choose a volume $v$ on $L_F+L_G$ and forms $a_F,a_G$ of the same degree with $a_FF=a_GG=v$. Equation (1) shows that

$$
v(u_F-u_G)=a_FP(F)-a_GP(G)
$$

is a $\gamma$-cycle. If nonzero, it is decomposable of degree at most $2t+1=2q-5$. Hence

$$
\boxed{\qquad u_F-u_G\in L_F+L_G.\qquad}
\tag{3}
$$

This is compatibility of the actual principal primitives, not an independent choice of local vectors.

## Arbitrary coordinate subspace

Fix any basis $e_1,\ldots,e_n$ of $R$. Let $\mathcal I$ be any collection of $t$-subsets such that $e_I\in J$ for every $I\in\mathcal I$, and set

$$
J_0=\operatorname{span}\{e_I:I\in\mathcal I\}.
\tag{4}
$$

No connectedness, stability, or linear-presentation hypothesis is imposed on this monomial subspace.

**Theorem.** One vector $u\in R$ satisfies

$$
\boxed{P(F)=Fu\qquad(F\in J_0).}
\tag{5}
$$

Write $P(e_I)=e_Iu_I$, where the coordinates of $u_I$ outside $I$ are uniquely determined. For any $I,I'\in\mathcal I$, equation (3) says that the coordinates of $u_I$ and $u_{I'}$ agree outside $I\cup I'$. Fix a coordinate index $j$. All $I$ avoiding $j$ therefore give the same $j$th coordinate. Use this common value as $u_j$; if every $I$ contains $j$, choose $u_j$ arbitrarily. Then $u_I-u$ belongs to the support of $e_I$ for each $I$, proving (5) on the monomial basis and hence on $J_0$.

Thus one boundary normalization

$$
b_0=\widetilde b-\gamma u
\tag{6}
$$

makes every multiplier in $J_0$ annihilate $b_0$ literally. The form $b_0$ is a nonzero actual cycle representing $b$.

If $J_0=J$, the literal degree-$t$ annihilator of $b_0$ is exactly $J$. The coordinate-minor bound gives

$$
\boxed{\qquad
J_b\text{ monomial in some basis}
\quad\Longrightarrow\quad
\rho(b)\ge\binom{2q-3}{q-3}.
\qquad}
\tag{7}
$$

This handles monomial excess sections without assuming that their decomposable loci are irreducible or have expected dimension. For a proper monomial subspace, the [actual primitive rank identity](20261025-primitive-alignment-compression-descent.md#missing-span-and-residual-primitive) instead gives

$$
\dim(J/J_0)\ge\binom{2q-3}{q-3}-\rho(b).
\tag{8}
$$

## Coordinate cover

There is an exact support interpretation of the normalized representative in (6). Let $p=q+1$. If the coefficient of $e_S$ in $b_0$ is nonzero, then

$$
|S|=p,\qquad S\cap I\ne\varnothing\quad(I\in\mathcal I).
\tag{9}
$$

Conversely, every form supported on the $p$-sets satisfying (9) is annihilated by $J_0$. To verify this, multiplication by a fixed $e_I$ kills exactly the monomials meeting $I$; the surviving monomials have distinct output supports and cannot cancel.

Consequently, if no $(q+1)$-set meets every multiplier support in $\mathcal I$, then no nonzero actual class $b$ can have all those multipliers in $J_b$. Equivalently, the minimum size of a set meeting every selected multiplier support is at most $q+1$ for every actual coordinate family contained in $J_b$.

This conclusion is simultaneous over all coordinate patterns and all bases, because the coefficient open used in (3) already excludes decomposable cycles over the full Grassmannian family.

## Schubert cone

For a subspace $T\subset R$ of dimension $h$ and an integer $1\le a\le\min(t,h)$, define

$$
\mathcal S_{a,T}
=\Lambda^aT\wedge\Lambda^{t-a}R
\subset E_t.
\tag{10}
$$

It is the Plücker span of the Schubert family of $t$-planes meeting $T$ in dimension at least $a$. In a basis adapted to $T$, it consists of the degree-$t$ monomials with at least $a$ indices in $T$.

If $\mathcal S_{a,T}\subset J$, the normalized representative supplied by (5) obeys the exact degree condition

$$
\boxed{\qquad
b_0\in\Lambda^{h-a+1}T\cdot E.
\qquad}
\tag{11}
$$

Indeed, a degree-$p$ monomial with $T$-degree $d$ admits a disjoint multiplier from (10) exactly when $h-d\ge a$. After choosing $a$ unused $T$-indices, the remaining multiplier indices can be chosen because $n-p=2q-3\ge t$. Thus annihilation by (10) is equivalent to $d\ge h-a+1$.

For one Schubert cone, alignment and (11) in fact hold for every balanced coefficient. To see this without (3), use the coordinate graph of allowed $t$-sets avoiding a fixed index. The graph is connected under single exchanges: increase the number of $T$-indices first when necessary, then exchange the remaining indices while retaining at least $a$ of them. A signed sum of adjacent monomials is decomposable and remains in (10), so divisibility in (2) equates the corresponding primitive coordinates. This gives one common vector on (10).

Therefore every balanced coefficient excludes

$$
\mathcal S_{a,T}\subset J_b
\qquad\text{when }h\ge q+a+1,
\tag{12}
$$

since (11) would demand degree at least $q+2$ inside $T$. For odd $q\ge7$, the [generic low-support cycle exclusion](20261025-quotient-supported-cycle-exclusion.md#unquotiented-support) also excludes the equality $h=q+a$: then $b_0\in\Lambda^{q+1}T$ and $h=q+a\le2q-3$. Hence, on the intersection of these coefficient opens,

$$
\boxed{\qquad
\mathcal S_{a,T}\not\subset J_b
\quad\text{for }h\ge q+a
\qquad(q\ge7).
\qquad}
\tag{13}
$$

The cases $a<t$ allow support planes extending outside $T$ and moving their factors inside $T$. They are not limited to a full block $\Lambda^tT$ or to a fixed common volume factor.

## Two-cone union

Now suppose the same actual kernel contains two Schubert spans:

$$
\mathcal S_{a_1,T_1}+\mathcal S_{a_2,T_2}\subset J.
\tag{14}
$$

Write

$$
h_i=\dim T_i,\quad K=T_1\cap T_2,\quad k=\dim K,
\quad S=T_1+T_2,
\quad d_i=h_i-a_i+1.
$$

Two subspaces admit a common adapted basis. Thus the entire sum in (14) is one monomial subspace, and theorem (5) supplies the same vector $u$ for both cones. The representative $b_0$ simultaneously satisfies

$$
b_0\in\Lambda^{d_1}T_1\cdot E
\quad\text{and}\quad
b_0\in\Lambda^{d_2}T_2\cdot E.
\tag{15}
$$

Split

$$
R=K\oplus A\oplus B\oplus C,
\qquad T_1=K\oplus A,
\qquad T_2=K\oplus B.
$$

A nonzero multihomogeneous component of $b_0$, of degrees $(j_K,j_A,j_B,j_C)$, satisfies

$$
j_K+j_A\ge d_1,
\qquad j_K+j_B\ge d_2,
\qquad j_K\le k.
$$

Its total degree is therefore at least

$$
d_1+d_2-k=\dim S-a_1-a_2+2.
\tag{16}
$$

Since the total degree is $q+1$, this proves the complete branch exclusion

$$
\boxed{\qquad
\mathcal S_{a_1,T_1}+\mathcal S_{a_2,T_2}\subset J_b
\quad\Longrightarrow\quad
\dim(T_1+T_2)\le q+a_1+a_2-1.
\qquad}
\tag{17}
$$

No position assumption on $T_1,T_2$ is used. In particular, their intersection may be nonzero, and the two primitive gauges are not chosen independently.

For two full exterior-power blocks, take $a_1=a_2=t=q-3$. Equation (17) becomes

$$
\boxed{\qquad
\Lambda^{q-3}T_1+\Lambda^{q-3}T_2\subset J_b
\quad\Longrightarrow\quad
\operatorname{codim}_R(T_1+T_2)\ge5.
\qquad}
\tag{18}
$$

This excludes unions even when neither individual support reaches the earlier full-block threshold. The omitted mixed monomials between the two supports are not inserted into the multiplier kernel.

## Boundary factor and defect

The boundary of (17) has an exact description. Suppose

$$
\dim S=q+a_1+a_2-1.
\tag{19}
$$

Equality must then hold at every step in (16). Thus $j_K=k$, $j_C=0$, $j_A=d_1-k$, and $j_B=d_2-k$ for every nonzero component. In particular,

$$
\boxed{\qquad
b_0\in
\det K\wedge\Lambda^{d_1-k}A\wedge\Lambda^{d_2-k}B,
\qquad K\subset\operatorname{Ann}_R(b).
\qquad}
\tag{20}
$$

Negative exterior degrees mean that the displayed space is zero. The final inclusion is cohomological, and follows from the stronger literal assertion $Kb_0=0$. Thus, for a class with zero linear annihilator, the boundary union in (19) is also impossible whenever $T_1\cap T_2\ne0$.

For the full-block case, the boundary is support sum of codimension five. Its intersection becomes a common factor after the same single boundary correction. This is a descent to the linear-annihilator branch rather than a claim that every boundary union is impossible.

More generally, put

$$
\Delta=q+a_1+a_2-1-\dim S\ge0.
$$

For each component as above, define nonnegative integers

$$
e=k-j_K,\qquad
m_1=j_K+j_A-d_1,\qquad
m_2=j_K+j_B-d_2.
$$

The exact degree identity is

$$
\boxed{\qquad e+m_1+m_2+j_C=\Delta.\qquad}
\tag{21}
$$

Consequently the normalized cycle has at least $k-\Delta$ factors from $K$ in every component and at most $\Delta$ factors outside $S$. Equation (20) is the zero-defect case. No additional vanishing is asserted when $\Delta>0$.

If $q\ge7$ and $a_1+a_2\le q-2$, the boundary support in (19) has dimension at most $2q-3$. Since (20) is supported on $S$, the generic low-support cycle theorem excludes this boundary as well, after intersecting coefficient opens.

## Scope

The results use the actual coefficient, the actual cycle class, and its unique boundary primitives throughout. They exclude coordinate multiplier kernels of small rank and concrete Schubert union branches, including nonspanning partial unions. They do not assume that an arbitrary excess Grassmannian component contains one of these families.

A monomial degeneration of a general $J_b$ cannot be substituted into the theorem: the corresponding degeneration of $\gamma$ need not retain the generic decomposable-cycle exclusion used in (3). The remaining excess sections may be noncoordinate and need not satisfy either cone inclusion in (14). No general restricted-conormal bound or ten-column separation theorem follows here.
