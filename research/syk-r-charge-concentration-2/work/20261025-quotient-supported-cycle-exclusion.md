# Quotient-supported cycle exclusion

Date: 2026-10-25. Author: Lacia.

Status: uniform generic-coefficient exclusion and a consequent descent for actual compression blocks, awaiting independent review. For odd $q\ge7$, a coefficient open excludes all degree-$(q+1)$ cycles with the specified quotient support, simultaneously over the entire flag family. This improves the support threshold in the actual primitive-compression argument by one dimension. General excess Grassmannian sections and the $9\rho$ bound remain unresolved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The argument retains the original coefficient and actual cycle equation. It complements the [primitive alignment and compression descent](20261025-primitive-alignment-compression-descent.md).

## Flag family

Let $q\ge7$ be odd, let $\dim R=n=3q-2$, and put

$$
t=q-3,\qquad m=2q-3.
$$

For an integer $0\le\ell\le q-7$, consider flags

$$
L\subset T\subset R,\qquad \dim L=\ell,\qquad \dim T=m.
$$

Write $\gamma_L$ for the image of an actual $\gamma\in\Lambda^qR$ in $\Lambda^q(R/L)$, and set $d_\ell=m-\ell=2q-3-\ell$.

**Theorem.** There is a nonempty Zariski open $\mathcal U_{\mathrm{supp}}\subset\Lambda^qR$ such that, simultaneously for every stated $\ell$ and every such flag,

$$
\boxed{
c\in\Lambda^{q+1}(T/L),\qquad \gamma_Lc=0
\quad\Longrightarrow\quad c=0.
}
\tag{1}
$$

The good open may be intersected with the balanced open and with any fixed surjective-column coefficient open. The assertion concerns literal cycles in the quotient; no lower-gap property of $\gamma_L$ is assumed.

## Uniform incidence estimate

For any nonzero degree-$d$ exterior form $c$ on an $N$-dimensional space, multiplication by $c$ from degree $a$ has rank at least

$$
\binom{N-d}{a},\qquad a+d\le N.
\tag{2}
$$

One proof takes a projective diagonal degeneration of $c$ to a nonzero decomposable leading monomial. Rank can only drop under specialization, and multiplication by the decomposable limit has the displayed rank. This is a uniform exterior-algebra argument.

Fix a flag and a projective nonzero $c\in\Lambda^{q+1}(T/L)$. Projection from $\Lambda^qR$ onto $\Lambda^q(R/L)$ is surjective. Applying (2) on $R/L$ shows that the actual equation $\gamma_Lc=0$ imposes at least

$$
\binom{(n-\ell)-(q+1)}q=\binom{d_\ell}q
$$

independent linear conditions on $\gamma$. The projective $c$-space has dimension $\binom{d_\ell}{q+1}-1$. The flag variety has dimension

$$
m(n-m)+\ell(m-\ell)=m(q+1)+\ell d_\ell.
$$

Consequently the bad coefficient image has codimension at least

$$
\boxed{
\eta_{q,\ell}
=\binom{d_\ell}q-\binom{d_\ell}{q+1}
-m(q+1)-\ell d_\ell+1.
}
\tag{3}
$$

This estimate is for the full moving flag family, not for a fixed support.

The bound is uniformly positive in the stated range. Put $f(d)=\binom dq-\binom d{q+1}$. For $q+4\le d\le2q-3$, Pascal's identity gives

$$
f(d+1)-f(d)=\binom d{q-1}-\binom dq>0.
$$

Since $d_\ell\ge q+4$,

$$
f(d_\ell)\ge f(q+4)
=\frac{(q-3)(q+2)(q+3)(q+4)}{24}.
$$

Also $\ell(m-\ell)$ increases for $0\le\ell\le q-7$, so

$$
m(q+1)+\ell d_\ell
\le(2q-3)(q+1)+(q-7)(q+4)
=3q^2-4q-31.
$$

Writing $z=q-7\ge0$, their difference is

$$
\frac{z^4+34z^3+347z^2+1274z+1848}{24}>0.
\tag{4}
$$

Thus $\eta_{q,\ell}>0$. The flag variety and its projective $c$-bundle are projective, so the bad incidence has closed coefficient image. Removing these finitely many proper images proves (1).

