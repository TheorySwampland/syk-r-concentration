# The rooted first-chain family has no label-four body source

Date: 2026-11-01. Status: the uniform full-module incompatibility theorem below has a complete symbolic derivation. It excludes the remaining rooted $k=1$ auxiliary family in body label four at every depth, with all Cartan relations retained. It does not independently review the auxiliary response reduction or decide RC.

The [entry](../ENTRY.md) was read in full. The auxiliary source is the rooted parameter identified in [spin-chain-geometry.md](spin-chain-geometry.md), equation (8), and the actual equations are supplied by the surrounding [spin-chain response calculation](spin-chain-response.md). The calculation below uses formal $n,s$, together with the finite boundary of one fixed body-label presentation; it does not enumerate physical $(q,N)$ models or produce numerical exterior rank certificates.

## Exact actual interface

Let $n=2h\ge8$, let $M=M_{s,4}$, and use its critical source degree $d=s+1$. A rooted highest source in the actual $k=1$ family must have

$$
E\gamma=0,\qquad E\beta=\gamma,\qquad E\theta=\beta,
\qquad x\gamma=0,
\qquad \gamma\ne0.
\tag{1}
$$

Set

$$
\alpha=-\frac{n-6}{3(n-2)},\qquad
C=-\frac{n-4}{2(n-1)},\qquad B=\frac1{2(n-1)}.
\tag{2}
$$

The retained full body equations are

$$
\begin{aligned}
x\beta&=\alpha y\gamma,\\
x^2\theta&=C\alpha y^2\gamma,\\
xy\theta&=C y^2\beta+B yz\gamma,\\
xz\theta+(n-2)y^2\theta&=yz\beta.
\end{aligned}
\tag{3}
$$

**Theorem.** For every $s\ge0$ and every even $n\ge8$, no full-module coefficients satisfy (1)–(3). This includes the physical range $s+4\le h+1$.

## A strict linear lift retained by the null window

Put

$$
L=x\theta-Cy\beta-Bz\gamma.
$$

Equations (3) give $xL=yL=0$. The vector $L$ lies at relative degree $s+2$ in the complete $x$-annihilator, whose free binary window is

$$
\operatorname{Ann}_x(M)_{s+t}
\simeq\mathbb C[y,z]_t^{\,s+1},\qquad0\le t\le4.
$$

Multiplication by $y$ from $t=2$ to $t=3$ is injective. Hence $L=0$ literally in the body module. Substituting this in the last equation of (3) yields the stronger equivalent requirements

$$
\boxed{
x\theta=C y\beta+B z\gamma,
\qquad
y^2\theta=\frac3{2(n-1)}yz\beta
-\frac1{2(n-1)(n-2)}z^2\gamma.
}
\tag{4}
$$

No division by a wedge operator is used. This step stays inside the valid binary window at label four and does not invoke the unavailable fourth-power injection from the critical source.

## The two possible highest null coefficients

Write the complete first Cartan relation as

$$
(x+2ty+t^2z)^{s+1}(e+tf)^4
=\sum_{j=0}^{2s+6}t^jR_j.
\tag{5}
$$

The full null window has generators $v_j=R_j/x$ for $0\le j\le s$, of relative degree $s$. Its critical degree is the full space $\mathbb C[y,z]_1^{s+1}$. The raising formula is

$$
Ev_j=(2s+7-j)v_{j-1}.
$$

At its top weight there is the highest line $yv_0$. At the next weight, the two vectors $zv_0,yv_1$ have one highest combination. At every lower two-dimensional weight space the raising matrix has nonzero diagonal entries, so there are no further highest lines.

Thus the exact possibilities, up to scalar, are

$$
\boxed{\gamma_+=x^sye^4,
\qquad \operatorname{wt}(\gamma_+)=2s+4,}
\tag{6}
$$

and, when $s\ge1$,

