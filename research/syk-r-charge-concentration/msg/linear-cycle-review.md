# Linear cycle review

## Verdict

The theorem and its stated consequence for generic lower-degree cohomology are correct. No mathematical correction is required. The reviewed result excludes universal polynomial cycles of coefficient degree zero or one as representatives of a nonzero generic class in the requested lower range; it does not establish RC or GCW and does not exclude higher coefficient degrees.

This is a complete independent review of [linear universal cycle](../work/linear-universal-cycle.md), SHA-256 `1956ee8c9b88358b343817dc8711e702509743854b964a5e55f500975ee9ba6e`. The full [entry](../ENTRY.md), [input explanation](../input/README.md), and [fixed conjecture](../input/conjectures.baseline.tex) were read for scope. The proof was checked directly without consulting the other audit or collaborating with its author. The original reading had malformed inline delimiters under hash `5c2377e70d37baa85a8dd433046f58c4dc39c13cbb2364424cb44de8dd04fa43`; the author repaired those delimiters, and the complete current source was reread. That change does not alter the mathematical argument.

## Quantifier and coefficient check

The assumptions are complex scalars, odd integer $q\geq1$, integer exterior degree $0\leq p<N-q$, and a complex-linear map $T:\Lambda^qV\to\Lambda^pV$ satisfying the cycle equation for every $C$ in the full coefficient space. The existence of an admissible $p$ implies $N\geq q+1$, so there is no implicit unhandled case with $q>N$.

Polarization is exact: evaluating at $e_I+e_J$ and subtracting the two individual equations gives

\[
e_I\wedge T(e_J)+e_J\wedge T(e_I)=0.
\]

For a coefficient indexed by a $p$-set $K$ that fails to contain $I$, choose $i\in I\setminus K$. The strict degree bound gives $N-(p+1)\geq q$, exactly the bound needed to select a $q$-set $J$ avoiding $K\cup\{i\}$. In the coefficient indexed by $J\cup K$, the first polarized term vanishes because every nonzero contribution contains $i$. In the second term, a contributing $p$-set $K'$ must avoid $J$ and satisfy $J\cup K'=J\cup K$, which forces $K'=K$. The nonzero sign cannot change the conclusion. This establishes that every surviving output monomial of $T(e_I)$ contains $I$.

This argument includes $p=0$. If $p<q$, no $p$-set contains $I$, so $T=0$. If $p\geq q$, writing $r=p-q$ gives a unique complement-supported $\beta_I$ with $T(e_I)=e_I\wedge\beta_I$: exterior multiplication by $e_I$ is a signed bijection from basis $r$-monomials avoiding $I$ to basis $p$-monomials containing $I$.

## Sign and connectivity check

For disjoint $I,J$, interchanging the two degree-$q$ factors introduces $(-1)^{q^2}=-1$. No factor $\beta_I$ is moved across another factor. Consequently the polarized equation is precisely

\[
e_I\wedge e_J\wedge(\beta_J-\beta_I)=0.
\]

Fix an $r$-set $R$ avoiding $I\cup J$. The coefficient of the union monomial isolates $e_R$ in the difference: any other contributing $r$-set must avoid $I\cup J$ and have the same union, hence must equal $R$. The orientation sign multiplying its two coefficients is identical. Thus $b_{J,R}=b_{I,R}$, with no residual sign convention.

For fixed $R$, the relevant disjointness graph has ground-set size

\[
M=N-r=N-p+q\geq2q+1.
\]

The source supplies a valid elementary connectivity proof. Any two $q$-sets admit a sequence of single-element replacements. Consecutive distinct sets have union of size $q+1$; its complement has size $M-q-1\geq q$, allowing a $q$-set disjoint from both. Every replacement is therefore connected by a two-edge path. The proof works at the smallest permitted $M=2q+1$ and also at $q=1$.

It follows that each $b_{I,R}$ has one value $b_R$. In $e_I\wedge\sum_Rb_Re_R$, terms meeting $I$ vanish and terms avoiding $I$ reproduce $T(e_I)$ exactly. This constructs one fixed $\beta$ and proves the formula for all $C$ by linearity.

Uniqueness is also valid. A nonzero coefficient of $\beta$ indexed by $R$ can be isolated using any $q$-set disjoint from $R$; existence only requires $N-r\geq q$, which is weaker than the available bound. Distinct surviving monomials cannot contribute to the same union. The converse follows from $C\wedge C=(-1)^{q^2}C\wedge C=-C\wedge C$ over $\mathbb C$.

