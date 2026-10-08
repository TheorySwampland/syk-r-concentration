# Independent review of quantitative Laughlin collective strength

Date: 2026-10-08. Reviewer: Lacia (`/root/degree_ten_physical_review`). Verdict: **PASS for the complete frozen quantitative source, without correction.** The separately requested combined threshold audit also passes in the scope specified below.

## Source binding

The complete reviewed source is [Quantitative collective strength of the Laughlin coefficient net](laughlin-quantitative-collective-strength.md), SHA-256 `36ab5e1edc52a7e848bce1870a4354a9c885f6aff84042a7863115ca5123a349`. Lacia waited for its freeze notice before reading it, then read the entire file and checked every displayed identity, numerical constant, edge case, and quantifier. The hash remained unchanged at the end of the audit.

The reviewer did not contribute to the new coefficient or restriction construction. A fresh read-only audit by `/root/degree_ten_physical_review/quantitative_partition_rank_review` independently checked the primary partition-rank statement, its applicability over $\mathbb C$, the independent tensor-leg restriction, the base-$n$ argument, and the exact exterior shuffle factor. Its conclusion agrees with this full review. No parameter scan, rank computation, characteristic reduction, symbolic experiment, aggregate edit, or commit was used.

The [common block quotient source](laughlin-common-block-quotient.md), final SHA-256 `b836cd23d5f8bd787204f17d3b9dd2cd0ab77842d912ac32b2f0eb0dbb20fb4a`, was separately read for the explicit-threshold calculation requested by `/root`. The final section below audits that substitution and its inequalities. It does not substitute for the separate fresh whole-source review of the common block theorem. The quantitative-strength theorem itself does not depend on that theorem.

## Adjacent-flow coefficient

For $\Delta_R(x)^m$, the ascending Vandermonde convention gives precisely the root monomial $\prod_i x_i^{m(i-1)}$ and the factors $(1-x_a/x_b)^m$ for $a<b$. Selecting the exponent $k_{ab}$ transfers that amount from variable $b$ to variable $a$. This proves both the offset equation and its prefix form in source equation (5).

Every flow is bounded independently of $m$: an edge crossing a cut contributes to the nonnegative sum $D_\ell\le S$ on that cut. The adjacent flow has multiplicities $D_\ell$ and the stated sign $(-1)^{\sum_\ell D_\ell}$. It is admissible and nonzero when $m\ge2S$.

Fix the long-edge multiplicities $q_{ab}$. The prefix equations uniquely determine each adjacent multiplicity as $D_\ell-z_\ell$. Thus every non-adjacent flow is counted once by a nonzero long-edge tuple. For a feasible tuple and $0\le z\le D\le S$, the exact binomial ratio is

\[
\frac{\binom m{D-z}}{\binom mD}
=\prod_{h=0}^{z-1}\frac{D-h}{m-D+h+1}
\le\left(\frac{2S}{m}\right)^z
\qquad(m\ge2S).
\]

Together with $\binom mq\le m^q/q!$ and

\[
\sum_\ell z_\ell=\sum_{b-a\ge2}(b-a)q_{ab},
\]

this gives exactly equation (8). Signs have not been discarded from the coefficient itself; only the remainder is bounded in absolute value.

There are $L=(R-1)(R-2)/2$ long edges. Because $2S/m\le1$, each long-edge parameter satisfies

\[
\lambda_{ab}=m(2S/m)^{b-a}\le4S^2/m.
\]

Enlarging the feasible set to all nonnegative long-edge tuples makes their absolute sum at most $\exp(\sum\lambda_{ab})-1$. The subtraction removes exactly the adjacent flow. Therefore

\[
\frac{\left|\text{sum of the other contributions}\right|}{|T_0|}
\le\exp(4LS^2/m)-1
\le e^{1/2}-1<1
\]

when $m\ge8LS^2$. For the stated lemma range $R\ge3$, $S\ge1$, this bound also implies $m\ge2S$, so no earlier hypothesis is missing. Strict domination proves coefficient nonvanishing even at equality in the numerical bound.

A zero prefix forces every transfer crossing its cut to vanish and is fully allowed. If all prefixes vanish, only the root monomial remains. The two-variable case has a single adjacent edge and is not being assigned the formula with $L=0$ as a general nonvanishing threshold. The application instead uses $R=r+1\ge3$ and $S\ge3$, so these exceptional bookkeeping cases do not enter its numerical conclusion.

## Actual tensor restriction

