# Source-stratum incidence for the primitive preimage map

Date: 2026-11-15. Status: the literal primitive-wedge duality and the source-stratum exclusion criteria below have complete uniform derivations, pending independent review. In particular, at every power below the transfer edge, a possible generic boundary source must have exterior border rank greater than that power. These results do not bound every higher evaluation-rank stratum and do not prove the full near-edge seed.

The [entry](../ENTRY.md) was reread in full. The actual target quotient and independent coefficient components are those in [the symplectic-power seed](symplectic-power-seed.md). The [exact highest-source calculation](primitive-highest-evaluation-rank.md) supplies the sharp uniform evaluation rank. No finite physical parameter enumeration or numerical rank certificate is used. The Markdown style skill is applied.

## The full evaluation is dual to primitive exterior multiplication

Let $a\ge2$, $n\ge a+1$, $W=\mathbb Cz\oplus Z$, and let $Z$ be symplectic of dimension $2n$, with nondegenerate quadratic $\omega$. Put

$$
L=\omega\wedge-,\qquad R=a-1,\qquad k=n-a+1.
$$

The actual coefficient and source decompositions are

$$
c=c_0+zc_1,\qquad
c_0\in\Lambda^{n-1}Z,\quad c_1\in\Lambda^{n-2}Z,
$$

$$
b=b_0+zb_1,\qquad
b_0\in\Lambda^{a+1}Z,\quad b_1\in\Lambda^aZ.
$$

The literal evaluation map in coefficient space is

$$
F_b(c_0,c_1)=\pi(c_1b_0-c_0b_1)
\in L^RP^kZ,
\tag{1}
$$

where $\pi$ is the complete Lefschetz projection in degree $n+a-1$.

Top-wedge pairing identifies the dual of $L^RP^kZ$ with $P^kZ$. The pairing is perfect, and all other Lefschetz components in degree $n+a-1$ pair to zero with $P^kZ$. One can see this directly: if the other primitive degree is $r<k$, its raising exponent exceeds $R$, so moving that exponent to the degree-$k$ primitive factor kills it; if $r>k$, the symmetric argument kills the degree-$r$ primitive factor.

Thus, for every $\phi\in P^kZ$,

$$
\langle\phi,F_b(c_0,c_1)\rangle
=[(c_1b_0-c_0b_1)\phi]_{\rm top}.
$$

The perfect coefficient-space pairings give an exact dual map

$$
\boxed{
F_b^\vee:\ P^kZ\longrightarrow
\Lambda^{n+2}Z\oplus\Lambda^{n+1}Z,
\qquad
\phi\longmapsto(b_0\phi,-b_1\phi),
}
\tag{2}
$$

up to the fixed harmless ordering signs in the two coefficient factors. These are fixed dualities independent of $b$. Therefore all determinantal rank loci, their tangent equations, and their scheme structures can be studied with the literal primitive-wedge pair (2). No variable Hodge transformation or enlarged primitive target is introduced.

## The correct rank-stratum criterion

Let

$$
\mathcal B=\Lambda^{a+1}Z\oplus\Lambda^aZ
\simeq\Lambda^{a+1}W,\qquad
\mathcal E=\Lambda^{n-1}Z\oplus\Lambda^{n-2}Z,
$$

and define the actual closed rank locus

$$
Y_r=\{[b]\in\mathbb P\mathcal B:\operatorname{rank}F_b\le r\}.
\tag{3}
$$

If every nonempty rank stratum satisfies

$$
\boxed{\dim(Y_r\setminus Y_{r-1})<r,}
\tag{4}
$$

then a full generic coefficient $c\in\mathcal E$ has no nonzero primitive preimage source. Indeed the fiber over each $[b]$ of rank $r$ has coefficient codimension exactly $r$. The corresponding incidence therefore has dimension less than $\dim\mathcal E$. There are only finitely many possible ranks, so its projection cannot be dense. Equivalently one may impose the stronger sufficient inequalities $\dim Y_r<r$.

