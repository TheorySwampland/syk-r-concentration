# Exact alphabet-functional constraints on the first missing block

Date: 2026-10-28. Status: the inverse-vector identities and evaluation-profile obstruction below are proved; independent review pending. They do not decide the nonvanishing of \(\gamma_n\).

The first uncovered full constant block is the actual admissibility scalar in [gaudin-alternant-pairing.md](gaudin-alternant-pairing.md). This note keeps that scalar and its inverse vector, rather than replacing them by a dimension count or a positive forward matrix element.

## Actual inverse vector

Put \(n=p-1\ge1\), and use the stable symmetric-function ring
\(\Lambda=\mathbb C[p_1,p_2,\ldots]\), with weighted degree \(\deg p_j=j\). Write

\[
d_r=h_r^\perp,\qquad
d_rF=[x^r]F[X+x],\qquad
E_r=e_r[2X],\qquad
c_r=\binom{2n}{r}^{-1}.
\]

The actual stable operator is

\[
T_n=\sum_{r=0}^{n}c_rM_{E_r}d_r.
\tag{1}
\]

The inherited accretivity theorem makes its restrictions to both
\(\Lambda_n\) and \(\Lambda_{n+1}\) invertible. Denote

\[
F_n=(T_n|_{\Lambda_{n+1}})^{-1}e_{n+1},
\qquad
\gamma_n=F_n[1].
\tag{2}
\]

The bracket \([s]\) means plethystic evaluation \(p_j=s\) for every \(j\), so \([1]\) is the one-letter unit alphabet. The full actual block is invertible exactly when \(\gamma_n\ne0\).

## The inherited translation boundary applied to this vector

For a formal alphabet size \(a\), put

\[
\delta_a=a\partial_{p_1}
+\sum_{k\ge2}kp_{k-1}\partial_{p_k}.
\]

The exact identity

\[
\delta_nT_n-T_n\delta_{n+1}
=-(n+1)c_nM_{E_n}d_{n+1}
\tag{3}
\]

is inherited from the pinned [highest-evaluation note, equation (11)](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-highest-evaluation.md). It is reused here, not claimed as a new covariance theorem.

Since \(\delta_ne_{n+1}=0\) and \(d_{n+1}F_n=\gamma_n\), its exact consequence for the unknown inverse vector is

\[
\boxed{
\delta_{n+1}F_n
=(n+1)\gamma_n
\left(p_n-(T_n|_{\Lambda_n})^{-1}p_n\right).
}
\tag{4}
\]

Indeed \(T_np_n=p_n+c_nE_n\) in degree \(n\), because the appended-variable coefficient of \(p_n\) vanishes except at indices zero and \(n\). Applying the degree-\(n\) inverse to (3) gives (4).

Thus a vanishing \(\gamma_n\) would force the entire inverse vector to be translation-highest. Equation (4) retains the boundary term; translation-highestness cannot be assumed before knowing the value of \(\gamma_n\).

## Two exact evaluation identities

Let \(\operatorname{ev}_sF=F[s]\). On the whole stable degree \(p=n+1\), there are exact functional identities

\[
\boxed{
\operatorname{ev}_nT_n
=\operatorname{ev}_{n+1}-\operatorname{ev}_1,
}
\tag{5}
\]

and

\[
\boxed{
\operatorname{ev}_{n-\frac12}T_n
=
\alpha_n\operatorname{ev}_{n+\frac12}
-\frac{n-1}{2n}\operatorname{ev}_1,
\qquad
\alpha_n=1-\frac{n+1}{n(2n+1)}>0.
}
\tag{6}
\]

These formulas do not require an admissible source or a finite-variable evaluation to be faithful.

Here is a direct monomial proof. For a partition \(\lambda\vdash p\), write
\(\ell=\ell(\lambda)\) and \(m_r=m_r(\lambda)\). For \(\lambda\ne(p)\), every part is at most \(n\), and the appended-variable rule gives

\[
(T_nm_\lambda)[s]
=
\frac{s_{\underline{\ell-1}}}{\prod_rm_r!}
\left(
s-\ell+1+
\sum_rm_r\frac{\binom{2s}{r}}{\binom{2n}{r}}
\right).
\tag{7}
\]

At \(s=n\), the sum equals \(\ell\). At \(s=n-\tfrac12\),

\[
\frac{\binom{2n-1}{r}}{\binom{2n}{r}}
=1-\frac r{2n},
\]

