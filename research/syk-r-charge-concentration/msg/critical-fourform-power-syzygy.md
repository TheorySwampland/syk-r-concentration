# Critical four-form power and higher-power candidate

Date: 2026-10-07. Scope: characteristic zero, over \(\mathbb C\), with \(k\ge2\), \(N=6k-1\), and \(q=2k-1\). This bounded investigation proves no additional annihilator for every four-form power and no generic rank theorem. It proves that every direct positive-degree higher-power candidate described below is generically **not** a cycle. The proof is an explicit uniform coefficient construction; it uses no numerical rank scan, parameter search, or archived certificate.

## Setup

Fix a volume form \(\nu\in\Lambda^N V^*\). For a covariant form \(F\), write \(*F\) for its volume-dual multivector, defined by

\[
\nu((*F)\wedge u)=F(u).
\]

Given an arbitrary \(\Theta\in\Lambda^4V^*\), put

\[
C=*\Theta^k\in\Lambda^{2k-1}V.
\]

The critical pairing on \(\Lambda^{2k}V\) is symmetric:

\[
B_\Theta(x,y)=\Theta^k(x\wedge y)
=\nu(C\wedge x\wedge y).
\]

Its radical is exactly \(\ker(C\wedge-:\Lambda^{2k}V\to\Lambda^{4k-1}V)\). The incoming image must be retained:

\[
C\wedge V\subseteq\operatorname{rad}B_\Theta,
\qquad
H_C^{2k}=\operatorname{rad}B_\Theta/(C\wedge V).
\tag{1}
\]

No assertion that \(\dim(C\wedge V)=N\) is needed here. Moreover,

\[
\frac{N-q}{2}=2k,
\]

so this critical degree is the lower closed-window endpoint and belongs to the zero-index residue \(a=1\). Additional cohomology in (1) alone would violate neither fixed-pair RC nor GCW.

## First contraction gives precisely the incoming image

For every \(v\in V\), the volume-dual definition gives

\[
*\bigl(\iota_v\Theta^k\bigr)=C\wedge v,
\qquad
\iota_v\Theta^k=k(\iota_v\Theta)\wedge\Theta^{k-1}.
\tag{2}
\]

Indeed both sides of the first equality pair with \(u\in\Lambda^{4k-1}V\) as \(\Theta^k(v\wedge u)\). Thus this natural derivative construction yields exactly the already present image in (1); it supplies no additional cohomology class.

Parameter derivatives require separate care. If \(\dot C=k*(\Theta^{k-1}\wedge\dot\Theta)\), differentiating \(C\wedge C=0\) gives

\[
\dot C\wedge C+C\wedge\dot C=0.
\]

Because \(C\) and \(\dot C\) both have odd degree, this is identically zero by graded commutativity and does **not** imply \(C\wedge\dot C=0\). A polynomial relation among power coordinates becomes an additional annihilator only after the actual exterior product is shown to vanish and the incoming image is factored out.

## Higher-power candidate is not an identity

For an integer \(s\ge1\) satisfying \(k\ge2s+1\), define

\[
D_s=*\Theta^{k+s}\in\Lambda^{2k-4s-1}V.
\tag{3}
\]

These are exactly the higher powers whose volume duals have positive degree. Their degrees lie below \(q\) and below the window, so there is no incoming image in their degrees. A tempting putative obstruction would be \(C\wedge D_s=0\).

**Proposition.** For every \(s\ge1\) and \(k\ge2s+1\), the polynomial map

\[
\Theta\longmapsto (*\Theta^k)\wedge(*\Theta^{k+s})
\tag{4}
\]

is not identically zero on \(\Lambda^4\mathbb C^{6k-1}\). Consequently, for each fixed \(k\), there is a nonempty Zariski-open subset of the full four-form coefficient space on which every positive-degree \(D_s\) in (3) is not a cycle.

### Graph construction

We first construct a connected simple bipartite graph with vertex parts \(A,B\) such that

\[
|A|=k,\qquad |B|=k+s,\qquad
|E|=2k+4s+1,\qquad \deg(v)\le4.
\tag{5}
\]

At the initial value \(k=2s+1\), label

\[
A=\{a_0,\ldots,a_{2s}\},\qquad
B=\{b_j:j\in\mathbb Z/(3s+1)\mathbb Z\}.
\]

Join \(a_i\) to the four distinct vertices

\[
b_i,\quad b_{i+s},\quad b_{i+s+1},\quad b_{i+2s+1},
\]

