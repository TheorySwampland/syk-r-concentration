# Review of the Laughlin common block quotient

Date: 2026-10-08. Reviewer: `/root/ballot_generic_multiplier`. Verdict: **PASS**, with no required correction.

The reviewer read the complete [frozen source](laughlin-common-block-quotient.md), including the fixed-target universality and both parity-dependent consequences, and independently verified its SHA-256:

`b836cd23d5f8bd787204f17d3b9dd2cd0ab77842d912ac32b2f0eb0dbb20fb4a`.

The reviewer and the two component reviewers were uninvolved in the construction. The [exterior Koszul bridge](exterior-strength-koszul-bridge.md) was read completely beforehand; the block argument needed here was checked again within this source. No strength hypothesis or external universality theorem is substituted for the explicit common quotient. No numerical scan, rank experiment, symbolic replay, or certificate replay was used. Only this review file was written.

## Degree and retained orbital

For positive odd $m$, $\Delta_r^m$ is alternating. The coefficient of $z^j$ in $\prod_a(1-zu_a)^m$ is symmetric, homogeneous of total degree $j$, and has separate degree at most $j$. Thus equation (1) defines an actual $r$-form in $V_{m,J}$, of total polynomial degree $m\binom r2+j$. The fact that some high adjacent coefficients can vanish for small $m$ causes no problem: all conclusions concern sufficiently large $m$, and the later coefficient proof establishes the required nonvanishing.

The chosen base $H=rJ+3$ satisfies $H\ge3$ and $H>rJ$. Every proper offset prefix is the specified positive power $P_{b,a}>J$. The last offset $j_b-P_{b,r-1}$ is therefore strictly negative, and the first is strictly positive.

The inequality $m>rD+J$ implies $m>2D$. Hence the band intervals centered at $(a-1)m$ are disjoint and ordered. The offsets within every band are distinct: the first and intermediate bands use strictly increasing powers or consecutive-power differences, and the last-band power differences exceed the full possible color difference $J$. Consequently all retained source orbitals are distinct.

The first-band indices are positive and the last-band indices are less than $d_0=m(r-1)$. Band ordering places every intermediate index between these endpoints. Thus all retained orbitals lie in the physical interval $[0,d_0]$, even before using the extra $J$ orbitals allowed by $V_{m,J}$. These inequalities also hold at the edge case $r=2,J=0$.

## Separation of every mixed subset

Equation (8) applies to an arbitrary set of exactly $r$ retained orbitals. It does not assume that the set contains one orbital from each band. Thus subsets with repeated bands are included.

Let

\[
c=\sum_bj_b\varepsilon_{b,r}-h.
\]

Because at most $r$ labels are selected, $-J\le c\le rJ$, so $|c|<H$. If the offset sum equals $h$, equation (8), reduced modulo $H$, forces $c=0$. The remaining coefficients of distinct positive powers of $H$ are all in $\{-1,0,1\}$. Successive division and reduction modulo $H$ therefore forces each coefficient to vanish. There is no carry ambiguity, since $H\ge3$.

It follows that $\varepsilon_{b,a}=\varepsilon_{b,a+1}$ for every block and neighboring pair of bands. Each block is entirely present or absent. Exactly $r$ selected labels therefore give exactly one complete block, and $c=0$ makes its color equal to $h$.

It remains to justify applying this offset argument to total degrees. If the selected band sum differs from $\binom r2$, that difference is a nonzero integer. Equality with the total degree of $A_h$ would then imply

\[
m\le\left|h-\sum_{b,a}\varepsilon_{b,a}\delta_{b,a}\right|
\le J+rD,
\]

contrary to equation (7). If the band sum agrees, equality of total degrees is exactly the offset equation just analyzed. Thus every unintended retained $r$-subset has zero coefficient by homogeneity alone. No unproved description of the full Vandermonde support is needed.

## Finite flow and unique leading coefficient

The ascending Vandermonde has the exact factorization

\[
\Delta_r(U)^m=
\prod_a u_a^{(a-1)m}\prod_{a<c}(1-u_a/u_c)^m.
\]

Choosing exponents from these binomial factors and from $\prod_a(1-zu_a)^m$ gives precisely (10)–(11), including the sign $(-1)^{N+j}$, where $N=\sum_{a<c}n_{ac}$. There is no factorial arising from the alternating-to-Slater convention at this step: this is an ordinary monomial coefficient.

