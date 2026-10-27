# Decomposable-symbol centroid stratum

Date: 2026-10-27. Author: Lacia.

Status: a large restricted-centroid family for actual exterior operators, its maximality under a kernel-containment hypothesis, and a uniform dimension estimate showing that its coefficient union is proper. This does not classify all restricted centroids or all solutions of the mirror quadrics.

The [unit entry](../ENTRY.md) was reread in full for this continuation. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation is used.

## Actual family

Let $q\ge5$ be odd, set $N=3q-3$ and $E=\Lambda W$, and put $X=E^{q-3}$ and $B=E^q$. Fix any $D\in X$ for which multiplication $D:B\to E^{2q-3}$ is invertible. Write $M=D^{-1}$ and $C_a=M(a\mathbin{\cdot})$.

For a nonzero decomposable $a\in X$, define

$$
K_a=\ker C_a=\operatorname{Ann}(a)_q,
\qquad L_a=K_a+D E^3\subseteq B.
\tag{1}
$$

The operator $C_a$ is a restricted wedge-product centroid on $L_a$:

$$
\boxed{uC_av=(C_au)v\qquad(u,v\in L_a).}
\tag{2}
$$

Indeed, write $u=k+D\theta$ and $v=l+D\eta$ with $ak=al=0$. Then $C_au=a\theta$ and $C_av=a\eta$. The two sides of (2) both equal $Da\theta\eta$. This calculation actually applies to every $a$, without decomposability.

Taking $u=v=\beta$ in (2), and using odd exterior degree, gives $\beta C_a\beta=0$ for every $\beta\in L_a$. Thus this is a same-coefficient mirror family. The converse is not asserted.

For decomposable $a$, multiplication by $a$ on $B$ has rank $\binom{2q}{q}$. Moreover $C_a(DE^3)=aE^3$, of dimension $\binom{2q}{3}$. Consequently

$$
\boxed{
\operatorname{codim}_B L_a
=R_q:=\binom{2q}{q}-\binom{2q}{3}.
}
\tag{3}
$$

The restriction $C_a|_{L_a}$ is not scalar: it kills the nonzero space $K_a$ but is nonzero on $DE^3$.

This family already disproves scalar restricted-centroid rigidity based only on the size of the subspace. Uniformly for odd $q\ge7$,

$$
\boxed{\dim L_a>\frac34\dim B.}
\tag{4}
$$

Indeed,

$$
\frac{\binom{3q-3}{q}}{\binom{2q}{q}}
=\prod_{j=0}^{q-1}\frac{3q-3-j}{2q-j}
\ge\left(\frac{3q-3}{2q}\right)^q
\ge\left(\frac97\right)^q>4.
$$

The last strict inequality follows from $q\ge7$ and $(9/7)^3>2$. Since $R_q<\binom{2q}{q}$, (3) implies (4). The construction does not by itself show that $L_a$ is the kernel of a commutator or that it contains a coefficient satisfying the full lower gap.

## Maximality with the kernel retained

For decomposable $a$, the exact double-annihilator statement in the relevant degree is

$$
\boxed{\operatorname{Ann}(K_a)_q=aE^3.}
\tag{5}
$$

Choose a basis so that $a$ is the volume of a $(q-3)$-dimensional coordinate subspace. Then $K_a$ is spanned by the degree-$q$ monomials meeting that subspace. Every element of $aE^3$ annihilates them. Conversely, suppose a degree-$q$ form $z$ has a nonzero monomial coefficient whose support omits one of the basis vectors occurring in $a$. Choose a degree-$q$ monomial disjoint from that support and containing the omitted vector. This is possible because $N-q\ge q$. It belongs to $K_a$, and the coefficient of their union in its product with $z$ is nonzero. Thus $z$ does not annihilate $K_a$, proving (5).

Now suppose $L\subseteq B$ contains $K_a$ and $C_a$ satisfies the centroid identity on $L$. Testing one argument in $K_a$ gives $C_aL\subseteq\operatorname{Ann}(K_a)_q=aE^3$. If $C_av=a\theta$, then $a(v-D\theta)=0$, so $v\in L_a$. Hence

$$
\boxed{
K_a\subseteq L,\quad uC_av=(C_au)v\ (u,v\in L)
\quad\Longrightarrow\quad L\subseteq L_a.
}
\tag{6}
$$

Thus $L_a$ is the unique largest restricted-centroid subspace containing $K_a$. The kernel-containment hypothesis is essential to this statement.

## Charging the coefficient union

Decomposable source lines form $\operatorname{Gr}(q-3,W)$, of dimension $2q(q-3)$. Formula (3) is constant on this Grassmannian. The incidence of pairs $([a],[\beta])$ with $\beta\in L_a$ therefore has dimension

$$
2q(q-3)+\dim B-R_q-1.
$$

Uniformly for every odd $q\ge5$,

$$
\boxed{R_q>2q(q-3).}
\tag{7}
$$

To prove this without an instance calculation, use

$$
R_q\ge\binom{2q}{4}-\binom{2q}{3}
=\binom{2q}{3}\frac{2q-7}{4}.
$$

After division by $2q$, the right side is $(2q-1)(2q-2)(2q-7)/24$. For $q\ge5$, this is at least $3(q-2)>q-3$, proving (7).

It follows that

$$
\boxed{
\bigcup_{[a]\in\operatorname{Gr}(q-3,W)}\mathbb P(L_a)
\text{ is a proper closed subset of }\mathbb P(B).
}
\tag{8}
$$

The spaces $L_a$ form a vector bundle of constant rank, and its projectivization maps properly from the projective Grassmannian incidence, which proves closedness. The dimension estimate proves properness. Allowing the full central-invertible $D$ to vary adds exactly $\dim X$ to the incidence and target dimensions, so the same strict non-dominance holds in the full coefficient-pair space. The relative projection remains proper over that open.

This also excludes one precise invisible-plane stratum from the [source-plane incidence](20261027-source-plane-rank-incidence.md#exact-invisible-plane-criterion). Suppose $P=\langle D,a,b\rangle$ contains a decomposable $a$, put $L=\ker[C_a,C_b]$, and assume $K_a\subseteq L$. If $P$ is invisible, its centroid condition on $L$ and (6) force $L\subseteq L_a$. Every corresponding coefficient $\beta\in L$ then lies in the proper union (8). Equivalently, the containment assumption says that $C_b$ preserves $\ker C_a$.

No conclusion is drawn for invisible planes whose commutator kernel does not contain $K_a$, for nondecomposable symbols, or for mirror solutions outside $L_a$. In particular, (8) is not a dimension estimate for the full locus $\{\beta:\beta C_a\beta=0\}$. The lower-gap open may be intersected with the incidence without changing its non-dominance, but no lower-gap witness inside an individual $L_a$ is needed or claimed.
