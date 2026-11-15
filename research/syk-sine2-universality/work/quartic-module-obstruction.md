# Prime module structure of the quartic graph

Date: 2026-11-15. Status: exact combinatorial proof, pending independent review. The result limits graph-substitution induction; it does not refute finite central density or the Sine₂ proposition.

## Result

Let \(G_N\) have the four-element subsets of \([N]\) as vertices, with

\[
A\sim B\quad\Longleftrightarrow\quad |A\cap B|\text{ is odd}.
\]

For every \(N\ge10\), this graph is prime: its only modules are the empty set, singleton sets, and the whole vertex set.

Fix a four-set \(P\). On the vertices \(A\ne P\), define the pivot graph

\[
A\sim_P B
\quad\Longleftrightarrow\quad
|A\cap B|+|A\cap P|+|B\cap P|
\equiv1\pmod2.
\tag{1}
\]

This graph is also prime for every \(N\ge10\).

The second graph is exactly the anticommutation graph of the nonidentity orthogonal coefficients after pivoting at the quartic \(Q_P\). Thus both the original Gaussian Pauli family and the nonidentity part of its scalar-shift pencil have no nontrivial module reduction.

## Module and binary notation

A subset \(\mathcal M\) of graph vertices is a module if every vertex outside \(\mathcal M\) is adjacent either to all of \(\mathcal M\) or to none of it.

Identify subsets with incidence vectors in \(\mathbb F_2^N\), and write the mod-two dot product as \(a\cdot b\). A four-set has even weight, so \(a\cdot a=0\). The adjacency bits, including zero diagonal, are

\[
e(A,B)=a\cdot b,\qquad
e_P(A,B)=(a+p)\cdot(b+p).
\tag{2}
\]

For \(D\subset[N]\), write

\[
E_D=\{z:\operatorname{supp}z\subset D,\ |z|\equiv0\pmod2\}.
\]

## Parity-slice span lemma

Suppose \(N\ge10\), \(2\le |D|\le8\), and \(|D^c|\ge2\). For \(b\in\mathbb F_2\), let

\[
\mathcal S_b(D)
=\{C\subset[N]:|C|=4,\ |C\cap D|\equiv b\pmod2\}.
\]

Then the linear span of pairwise differences of incidence vectors from \(\mathcal S_b(D)\) is exactly

\[
E_D\oplus E_{D^c}.
\tag{3}
\]

Every such difference clearly belongs to the right side. To prove the reverse inclusion, it suffices to obtain every pair vector \(e_i+e_j\) within each of the two parts.

If both parts have size at least three, use two four-sets of the form \(T\cup\{i\}\) and \(T\cup\{j\}\). For a pair \(i,j\) inside one part, choose the common three-set \(T\) to have the parity required by \(b\): when the parity in that part must be odd, three elements of the opposite part suffice; when it must be even, use one other element of the same part and two of the opposite part. The necessary elements exist.

If one part has size two, the other has size at least eight. Pairs within the large part are obtained by swaps, using either zero or one element of the small part to obtain the required parity. For odd parity, swapping the two elements of the small part also works directly. For even parity, compare a four-set consisting of both small-part elements and two large-part elements with a four-set consisting of those same two large-part elements and two additional large-part elements. Their difference is the small-part pair plus a large-part pair. The latter is already in the difference span. This obtains the small-part pair and proves (3).

The orthogonal complement of the space in (3) is therefore

\[
(E_D\oplus E_{D^c})^\perp
=\operatorname{span}_{\mathbb F_2}\{\mathbf1_D,\mathbf1_{D^c}\}.
\tag{4}
\]

In concrete terms, a binary vector orthogonal to all the differences must be constant on each of \(D\) and \(D^c\).

## No isolated or universal vertex

For \(d=|D|\), the two parity-slice sizes are

\[
\begin{aligned}
n_0(N,d)
&=\binom{N-d}{4}
+\binom d2\binom{N-d}{2}
+\binom d4,\\
n_1(N,d)
&=d\binom{N-d}{3}
+\binom d3(N-d).
\end{aligned}
\tag{5}
\]

At \(N=10\), their values for the relevant even \(d\) are

| \(d\) | \(n_0(10,d)\) | \(n_1(10,d)\) |
| ---: | ---: | ---: |
| 2 | 98 | 112 |
| 4 | 106 | 104 |
| 6 | 106 | 104 |
| 8 | 98 | 112 |

