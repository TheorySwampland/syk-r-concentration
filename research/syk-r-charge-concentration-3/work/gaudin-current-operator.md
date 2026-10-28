# The actual critical map as a current-algebra operator

Date: 2026-10-28. Status: the local-Weyl-module identification and the exact operator formulas below are proved; independent review pending. No theorem establishing invertibility of this particular operator in every grade has been obtained. The determinant scalar and RC remain unresolved.

The constant-block reduction in [gaudin-covariant-shift.md](gaudin-covariant-shift.md) places the entire unresolved determinant in a single graded map. This note identifies that actual map inside a standard current-algebra module and gives a closed formula for its coefficient. Both primitive projections and the Boolean complement operation are retained.

## Current module

Let \(p\ge2\), \(N=3p-1\), and put

\[
\mathcal C=\mathbb C[a_1,\ldots,a_N]/(e_1(a),\ldots,e_N(a)),
\qquad
\mathcal H=(\mathcal C\otimes T_N)^{S_N},
\qquad
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2).
\]

Write \(\mathcal H_k\) for Boolean degree \(k\); parameter degree is a separate grading. Define

\[
E_m=\sum_i a_i^m z_i,\qquad
F_m=\sum_i a_i^m f_i,\qquad
H_m=\sum_i a_i^m(1-2z_if_i),\qquad m\ge0.
\tag{1}
\]

Here \(E_m\) acts by Boolean multiplication and \(f_i\) deletes \(z_i\). Thus

\[
[F_r,E_s]=H_{r+s},\qquad
[H_r,E_s]=-2E_{r+s},\qquad
[H_r,F_s]=2F_{r+s}.
\]

These are the \(\mathfrak{sl}_2[t]\) relations, with \(e\otimes t^m\mapsto F_m\), \(f\otimes t^m\mapsto E_m\), and \(h\otimes t^m\mapsto H_m\). Every operator descends to \(\mathcal C\) and preserves the diagonal invariant space.

For the vacuum \(\Omega=1\),

\[
F_m\Omega=0,\qquad H_0\Omega=N\Omega,\qquad
H_m\Omega=0\quad(m>0).
\tag{2}
\]

The last equality uses the vanishing of positive symmetric power sums in \(\mathcal C\).

There is an exact identification

\[
\boxed{\mathcal H\simeq W_{\mathrm{loc}}(N\omega_1).}
\tag{3}
\]

