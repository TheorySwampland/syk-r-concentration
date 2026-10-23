# Four-quadric ideal avoidance

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform coefficient exclusion and literal compatibility identities, not independently reviewed. The unit [entry](../ENTRY.md) was reread in full. No finite exterior-complex instance, enumeration, or numerical rank certificate was used.

For a generic odd coefficient, a cohomological linear relation among four-quadric compatibility forms is already a literal relation in the exterior algebra. This removes the scalar principal-boundary ambiguity before applying the selfdual-net identities. The resulting [nondegenerate compatibility exclusion](nondegenerate-compatibility-exclusion.md) is recorded separately; four-column separation is not proved here.

## Uniform ideal avoidance

Let \(q\ge5\) be odd, put \(m=3q-1\), and write \(E=\Lambda W\) for an \(m\)-dimensional complex vector space \(W\). Set

\[
A=\binom mq,\qquad B=\binom m{q-2},\qquad M=\binom m2.
\tag{1}
\]

**Theorem.** There is a nonempty Zariski open subset \(\mathcal U_4\subset E^q\) such that

\[
\boxed{\quad
\beta\notin(Q_1,Q_2,Q_3,Q_4)
\quad\text{for every }\beta\in\mathcal U_4
\text{ and every }Q_1,\ldots,Q_4\in E^2.
\quad}
\tag{2}
\]

The quadrics need not be independent or nondegenerate. The closure of the excluded coefficient locus has codimension at least

\[
\boxed{\qquad
A-4B-4M
=\frac{3}{2q+1}\binom{3q-1}{q}
-4\binom{3q-1}{2}>0.
\qquad}
\tag{3}
\]

Indeed, membership in the degree-\(q\) part of such an ideal means

\[
\beta=\sum_{i=1}^4 Q_i u_i,
\qquad Q_i\in E^2,\quad u_i\in E^{q-2}.
\tag{4}
\]

The polynomial map parametrizing (4) has domain of dimension \(4M+4B\). Its image closure has at most that dimension. Thus it remains to verify that this number is less than \(A\).

The adjacent-binomial ratio gives

\[
\frac BA
=\frac{q(q-1)}{(2q)(2q+1)}
=\frac{q-1}{2(2q+1)},
\qquad A-4B=\frac{3A}{2q+1}.
\tag{5}
\]

Since \(5\le q\le m/2\), binomial monotonicity gives \(A\ge\binom m5\). Therefore \(A-4B>4M\) follows from

\[
(m-2)(m-3)(m-4)>80(2q+1).
\tag{6}
\]

Writing \(q=5+z\), the difference between the two sides is

\[
(3q-3)(3q-4)(3q-5)-80(2q+1)
=27z^3+297z^2+926z+440>0.
\tag{7}
\]

This proves (3) and hence (2) uniformly in \(q\ge5\). The coefficient open can be intersected with the lower-gap and uniform symplectic-injection opens from [the almost-Lefschetz theorem](symplectic-almost-lefschetz.md).

## Literal compatibility

Fix \(\beta\in\mathcal U_4\), arbitrary quadrics \(Q_1,\ldots,Q_4\), and forms

\[
c\in E^{2q-4},\qquad b_i\in E^{q-2},\qquad
\beta b_i=Q_i c.
\tag{8}
\]

For the column application, \(c=\omega^{s-1}a\), where \(q=2s+3\) and \(a\in E^{q+1}\) is a principal cycle. Lower-gap injection makes the \(b_i\) unique when they exist. The argument below only needs the displayed equations.

Define the actual degree-\(q\) compatibility forms

\[
k_{ij}=Q_i b_j-Q_j b_i.
\tag{9}
\]

Evenness of the \(Q_i\) gives \(\beta k_{ij}=0\). Also, every \(k_{ij}\) lies in the ideal \(I=(Q_1,\ldots,Q_4)\). Since the only degree-\(q\) principal boundaries are scalar multiples of \(\beta\), ideal avoidance proves

