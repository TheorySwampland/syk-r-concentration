# Uniform division of low coefficient degree cycles

Date: 2026-10-25. Author: Lacia research team.

Status: a uniform combinatorial theorem for the actual universal exterior differential, awaiting independent review. It proves exactness in a specified range of coefficient degrees, not exactness after arbitrary coefficient localization. The argument uses no finite exterior instance, enumeration, or numerical rank certificate.

## Statement

Let $q\ge3$ be odd, let $V$ have dimension $N$, and choose a basis indexed by $[N]$. For a subset $I$, let $e_I$ denote its ordered exterior monomial. Put

$$
S=\mathbb C[t_I: I\subset[N],\ |I|=q],\qquad
\eta=\sum_{|I|=q}t_Ie_I\in S_1\otimes\Lambda^qV.
\tag{1}
$$

The variables commute, and $\eta^2=0$ because $q$ is odd. Write $S_m$ for homogeneous coefficient degree $m$.

**Theorem.** Let $0\le r<q$ and $m\ge1$. If

$$
\boxed{\qquad
N\ge\max(2q+r+m,\ q+r+2m-2),
\qquad}
\tag{2}
$$

then every homogeneous universal cycle

$$
d\in S_m\otimes\Lambda^{q+r}V,
\qquad \eta d=0,
$$

has a unique primitive

$$
\boxed{\qquad
d=\eta v,\qquad v\in S_{m-1}\otimes\Lambda^rV.
\qquad}
\tag{3}
$$

Equivalently, the actual universal complex is exact at the middle term of

$$
0\longrightarrow S_{m-1}\otimes\Lambda^rV
\xrightarrow{\ \eta\ }
S_m\otimes\Lambda^{q+r}V
\xrightarrow{\ \eta\ }
S_{m+1}\otimes\Lambda^{2q+r}V.
\tag{4}
$$

The proof constructs $v$ linearly from the coefficients of $d$. Thus the same statement holds with arbitrary additional polynomial coefficient variables, or coefficientwise over any auxiliary complex algebra.

For a fixed $N,q,r$, the sufficient range is

$$
1\le m\le
\min\left(N-2q-r,
\left\lfloor\frac{N-q-r+2}{2}\right\rfloor\right).
\tag{5}
$$

## Support lemma

A coefficient monomial is indexed by a multiset $A$ of $q$-subsets; write $|A|$ for its number of members, with repetition, and $t^A$ for the corresponding ordinary monomial. For any exterior degree $p$, write

$$
d=\sum_{|A|=m,\ |L|=p}d_{A,L}\,t^Ae_L.
$$

**Support lemma.** If $N\ge p+q+m$ and $\eta d=0$, then $d_{A,L}=0$ unless at least one member $I\in A$ is contained in $L$.

Indeed, suppose no member is contained in $L$. Choose one $i_I\in I\setminus L$ for each member of $A$. There are at most $m$ chosen indices. Choose a $q$-set $J$ disjoint from $L$ and from all those indices; the stated inequality supplies enough indices. In the coefficient of $t^{A+J}e_{L\cup J}$ in $\eta d$, the term with multiplier $e_J$ is the only possible nonzero contribution. Every old multiplier $e_I$ contains its chosen index outside $L\cup J$. Hence $d_{A,L}=0$.

Repeated members do not cause a problem: coefficient extraction in ordinary polynomial monomials adds one term for each distinct possible multiplier variable, and the newly chosen $J$ is not a member of $A$.

In particular, if $p<q$, the same hypotheses force every universal cycle of coefficient degree $m$ to vanish, since no $q$-set fits inside its output support. We will use this observation for uniqueness of the primitive.

## Compatible coefficient graph

Fix a multiset $B$ of $m-1$ coefficient $q$-sets and an $r$-set $R$. A $q$-set $I$ is called admissible for $(B,R)$ if

$$
I\cap R=\varnothing,
\qquad J\nsubseteq I\cup R\quad\text{for every }J\in B.
\tag{6}
$$

In particular $I$ is not a member of $B$. Such sets exist: each $J\setminus R$ is nonempty because $r<q$; choosing one excluded index from each of these sets leaves at least $q$ available indices under (2).

For every admissible $I$, define a candidate scalar $v^{I}_{B,R}$ by

$$
d_{B+I,I\cup R}e_{I\cup R}
=v^{I}_{B,R}\,e_Ie_R.
\tag{7}
$$

Consider the graph whose vertices are the admissible $q$-sets. Join $I$ and $I'$ if

$$
I\cap I'=\varnothing,
\qquad J\nsubseteq I\cup I'\cup R
\quad\text{for every }J\in B.
\tag{8}
$$

On an edge, the coefficient of $t^{B+I+I'}e_{I\cup I'\cup R}$ in $\eta d=0$ has only the multipliers $I$ and $I'$. Equation (7) and oddness of $q$ give