Summing the exponent equations through a proper prefix cancels all internal edges and yields

\[
P_a=K_a+\sum_{b\le a<c}n_{bc}.
\]

Every quantity on the right is nonnegative. Each edge crosses at least one cut and is bounded by the corresponding fixed $P_a$, while $k_a\le j$. Hence the flow set is finite independently of $m$. Using the polynomial binomial coefficient $\binom m n$ correctly incorporates all small positive integer values as well: if $n>m\ge0$, that term is zero.

The degree of an individual nonzero polynomial summand is $N+j$. Summing over all cuts gives

\[
N\le\sum_{a<c}(c-a)n_{ac}
=Q-\sum_{a<r}(r-a)k_a\le Q.
\]

Equality $N=Q$ requires both inequalities to be equalities. Thus all $k_a$ with $a<r$ vanish, $k_r=j$, and every nonzero edge is adjacent. The prefix equations then force $n_{a,a+1}=P_a$. This is an admissible flow: its exponent equations recover $\delta_1=P_1$, $\delta_a=P_a-P_{a-1}$ for $1<a<r$, and $\delta_r=j-P_{r-1}$.

There is therefore exactly one summand of degree $Q+j$. Its leading coefficient is

\[
\frac{(-1)^{Q+j}}{j!\prod_{a<r}P_a!},
\]

which is nonzero. This verifies both claims in equation (15) and excludes cancellation of the leading term.

Each retained coefficient is consequently a fixed nonzero polynomial in $m$. Finitely many such polynomials have only finitely many roots. Combining a bound on those roots with equation (7) gives a threshold valid for **every** sufficiently large positive integer $m$, and hence every sufficiently large odd $m$. The offsets and finite coefficient sums depend only on the fixed $r,J,t$, so the threshold has exactly the stated dependence. The coefficient argument does not require nontriangularity.

## One common map and fixed target

Within each block, the band ordering makes the selected orbital sequence increasing. Its increasing Slater coefficient is therefore exactly the monomial coefficient computed above, with positive identity-permutation sign. Since retained orbitals of different blocks never coincide, the separate normalizations by $F_b(m)^{-1}$ can all be assigned within one linear map. Every target basis vector has a nonzero source preimage, so this map is surjective.

The degree separation already excludes all other retained subsets in every $A_j$. Multiplying the first target orbital of a block by $F_b(m)^{-1}$ therefore changes its surviving coefficient to one and affects no other block. This proves the common identities (3), simultaneously for all colors. Extending the map by zero on additional source directions preserves this same quotient.

For fixed-target universality, $n<r$ is correctly handled separately by the zero map. When $n\ge r$, take $t=\binom nr$ and allocate one block of each color to each increasing target $r$-subset. Sending one basis vector of that block to $g_{j,I}e_{i_1}$ and the others to their corresponding target basis vectors sends its volume to $g_{j,I}e_I$. Zero coefficients are allowed. These assignments define one linear map on the direct sum of all blocks, and postcomposition with the common quotient realizes the entire ordered tuple simultaneously.

The quotient threshold depends on $r,J,\binom nr$, while the target coefficients enter only in this final postcomposition. Thus the threshold is independent of the requested tuple. The final map need not be surjective, and the source correctly makes no such requirement for universality.

## Even Koszul grading and degeneration

For even $r$, multiplication by volumes on distinct blocks commutes without an exterior parity sign. In one color, fix a sector with $s$ partial blocks of total degree $a\ge s$ and $h$ full blocks among the remaining $t-s$ blocks. Its physical degree is $p=a+rh$. Since $r\ge2$,

\[
s+2h\le a+rh=p<t
\]

implies negative weight $2h-(t-s)<0$ for the tensor product of standard $\mathfrak{sl}_2$ modules. The total raising operator is injective at that weight. This proves multiplication by the one-color block sum is injective for every coefficient degree $p<t=K+1$.

The grading in the subsequent Koszul argument is correct. A Koszul generator has internal degree $r$, so the middle term in (17), with coefficient degree $p$, has internal degree $p+r$. In the one-color two-term complex, $H_1$ is the annihilator shifted by $r$; its internal degree is at least $t+r$. Its $H_0$ is a quotient of a nonnegatively graded exterior algebra. Künneth for the tensor product over colors expresses total $H_1$ using one such annihilator factor and $H_0$ factors in all other colors. Thus total $H_1$ has internal degree at least $t+r$, equivalently coefficient degree at least $t$.

