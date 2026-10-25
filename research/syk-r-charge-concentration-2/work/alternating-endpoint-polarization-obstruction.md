# Polarization obstruction at the alternating endpoint

Date: 2026-10-25. Author: Lacia research team.

Status: two uniform obstruction results, awaiting independent review. A bounded number of commuting polarization parameters cannot produce an endpoint coefficient with bounded nullity. An ordered matrix-product construction lies outside that argument, but its fixed Clifford-vector subfamily has a large common even factor. No bounded-nullity construction is established here.

The unit entry was reread in full. The argument uses no finite exterior instance, enumeration, or numerical rank calculation.

## Endpoint and decomposable complexity

Let \(q\ge5\) be odd, put \(p=q-2\), and let \(R\) be a complex vector space of dimension

\[
n=3q-4=3p+2.
\]

For an actual coefficient \(\eta\in\Lambda^qR\), consider

\[
M_\eta:\Lambda^pR\longrightarrow\Lambda^{p+q}R.
\]

Source and target have the same dimension

\[
A_p=\binom{3p+2}{p}.
\]

Write \(\underline r_\wedge(\eta)\) for the exterior border rank: the least \(r\) such that \(\eta\) is a limit of sums of \(r\) decomposable \(q\)-forms.

**Proposition.** Every \(\eta\) satisfies

\[
\operatorname{rank}M_\eta
\le \underline r_\wedge(\eta)\binom{2p}{p},
\qquad
\dim\ker M_\eta
\ge A_p-\underline r_\wedge(\eta)\binom{2p}{p}.
\tag{1}
\]

The lower bound is understood together with the trivial bound zero.

**Proof.** For a nonzero decomposable coefficient \(\zeta=e_1\cdots e_q\), extend its factors to a basis of \(R\). Multiplication by \(\zeta\) kills every source basis monomial using any of \(e_1,\ldots,e_q\). It maps the remaining source monomials injectively to distinct target monomials. Since \(n-q=2p\), its rank is exactly \(\binom{2p}{p}\).

Rank is subadditive for a sum of linear maps, giving (1) for ordinary exterior rank. The condition \(\operatorname{rank}M_\eta\le r\binom{2p}{p}\) is Zariski closed in \(\eta\), so the same conclusion holds for border rank. \(\square\)

Consequently, a family with endpoint nullity bounded by a constant \(C\) must satisfy

\[
\underline r_\wedge(\eta)
\ge \frac{A_p-C}{\binom{2p}{p}}.
\tag{2}
\]

The necessary exterior complexity grows exponentially. An elementary bound is

\[
\frac{A_p}{\binom{2p}{p}}
=\prod_{j=0}^{p-1}\frac{3p+2-j}{2p-j}
>\left(\frac32\right)^p.
\tag{3}
\]

Stirling's formula gives the sharper asymptotic

\[
\frac{A_p}{\binom{2p}{p}}
\sim\frac{9\sqrt3}{8}\left(\frac{27}{16}\right)^p.
\tag{4}
\]

These are bounds on the full multiplication map. They do not concern only a selected kernel sector or a first-order perturbation.

## A commuting polarization family

Let \(P\) be an \(r\)-dimensional complex parameter space, and choose arbitrary linear maps

\[
L_i:P\longrightarrow R,\qquad 1\le i\le q.
\]

The homogeneous polynomial map

\[
v\longmapsto L_1(v)\cdots L_q(v)
\]

determines a linear map

\[
\Phi:\operatorname{Sym}^qP\longrightarrow\Lambda^qR,
\qquad
\Phi(v^q)=L_1(v)\cdots L_q(v).
\tag{5}
\]

The coefficient may be any element of \(\operatorname{im}\Phi\). In particular, all sharing among its coefficients is retained.

**Theorem.** Every \(\eta\in\operatorname{im}\Phi\) has

\[
\underline r_\wedge(\eta)
\le \binom{q+r-1}{r-1},
\]

and hence

\[
\boxed{
\dim\ker M_\eta
\ge
\binom{3q-4}{q-2}
-\binom{q+r-1}{r-1}\binom{2q-4}{q-2}.
}
\tag{6}
\]

For fixed \(r\), the ratio of the rank of \(M_\eta\) to its source dimension tends to zero as \(q\to\infty\). The same conclusion holds if \(r=r(q)=o(q)\).

**Proof.** Pure powers span \(\operatorname{Sym}^qP\), whose dimension is \(D_{q,r}=\binom{q+r-1}{r-1}\). Thus every element of this symmetric power is a linear combination of at most \(D_{q,r}\) pure powers. Their images under (5) are decomposable \(q\)-forms. Equation (6) follows from (1).

For fixed \(r\), \(D_{q,r}\) is polynomial in \(q\), whereas (3) is exponential. More generally, if \(r=o(q)\), the standard binomial estimate gives

