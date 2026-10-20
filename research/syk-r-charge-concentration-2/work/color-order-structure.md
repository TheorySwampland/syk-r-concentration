# Color order structure

This note concerns the greedy color matching on \(G=KG(3k-1,k)\), with \(k\ge2\) even in the application. It proves an obstruction to ordinary lexicographic order and exact stability statements for changing color order. It does not prove a small-survivor upper bound.

Write \(n=3k-1\), \(D=\binom nk\), and \(d=\binom{2k-1}{k}\). The vertex set is \(\binom{[n]}k\). A color is a \((k-1)\)-set \(I\); its matching pairs each \(X\) disjoint from \(I\) with

\[
\tau_I(X)=[n]\setminus(I\cup X).
\]

For a surviving vertex family \(S\), let \(M_I(S)\) delete both endpoints of every color-\(I\) edge contained in \(S\). Every color is processed once in the chosen order.

## Lexicographic obstruction

Suppose every color containing \(1\) is processed before every color omitting \(1\). The terminal survivor count is at least

\[
\binom{3k-3}{k-2}
=D\,\frac{k(k-1)}{(3k-1)(3k-2)}.
\]

Consequently this class of orders leaves asymptotically at least \(D/9\) vertices and cannot yield a bound of order \(\operatorname{poly}(k)D/d\).