and remove the edge \(a_0b_0\). Every degree is at most four, and the number of edges is \(4(2s+1)-1=8s+3\), as required by (5).

For connectivity, the two edges from each \(a_i\) to \(b_{i+s}\) and \(b_{i+s+1}\) connect the chain of right vertices

\[
b_s,b_{s+1},\ldots,b_{3s},b_0.
\]

Every left vertex lies on that connected chain. The remaining right vertices \(b_j\), \(1\le j<s\), attach through the edges \(a_jb_j\). None of these edges is the removed edge, so the graph remains connected.

Replacing any edge by a path of length three adds one vertex to each part and adds two edges, preserving simplicity, connectivity, and the degree bound. Repeating this operation constructs (5) for every \(k\ge2s+1\).

### Exterior coefficient

Associate one covector coordinate to each graph edge. At a graph vertex \(v\), add \(4-\deg(v)\) further coordinates used only at that vertex. Thus every graph vertex specifies a decomposable four-form \(Q_v\), the wedge of its incident edge coordinates and its private coordinates, in a fixed order.

The number of coordinates is exactly

\[
|E|+\sum_v(4-\deg(v))
=4(|A|+|B|)-|E|=6k-1=N.
\tag{6}
\]

Two forms \(Q_v,Q_w\) share a coordinate exactly when \(v,w\) are adjacent. Put

\[
\Theta(\mathbf t)=\sum_{v\in A\sqcup B}t_vQ_v,
\]

where the \(t_v\) are independent commuting variables. Consider the coefficient of the squarefree monomial

\[
M=\prod_{v\in A\sqcup B}t_v
\]

in (4). A contribution requires partitioning all graph vertices into a set of size \(k\) used in \(\Theta^k\) and a set of size \(k+s\) used in \(\Theta^{k+s}\). Each set must be independent, since an internal edge would repeat a covector coordinate and kill the corresponding wedge product.

A partition into two independent sets is a proper two-coloring. Connectivity gives exactly two such colorings, exchanged by swapping the colors. Since \(k\ne k+s\), the required part sizes select exactly one: \(A\) contributes to \(\Theta^k\) and \(B\) contributes to \(\Theta^{k+s}\).

The support of \(Q_A=\bigwedge_{v\in A}Q_v\) consists of all edge coordinates and all private coordinates on the \(A\) side. Hence \(*Q_A\) is, up to sign, the wedge of all private coordinates on the \(B\) side, interpreted as dual basis vectors. Similarly, \(*Q_B\) consists of all private coordinates on the \(A\) side. These supports are disjoint, so

\[
(*Q_A)\wedge(*Q_B)\ne0.
\]

Four-forms commute with one another. Therefore the coefficient of \(M\) in (4) is exactly

\[
k!(k+s)!\,(*Q_A)\wedge(*Q_B)\ne0.
\tag{7}
\]

This proves the proposition. For a fixed \(k\), each admissible \(s\) gives a nonempty open nonvanishing locus. Their finite intersection is nonempty because the full four-form coefficient space is irreducible.

The first case \((k,s)=(3,1)\) uses \(K_{3,4}\) with one edge removed. At every later \(k\), the three-edge subdivision is an explicit extension of the same coefficient mechanism. The argument certifies a nonzero polynomial coefficient, not a rank minor and not a particular numerical parameter assignment.

## Boundary and archive comparison

The earlier [uniform power note](fourform-power-uniform-progress.md) studies \(N\ge6k+1\), where the same middle pairing has no incoming image. Its target is full nonsingularity. Here \(N=6k-1\), the unavoidable image (1) changes the target. Its determinant cannot be reused unchanged.

The [degree recursion note](power-degree-recursion-progress.md) excludes specified direct-sum and mixed-coefficient recursions. Those are proper families of four-forms; their radicals do not establish an obstruction throughout the full coefficient space. Neither archived note supplies the identity (4), and the present proposition shows that (4) cannot be used as a universal vanishing relation in the critical setting.

The remaining issue is whether the full family has any additional critical radical modulo \(C\wedge V\), or any other forced class below degree \(2k\), uniformly for infinitely many \(k\). The calculations here do not decide that issue. They establish only that the first spatial derivative gives the existing incoming image, that differentiating odd square-zero gives no new relation, and that every direct positive-degree higher-power candidate is generically not a cycle. They prove no RC case and no counterexample to RC.