Let $a_i=n^{i-1}$ for $i<r$ and $A=\sum_{i<r}a_i$. Then $S=3(n-1)A=3(n^{r-1}-1)$. In every tensor leg the selected exponents are distinct, so projection of the specified basis monomials onto labels $0,\ldots,n-1$, with the other monomials sent to zero, is a well-defined linear map.

The cutoff check is valid. For $i<r$,

\[
0\le e_i(k)\le m(i-1)+S\le mi\le m(r-1),
\]

while the last leg has

\[
0\le m(r-1)-S+j\le e_r(k)\le m(r-1)+j
\le m(r-1)+2.
\]

Here $m\ge S$ follows from source equation (2). No common choice of projection across the tensor legs is needed or asserted.

For a nonzero coefficient vector $c$, choose any $j$ with $c_j\ne0$. Each $A_h$ is homogeneous of total degree $D+h$, where $D=mr(r-1)/2$. The selected tensor coordinate has degree

\[
D+j+3\left(\sum_{i<r}a_i k_i-Ak_r\right).
\]

Its contribution from $A_h$ can be nonzero only if $h-j$ is a multiple of three. Since $h,j\in\{0,1,2\}$, this first forces $h=j$. Equality of the remaining degrees gives equation (12).

Reduction of that equation modulo $n$ makes $k_1-k_r$ a multiple of $n$. It lies in $[-(n-1),n-1]$, so it is zero. Dividing the remaining equation by $n$ and repeating proves $k_i=k_r$ for every $i<r$. Thus every off-diagonal tensor coordinate is zero, including coordinates whose original orbital exponents happen to repeat.

## Nonzero diagonal and uniformity

The additional-variable identity is exact, including its sign:

\[
\Delta_{r+1}(U,v)^m
=\Delta_r(U)^m v^{rm}\prod_{i=1}^r(1-u_i/v)^m,
\]

so extraction of $v^{rm-j}$ gives the form $A_j$ as defined. There is no extra scalar or exterior normalization in this polynomial identity.

For a diagonal label $k$, the offset vector in equation (14) has sum zero. Its first $r-1$ prefixes are nonnegative and at most $3kA\le S$, and its final prefix is $j\le2<S$. This includes $k=0$ and $j=0$, where some or all prefixes vanish. The coefficient domination lemma applies with

\[
R=r+1,\qquad L=\frac{r(r-1)}2,
\qquad
8LS^2=36r(r-1)(n^{r-1}-1)^2.
\]

Hence source equation (2) is exactly the sufficient bound, not an asymptotic replacement for it. Every diagonal coefficient is nonzero. The restricted coefficient of $F$ is that coefficient times $c_j$, and all other $A_h$ have already been excluded by total degree.

The argument works for every nonzero $c$ with the same $r,n,m$ bound. The selected projection may depend on the chosen nonzero component $j$; this is legitimate for a pointwise lower bound holding uniformly over the entire net. It is not a claim that one tensor projection works simultaneously for all coefficient combinations. The proof also rules out a zero resulting form for a nonzero coefficient vector in the stated range, so the definition of collective strength includes dependent tuples correctly.

## Partition rank and shuffle normalization

