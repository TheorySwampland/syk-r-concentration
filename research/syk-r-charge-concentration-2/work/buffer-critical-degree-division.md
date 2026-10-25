# Division at the critical buffer degree

Date: 2026-10-25. Author: Lacia.

Status: a uniform strengthening of universal cycle division, awaiting independent review. The proof supplies the first coefficient degree left open by the preceding buffer estimate in the secondary problem. No finite exterior instance, enumeration, or numerical rank computation is used. Higher coefficient degrees and generic secondary minimality remain open.

## Statement

Use the notation of [universal cycle division](buffer-universal-cycle-division.md): $q\ge3$ is odd, $S=\mathbb C[t_I:|I|=q]$, and $\eta=\sum_I t_Ie_I$ is the actual universal $q$-form on $V$, with $\dim V=N$.

**Theorem.** Suppose $0\le r<q$, $1\le m\le q+1$, and

$$
\boxed{
(m-1)(q-r-1)>2q,
\qquad N\ge2q+r+m-1.
}
\tag{1}
$$

Then every $d\in S_m\otimes\Lambda^{q+r}V$ satisfying $\eta d=0$ has a unique primitive

$$
\boxed{d=\eta v,
\qquad v\in S_{m-1}\otimes\Lambda^rV.}
\tag{2}
$$

The assertion is coefficientwise and remains valid with arbitrary additional independent polynomial coefficient variables.

If $N\ge2q+r+m$, the preceding theorem already applies: its second inequality follows from $m\le q+1$. It therefore suffices to prove the critical equality

$$
N=2q+r+m-1.
\tag{3}
$$

The deficit relative to the former argument is exactly one available basis index. The two arguments below recover that index by intersections forced among large coefficient supports.

## Critical admissibility graph

Fix a coefficient multiset $B$ of $m-1$ $q$-sets and an $r$-set $R$. As before, call a $q$-set $I$ admissible if

$$
I\cap R=\varnothing,
\qquad J\nsubseteq I\cup R\quad(J\in B).
\tag{4}
$$

Join two admissible vertices if they are disjoint and no $J\in B$ is contained in their union with $R$. On such an edge, the actual coefficient of $\eta d$ identifies the two candidate primitive coefficients; the sign calculation is exactly (7)--(9) of the preceding note.

We prove that this graph remains connected under (1)--(3). Put $t=m-1$ and work on the ground set $G=[N]\setminus R$, of size

$$
n=2q+t.
$$

For each member $J\in B$, put $F_J=J\setminus R$. These are nonempty sets of size at least $q-r$. The first inequality in (1) gives

$$
\sum_{J\in B}|F_J|\ge t(q-r)>2q+t=n.
\tag{5}
$$

Thus at least two of the sets $F_J$ intersect. Repeated members are allowed in this conclusion.

Call a set $A\subset G$ a blocking set if it meets every $F_J$. Whenever $|A|\le t-1$, all $q$-sets in $G\setminus A$ form a connected subgraph of the admissibility graph. Indeed $|G\setminus A|\ge2q+1$. The graph of disjoint $q$-sets on a ground set of that size is connected: consecutive vertices in a single-index-replacement path have a common disjoint $q$-set, since their union has $q+1$ indices. A union of two sets avoiding $A$ cannot contain any $F_J$.

Any two such connected subgraphs meet. Their two blocking sets together have at most $2(t-1)$ indices, and

$$
n-2(t-1)=2q-t+2\ge q,
\tag{6}
$$

because $t=m-1\le q$. Thus a $q$-set avoiding both blocking sets exists.

It remains to attach every admissible vertex $I$ to one of these subgraphs. Each $F_J\setminus I$ is nonempty. If two of these outside parts intersect, choose their common point and one outside point from every other $F_J$. This gives a blocking set of size at most $t-1$ disjoint from $I$, so $I$ already belongs to such a subgraph.

Otherwise all the outside parts are pairwise disjoint. By (5), there are two sets $F_1,F_2$ meeting at a point $z\in I$. Choose one point outside $I$ from every other $F_J$, and let $A$ consist of those $t-2$ points together with $z$. This is a blocking set of size at most $t-1$. Now also choose one outside point from each of $F_1,F_2$. There are at most $t$ chosen outside points in total. Choose a $q$-set $I'$ disjoint from $I$ and all of them; $n-q-t=q$ ensures its existence. The union $I\cup I'$ misses the chosen point of every $F_J$, so $I'$ is a graph neighbor of $I$. It also avoids $A$ and therefore belongs to the connected subgraph associated with $A$.

Every vertex is attached, and (6) connects all the resulting subgraphs. This proves connectivity.

## Primitive normalization

The connected graph lets us define $v_{B,R}$ from any admissible coefficient

$$
d_{B+I,I\cup R}e_{I\cup R}=v_{B,R}e_Ie_R.
$$

Set $v=\sum_{B,R}v_{B,R}t^Be_R$ and replace $d$ by $d'=d-\eta v$. As in the preceding theorem, every admissible coefficient of $d'$ vanishes and $\eta d'=0$.

