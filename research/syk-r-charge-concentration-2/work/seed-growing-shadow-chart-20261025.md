# A factor chart with a linearly growing shadow allowance

Date: 2026-10-25. Author: Lacia. Status: analytical deduction from published shadow stability, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

The earlier shadow allowance of two extends to every $b\le q$. A sufficiently small, explicitly chosen stability parameter makes the outside portion of an almost-clique expand fast enough to absorb a deficit of up to $b-1$ members. The resulting exterior presentation is over an actual subspace of codimension at most $b-1$; this subspace need not be a coordinate subspace.

## Parameter and threshold

Let $q\ge7$ be odd, and define

\[
m=3q,\qquad h=2q+2,\qquad r=h-1=2q+1,
\qquad D=q-1,
\]

\[
S=\binom mr=\binom{3q}{q-1},
\qquad L=\frac{5q-1}{2},
\qquad B_q=\binom Lr.
\tag{1}
\]

For integers

\[
1\le b\le q,\qquad 0\le t\le b-1,
\]

assume

\[
\boxed{\qquad
b+(2q+2)t
\le10^{-9}\min\left\{
\frac{S}{192q},\frac{2B_q}{q-1}
\right\}.
\qquad}
\tag{2}
\]

The single stronger condition

\[
\boxed{\qquad
2q^2+q-2
\le10^{-9}\min\left\{
\frac{S}{192q},\frac{2B_q}{q-1}
\right\}
\qquad}
\tag{3}
\]

implies (2) simultaneously for every $b,t$ in the stated range. It holds for all sufficiently large odd $q$: the elementary product formula gives

\[
S\ge3^{q-1},
\qquad
B_q=\binom{(5q-1)/2}{(q-3)/2}
\ge5^{(q-3)/2}.
\tag{4}
\]

No finite threshold value of $q$ is evaluated.

## Combinatorial rigidity

**Theorem.** Let $\mathcal F$ be a family of $h$-subsets of an $(m+1)$-element ground set. Suppose

\[
|\mathcal F|=\binom mh-t,
\qquad
|\partial\mathcal F|\le S+b.
\tag{5}
\]

Under (2), there is an $m$-element set $M$ such that $\mathcal F$ consists of all members of $\binom Mh$ except for exactly $t$ of them.

