# Exact threshold for the quotient staircase

Date: 2026-10-23. Author: Lacia.

Status: a sharper range for the established quotient-incidence argument, and a growing filtration exclusion for the odd-base chain, awaiting independent review. No full chain injection or new RC range follows. The unit [entry](../ENTRY.md) governs this exploration; no finite exterior instance, enumeration, or numerical rank computation is used.

The [rectangular quotient staircase](rectangular-quotient-staircase.md) supplies the tensor rank-stratum estimate used here. Keeping its exact coefficient deficit, rather than using one coarse bound for every source degree, lowers the sufficient uniform threshold.

## Exact coefficient deficit

Let $q$ be odd and $2\le r\le q-2$. On a space $Q$ of dimension $q+2r+1$, put

$$
\lambda_{q,r}
=\frac{\binom{q+2r+1}{r}}{\binom{q+2r+1}{q}}
+\frac{r+1}{q+r+1},
\qquad
R_{q,r}=\binom{q+r+1}{q}.
$$

The established rectangular tensor estimate gives

$$
\operatorname{codim}\{\eta\in\Lambda^qQ:
\eta:\Lambda^rQ\to\Lambda^{q+r}Q
\text{ is not injective}\}
\ge(1-\lambda_{q,r})R_{q,r}+1.
\tag{1}
$$

Its exact value simplifies to

$$
\boxed{
(1-\lambda_{q,r})R_{q,r}
=\binom{q+r}{r+1}-\binom{2r+1}{r}.
}
\tag{2}
$$

Indeed, the first summand of $\lambda_{q,r}R_{q,r}$ is $\binom{2r+1}{r}$ and the second is $\binom{q+r}{r}$. Pascal's identity gives (2).

We also retain the established bound $\lambda_{q,r}<3/4$. For every $r\ge3$ it yields

$$
(1-\lambda_{q,r})R_{q,r}+1
>\frac14\binom{q+4}{4}+1.
\tag{3}
$$

In contrast, the exact degree-two bound is

$$
\boxed{\operatorname{codim}(\text{bad degree-two coefficient})
\ge\binom{q+2}{3}-9.}
\tag{4}
$$

All these statements concern the actual multiplication tensor.

## Physical-space threshold

**Theorem.** For every odd $q\ge13$, on a nonempty full coefficient open in $\Lambda^qV$, $\dim V=3q+3$, one has simultaneously

$$
(C\bmod S):\Lambda^r(V/S)\hookrightarrow\Lambda^{q+r}(V/S)
$$

for every $2\le r\le q-2$ and every $S$ of dimension $2(q-r+1)$.

For $r=2$, the moving quotient cost is $2(q-1)(q+5)$. The difference between (4) and that cost is

$$
\frac{q^3-9q^2-46q+6}{6}>0
\qquad(q\ge13).
\tag{5}
$$

With $t=q-13\ge0$, its numerator is $t^3+30t^2+227t+84$.

For $r\ge3$, every Grassmannian cost is at most $9(q+1)^2/4$. The sufficient inequality in (3) follows from

$$
\binom{q+4}{4}>9(q+1)^2
\qquad(q\ge13).
\tag{6}
$$

After cancelling the positive factor $(q+1)/24$, (6) is equivalent to

$$
(q+2)(q+3)(q+4)>216(q+1).
$$

With $t=q-13$, the difference is $t^3+48t^2+551t+1056>0$.

For a fixed quotient, projection of the full coefficient to that quotient is surjective. The bad incidence therefore has the codimension in (1); the quotient parameter dimension is the stated Grassmannian cost. Equations (5)--(6) make its projection a proper closed subset of the full coefficient space. Intersect the finitely many nonempty opens for $r=2,\ldots,q-2$. This proves the theorem.

This improves the sufficient $q\ge51$ range in the original staircase note to $q\ge13$. It does not lower thresholds in other arguments that impose additional, independent estimates.

## Odd-base threshold

**Theorem.** For every odd $q\ge9$, one nonempty full coefficient open in $\Lambda^qR$, $\dim R=3q-2$, has simultaneous injection on every quotient of dimension $q+2r+1$, for every $2\le r\le q-2$. Thus

$$
\boxed{
(\gamma\bmod S):\Lambda^r(R/S)\hookrightarrow\Lambda^{q+r}(R/S),
\quad
\dim S=2q-2r-3.
}
\tag{7}
$$

For $r=2$, subtracting the Grassmannian cost $(2q-7)(q+5)$ from (4) gives

$$
\frac{q^3-9q^2-16q+156}{6}>0
\qquad(q\ge9).
\tag{8}
$$

