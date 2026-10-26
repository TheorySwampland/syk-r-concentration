# A moving radical for arbitrary coefficient orderings

Date: 2026-10-27. Author: Lacia.

## Status

This note extends the increasing-weight obstruction to arbitrary coefficient weights, including ties. The source blocks separate into intervals determined by successive strict prefix maxima of those weights. Each such interval has a moving radical whenever its terminal source degree reaches the selected coefficient degree.

For the full source, the candidate leading determinant face vanishes whenever the first index attaining the largest coefficient weight is at least two. For distinct weights, the only patterns not excluded select either the primitive coefficient on the entire source, or coefficient index zero on the bottom block and index one on all remaining blocks. Ties allow sums of coefficient layers in these two patterns and can retain a larger part of the original problem.

These are obstructions to the candidate extremal face, not proofs that the full determinant vanishes. Lower weight terms remain available. The unit entry was reread in full; no finite exterior instance, enumeration, or numerical rank calculation is used.

## Setup

Retain the notation of [secondary-schur-filtration-obstruction.md](secondary-schur-filtration-obstruction.md):

\[
q=2p+5,\qquad N=6p+12,\qquad H=L^p,
\qquad
S_a=\bigoplus_{b=1}^{a}P^{2b+1},
\qquad
\iota_bu=L^{p-b}u.
\tag{1}
\]

Put \(S=S_p\), and write

\[
\delta_j=L^j\theta_j,\qquad
\theta_j\in P^{d_j},\qquad
d_j=q-2j,\qquad 0\le j\le p-1.
\tag{2}
\]

All forms use the actual inverse of
\(L^p:E^{2p+6}\to E^{4p+6}\).
For two coefficients, \(b_{\delta,\gamma}=b_{\delta+\gamma}-b_\delta-b_\gamma\) denotes the full mixed term.

The exact support result from the cited note says that a coefficient pair with indices \(j,k\) can occur between source blocks \(a\le b\) only when

\[
\min(j,k)<a,\qquad \max(j,k)<b.
\tag{3}
\]

We also use the literal radical \(S_j\subseteq\operatorname{rad}b_{\delta_j}\) of a coefficient divisible by \(L^j\).

## Prefix maximum

Choose arbitrary nonnegative integer weights
\(w_0,\ldots,w_{p-1}\), with no assumption that they increase with the coefficient index. Set

\[
\eta(t)=\sum_{j=0}^{p-1}t^{w_j}\delta_j,\qquad
h_a=\max_{0\le j<a}w_j,\qquad
j(a)=\min\{j<a:w_j=h_a\}.
\tag{4}
\]

By (3), the degree of source block \((a,b)\) is at most \(h_a+h_b\). Rescaling source block \(a\) by \(t^{-h_a}\) therefore gives a finite limit \(C_w\) as \(t\to\infty\).

The selected first index \(j(a)\) is constant on intervals. Call an index \(j\) a record when \(w_j>w_k\) for every \(k<j\), including \(j=0\). If \(j'\) is the next record, set \(e_j=j'\); for the final record set \(e_j=p\). The source interval assigned to record \(j\) is

\[
G_j=\bigoplus_{a=j+1}^{e_j}P^{2a+1},
\qquad
S=\bigoplus_{j\ {\rm record}}G_j.
\tag{5}
\]

For each record, combine the tied coefficient layers inside its interval:

\[
\Delta_j
=\sum_{\substack{j\le k<e_j\\w_k=w_j}}\delta_k
=L^j\zeta_j,\qquad
\zeta_j
=\theta_j+
\sum_{\substack{j<k<e_j\\w_k=w_j}}L^{k-j}\theta_k.
\tag{5a}
\]

The odd form \(\zeta_j\) has degree \(d_j\), and its primitive component is \(\theta_j\). For distinct weights, \(\Delta_j=\delta_j\).

The limiting form is exactly

\[
\boxed{
C_w|_{G_j\times G_k}
=
\begin{cases}
b_{\Delta_j}|_{G_j\times G_j},&j=k,\\
b_{\Delta_j,\Delta_k}|_{G_j\times G_k},&j\ne k.
\end{cases}}
\tag{6}
\]

