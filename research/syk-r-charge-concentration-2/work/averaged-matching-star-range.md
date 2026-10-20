# Averaged matching improves the odd-star wall range

Date: 2026-10-20. Author: Lacia.

Status: complete new deduction within this exploration, awaiting independent review. It strengthens the range of the [odd-star reconstruction theorem](higher-star-route.md) at the two relevant walls. It supplies no coefficient meeting the resulting sufficient corank bound and no additional unconditional RC parameter.

Continuation: the [two-block construction](star-construction-route.md) proves the same wall bound throughout $q\ge3r$, and the later [unified monomial proof](unified-star-route.md) extends the full binomial bound to every larger ambient dimension and either star parity. This note retains the matching method and its independent sufficient range.

## Result

Let $r\ge3$ and $q$ be odd integers satisfying

\[
q\ge Q_r:=
\max\left\{3r+1,\left\lceil\frac{r^2+r-3}{2}\right\rceil\right\}.
\tag{1}
\]

Set

\[
S_r(q)=\binom{q+r+2}{r}.
\tag{2}
\]

The following statements hold on nonempty opens in the full coefficient spaces, chosen before the class or representative.

* At $n=3q+2$, for every $\alpha\in\Lambda^{q+1}W\setminus\beta W$, the actual primary division domain satisfies
    \[
    \operatorname{codim}\{\gamma\in\Lambda^{q-1}W:
       \alpha\gamma\in\beta\Lambda^qW\}\ge S_r(q).
    \tag{3}
    \]
* At $n=3q+1$, for every $\alpha\in\Lambda^{q+1}W\setminus\beta W$, the actual secondary division domain satisfies
    \[
    \operatorname{codim}\{\epsilon\in\Lambda^{q-2}W:
       \epsilon\alpha\in\beta\Lambda^{q-1}W\}\ge S_r(q).
    \tag{4}
    \]

Consequently a single actual wall coefficient on $3q+2$ variables with raw degree-$(q+1)$ multiplication corank at most

\[
(3q+2)+S_r(q)
\tag{5}
\]

would prove generic degree-$(q+1)$ vanishing at $3q+3$. Alternatively, an actual pair of primary coefficients on the even seed with common kernel dimension at most $S_r(q)$ would suffice after a generic secondary coefficient is added. These are sufficient conditions, not assertions of their premises.

For $r=5$, the new range begins at odd $q=17$, rather than $q=29$ in the general-dimensional greedy-matching argument. For $r=7$, it begins at $q=27$, rather than $q=55$.

## Averaged matching lemma

Let $U$ have dimension $u\ge r(r+2)$, and let $K\subset\Lambda^rU$ have codimension $c$. If

\[
(r+2)c<\binom ur,
\tag{6}
\]

then $K$ contains a coefficient $\omega$ for which $H_\omega^{r+1}=0$.

The proof starts with the diagonal Grassmannian degeneration of $K$ to a monomial subspace $K_0$ from the odd-star note. Its monomial family $\mathcal F$ has exactly $c$ missing $r$-subsets. Choose uniformly an ordered collection of $r+2$ pairwise disjoint $r$-subsets of $[u]$. Such collections exist by the dimension assumption. Each member of the collection is marginally uniform among all $\binom ur$ subsets. Thus the expected number of members missing from $\mathcal F$ is

\[
\frac{(r+2)c}{\binom ur}<1.
\]

An integer-valued nonnegative random variable with expectation less than one cannot always be at least one. Some collection therefore consists entirely of monomials of $K_0$.

The sum $\omega_0$ of these $r+2$ disjoint volumes has tensor-product cohomology beginning in degree $r+2$. In particular $H_{\omega_0}^{r+1}=0$, including the incoming space $\omega_0U$. Openness of exactness and a regular lift from the Grassmannian limit give a coefficient in $K$ with the same vanishing. This is an existence proof for every subspace of the stated codimension; no assumption that $K$ is general is used.

This replaces only the greedy matching estimate in the reconstruction theorem. The actual primitive compatibility and its incoming boundary are unchanged.

## Wall inequality