so the sum equals \(\ell-p/(2n)\). Using
\((s+1)_{\underline\ell}=(s+1)s_{\underline{\ell-1}}\)
gives (5)--(6) on these monomials. For the omitted partition \((p)\),
\(T_nm_{(p)}=m_{(p)}\); its discrepancy is exactly the displayed
\(\operatorname{ev}_1\) term. This proves the identities on every vector in \(\Lambda_p\).

Applying them to (2), with \(e_p[s]=\binom sp\), gives

\[
\boxed{
F_n[n+1]=\gamma_n,
\qquad
\alpha_nF_n[n+\tfrac12]
=
\binom{n-\tfrac12}{n+1}
+\frac{n-1}{2n}\gamma_n.
}
\tag{8}
\]

The binomial coefficient on the right is strictly negative for every \(n\ge1\): its falling product has exactly one negative factor.

## Necessary profile of a vanishing scalar

Suppose, only in this paragraph, that \(\gamma_n=0\), and set
\(f(s)=F_n[s]\). Equation (4) makes \(F_n\) a homogeneous translation-invariant symmetric polynomial of degree \(p\) in \(p\) variables. Its stable evaluation is faithful in that degree.

For each integer \(0\le k\le p\), translation of
\((1^k,0^{p-k})\) by \(-1\), followed by homogeneity and symmetry, gives
\(f(p-k)=(-1)^pf(k)\). Since \(f\) has degree at most \(p\), interpolation proves the polynomial identity

\[
\boxed{f(p-s)=(-1)^pf(s).}
\tag{9}
\]

Together with homogeneity, (8), and \(\gamma_n=0\), this forces roots at
\(0,1,p-1,p\). For \(p\ge4\),

\[
f(s)=s(s-1)(s-p+1)(s-p)\,g(s),
\qquad \deg g\le p-4,
\tag{10}
\]

and \(g(p-s)=(-1)^pg(s)\). Moreover (8) fixes

\[
f(p-\tfrac12)
=\alpha_n^{-1}\binom{p-\tfrac32}{p}<0.
\tag{11}
\]

Strict stable accretivity also gives

\[
(-1)^pf(-\tfrac12)
=\langle F_n,e_p\rangle_{1/2}
=\langle F_n,T_nF_n\rangle_{1/2}>0
\tag{12}
\]

for the real inverse vector. Here the first equality follows directly from the power-sum expansion of \(e_p\). By (9), it says \(f(p+\tfrac12)>0\).

These are necessary conditions for a zero scalar, not a contradiction. In particular, the sign change across the already forced root \(s=p\) is compatible with (10). No nonvanishing claim follows from these evaluations alone.

## A uniform obstruction to closing only the scalar profile

The map \(F\mapsto F[s]\) for variable \(s\) forgets how a fixed total degree is distributed among parts of the same partition length. That lost information is used by the actual \(T_n\).

For every \(p\ge5\), take the symbolic family

\[
U_p=m_{(p-1,1)}-m_{(p-2,2)}.
\]

Both monomial functions have the same unit-alphabet profile
\(s(s-1)\), so

\[
U_p[s]\equiv0.
\]

But (7) gives

\[
\boxed{
(T_nU_p)[s]
=
s\left(
c_{p-1}\binom{2s}{p-1}
+c_1\binom{2s}{1}
-c_{p-2}\binom{2s}{p-2}
-c_2\binom{2s}{2}
\right)\ne0.
}
\tag{13}
\]

Its leading coefficient, in degree \(p\), is

\[
\frac{2^{p-1}(p-1)!}{(2p-2)!}>0,
\]

and the other terms have smaller degree. This is an identity for the entire symbolic family, not a finite-\(p\) instance calculation.

Consequently no linear operator acting only on the one-variable profile
\(f(s)=F[s]\) can represent \(T_n\) on all of \(\Lambda_p\). Equations (5)--(8) supply useful exact constraints, but iterating them as a closed scalar recurrence would discard actual partition information. A successful recurrence for \(\gamma_n\) must retain additional components or a proved cofactor structure.

## Scope

The new results are the exact alphabet-functional identities (5)--(8), the inverse-vector consequence (4) of the inherited translation boundary, and the genuine profile-closure obstruction (13). They preserve the actual first-block scalar and every boundary correction.

The first uncovered block remains undecided. The separate [gamma-pairing note](gaudin-gamma-pairing.md) studies its full Jack-basis cofactor, while [gaudin-remainder-closure.md](gaudin-remainder-closure.md) retains every higher-width remainder and finite-screening correction. No full-rank statement, result-record edit, repository commit, finite physical instance, or numerical rank calculation is made.