Indeed, the support bound assigns one coefficient occurrence to each source slot, with its index below that slot's block index. Equality in both weight bounds forces the two prefix-maximum weights. When the source intervals coincide, the surviving terms sum to the pure square of their grouped coefficient; when they differ, the sum is the full mixed term.

A later occurrence of the same weight \(w_j\) at an index at least \(e_j\) does not affect this formula. In a pair with an earlier source interval, that index violates the maximum condition in (3); in a pair with a later source interval, both selected coefficient indices would be at least the source index in \(G_j\), violating the minimum condition. Thus the truncation in (5a) retains every surviving term.

Consequently the candidate highest determinant degree and its coefficient are

\[
D_w=2\sum_{a=1}^{p}(\dim P^{2a+1})h_a,
\qquad
[t^{D_w}]\det b_{\eta(t)}=\det C_w.
\tag{7}
\]

## Radical on a record interval

**Theorem.** Let \(j\) be a record, and put \(e=e_j\). If

\[
\boxed{j+e\ge p+2,}
\tag{8}
\]

then the entire limiting matrix \(C_w\) has a radical supported in \(G_j\). If \(\theta_j\ne0\), its dimension is at least

\[
\boxed{
\binom{N-2d_j}{k}-\binom{N-2d_j}{k-2}>0,
\qquad
k=2(e+j-p-2).
}
\tag{9}
\]

If \(\theta_j=0\), the first primitive block \(P^{2j+3}\) of \(G_j\) is radical; if the entire \(\Delta_j\) vanishes, all of \(G_j\) is radical.

Assume \(\theta_j\ne0\). For \(\xi\in E^k\), form the actual source lift

\[
c(\xi)=L^{p-e}\zeta_j\xi,
\qquad
c_G(\xi)=\operatorname{pr}_{G_j}c(\xi).
\tag{10}
\]

Its degree is \(2p+1\), and it belongs to \(S_e\), modulo the discarded \(L^pW\) direction. The difference \(c-c_G\) belongs to \(S_j\). The key identity is literal:
\(\Delta_jc=L^{j+p-e}\zeta_j^2\xi=0\).

We show that \(C_w(c_G,v)=0\) for every source vector \(v\).

If \(v\in G_j\), equation (6) uses \(b_{\Delta_j}\), which kills \(c\) because \(\Delta_jc=0\). It also kills \(c-c_G\in S_j\) by the literal radical property.

Suppose \(v=\iota_bv_b\) belongs to an earlier record interval with selected index \(\ell<j\). Then \(b\le j\), so the actual central inverse can be applied directly to

\[
\Delta_jv=L^{p+j-b}\zeta_jv_b,
\qquad
(L^p)^{-1}(\Delta_jv)=L^{j-b}\zeta_jv_b.
\tag{11}
\]

One mixed term vanishes because \(\Delta_jc=0\). The other contains \(\zeta_j\) from \(c\) and a second copy from (11), so it also vanishes. Replacing \(c\) by \(c_G\) leaves this pairing unchanged: for the discarded component in source blocks at most \(j\), every coefficient index from \(\Delta_j\) is at least both source indices, contradicting the maximum condition in (3).

Finally, suppose \(v\) belongs to a later record interval, with selected index \(\ell>j\). Such an index satisfies \(\ell\ge e\). By self-adjointness, the central inverse in the remaining mixed term can be applied instead to

\[
\Delta_\ell c=L^{p+\ell-e}\zeta_\ell\zeta_j\xi,
\qquad
(L^p)^{-1}(\Delta_\ell c)
=L^{\ell-e}\zeta_\ell\zeta_j\xi.
\tag{12}
\]

Pairing this with \(\Delta_jv\) again gives \(\zeta_j^2=0\). The discarded component \(c-c_G\in S_j\) contributes zero by the minimum condition in (3), since every coefficient index in either \(\Delta_j\) or \(\Delta_\ell\) is at least its source index. This proves that the image of (10) is radical in the whole limiting form.

Its projection onto the terminal block \(P^{2e+1}\) is
\(\xi\mapsto\pi_{\rm prim}(\zeta_j\xi)=\pi_{\rm prim}(\theta_j\xi)\), because all other terms in \(\zeta_j\) are divisible by \(L\).
This map is nonzero for every nonzero \(\theta_j\). More quantitatively, at the highest coefficient \(x_1\cdots x_{d_j}\), multiplication embeds the primitive \(k\)-forms on the complementary symplectic space into \(P^{2e+1}\). A generic group translate and a dominant one-parameter degeneration send every nonzero coefficient to this highest line; rank cannot increase in the limit. The terminal projection therefore has rank at least (9), proving the theorem.