Both the primary and secondary applications in (3)–(4) use quotient dimension

\[
u=2q+r+3,\qquad R=\binom{u-q-1}{r}=S_r(q).
\tag{7}
\]

The second inequality in (1) says exactly that $u\ge r(r+2)$, so the averaging experiment is available.

The first inequality in (1) implies

\[
\frac{\binom ur}{R}
=\prod_{i=0}^{r-1}
\frac{2q+r+3-i}{q+r+2-i}
\ge
\left(\frac{2q+r+3}{q+r+2}\right)^r
\ge
\left(\frac{7r+5}{4r+3}\right)^r.
\tag{8}
\]

The first product inequality holds because the numerator exceeds the denominator and the individual ratio increases as $i$ increases. The last ratio increases with $q$, so its minimum in the stated range occurs at $q=3r+1$.

For $r\ge3$,

\[
(7r+5)^2-3(4r+3)^2=r^2-2r-2>0.
\]

Thus the right side of (8) is greater than $3^{r/2}$. For odd $r\ge3$ one has $3^{r/2}>r+2$: the case $r=3$ is $3\sqrt3>5$, and increasing $r$ by two multiplies the left side by three, more than the required increase of two on the right. Therefore

\[
(r+2)R<\binom ur.
\tag{9}
\]

Every star subspace of codimension $c<R$ now satisfies the averaged matching lemma.

## Remaining reconstruction estimate

The odd-star proof also requires

\[
c<\binom{u-r-1}{r}-(u-1),
\tag{10}
\]

so that a general second coefficient $\eta\in K$ makes $\omega\eta:U\to\Lambda^{2r+1}U$ injective. This condition remains valid in the improved range.

Indeed, at (7), repeated Pascal identities give

\[
\begin{aligned}
\binom{u-r-1}{r}-R
&=\binom{2q+2}{r}-\binom{q+r+2}{r}\\
&=\sum_{j=q+r+2}^{2q+1}\binom{j}{r-1}\\
&\ge(q-r)\binom{q+r+2}{r-1}\\
&\ge(q-r)(q+r+2)>2q+r+2=u-1.
\end{aligned}
\tag{11}
\]

The penultimate inequality uses $1\le r-1\le q+r+1$; the last follows already from $q-r\ge2$. Thus $c<R$ implies (10).

The fixed quotient injection used to obtain literal compatibility has source degree $2r+1$. The inherited small-injection seed works in dimension $q+4r+4$, and

\[
u=2q+r+3\ge q+4r+4
\]

is precisely $q\ge3r+1$. Also $2r+1\le q-1$. Hence this input remains within its proved range.

For the primary application the support dimension is $k=q-1-r\ge2r$, so the bad-support locus has codimension at least two. The same saturated-kernel and pole-residue argument in the odd-star note extends the correction globally. For the secondary application $k=q-2-r\ge2r-1$, and the inherited all-line injection makes the primitive regular on all its support domains. The final nonzero quotient multiplication rank is $R$ in either case. These checks establish (3)–(4) with the improved range; no other part of the argument requires $q\ge r(r+1)-1$.

## Numerical consequence

The table uses the least odd $q$ satisfying (1). All entries are exact integer binomial evaluations.

| Star degree $r$ | First odd $q$ | Quotient dimension $u$ | Primary or secondary bound $S_r(q)$ | Sufficient raw wall corank |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 11 | 28 | 560 | 595 |
| 5 | 17 | 42 | 42,504 | 42,557 |
| 7 | 27 | 64 | 8,347,680 | 8,347,763 |
| 9 | 45 | 102 | 7,575,968,400 | 7,575,968,537 |
| 11 | 65 | 144 | 7,778,680,504,140 | 7,778,680,504,337 |

For fixed $q$, intersect the finitely many relevant coefficient opens before choosing $\alpha$, and use the strongest available $S_r(q)$. The odd degrees allowed by (1) can grow on the order of $\sqrt{2q}$. The resulting bound is much larger than the quadratic one, but it is still only a lower bound on coefficient action. No comparison with an unproved upper bound on wall homology is made.
