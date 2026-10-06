# Color-exhaustion structure

Date: 2026-10-06. This note follows the request for a mathematical route to a uniform certificate at the critical dimension \(N=3q\). The [critical Pfaffian route](critical-pfaffian.md), its invariant companion, and its replay code were inspected. No \(q=9\) search, matrix computation, or repetition of a retained certificate was performed.

## Status

No uniform color-exhaustion strategy with residual size at most \(q+1\) has been proved. The useful rigorous findings are a necessary coordinate-balance identity, an exponential obstruction to coordinate-star orders, an exact three-block starting reduction, and a precise limitation of the distinct-color tail condition.

The independent [combinatorial note](color-exhaustion-combinatorics.md) contains the full coordinate-star proof and explicit bad tail families. It received a separate collaborator check. These results restrict strategies; they do not obstruct generic RC.

## Coordinate balance

Let

\[
M=\binom{3q}{q}.
\]

Suppose a color-exhaustion prefix has deleted \(m\) edges, hence \(2m\) vertices, and leaves \(r=M-2m\) vertices. Let \(a_i\) be the number of deleted edges, counted with multiplicity, whose colors contain the coordinate \(i\). Let \(R_i\) be the number of surviving vertices containing \(i\).

Initially exactly \(\binom{3q-1}{q-1}=M/3\) vertices contain \(i\). A deleted edge has exactly one endpoint containing \(i\) if its color avoids \(i\), and no endpoint containing \(i\) if its color contains \(i\). Therefore

\[
R_i=\frac M3-m+a_i,
\qquad
a_i=\frac M6-\frac r2+R_i.
\tag{1}
\]

This is an exact invariant of any history, including the final tail matching. In particular a certificate leaving at most \(q+1\) vertices must have nearly equal weighted color incidences: all \(a_i\) lie in an interval of length at most \(q+1\). Also

\[
\sum_i R_i=qr,
\]

so their average is \(r/3\).

If \(r=1\), with unique surviving \(q\)-set \(A\), then \(a_i=M/6-1/2+\mathbf1_{i\in A}\). Thus a one-vertex certificate has two adjacent integral color-incidence counts, exactly specifying which coordinates lie in its root. Equation (1) is a necessary condition; balanced incidences do not themselves guarantee a good matching.

## Coordinate-star obstruction

For a fixed coordinate \(i\), split the vertex set into \(U\), consisting of \(q\)-sets containing \(i\), and \(W\), consisting of those avoiding \(i\). Colors containing \(i\) match only \(W\)-vertices to \(W\)-vertices. Colors avoiding \(i\) match only \(U\)-vertices to \(W\)-vertices.

If every color containing \(i\) is exhausted before any other color, the entire \(U\)-part remains untouched. At that point \(W\) is an intersecting family of \(q\)-subsets of a \((3q-1)\)-set, so

\[
|W|\leq\binom{3q-2}{q-1}.
\]

Every later deletion is a cross edge, and therefore at least

\[
\binom{3q-1}{q-1}-\binom{3q-2}{q-1}
=\binom{3q-2}{q-2}
\tag{2}
\]

vertices remain unmatched. The full elementary proof of the intersecting-family bound is included in [the combinatorial note](color-exhaustion-combinatorics.md).

This excludes an ordinary lexicographic color order and, more generally, every complete coordinate-star prefix. It proves failure of those actual histories, not merely failure of a heuristic estimate. If \(r_i\) vertices containing \(i\) have already been deleted by the time the complete containing-color star has been exhausted, the same argument gives the refined lower bound

\[
\max\left\{0,\binom{3q-2}{q-2}-r_i\right\}.
\]

A successful uniform strategy must therefore interleave color stars substantially.

## Three-block reduction

Choose a partition

\[
[3q]=A\sqcup B\sqcup D,\qquad |A|=|B|=|D|=q.
\]

