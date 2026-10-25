# The first dependent contraction space forces division

Date: 2026-10-25. Author: Lacia research team. Status: analytical result, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

The first contraction space large enough to be dependent at every vector has a rigid actual form: it is the full space of top-minus-one forms on one fixed support. The resulting quotient-bundle extension closes the first diagonal sector left by full-curvature duality. In the seed problem this extends uniform actual factor rigidity to annihilator dimension $S+q$. The final section uses the separate classification of one additional contraction dimension to reach $S+q+1$ under the wider shadow threshold. Both conclusions are independent of the zero-derivative branch.

## Contraction classification

Let $H$ have dimension $m$, let $2\le\ell\le m-2$, and let

\[
B\subset\Lambda^\ell H^*,\qquad\dim B=\ell+1.
\]

Assume contraction is dependent at every vector:

\[
\forall v\in H\setminus\{0\}\quad
\exists\lambda\in B\setminus\{0\}:\ \iota_v\lambda=0.
\tag{1}
\]

**Theorem 1.** There is an $(\ell+1)$-dimensional subspace $F\subset H^*$ such that

\[
\boxed{\qquad B=\Lambda^\ell F.\qquad}
\tag{2}
\]

**Proof.** Consider the projective incidence

\[
I=\{([v],[\lambda])\in\mathbb P(H)\times\mathbb P(B):\iota_v\lambda=0\}.
\]

Every nonzero degree-$\ell$ form has contraction rank at least $\ell$: it descends to a nonzero degree-$\ell$ form on the quotient by its radical. Its incidence fiber over $[\lambda]$ therefore has dimension at most $m-\ell-1$. Since $\dim\mathbb P(B)=\ell$,

\[
\dim I\le\ell+(m-\ell-1)=m-1.
\tag{3}
\]

Hypothesis (1) makes the other projection surjective onto $\mathbb P(H)$, so an irreducible component of $I$ has dimension $m-1$. Its image in $\mathbb P(B)$ must have dimension $\ell$, by the same fiber bound. On its general fiber the contraction rank is exactly $\ell$. Thus a general element of $B$ has an $\ell$-dimensional essential support and is decomposable. Decomposability is closed, so every nonzero element of $B$ is decomposable.

Here the needed classification of a linear family of decomposable forms is elementary. Its support $\ell$-planes are pairwise adjacent: two distinct supports meet in dimension $\ell-1$, since the sum of their representing forms is again decomposable. Indeed, after factoring their common exterior factor, a sum on disjoint remaining supports of dimension at least two is not decomposable.

Choose two supports $A_1,A_2$, put $R=A_1\cap A_2$ and $F_0=A_1+A_2$, and note $\dim R=\ell-1$, $\dim F_0=\ell+1$. Any support $C$ adjacent to both either contains $R$ or lies in $F_0$. To prove this, if $R\not\subset C$, the two $(\ell-1)$-spaces $A_i\cap C$ intersect in dimension $\ell-2$ and span $C$, so $C\subset F_0$.

If every support contains $R$, then a general $v$ fails to annihilate $R$, hence annihilates no nonzero member of $B$, contradicting (1). Otherwise choose $C\subset F_0$ not containing $R$. Any support outside $F_0$ would have to contain $R$ and would meet $C$ in dimension $\ell-2$, again impossible. Hence every support lies in $F_0$. Now $B\subset\Lambda^\ell F_0$, and both spaces have dimension $\ell+1$, proving (2). $\square$

The proof is an incidence argument for actual exterior forms. It does not require a classification of arbitrary locally dependent operator spaces.

## Division at the classified core

Let $A_0=B^\perp\subset\Lambda^\ell H$ with $B=\Lambda^\ell F$ as in (2), and let

\[
f:A_0\longrightarrow\Lambda^{\ell+1}H
\]

be linear. Suppose that for every general $v$ and every $A\in A_0$,

\[
vA=0\quad\Longrightarrow\quad vf(A)=0.
\tag{4}
\]

The [contraction-core division theorem](seed-contraction-core-division-20261025.md), in its case with no extra constraints, gives

\[
f(A)=A\wedge w\quad(A\in A_0)
\tag{5}
\]