\[
\log D_{q,r}
\le (r-1)\log\!\left(\frac{e(q+r-1)}{r-1}\right)
=o(q)
\]

when \(r\ge2\); the case \(r=1\) is immediate. Combining this with (3) proves the rank-ratio assertion. \(\square\)

The theorem is unchanged after an arbitrary linear restriction or quotient of an initial ambient vector space: a decomposable form maps to a decomposable form or zero.

## Gaussian and polarized invariant application

An auxiliary-variable expression of the form

\[
\eta=\mathcal L\left[
\prod_{i=1}^{q}
\left(u_i+\sum_{a=1}^{s}t_a v_{ia}\right)
\right],
\tag{7}
\]

where \(\mathcal L\) is any linear functional on the commuting parameter polynomials of degree at most \(q\), belongs to the family (5) with \(r=s+1\), after homogenizing with one extra parameter. Gaussian moments, Hermite coefficients, and fixed-variable polarization are included. No positivity or probabilistic assumption on \(\mathcal L\) is needed.

Similarly, the polarization of a degree-\(q\) form in a fixed number \(r\) of variables gives the standard component

\[
\operatorname{Sym}^q(\mathbb C^r)\otimes\det(\mathbb C^q)
\subseteq\Lambda^q(\mathbb C^r\otimes\mathbb C^q),
\]

and every linear restriction of this component obeys (6). Therefore increasing the ambient space and then taking a generic linear section does not repair a fixed-variable Gaussian or polarization construction.

This conclusion does not apply to an arbitrary construction merely because it is called Gaussian or Clifford. The displayed commuting-parameter realization is the hypothesis. In particular, an ordered product of genuinely noncommuting matrix coefficients need not have such a realization with bounded \(r\).

## An ordered Clifford-vector subfamily

Consider the actual ordered matrix-product coefficient

\[
\eta_q=[t^q]\operatorname{Tr}
\prod_{i=1}^{n}(I+t A_i e_i),
\tag{8}
\]

with the order of the factors fixed. The matrices commute with exterior scalars. Suppose the \(A_i\) lie in an \(r\)-dimensional Clifford vector space: there are matrices \(\Gamma_1,\ldots,\Gamma_r\) and a scalar symmetric bilinear form \(g\) such that

\[
\Gamma_a\Gamma_b+\Gamma_b\Gamma_a
=2g_{ab}I,
\qquad
A_i=\sum_a c_{ai}\Gamma_a.
\tag{9}
\]

Put \(L=\sum_i e_iA_i\). For \(i<j\), the ordinary commutator in the matrix algebra over \(\Lambda R\) is

\[
[e_iA_i,e_jA_j]
=e_ie_j(A_iA_j+A_jA_i)
=2g(A_i,A_j)e_ie_jI.
\]

It is central. Since \((e_iA_i)^2=0\), the Baker--Campbell--Hausdorff formula therefore terminates after the pairwise commutator term and gives the exact identity

\[
\prod_i(I+tA_ie_i)
=\exp(tL+t^2\omega I),
\qquad
\omega=\sum_{i<j}g(A_i,A_j)e_ie_j.
\tag{10}
\]

The matrix-valued one-form \(L\) uses at most \(r\) scalar linear forms, so \(L^j=0\) for \(j>r\). Let \(k\) be the largest odd integer not exceeding \(r\). For odd \(q\ge k\), expansion of (10) gives

\[
\eta_q
=\sum_{\substack{1\le j\le k\\j\text{ odd}}}
\frac{\operatorname{Tr}(L^j)\,\omega^{(q-j)/2}}
{j!\,((q-j)/2)!}
=\omega^{(q-k)/2}\psi_k,
\tag{11}
\]

where \(\psi_k\in\Lambda^kR\) is an actual odd form. It may vanish, which only increases the endpoint nullity.

For fixed \(r\), the common even factor in (11) has degree \(q-k\ge4\) once \(q\ge k+4\). Thus this subfamily is covered by the even-factor obstruction in [alternating-endpoint-body-obstruction.md](alternating-endpoint-body-obstruction.md). In particular, when \(\psi_k\ne0\), the literal cycles

\[
\psi_k\Lambda^{q-k-2}R\subseteq\ker M_{\eta_q}
\]

have dimension at least

\[
\binom{3q-4-k}{q-k-2}.
\tag{12}
\]

The fixed Clifford-vector subfamily therefore cannot have bounded endpoint nullity.

## Remaining boundary

The full ordered matrix-product family (8), with arbitrary fixed-size noncommuting matrices \(A_i\), is not excluded by the polarization argument. Its higher commutators need not vanish, so (10)--(11) do not hold without (9). No full-kernel bound, bounded-nullity witness, or general obstruction for that larger family is established here.
