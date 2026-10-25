# Secondary residual shadow rank

Date: 2026-10-25. Author: Lacia research team.

Status: an actual product-space realization and a stronger necessary generator bound, awaiting independent review. Survival of the critical residual shadow requires at least $\sqrt2\,q+O(1)$ degree-$q$ generators. Iterating only the resulting scalar shadow inequalities gives no additional bound in the stated range. This does not prove secondary minimality or RC.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used. The proof combines the [actual linear-shadow estimate](secondary-small-defect-closure.md) with the two-degree generation in the [jet-quotient note](balanced-kernel-resolution-and-jet-quotient.md). The numerical limitation follows the method of the earlier [balanced shadow tower](20261025-multishadow-numerical-limit.md), after establishing the different actual product identity needed here.

## Setup

Let $q\ge7$ be odd, let $\dim W=N=3q-3$, put $E=\Lambda W$, and suppose

$$
\eta:E^{q-2}\hookrightarrow E^{2q-2}.
$$

Write

$$
M=H_\eta,\qquad A_0=M^{q-1},\qquad
F=M/(EA_0),\qquad G=F^q,\qquad g=\dim G.
$$

The established generator theorem gives

$$
M=EA_0+EM^q.
\tag{1}
$$

The perfect pairing of cycle representatives identifies the dual of $F$ with

$$
T=(EA_0)^\perp\subseteq M,
\qquad T^j=(F^{N-j})^*.
\tag{2}
$$

Fix $s\ge1$ and a nonzero class

$$
[a]\in T^{2q-3-s},\qquad d=2q-3-s.
\tag{3}
$$

Only degrees for which (3) is nonzero are considered. In particular, the critical residual target $F^{2q-6}$ corresponds to $s=q-6$ and $d=q+3$.

## Actual product realization

The defining orthogonality of $T$ implies the literal identity

$$
aA_0=0\quad\text{in }E.
\tag{4}
$$

Indeed, $aA_0$ has degree $N-s-1$. Its product with every complementary $(s+1)$-form is the pairing of $[a]$ with a member of $EA_0$, and hence is zero. Exterior duality proves (4). The identity is independent of the representative of $[a]$ because every member of $A_0$ is an actual $\eta$-cycle.

Define the literal space

$$
Z_a=aM^q\subset E^{N-s},\qquad r=\dim Z_a.
\tag{5}
$$

Here one chooses cycle representatives in $M^q$. Both boundary ambiguities disappear in the product because the other factor is a cycle. By (4), the map factors through $G$.

For $0\le j\le s$, transposing the actual cohomology multiplication by $a$ gives

$$
\dim(E^{s-j}[a])=\dim(aM^{q+j}).
$$

Equation (1), together with (4), then proves

$$
\boxed{
d_j:=\dim(E^{s-j}[a])=\dim(E^jZ_a)
\qquad(0\le j\le s).
}
\tag{6}
$$

In particular,

$$
d_0=r\le g,\qquad d_s=1.
\tag{7}
$$

The space $Z_a$ is nonzero: otherwise (1) and (4) would make $[a]$ pair to zero with all of $M$, contrary to perfect duality. Every $E^jZ_a$ with $j\le s$ is then nonzero by exterior duality, so all $d_j$ are positive. Equation (6) does not embed $M$ into an exterior algebra. It identifies only these selected dimensions with shadows of the actual literal product space (5).

## Shadow inequality

Let $\partial_\ell(r)$ be the Kruskal–Katona lower-shadow function for $r$ distinct $\ell$-subsets. The exact colex form used here is stated in the introduction of Peter Keevash's [*Shadows and intersections: stability and new proofs*](https://arxiv.org/pdf/0806.2023), before the weaker Lovász form in Theorem 1.

For completeness, row-reduce an exterior subspace in a fixed multiplicative exterior monomial order. If a basis vector lies outside a leading support, multiplying by it preserves that leading term with the new vector appended. Consequently the leading supports of the next upper shadow include the upper shadow of the initial leading supports. Taking complementary supports converts this inclusion into the ordinary lower-shadow bound, as in the earlier [penultimate-shadow proof](20261025-penultimate-shadow-rank.md).

Applying that argument to $E^{j-1}Z_a$ gives

$$
d_j\ge\partial_{s-j+1}(d_{j-1}).
\tag{8}
$$

