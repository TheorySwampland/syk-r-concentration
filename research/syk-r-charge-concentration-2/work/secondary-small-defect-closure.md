# Secondary small-defect closure

Date: 2026-10-25. Author: Lacia research team.

Status: actual primitive alignment proves that a residual generator space of dimension at most $q$ has no positive exterior shadow. Consequently the remaining secondary common radical vanishes under that small-defect hypothesis. The generic endpoint-corank hypothesis that supplies one such bound is still unproved, and this note does not establish the full RC statement. The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

This note continues the [complete kernel resolution and jet quotient](balanced-kernel-resolution-and-jet-quotient.md), the [orthogonal line geometry](balanced-kernel-orthogonal-line-geometry.md), and the [quadratic-curvature obstruction](secondary-linear-prolongation-exclusion.md).

## Setup

Let $q\ge7$ be odd, let $W$ have dimension $N=3q-3$, and let $E=\Lambda W$. Assume that $\eta\in E^q$ satisfies

$$
\eta\wedge-:E^{q-2}\longrightarrow E^{2q-2}
\quad\text{is injective}.
\tag{1}
$$

Put

$$
M=H_\eta,\qquad A_0=M^{q-1},\qquad
U=E A_0,\qquad F=M/U,\qquad G=F^q.
\tag{2}
$$

There is no incoming boundary in degree $q-1$, so $A_0=\operatorname{Ann}(\eta)^{q-1}$ is an actual subspace of $E^{q-1}$. The earlier generator theorem proves, using only (1), that $M$ is generated in degrees $q-1$ and $q$. Therefore $F$ is generated in degree $q$, with generator space $G$.

Fix a volume on $W$. The perfect cohomological pairing

$$
M^j\times M^{N-j}\longrightarrow\mathbb C,
\qquad ([a],[b])\longmapsto\operatorname{top}(ab)
\tag{3}
$$

identifies the graded dual of $F$ with the submodule

$$
T=U^\perp\subseteq M,
\qquad T^j\cong(F^{N-j})^*.
\tag{4}
$$

In particular,

$$
T^{2q-3}=G^*,\qquad T^{2q-2}=0.
\tag{5}
$$

Thus every member of $G^*$ is a socle class of $M$. Pairing (3) is a pairing of cycle representatives; no assertion that top integration descends from the product in $H_\eta^N$ is needed.

## Actual quadratic lift

For a class $[w]\in G^*\subseteq M^{2q-3}$ and $y\in W$, the socle condition gives a unique primitive

$$
b_w(y)\in E^{q-2},\qquad
\eta b_w(y)=yw.
\tag{6}
$$

Uniqueness follows from (1), and makes $b_w(y)$ linear in $y$ and in $[w]$ after choosing representatives. Define

$$
\boxed{\qquad h_w(y)=y b_w(y)\in A_0.\qquad}
\tag{7}
$$

This is an actual quadratic polynomial vector, rather than only a class modulo boundaries. Indeed,

$$
\eta h_w(y)=-y\eta b_w(y)=0.
$$

Replacing $w$ by $w+\eta c$ replaces $b_w(y)$ by $b_w(y)-yc$, so it leaves (7) unchanged. Consequently (7) defines a linear map

$$
h:G^*\longrightarrow\operatorname{Sym}^2(W^*)\otimes A_0.
\tag{8}
$$

**Lemma.** The map (8) is injective.

If $h_w(y)$ vanishes identically, ordinary vector Koszul exactness applied to the linear polynomial vector $b_w(y)$ gives $b_w(y)=yc$ for one constant $c\in E^{q-3}$. Equation (6) then gives

$$
y(w+\eta c)=0\qquad\text{for every }y\in W.
$$

Since $\deg(w)=2q-3<N$, this forces $w=-\eta c$. Hence $[w]=0$.

## Divisibility identity

For each $y$, let $h_y:G^*\to A_0$ denote evaluation of (8) at $y$. Actual exterior multiplication gives

$$
\boxed{\qquad
h_y\circ\bigl(y:T^{2q-4}\longrightarrow T^{2q-3}=G^*\bigr)=0.
\qquad}
\tag{9}
$$

To prove it, suppose $[w]=y[t]$ in $M$. Choose cycle representatives, so

$$
w=yt+\eta c.
$$

Then $yw=-\eta yc$. Uniqueness in (6) forces $b_w(y)=-yc$, and therefore $h_w(y)=0$. This proves (9). The sign in the adjoint of exterior multiplication under (3) has no effect on the vanishing identity.

The use of (1) in this argument is essential: it forces the primitive of $yw$ to be the one visibly divisible by $y$. A self-dual exterior module with the same support and generator degrees need not have this property.

**Criterion.** If $h_y$ is injective for general $y\in W$, then

$$
WF^q=0,
\qquad F^j=0\quad(j>q).
\tag{10}
$$

Indeed, (9) makes $y:T^{2q-4}\to G^*$ zero for general $y$. This map depends linearly on $y$, so it is zero for every $y$. Duality makes every map $y:F^q\to F^{q+1}$ zero. Since $F$ is generated in degree $q$, all its higher pieces vanish.