for one fixed vector $w$. This step holds for $\ell\ge2$ and $m\ge\ell+3$, which includes the seed range below.

The geometry differs from the surjective-quotient case. Choose a nonzero volume $\phi\in\Lambda^{\ell+1}F$ and put $Z=\mathbb P(F^\perp)\subset\mathbb P(H)$. Away from $Z$, the image of $A_0$ in $\Lambda^\ell(H/\langle v\rangle)$ is the kernel of the functional $\iota_v\phi$. Thus (4) descends to a bundle map on the kernel of

\[
\Lambda^\ell\mathcal Q\longrightarrow\mathcal O(1).
\]

Because $Z$ has codimension $\ell+1\ge3$ and $H^1(\Lambda^{\ell+1}\mathcal Q(-1))=0$, this map extends to $\Lambda^\ell\mathcal Q$. Hartogs extension and the full-domain bundle homomorphism calculation then give (5). The companion note supplies the exact descent and cohomology argument, including a version with additional constraints.

## Seed consequence

Let $q\ge7$ be odd, let $\dim V=3q+1$, and put

\[
S=\binom{3q}{q-1},
\qquad B_q=\binom{(5q-1)/2}{2q+1}.
\]

Use the same eventual threshold as the [growing-shadow theorem](seed-growing-shadow-chart-20261025.md):

\[
\boxed{\qquad
2q^2+q-2\le10^{-9}\min\left\{\frac{S}{192q},\frac{2B_q}{q-1}\right\}.
\qquad}
\tag{6}
\]

Let $\beta$ lie on the established full primitive open and let $0\ne a\in\mathcal R_\beta$ be a raw radical representative. Suppose

\[
\dim\operatorname{Ann}(a)^q=S+b,
\qquad1\le b\le q.
\tag{7}
\]

The exact Hilbert-shadow inequality supplies

\[
\operatorname{rank}(a:E_{q-1}\to E_{2q})=S+t,
\qquad0\le t\le b-1\le q-1.
\]

The growing chart gives $V=\mathbb Cx\oplus H$ and

\[
U=\operatorname{Ann}(a)^{q-1}
=\{xA+f(A):A\in A_0\},
\qquad\operatorname{codim}A_0=t,
\qquad\dim VU\le S+b.
\tag{8}
\]

If $t\le q-2$, full-curvature duality already makes $U$ share a vector factor. The same conclusion holds if $t=q-1$ and some quotient projection $A_0\to\Lambda^{q-2}(H/\langle v\rangle)$ is surjective. In the remaining case set $\ell=q-2$. Then $\dim A_0^\perp=q-1=\ell+1$, and every quotient projection is deficient. This is exactly (1), so Theorem 1 gives

\[
A_0^\perp=\Lambda^\ell F,
\qquad\dim F=\ell+1=q-1.
\tag{9}
\]

Let $Z_0=F^\perp\subset H$, and choose a complement $T$ to $Z_0$. Then

\[
A_0=Z_0\Lambda^{\ell-1}H,
\qquad
HA_0=Z_0\Lambda^\ell H.
\]

Since $\dim T=\ell+1$, the latter space has codimension one in $\Lambda^{\ell+1}H$. Hence the pure shadow

\[
\Xi=VU\cap\Lambda^qH
\quad\text{has dimension}\quad e\le b+1\le q+1.
\tag{10}
\]

For a general vector $v\in H$, one has $\Xi\cap v\Lambda^{q-1}H=0$. The incidence of nonzero $\xi\in\Xi$ with vector factors has projective dimension at most $e+q-2\le2q-1<3q-1$. Multiplying $xA+f(A)$ by such a $v$ proves (4). Core division therefore makes $U=(x+w)A_0$ in this last case too.

Finally, writing $a=(x+w)b_0+c$ with $c\in\Lambda^{q+1}H$, the relation $aU=0$ gives $cA_0=0$. Multiplication by $c$ on all of $\Lambda^{q-2}H$ has rank at most $t\le q-1$. A nonzero $c$ has rank at least $\binom{2q-1}{q-2}>q-1$. Therefore $c=0$.

We have proved the actual uniform factor theorem