The primary input is the first assertion of [Keevash–Long, *Stability for vertex isoperimetry in the cube*, Theorem 1.2](https://people.maths.ox.ac.uk/keevash/papers/vip-journal.pdf). With parameter $\delta\in(0,1)$, that assertion says that a family of size $\binom xh$ with shadow at most $(1+10^{-9}\delta/x)\binom x{h-1}$ is within symmetric difference $\delta\binom{|M|-1}{h-1}$ of a clique on $|M|\in\{\lfloor x\rfloor,\lceil x\rceil\}$ vertices. The proof below does not use its additional local comparison conclusion.

**Proof.** Put

\[
C=\binom{m-1}r,
\qquad
\delta=\min\left\{\frac1{64},\frac{2B_q}{C}\right\}.
\tag{6}
\]

The identity $S/C=m/D$ shows that (2) is exactly the sufficient inequality

\[
b+ht\le10^{-9}\frac{\delta}{m}S.
\]

Add $t$ missing sets to $\mathcal F$, obtaining a family $\mathcal F^+$ of size $\binom mh$. Since each added set introduces at most $h$ shadow members,

\[
|\partial\mathcal F^+|\le S+b+ht
\le\left(1+10^{-9}\frac\delta m\right)S.
\]

The stability theorem supplies an $m$-element set $M$ with

\[
\left|\mathcal F^+\mathbin\triangle\binom Mh\right|
\le\delta C.
\tag{7}
\]

Let $a$ be the number of sets of $\mathcal F$ outside $M$. The two families in (7) have equal size, and $\mathcal F\subset\mathcal F^+$, so

\[
a\le\frac{\delta C}{2}\le B_q.
\tag{8}
\]

Exactly $a+t$ sets are missing from the clique on $M$. There is a single ground-set vertex $z$ outside $M$, so the outside sets are $\{z\}\cup B$, with $B$ ranging over a family $\mathcal B\subset\binom Mr$ of size $a$.

Let $e$ be the number of inside shadow members lost by deleting the $a+t$ clique members. Every lost $r$-set has all $m-h+1=D$ of its $h$-extensions deleted. Counting incidences gives

\[
e\le\frac{h(a+t)}D.
\tag{9}
\]

The new shadow members containing $z$ are exactly $\{z\}\cup\partial\mathcal B$. The outside sets can also restore inside shadow members, which only improves the estimate. Hence

\[
|\partial\mathcal F|-S
\ge |\partial\mathcal B|-e.
\tag{10}
\]

Suppose $a>0$. The following three cases contradict the shadow allowance $b$.

### One outside set

If $a=1$, then $a+t\le b\le q$. Two distinct lost inside $r$-sets would require at least $2D-1=2q-3$ deleted clique members: each has $D$ extensions, and their extension families meet in at most one set. Since $q<2q-3$, at most one inside shadow member is lost. Therefore

\[
|\partial\mathcal F|-S\ge r-1=2q>b.
\tag{11}
\]

### An intermediate outside family

Suppose $2\le a\le2b-1$. Two distinct members of $\mathcal B$ have at most one common member of their lower shadows. Inclusion–exclusion therefore gives

\[
|\partial\mathcal B|\ge ar-\binom a2.
\]

Using $t\le q-1$, equations (9)–(10) bound the excess below by

\[
g(a)=a(2q+1)-\frac{a(a-1)}2
-\frac{(2q+2)(a+q-1)}{q-1}.
\tag{12}
\]

The interval under consideration lies in $[2,2q-1]$. Since $g$ is concave, its minimum on that larger interval occurs at an endpoint. Direct simplification gives

\[
g(2)=2q-5-\frac8{q-1}>q,
\]

\[
g(2q-1)=2q^2-3q-10-\frac4{q-1}>q
\qquad(q\ge7).
\tag{13}
\]

Thus the excess is larger than $q\ge b$.

### A large outside family

Suppose $a\ge2b$. Write $a=\binom yr$ with $r\le y\le L$, which is possible by (8). The Lovász form of the shadow theorem, recalled immediately before Theorem 1.2 in the same primary paper, gives

\[
|\partial\mathcal B|
\ge\binom y{r-1}
=a\frac r{y-r+1}
\ge a\frac{2r}D,
\tag{14}
\]

because $L-r+1=D/2$. Therefore

\[
|\partial\mathcal F|-S
\ge\frac{(2r-h)a-ht}D
=\frac{2qa-ht}D.
\]

Using $a\ge2b$ and $t\le b-1$, this is at least

\[
\frac{4qb-(2q+2)(b-1)}{q-1}
=2b+2+\frac4{q-1}>b.
\tag{15}
\]

The three cases cover every $a\ge1$. Hence $a=0$, proving the theorem. $\square$

## Actual exterior presentation

Let $V$ have dimension $N=3q+1$, and let

\[
U\subset\Lambda^{q-1}V,
\qquad
\dim U=\binom{3q}{q-2}-t,
\qquad
\dim VU\le S+b.
\tag{16}
\]

Under the same parameter range and threshold (2), there is a splitting

\[
V=\mathbb Cx\oplus H
\]

and an actual linear subspace $A_0\subset\Lambda^{q-2}H$ of codimension $t$ such that

\[
\boxed{\qquad
U=\{xA+f(A):A\in A_0\},
\qquad
f:A_0\longrightarrow\Lambda^{q-1}H.
\qquad}
\tag{17}
\]

Indeed, fix an exterior monomial order. The leading-monomial family of $U$ has the dimension in (16), and its upper shadow is contained in the leading-monomial family of $VU$. Taking coordinate complements produces an $h$-uniform family satisfying (5). The theorem shows that the leading monomials of $U$ comprise a full vector-factor family with $t$ monomials removed. Projection onto the retained pivot coordinates is injective. Consequently projection onto the entire factor subspace $x\Lambda^{q-2}H$ is also injective, and its image has codimension $t$. This image is $xA_0$, and its complementary coordinates define $f$.

The omitted pivot coordinates can be nonzero linear functions of the retained ones. Thus $A_0$ is an arbitrary actual codimension-$t$ subspace; it need not be a coordinate section, nor does the argument identify its defining linear functionals as decomposable. No lifting of a common factor from an initial subspace is assumed.

## Application to the seed annihilator

On the established primitive open, let $a\in\mathcal R_\beta\setminus\{0\}$ and suppose

\[
\dim\operatorname{Ann}(a)^q=S+b,
\qquad 1\le b\le q.
\]

The [minimal-annihilator bound](seed-radical-minimal-annihilator-20261025.md) gives

\[
r_{q-1}=S+t,
\qquad0\le t\le b-1.
\]

Thus $U=\operatorname{Ann}(a)^{q-1}$ satisfies (16), and (17) follows under (2), or uniformly under (3). Neither the zero-derivative branch nor the identity $K^2=\beta K$ is used.

This note supplies the graph presentation only. Turning it into a common vector factor requires a division statement for the actual codimension-$t$ section $A_0$, together with the corresponding curvature bound. That is an additional geometric step; the combinatorial theorem does not substitute a coordinate section for $A_0$ or establish common-radical vanishing by itself.