On the other hand, $E^{s-j}[a]\subset T^{2q-3-j}$ embeds by vector multiplication into

$$
\operatorname{Hom}\bigl(W,E^{s-j+1}[a]\bigr).
$$

Every nonzero member has linear-shadow rank at least

$$
N-(2q-3-j)=q+j
$$

by the actual primitive-alignment theorem. The projective linear matrix space therefore avoids rank at most $q+j-1$. The determinantal codimension bound gives

$$
\boxed{
\partial_{s-j+1}(d_{j-1})
\le d_j
\le(d_{j-1}-q-j+1)(2q-j-2),
\qquad1\le j\le s.
}
\tag{9}
$$

This applies the projective dimension theorem to an actual matrix space; no generic-matrix replacement is made.

The first step is the useful necessary condition

$$
\boxed{\qquad
\partial_s(r)\le(r-q)(2q-3),\qquad q+1\le r\le g.
\qquad}
\tag{10}
$$

The lower bound $r\ge q+1$ follows by applying the linear-shadow theorem to a nonzero member of $E^{s-1}[a]\subset M^{2q-4}$.

## Critical generator bound

Suppose $F^{2q-6}\ne0$, and take $s=q-6$. For every odd $q\ge15$, (10) implies

$$
\boxed{
g\ge
\left\lceil\frac{\sqrt{8q^2+64q+49}-17}{2}\right\rceil
=\sqrt2\,q+O(1).
}
\tag{11}
$$

To prove this, first suppose $r\le2s$. Write $r=s+1+b$ with $0\le b\le s-1$. The canonical binomial expansion gives

$$
2\partial_s(r)
=s(s+1)+2b(s-1)-b(b-1)
=-r^2+(4s+1)r-2s(s+1).
$$

Substitution in (10) gives

$$
r^2+17r\ge2q^2+16q-60,
$$

which is (11). If $r>2s$, the conclusion is automatic: the positive root in (11) is at most $2s+1=2q-11$ for $q\ge15$, since the squared comparison is $q^2-13q-3\ge0$.

The root in (11) is strictly larger than $q+1$ in this range. Thus the actual residual shadow requires more generators than the previous $q+1$ threshold. The implicit condition (10) remains valid for every odd $q\ge7$, without the explicit-range restriction in (11).

## Limit of scalar iteration

The entire numerical tower (9) alone does not strengthen its first inequality for $q\ge15$. More precisely, let $s=q-6$ and suppose

$$
q+2\le r\le\binom Ns,
\qquad
\partial_s(r)\le(r-q)(2q-3).
\tag{12}
$$

Then the scalar conditions (7)--(9) admit a numerical completion with the strongest linear-annihilator endpoint $d_{s-1}=N$.

Take the initial colex family of $r$ distinct $s$-subsets, and let $a_j$ be the cardinality of its lower $(s-j)$-shadow. Put

$$
d_j=a_j\quad(0\le j\le s-2),
\qquad d_{s-1}=N,\qquad d_s=1.
\tag{13}
$$

Since $r\ge q+2>s+1$, every unchanged shadow of uniformity between two and $s-1$ has size at least

$$
\binom{s+1}{2}=\binom{q-5}{2}\ge3q-3=N
\qquad(q\ge15).
$$

The lower-shadow inequalities are equalities until the modified endpoint, where the lower shadow has at most $N$ vertices. The first upper inequality is (12). At every later step, the elementary deletion estimate gives

$$
d_j\le(s-j+1)d_{j-1}=(q-j-5)d_{j-1}.
$$

For $d\ge N$, the difference between the required upper bound and this deletion bound is

$$
\begin{aligned}
&(d-q-j+1)(2q-j-2)-(q-j-5)d\\
&\qquad=(q+3)d-(q+j-1)(2q-j-2)\\
&\qquad\ge q^2-qj+j^2+10q+j-11>0.
\end{aligned}
$$

Thus (13) satisfies every upper bound as well. It also retains the elementary capacities

$$
d_j\le\binom N{s-j},\qquad d_j\le r\binom Nj.
$$

This is a numerical completion only, not an exterior module or a principal-cohomology counterexample. It proves that a binomial generator bound cannot be obtained merely by iterating these scalar Kruskal–Katona and determinantal inequalities. Stronger growth must use additional compatibility or actual simultaneous primitive alignment.