Exhaust the three colors in the order \(A,B,D\). Put \(L=\binom{2q}{q}\). The first step deletes every vertex disjoint from \(A\), hence deletes \(L\) vertices, including \(B\) and \(D\). At the second step the only vertex disjoint from \(B\) already deleted at the first step is \(D\). Its partner under color \(B\) is \(A\), so these two are omitted from that matching and the step deletes \(L-2\) new vertices. At the third step the same argument deletes \(L-2\) new vertices.

The exact surviving family is

\[
\{A\}\ \cup\
\{I:|I|=q,\ I\cap A\neq\varnothing,\
I\cap B\neq\varnothing,\
I\cap D\neq\varnothing\},
\tag{3}
\]

and its size is

\[
M-3L+4.
\tag{4}
\]

The distinguished vertex \(A\) is isolated. Formula (3) is a clean, uniform starting point, but (4) remains exponential. The remaining nontrivial vertices have positive three-block degree \((a,b,d)\), with \(a+b+d=q\). An edge whose color has block degree \((u,v,w)\) joins two vertices whose block degrees sum to \((q-u,q-v,q-w)\). This exact grading can organize a future induction, but no elimination scheme controlling all such sectors is currently proved.

For \(q=3\), the nontrivial part of (3) consists of the \(27\) transversals selecting one coordinate from each three-element block. It is closed under completing a disjoint pair to a partition. This reproduces a particularly rigid cubic residual core and warns against treating block-degree counts as independent random matchings.

## Closed-core variant

A surviving family is called partition-closed here if, whenever two of its vertices are disjoint, their complement color is also a surviving vertex. One may force this condition by repeatedly exhausting colors that are no longer surviving vertices until no such color has an edge. Termination follows because every nonempty exhaustion deletes at least two vertices. At termination, an edge with a removed color would contradict the stopping condition.

Inside a partition-closed family, exhausting a surviving color makes that color isolated: every surviving neighbor of the color has a surviving complementary partner, and those partners are exactly the endpoints deleted by this exhaustion. The isolated color remains forever. Alternating a removed-color exhaustion phase with a surviving-color pivot therefore gives a procedure whose surviving pivots are permanent anchors.

This is only an optional restricted strategy. No bound on its number of anchors, no classification of its closed cores, and no assertion that the retained successful finite certificates follow this strategy is proved.

## Failed extension

The preceding isolation assertion is false without partition-closedness. An initially proposed claim that every exhausted surviving color automatically becomes isolated was withdrawn after an explicit correction from the root and critical-Pfaffian route.

For \(q=3\), first exhaust color \(123\), then consider exhausting the surviving color \(147\). Vertex \(235\) survives the first step and is disjoint from \(147\). Its complementary partner for color \(147\) is \(689\), which was already removed by color \(123\). Therefore exhausting \(147\) does not delete \(235\); color \(147\) still has that neighbor. The first color really does become isolated, because all its neighbors and all their partners are present initially. That special fact cannot be iterated without the additional closed-core hypothesis.

The withdrawn general claim supplies no restriction on the number of surviving colors a successful unrestricted certificate may choose.

## Tail limitation

Having at most one edge of each color makes a chosen tail matching sufficient for a unique Pfaffian monomial. It does not bound the number of unmatched vertices. The [combinatorial note](color-exhaustion-combinatorics.md) gives explicit induced tails

\[
K_{q+1,\binom{2q-1}{q}},
\]

all of whose edge colors are distinct, with exponential maximum-matching deficiency. It also gives a version with an isolated first-color root and with every remaining vertex intersecting that root. Thus even those immediate first-step invariants do not suffice to control the tail.

The reachability of those bad tails by a complete exhaustion history is not established. This distinction leaves a concrete possible route: prove that tails produced by a particular balanced history satisfy stronger Hall or Tutte conditions than arbitrary distinct-color induced families.

## Remaining demand

A positive uniform proof needs a specific substantially interleaved history and an argument controlling its final matching deficiency. The coordinate-balance identity can reject unsuitable proposals, while the three-block reduction and closed-core variant provide exact frameworks for developing one. None presently proves residual size at most \(q+1\).

Even such a uniform endpoint certificate would be an input to the first-gap argument, not a proof of full all-dimensional RC by itself.