This checks exactness at the actual middle term, including the incoming map from $\Lambda^2\mathbb C^{J+1}\otimes\Lambda^{p-r}V$. It is not merely a rank assertion about the outgoing map. Negative coefficient degrees contribute zero. Tensoring with an arbitrary spectator exterior algebra only adds nonnegative degree, so the same vanishing range remains valid.

The transfer from quotient to source is also valid. Choose a linear section of the surjective quotient and identify $V_{m,J}=W\oplus Z$. Scaling $Z$ by $\tau$ gives polynomial coefficient matrices, with special fiber the block tuple on $W$ and spectators $Z$. For every nonzero $\tau$, the scaling is invertible and all resulting tuples are equivalent to the original tuple by a degree-preserving exterior-algebra automorphism.

The even generators commute in every fiber, so the incoming and outgoing maps form an actual complex throughout the family. In a fixed degree its middle homology dimension is the constant term dimension minus the two differential ranks, hence is upper semicontinuous. Vanishing at $\tau=0$ gives vanishing at a nonzero parameter; equivalence then gives vanishing for the original tuple. Taking the single quotient with $t=K+1$ covers every $0\le p\le K$. Further spectators can be included in the quotient kernel, with the same threshold.

In particular, $J=2,K=r$ yields the stated own-degree three-coefficient Koszul equality with arbitrary exterior coefficients, not merely coefficients in the generator span.

## Odd physical cohomology

For odd $q$, $C\wedge C=0$ for every degree-$q$ exterior form in characteristic zero. Thus both the original form and every member of the scaling family define genuine differentials of physical degree $q$.

On one $q$-dimensional block, the complex splits into the contractible pair $1\mapsto\operatorname{vol}$ and the zero-differential partial degrees $1,\ldots,q-1$. The parity of the differential is odd, so exterior multiplication by the sum of block volumes has exactly the graded tensor-product signs.

The cohomology statement can be checked without regrading the physical degree as a degree-one complex: the contracting homotopy on the pair sends $\operatorname{vol}$ to $1$ and has degree $-q$. In a tensor summand with at least one contractible pair, its graded extension anticommutes with the other odd differentials and contracts that whole summand. The only surviving summand therefore uses a partial exterior degree in every block. Its physical degree is at least $t=K+1$.

Spectator degrees are nonnegative, so adding arbitrary spectators cannot create cohomology below $t$. The same scaling degeneration then transfers this vanishing to the original $C_m$. The dimension formula in the source explicitly subtracts the ranks of both

\[
\Lambda^{p-q}V_m\xrightarrow{C_m\wedge-}\Lambda^pV_m
\quad\text{and}\quad
\Lambda^pV_m\xrightarrow{C_m\wedge-}\Lambda^{p+q}V_m.
\]

Thus the conclusion retains the actual incoming image. In particular, once $K\ge q$ it correctly proves cohomology vanishing rather than the impossible assertion that the outgoing map is injective in degree $q$. Upper semicontinuity applies because the composition is zero in every fiber. This establishes equation (18), uniformly under finite spectator enlargement.

## Acceptance boundary

The review accepts the explicit common coordinate quotient for every fixed $r\ge2,J\ge0,t\ge1$ and all sufficiently large odd $m$; fixed-target tuple universality with coefficient-independent threshold; even-order bounded coefficient-degree Koszul exactness; and odd-order cohomology vanishing in every fixed physical degree range, with actual incoming images and arbitrary finite spectators.

The cutoff is fixed before $m$ grows. Neither the proof nor this review permits choosing a cutoff proportional to $\dim V_m$ while retaining the same eventual threshold. Consequently the result does not establish the moving concentration window or universal RC. The construction is direct and does not depend on a claim about exterior strength or its closedness.

Two uninvolved contributors independently read the whole frozen source. One concentrated on the signed-digit separation, mixed subsets, coefficient flow, and common normalization; the other concentrated on universality, both complexes, spectators, and degeneration. Both reported PASS. The reviewer separately checked the complete argument and reread this review before freezing it.
