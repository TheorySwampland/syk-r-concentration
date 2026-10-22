# Four-variable cubic extension

Date: 2026-10-22. Author: Lacia research team.

Status: exact constructive reduction and a conditional witness criterion, not independently reviewed. The required joint multiplication assertion remains unproved. This note does not establish a new RC range.

The unit [entry](../ENTRY.md) and [the stability continuation](continuation-20261022-stability.md) were read in full. No finite parameter instance, numerical multiplication rank, or enumeration was used. This route retains an actual coefficient family while making its transfer terminate for degree reasons.

## Coefficient family

Let \(q\ge5\) be odd, let \(\dim W=3q-1\), \(\dim U=4\), and \(V=W\oplus U\). Choose a basis \(u_1,\ldots,u_4\) of \(U\), with signed complementary volumes \(\nu_i\in\Lambda^3U\) satisfying \(u_i\nu_i=\operatorname{vol}_U\). Choose \(\beta\in\Lambda^qW\) on the accepted lower-gap open. Its cohomology \(H=H_\beta\) vanishes in degrees at most \(q-1\) and, by exterior duality, in degrees at least \(2q\). For four actual even forms \(D_i\in\Lambda^{q-3}W\), put

\[
C=\beta+\sum_{i=1}^4\nu_iD_i.
\tag{1}
\]

The same \(D_i\) is retained in every occurrence below. No induced coefficient is replaced by an independent variable.

Choose a graded contraction of the \(\beta\)-complex onto \(H\). Its inclusion and projection preserve exterior degree, and its homotopy lowers \(W\)-degree by \(q\) while preserving \(U\)-degree. Multiplication by \(\delta=\sum_i\nu_iD_i\) raises \(U\)-degree by three. Every transferred term containing two copies of \(\delta\) has \(U\)-degree at least six and is zero. Thus the transfer is exactly

\[
\boxed{\quad
H(\Lambda V,C\wedge-)
\cong
H\!\left(\Lambda U\otimes H,\ \sum_i\nu_i[D_i]\right).
\quad}
\tag{2}
\]

Here \([D_i]\) is actual multiplication on \(\beta\)-cohomology; evenness of \(D_i\) makes it well-defined.

## Two remaining maps

The only total-degree-\((q+1)\) summands in the transferred complex are \(H_\beta^{q+1}\) and \(U\otimes H_\beta^q\). There is no incoming term in total degree one. Their outputs have different \(U\)-degrees, respectively three and four. After fixed sign changes in the four source coordinates, define

\[
\begin{aligned}
\Phi_D &:H_\beta^{q+1}\longrightarrow(H_\beta^{2q-2})^4,
&a&\longmapsto(D_1a,\ldots,D_4a),\\
\Psi_D &:(H_\beta^q)^4\longrightarrow H_\beta^{2q-3},
&(h_i)&\longmapsto\sum_iD_i h_i.
\end{aligned}
\tag{3}
\]

Equation (2) gives the exact vector-space identity

\[
\boxed{\qquad H_C^{q+1}\cong\ker\Phi_D\oplus\ker\Psi_D.\qquad}
\tag{4}
\]

Simultaneous injectivity of these maps for one actual choice of \(\beta,D_i\) would settle the generic first wall at that \(q\). There is no secondary transferred correction. The maps nevertheless remain exterior multiplication on the same principal cohomology module.

## One Lefschetz coefficient

Choose a symplectic two-form \(\omega\) on \(W\), and put \(D=\omega^{(q-3)/2}\). Hard Lefschetz makes multiplication by \(D\) injective on \(\Lambda^qW\) and an isomorphism \(\Lambda^{q+1}W\to\Lambda^{2q-2}W\).

On cohomology, a cycle can still map into the larger target boundary space. Put \(m=3q-1\). The resulting kernel bounds are

\[
\begin{aligned}
\dim\ker(D:H_\beta^q\to H_\beta^{2q-3})
&\le\binom m{q-3}-1,\\
\dim\ker(D:H_\beta^{q+1}\to H_\beta^{2q-2})
&\le\binom m{q-2}-m.
\end{aligned}
\tag{5}
\]

Indeed, pull back the target boundary space under the injective ambient map, intersect with source cycles, and subtract the source boundary dimension. The lower gap gives target boundary dimensions \(\binom m{q-3}\), \(\binom m{q-2}\), and source boundary dimensions one, \(m\), respectively.