## Unquotiented support

The case $\ell=0$ gives the direct consequence

$$
\boxed{
\gamma c=0,\quad c\in\Lambda^{q+1}T,\quad \dim T\le2q-3
\quad\Longrightarrow\quad c=0
}
\tag{5}
$$

for every $\gamma\in\mathcal U_{\mathrm{supp}}$. A smaller support is included by enlarging it to dimension $2q-3$.

For this case the more precise coefficient codimension from (3) is

$$
\eta_{q,0}
=\frac4{q-3}\binom{2q-3}{q+1}
-(2q-3)(q+1)+1>0.
\tag{6}
$$

The theorem excludes actual low-support cycles, including cycles that might otherwise represent boundaries. It is stronger than asserting that their cohomology classes vanish.

## Actual compression descent

Now assume $\gamma\in\mathcal U_{\mathrm{supp}}$ is balanced. Let $0\ne b\in H_\gamma^{q+1}$, choose a cycle representative, and put

$$
J_b=\ker\left[\Lambda^tR\xrightarrow{\ b\ }H_\gamma^{2q-2}\right].
$$

Suppose a flag from the theorem satisfies the actual multiplier inclusion

$$
\boxed{
\operatorname{vol}_L\wedge\Lambda^{t-\ell}(T/L)\subset J_b.
}
\tag{7}
$$

The primitive-compression result supplies one vector $u\in R$ for which every multiplier in (7) kills $b'=b-\gamma u$ literally. The mechanism is that the unique primitives inherit every factor in $L$, descend to the full exterior-power block on $T/L$, and their linear relations glue to multiplication by one vector. This uses the original balanced injection and does not treat $J_b$ as an arbitrary subspace.

Let $c$ be the image of $b'$ in $\Lambda^{q+1}(R/L)$. Equation (7) says that every element of $\Lambda^{t-\ell}(T/L)$ annihilates $c$. Split $R/L$ into $T/L$ and a complementary space. In any nonzero exterior component of $c$, the degree in $T/L$ must therefore be at least

$$
\dim(T/L)-(t-\ell)+1=m-t+1=q+1.
$$

Since $c$ has total degree $q+1$, it belongs to $\Lambda^{q+1}(T/L)$. It also satisfies $\gamma_Lc=0$, since $b'$ is an actual $\gamma$-cycle. Equation (1) gives $c=0$. Therefore

$$
\boxed{
\operatorname{vol}_L\wedge b=0
\quad\text{in }H_\gamma^{q+1+\ell}.
}
\tag{8}
$$

This converts the factored compression block into a lower-degree annihilator.

For $\ell=0$, (8) contradicts $b\ne0$, so

$$
\boxed{
\Lambda^{q-3}T\not\subset J_b
\qquad(\dim T\ge2q-3)
}
\tag{9}
$$

for generic balanced coefficients in the stated range. For $\ell=1$, available throughout odd $q\ge9$, a block (7) forces a nonzero linear annihilator of $b$. Higher $\ell$ gives the corresponding decomposable annihilator. Larger $T$ can be treated by selecting a $(2q-3)$-dimensional subspace containing $L$.

There is a dual support consequence. Regard $J_b^\perp$ as a subspace of $\Lambda^tR^*$. If $J_b^\perp\subset\Lambda^tU$ for some $U\subset R^*$ with $\dim U\le q+1$, then $T=U^\perp$ has dimension at least $2q-3$ and $\Lambda^tT\subset J_b$, contradicting (9). Hence the actual dual multiplier image cannot be supported on $q+1$ covectors for the generic coefficients in this theorem. The all-balanced support threshold $2q-2$ similarly excludes support on at most $q$ covectors.

## Scope

For every balanced coefficient, the earlier compression argument works at support dimension at least $2q-2$. The new coefficient incidence argument lowers that threshold to $2q-3$ for the stated flag range. Thus these concrete excess-section compression configurations are either excluded or forced into a lower-annihilator branch.

No classification of all excess-dimensional Grassmannian sections is asserted. In particular, an excess component need not contain a block of the form (7). The remaining problem is to control those more general actual components, or use the lower-annihilator descent and the coherent primitive product operator to prove the required restricted conormal bound.
