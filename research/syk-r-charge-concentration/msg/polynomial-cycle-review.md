# Polynomial cycle review

## Verdict

The support lemma, the exterior-degree-$q$ polynomial-cycle theorem, and both stated consequences are correct under their stated conditions. No mathematical correction is required. The result excludes bounded coefficient degrees for a potential generic defect; it does not prove generic exactness or RC.

This is a complete independent review of [polynomial universal cycle](../work/polynomial-universal-cycle.md), SHA-256 `0ad1a476a71d782819b672ec71bc91c0563de9f4b7e9a33cd54d98be32197ce0`. The reviewer did not participate in the support-lemma derivation, complementary-pair argument, or connectivity estimate. The whole frozen source was read. Scope uses the previously fully read [entry](../ENTRY.md), [input explanation](../input/README.md), and [fixed conjecture](../input/conjectures.baseline.tex). This report does not rely on the other authors' endorsements.

## Support lemma

Let coefficient degree $d\geq1$ and exterior degrees $q\geq1$, $p\geq0$ be integers. Over $\mathbb C$, every homogeneous polynomial map has a unique symmetric $d$-linear polarization $D$ with $T(C)=D(C,\ldots,C)$. Polarizing the degree-$(d+1)$ equation gives

\[
\sum_{a=0}^d X_a\wedge D(X_0,\ldots,\widehat{X_a},\ldots,X_d)=0.
\]

The scalar normalization of polarization contributes one common nonzero factor and therefore has no effect on this identity. Oddness of $q$ is not needed here.

Suppose a coefficient monomial $c_{I_1}\cdots c_{I_d}$ contributes on exterior support $K$, but none of the $I_a$ is contained in $K$. Choose $i_a\in I_a\setminus K$. The union of $K$ with these witnesses has size at most $p+d$, including when some witnesses coincide. The hypothesis $N\geq p+q+d$ therefore supplies a $q$-set $J$ disjoint from that union, also at equality in the dimension bound.

In the coefficient of $e_{J\cup K}$ in the polarized identity, every term whose leading factor is $e_{I_a}$ vanishes: every nonzero exterior product from that term contains $i_a$, while the target support does not. In the remaining term, a contributing $p$-set $K'$ must avoid $J$ and satisfy $J\cup K'=J\cup K$, so necessarily $K'=K$. Its wedge sign is nonzero. Thus the $e_K$-coefficient of $D(e_{I_1},\ldots,e_{I_d})$ vanishes.

Repeated coefficient factors cause no exception. If the distinct input subsets have multiplicities $m_1,\ldots,m_s$, with sum $d$, then the relevant coefficient in $T$ is $d!/(m_1!\cdots m_s!)$ times the coefficient in $D$. This factor is nonzero over $\mathbb C$. Therefore the source proves the claimed support restriction for every ordinary coefficient monomial, not just squarefree monomials.

For $p<q$, the required containment is impossible. For $p=q$, it forces equality with an input subset, making the $e_I$-component divisible by $c_I$. Consequently

\[
T(C)=\sum_Ic_If_I(c)e_I
\]

with homogeneous polynomial $f_I$ of degree $d-1$. Divisibility follows monomial by monomial in the polynomial ring and does not assert divisibility only as a rational function.

## Coefficient extraction

For odd $q$, the two ordered contributions from a disjoint pair have relative sign $(-1)^{q^2}=-1$. Grouping them gives exactly

\[
\sigma(I,J)c_Ic_J(f_J-f_I)e_{I\cup J}.
\]

There are no diagonal contributions, since $q\geq1$ and $e_I\wedge e_I=0$. Intersecting distinct subsets also contribute zero. Thus equation (7) has the correct pair indexing and sign.

Fix any degree-$(d-1)$ scalar monomial $M$, including repeated factors. A forbidden $2q$-set requires two distinct variables occurring in $M$, because a nonempty $q$-set cannot be disjoint from itself. There are at most $\binom{d-1}{2}$ choices even if multiplicities are counted, and distinct choices may yield the same union. The stated upper bound on distinct forbidden sets is therefore valid. It is zero for $d=1,2$.

Consider the coefficient of $c_Ic_JM$ on support $I\cup J$, where $I,J$ are disjoint and that union is not forbidden. The chosen unordered pair contributes exactly $\sigma(I,J)(a_J(M)-a_I(M))$. Multiplying ordinary polynomials by $c_Ic_J$ shifts exponents; it does not create a multiplicity factor, including when $M$ itself contains either variable.

Any alternative contributing pair $A,B$ must be a complementary partition of the same union, and $c_Ac_B$ must divide $c_Ic_JM$. Two different such unordered pairs share no member: one member determines its complement uniquely inside the union. Hence neither $A$ nor $B$ equals $I$ or $J$, and both distinct variables must occur in $M$. This would make the union forbidden. This exhausts alternative pairs, including all exponent patterns, and proves equation (9).

## Connectivity and inequality

The graph in the source deletes all disjoint-pair edges whose union is forbidden. For each fixed forbidden $2q$-set and each vertex $I$, at most one edge incident to $I$ is deleted, since the neighbor would have to be the complement of $I$ inside that set. Thus the number of deleted incident edges is at most $m=\binom{d-1}{2}$.