This is a condition on the actual rank strata. Knowing only the dimension of $Y_{\rho}$ at the minimum rank $\rho$ does not establish (4) for higher $r$. In particular a classification of minimum-rank sources cannot be substituted for a bound on the entire projective source.

More generally, for any closed projective source family $X\subset\mathbb P\mathcal B$ such that

$$
\operatorname{rank}F_b\ge r_X>\dim X
\quad([b]\in X),
\tag{5}
$$

the same argument proves that a full generic $c$ has no primitive preimage source in $X$. Projectivity makes this bad-coefficient projection closed, so its complement is a genuine nonempty Zariski open.

The sharp uniform floor available for every $b\ne0$ is

$$
\boxed{
\rho_{n,a}
=\binom{2n-a-1}{n-a+1}
-\binom{2n-a-1}{n-2a-2}.
}
\tag{6}
$$

Thus any projective source family of dimension less than (6) is excluded by (5), even when (6) is smaller than the full dimension $\binom{2n+1}{a+1}-1$.

## Exterior border rank is forced to be large

Let $G=\operatorname{Gr}(a+1,W)$ in its Plücker embedding and put

$$
d_G=(a+1)(2n-a).
$$

Let $\sigma_r(G)$ be the closed $r$th secant variety. Equivalently its points have exterior border rank at most $r$: they are limits of sums of at most $r$ decomposable $(a+1)$-forms. The join parameterization gives

$$
\dim\sigma_r(G)\le r(d_G+1)-1.
$$

Applying (5) with the actual evaluation floor (6) proves

$$
\boxed{
r(d_G+1)\le\rho_{n,a}
\quad\Longrightarrow\quad
\text{generic }c\text{ has no primitive preimage }b
\text{ of exterior border rank }\le r.
}
\tag{7}
$$

Every factor is the original full source: in particular a decomposable form in $W$ can have both $b_0$ and $b_1$ nonzero, and those possibilities are included. The degeneration defining border rank does not replace the coefficient family.

Consequently any nonzero source left by a generic coefficient must satisfy

$$
\boxed{
\underline{\operatorname{brank}}_{\wedge}(b)
>\left\lfloor\frac{\rho_{n,a}}{(a+1)(2n-a)+1}\right\rfloor.
}
\tag{8}
$$

If the full preimage map is already injective, this implication is vacuous. In the unresolved near-edge range it is a quantitative restriction on every possible target-boundary source, not only on a specially chosen cycle.

## A uniform statement all the way to the preceding power

There is a simple consequence throughout

$$
\boxed{n\ge2a+4,\qquad a\ge2,}
\tag{9}
$$

equivalently $q\ge2a+3$ in the seed notation $n=q+1$. The older, weaker evaluation bound is

$$
R_{n,a}
=\binom{2n-2a-2}{n-2a}
-\binom{2n-2a-2}{n-2a-2}
\le\rho_{n,a}.
$$

At the symbolic boundary $n=2a+4$, it is

$$
R_{2a+4,a}=\frac{a(a+3)(2a+5)(2a+7)}6.
$$

Since $d_G=(a+1)(3a+8)$ there, direct expansion gives

$$
6\bigl[R_{2a+4,a}-a(d_G+1)\bigr]
=a(4a^3+18a^2+41a+51)>0.
\tag{10}
$$

The bound persists as $n$ increases. Its exact growth ratio is

$$
\frac{R_{n+1,a}}{R_{n,a}}
=\frac{(2n-2a)(2n-2a+1)}
{(n-2a+1)(n+1)}>3.
$$

For $n=2a+4+t$, the numerator minus three times the denominator is
$4a^2+4a-3+(2a+4)t+t^2>0$.
Meanwhile $d_G+1$ increases by $2(a+1)$ and its ratio is less than two. Therefore

$$
\boxed{\rho_{n,a}>a(d_G+1)\qquad(n\ge2a+4).}
\tag{11}
$$

Combining (7) and (11), every possible nonzero primitive preimage source for a generic coefficient has exterior border rank strictly greater than $a$, for every power

$$
2\le a\le(q-3)/2.
$$

The sharper bound (8) is generally much larger. This excludes a complete closed source family through the entire preceding-edge range; it is not an injection theorem on all sources in that range.