$$
e_Ie_{I'}e_R\,v^{I'}_{B,R}
+e_{I'}e_Ie_R\,v^I_{B,R}=0,
\qquad
v^I_{B,R}=v^{I'}_{B,R}.
\tag{9}
$$

We next prove this graph is connected.

For each $J\in B$, put $F_J=J\setminus R$. The ground set $[N]\setminus R$ has size $N-r$, and admissibility means that $I$ contains none of the nonempty sets $F_J$.

First consider adjacency by a single replacement of an index, without requiring disjointness. For each admissible $I$, choose a set $A_I$ containing one index of $F_J\setminus I$ for each $J\in B$. Then $|A_I|\le m-1$, $A_I\cap I=\varnothing$, and every $q$-set avoiding $A_I$ is admissible. The graph of all $q$-sets in a fixed ground set under single replacements is connected. Given two admissible vertices $I,I'$, their two such graphs meet: there is a $q$-set avoiding $A_I\cup A_{I'}$, because

$$
N-r-2(m-1)\ge q
$$

by the second inequality in (2). Thus the graph of admissible vertices under single replacements is connected.

Now let $I,I'$ be two admissible vertices differing by one replacement, say $u$ is replaced by $u'$. We construct a common neighbor $J_0$ in the original graph (8). It must avoid $R$ and $I\cup I'$, which together have $r+q+1$ indices. For every $F_J$ not contained in $I\cup I'$, additionally exclude one index in $F_J\setminus(I\cup I')$. This excludes at most $m-1$ further indices. The first inequality in (2) gives

$$
N-(r+q+1)-(m-1)\ge q,
$$

so a $q$-set $J_0$ remains available. For a set $F_J$ contained in $I\cup I'$, admissibility of both vertices forces $F_J$ to contain both $u$ and $u'$. Since $J_0$ avoids both, $F_J$ fits in neither $I\cup J_0$ nor $I'\cup J_0$. The other sets $F_J$ are excluded by construction. Therefore $I$ and $I'$ are each joined to $J_0$ under (8).

Every single-replacement path can consequently be replaced by a path in (8). This proves connectivity. Equations (7)--(9) therefore define one scalar $v_{B,R}$ independent of the admissible set used to compute it.

## Division

Define

$$
v=\sum_{|B|=m-1,\ |R|=r}v_{B,R}\,t^Be_R,
\qquad d'=d-\eta v.
$$

Since $\eta^2=0$, the residual $d'$ is still a cycle. Whenever $I$ is admissible for $(B,R)$, the coefficient of $t^{B+I}e_{I\cup R}$ in $\eta v$ has only one possible multiplier, namely $I$. Thus (7) makes the corresponding coefficient of $d'$ zero.

Take an arbitrary residual coefficient $d'_{A,L}$ with $|A|=m$ and $|L|=q+r$. For each member $I\in A$ not contained in $L$, choose an index in $I\setminus L$. Choose a $q$-set $J_0$ disjoint from $L$ and from all these chosen indices. This is possible because $N\ge2q+r+m$.

In the coefficient of $t^{A+J_0}e_{L\cup J_0}$ in $\eta d'$, the possible multipliers are $J_0$ and the members $I\in A$ contained in $L$. The first contributes a nonzero sign times $d'_{A,L}$. For any old multiplier $I\subset L$, put

$$
B=A-I,\qquad R=L\setminus I.
$$

The set $J_0$ is admissible for $(B,R)$. Indeed, an old member of $B$ contained in $L$ cannot fit inside $J_0\cup R$, because it has $q>r$ indices and $J_0$ is disjoint from $L$. A member not contained in $L$ has a chosen index outside $J_0\cup R$. The other residual coefficient in this term, indexed by $(B+J_0,J_0\cup R)$, is therefore already zero by construction of $v$.

All other terms vanish. Hence $d'_{A,L}=0$. This holds for every coefficient, proving $d=\eta v$.

If two primitives existed, their difference would be a universal cycle of exterior degree $r<q$ and coefficient degree $m-1$. The support lemma makes that difference zero because

$$
N\ge q+r+m-1,
$$

which follows from (2). This proves uniqueness and completes the theorem.

## Secondary consequence

For the secondary problem, take $N=3q-3$ and $r=1$. Then (2) holds for every

$$
1\le m\le q-4.
\tag{10}
$$

Consequently every polynomial universal cycle $d\in S_m\otimes E^{q+1}$ in this coefficient-degree range is $\eta v$, even when its coefficients contain arbitrary polynomial dependence on the independent even form $H$.

Suppose a polynomial pair solves the actual secondary equations

$$
\eta d=0,\qquad Hd=\eta c.
$$

If its $\eta$-degree in $d$ is at most $q-4$, the theorem gives $d=\eta v$. Then $\eta(c-Hv)=0$. Generic multiplication by $\eta$ is injective on $E^{q-4}$, so this is a polynomial identity $c=Hv$. The constant coefficient-degree case also gives $d=0$ and hence $c=0$. Thus all these syzygies are the forced polynomial sections $(Hv,\eta v)$.

The [universal secondary kernel note](secondary-universal-polynomial-kernel.md) proves separately that every syzygy independent of $H$ in its $d$-part is forced, and that the forced module is saturated. Combining the statements, any nonforced bihomogeneous polynomial syzygy must have

$$
\boxed{\qquad
\deg_Hd\ge1,\qquad \deg_\eta d\ge q-3,
\qquad \deg_{H,\eta}d\ge q-2.
\qquad}
\tag{11}
$$

No bound here controls all higher coefficient degrees. Clearing denominators in a rational extra kernel vector may produce a polynomial of arbitrarily higher degree than (10). Therefore this theorem rules out every low-degree polynomial obstruction in a growing uniform range, but it does not establish generic secondary minimality or RC.