\[
\boxed{\quad
\operatorname{span}_{\mathbb C}\{k_{ij}\}
\longrightarrow H_\beta^q
\text{ is injective}.
\quad}
\tag{10}
\]

Explicitly, if \(\sum_{i<j}\lambda_{ij}[k_{ij}]=0\), then

\[
\sum_{i<j}\lambda_{ij}k_{ij}=t\beta
\]

for a scalar \(t\). Its left side belongs to \(I\). If \(t\ne0\), then \(\beta\in I\), contradicting (2). Thus \(t=0\).

Consequently the dimension of the actual compatibility span equals the dimension of its cohomological image, and every constant linear relation lifts literally. This applies after any change of basis among the four quadrics, since their ideal is unchanged.

## Selfdual identity

Let \(U\) be a four-dimensional auxiliary space. Suppose the cohomological compatibility tensor belongs to a nondegenerate selfdual three-space in \(\Lambda^2U\). Choose an auxiliary metric and orientation realizing this selfdual space, and choose orthonormal coordinates over \(\mathbb C\). In these coordinates its relations can be written

\[
[k_{12}]=[k_{34}],\qquad
[k_{13}]=-[k_{24}],\qquad
[k_{14}]=[k_{23}].
\tag{11}
\]

By (10), these are literal equalities in \(E^q\).

With auxiliary basis \(\varepsilon_1,\ldots,\varepsilon_4\), set

\[
\mathbf Q=\sum_i\varepsilon_i Q_i,
\qquad
\mathbf b=\sum_i\varepsilon_i b_i,
\qquad
\mathbf k=\mathbf Q\wedge\mathbf b.
\tag{12}
\]

Thus \(\mathbf k\) has components (9). All auxiliary operators below act only on the auxiliary exterior factor. Because the coefficient forms \(Q_i\) are even, the usual exterior identities apply without additional coefficient signs.

Write \(d_{\mathbf Q}=\mathbf Q\wedge-\) and let \(\iota_{\mathbf Q^\sharp}\) be contraction using the auxiliary metric. Actual primitive origin gives

\[
d_{\mathbf Q}\mathbf k=0.
\tag{13}
\]

Literal selfduality \(*\mathbf k=\mathbf k\), together with the Hodge relation between contraction and exterior multiplication, also gives

\[
\iota_{\mathbf Q^\sharp}\mathbf k=0.
\tag{14}
\]

Put

\[
F=\sum_{i=1}^4 Q_i^2\in E^4,
\qquad
t=\sum_{i=1}^4 Q_i b_i\in E^q.
\tag{15}
\]

Cartan's identity reads

\[
d_{\mathbf Q}\iota_{\mathbf Q^\sharp}
+\iota_{\mathbf Q^\sharp}d_{\mathbf Q}=F\,\operatorname{id}.
\tag{16}
\]

Applying it to \(\mathbf k\) and \(\mathbf b\), respectively, proves the literal identities

\[
\boxed{\qquad
F k_{ij}=0,\qquad
F b_i=Q_i t,\qquad
\beta t=F c.
\qquad}
\tag{17}
\]

The last equality follows directly from (8). For a general auxiliary metric, \(F\) is the corresponding quadratic combination \(\sum_{i,j}g_{ij}Q_iQ_j\), with a nonzero coefficient matrix, and \(t\) is the corresponding contraction of \(\mathbf Q\) with \(\mathbf b\). The resulting quartic itself could vanish for special quadrics. The orthonormal formulas are enough after the auxiliary change of basis.

These are exterior-algebra identities, not merely identities in principal cohomology. In particular, ambient injectivity of \(F:E^q\to E^{q+4}\) would force every \(k_{ij}\) to vanish, excluding a nonzero selfdual compatibility net.

## Scope

The [nondegenerate compatibility exclusion](nondegenerate-compatibility-exclusion.md) proves exclusion of that rank-three type for every odd \(q\ge5\), using ruling pencils and the actual primitives. This note establishes the stronger uniform coefficient exclusion, literal rank transfer, and identities (17). It does not dispose of other compatibility types or prove four-column separation or RC.
