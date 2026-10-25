# A star chart from a shadow excess of at most two

Date: 2026-10-25. Author: Lacia. Status: analytical deduction from a published stability theorem, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

A uniform symbolic inequality forces a subspace whose dimension is a full vector-factor space, or one less, and whose first shadow has excess at most two, to admit a graph presentation over that factor space. The conclusion concerns the actual subspace chart, without assuming that a factor of its initial subspace lifts. It supplies the missing global hypothesis for a separate curvature argument.

## Combinatorial statement

Let $q\ge5$, and put

\[
m=3q,\qquad h=2q+2,\qquad
S=\binom m{h-1}=\binom{3q}{q-1}.
\]

Assume the explicit symbolic threshold

\[
\boxed{\qquad
h+2\le\frac{10^{-9}}{64m}\,S.
\qquad}
\tag{1}
\]

It holds for all sufficiently large $q$: the product formula gives $S\ge3^{q-1}$, while the other factors in (1) are polynomial. No finite value of $q$ is evaluated here.

**Theorem.** Let $t\in\{0,1\}$ and let $\mathcal F$ be a family of $h$-subsets of an $(m+1)$-element ground set such that

\[
|\mathcal F|=\binom mh-t,
\qquad
|\partial\mathcal F|\le S+2.
\tag{2}
\]

Then $\mathcal F$ consists of all $h$-subsets of some $m$-element set, with exactly $t$ members removed.