$$
\boxed{
\gamma_-=(s+3)x^sze^4-2(s+1)x^{s-1}y^2e^4
-4x^sye^3f,
\qquad\operatorname{wt}(\gamma_-)=2s+2.
}
\tag{7}
$$

At $s=0$ only (6) occurs. This classification uses the complete null module, not a selected primitive vector.

## Explicit full quotient matrix

The following construction fixes every matrix and row used in the symbolic elimination, so the obstructions below are reproducible without an unspecified rank oracle.

At target degree $s+1+T$ and weight $2s+6+2T-2j$, use the ordered monomial basis

$$
x^{s+1+T-a-b}y^az^be^{4-\ell}f^\ell,
\qquad a+2b+\ell=j,
\tag{8}
$$

ordered first by $\ell=0,\ldots,4$ and then by increasing $b$. At the low-depth boundary retain only nonnegative powers of $x$.

The coefficient of the monomial indexed by $(a,b,\ell)$ in $R_j$ is

$$
\binom4\ell\frac{2^a(s+1)_{a+b}}{a!b!},
\tag{9}
$$

where $(s+1)_{a+b}$ is the falling factorial. The full relation matrix $\mathcal R_{T,j}$ has, in order of increasing $r$ and then $t$, all columns

$$
x^{T-r-t}y^rz^tR_{j-r-2t},
\qquad r,t\ge0,\quad r+t\le T,
\tag{10}
$$

omitting negative relation indices. There are no active higher syzygies in the degrees used here. Let $Q_{T,j}$ be the canonical left-nullspace matrix of (10): row-reduce its transpose in the displayed monomial order, and for each free coordinate, in order, set it to one and every other free coordinate to zero. Then $Q_{T,j}v=0$ is exactly membership in the complete relation image.

Use head index $j=1$ for (6) and $j=2$ for (7). The critical source representatives for $\beta$ and $\theta$ have indices $j+1,j+2$. Remove the monomial with $(a,b,\ell)=(0,0,j+1)$ or $(0,0,j+2)$, respectively: its nonzero coefficient in the single critical relation supplies a unique representative. No other source relation is discarded.

Order the unknown coefficients of $\beta$ first and those of $\theta$ second, using (8). Stack the following exact quotient equations in the displayed order:

$$
\begin{aligned}
Q_{0,j}(E\beta-\gamma)&=0,\\
Q_{0,j+1}(E\theta-\beta)&=0,\\
Q_{1,j+1}(x\beta-\alpha y\gamma)&=0,\\
Q_{1,j+2}(x\theta-Cy\beta-Bz\gamma)&=0,\\
Q_{2,j+4}\left(y^2\theta-\frac3{2(n-1)}yz\beta
+\frac1{2(n-1)(n-2)}z^2\gamma\right)&=0.
\end{aligned}
\tag{11}
$$

Write the resulting matrix as $A_j u=r_j$. In the following certificates row numbers are zero-based, and a residual means $A_j u-r_j$ after solving the explicitly selected square subsystem.

## Top null coefficient at every higher depth

For $\gamma_+$ and $s\ge2$, (11) has thirteen rows and eight unknowns. Select rows

$$
I_+=\{0,1,2,3,4,5,6,8\}.
$$

Put

$$
\mathcal D(n,s)=n(s-1)(2s+9)+4s^3+22s^2+22s+12.
$$

The determinant of this complete eight-by-eight subsystem is

$$
\boxed{
\det A_{1,I_+}=
\frac{81(s+3)\mathcal D(n,s)}
{2s^3(n-1)(s-1)(s+1)^5(s+2)}\ne0.
}
\tag{12}
$$

Its unique solution has residual in row nine

$$
\boxed{
\frac{15(n-4)(2s+3)(n+2s+2)(n+2s+4)}
{4s(n-2)(n-1)(s+1)(s+3)\mathcal D(n,s)}\ne0.
}
\tag{13}
$$

