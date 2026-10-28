# The projected coefficient as a positive hook combination

Date: 2026-10-28. Status: the uniform coefficient and integral identities below are proved; independent review pending. They do not prove invertibility of the actual coinvariant map.

The exact coefficient formula in [gaudin-coinvariant-map.md](gaudin-coinvariant-map.md) has a sparse Schur expansion: only hooks occur. The formula also keeps a useful scalar deformation of the inner projector. All statements concern the actual coefficient before its final Boolean product, complement, and outer primitive projection.

## Deformed coefficient

Let \(N=3p-1\), \(p\ge2\), and work modulo the positive symmetric parameter ideal,

\[
\mathcal C=\mathbb C[a_1,\ldots,a_N]/(e_1(a),\ldots,e_N(a)).
\]

For a scalar \(\tau\) away from the poles of the displayed expression, put

\[
h_\tau=
\sum_{j=0}^{p}
\frac{(-1)^j}{j!(\tau)_j}L^jf^jW_a^p.
\tag{1}
\]

The actual projected coefficient is \(h=h_{p+1}\). For an index set \(I\) of size \(p\), write \((h_\tau)_I\) for its Boolean coefficient. Let \(X=a_I\). The same direct expansion as in the cited note gives

\[
\frac{(h_\tau)_I}{p!}
=
Q_{p,\tau}(X)
=
\sum_{j=0}^{p}
\frac{j!}{(\tau)_j}
\sum_{\substack{K\subseteq I\\|K|=p-j}}
a_Kh_j(a_K).
\tag{2}
\]

Positive-degree complete functions of the empty alphabet are zero. For a monomial of total degree \(p\) with support of size \(\ell\), the only contributing subset in (2) is its support. Consequently

\[
\boxed{
Q_{p,\tau}(X)=
\sum_{\lambda\vdash p}
\frac{(p-\ell(\lambda))!}{(\tau)_{p-\ell(\lambda)}}m_\lambda(X).
}
\tag{3}
\]

This identity is in the selected-root symmetric functions, not in an unspecified quotient with the same dimension.

## Hook formula

The exact Schur expansion is

\[
\boxed{
Q_{p,\tau}(X)=
\frac1{(\tau)_{p-1}}
\sum_{k=0}^{p-1}
(p-k-1)!(\tau-1)_k\,
s_{(p-k,1^k)}(X).
}
\tag{4}
\]

In particular no non-hook partition occurs.

Here is a direct integral proof that also fixes every normalization. Initially suppose \(\tau>1\). The beta integral gives

\[
\frac{(p-\ell)!}{(\tau)_{p-\ell}}
=
(\tau-1)\int_0^1x^{p-\ell}(1-x)^{\tau-2}\,dx.
\]

The generating function for the monomial coefficients in (3) is therefore

\[
Q_{p,\tau}(X)
=
(\tau-1)[z^p]\int_0^1
x^p(1-x)^{\tau-2}
\prod_{u\in X}
\frac{1+\frac{1-x}{x}uz}{1-uz}\,dx.
\tag{5}
\]

Expanding numerator and denominator gives

\[
Q_{p,\tau}(X)=
\sum_{j=0}^{p}d_j e_j(X)h_{p-j}(X),
\qquad
d_j=
\frac{(\tau-1)(p-j)!\,\Gamma(\tau+j-1)}
{\Gamma(\tau+p)}.
\tag{6}
\]

For \(0<j<p\), the elementary Pieri identity is

\[
e_jh_{p-j}
=s_{(p-j+1,1^{j-1})}
+s_{(p-j,1^j)}.
\]

At \(j=0,p\), it has just the single hook that exists. Hence the coefficient of \(s_{(p-k,1^k)}\) in (6) is \(d_k+d_{k+1}\), including both endpoints. Simplifying gives

\[
d_k+d_{k+1}
=
\frac{(p-k-1)!(\tau-1)_k}{(\tau)_{p-1}},
\]

which proves (4). Both sides are rational functions of \(\tau\), so the identity extends to all values where (2) is defined, and by continuation to its removable singularities.

## Actual specialization

At the critical primitive value \(\tau=p+1\), formula (4) becomes

\[
\boxed{
h_I
=
\frac{2p^2p!}{(2p)!}
\sum_{k=0}^{p-1}
(p-k-1)!(p+k-1)!\,
s_{(p-k,1^k)}(a_I).
}
\tag{7}
\]

Every coefficient is strictly positive. Under the selected-root Grassmannian identification, the actual class inserted in the disjoint-incidence formula is thus an explicit positive combination of hook Schubert classes. The exact incidence operator and its outer primitive transfer are recorded separately in [gaudin-grassmannian-operator.md](gaudin-grassmannian-operator.md).

Two limits retain the meaning of the deformation:

\[
Q_{p,1}=h_p,\qquad
\lim_{\tau\to+\infty}Q_{p,\tau}=e_p.
\tag{8}
\]

The first follows either from (3) or from the vanishing of \((0)_k\) for \(k>0\). The second is the vertical-hook term of (4); all other coefficients tend to zero. Thus the unprojected coefficient and the complete-function coefficient sit on the same explicit hook family.

## Exact scope

The Schur positivity in (7) is a property of the inserted coefficient. The actual map still is

\[
\beta\longmapsto\pi_p\star(h\beta).
\]

Its Boolean row operators have the alternating parabolic eigenvalues proved in [gaudin-coinvariant-map.md](gaudin-coinvariant-map.md), and the finite current relations remain those in [gaudin-current-operator.md](gaudin-current-operator.md). Neither the integral in (5) nor positivity of the hook coefficients removes those operations. In particular the limit \(e_p\) in (8) gives the inherited singular unprojected map, so positivity of an individual Schur class is not an invertibility criterion here.

Formula (7) supplies a concrete coefficient for a potential Schur, current, or incidence argument. A compatible nondegenerate pairing for the full corrected map, or a determinant theorem for the entire hook combination, is still missing. No finite physical instance, numerical rank, parameter enumeration, result-record edit, or repository commit is used.