The numerator, with $t=q-9$, is $t^3+18t^2+65t+12$.

For $r\ge3$, the moving cost is at most $(3q-2)^2/4$. The bound (3) applies because

$$
\binom{q+4}{4}>(3q-2)^2
\qquad(q\ge9).
\tag{9}
$$

After multiplying by $24$, the difference in (9), with $t=q-9$, is

$$
t^4+46t^3+575t^2+2426t+2160>0.
$$

The same proper-incidence argument proves (7). No special coefficient slice is substituted for the full coefficient space. The resulting open can be intersected with the accepted balanced open.

## Larger quotient and filtration

Injection in degree $r$ implies injection in every smaller degree: a nonzero smaller kernel element would have a nonzero exterior multiple of degree $r$, still in the kernel.

A quotient retaining more than $q+2r+1$ dimensions is also injective through degree $r$ on the same coefficient open. Choose a further quotient of dimension $q+2r+1$. In a splitting, write the actual coefficient and a putative source by degree in the extra directions. The component of least extra-direction degree is killed by the coefficient on the further quotient. Its source degree is at most $r$, so it vanishes by the preceding injection. This excludes every nonzero source.

Consequently, if $\gamma$ is in the open (7), $F\subset R$ has quotient dimension at least $q+2r+1$, and $p\ge r$, then

$$
\boxed{
\operatorname{Ann}(\gamma)^p\cap(F)^{p-r}=0.
}
\tag{10}
$$

Indeed, a nonzero form in this ideal power has a least $F$-degree $k\ge p-r$. Its coefficient degree on $R/F$ is $p-k\le r$. The least-$F$-degree component of its cycle equation is exactly multiplication by $\gamma\bmod F$ on that coefficient, which cannot vanish. This proves (10) for actual cycles, before quotienting by boundaries.

## Three-plane consequence

A particular odd-base step already holds for every odd $q\ge7$: one nonempty full coefficient open has injection through degree $q-3$ on every three-plane quotient. Indeed, put $r=q-3$ in (1). The fixed-quotient bad codimension is greater than $\frac14\binom{2q-2}{q}+1$, while the moving cost is $3(3q-5)$. Binomial unimodality gives

$$
\frac14\binom{2q-2}{q}
\ge\frac14\binom{2q-2}{3}
=\frac{(q-1)(q-2)(2q-3)}6
>3(3q-5).
$$

After multiplying the last difference by six and writing $t=q-7$, its numerator is $2t^3+33t^2+127t+42>0$. Therefore

$$
\boxed{
\operatorname{Ann}(\gamma)^q\cap(\Lambda^3L)\Lambda^{q-3}R=0
\quad\text{for every three-plane }L\subset R,\qquad q\ge7.
}
\tag{10a}
$$

The three factors are actual linear factors of a cycle representative. This excludes entire linear families divisible by a fixed three-volume, not just their decomposable monomial members. It makes no assertion about arbitrary elements in the cube of a larger plane ideal.

This factor threshold is sharp: the [two-factor theorem](two-factor-cycle-sharpness.md) proves that every balanced odd-base coefficient has nonboundary two-factor cycles. On the open (10a), their projective class locus has dimension at least $6q-8$, with a unique factor plane for each class.

## Consequence for the Kronecker chain

Let $q\ge11$ be odd and put

$$
r_q=\left\lfloor\frac{q-3}{4}\right\rfloor.
$$

For every $F\subset R$ of dimension $(3q-3)/2$, its quotient has dimension $(3q-1)/2$, which is either $q+2r_q+1$ or one larger. Since $r_q\ge2$, (7)--(10) give, on one full coefficient open,

$$
\boxed{
\operatorname{Ann}(\gamma)^q\cap(F)^{q-r_q}=0
\quad\text{for every such }F.
}
\tag{11}
$$

For any splitting $R=U\oplus F$, the ideal power in (11) consists of degree-$q$ forms with $U$-degree at most $r_q$. Thus no nonzero actual cycle, including a component of a principal chain, can be supported entirely in those bidegrees. The conclusion is simultaneous over every moving odd Kronecker pencil with that splitting type.

The [ambient chain theorem](odd-kronecker-ambient-chain-obstruction.md) forces kernel vectors in $U$-degrees zero through three. Formula (11) removes that entire filtration for $q\ge15$, and removes a growing range of further degrees as $q$ increases. It gives a stronger range than the fixed degree-three removal while preserving its actual-cycle interpretation.

The chain may still have ambient kernel in higher bidegrees, or actual principal relations with nonzero boundary primitives. Neither issue is settled by (11); the exact sequence in the [principal-chain note](principal-kronecker-chain.md) retains both.