To prove this, split the vertex set into \(A=\{X:1\in X\}\) and \(B=\{X:1\notin X\}\). The first phase leaves all \(|A|=\binom{3k-2}{k-1}\) vertices of \(A\) untouched. Every edge of the graph induced on \(B\) has a color containing \(1\), so the surviving family \(B'\) after this phase is intersecting. The Erdős–Ko–Rado theorem gives

\[
|B'|\le\binom{3k-3}{k-1},
\]

since its ground set has \(3k-2\ge2k\) elements. The precise external input is the uniform intersecting-family bound in [Erdős, Ko and Rado, *Intersection theorems for systems of finite sets* (1961), Theorem 1](https://www.renyi.hu/~p_erdos/1961-07.pdf).

In the second phase each edge has exactly one endpoint in \(A\) and one in \(B\), because its color omits \(1\). At most \(|B'|\) vertices of \(A\) can therefore be removed. Pascal's identity gives

\[
|A|-|B'|
\ge\binom{3k-2}{k-1}-\binom{3k-3}{k-1}
=\binom{3k-3}{k-2}.
\]

Increasing ordinary lexicographic order on the increasing color tuples has precisely this first-phase property. Colexicographic order does not, and this argument does not apply to it.

## Universal initial survivor

If the first color is \(I_0\), then all \(2k\) vertices containing \(I_0\) survive every later step.

Indeed, such a vertex \(X\) is not touched by the first color. Every vertex disjoint from \(X\) avoids \(I_0\), and every vertex avoiding \(I_0\) is removed in the first step. Thus \(X\) has no surviving neighbor after the first step.

This lower bound is much smaller than the desired exponential upper bounds, so it is not an obstruction to those targets.

## Stability under one color

For any two surviving families \(S,T\),

\[
|M_I(S)\mathbin{\triangle}M_I(T)|
\le |S\mathbin{\triangle}T|.
\]

The color-\(I\) edges are disjoint, so it suffices to check one edge. Its two membership bits are transformed by

\[
00\longmapsto00,\qquad
10\longmapsto10,\qquad
01\longmapsto01,\qquad
11\longmapsto00.
\]

This map does not increase Hamming distance. Vertices outside the matching domain are unchanged. Composing further color steps therefore never amplifies an existing symmetric-difference discrepancy.

## Two-color commutator

For distinct colors \(I,J\), put \(t=|I\cap J|\). Their two matchings form a graph whose nontrivial components are isolated edges and paths of length two. The centers of the length-two paths are exactly the \(k\)-sets disjoint from \(I\cup J\), and there are

\[
c(I,J)=\binom{k+1+t}{k}
\]

such centers.

Indeed, for a center \(Y\), its two neighbors are \(\tau_I(Y)\) and \(\tau_J(Y)\). The first contains \(J\setminus I\) and therefore is outside the domain of color \(J\); the second contains \(I\setminus J\) and is outside the domain of color \(I\). They are distinct, and the matching property precludes any further branching. Conversely any vertex of degree two avoids both colors. Finally,

\[
n-|I\cup J|=(3k-1)-\bigl(2k-2-t\bigr)=k+1+t.
\]

On an isolated edge the two orders agree. On a length-two path they disagree only when all three vertices are present in \(S\), in which case the two orders leave opposite endpoints. Consequently the exact formula is

\[
|M_J(M_I(S))\mathbin{\triangle}M_I(M_J(S))|
=2\,\#\{Y:Y,\tau_I(Y),\tau_J(Y)\in S,\ Y\cap(I\cup J)=\varnothing\},
\]

and in particular

\[
|M_J(M_I(S))\mathbin{\triangle}M_I(M_J(S))|
\le 2\binom{k+1+t}{k}.
\]

The same bound holds after appending any common sequence of later colors, by the preceding stability lemma.

More generally, two orders related by adjacent transpositions have final symmetric-difference distance at most the sum of these bounds over the transpositions used. This statement is deterministic and applies to arbitrary initial \(S\).

## Cyclic orbit

Let \(\rho\) be the full \(n\)-cycle on the ground set, and let \(k\) be even. Every vertex orbit and every color orbit under \(\rho\) has length \(n\).

For a subset of size \(a\) with a smaller orbit, its stabilizer would have an order \(h>1\) dividing both \(n\) and \(a\): the subset would be a union of size-\(h\) cycles of the stabilizer. But

\[
\gcd(n,k)=1,\qquad
\gcd(n,k-1)=\gcd(2,k-1)=1.
\]

Now take one color orbit \(I_j=\rho^j I_0\), \(0\le j<n\), and start from a \(\rho\)-invariant family \(S\). Process the orbit in cyclic order, and call the result \(T\). Rotating the entire calculation processes the order \(I_1,\ldots,I_{n-1},I_0\). Moving \(I_0\) from the beginning to the end requires \(n-1\) adjacent transpositions, so

\[
|T\mathbin{\triangle}\rho(T)|
\le
2\sum_{j=1}^{n-1}
\binom{k+1+|I_0\cap I_j|}{k}.
\]

If the initial family is not invariant, the right side acquires the additional term \(|S\mathbin{\triangle}\rho(S)|\), by stability. Thus successive orbit blocks satisfy a rigorous additive defect recursion.

Small pairwise orbit intersections put each commutator at the scale relevant to the existing star bound. Writing \(q=k-1\), the case \(q=3a\) and \(|I_0\cap I_j|\le a\) gives

\[
\binom{k+1+|I_0\cap I_j|}{k}
\le \binom{4a+2}{a+1}.
\]

This differs by only the factor \((3a+2)/(a+1)\) from \(\binom{4a+2}{a}\), the indicated star scale. Existence of sufficiently balanced cyclic color orbits is an additional design question; no such family is assumed here.

There is also an exact orbit-level matching observation. An edge whose endpoints lie in distinct vertex orbits generates, under \(\rho\), a perfect matching between those two \(n\)-element orbits: each translated endpoint occurs exactly once. This may be relevant to a block determinant construction. Selecting such orbit matchings is not the same operation as processing all edges of their colors, so it does not by itself supply an admissible color order or a rank certificate.

## Remaining gap

The orbit estimate controls the loss of cyclic symmetry in one block. It does not control the total survivor count. Its additive error can accumulate over many color orbits, and cyclic invariance by itself does not imply that an intersecting family is small enough. A proof of a strong survivor bound still needs an additional mechanism, such as a global cancellation of orbit defects, a useful orbit-level expansion estimate, or a justified determinant construction that works with whole orbit blocks.