These give substantial ranks for a single actual multiplier. They do not prove the joint behavior in (3).

## Quadratic reformulation

Set \(r=(q-5)/2\) and choose \(D_i=\omega^rQ_i\), with \(Q_i\in\Lambda^2W\). Hard Lefschetz gives an isomorphism

\[
L_\omega:\Lambda^{q+2}W
\xrightarrow{\;\omega^r\;}
\Lambda^{2q-3}W.
\tag{6}
\]

Define

\[
K_\beta=\operatorname{Ann}(\beta)^q,\qquad
B_{\omega,\beta}
=L_\omega^{-1}\bigl(\beta\Lambda^{q-3}W\bigr).
\tag{7}
\]

Then injectivity of \(\Psi_D\) is exactly

\[
\boxed{\quad
\left\{(h_i)\in K_\beta^4:
\sum_iQ_i h_i\in B_{\omega,\beta}\right\}
=(\mathbb C\beta)^4.
\quad}
\tag{8}
\]

The right side is contained in the left because \(L_\omega(\beta Q_i)=\beta D_i\) is an actual target boundary.

This is a quadratic multiplication problem with two specified constraints: the source is \(K_\beta^4\), and the allowed output is the transformed boundary space \(B_{\omega,\beta}\). An ambient quadratic rank statement does not control this intersection. The independent quadratic-pencil theorem cannot be applied by dropping either constraint.

## Square-zero specialization criterion

A weaker witness condition follows from the pairwise zero-product identity for the kernel of a generic full coefficient.

Let \(C\) vary on a full coefficient open where the degree-\((q+1)\) cycle dimension is constant. For local cycle sections \(a(C),b(C)\), differentiate \(Ca=0\) in an arbitrary coefficient direction \(\xi\in\Lambda^qV\), then multiply by \(b\). The term involving \(C\,\partial_\xi a\) vanishes because \(Cb=0\), so \(\xi ab=0\). This holds for every \(\xi\). Since \(\deg(ab)=2q+2\le\dim V-q\), it implies \(ab=0\).

Fix a special coefficient \(C_0\) for which \(C_0:V\to\Lambda^{q+1}V\) is injective. If the generic full kernel has dimension \(\dim V+h\), a curve from its constant-rank open to \(C_0\), followed by properness of the Grassmannian, gives a limiting \((\dim V+h)\)-plane

\[
\mathcal K_0\subset\operatorname{Ann}(C_0)^{q+1}.
\]

It contains \(C_0V\) and remains pairwise zero-product. Consequently,

\[
\boxed{\quad
\text{If every square-zero degree-\((q+1)\) cycle of \(C_0\)
is a boundary, then generic }H_C^{q+1}=0.
\quad}
\tag{9}
\]

More generally, excluding a pairwise zero-product subspace properly containing \(C_0V\) suffices. This does not assert that every cycle of a special coefficient is square-zero.

Injectivity on \(V\) holds automatically for (1): the least \(U\)-degree first reduces the assertion to degree-one injectivity of \(\beta\) on \(W\), and then to independence of the four \(U\)-coefficients.

Suppose now that \(\Phi_D\) is injective. A nonzero limiting class in (9) can have its \(U\)-degree-zero component removed by a boundary. Its leading part is then \(\sum_i u_i h_i\), with \(h_i\in\operatorname{Ann}(\beta)^q\). The \(U\)-degree-two part of its square is, up to fixed signs, \(2\sum_{i<j}u_i u_jh_i h_j\). Hence

\[
h_i h_j=0\qquad\text{for every }i,j.
\tag{10}
\]

The weaker row target is therefore to exclude nonzero classes in \(\ker\Psi_D\) with a pairwise zero-product leading tuple. Adjoining \(\beta\) gives a pairwise zero-product space of dimension at most five. The exact transformed-boundary condition in (8) still remains.

## Scope

The transfer (2), decomposition (4), single-multiplier estimates (5), reformulation (8), and specialization criterion (9) are exact. No joint-injection theorem, transformed-boundary exclusion, or resulting RC vanishing has been obtained.

The remaining problem concerns the relative position of exterior multiplication, principal cycles, and transformed boundaries. Neither independent matrix entries nor an unrestricted coefficient base replace those actual dependencies.