## Carrier-support family

For $a+1\le m\le2n+1$, let $X_m$ consist of $(a+1)$-forms supported on some $m$-dimensional subspace of $W$. The Grassmann bundle parameterization is projective and gives

$$
\dim X_m\le m(2n+1-m)+\binom m{a+1}-1.
$$

Hence

$$
\boxed{
m(2n+1-m)+\binom m{a+1}-1<\rho_{n,a}
\quad\Longrightarrow\quad
\text{generic }c\text{ has no nonzero source supported on such a carrier}.
}
\tag{12}
$$

This bound does not require that the carrier be isotropic or generic. It retains the entire Grassmannian of possible carriers and all source coefficients on each carrier. If several of (7), (12) hold at fixed $n,a$, their finitely many nonempty coefficient opens intersect.

## What remains before the full seed

The [minimum-locus theorem](primitive-minimum-rank-locus.md) now identifies the first actual stratum and a complete interval above it. Put $s=a+1$, $k=n-s+2$, $\rho=\rho_{n,a}$, and define

$$
\begin{aligned}
B&=\binom{n-\lfloor s/2\rfloor-1}{k-1},\\
\Delta&=\rho_{s-1}(n,k)-\rho_s(n,k),\\
E_{\rm exc}&=\rho_{s-2}(n,k)
-\left[\binom{2k}{k}-\binom{2k}{k-2}\right]-\rho_s(n,k),\\
\eta&=\min(B,\Delta,E_{\rm exc})>0,
\end{aligned}
\tag{13}
$$

where $\rho_t(n,k)=\binom{2n-t}{k}-\binom{2n-t}{k-t-2}$.
The complete minimum-rank projective scheme is $\operatorname{Gr}(s,Z)$ in the first source summand. Every source outside that Grassmannian has

$$
\boxed{\operatorname{rank}F_b\ge\rho+\eta.}
\tag{14}
$$

The proof of (14) retains the whole determinantal normal. Arbitrary first-source directions transverse to the Grassmannian have normal rank at least $B$, by the leading primitive-monomial detector. A nonzero second-source direction has normal rank at least $\Delta$. The exceptional highest constituent is included in $E_{\rm exc}$. A formal curve leaving the Grassmannian, after constant-rank elimination along its Grassmannian retraction, acquires at least $\eta$ rank at its first nonzero transverse jet. The unique minimum Borel point then rules out any further low-rank component. Higher determinantal schemes can have thickening along the Grassmannian; only their reduced loci are used in (14).

There is consequently a stronger sufficient full-preimage criterion than the uniform-floor comparison:

$$
\boxed{
s(2n-s)<\rho,\qquad
\binom{2n+1}{a+1}\le\rho+\eta
\quad\Longrightarrow\quad
F_c\text{ is injective for generic }c.
}
\tag{15}
$$

Indeed the Grassmannian source stratum has its exact dimension $s(2n-s)$ and rank $\rho$, while its complement has projective dimension at most $\binom{2n+1}{a+1}-1$ and rank at least $\rho+\eta$. Their two actual incidences both have dimension below the coefficient space. The target-boundary argument of the seed note then gives the corresponding cohomological power injection. The first inequality in (15) holds throughout (9), by (11).

Likewise (7) or (12) can use $\rho+\eta$ in place of $\rho$ if the Grassmannian part is separately excluded by its dimension. This is a proved two-stratum refinement, not an assertion that (15) holds throughout the near-edge range.

The exact duality (2) makes the remaining problem concrete: bound the dimensions of the still higher rank strata of primitive restricted wedge multiplication. The secant and carrier results exclude actual large families but do not identify every low-evaluation-rank source with one of those families. A small rank for $F_b$ is not automatically a small exterior border rank or a small carrier.

Beyond the interval controlled by (13)–(14), an additional theorem relating primitive multiplication rank to source geometry is required to verify (4). Neither the exact minimum locus nor the border-rank exclusion supplies that missing dimension bound. No full near-edge seed or universal RC conclusion is asserted here.
