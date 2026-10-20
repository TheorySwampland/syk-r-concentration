# Monomial degeneration reconstructs every parity and correction degree

Date: 2026-10-20.

Status: new analytic deduction, with a complete elementary argument below. No independent review is claimed. This proves an abstract reconstruction lemma; its use in the RC argument still requires actual principal division and the appropriate projected-coefficient injection.

## Result

Let \(U\) be a complex vector space of dimension \(u\), let \(r,t\ge1\), and assume \(u\ge3r+t\). Suppose

\[
K\subset\Lambda^rU,\qquad
c=\operatorname{codim}K
< B_{r,t}(u):=\binom{u-2r-t}{r}.
\tag{1}
\]

If a linear map

\[
F:K\longrightarrow\Lambda^{r+t}U
\]

satisfies

\[
\eta F(\theta)=(-1)^r\theta F(\eta)
\qquad(\eta,\theta\in K),
\tag{2}
\]

then there is a unique \(a\in\Lambda^tU\) such that

\[
F(\eta)=\eta a
\qquad(\eta\in K).
\tag{3}
\]

Thus the lemma treats even compatibility and odd anticompatibility at once, for every correction degree \(t\). The compatibility sign depends only on \(r\). The argument does not require an individual \(\omega\in K\) with an injection or exactness property.

## Monomial reconstruction

First suppose that \(K\) is spanned by a family \(\mathcal F\) of degree-\(r\) basis monomials. Write \(e_I\) for the increasing product indexed by an \(r\)-subset \(I\) of \(\{1,\ldots,u\}\). Exactly \(c\) of the \(r\)-subsets are absent from \(\mathcal F\).

Fix \(I\in\mathcal F\), and expand

\[
F(e_I)=\sum_{|J|=r+t}b_{I,J}e_J.
\]

Suppose \(J\) does not contain \(I\), and choose \(x\in I\setminus J\). There are

\[
\binom{u-r-t-1}{r}
\ge \binom{u-2r-t}{r}
>c
\tag{4}
\]

\(r\)-subsets disjoint from \(J\cup\{x\}\). Hence at least one such set \(L\) belongs to \(\mathcal F\). In the compatibility identity between \(e_L\) and \(e_I\), take the coefficient of \(e_{L\cup J}\).

The product \(e_LF(e_I)\) contributes precisely \(\pm b_{I,J}\): because \(L\cap J=\varnothing\), the only monomial in \(F(e_I)\) that can produce this output support is \(J\). The product \(e_IF(e_L)\) contributes zero, because every nonzero monomial in it contains \(x\), whereas \(x\notin L\cup J\). It follows that \(b_{I,J}=0\).

Consequently

\[
F(e_I)=e_Ia_I,
\qquad
a_I\in\Lambda^t\bigl(\operatorname{span}\{e_j:j\notin I\}\bigr).
\tag{5}
\]

The choice of \(a_I\) in the exterior power of this coordinate complement is unique.

Fix a \(t\)-subset \(T\). Consider the graph whose vertices are the sets \(I\in\mathcal F\) disjoint from \(T\), with an edge between disjoint sets. This graph is nonempty: the number of all \(r\)-subsets disjoint from \(T\) is \(\binom{u-t}{r}>c\).

Moreover any two vertices \(I,L\) have a common neighbor. Indeed there are at least

\[
\binom{u-|I\cup L\cup T|}{r}
\ge\binom{u-2r-t}{r}
>c
\tag{6}
\]

\(r\)-subsets disjoint from \(I\cup L\cup T\), and at least one, say \(M\), is present. Thus the graph is connected, with diameter at most two.

For any disjoint \(I,L\in\mathcal F\), equation (2) and (5) give

\[
e_Ie_L(a_L-a_I)=0.
\tag{7}
\]

Here the parity signs cancel because \(e_Le_I=(-1)^re_Ie_L\); neither correction form is moved past another factor. For \(T\) disjoint from \(I\cup L\), equation (7) says that the \(e_T\)-coefficients of \(a_I\) and \(a_L\) agree. Connectivity now shows that, for each \(T\), the \(e_T\)-coefficient of \(a_I\) has a single value \(a_T\) over all \(I\in\mathcal F\) disjoint from \(T\). Define

\[
a=\sum_{|T|=t}a_Te_T.
\]

For every \(I\in\mathcal F\), each monomial of \(a-a_I\) meets \(I\), so \(e_I(a-a_I)=0\). Equation (3) follows on a basis of \(K\), hence on all of \(K\).

## Degeneration of an arbitrary space

Put \(d=\dim K\), and let \(S\) be the tautological rank-\(d\) bundle on \(\operatorname{Gr}(d,\Lambda^rU)\). Compatibility is the kernel condition for a regular bundle map

\[
\begin{cases}
\operatorname{Hom}(S,\Lambda^{r+t}U)
\longrightarrow
\operatorname{Hom}(\Lambda^2S,\Lambda^{2r+t}U),
&r\ \text{even},\\[2mm]
\operatorname{Hom}(S,\Lambda^{r+t}U)
\longrightarrow
\operatorname{Hom}(\operatorname{Sym}^2S,\Lambda^{2r+t}U),
&r\ \text{odd}.
\end{cases}
\tag{8}
\]

