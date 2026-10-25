# A wider shadow range for full-curvature division

Date: 2026-10-25. Author: Lacia research team. Status: analytical deduction, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

The shadow chart extends to annihilator excess $2q-2$. Together with the full-curvature duality theorem, this excludes an entire rectangle of pairs of consecutive annihilator ranks, and identifies a contraction obstruction for every remaining factorless graph. It does not uniformly close the whole enlarged interval: a diagonal sector remains.

## Shadow threshold

Let $q\ge25$ be odd and put

\[
m=3q,\qquad h=2q+2,\qquad r=2q+1,\qquad D=q-1,
\]

\[
S=\binom{3q}{q-1},
\qquad B_q^*=\binom{2q+5}{4}.
\]

For

\[
1\le b\le2q-2,\qquad0\le t\le b-1,
\]

assume

\[
\boxed{\qquad
b+(2q+2)t
\le10^{-9}\min\left\{\frac{S}{192q},\frac{2B_q^*}{q-1}\right\}.
\qquad}
\tag{1}
\]

The single stronger condition

\[
\boxed{\qquad
4q^2-8
\le10^{-9}\min\left\{\frac{S}{192q},\frac{2B_q^*}{q-1}\right\}
\qquad}
\tag{2}
\]

implies (1) throughout this range. It holds for all sufficiently large odd $q$: $S\ge3^{q-1}$ and $B_q^*\ge(2q)^4/24$, whereas the left side is quadratic. No finite threshold value is evaluated.

**Shadow theorem.** Suppose an $h$-uniform family $\mathcal F$ on an $(m+1)$-element set satisfies

\[
|\mathcal F|=\binom mh-t,
\qquad |\partial\mathcal F|\le S+b.
\tag{3}
\]

Under (1), it consists of all $h$-subsets of some $m$-element set with exactly $t$ members removed.