For each fixed \(d\), both expressions are nondecreasing with \(N\). Thus both parity classes contain at least \(98\) four-sets whenever \(N\ge10\) and \(d\in\{2,4,6,8\}\).

In \(G_N\), adjacency to a fixed four-set uses the two parity classes with \(d=4\). Removing the vertex itself leaves both a neighbor and a nonneighbor.

For the pivot graph, fix \(X\ne P\) and put \(D=X\triangle P\). Then

\[
e_P(X,C)=\mathbf1_D\cdot(c+p).
\]

The two excluded four-sets \(P\) and \(X\) belong to the same parity class on \(D\). Removing them still leaves both a neighbor and a nonneighbor of \(X\), by (5). Hence neither graph has an isolated or universal vertex.

## Prime pivot graph

Suppose \(\mathcal M\) is a module in the pivot graph and contains two distinct vertices \(A,B\). Put

\[
D=A\triangle B,\qquad d=a+b,\qquad b_0=d\cdot p.
\]

For any vertex \(C\) outside \(\mathcal M\), its two adjacency bits to \(A,B\) must agree. By (2),

\[
0=e_P(C,A)+e_P(C,B)=d\cdot(c+p).
\]

It follows that

\[
\mathcal S_{1+b_0}(D)\subset\mathcal M.
\tag{6}
\]

The omitted pivot \(P\) never belongs to this parity slice, so (6) is a statement about actual vertices of the pivot graph.

Let \(X\) be any vertex outside \(\mathcal M\). Its adjacency to all members of the slice in (6) is constant. Thus \(x+p\) is orthogonal to every pairwise difference in that slice. By (3)–(4),

\[
x+p\in\{0,\mathbf1_D,\mathbf1_{D^c},\mathbf1\}.
\]

Equivalently, every outside vertex must be among

\[
P,\quad P\triangle D,\quad P\triangle D^c,\quad P^c.
\tag{7}
\]

The first is omitted from the graph. The last is not a four-set because \(N>8\). The two middle sets are complements of each other, so at most one of them can have size four when \(N>8\). Therefore \(\mathcal M\) has at most one vertex outside it.

If there were exactly one outside vertex, the module property would make that vertex universal or isolated. The preceding section excludes both possibilities. Thus \(\mathcal M\) is the whole graph, proving primeness.

## Prime original graph

The same argument applies without the pivot translation. If a module \(\mathcal M\) of \(G_N\) contains \(A\ne B\), it contains the odd parity slice \(\mathcal S_1(A\triangle B)\). Any outside vertex must consequently have incidence vector in

\[
\{0,\mathbf1_D,\mathbf1_{D^c},\mathbf1\}.
\]

The zero vector and all-ones vector are not four-sets. At most one of \(D,D^c\) can be a four-set for \(N>8\). Again a proper nontrivial module would leave a single isolated or universal outside vertex, which is impossible.

This proves the first assertion.

## Orthogonal coefficient graph

Let \(Q_A\) be the Hermitian quartic involutions. After choosing \(Q_P\) as the scalar-shift direction, the products \(C_A=Q_AQ_P\), \(A\ne P\), obey

\[
C_AC_B
=(-1)^{|A\cap B|+|A\cap P|+|B\cap P|}
C_BC_A.
\tag{8}
\]

Their square and transpose signatures are determined by \(|A\cap P|\), but forgetting those signatures already gives the prime graph (1). Adding signature-compatibility requirements cannot create a nontrivial module.

If the identity coefficient is retained as a graph vertex, it is isolated and separates from the nonidentity component. That elementary split does not decompose the prime component of size \(\binom N4-1\).

## Consequence for substitution induction

A genuine graph substitution replaces each vertex of a quotient graph by a module, with all cross-pairs between two modules having the same commutation sign. Since \(G_N\) is prime, any such partition either uses only singleton modules or has the whole graph as one part. Neither reduces the full quartic problem.

The same statement holds for the nonidentity pivot graph. In modular-decomposition language, their prime quotients have orders

\[
\binom N4
\quad\text{and}\quad
\binom N4-1,
\]

respectively. A substitution closure generated by a fixed finite collection of bounded-size prime graphs, even one including \(P_4\), therefore cannot contain these graphs for arbitrarily large \(N\).

This result only addresses induction through homogeneous cross-commutation modules. It does not exclude an analytic argument using overlapping coefficient groups, a non-module decomposition, or a theorem that treats the entire growing prime quotient.