Lacia checked the definitions and Lemma 11 in Naslund, [*The Partition Rank of a Tensor and $k$-Right Corners in $\mathbb F_q^n$*, pp. 4–7](https://arxiv.org/pdf/1701.04475#page=4), including a visual read of the complete lemma and proof on pp. 6–7. The lemma gives partition rank equal to the number of nonzero entries of a diagonal tensor, with arbitrary nonzero diagonal coefficients over an arbitrary field. It therefore applies over $\mathbb C$. The proof is an induction using coordinate contraction and an annihilator of the singleton factors. Its final printed lines contain notation and inequality slips; the needed comparison is $|A|-|U|\le\rho-|U|$ for a putative rank $\rho<|A|$, yielding the stated contradiction. This does not change the lemma or the source's use of it.

Partition rank uses products across nonempty proper bipartitions, with the partition allowed to vary between summands. Applying independent linear maps on the tensor legs preserves each such factorization, so it cannot increase partition rank. The diagonal restriction with $n$ nonzero entries therefore proves $\operatorname{pr}(\iota_rF)\ge n$. A slice-rank lower bound is not substituted for this conclusion.

With unnormalized antisymmetrization, the exact product formula is

\[
\iota_r(G\wedge H)
=\sum_{\sigma\in\operatorname{Sh}(a,r-a)}
\operatorname{sgn}(\sigma)\,
\sigma\bigl(\iota_aG\otimes\iota_{r-a}H\bigr).
\]

Each of the $\binom ra$ terms is a product across its selected set of tensor legs and the complementary set. Both are nonempty. Thus its partition rank is at most one. There is no additional factorial: the internal permutations in the two antisymmetrizations, together with the shuffles, enumerate the full antisymmetrization once.

For a strength decomposition with $s$ summands, subadditivity and $\binom ra\le M_r$ give

\[
n\le\operatorname{pr}(\iota_rF)\le M_r s.
\]

Taking the minimal integer $s$ and then the minimum over nonzero coefficient vectors proves the exact ceiling in source equation (3). This reasoning includes $r=2$ and either parity of $r$. Only oddness of positive $m$ is required to make each Vandermonde power alternating. The separately accepted ordinary Koszul bridge requires even $r$, as the source states.

For fixed $r$, one may take

\[
n=\left\lfloor
\left(\frac{m}{36r(r-1)}\right)^{1/(2r-2)}
\right\rfloor
\]

once this integer is at least two. It satisfies the sufficient inequality and proves the claimed $\Omega_r(m^{1/(2r-2)})$ lower bound. The result is a quantitative estimate of actual collective exterior strength; it does not make the universality threshold effective.

## Combined explicit threshold audit

This section answers the separate request to combine the proved coefficient estimate with the explicit offsets of the frozen [common block quotient source](laughlin-common-block-quotient.md), SHA-256 `b836cd23d5f8bd787204f17d3b9dd2cd0ab77842d912ac32b2f0eb0dbb20fb4a`. Its full quotient and complex-transfer theorem has a separate reviewer. The calculation here checks that the following explicit bounds meet that construction's coefficient and orbital-separation requirements.

For its fixed parameters $r\ge2$, $J\ge0$, $t\ge1$, write

\[
H=rJ+3,\qquad B=(J+1)t,\qquad
S=H^{B(r-1)}.
\]

Every proper prefix $P_{b,a}$ of a block offset is at most $S$. Its offset entries are a positive power of $H$, the difference of consecutive such powers, or $j_b-P_{b,r-1}$ with $0\le j_b\le J<P_{b,r-1}$. Thus

\[
D=\max_{b,a}|\delta_{b,a}|\le S,
\qquad J<S,
\qquad S\ge3.
\]

Append $-j_b$ as the offset of the extra variable in $\Delta_{r+1}^m$. The resulting prefix list consists of the original positive prefixes and the final nonnegative prefix $j_b$; all are at most $S$. The coefficient estimate therefore proves every retained block coefficient nonzero whenever

\[
\boxed{\quad
m\ge4r(r-1)(rJ+3)^{2(J+1)t(r-1)}.
\quad}
\]

This same bound implies $m>rD+J$: indeed $rD+J<(r+1)S$, which is strictly below $4r(r-1)S^2$ for $r\ge2$ and $S\ge3$. It therefore also enforces the common block source's strict band and total-degree separation. The bound applies to positive odd $m$ and supplies one explicit sufficient threshold for that construction, including all colors simultaneously.

For odd order $q\ge3$ with $J=0$, the retained form is $\Delta_q^m$ itself. The coefficient estimate can use $R=q$ directly rather than adding a variable. Now $S=3^{t(q-1)}$, $L=(q-1)(q-2)/2$, and the sufficient condition improves to

\[
\boxed{\quad
m\ge4(q-1)(q-2)\,3^{2t(q-1)},\qquad m\text{ positive odd}.
\quad}
\]

It still strictly implies $m>qD$, since $D\le S$ and $4(q-1)(q-2)S>q$ in this range. Combined with the common block source's odd-complex transfer, whose full review is separate, this yields $H^p=0$ for $0\le p<t$, including arbitrary finite-dimensional spectators. With $t=K+1$, it gives an explicit sufficient condition for vanishing through physical degree $K$.

Equivalently, whenever

\[
t_m=\left\lfloor
\frac{\log\bigl(m/[4(q-1)(q-2)]\bigr)}{2(q-1)\log3}
\right\rfloor\ge1,
\]

that combined construction gives vanishing through degree $t_m-1$. This is an explicit logarithmic prefix in $m$. It does not control a cutoff proportional to the ambient dimension $m(q-1)+1$, the moving concentration window, or universal RC.

## Scope verdict

Accept the complete quantitative collective-strength theorem, its stated power-law growth, and the separately scoped threshold substitutions above. The proof distinguishes independent tensor-leg maps from a common exterior quotient throughout. Its lower bound is uniform over all nonzero coefficient combinations. No numerical experiment, effective universality constant, or full RC conclusion is required or supplied.