The input is [Feigin–Loktev, *Multi-dimensional Weyl modules and symmetric functions*, Theorem 4](https://arxiv.org/pdf/math/0212001): their symmetric-power model, with coefficient algebra \(\mathbb C[t]\) and all evaluation points at zero, is the invariant tensor model above modulo the positive symmetric parameter ideal. In characteristic zero, invariants commute with this quotient. This identifies the operators in (1), rather than only the graded dimension.

A standard current basis is

\[
E_{i_1}\cdots E_{i_k}\Omega,\qquad
0\le i_1\le\cdots\le i_k\le N-k.
\tag{4}
\]

This is the \(\mathfrak{sl}_2\) specialization of [Chari–Loktev, *Weyl, Demazure and fusion modules for the current algebra of \(\mathfrak{sl}_{r+1}\)*, Definition 2.1.2 and Theorem 2.1.3](https://arxiv.org/pdf/math/0502165). Its parameter-degree character is \(\begin{bmatrix}N\\k\end{bmatrix}_q\). The cited basis theorem does not assert invertibility of the operator derived below.

## Exact lowering formula

For a polynomial \(P\) in formal commuting variables \(E_0,E_1,\ldots\), evaluated as multiplication currents on \(\Omega\), the current relations give

\[
\boxed{
F_0P(E)\Omega
=
\left(
N\partial_{E_0}
-
\sum_{r,s\ge0}E_{r+s}
\partial_{E_r}\partial_{E_s}
\right)P(E)\Omega.
}
\tag{5}
\]

Indeed, commuting \(F_0\) across each factor produces \(H_r\); moving \(H_r\) to the right produces \(-2E_{r+s}\) for every unordered pair of factors. Its vacuum value is zero unless \(r=0\), in which case it is \(N\). The ordered second derivative in (5) records the pair factor exactly.

For polynomials in positive currents alone, define

\[
\mathcal J=\sum_{r,s\ge1}
E_{r+s}\partial_{E_r}\partial_{E_s}.
\]

It preserves the positive-current polynomial ring. Consequently

\[
F_0^jE_1^p\Omega=(-1)^j\mathcal J^jE_1^p\Omega.
\]

An exact merge formula is

\[
\boxed{
\mathcal J^jE_1^p
=j!\,p!\!
\sum_{\substack{m_b\ge0\\
\sum b m_b=p\\
\sum m_b=p-j}}
\frac{\prod_{b\ge1}E_b^{m_b}}{\prod_{b\ge1}m_b!}.
}
\tag{6}
\]

One proof labels the initial \(p\) factors. The final blocks form a set partition. A block of size \(b\) has \(b!(b-1)!\) ordered binary-merge histories. Interleaving the \(j\) merges of the different blocks gives \(j!/\prod_b((b-1)!)^{m_b}\); choosing the set partition gives \(p!/\prod_b((b!)^{m_b}m_b!)\). Multiplying yields the coefficient in (6). This is a symbolic identity for every \(p,j\); no finite-site computation is involved.

## The actual projected coefficient

At \(N=3p-1\), the primitive projector on Boolean degree \(p\) is

\[
\pi_p=\sum_{j=0}^{p}\frac{(-1)^j}{j!(p+1)_j}E_0^jF_0^j.
\]

Therefore the actual coefficient \(h=\pi_pE_1^p\Omega\), after passage to coinvariants, is the following current polynomial:

\[
\boxed{
h=\mathscr H_p(E)\Omega,\qquad
\mathscr H_p(E)
=
p!\sum_{\lambda\vdash p}
\frac{
E_0^{p-\ell(\lambda)}
\prod_{b\ge1}E_b^{m_b(\lambda)}
}{
(p+1)_{p-\ell(\lambda)}
\prod_{b\ge1}m_b(\lambda)!
}.
}
\tag{7}
\]

Formula (7) follows by inserting (6) into the projector. Since the \(E_m\) are multiplication operators and \(\Omega=1\), it also gives the literal multiplication operator by \(h\) on the invariant Boolean algebra. It is not merely an equality of two vectors in an unrelated realization.

Every summand has Boolean degree \(p\) and parameter degree \(p\). The coefficients displayed in (7) are positive real numbers. That positivity alone has no rank consequence: the finite current relations and the final primitive projection still act on the products.

For later straightening it is useful to retain a formal identity. Put \(E(t)=\sum_{m\ge0}E_mt^m\). Then, in the free commuting-current polynomial ring,

\[
\boxed{
E_0^p\mathscr H_p(E)
=
\frac{(p!)^2}{(2p)!}[t^p]E(t)^{2p}.
}
\tag{8}
\]

The coefficient of a partition \(\lambda\) on the right is
\((p!)^2E_0^{2p-\ell(\lambda)}\prod_bE_b^{m_b}/((2p-\ell(\lambda))!\prod_bm_b!)\),
which is precisely the coefficient on the left.

In the coinvariant Boolean model one has the exact relations

\[
[t^s]E(t)^k
=
k!\sum_{|I|=k}z_Ih_s(a_I)
=
(-1)^s k!\sum_{|I|=k}z_Ie_s(a_{I^c})
=0
\quad\text{if }s>N-k.
\tag{9}
\]

The middle equality follows from
\(\prod_i(1-a_it)=1\) in \(\mathcal C[t]\). In particular the right side of (8) is zero, because \(k=2p,s=p\) and \(N-k=p-1\). This is the exact finite-current straightening relation behind \(E_0^ph=0\); division by the nilpotent \(E_0\) is not permitted.

## The full shifted map

The actual constant-block map is

\[
\overline A_h:\mathcal H_{p-1}\longrightarrow
\ker(F_0:\mathcal H_p\to\mathcal H_{p-1}),
\qquad
\beta\longmapsto\pi_p\star(h\beta).
\tag{10}
\]

On Boolean degree \(2p-1\), there is the exact identity

\[
\boxed{
\pi_p\star=
\frac{(-1)^p}{(p-1)!}\pi_pF_0^{p-1}.
}
\tag{11}
\]

To prove it, use the ordinary Lefschetz decomposition. A summand with primitive degree \(k<p\) lands in \(E_0^{p-k}P_k\) after either operation and is killed by \(\pi_p\). On \(E_0^{p-1}v\), \(v\in P_p\), one has
\(\star E_0^{p-1}v=(-1)^p(p-1)!v\) and
\(F_0^{p-1}E_0^{p-1}v=((p-1)!)^2v\). These are all possible primitive degrees in Boolean degree \(2p-1\), proving (11).

Combining (7), (10), and (11) gives the full actual operator:

\[
\boxed{
\overline A_h(\beta)
=
\frac{(-1)^p}{(p-1)!}
\pi_pF_0^{p-1}
\bigl(\mathscr H_p(E)\beta\bigr).
}
\tag{12}
\]

This formula retains both primitive projections: the first is explicitly expanded inside \(\mathscr H_p\), and the second remains at the end of (12). It also retains the exact effect of complementation through (11). No ordinary current-module intertwining property is assumed.

The target can equivalently be identified with
\(\mathcal H_p/E_0\mathcal H_{p-1}\) using its primitive representative. Thus (12) can be computed by applying the differential operator (5) \(p-1\) times and taking the quotient by \(E_0\), provided all finite-current relations are retained. Dropping terms solely because they contain high-index currents before straightening is not justified.

## Remaining full-space question

The source in (12) has parameter-degree character
\(\begin{bmatrix}3p-1\\p-1\end{bmatrix}_q\). The target has exactly its shift by \(p\), as proved in [gaudin-covariant-shift.md](gaudin-covariant-shift.md). The determinant scalar \(c_p\) is nonzero if and only if (12) is an isomorphism in every shifted parameter degree.

The current-module identification and the closed coefficient (7) provide a concrete candidate for a representation-theoretic theorem. A valid proof must concern the particular extremal-projected operator (12), or derive triangular nonzero coefficients after the actual current relations (9). Cyclicity of the local Weyl module, existence of the basis (4), and positivity of the coefficients in (7) do not establish that assertion. No such all-degree rank statement is claimed here.

No finite physical instance, numerical rank, parameter enumeration, result-record edit, or repository commit is used.