In fact every residual coefficient $d'_{A,L}$ for which some member of $A$ is contained in $L$ vanishes. Here $|A|=m$ and $|L|=q+r$. Choose one index in $J\setminus L$ for each old member $J\nsubseteq L$. There are at most $m-1$ such members. The complement of $L$ has size $q+m-1$, so a $q$-set $K$ disjoint from $L$ and these chosen indices exists.

In the coefficient of $t^{A+K}e_{L\cup K}$ in $\eta d'$, the old multipliers that can survive are exactly the members $I\subset L$. Their other coefficients have output $K\cup(L\setminus I)$ and coefficient multiset $A-I+K$. These are admissible coefficients: an old member contained in $L$ has $q>r$ indices and cannot fit into $K\cup(L\setminus I)$; an old member not contained in $L$ has its excluded index. They are therefore already zero. The sole remaining term is a nonzero sign times $d'_{A,L}$, so it vanishes as well.

Thus only residual coefficients with

$$
I\nsubseteq L\quad\text{for every }I\in A
\tag{7}
$$

could remain.

## Elimination of disjoint outside parts

Fix a coefficient satisfying (7), and write

$$
P_I=I\setminus L\ne\varnothing.
$$

If two outside parts intersect, they can share one excluded index in the support-lemma argument. At most $m-1$ indices then block all old multipliers. Since $|[N]\setminus L|=q+m-1$, a disjoint $q$-set multiplier remains, and the support argument forces $d'_{A,L}=0$.

It remains to handle pairwise disjoint outside parts. Their total size is at most $q+m-1$, so the number of incidences of the old coefficient sets with the output support obeys

$$
\sum_{I\in A}|I\cap L|
=mq-\sum_{I\in A}|P_I|
\ge(m-1)(q-1).
\tag{8}
$$

The first inequality in (1) implies $t=m-1\ge3$ and

$$
(m-1)(q-1)
>2q+(m-1)r
\ge2(q+r)=2|L|.
\tag{9}
$$

Hence some index $z\in L$ belongs to three distinct members $I_1,I_2,I_3$ of $A$. Distinctness follows also from the disjoint, nonempty outside parts.

Choose one point in $P_I$ for every member $I\ne I_1$, and let $K$ be the complement of these $m-1$ points inside $[N]\setminus L$. It is a $q$-set. Pairwise disjointness gives

$$
P_{I_1}\subset K,
\qquad P_I\nsubseteq K\quad(I\ne I_1).
$$

Thus the coefficient of $t^{A+K}e_{L\cup K}$ in $\eta d'$ has exactly two potentially nonzero terms: the new multiplier $K$ and the old multiplier $I_1$. The latter refers to

$$
A'=A-I_1+K,
\qquad L'=(L\cup K)\setminus I_1,
\qquad |L'|=q+r.
\tag{10}
$$

No member of $A'$ is contained in $L'$. The new member $K$ has the nonempty outside part $P_{I_1}$; every remaining old member retains its chosen outside point, which was excluded from $K$ and from $L$. Moreover $z$ is outside $L'$ and belongs to both $I_2$ and $I_3$. Their outside parts relative to $L'$ therefore intersect. The preceding shared-index support argument gives $d'_{A',L'}=0$.

The two-term cycle equation now forces $d'_{A,L}=0$. All residual coefficients vanish. Uniqueness follows from the low-exterior-degree support lemma, exactly as before. This completes the proof of (2).

## Secondary consequence

The subsequent [actual spectral theorem](critical-matching-spectral-bound.md) strengthens the coefficient range in this application to $m<D_q$, including all $m\le q+1$ for odd $q\ge9$. The following bounds remain valid and record the critical-buffer argument itself; the updated secondary bound is in the [spectral continuation](continuation-20261025-spectral.md#secondary-coefficient-consequence).

Take $N=3q-3$, $r=1$, and $m=q-3$. For every odd $q\ge7$, the only new numerical condition is

$$
(q-4)(q-2)>2q,
\qquad
(q-4)(q-2)-2q=(q-7)(q-1)+1>0.
$$

Combining the old and new division ranges gives

$$
\boxed{
\eta d=0,\quad d\in S_m\otimes E^{q+1},\quad
1\le m\le q-3
\quad\Longrightarrow\quad d=\eta v.
}
\tag{11}
$$

As before, arbitrary polynomial dependence on the independent even form $H$ is allowed. In an actual secondary syzygy $\eta d=0$, $Hd=\eta c$, generic lower-degree injection then gives $c=Hv$.

The [linear-prolongation exclusion](secondary-linear-prolongation-exclusion.md) separately proves that every $H$-linear output is forced. Together with the previously established saturation and $H$-independent result, every nonzero extra universal polynomial class must therefore satisfy

$$
\boxed{
\deg_Hd\ge2,\qquad
\deg_\eta d\ge q-2,
\qquad
\deg_{H,\eta}d\ge q.
}
\tag{12}
$$

The first bidegree not excluded by these results is $\deg(d)=(2,q-2)$ and $\deg(c)=(3,q-3)$. No existence assertion at that bidegree is made. The argument above handles one critical loss of a free index; it does not justify an unrestricted continuation to higher coefficient degrees. Generic secondary minimality and the full RC proposition remain open.