The maps send \(F\) to \((\eta,\theta)\mapsto\eta F(\theta)-(-1)^r\theta F(\eta)\). Thus the dimension of the space \(Z_K\) of compatible \(F\) is upper semicontinuous in \(K\): it is the nullity of a matrix whose entries are regular in a local frame of \(S\).

Choose a basis of \(U\) and integer weights such that all degree-\(r\) monomial weights are distinct; distinct sufficiently separated powers of two suffice. The diagonal one-parameter subgroup with these weights degenerates \(K\) to a monomial subspace \(K_0\) of the same dimension. To see this directly, row-reduce a basis of \(K\) in the ordered monomial basis, and take the leading monomial of each row. Distinct pivots give the required basis of the limiting subspace.

For a nonzero degeneration parameter \(z\), the transformed subspace \(K(z)\) is a linear change of coordinates of \(K\), so

\[
\dim Z_{K(z)}=\dim Z_K.
\]

The monomial proof gives \(\dim Z_{K_0}=\binom ut\), once injectivity of \(a\mapsto(\eta\mapsto\eta a)\) is noted below. Upper semicontinuity therefore yields

\[
\dim Z_K\le\binom ut.
\tag{9}
\]

On the other hand, every \(a\in\Lambda^tU\) always supplies a compatible map \(\eta\mapsto\eta a\). The resulting linear map from \(\Lambda^tU\) to \(Z_K\) is injective. Indeed every nonzero \(t\)-form \(a\) has multiplication rank at least \(\binom{u-t}{r}\) on \(\Lambda^rU\). To prove this elementary bound, choose a nonzero coefficient of \(a\) on a basis \(t\)-subset \(T\); restrict inputs to the coordinate complement of \(T\), and project outputs onto monomials containing \(T\). The resulting map is a nonzero scalar times the inclusion \(e_I\mapsto e_Ie_T\), and is injective on the \(\binom{u-t}{r}\)-dimensional input space.

If a nonzero \(a\) annihilated all of \(K\), then

\[
K\subset
\ker\bigl(-\wedge a:\Lambda^rU\longrightarrow\Lambda^{r+t}U\bigr),
\]

whose codimension is at least \(\binom{u-t}{r}\). This contradicts

\[
c<\binom{u-2r-t}{r}\le\binom{u-t}{r}.
\tag{10}
\]

Hence the natural multiplier subspace of \(Z_K\) has dimension \(\binom ut\). Together with (9), this proves that it is all of \(Z_K\), and proves uniqueness in (3).

## First correction threshold

Take \(t=1\), and abbreviate \(B_r(u)=B_{r,1}(u)\).

In the primary-wall notation from [the higher-star route](higher-star-route.md), set

\[
u=n-q+1+r,\qquad
R=\binom{u-q-1}{r}.
\]

Whenever \(q\ge2r\),

\[
R\le\binom{u-2r-1}{r}=B_r(u).
\tag{11}
\]

Thus the desired hypothesis \(\operatorname{codim}K<R\) implies the reconstruction lemma for either parity, provided \(u\ge3r+1\). The latter holds automatically at \(n\ge3q+2\) in this range.

For \(r=4,q=11,n=35\), the quotient dimension is \(u=29\), and the two bounds are

\[
R=\binom{17}{4}=2380,
\qquad
B_4(29)=\binom{20}{4}=4845.
\tag{12}
\]

Therefore every compatible map on an \(r=4\) star of codimension below \(2380\) is multiplication by one vector. This resolves the abstract even-star reconstruction step for that parameter. The numerical bound alone does not prove the full action-rank theorem: the actual primitive construction must yield the literal compatibility (2), which in the established approach requires degree-nine injection for the projected degree-eleven coefficient on the \(29\)-dimensional quotient.

If that injection and the other stated coefficient-open conditions are supplied, the remaining division, divisor-extension, and final literal-rank steps in the higher-star argument give action rank at least \(2380\). The corresponding raw square-wall-corank threshold is then \(35+2380=2415\). These are conditional consequences of the supplied coefficient input, rather than an assertion of a new RC witness.

## Higher correction threshold

Suppose a higher-layer construction produces actual compatible primitives

\[
F_A:K_A\longrightarrow\Lambda^{r+t}(W/A)
\]

on \(r\)-stars, and put \(u=\dim(W/A)\). The abstract result above reconstructs each primitive as

\[
F_A(\eta)=\eta a_A,\qquad a_A\in\Lambda^t(W/A),
\]

whenever \(\operatorname{codim}K_A<\binom{u-2r-t}{r}\). If the intended final literal-rank threshold is

\[
R_t=\binom{u-q-t}{r},
\]

then \(q\ge2r\) implies \(R_t\le B_{r,t}(u)\), so the desired hypothesis \(\operatorname{codim}K_A<R_t\) suffices for reconstruction. The same elementary multiplier-rank bound used in (10) also rules out any nonzero pole residue \(a_0\in\Lambda^t(W/A)\) annihilating all of a special-fiber \(K_0\), provided its codimension is below \(R_t\).

This isolates the remaining requirements of a higher-layer application: actual principal division with its incoming ambiguity, a coefficient injection yielding literal compatibility in degree \(2r+t\), and the passage from the reconstructed quotient forms to one global correction form. The abstract reconstruction itself introduces no restriction on the parity of either \(r\) or \(t\).