**Proof.** This uses the first assertion of [Keevash–Long, *Stability for vertex isoperimetry in the cube*, Theorem 1.2](https://people.maths.ox.ac.uk/keevash/papers/vip-journal.pdf), as in the earlier [growing chart](seed-growing-shadow-chart-20261025.md), with a smaller closeness parameter. Set

\[
C=\binom{m-1}r,
\qquad \delta=\min\left\{\frac1{64},\frac{2B_q^*}{C}\right\}.
\]

After adding $t$ members, the family has size $\binom mh$ and shadow at most $S+b+ht$. Since $S/C=m/D$, condition (1) permits the stability theorem and supplies a clique on an $m$-set $M$ with symmetric difference at most $\delta C$. If $a$ members of the original family lie outside $M$, then

\[
a\le\frac{\delta C}{2}\le B_q^*.
\tag{4}
\]

The inside clique is missing $a+t$ members. Write its unique outside ground-set vertex as $z$; the outside members are $\{z\}\cup B$ with $B$ in an $r$-uniform family $\mathcal B$ of size $a$. Let $e$ count the lost inside shadow members. Each lost member has all $D$ of its clique extensions deleted, so

\[
e\le\frac{h(a+t)}D,
\qquad
|\partial\mathcal F|-S\ge|\partial\mathcal B|-e.
\tag{5}
\]

Suppose first $1\le a\le19$. Three distinct lost inside shadow members would require at least $3D-3=3q-6$ deleted clique members, since two distinct extension families meet in at most one member. But

\[
a+t\le19+(2q-3)=2q+16<3q-6
\qquad(q\ge25).
\]

Thus $e\le2$. Pairwise lower shadows of distinct members of $\mathcal B$ overlap in at most one set, giving

\[
|\partial\mathcal F|-S
\ge a(2q+1)-\binom a2-2.
\tag{6}
\]

The right side is concave in $a$. Its values at $1$ and $19$ are $2q-1$ and $38q-154$, respectively. The latter is larger for $q\ge25$. Hence (6) is at least $2q-1>b$, a contradiction.

Suppose next $a\ge20$. Write $a=\binom yr$, with $r\le y\le2q+5$, using (4). The Lovász shadow bound gives

\[
|\partial\mathcal B|
\ge a\frac r{y-r+1}
\ge a\frac{2q+1}{5}.
\]

Consequently (5), $a\ge20$, and $t\le2q-3$ imply

\[
\begin{aligned}
|\partial\mathcal F|-S
&\ge a\left(\frac{2q+1}{5}-\frac{2q+2}{q-1}\right)
-\frac{(2q+2)t}{q-1}\\
&\ge4q-38-\frac{76}{q-1}
>2q-2\ge b.
\end{aligned}
\tag{7}
\]

The coefficient of $a$ is positive throughout the stated range, and the final strict inequality follows from $76/(q-1)<4$ and $q\ge25$. This is again a contradiction. Hence $a=0$, proving the theorem. $\square$

## Actual chart

Let $V$ have dimension $3q+1$. If

\[
U\subset\Lambda^{q-1}V,
\qquad
\dim U=\binom{3q}{q-2}-t,
\qquad
\dim VU\le S+b,
\tag{8}
\]

then the same complement-of-leading-monomials argument as in the growing chart supplies an actual splitting $V=\mathbb Cx\oplus H$ and

\[
U=\{xA+f(A):A\in A_0\},
\qquad
A_0\subset\Lambda^{q-2}H,
\qquad \operatorname{codim}A_0=t.
\tag{9}
\]

The omitted pivot coordinates may depend on the retained coordinates, so $A_0$ remains an arbitrary actual subspace.

## Full-curvature consequence

The [full-curvature duality theorem](seed-full-curvature-duality-20261025.md) proves the following statement for a graph as in (9). Write $\ell=q-2$. If

\[
\exists v\ne0:\quad
A_0\longrightarrow\Lambda^\ell(H/\langle v\rangle)
\text{ is surjective},
\tag{10}
\]

and its pure shadow has dimension

\[
e=\dim\bigl(VU\cap\Lambda^qH\bigr)\le2q-1,
\tag{11}
\]

then $f(A)=wA$ for one fixed $w\in H$. In this criterion there is no imposed bound on $t$. Surjectivity in (10) forces $HA_0=\Lambda^{q-1}H$, so (8) makes $e\le b\le2q-2$ automatically.

The proof dualizes the entire inclusion $U\subset VU$. The orthogonal complement $(VU)^\perp$ is another actual graph, now with source exterior degree $2q$ and domain codimension $e$. Its pure curvature lies in the Hodge dual of $A_0^\perp$. Condition (10) gives the generic divisibility identity for this dual graph, and the small-codimension division theorem applies because $e\le2q-1$. This retains the whole shadow, rather than the isolated divisibility condition that admitted the earlier endpoint counterexample.

In particular, (10) always holds if $t\le q-2$. Indeed, for $B=A_0^\perp\subset\Lambda^\ell H^*$, failure of (10) at $v$ means that $\iota_v\lambda=0$ for some nonzero $\lambda\in B$. Parameterizing these radicals bounds the failure locus in $\mathbb P(H)$ by codimension at least

\[
\ell-t+1\ge1.
\tag{12}
\]

Thus some $v$ is outside it.

## Consecutive seed rank

Return to a nonzero raw radical representative $a\in\mathcal R_\beta$ on the full primitive open, and write

\[
\dim\operatorname{Ann}(a)^q=S+b,
\qquad
\operatorname{rank}(a:E_{q-1}\to E_{2q})=S+t.
\tag{13}
\]

For $b\le2q-2$, the [exact Hilbert-shadow bound](seed-radical-minimal-annihilator-20261025.md) gives $0\le t\le b-1$. The actual chart (9) applies to $U=\operatorname{Ann}(a)^{q-1}$ under (1). Combining (10)–(12) with the final factor argument from the growing rigidity theorem gives

\[
\boxed{\qquad
1\le b\le2q-2,\quad0\le t\le q-2
\quad\Longrightarrow\quad a\text{ has a linear factor}.
\qquad}
\tag{14}
\]

The last step is valid throughout this rectangle: from $U=(x+w)A_0$, writing $a=(x+w)b_0+c$ forces multiplication by $c$ on $\Lambda^{q-2}H$ to have rank at most $t$, whereas a nonzero $c$ has rank at least $\binom{2q-1}{q-2}>t$.

For an arbitrary factorless representative with $b\le2q-2$, equation (10) must fail for every $v$, whether or not $t\le q-2$. The same final rank comparison remains valid for all $t\le b-1\le2q-3$, since $\binom{2q-1}{q-2}>2q-3$. Thus its actual missing-coordinate space satisfies the strong condition

\[
\boxed{\qquad
\forall v\in H\setminus\{0\}\quad
\exists\lambda\in A_0^\perp\setminus\{0\}:\ \iota_v\lambda=0.
\qquad}
\tag{15}
\]

This is local linear dependence of the contraction operators defined by $A_0^\perp$. It is an additional algebraic condition, not merely a numerical failure of the original codimension bound.

If the common radical $R_\beta$ is nonzero, its general raw representative is factorless by the affine factor-locus theorem. Consequently, whenever that general representative has $b\le2q-2$, it lies in the remaining sector

\[
q-1\le t\le b-1.
\tag{16}
\]

For the actual primitive space $W_a=\beta^{-1}(aE_{q-1})$, this also gives

\[
c:=\dim\operatorname{Ann}(a)^q-\dim W_a
=b-t-1\le b-q.
\tag{17}
\]

This consequence concerns a general representative. It must not be applied to every special raw representative, since incoming boundaries already have linear factors.

Uniformly, the case $b\le q-1$ is now closed, because then $t\le b-1\le q-2$. This uniform conclusion uses the earlier growing chart's threshold, which already covers $b\le q$; the stronger threshold (2) is needed only for the enlarged rectangle (14). The boundary application improves the sufficient critical-line condition by one further dimension, to $\dim H^q_{\beta\bmod z}\le q-2$. No existence of such a line is proved.

In particular, under that earlier threshold, the full pointwise consequence is

\[
R_\beta\ne0
\quad\Longrightarrow\quad
\dim\operatorname{Ann}(a)^q\ge S+q
\quad(0\ne a\in\mathcal R_\beta),
\qquad
\dim H^q_{\beta\bmod z}\ge q-1
\quad(z\ne0).
\tag{18}
\]

## Remaining issue

The full-curvature argument removes the isolated division exception and enlarges the allowed excess by an interval of order $q$ when the adjacent rank stays below $S+q-1$. The surviving diagonal sector (16), and especially the contraction condition (15), require further structure. A symbolic nonlinear Koszul kernel can already occur in a contraction space of dimension $2\ell$, so an unrestricted linear-generation assertion beyond that point would be false.

No critical quotient witness, joint pair of middle multipliers, or new RC case follows from these results alone. The argument supplies an actual exterior factor criterion that can be used at later concentration walls whenever analogous rank and shadow hypotheses are available; it does not establish an all-$N$ recurrence by itself.
