# A uniform obstruction to the complete-function seed

Date: 2026-10-28. Status: the deformed top-block formula below is proved; independent review pending. It shows that the \(\tau=1\) coefficient cannot seed a full determinant argument. It is not a singularity claim for the actual primitive value \(\tau=p+1\).

The positive coefficient at \(\tau=1\) had remained a possible starting point for a non-diagonal positivity argument. The exact finite-current straightening now rules out that specific seed uniformly, without evaluating any finite instance.

## Exact deformed top block

Use the deformation and normalization in [gaudin-hook-coefficient.md](gaudin-hook-coefficient.md),

\[
h_\tau=\sum_{j=0}^{p}
\frac{(-1)^j}{j!(\tau)_j}L^jf^jW_a^p,
\qquad
A_\tau\beta=\pi_p\star(h_\tau\beta),
\qquad N=3p-1.
\]

The outer primitive projector stays at the actual Boolean dimension. The parameter \(\tau\) changes only the coefficient inside the product.

In the invariant coinvariant current model, the exact top-degree action is

\[
\boxed{
\overline A_\tau(E_{2p}^{p-1})
=
(-1)^p\frac{p!}{p}
\frac{\tau-1}{\tau+p-2}\,
E_{2p-1}^{p}.
}
\tag{1}
\]

This holds away from the poles of the defining expression and extends across its removable singularities.

To derive it, the full current coefficient is

\[
\mathscr H_{p,\tau}
=
p!\sum_{\lambda\vdash p}
\frac{E_0^{p-\ell(\lambda)}E_\lambda}
{(\tau)_{p-\ell(\lambda)}\prod_bm_b(\lambda)!}.
\]

The normal-order identity in [gaudin-current-straightening.md](gaudin-current-straightening.md) remains valid because its lowering parameter is still \(N=3p-1\). For the top input, every input current has index \(2p\). The exact Grassmannian top alternant can receive a contribution only if each final current index is at least \(p\). Since there are \(p\) final factors but only \(p-1\) input labels, one factor contains only labels from the degree-\(p\) coefficient. It must contain all \(p\) such labels. Every input label then stays separate.

Thus the only free-current monomial that contributes after top straightening is

\[
E_pE_{2p}^{p-1}.
\]

If an initial coefficient partition has length \(\ell\), its \(\ell\) positive factors merge to \(E_p\) in
\(\ell!(\ell-1)!\) ordered histories. Summing its full coefficient gives

\[
\begin{aligned}
c_{\mathrm{free}}(\tau)
&=
p!\sum_{\ell=1}^{p}
\frac{(-1)^{p-\ell+1}(p-\ell)!\,\ell!}
{(\tau)_{p-\ell}}
\sum_{\substack{\lambda\vdash p\\\ell(\lambda)=\ell}}
\frac1{\prod_bm_b(\lambda)!}\\
&=
-p!\sum_{j=0}^{p-1}
\frac{(-1)^j j!\binom{p-1}{j}}{(\tau)_j}.
\end{aligned}
\tag{2}
\]

The second equality uses the ordered-composition identity
\(\sum_{\ell(\lambda)=\ell}1/\prod_bm_b!=\binom{p-1}{\ell-1}/\ell!\).
For \(\tau>1\), a beta integral evaluates the last sum directly:

\[
\begin{aligned}
\sum_{j=0}^{p-1}
\frac{(-1)^j j!\binom{p-1}{j}}{(\tau)_j}
&=
(\tau-1)\int_0^1
(1-x)^{\tau-2}
\sum_{j=0}^{p-1}\binom{p-1}{j}(-x)^j\,dx\\
&=
\frac{\tau-1}{\tau+p-2}.
\end{aligned}
\tag{3}
\]

Rational continuation gives the same identity generally. Exact alternant straightening then gives

\[
E_pE_{2p}^{p-1}
=
\frac{(-1)^{p-1}}p E_{2p-1}^{p}
\]

in the top parabolic coinvariant degree. Multiplying this factor into (2)--(3) proves (1). At this degree the outer primitive quotient discards nothing, so no unrecorded projection correction remains.

## Consequence for the proposed seed

At \(\tau=1\), the coefficient formula is

\[
(h_1)_I=p!\,h_p(a_I)
\quad\text{in coinvariants}.
\]

In ordinary parameters it is the complement-polarized coefficient
\((h_1)_I=(-1)^pp!e_p(a_{I^c})\). Both descriptions retain the literal deformation. Equation (1) now implies

\[
\boxed{
\overline A_1(E_{2p}^{p-1})=0
\qquad\text{for every }p\ge2.
}
\tag{4}
\]

The source vector is its nonzero top Grassmannian class. Therefore the top constant block is zero. The covariant degree argument in [gaudin-covariant-shift.md](gaudin-covariant-shift.md) applies to \(A_\tau\) as well: it requires only degree \(p\), equivariance, the same source, and the same target. Hence

\[
\boxed{\det A_1(a)\equiv0\qquad(p\ge2).}
\tag{5}
\]

This is a uniform failure of the proposed \(\tau=1\) determinant seed, stronger than a failure of a scalar sign gauge. Positive monomial or Schur coefficients at that value do not give a nonzero seed.

At the actual primitive value, (1) becomes

\[
\overline A_{p+1}(E_{2p}^{p-1})
=
\frac{(-1)^pp!}{2p-1}E_{2p-1}^{p},
\]

recovering the saved nonzero endpoint. That is the inherited endpoint detection in current coordinates; it is not a new independent rank sector. All intermediate actual constant blocks remain unresolved.

No finite physical instance, numerical rank, parameter enumeration, result-record edit, or repository commit is used.
