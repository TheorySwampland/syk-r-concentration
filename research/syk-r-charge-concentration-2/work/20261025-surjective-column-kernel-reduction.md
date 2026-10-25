# Surjective column reduces the remaining kernel

Date: 2026-10-25. Author: Lacia research team.

Status: proved correction of the generic-column reduction and global high-rank coverage, awaiting independent review. Kernels containing no surjective column are automatically detected by every surjective column. After fixing one such column, nine generic additional multipliers detect every remaining class above the existing rank threshold. The unresolved locus has low multiplier rank inside the kernel of that fixed column. A separate actual obstruction rules out the proposed global column-defect compensation inequality.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. This corrects the stated remaining scope of the [high-rank incidence note](20261025-high-rank-column-incidence.md); its incidence formulas remain valid.

## Actual setup

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, let $\gamma\in\Lambda^qR$ be balanced, and put

$$
A=H_\gamma^q,\qquad B=H_\gamma^{q+1},\qquad
U=\Lambda^{q-3}R,
$$

$$
\alpha=\dim A,\qquad\beta=\dim B,\qquad m=\dim U.
$$

For $D\in U$, its actual column is $\mu_D:B\to A^*$, $b\mapsto Db$. For $0\ne b\in B$, set

$$
J_b=\ker(U\to A^*,\ D\mapsto Db),\qquad
\rho(b)=\operatorname{codim}_U J_b.
$$

All products and kernels retain the principal cohomology boundaries.

Assume the surjective-column open

$$
\widehat G=\{D\in U:\operatorname{rank}\mu_D=\alpha\}
\tag{1}
$$

is nonempty. This holds on the nonempty coefficient open supplied by the [odd maximal-power theorem](odd-maximal-power-rank.md). Write $G=\mathbb P(\widehat G)$.

## Automatic detection

**Observation.** If $\mathbb P(J_b)\cap G=\varnothing$, then every $D_0\in\widehat G$ detects $b$.

Indeed, $D_0b=0$ would put $[D_0]$ in that intersection. Thus a tuple chosen in the nonempty open $\widehat G^{10}$ automatically detects every class whose multiplier kernel lies wholly in the defective-column locus.

Consequently, such kernels are not a separate obstruction to generic ten-column separation. Any class surviving even the first surjective column already has a kernel meeting $G$.

## Fixed-column high-rank theorem

**Theorem.** Fix any $D_0\in\widehat G$, and put

$$
K_0=\ker\mu_{D_0},\qquad
r_0=\left\lceil\frac{\beta-\alpha}{9}\right\rceil.
$$

Nine generic additional multipliers $D_1,\ldots,D_9\in U$, together with $D_0$, detect every nonzero class satisfying $\rho(b)\ge r_0$.

Surjectivity gives

$$
\dim K_0=\beta-\alpha.
$$

The first column detects every class outside $K_0$. For a fixed $[b]\in\mathbb P(K_0)$ of multiplier rank at least $r_0$, the tuples $(D_1,\ldots,D_9)$ annihilating $b$ form a linear space of codimension $9\rho(b)\ge9r_0$. Hence the bad incidence has dimension at most

$$
9m+(\beta-\alpha-1)-9r_0\le9m-1.
\tag{2}
$$

Taking the closure of its constructible image in $U^9$ leaves a nonempty open of good additional tuples. Intersecting that open with $\widehat G^9$ is also allowed. This proves the theorem for each fixed surjective $D_0$, without assuming a generic matrix model.

In particular, generic ten-tuples detect the entire high-rank locus globally. The regular-kernel hypothesis in the earlier incidence theorem is automatically supplied to every possible common-kernel class by the chosen columns.

The [exact dimension calculation](20261025-high-rank-column-incidence.md#exact-covered-interval) gives

$$
9m-(\beta-\alpha)
=\frac{3(q^2-2q+5)}{(q-2)(q-1)(q+1)}\,m+3q-3.
\tag{3}
$$

In particular, $r_0\le m-10$ for every odd $q\ge7$. Thus the global theorem includes a nontrivial interval below the elementary condition that a multiplier kernel have dimension less than ten.

## Exact remaining locus

After fixing $D_0\in\widehat G$, the entire unresolved generic-ten problem is concentrated on

$$
\boxed{
\{[b]\in\mathbb P(K_0):\rho(b)<r_0\}.
}
\tag{4}
$$

Every class in (4) has $D_0\in J_b$, so its kernel meets the surjective-column open. The [penultimate-shadow bound](20261025-penultimate-shadow-rank.md) supplies the existing uniform lower endpoint for $\rho(b)$. No estimate of the dimensions of the intervening rank strata sufficient for nine additional multipliers is proved here.

The refined defective-column formulas in the earlier note remain correct as incidence statements. They are unnecessary for classes with no surjective multiplier in their kernel, since the first chosen column already detects those classes.

## Global compensation fails

There is also a uniform actual obstruction to the proposed inequality

$$
c_k\ge\alpha-k,
\qquad
c_k=(m-1)-\dim\{[D]\in\mathbb P(U):\operatorname{rank}\mu_D=k\}.
\tag{5}
$$

**Proposition.** Inequality (5) fails on an actual nonempty column-rank stratum for every balanced $\gamma$ and every odd $q\ge5$.

The [exact decomposable-column theorem](20261025-actual-multiplier-high-factor-incidence.md#decomposable-multiplier) gives the common rank

$$
k_{\mathrm{dec}}=\binom{2q+1}{q}-2q-2
\tag{6}
$$

for every nonzero decomposable $D\in U$. Thus its rank stratum is nonempty, and in fact contains the Grassmannian of dimension $(q-3)(2q+1)$. Its codimension is at most $m-1$.

On the other hand,

$$
\boxed{\alpha-k_{\mathrm{dec}}>m-1.}
\tag{7}
$$

To prove this uniformly, put $n=3q-2$. The exact binomial ratios give

$$
\frac{\binom n{q-2}}{\binom nq}<\frac14,
\qquad
\frac{\binom n{q-3}}{\binom nq}<\frac18,
$$

and therefore

$$
\alpha-m+1
=\binom nq-\binom n{q-2}-\binom n{q-3}
>\frac58\binom nq.
\tag{8}
$$

Furthermore,

$$
\frac{\binom{3q-2}{q}}{\binom{2q+1}{q}}
=\prod_{j=0}^{q-1}\frac{3q-2-j}{2q+1-j}
\ge\left(\frac{3q-2}{2q+1}\right)^q
\ge\left(\frac76\right)^5
>\frac85
\qquad(q\ge5).
$$

Together with (8), this yields

$$
\alpha-m+1>\binom{2q+1}{q}>k_{\mathrm{dec}},
$$

which proves (7). Since $c_{k_{\mathrm{dec}}}\le m-1$, the requested compensation cannot hold on that actual stratum, even after restricting the coefficient to a generic balanced open.

This is an obstruction to the global codimension-compensation claim, not a counterexample to ten unrestricted multipliers. The automatic-detection observation shows why that failed global claim is not needed for the generic-column target. The remaining task is the low-rank locus (4) inside a fixed surjective column kernel.