For dimension one, injectivity of (8) already applies the criterion: its one nonzero quadratic vector does not vanish identically. Equivalently, a nonzero linear map $y\mapsto yf$ for a generator $f\in G$ would force that same quadratic vector to vanish on a dense open set by (9). The following alignment argument extends this closure to every $\dim G\le q$.

## Linear shadow bound

**Lemma.** If $[t]\in M^d$ is nonzero and $d\le2q-4$, then

$$
\boxed{\qquad
\dim W[t]\ge N-d.
\qquad}
\tag{11}
$$

Let $L\subseteq W$ be the kernel of the map $y\mapsto y[t]$. For $y\in L$, there is a unique primitive

$$
\eta b(y)=yt,\qquad\deg b=d+1-q.
$$

Multiplication by $\eta$ is injective in every degree at most $q-2$: otherwise wedging a nonzero lower kernel element to degree $q-2$ would contradict (1). Therefore the displayed primitives are unique, and

$$
\eta\,y b(y)=0,\qquad
\deg(yb)=d+2-q\le q-2
\quad\Longrightarrow\quad yb(y)=0.
\tag{12}
$$

Regard $b(y)$ as a linear polynomial vector on $L$. The vector Koszul complex for the variables in $L$, with coefficients in the exterior algebra of a complementary space, gives

$$
b(y)=yc
$$

for one constant $c\in E^{d-q}$. There is no exception from the top exterior degree of $L$: that Koszul cohomology is concentrated in polynomial degree zero, whereas $b(y)$ has polynomial degree one. A negative primitive degree means there was no boundary to begin with, and the same conclusion holds with $c=0$.

It follows that

$$
y(t+\eta c)=0\qquad(y\in L).
$$

Thus the representative $t+\eta c$ is divisible by the top exterior product of $L$. Since $[t]\ne0$, this representative is nonzero, so $\dim L\le d$. Therefore

$$
\dim W[t]=N-\dim L\ge N-d,
$$

as claimed. This is a statement about actual cohomology classes and their multiplication; no dimension-only replacement of the module is used.

## Small generator space

If $F^{q+1}\ne0$, choose a nonzero

$$
[t]\in T^{2q-4}=(F^{q+1})^*.
$$

Its linear shadow lies in $T^{2q-3}=G^*$. Lemma (11) gives

$$
\dim G\ge\dim W[t]\ge N-(2q-4)=q+1.
\tag{13}
$$

Taking the contrapositive and using generation of $F$ in degree $q$ proves the following result.

**Theorem.** Under (1),

$$
\boxed{\qquad
\dim G\le q\quad\Longrightarrow\quad
F=F^q=G\text{ with }WF=0.
\qquad}
\tag{14}
$$

The equality is one of graded exterior modules: $G$ is placed in degree $q$, and every positive-degree element of $E$ acts by zero. In particular, for odd $q\ge7$,

$$
\boxed{\qquad
\dim G\le q\quad\Longrightarrow\quad F^{2q-6}=0.
\qquad}
\tag{15}
$$

Thus a nonzero target shadow requires at least $q+1$ residual degree-$q$ generators. The theorem does not assert that $q+1$ generators suffice to produce such a shadow.

There is also a necessary Hilbert-function constraint at every higher step. If $s\ge1$ and $F^{q+s}\ne0$, choose a nonzero dual class in $T^{2q-3-s}$. Applying (11) gives

$$
\boxed{\qquad
F^{q+s}\ne0
\quad\Longrightarrow\quad
\dim F^{q+s-1}\ge q+s.
\qquad}
\tag{16}
$$

This is a bound on the immediately preceding graded piece. No binomial growth bound on $G$ is inferred from it.

## Secondary consequence

Now suppose $\eta=\gamma\bmod x$ for a balanced odd form $\gamma$ on a space $V$ of dimension $3q-2$. Balancedness supplies (1) for every nonzero $x$. The earlier jet-quotient theorem gives

$$
F\cong H_\gamma/(xH_\gamma+E_VJ_x)
\tag{17}
$$

and identifies the remaining common radical as

$$
(R^{q+3})^*\cong F^{2q-6}.
\tag{18}
$$

Let $d_x$ be the generic corank of the actual alternating endpoint map on $V/S$, for two-planes $S\subset V$ containing $x$. The orthogonal line theorem proves $d_x\le1\Rightarrow\dim G\le1$. Combining it with (15) gives the new implication

$$
\boxed{\qquad
d_x\le1
\quad\Longrightarrow\quad
F^{2q-6}=0
\quad\Longrightarrow\quad
R^{q+3}=0.
\qquad}
\tag{19}
$$

This closes the quadratic secondary prolongation through its existing injective curvature map, even when the residual degree-$q$ generator itself does not vanish. More generally, the independent hypothesis $\dim G\le q$ has the same consequence.

The endpoint-corank estimate $d_x\le1$ remains an additional unproved hypothesis. Equation (19) removes the previously unresolved higher exterior shadow from that conditional route; it does not supply the missing endpoint rank or eliminate every higher polynomial prolongation.