The input is [Keevash–Long, *Stability for vertex isoperimetry in the cube*](https://people.maths.ox.ac.uk/keevash/papers/vip-journal.pdf), Journal of Combinatorial Theory B 145 (2020), Theorem 1.2. Its first assertion, with parameter $\delta_0$, says that a family of size $\binom xh$ whose shadow is at most $(1+10^{-9}\delta_0/x)\binom x{h-1}$ lies within symmetric difference $\delta_0\binom{|L|-1}{h-1}$ of an $h$-clique on $|L|\in\{\lfloor x\rfloor,\lceil x\rceil\}$ vertices. Only this first assertion is needed; the theorem's sharper local comparison is not used.

**Proof.** Add $t$ missing members to form $\mathcal F^+$ of size $\binom mh$. Adding one $h$-set introduces at most $h$ shadow members, so

\[
|\partial\mathcal F^+|\le S+2+h.
\]

By (1), Keevash–Long with $\delta_0=1/64$ gives an $m$-element set $L$ with

\[
\left|\mathcal F^+\mathbin\triangle\binom Lh\right|
\le\frac1{64}\binom{m-1}{h-1}.
\tag{3}
\]

Let $a$ be the number of members of $\mathcal F$ outside $L$. Since $\mathcal F^+$ and the clique have equal size, (3) implies

\[
a\le\frac1{128}\binom{m-1}{h-1}.
\tag{4}
\]

The number of missing members inside $L$ is $a+t$. Since the ambient ground set has only one vertex $z$ outside $L$, the outside part of $\mathcal F$ is uniquely $\{\{z\}\cup B:B\in\mathcal B\}$ for some $(h-1)$-uniform family $\mathcal B\subset\binom L{h-1}$ of size $a$.

Let $D$ count the members of $\binom L{h-1}$ lost from the shadow when the $a+t$ inside sets are removed. Every lost member has all $m-h+1=q-1$ of its extensions removed. Counting these incidences gives

\[
D\le\frac{h(a+t)}{q-1}.
\tag{5}
\]

The shadow members containing $z$ are exactly $\{z\}\cup\partial\mathcal B$, and outside sets can only restore additional shadow members inside $L$. Hence

\[
|\partial\mathcal F|-S
\ge |\partial\mathcal B|-\frac{h(a+t)}{q-1}.
\tag{6}
\]

We show that $a>0$ makes the right side strictly larger than two.

First, for $1\le a\le2q-3$, each member of $\mathcal B$ has $h-1$ lower-shadow members, and two distinct members have at most one common such member. The first two terms of inclusion–exclusion give

\[
|\partial\mathcal B|\ge a(h-1)-\binom a2.
\]

Using $t\le1$, the right side of (6) is therefore at least the concave quadratic

\[
g(a)=a(2q+1)-\frac{a(a-1)}2
-\frac{(2q+2)(a+1)}{q-1}.
\]

Its minimum on this interval occurs at an endpoint. These values are

\[
g(1)=2q-3-\frac8{q-1}>2,
\qquad
g(2q-3)=2q^2-q-13>2
\qquad(q\ge5).
\tag{7}
\]

For $a\ge2(q-1)$, note that

\[
\frac{\binom{m-3}{h-1}}{\binom{m-1}{h-1}}
=\frac{(q-2)(q-3)}{(3q-1)(3q-2)}
>\frac1{128}
\qquad(q\ge5).
\tag{8}
\]

For example, $q-2\ge3q/5$, $q-3\ge2q/5$, and the denominator is less than $9q^2$, giving the stronger lower bound $2/75$. Equations (4) and (8) show $a\le\binom{m-3}{h-1}$. Write $a=\binom y{h-1}$ with $h-1\le y\le m-3$. The Lovász shadow bound, recalled in the same primary paper immediately before Theorem 1.2, gives

\[
|\partial\mathcal B|
\ge\binom y{h-2}
=a\frac{h-1}{y-h+2}
\ge a\frac{2q+1}{q-3}.
\tag{9}
\]

Thus (6) is at least

\[
a\frac{3q+5}{(q-3)(q-1)}
-\frac{2q+2}{q-1}
\ge
2\frac{3q+5}{q-3}-\frac{2q+2}{q-1}
=4+\frac{28}{q-3}-\frac4{q-1}>2.
\tag{10}
\]

The two ranges cover every positive integer $a$, contradicting (2). Therefore $a=0$, and exactly $t$ members are missing from the clique on $L$. $\square$

## Actual exterior chart

Let $V$ have dimension $N=m+1=3q+1$, and put $d=q-1$. Suppose

\[
U\subset\Lambda^dV,
\qquad
\dim U=\binom{3q}{q-2}-t,
\quad t\in\{0,1\},
\qquad
\dim VU\le S+2.
\tag{11}
\]

Under (1), there is a coordinate splitting $V=\mathbb Cx\oplus H$ in which $U$ has the form

\[
\boxed{\qquad
U=\{xA+f(A):A\in A_0\},
\qquad
f:A_0\longrightarrow\Lambda^dH,
\qquad}
\tag{12}
\]

where $A_0=\Lambda^{d-1}H$ if $t=0$, and $A_0$ is a hyperplane in $\Lambda^{d-1}H$ if $t=1$.

To prove this, choose any exterior monomial order and let $\mathcal U$ be the leading-monomial family of $U$. Its upper shadow is contained in the leading-monomial family of $VU$, so it has size at most $S+2$. Taking complements in the $N$ coordinates transforms $\mathcal U$ into a family $\mathcal F$ of degree

\[
N-d=2q+2=h
\]

with $|\mathcal F|=\binom mh-t$ and $|\partial\mathcal F|\le S+2$. The theorem shows that $\mathcal U$ is a full vector-factor family with $t$ monomials removed. Its missing coordinate outside the complementary clique is $x$.

Projection of $U$ onto the pivot coordinates is injective, so projection onto the full factor subspace $x\Lambda^{d-1}H$ is also injective. Its image is the full space when $t=0$ and a hyperplane $xA_0$ when $t=1$. The complementary coordinates define $f$, proving (12).

In the $t=1$ case, the coefficients of the omitted $x$-monomial can depend on the retained pivot coordinates. Thus $A_0$ need not be a coordinate hyperplane, and its defining covector need not be decomposable. The initial-monomial argument does not justify replacing this arbitrary hyperplane by a coordinate one.

In particular, for the seed annihilator $U=\operatorname{Ann}(a)^{q-1}$ and $\dim\operatorname{Ann}(a)^q\in\{S+1,S+2\}$, the established rank bounds give (11). The present argument proves the full-star chart when $r_{q-1}=S$ and an arbitrary-hyperplane chart when $r_{q-1}=S+1$. The [combined annihilator-rigidity argument](seed-nearminimal-annihilator-rigidity-20261025.md) supplies the curvature and gluing step that converts these actual charts into a vector factor. No claim that factors automatically lift from monomial initial subspaces is used.
