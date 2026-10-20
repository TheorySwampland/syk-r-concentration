# Finite-color matching inverse

Status: proved component-size and sparse-inverse bounds for actual monomial exterior coefficients. A four-color example shows that a finite Neumann truncation is not generally available. These statements supply no new RC parameter or physical wall-corank certificate.

## Physical graph

Let \(n=2p+q\), with \(p>0\), and let \(I_1,\ldots,I_m\) be distinct \(q\)-subsets of \([n]\). For the physical coefficient

\[
C=\sum_{i=1}^{m}c_i e_{I_i},
\]

consider the top-wedge pairing on \(\Lambda^p\mathbb C^n\). Its vertices are the \(p\)-subsets \(X\subset[n]\). The color \(I_i\) joins precisely

\[
X\longleftrightarrow[n]\setminus(I_i\cup X),
\qquad X\cap I_i=\varnothing.
\tag{1}
\]

All entries retain their actual exterior signs. The graph discussion does not require a parity assumption on \(p\) or \(q\); the usual odd-\(q\) physical application is included.

Write \(u_i=\mathbf 1_{I_i}\in\mathbb R^n\), let \(\mathbf 1\) be the all-one vector, and put

\[
L=\operatorname{span}_{\mathbb R}\{u_i-u_1:1\le i\le m\},
\qquad r=\dim L\le m-1.
\]

## Component theorem

**Theorem.** Every connected component of the union of these \(m\) physical color graphs has at most

\[
2^{r+1}\le2^m
\tag{2}
\]

vertices. Every induced subgraph satisfies the same bound.

**Proof.** An edge of color \(I_i\) sends a Boolean indicator vector \(x\) to

\[
f_i(x)=\mathbf 1-u_i-x.
\tag{3}
\]

Fix a starting vertex \(x_0\). Every vertex reached after an even number of edges lies in \(x_0+L\), while every vertex reached after an odd number of edges lies in

\[
\mathbf 1-u_1-x_0+L.
\tag{4}
\]

Indeed, (3) takes the first affine space into the second because \(u_1-u_i\in L\), and takes the second into the first for the same reason.

An affine \(r\)-plane in \(\mathbb R^n\) contains at most \(2^r\) Boolean vectors. To see this, select \(r\) coordinate functionals whose restrictions to its direction space are linearly independent. Projection onto those coordinates is injective on the affine plane; its Boolean vectors therefore have distinct images in \(\{0,1\}^r\).

Applying this fact to the two affine spaces gives (2), whether or not those spaces overlap. Passing to an induced subgraph cannot enlarge a component. \(\square\)

The argument uses the full shared-color incidence (1), rather than a graph with independent edge weights. The dimension \(r\) can improve the bound when the color indicators are affinely dependent.

## Exact inverse

Let \(P\) be any selected set of source monomials such that the actual principal matrix

\[
A=B_C[P,P]
\]

is invertible, either at a fixed coefficient tuple or over \(\mathbb C(c_1,\ldots,c_m)\). Partition \(P\) by components of its induced color graph. Then \(A\), and therefore \(A^{-1}\), is block diagonal for this partition. Each inverse block has size at most \(2^{r+1}\), so each row or column of \(A^{-1}\) has at most \(2^{r+1}\) nonzero entries.

In particular, the [ordered matching theorem](colored-matching-route.md) supplies such a generically invertible principal matrix when \(P\) is the union of all pairs removed by an ordered sweep through these \(m\) colors. Thus the component bound applies to an actual pivot minor certified by that theorem.

There is also a bounded walk formula. For an invertible component block \(A_0\) of size \(d\), write

\[
\det(tI-A_0)
=t^d+s_{d-1}t^{d-1}+\cdots+s_1t+s_0.
\]

Since \(s_0\ne0\), Cayley–Hamilton gives

\[
A_0^{-1}
=-\frac{
A_0^{d-1}+s_{d-1}A_0^{d-2}+\cdots+s_1I
}{s_0}.
\tag{5}
\]

Every entry of \(A_0^k\) is the signed sum over actual coefficient-weighted walks of length \(k\). Formula (5) therefore expresses the inverse through walks of length at most

\[
d-1\le2^{r+1}-1,
\]

with rational coefficients whose denominators are actual component determinants. In a Schur term \(B_{QP}A^{-1}B_{PQ}\), each such contribution uses at most \(d+1\) edges after including the two boundary edges.

