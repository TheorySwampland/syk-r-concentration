# Polynomial row boundary alignment

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform coefficient theorem obtained by a diagonal cone slice, awaiting independent review. It excludes rank-one row tuples for several actual four-multiplier families. It does not establish collective row injectivity or a new RC range.

The unit [entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical rank calculation was used. The proof uses the coefficient-codimension estimates of [symplectic row injectivity](symplectic-row-injectivity.md) and [corank-two row injectivity](corank-two-row-injectivity.md), retaining the actual principal boundary throughout.

## Statement

Let

\[
q=2s+3\ge5,\qquad m=3q-1=6s+8,\qquad \dim W=m,
\qquad E=\Lambda W.
\]

Fix a linear subspace

\[
F\subset\mathbb C[x_1,\ldots,x_r]_s,
\qquad 1\le d:=\dim F\le6.
\]

The variables are evaluated at commuting even forms \(Q_i\in E^2\). For \(f\in F\), write \(D_f=f(Q_1,\ldots,Q_r)\in E^{q-3}\).

**Theorem.** There is a nonempty Zariski-open set of actual tuples

\[
(\beta,Q_1,\ldots,Q_r)\in E^q\times(E^2)^r
\]

such that every \(0\ne f\in F\) satisfies

\[
\boxed{\qquad
D_fh=\beta b
\quad\Longrightarrow\quad
(h,b)=t(\beta,D_f)\text{ for some }t\in\mathbb C,
\qquad h\in E^q,\ b\in E^{q-3}.
\qquad}
\tag{1}
\]

No cycle assumption on \(h\) is needed. In particular every \(D_f\) is nonzero, its ambient multiplication on \(E^q\) is injective, and

\[
D_f:H_\beta^q\hookrightarrow H_\beta^{2q-3}
\tag{2}
\]

is injective for all \(0\ne f\in F\) simultaneously. The bad locus in the full tuple space has codimension at least \(7-d\).

One may first fix the quadric tuple in a nonempty open and then choose \(\beta\) in a nonempty coefficient open depending on that tuple. The latter can be intersected with the accepted lower-gap open.

More generally, if the polynomials range over a fixed closed projective family of dimension \(e\le5\), the same conclusion holds, with bad-locus codimension at least \(6-e\).

## Exact rank condition

Put

\[
a=\dim E^q,\qquad b_0=\dim E^{q-3}.
\]

For fixed \(0\ne f\in\mathbb C[x_1,\ldots,x_r]_s\), consider the actual matrix

\[
M_f(\beta,Q):E^q\oplus E^{q-3}\longrightarrow E^{2q-3},
\qquad (h,b)\longmapsto D_fh-\beta b.
\tag{3}
\]

Evenness of \(D_f\) gives the forced relation

\[
M_f(\beta,Q)(\beta,D_f)=0.
\]

Therefore \(\operatorname{rank}M_f\le a+b_0-1\). Define the closed determinantal locus

\[
X_f=\{(\beta,Q):\operatorname{rank}M_f\le a+b_0-2\}.
\tag{4}
\]

Outside \(X_f\), the kernel of (3) is exactly the line spanned by \((\beta,D_f)\), proving (1). The cases \(\beta=0\) or \(D_f=0\) belong to \(X_f\), since both \(a\) and \(b_0\) exceed one. Thus no vanishing forced vector is used in this conclusion.

The locus \(X_f\) is an affine cone in the full tuple space. Under joint scalar multiplication

\[
(\beta,Q_1,\ldots,Q_r)\longmapsto
(t\beta,tQ_1,\ldots,tQ_r),
\]

the first block of columns in (3) is multiplied by \(t^s\), and the second by \(t\). For \(t\ne0\), the rank is unchanged, and the origin belongs to (4). Equivalently, every minor defining (4) is homogeneous: its chosen numbers of columns from the two blocks fix its total degree. Different minors need not have the same degree.

## Diagonal cone slice

Choose \(u=(u_1,\ldots,u_r)\in\mathbb C^r\) with \(f(u)\ne0\). The equations

\[
Q_i=u_i\eta\qquad(1\le i\le r)
\tag{5}
\]

define a linear subspace

\[
S_u\cong E^q\times E^2
\]

through the origin of the full tuple space. On this subspace,

\[
D_f=f(u)\eta^s.
\tag{6}
\]

Rescaling the first column block of (3) by the nonzero constant \(f(u)\) does not change its rank. Thus the restriction of (4) is exactly the bad strong-boundary-alignment locus for the pure power \(\eta^s\).

For every fixed \(\eta\) of rank at least \(m-2\), the two row theorems cited above give bad coefficient codimension greater than

\[
c_s=\frac{13}{24}\operatorname{Cat}_{s+4}+1>6.
\tag{7}
\]

The corank-two theorem supplies (7); the full-rank theorem has a stronger bound. These theorems concern the quotient multiplication by the same coefficient \(\beta\), and imply that (3) has exactly its forced kernel. Their stated bounds therefore apply to (4), rather than to an unrelated cohomology or ambient rank condition.

The remaining \(\eta\)-locus, where \(\operatorname{rank}\eta\le m-4\), has codimension six in \(E^2\). We may bound its entire \(\beta\)-fiber by the full coefficient space. Combining these two parts gives

\[
\boxed{\qquad
\operatorname{codim}_{S_u}(X_f\cap S_u)\ge6.
\qquad}
\tag{8}
\]

For clarity, varying \(\eta\) in the high-rank part does not consume the bound in (7): that bound is a coefficient-fiber codimension, so adding the \(\eta\)-parameter dimension preserves it in \(E^q\times E^2\). The low-rank part then determines the minimum six in (8).

If a closed affine cone \(X\) lies in a vector space \(V\), and \(S\subset V\) is a linear subspace through the origin, the affine dimension theorem gives

\[
\operatorname{codim}_V X
\ge\operatorname{codim}_S(X\cap S).
\tag{9}
\]

Indeed, every irreducible component of a cone contains the origin and therefore meets \(S\); applying the intersection dimension bound to a component of maximum dimension gives (9). Applying it to (8) proves

\[
\boxed{\qquad
\operatorname{codim}X_f\ge6
\quad\text{for every fixed }0\ne f.
\qquad}
\tag{10}
\]

The simultaneous variation of the quadrics in (5) is essential to this argument. A slice that holds a symplectic \(\omega\) fixed and varies only \(Q=t\omega\) has a whole bad fiber at \(t=0\), and does not yield (8).

## Polynomial parameter

Over \(\mathbb P(F)\), form the incidence

\[
\mathcal I=
\{([f],\beta,Q): (\beta,Q)\in X_f\}.
\]

It is closed, since the entries of (3) are polynomial in the quadric and coefficient coordinates and linear in the coefficients of \(f\). Equation (10) bounds each fiber over \([f]\), so

\[
\dim\mathcal I
\le\dim\bigl(E^q\times(E^2)^r\bigr)-6+(d-1).
\tag{11}
\]

Projection over the projective polynomial parameter is proper. Its image, the locus where some nonzero \(f\in F\) fails (1), is therefore closed and has codimension at least

\[
\boxed{\qquad 6-(d-1)=7-d>0.\qquad}
\tag{12}
\]

This proves the common nonempty open. Replacing \(\mathbb P(F)\) by a closed projective family of dimension \(e\) proves the extension in the statement.

## Fixed symplectic factor

Fix a symplectic \(\omega\in E^2\). The theorem gives a nonempty open of four-spaces \(L\subset E^2\) containing \(\omega\) such that, for generic \(\beta\),

\[
\boxed{\qquad
\omega^{s-1}Qh=\beta b
\quad\Longrightarrow\quad
(h,b)=t\bigl(\beta,\omega^{s-1}Q\bigr)
\qquad(0\ne Q\in L).
\qquad}
\tag{13}
\]

To obtain this, use four quadric variables and take

\[
F=x_1^{s-1}\operatorname{span}\{x_1,x_2,x_3,x_4\}.
\tag{14}
\]

This space has dimension four, including when \(s=1\). Its common good open meets the open where \(Q_1\) is symplectic. The rank condition is equivariant under \(\operatorname{GL}(W)\), which acts transitively on symplectic forms. Consequently the good fiber is nonempty for every fixed value \(Q_1=\omega\). The condition depends only on \(L=\langle\omega,Q_2,Q_3,Q_4\rangle\), and is unchanged by a basis change of this four-space fixing \(\omega\). It descends to the asserted nonempty open of pairs \((\beta,L)\). Fixing a generic \(L\) leaves one nonempty coefficient open that works for all its nonzero members.

If \(L\) need not contain \(\omega\), use five variables and the four-dimensional space \(x_0^{s-1}\langle x_1,x_2,x_3,x_4\rangle\). The same argument gives (13) for a generic four-space in the full Grassmannian.

The open in either version can be intersected with other nonempty quartet and coefficient opens. In particular (13) retains the same fixed symplectic factor and actual quadratic space used by the column construction.

## Power family and row tuple

Taking

\[
F=\operatorname{span}\{x_1^s,x_2^s,x_3^s,x_4^s\}
\]

shows that four generic symplectic powers \(D_i=Q_i^s\) have every nonzero linear combination injective on \(H_\beta^q\), for one generic full coefficient \(\beta\). The symplectic condition on each \(Q_i\) is a nonempty open and can be imposed simultaneously.

There is also a binary-pencil consequence when \(s\ge3\). Fix four distinct scalars \(t_i\). The four polynomials \((x+t_i y)^s\) are independent by their first four coefficients and the Vandermonde determinant. Apply the theorem to their four-dimensional span. For a generic actual pencil \((P,Q)\), every nonzero linear combination of the four powers \((P+t_iQ)^s\) has the same strong boundary alignment. This assertion does not require a theorem about all binary polynomials of degree \(s\).

For any of these four-multiplier families, a row-kernel tuple whose cohomology classes span one line has the form

\[
([h_1],\ldots,[h_4])=(t_1[h],\ldots,t_4[h]).
\]

Its row relation says \((\sum_i t_iD_i)[h]=0\). If the tuple is nonzero, the multiplier is a nonzero evaluation of a polynomial in the specified four-dimensional space. Equation (2) then gives \([h]=0\), a contradiction. Thus

\[
\boxed{\qquad
\text{Every nonzero actual row-kernel tuple has cohomological rank at least two.}
\qquad}
\tag{15}
\]

The argument does not exclude cancellations among two, three, or four independent cohomology classes. No collective four-term row injection, full four-column injection, or RC vanishing is claimed.
