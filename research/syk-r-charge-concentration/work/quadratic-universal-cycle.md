# Quadratic universal cycle

This candidate gives an elementary coefficient-degree-two gluing proof beyond exterior degree q. Its proof uses the support lemma in [Polynomial universal cycle](polynomial-universal-cycle.md). It has not yet received an uninvolved review. The subsequently derived [Veronese bridge](veronese-bridge.md), also submitted for independent review, obtains the stronger all-p range from Raicu's matching-complex theorem. This direct argument should therefore be retained as a special-case proof and consistency check, without a separate novelty claim or a new RC dimension.

## Statement

Let q ≥ 3 be odd, let q ≤ p < 2q, and assume

\[
N\ge p+q+2.
\]

Every homogeneous quadratic polynomial map

\[
T:\Lambda^qV\longrightarrow\Lambda^pV,
\qquad C\wedge T(C)=0\quad\text{for all }C,
\]

is a polynomial boundary

\[
T(C)=C\wedge\beta(C),
\]

where \(\beta:\Lambda^qV\to\Lambda^{p-q}V\) is coefficient-linear. No uniqueness is required.

## Support and coefficient convention

Put r = p−q, so 0 ≤ r < q. Choose a total order on q-subsets and write

\[
C=\sum_I c_Ie_I,\qquad
T=\sum_I c_I^2T_{II}+\sum_{I<J}c_Ic_JT_{IJ},
\]

with \(T_{IJ}=T_{JI}\) when I ≠ J. These are coefficients of ordinary monomials; there are no polarization factors in this convention.

The support lemma gives the following assertion: each exterior basis p-set P in \(T_{IJ}\) contains I or J. It applies because the coefficient degree is two and N ≥ p+q+2. For a coefficient-linear candidate \(\beta=\sum_Jc_J\beta_J\), the boundary coefficients are

\[
(C\beta)_{II}=e_I\beta_I,
\qquad
(C\beta)_{IJ}=e_I\beta_J+e_J\beta_I\quad(I\ne J).
\tag{1}
\]

## Gluing a single-support coefficient

Fix a q-set J and an r-set R. Because r < q, the set

\[
S=J\setminus R
\]

is nonempty. Write W = V's basis-index set minus R; its size n satisfies

\[
n=N-r\ge 2q+2.
\]

For any q-set I in W with \(S\not\subset I\), let b_(J,R)(I) be the coefficient of \(e_I\wedge e_R\) in \(T_{IJ}\). Equivalently it is the coefficient of the exterior set I ∪ R, with its sign normalized using the displayed ordered wedge. The condition \(S\not\subset I\) is exactly \(J\not\subset I\cup R\), so this component has only the I support. In particular I ≠ J.

Suppose I and K are disjoint q-sets in W such that

\[
S\not\subset I\cup K.
\tag{2}
\]

The coefficient of c_I c_J c_K in C ∧ T is

\[
e_I T_{JK}+e_J T_{IK}+e_K T_{IJ}=0.
\tag{3}
\]

The sets I,J,K are distinct by (2). Project (3) to the coefficient of \(e_I\wedge e_K\wedge e_R\). Its middle term vanishes because J is not contained in I ∪ K ∪ R. In its first and last terms, the only possible exterior coefficients are K ∪ R and I ∪ R, respectively. As q is odd, \(e_Ke_I=-e_Ie_K\), so (3) gives

\[
b_{J,R}(K)=b_{J,R}(I).
\tag{4}
\]

Consider the graph whose vertices are the q-subsets I of W not containing S and whose edges are disjoint pairs satisfying (2). This graph is the union, over x ∈ S, of the ordinary Kneser graphs on W minus x. Each such graph is connected: its ground-set size is n−1 ≥ 2q+1, and two q-sets differing by one replacement have a common disjoint q-set, giving a two-edge path. Those replacements connect all q-sets. Every two of these subgraphs intersect, because there are q-sets avoiding both of their omitted indices. Finally every vertex and every permitted edge belongs to one of these subgraphs. Therefore the full graph is connected.

By (4), b_(J,R)(I) is independent of I. Define \(\beta_J\)'s coefficient at e_R to be this common value. Doing so for all J,R defines a coefficient-linear map \(\beta\).

## Removing the remaining component

Set

\[
U=T-C\wedge\beta.
\]

Since q is odd, \(C\wedge C=0\), and therefore C ∧ U = 0. Formula (1) and the definition of \(\beta_J\) show that every exterior component of \(U_{IJ}\) with I ≠ J must contain both I and J. Indeed every component with only I support was canceled by \(e_I\beta_J\), and every component with only J support was canceled by \(e_J\beta_I\). The diagonal coefficients still have their I support.

It follows immediately that

\[
U_{IK}=0\quad\text{whenever }I\cap K=\varnothing,
\tag{5}
\]

because p < 2q. Now take any exterior p-set P in a coefficient \(U_{IJ}\), including a possible diagonal I = J. The support assertion gives I ∪ J ⊆ P. Choose a q-set K disjoint from P, which is possible because N−p ≥ q+2.

If I ≠ J, the c_I c_J c_K coefficient of C ∧ U is

\[
e_I U_{JK}+e_J U_{IK}+e_K U_{IJ}=0.
\]

The first two terms are zero by (5). In the last term, the coefficient at P ∪ K is precisely the coefficient at P in \(U_{IJ}\), up to a nonzero sign. It must vanish.

If I = J, the c_I² c_K coefficient is

\[
e_K U_{II}+e_I U_{IK}=0.
\]

Again (5) kills the second term and the coefficient at P ∪ K forces the chosen component of \(U_{II}\) to vanish. Thus U = 0, proving the assertion.

## Boundary of the argument

At p ≥ 2q, disjoint I,J can both lie in an exterior p-set. The reduction above then leaves components divisible by \(e_I\wedge e_J\); they are not killed by (5). Their triple-coefficient relations become higher gluing relations of matching-complex type. This proof establishes no vanishing in that range.

As with the degree-q theorem, the conclusion bounds polynomial representatives of generic cohomology; it does not itself exclude high coefficient-degree rational classes. For a strict-lower degree q ≤ p < 2q, every hypothetical generic defect requires coefficient degree at least three, while the separate degree-q theorem gives the stronger bound N−2q+1 when p = q.