This is a rational inverse statement, not a nilpotence assertion. The component bound concerns a fixed support of \(m\) coefficient colors. Adding further colors can merge components; the bound must then use the enlarged color support. In particular, the result does not bound the inverse of an unrestricted generic physical coefficient by the number of colors used only in an earlier pivot specialization.

The same locality applies to a principal-pivot Schur reduction. Writing the complementary source set as \(Q\), the standard lifted Schur coordinate

\[
e_x-\sum_{v\in P}(A^{-1}B_{PQ})_{v,x}e_v,
\qquad x\in Q,
\]

is supported entirely in the original color component of \(x\), so its support has size at most \(2^{r+1}\). The reduced pairing does not couple different original components. Kernel bases can therefore be chosen component by component with the same support bound. After adding one new actual color, one can recompute the components of the enlarged color graph; this retains every shared-coefficient dependency and gives the corresponding bound with \(m+1\) colors.

## Two-color improvement

For two distinct colors \(I,J\), every component has at most three vertices: it is an isolated vertex, an edge, or a path of two edges.

To prove this, a vertex \(X\) incident to both colors avoids \(I\cup J\). Its color-\(I\) neighbor contains \(J\setminus I\), so that neighbor cannot be incident to color \(J\). Similarly its color-\(J\) neighbor cannot be incident to color \(I\). Thus both neighbors are leaves, and a simple path with color sequence \(I,J,I\) is impossible.

More generally, on any selected union of complete color-\(I\) pairs, every other physical color has zero principal restriction. Indeed, both endpoints of any possible internal edge avoid \(I\). If they are disjoint, their union has size \(2p=|I^c|\), so their complement color must be \(I\). The exact inverse on this selected block is therefore the direct sum of its original signed two-by-two monomial inverses.

## Four-color obstruction to nilpotence

Take \(p=q=3\), \(n=9\), use volume \(e_1\cdots e_9\), and consider the four source vertices, in order,

\[
X_1=167,\qquad X_2=289,\qquad
X_3=367,\qquad X_4=489.
\]

Here a digit string denotes the corresponding increasing exterior monomial. Choose the four actual coefficient colors

\[
C=a e_{345}+b e_{145}+c e_{125}+d e_{235}.
\]

These four source vertices form a complete connected component of the color graph. Their actual top-wedge pairing is

\[
A=
\begin{pmatrix}
0&-a&0&-d\\
a&0&-b&0\\
0&b&0&-c\\
d&0&c&0
\end{pmatrix},
\qquad
\operatorname{Pf}(A)=ac+bd.
\tag{6}
\]

The signs follow directly from \(\operatorname{vol}^{-1}(e_{X_i}Ce_{X_j})\); all four displayed upper-triangular nonzero entries have negative exterior sign.

Let \(D\) contain the \(a\) and \(c\) matching edges, and let \(E=A-D\). For \(ac\ne0\), the normalized perturbation \(N=D^{-1}E\) satisfies

\[
N^2=-\frac{bd}{ac}I.
\tag{7}
\]

Consequently \(N\) is not nilpotent when \(abcd\ne0\), although the inverse still has the finite rational expression

\[
A^{-1}
=\frac{I-N}{1+bd/(ac)}D^{-1},
\qquad ac+bd\ne0.
\tag{8}
\]

Thus a universal nilpotent Neumann expansion fails already on four physical monomial colors. Equations (2) and (5) provide a different bounded description: exact inversion inside small color components, with the necessary determinant denominators retained.

## Remaining limitation

The result gives structural control for a coefficient with few monomial colors, and for principal pivot restrictions of that coefficient. It neither produces a small kernel for such a coefficient nor bounds the number of components. A large physical space can contain many small singular components. A useful next application would need a component census and a rank or Schur-return estimate whose total deficiency meets the physical threshold.

There is a quantitative obstruction to applying the crude \(2^m\) bound alone at the genuine nonic target. For \((q,p,n)=(9,11,31)\), the source dimension is

\[
\binom{31}{11}=84672315,
\]

while every monomial-color matrix has rank

\[
\binom{22}{11}=705432.
\]

Rank subadditivity shows that a coefficient with at most \(120\) monomial colors has raw corank at least

\[
84672315-120\cdot705432=20475.
\]

Thus the sufficient raw-corank target \(919\) requires at least

\[
\left\lceil\frac{84672315-919}{705432}\right\rceil=121
\]

monomial colors. At that support size, \(2^m\) is not a useful numerical bound by itself. Any practical continuation needs substantially smaller actual components, additional structure, or a method that avoids carrying this worst-case estimate into the full coefficient support. No efficient full-wall algorithm is asserted here.
