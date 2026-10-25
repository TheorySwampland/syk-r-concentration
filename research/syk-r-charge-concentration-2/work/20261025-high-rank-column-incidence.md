# High-rank stratum from actual column incidence

Date: 2026-10-25. Author: Lacia.

Status: proved partial rank-stratum bound and generic separation theorem, awaiting independent review. Ten generic actual multipliers separate a high-rank locus whenever the multiplier kernel contains a surjective actual column. A refined bound retains the actual defective-column strata. The [surjective-column correction](20261025-surjective-column-kernel-reduction.md) shows that kernels avoiding the surjective-column open are automatically detected and strengthens this to global high-rank coverage. The remaining obligation is the lower-rank locus inside a fixed surjective column kernel.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. This is a rank-stratum statement rather than a further pointwise multiplier-rank bound. The complementary [multishadow note](20261025-multishadow-numerical-limit.md) records the limitation of iterating the available scalar shadow inequalities.

## Actual parameter

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, let $\gamma\in\Lambda^qR$ be balanced, and put

$$
H=H_\gamma,\qquad A=H^q,\qquad B=H^{q+1},\qquad
U=\Lambda^{q-3}R.
$$

Write $\alpha=\dim A$, $\beta=\dim B$, and $m=\dim U$. For $D\in U$, its actual column is

$$
\mu_D:B\longrightarrow A^*,\qquad b\longmapsto Db.
$$

For $0\ne b\in B$, write

$$
J_b=\{D\in U:Db=0\text{ in }H\},\qquad
\rho(b)=\operatorname{codim}_U J_b.
$$

Every kernel and rank is taken in actual principal cohomology, with its incoming boundaries.

Assume that at least one column is surjective. Then

$$
G=\{[D]\in\mathbb P(U):\operatorname{rank}\mu_D=\alpha\}
\tag{1}
$$

is a nonempty open subset of $\mathbb P(U)$. The [odd maximal-power theorem](odd-maximal-power-rank.md) supplies this hypothesis on a nonempty open of balanced coefficients: a fixed maximal-rank two-form power already gives a surjective column there. No restriction to powers is imposed on the parameter space $U$ in this note.

## Regular-kernel rank stratum

For $r<m$, let

$$
X_r^{\mathrm{reg}}
=\{[b]\in\mathbb P(B):\rho(b)=r,\ \mathbb P(J_b)\cap G\ne\varnothing\}.
$$

Thus the superscript means that the kernel contains a surjective actual column. It does not mean that the column matrix is replaced by a generic matrix.

**Theorem.**

$$
\boxed{\dim X_r^{\mathrm{reg}}\le\beta-\alpha+r-1.}
\tag{2}
$$

Consider the actual incidence

$$
\mathcal I=
\{([b],[D])\in\mathbb P(B)\times G:Db=0\}.
$$

For every $[D]\in G$, the fiber is $\mathbb P(\ker\mu_D)$, of dimension $\beta-\alpha-1$. Hence

$$
\dim\mathcal I=(m-1)+(\beta-\alpha-1).
$$

On the rank-$r$ locus whose kernel meets $G$, the fiber over $[b]$ is the nonempty open subset $\mathbb P(J_b)\cap G$ of a projective space of dimension $m-r-1$. Subtracting that fiber dimension proves (2), component by component. This uses the full actual kernel of the same class $b$.

**Corollary.** Ten generic multipliers in $U$ jointly detect every class in

$$
\bigcup_{\substack{r<m\\9r\ge\beta-\alpha}}X_r^{\mathrm{reg}}.
\tag{3}
$$

For a fixed class of multiplier rank $r$, the tuples in $U^{10}$ killing it have codimension $10r$. By (2), the bad incidence over $X_r^{\mathrm{reg}}$ has dimension at most

$$
10m+\beta-\alpha+r-1-10r
\le10m-1
$$

under the displayed condition. There are only finitely many possible ranks. Taking closures of these constructible bad images therefore leaves a nonempty open of good tuples in $U^{10}$.

Independently, ten linearly independent multipliers detect every class with $r>m-10$, because a kernel of dimension less than ten cannot contain their span. The content of (3) is the additional rank interval below that elementary threshold.

## Exact covered interval

Balancedness and duality give

$$
\begin{aligned}
m&=\binom{3q-2}{q-3},\\
\alpha&=\binom{3q-2}{q}-\binom{3q-2}{q-2}-1,\\
\beta&=\binom{3q-2}{q+1}-m-(3q-2).
\end{aligned}
$$

The gap from the full multiplier dimension has the exact form

$$
\boxed{
9m-(\beta-\alpha)
=\frac{3(q^2-2q+5)}{(q-2)(q-1)(q+1)}\,m+3q-3.
}
\tag{4}
$$

This follows by expressing the three other binomial coefficients as rational multiples of $m$. In particular, the threshold in (3) is always strictly below $m$.

For every odd $q\ge7$, it reaches the nontrivial interval $r\le m-10$. To verify this uniformly, the coefficient of $m$ in (4) exceeds $3/q$, and binomial unimodality gives $m\ge\binom n2$. Therefore the right side of (4) exceeds

$$
\frac3q\binom n2+n-1
=\frac{3(q-1)(11q-6)}{2q}.
$$

The latter quantity is greater than $90$ for every $q\ge7$, since its difference from $90$ is

$$
\frac{33q(q-7)+18}{2q}>0.
$$

Consequently

$$
\boxed{
\left\lceil\frac{\beta-\alpha}{9}\right\rceil\le m-10
\qquad(q\ge7).
}
\tag{5}
$$

The covered window has asymptotic width $m/(3q)$ below $m$. These are scalar interval estimates, not exterior-instance computations.

## Actual defect refinement

The same incidence gives a useful formulation for kernels contained in the defective-column locus. For each nonempty actual column-rank stratum, put

$$
G_k=\{[D]\in\mathbb P(U):\operatorname{rank}\mu_D=k\},
\qquad
c_k=(m-1)-\dim G_k.
$$

Let $X_{r,k}$ consist of classes of multiplier rank $r<m$ such that the maximum column rank on $J_b$ is exactly $k$. The rank-$k$ columns form a nonempty open of $\mathbb P(J_b)$ for every such class. Hence

$$
\boxed{
\dim X_{r,k}\le\beta-k+r-1-c_k.
}
\tag{6}
$$

Indeed, incidence over $G_k$ has dimension at most $\dim G_k+\beta-k-1$, while its fiber over $X_{r,k}$ has dimension $m-r-1$. Subtraction gives (6).

Thus ten generic multipliers separate the entire stratum $X_{r,k}$ whenever

$$
\boxed{9r\ge\beta-k-c_k.}
\tag{7}
$$

For $k=\alpha$, one has $c_\alpha=0$ and this recovers (2)–(3). No estimate such as $c_k\ge\alpha-k$ is assumed: that would be an additional theorem about this actual column family, and is not automatic for a linear space of matrices.

## Remaining stratum

The result gives an actual high-rank incidence bound; it does not establish the stronger pointwise conormal estimate $\kappa(b)\le10\rho(b)$. The [surjective-column reduction](20261025-surjective-column-kernel-reduction.md) supplies global high-rank coverage and removes kernels avoiding the surjective-column open from the remaining generic problem. The unresolved locus has $\rho(b)<\lceil(\beta-\alpha)/9\rceil$ inside the kernel of a fixed surjective column. The full quadratic-kernel presentation retains extra structure there, but no quantitative consequence sufficient to settle that locus is proved in this note.