All denominator factors are nonzero, and $\mathcal D(n,s)>0$ for $n\ge8,s\ge2$. This excludes the entire top-head family in that range.

## Lower null coefficient at every higher depth

For $\gamma_-$ and $s\ge3$, (11) has twenty-five rows and thirteen unknowns. Select

$$
I_-=\{0,1,2,3,4,5,6,7,8,9,11,12,13\}.
$$

Their determinant is

$$
\boxed{
\det A_{2,I_-}
=-\frac{972(s+2)(s+3)(2s+5)^2}
{s^5(s-1)^2(s+1)^4}\ne0.
}
\tag{14}
$$

The unique solution has row-twenty-one residual

$$
\boxed{
-\frac{2(s+4)(5n^2+12ns-14n-60s-60)}
{s(n-2)(n-1)(s-2)(s-1)(2s+5)}\ne0.
}
\tag{15}
$$

Indeed its polynomial factor is

$$
(5n^2-14n-60)+(12n-60)s>0
\qquad(n\ge8,\ s\ge0).
$$

This excludes every lower-head source at $s\ge3$.

## The boundary of the fixed body presentation

The remaining depths arise because the formal monomial list (8) loses its first monomials when a power of $x$ would become negative. They are handled in the actual source quotient, with $n$ still an arbitrary symbolic even integer at least eight.

For the lower head at $s=2$, the selected subsystem $I_-$ is regular: the quotient matrices used in those rows have denominators dividing products of $s,s-1,s+1,s+2$. Its formal solution forces the coefficient of the now absent source monomial $x^{s-3}y^4e^4$ in $\theta$ to be

$$
\frac{n^2+2n-36}{9(n-2)(n-1)}\ne0.
\tag{16}
$$

Every actual source has that coefficient zero, so this boundary has no solution.

For the remaining actual monomial lists, the same construction (8)–(11) gives the following exact certificates:

| Head and depth | Matrix size | Selected row | Determinant | Nonzero residual |
| --- | --- | --- | --- | --- |
| $\gamma_+$, $s=0$ | $8\times4$ | $0,1,2,3$ | $18$ | Row $4$: $-(n+2)(n+4)/(2(n-2)(n-1))$ |
| $\gamma_+$, $s=1$ | $12\times7$ | $0,1,2,3,4,5,6$ | $-27/(n-1)$ | Row $8$: $5(n-4)(n+4)(n+6)/(128(n-2)(n-1))$ |
| $\gamma_-$, $s=1$ | $20\times9$ | $0,1,2,3,4,5,6,7,10$ | $72$ | Row $8$: $8(n+6)/(n-2)$ |

These are identities of rational functions in $n$, not values at chosen physical dimensions. Together with (12)–(16), they exhaust every depth and both actual highest null lines.

## Trace and full scope

The exact symbolic matrix construction and eliminations are retained in [spin-rooted-body-symbolic.py](spin-rooted-body-symbolic.py) and [spin-rooted-body-boundary.py](spin-rooted-body-boundary.py). They use only coefficient arithmetic over rational-function fields and the complete presentation (5). The generic calculation is run with

```text
uv run --with sympy python <symbolic-script> <head-index>
```

where the head index is one or two. The boundary calculation accepts the body depth and head index. Neither script substitutes a finite physical $n$ or computes a numerical exterior-algebra rank.

Every possible highest null coefficient in one label-four module is (6) or (7), and both have been excluded. For an arbitrary finite mixture of depths and full symplectic multiplicities, choose a nonzero component of $\gamma$ and a multiplicity functional that does not kill it. All of (1)–(4) project to that same complete module. The corresponding contradiction applies, so mixing cannot repair the rooted source.

This proves the theorem for every full label-four body projection. It removes the fourth-power-window obstruction for this specific actual rooted auxiliary family. Other labels, auxiliary response cases and the subsequent eta and corrected-differential steps must be supplied by their own arguments.