\[
\boxed{\qquad
\dim\operatorname{Ann}(a)^q\le S+q
\quad\Longrightarrow\quad a\text{ has a nonzero linear factor}.
\qquad}
\tag{11}
\]

## Common radical and quotient

The affine factor-locus theorem and upper semicontinuity of annihilator dimension now imply

\[
\boxed{\qquad
R_\beta\ne0\quad\Longrightarrow\quad
\dim\operatorname{Ann}(a)^q\ge S+q+1
\quad\text{for every }0\ne a\in\mathcal R_\beta.
\qquad}
\tag{12}
\]

Applying this to the nonzero incoming boundary $a=z\beta$, whose annihilator dimension is $S+1+\dim H^q_{\beta\bmod z}$, gives

\[
\boxed{\qquad
\exists z\ne0:\ \dim H^q_{\beta\bmod z}\le q-1
\quad\Longrightarrow\quad R_\beta=0.
\qquad}
\tag{13}
\]

Thus a surviving nonzero common radical would require $\dim H^q_{\beta\bmod z}\ge q$ for every line $z$.

No zero-derivative hypothesis enters the argument. The result closes the first dependent-contraction configuration rather than assuming general-position behavior of its defining section. The next section incorporates the separate classification of one additional contraction dimension. Existence of a critical quotient meeting (13) and a jointly injective actual pair of middle multipliers remain open.

## One further contraction dimension

The [small contraction-space classification](seed-small-contraction-space-20261025.md) proves that, for $\ell\ge5$, every space $B\subset\Lambda^\ell H^*$ of dimension at most $\ell+2$ satisfying (1) contains

\[
B_0=\Lambda^\ell F,
\qquad\dim F=\ell+1,
\qquad\dim(B/B_0)\le1.
\tag{14}
\]

Its proof treats the possible quadric component of the decomposable locus using the actual rank-two decomposition-locus theorem, including degenerate quadric cones. We use that proved classification as a separate input here.

Assume $q\ge25$ is odd and satisfies the wider threshold

\[
\boxed{\qquad
4q^2-8\le10^{-9}\min\left\{
\frac{S}{192q},
\frac{2\binom{2q+5}{4}}{q-1}
\right\}.
\qquad}
\tag{15}
\]

The [extended shadow theorem](seed-dual-shadow-range-20261025.md) then supplies the actual chart whenever $b\le2q-2$. In particular, if $b\le q+1$, then

\[
0\le t\le b-1\le q=\ell+2.
\]

If one quotient projection of $A_0$ is surjective, full-curvature duality gives division, since its pure curvature has dimension at most $b\le q+1\le2q-1$. Otherwise $B=A_0^\perp$ satisfies (1), and (14) applies. The contraction-core theorem permits the one extra constraint because $1\le\ell-2$. It also gives $\operatorname{codim}(HA_0)=1$, so the pure curvature has dimension at most

\[
e\le b+1\le q+2\le2q.
\]

This is precisely within the generic-vector divisibility range for the core theorem. Thus $U=(x+w)A_0$ again, and the complementary multiplication bound excludes the residual $c$, since $t\le q<\binom{2q-1}{q-2}$.

Consequently, under (15),

\[
\boxed{\qquad
\dim\operatorname{Ann}(a)^q\le S+q+1
\quad\Longrightarrow\quad a\text{ has a nonzero linear factor}.
\qquad}
\tag{16}
\]

The corresponding full pointwise consequences are

\[
\boxed{\qquad
R_\beta\ne0\quad\Longrightarrow\quad
\dim\operatorname{Ann}(a)^q\ge S+q+2
\quad(0\ne a\in\mathcal R_\beta),
\qquad
\dim H^q_{\beta\bmod z}\ge q+1
\quad(z\ne0).
\qquad}
\tag{17}
\]

Equivalently, existence of one critical line quotient with $\dim H^q_{\beta\bmod z}\le q$ forces $R_\beta=0$ under (15). No such quotient is constructed. The earlier conclusion (11) retains its separate, less restrictive threshold (6). Neither theorem establishes a jointly injective actual pair or an all-$N$ propagation step, and no new RC case is claimed.
