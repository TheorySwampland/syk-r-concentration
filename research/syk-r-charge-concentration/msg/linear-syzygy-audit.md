# Linear syzygy audit

Status: independently checked; the proposed theorem is correct over \(\mathbb C\). This audit concerns linear dependence on the form \(C\), and does not assert a classification of higher polynomial syzygies.

## Statement

Let \(V\) have dimension \(N\), let \(q\geq 1\) be odd, and let \(p\geq 0\) satisfy \(N>p+q\). If a linear map

\[
T:\Lambda^q V\longrightarrow\Lambda^p V
\]

satisfies \(C\wedge T(C)=0\) for every \(C\in\Lambda^q V\), then there is a unique \(\beta\in\Lambda^{p-q}V\) such that

\[
T(C)=C\wedge\beta.
\]

When \(p<q\), this means \(T=0\). Conversely, every map of the displayed form satisfies the identity.

## Proof

Fix a basis \(e_1,\ldots,e_N\) and use \(e_I\) for its increasing exterior monomial associated with a subset \(I\). Polarizing the assumed identity gives

\[
e_I\wedge T(e_J)+e_J\wedge T(e_I)=0
\tag{1}
\]

for all \(q\)-element subsets \(I,J\).

Suppose the coefficient of \(e_K\) in \(T(e_I)\) is nonzero, where \(|K|=p\). If some \(i\in I\) is absent from \(K\), then the hypothesis \(N\geq p+q+1\) allows a \(q\)-element subset \(J\) disjoint from \(K\cup\{i\}\). The monomial \(e_{J\cup K}\) does not contain \(i\), so its coefficient in \(e_I\wedge T(e_J)\) is zero. Its coefficient in \(e_J\wedge T(e_I)\) equals the coefficient of \(e_K\) in \(T(e_I)\), up to a nonzero sign: among the degree-\(p\) monomials disjoint from \(J\), only \(K\) has union \(J\cup K\). Equation (1) is a contradiction. Thus every monomial in \(T(e_I)\) contains \(I\).

If \(p<q\), no such monomial exists, so \(T=0\). Otherwise set \(r=p-q\). There is a unique expansion

\[
T(e_I)=e_I\wedge\beta_I,
\qquad
\beta_I=\sum_{\substack{|R|=r\\R\cap I=\varnothing}}b_{I,R}e_R.
\tag{2}
\]

Uniqueness in (2) holds because the monomials of \(\beta_I\) avoid \(I\); the wedge signs are absorbed into the coefficients \(b_{I,R}\).

For disjoint \(I,J\), substituting (2) into (1) and using oddness of \(q\) gives

\[
e_I\wedge e_J\wedge(\beta_J-\beta_I)=0.
\tag{3}
\]

Hence \(b_{I,R}=b_{J,R}\) whenever \(R\) avoids \(I\cup J\). Fix \(R\). The remaining ground set has size

\[
n=N-r=N-p+q\geq 2q+1.
\]

Consider its \(q\)-element subsets. Any two such subsets can be joined by successive replacements of one element. If \(I\) and \(I'\) differ by one element, their union has size \(q+1\), so a \(q\)-element subset \(J\) exists outside \(I\cup I'\). Equation (3) gives

\[
b_{I,R}=b_{J,R}=b_{I',R}.
\]

Thus \(b_{I,R}\) is independent of \(I\) among the subsets avoiding \(R\). Call this coefficient \(b_R\) and set \(\beta=\sum_{|R|=r}b_Re_R\). Equations (2) then give \(T(e_I)=e_I\wedge\beta\) for every \(I\), hence the claim by linearity.

For uniqueness, any coefficient of \(e_R\) in a candidate difference \(\beta\) can be isolated by wedging with an \(e_I\) disjoint from \(R\); such an \(I\) exists under the stated bound. Finally, oddness of \(q\) implies \(C\wedge C=0\) over \(\mathbb C\), proving the converse.

## Boundary and scope

* The proof is valid for \(q=1\), \(p=0\), and \(p=q\) without changes. For \(p<q\), it terminates before introducing a negative exterior degree.
* The coefficient-isolation step does not require \(I\cap J=\varnothing\). Only the later comparison of \(\beta_I\) and \(\beta_J\) uses disjointness.
* No ordering-dependent sign is omitted: the definition in (2) incorporates the monomial signs, and \(e_J\wedge e_I=-e_I\wedge e_J\) because \(q\) is odd.
* The conclusion holds over every field of characteristic other than two, assuming the identity for every \(C\). No infinite-field argument is needed in this proof.
* The strict dimension inequality cannot be relaxed uniformly. For any odd \(q\geq3\), put \(p=q\) and \(N=2q\). Partition the \(q\)-element subsets into complementary pairs \(\{I,I^c\}\), choose scalars \(\lambda_I=\lambda_{I^c}\) that differ between two pairs, and define \(T(e_I)=\lambda_I e_I\). In \(C\wedge T(C)\), only complementary pairs contribute, and each pair contributes a multiple of \(\lambda_{I^c}-\lambda_I=0\). Thus the identity holds, while \(T\) is not scalar multiplication and therefore cannot equal \(C\mapsto C\wedge\beta\) with \(\beta\in\Lambda^0V\).
* The boundary counterexample does not claim sharpness for every individual \((p,q)\), especially \(q=1\).

No computational check is needed to support the result: every step above is coefficientwise and the counterexample is exact.