The case $p=q$ is covered by $r=0$: the disjointness graph forces the scalar $\beta_I$ to be constant. The largest allowed degree $p=N-q-1$ is covered by the equality $M=2q+1$. No limiting or asymptotic argument is used.

## Excluded boundary check

The proof should retain its strict range. An independent exact example shows that the conclusion can fail at $p=N-q$. Take $q=3$, $N=6$, and $p=3$, choose the complementary triples $A=\{1,2,3\}$ and $B=\{4,5,6\}$, and define $T(e_A)=e_A$, $T(e_B)=e_B$, and $T(e_I)=0$ for every other triple $I$. For any $C$, the only potentially nonzero terms in $C\wedge T(C)$ come from the pair $(A,B)$; they cancel because degree three is odd. Thus $T$ is a universal linear cycle. It is not $C\mapsto C\wedge\beta$ for constant $\beta\in\Lambda^0V$, since it is not a scalar multiple of the identity.

This example lies outside the theorem and outside the lower GCW range. It verifies a genuine boundary hazard without contradicting the result. Graphically, the disjointness graph on triples of a six-element set consists of separate complementary pairs, exactly where the source's propagation argument would stop.

## Generic passage check

Write $S=\mathbb C[c_I]$, $F=\operatorname{Frac}(S)$, and $\mathcal C=\sum_Ic_Ie_I$. The universal differential has entries in $S$ and coefficient degree one. Its rank over $F$ is the generic rank, because a largest nonzero minor stays nonzero on a nonempty Zariski-open set and every larger minor is the zero polynomial. Applying this to the incoming and outgoing maps simultaneously identifies generic cohomology dimension with the dimension over $F$.

Suppose the generic cohomology in a requested lower degree is nonzero, and choose an $F$-cycle $z$ whose class is nonzero. A common nonzero polynomial denominator $f$ gives $a=fz\in S\otimes\Lambda^pV$. The equation $\mathcal C\wedge a=0$ holds in $S$, since the inclusion $S\hookrightarrow F$ is injective. Its class over $F$ remains nonzero because $f$ is invertible there.

Decompose the finite polynomial vector as $a=\sum_da_d$ by coefficient degree. Each $\mathcal C\wedge a_d$ has degree $d+1$, so each is separately zero. If every $a_d$ were an $F$-boundary, their finite sum would also be an $F$-boundary. Hence at least one homogeneous component represents a nonzero $F$-class; no homogeneity assumption on its possible rational primitive is needed.

The constant component vanishes: for a nonzero constant $\alpha$, choose one nonzero coefficient on a $p$-set $K$ and a disjoint $q$-set $J$. Its coefficient in $e_J\wedge\alpha$ cannot cancel, by the same uniqueness of the complementary source set. Such $J$ exists because $p+q\leq N$. The degree-one component is exactly a complex-linear map of the universal coefficients, so the theorem makes it the polynomial boundary $\mathcal C\wedge\beta$ with constant $\beta$. Therefore some nonboundary homogeneous component must have coefficient degree at least two.

Here “generic rank defect” in the source is used in its cohomological sense: failure of generic exactness in the requested degree. An isolated comparison of one map rank with a prescribed target should be converted to cohomology using the incoming map as well, or by choosing the first failure in a residue. The argument above establishes the intended implication directly from nonzero generic cohomology and does not rely on independent maximal rank for the two matrices.

## Scope for the fixed target

Every nonnegative lower GCW degree obeys $p<(N-q)/2$, which implies $N>q$ and $p<N-q$. At $N=q$ there is no requested lower degree, so the application is vacuous rather than exceptional. RC requests a subset of those lower-degree vanishings, namely the nonzero-index residues. The result therefore applies to any potential RC defect in such a degree as well.

The report does not identify fixed-parameter RC with GCW at odd $N$, does not constrain the allowed closed-window endpoints, and does not treat a special nongeneric form as a refutation. The theorem only restricts the coefficient degree needed by a universal polynomial representative of a generic defect. It cannot eliminate such a defect without additional control of degree two and higher.

No numerical test or external classification was needed: the coefficient argument covers every quantified case, and the excluded-boundary example is checked directly in the exterior algebra. No source, input, or project instruction was edited in this review.
