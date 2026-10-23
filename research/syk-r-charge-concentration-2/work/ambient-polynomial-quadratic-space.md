# Polynomial injection in a quadratic space

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform ambient multiplication theorem, awaiting independent review. The unit [entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical rank calculation was used. The cone-slice argument arose in the compatibility-net route; this note records its general polynomial form.

## Statement

Let $W$ have dimension $m$, let $r,d\ge1$, and let $p\ge0$ satisfy $p+d\le\lfloor m/2\rfloor$. Put

$$
c(m,p,d)=\binom{m-2(p+d-1)}2,
\qquad
s(r,d)=\binom{r+d-1}d.
$$

**Theorem.** If

$$
\boxed{\qquad c(m,p,d)>s(r,d)-1,\qquad}
\tag{1}
$$

there is a nonempty Zariski-open set of ordered quadrics $(Q_1,\ldots,Q_r)\in(\Lambda^2W)^r$ such that every nonzero homogeneous polynomial $f\in\mathbb C[x_1,\ldots,x_r]_d$ induces an injective map

$$
\boxed{\qquad
f(Q_1,\ldots,Q_r):\Lambda^pW\hookrightarrow\Lambda^{p+2d}W.
\qquad}
\tag{2}
$$

The same tuple works simultaneously for all such $f$. It also works for every source degree at most $p$, and every positive polynomial degree at most $d$ with the same source range. In particular, its members are independent, and evaluation of polynomials through degree $d$ is injective.

Here all two-form multipliers commute, so ordinary polynomial substitution is literal exterior multiplication.

## Rank of a power

Fix a two-form $\Omega$ of rank $2a$, and split $W=H\oplus R$ with $\dim H=2a$, $\dim R=m-2a$, and $\Omega$ symplectic on $H$. Then

$$
\Omega^d:\Lambda^pW\longrightarrow\Lambda^{p+2d}W
\text{ is injective}
\quad\Longleftrightarrow\quad a\ge p+d.
\tag{3}
$$

If $a\ge p+d$, the summand with radical degree $b$ has symplectic source degree $p-b$, and $(p-b)+d\le a$. Hard Lefschetz proves injection on every summand.

For the converse, suppose $a\le p+d-1$. When $a\ge d$, put $j=a-d+1$. There is a nonzero symplectic primitive $v\in\Lambda^jH$ with $\Omega^dv=0$. Moreover, $0\le j\le p$ and

$$
p-j=p+d-1-a\le m-2a,
$$

where the last inequality follows from $m\ge2(p+d)$ and $a\le p+d-1$. Wedge $v$ with a nonzero radical monomial of degree $p-j$ to obtain a kernel vector in degree $p$. When $a<d$, use $v=1$ and a radical monomial of degree $p$; the same dimension assumption gives $m-2a\ge p$.

Consequently the bad locus in $\Lambda^2W$ for (3) is the skew rank locus

$$
\operatorname{rank}\Omega\le2(p+d-1).
$$

Its codimension is $c(m,p,d)$. One may see this directly by choosing a support of dimension $2(p+d-1)$ and a nondegenerate form on that support: the dimension is

$$
2(p+d-1)\bigl(m-2(p+d-1)\bigr)
+\binom{2(p+d-1)}2,
$$

whose difference from $\binom m2$ is the asserted codimension.

## A fixed polynomial

Fix $0\ne f\in\mathbb C[x_1,\ldots,x_r]_d$. In the affine space $A=(\Lambda^2W)^r$, let $X_f$ be the locus where (2) is not injective. Maximal minors make $X_f$ closed, and homogeneity makes it a cone.

Choose $u=(u_1,\ldots,u_r)$ with $f(u)\ne0$. The linear subspace

$$
S_u=\{(u_1\Omega,\ldots,u_r\Omega):\Omega\in\Lambda^2W\}\subset A
$$

is isomorphic to $\Lambda^2W$, and on this subspace

$$
f(Q_1,\ldots,Q_r)=f(u)\Omega^d.
$$

Thus $X_f\cap S_u$ has codimension $c(m,p,d)$ in $S_u$.

The affine cone dimension inequality now gives

$$
\boxed{\qquad\operatorname{codim}_A X_f\ge c(m,p,d).\qquad}
\tag{4}
$$

Explicitly, a largest-dimensional irreducible component of a closed cone contains the origin. Intersecting it with a linear subspace through the origin cuts dimension by at most the codimension of that subspace. Applying this to $S_u$ proves (4). The tuple on the slice is intentionally proportional; no independence assumption is needed for this codimension argument.

## Polynomial family

Consider the closed incidence

$$
\mathcal I=\{(Q,[f])\in A\times\mathbb P(\mathbb C[x_1,\ldots,x_r]_d):Q\in X_f\}.
$$

Every fiber over $[f]$ has codimension at least $c(m,p,d)$ by (4). Therefore

$$
\dim\mathcal I\le\dim A-c(m,p,d)+s(r,d)-1.
$$

Projection to $A$ is closed because the polynomial parameter space is projective. Under (1), its image is proper. Its complement is the required nonempty open, proving (2).

For a nonzero polynomial $g$ of degree $e<d$, choose any nonzero homogeneous $h$ of degree $d-e$. If $g(Q)$ killed a source vector, $(gh)(Q)$ would kill it as well, contrary to (2). This proves the lower polynomial degrees. If a nonzero $v\in\Lambda^jW$, $j<p$, were killed, some exterior monomial $w\in\Lambda^{p-j}W$ would satisfy $vw\ne0$. Then $vw$ would be a forbidden degree-$p$ kernel vector. This proves all lower source degrees.

If the $Q_i$ had a nontrivial linear relation $\ell(Q)=0$, then $\ell h$ would contradict (2). Likewise a polynomial evaluating to zero would contradict its injective action. These conclusions require no additional open condition.

## Compatibility range

For the four-column construction, set $m=3q-1$, $r=4$, $d=2$, with $q\ge5$ odd. The polynomial parameter space has dimension nine.

* At source $p=q-2$, the codimension in (4) is $\binom{q+1}2>9$. Thus every nonzero quartic in $\operatorname{Sym}^2L$ is injective on $\Lambda^{q-2}W$, and hence in every lower degree, on one generic four-dimensional quadratic space $L$.
* At source $p=q$, the codimension is $\binom{q-3}2>9$ for every odd $q\ge9$. Thus the same uniform quartic injection holds on $\Lambda^qW$ in this range.

These open conditions can be intersected with the other generic quartet conditions. In particular, when the [literal compatibility lifting](nondegenerate-compatibility-exclusion.md) identifies a nondegenerate rank-three net with actual forms killed by one nonzero $F(Q)$, the second assertion kills that branch for $q\ge9$. The companion note gives a separate primitive argument covering all $q\ge5$.

For fixed $r,d$, (1) holds with $m=3q-1$ and $p=q$ for all sufficiently large odd $q$. This is a simultaneous ambient polynomial statement, not an assertion that arbitrary such polynomials act injectively on principal cohomology. A relation $f(Q)a=\beta b$ still requires control of its actual boundary $\beta b$; ambient injection alone does not remove it.