If $I,I'$ differ by one replacement, their union has size $q+1$. Their common neighbors are precisely the $q$-sets in its complement, numbering $\binom{N-q-1}{q}$. At most $m$ neighbors lose the edge to $I$ and at most $m$ lose the edge to $I'$. The union bound of $2m$ is valid even if some neighbors are counted twice. Under a strict excess over $2m$, at least one two-edge path survives. Since single-element replacements connect all $q$-sets, this proves connectivity of the graph after the deletions, rather than merely connectivity of the original disjointness graph.

To check the numerical estimate, let $n=N-2q\geq d\geq1$. For fixed $n-1\geq0$, the binomial coefficient $\binom{q+n-1}{n-1}$ is nondecreasing with $q$. Since $q\geq3$,

\[
\binom{N-q-1}{q}
=\binom{q+n-1}{n-1}
\geq\binom{n+2}{n-1}
=\binom{n+2}{3}
=\binom n3+n^2.
\]

The identity is valid also at $n=1,2$ with the standard zero convention. At $n=1$, necessarily $d=1$, and the lower bound is $1>0=2m$. At $n=2$, $d$ is $1$ or $2$, and the lower bound is $4>0=2m$. For $n\geq3$,

\[
\binom n3+n^2-(n-1)(n-2)=\binom n3+3n-2>0.
\]

The function $(d-1)(d-2)$ on positive integers is nondecreasing, with equal value zero at $d=1,2$. Hence $(n-1)(n-2)\geq(d-1)(d-2)=2m$. This establishes the strict graph inequality for every admitted $d,N,q$, including $N=2q+d$, the smallest allowed odd order $q=3$, and coefficient degrees $d=1,2$.

The proof uses $q\geq3$ in this estimate; it does not inadvertently claim the stronger theorem for all $q\geq1$. The support lemma itself still has the larger stated scope.

## Completion of the theorem

For each fixed scalar monomial $M$, the coefficient $a_I(M)$ is constant along every surviving graph edge and hence at all vertices. All $f_I$ therefore equal one homogeneous polynomial $f$ of degree $d-1$. This proves $T(C)=f(C)C$.

Uniqueness follows directly: if $(f-g)c_I=0$ for every $I$, choosing any variable $c_I$ in the integral domain $\mathbb C[c_I]$ gives $f=g$. The dimension hypothesis guarantees that such variables exist. Conversely, every map $f(C)C$ satisfies the cycle equation because $C\wedge C=0$ for odd $q$ over $\mathbb C$. In exterior degree $p=q$, this is exactly a polynomial boundary, since the incoming differential is multiplication by $C$ from exterior degree zero.

## Generic consequence

At $N=3q+1$ with odd $q\geq3$, $N$ is even. The degree $p=q$ lies strictly below the closed GCW window because $(N-q)/2=q+1/2$. All residue indices are nonzero at even $N$ by the fixed conjecture's index lemma, so this degree is also required by RC. Moreover $N-2q=q+1$, so the theorem applies exactly to every positive coefficient degree $d\leq q+1$.

The source's passage from rational cohomology to polynomial representatives is valid. Put $S=\mathbb C[c_I]$ and $F=\operatorname{Frac}(S)$. A nonzero class in generic cohomology is a nonzero class over $F$, since the incoming and outgoing matrices attain their $F$-ranks on a common nonempty Zariski-open set. Clearing a common nonzero polynomial denominator of a cycle preserves its nonzero class over $F$, because that denominator is invertible in $F$; the resulting polynomial cycle equation holds in $S$ by injectivity of $S\hookrightarrow F$.

The universal differential raises coefficient degree by one, so each homogeneous part of the polynomial representative is separately a cycle. If all parts were rational boundaries, their finite sum would be a rational boundary. Thus at least one homogeneous part remains nonzero in rational cohomology. A constant part is zero: a nonzero coefficient on a $q$-set can be isolated by wedging with a disjoint $q$-monomial when $N\geq2q$. Parts of degrees $1,\ldots,q+1$ are polynomial boundaries by the theorem, and hence rational boundaries. Therefore any remaining nonzero generic class requires a nonboundary homogeneous polynomial cycle of degree at least $q+2$.

This lower bound does not depend on a rational primitive being homogeneous. It does depend on preserving the distinction between a polynomial cycle and a class that is nonzero over $F$, which the source does preserve. It also extends to a nonhomogeneous polynomial cycle of total degree at most $q+1$, by applying the theorem separately to its homogeneous parts.

For the final consequence with $0\leq p<q$, there is no incoming differential. The support lemma rules out positive coefficient degrees through $N-p-q$, and the constant part vanishes whenever $N\geq p+q$. Therefore a nonzero rational kernel, if it exists, yields a nonzero homogeneous polynomial kernel vector of degree at least $N-p-q+1$. At $N=p+q$, the excluded positive-degree range is empty and the lower bound is one; this is consistent. If $N<p+q$, the displayed lower bound is nonpositive and gives no substantive exclusion, also consistent with the source's explicit condition for ruling out constants. No injectivity claim in those ranges follows from the lemma alone.

## Acceptance boundary

Accepted: the all-parameter support lemma under $N\geq p+q+d$, the classification $T=fC$ for odd $q\geq3$ and $N\geq2q+d$, and the necessary coefficient-degree bounds for hypothetical generic defects.

Not supplied by this theorem: an upper bound on the degree of a polynomial representative obtained by clearing a rational kernel vector, an exclusion of cycles above the proven degree range, a witness of generic exactness at $N=3q+1$, or a proof or refutation of full RC. The reviewed source makes none of those stronger claims.

No numerical test was needed: the coefficient extraction and graph argument give exact checks throughout the full quantified range. No source or input file was edited.