All primitive degrees in (9) are admissible: \(d_j+k=2e+1\le2p+1\), and \(k\le2j-4<(N-2d_j)/2\). The convention for \(k=0\) is \(\binom M{-2}=0\).

If \(\theta_j=0\), every coefficient index in \(\Delta_j\) is at least \(j+1\). Its pure form therefore kills the first source block \(a=j+1\). Against an earlier interval, all indices in \(\Delta_j\) are at least both source indices, violating the maximum support condition. Against a later interval, both coefficient indices are at least \(a\), violating the minimum support condition. This proves the remaining case of the theorem.

Radicals constructed for different record intervals have disjoint supports. Thus the bounds (9) add over every record satisfying (8), provided the corresponding coefficients are nonzero.

## Classification of the remaining leading forms

Let \(j_*\) be the first index attaining the largest weight. It is the final record, so its terminal source index is \(e_{j_*}=p\). The preceding theorem gives

\[
\boxed{
j_*\ge2
\quad\Longrightarrow\quad
\det C_w=0,
\qquad
\deg_t\det b_{\eta(t)}<D_w
}
\tag{13}
\]

whenever the determinant is nonzero. The vanishing of the coefficient at \(D_w\) is unconditional, including when some \(\theta_j\) vanish.

There are exactly two patterns not excluded by this record-kernel argument.

* If \(j_*=0\), there is a single record interval \(G_0=S\), and
    \(C_w=b_{\Delta_0}|_S\), where \(\Delta_0=\sum_{w_j=w_0}L^j\theta_j\). For distinct weights this is the full primitive-only determinant; ties can retain a larger coefficient family with primitive component \(\theta_0\).
* If \(j_*=1\), the only records are \(0,1\). Write
    \(U=P^3\), \(R=\bigoplus_{a=2}^{p}P^{2a+1}\), and
    \(\Delta_1=\sum_{w_j=w_1}L^j\theta_j=L\zeta_1\). Then

    \[
    \boxed{
    C_w=
    \begin{pmatrix}
    b_{\theta_0}|_U&
    b_{\theta_0,\Delta_1}|_{U\times R}\\
    b_{\theta_0,\Delta_1}|_{R\times U}&
    b_{\Delta_1}|_R
    \end{pmatrix}.
    }
    \tag{14}
    \]

The second pattern is available when \(p\ge2\). Its odd factor \(\zeta_1\) has degree \(q-2=2p+3\), which is two above the largest primitive source degree \(2p+1\). Therefore the wedge-kernel mechanism in (8) does not apply to this final interval. For distinct weights, \(\zeta_1=\theta_1\) is primitive; ties permit additional Lefschetz components.

For generic \(\theta_0\) and \(p\ge2\), its bottom block is invertible by [secondary-decomposable-pencil-rank.md](secondary-decomposable-pencil-rank.md). In that case the remaining problem for (14) is the actual Schur complement

\[
b_{\Delta_1}|_R
-
\bigl(b_{\theta_0,\Delta_1}|_{R\times U}\bigr)
\bigl(b_{\theta_0}|_U\bigr)^{-1}
\bigl(b_{\theta_0,\Delta_1}|_{U\times R}\bigr).
\tag{15}
\]

No nondegeneracy claim is made for (15). In particular, an absence of the displayed wedge kernel is a necessary distinction from the obstructed intervals, not a proof that this Schur complement is invertible.

## Scope

Arbitrary coefficient weights do not remove the moving-kernel obstruction by themselves. If the largest weight is first attained at index at least two, the candidate extremal determinant face vanishes. With distinct weights, the two remaining faces reduce to the primitive-only full problem and the two-group form (14) with \(\Delta_1=L\theta_1\). Ties allow larger coefficient subfamilies in the same two patterns.

The result does not control the next nonzero determinant term after this loss. Such terms retain additional coefficients and may remove the moving radical. In particular, assigning the same weight to every coefficient preserves the full original form and supplies no simplification. The full secondary determinant and the original RC conclusion remain unresolved.
