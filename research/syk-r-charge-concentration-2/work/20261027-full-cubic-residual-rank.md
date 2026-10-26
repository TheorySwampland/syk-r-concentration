# Full cubic residual rank

Date: 2026-10-27. Author: Lacia research team.

Status: an exact uniform minimum coefficient rank for a nonzero primitive cubic residual, and an analytic comparison sufficient for every odd \(q\ge23\), awaiting independent review. The coefficient is an unrestricted actual odd exterior form. The estimate uses the whole residual, including all its polynomial coefficients, and improves the bound obtained from a single primitive coefficient by a factor asymptotic to \(2s\). No finite exterior instance, enumeration, or numerical rank computation is used.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. The primitive symbol decomposition and the primitive Hodge raw-space dimension bound are used as established inputs.

## Uniform minimum

Let

\[
q=2s+3\ge5,\qquad n=3s+3,\qquad
N=\dim W=2n,\qquad k=q+1=2s+4,
\]

with symplectic form \(L\). Write \(P^k=\ker\Lambda_L\), and use

\[
\rho_v=v\wedge\iota_v,\qquad
\mathcal R(P)(v)=\rho_vP(v),
\qquad P\in W^*\otimes P^k.
\]

For a nonzero residual \(R=\mathcal R(P)\), consider the actual coefficient map

\[
\mathcal T_R:\Lambda^qW\longrightarrow
\operatorname{Sym}^3W^*\otimes\Lambda^{2q+1}W,
\qquad \beta\longmapsto\beta R.
\tag{1}
\]

**Theorem.** The exact minimum of \(\operatorname{rank}\mathcal T_R\) over all nonzero primitive cubic residuals is

\[
\boxed{\begin{aligned}
r_s
&=\binom{4s+2}{2s+3}
 +(2s+4)\binom{4s+2}{2s+2}
 -\binom{2s+4}{3}\\
&=\binom{2q-4}{q}
 +(q+1)\binom{2q-4}{q-1}
 -\binom{q+1}{3}.
\end{aligned}}
\tag{2}
\]

Thus every nonzero residual imposes at least \(r_s\) independent linear conditions on the same actual \(\beta\).

## Highest residual

The [primitive symbol theorem](20261025-fixed-column-linear-primitive-symbol.md#primitive-symbol) gives

\[
W^*\otimes P^k=P^{k+1}\oplus P^{k-1}\oplus H,
\qquad H=V_{\omega_1+\omega_k},
\tag{3}
\]

where the first summand is absent at \(k=n\). The kernel of \(\mathcal R\) is exactly the sum of the two column summands. Thus the residual space is the irreducible symplectic representation \(H\).

The locus

\[
\{[R]\in\mathbb P(H):\operatorname{rank}\mathcal T_R\le r\}
\]

is closed and \(\operatorname{Sp}(W)\)-stable. Every nonempty such locus contains the highest-weight line: apply the Borel fixed-point theorem to the closed projective locus, and use uniqueness of the Borel-stable line in the irreducible representation \(H\). This is the same rank-minimization argument used in the [penultimate symbol theorem](symplectic-penultimate-symbol-rank-20261027.md#sharp-symbol-rank).

Consequently the minimum occurs at the highest symbol

\[
P_0(v)=\omega(e_1,v)\,p,\qquad p=e_1\cdots e_k.
\tag{4}
\]

Multiplication by the nonzero scalar polynomial \(\omega(e_1,v)\) is injective on the vector-valued polynomial target. Therefore \(\mathcal T_{\mathcal R(P_0)}\) has the same kernel and rank as

\[
\beta\longmapsto\bigl(v\longmapsto\beta\rho_vp\bigr).
\tag{5}
\]

The rank-one operators \(\rho_v\) span the symplectic Lie algebra. Hence the kernel of (5) is the simultaneous exterior annihilator of the infinitesimal orbit

\[
\mathfrak{sp}(W)p
=\operatorname{span}\{\rho(A)p:A\in\mathfrak{sp}(W)\}.
\tag{6}
\]

Only this tangent span is used, not the span of the full group orbit.

## Exact tangent annihilator

Split

\[
W=S\oplus T\oplus U,\qquad
S=\langle e_1,\ldots,e_k\rangle,\qquad
T=\langle f_1,\ldots,f_k\rangle,\qquad
\dim U=2s-2.
\tag{7}
\]

Let \(\Omega_U\) be a nonzero top form on \(U\), with \(\Omega_U=1\) if \(s=1\), and put

\[
L_{ST}=\sum_{i=1}^k e_if_i,\qquad p_i=\partial_{e_i}p.
\]

The infinitesimal orbit in (6) is spanned by

\[
p,\qquad up_i\ (u\in U),\qquad
f_ip_i,\qquad f_jp_i+f_ip_j\ (i\ne j).
\tag{8}
\]

The first vector comes from a diagonal infinitesimal symplectic transformation. The \(S\)-to-\(U\) block gives the second family, and the symmetric \(S\)-to-\(T\) block gives the last two families. Every remaining infinitesimal block either kills \(p\) or contributes a multiple of \(p\).

Decompose \(\beta\in\Lambda^qW\) by its number of \(S\) factors. Every component with at least two \(S\) factors annihilates (8), because each vector there contains at least \(k-1\) of the \(k\) factors of \(p\). Conversely, \(\beta p=0\) makes the component with zero \(S\) factors vanish. It remains to characterize

\[
\beta^{[1]}=\sum_{i=1}^k e_i\beta_i,
\qquad \beta_i\in\Lambda^{q-1}(T\oplus U).
\tag{9}
\]

The equations \(\beta^{[1]}up_i=0\) say \(u\beta_i=0\) for all \(u\in U\). An exterior form killed by every vector of \(U\) is divisible by its top form. Since

\[
(q-1)-\dim U=(2s+2)-(2s-2)=4,
\]

there are unique \(\gamma_i\in\Lambda^4T\) such that

\[
\beta_i=\Omega_U\gamma_i.
\tag{10}
\]

At \(s=1\), this is simply (9), since \(U=0\). The last two families in (8) now give

\[
f_i\gamma_i=0,\qquad
f_j\gamma_i+f_i\gamma_j=0\quad(i\ne j).
\tag{11}
\]

Equivalently, for the universal vector \(z=\sum_i z_if_i\) of \(T\) and \(\gamma(z)=\sum_i z_i\gamma_i\), one has \(z\gamma(z)=0\). The wedge Koszul complex of the coordinate regular sequence on \(T\) is exact in exterior degree four, because \(4<k\). Its polynomial-degree-one part gives a constant \(\delta\in\Lambda^3T\) such that

\[
\gamma_i=f_i\delta\qquad(1\le i\le k).
\tag{12}
\]

Conversely, (12) satisfies (11). Thus the exact annihilator is

\[
\boxed{\quad
\operatorname{Ann}_{\Lambda^qW}\bigl(\mathfrak{sp}(W)p\bigr)
=\bigl(\Lambda^{\ge2}S\cdot\Lambda(T\oplus U)\bigr)_q
\oplus\Omega_U L_{ST}\Lambda^3T.
\quad}
\tag{13}
\]

The second summand has \(S\)-degree one. Its parametrization by \(\delta\) is injective: if all \(f_i\delta\) vanish, then \(\delta\) is divisible by the top form of \(T\), impossible in degree three unless \(\delta=0\).

The forms with zero or one \(S\) factor have total dimension

\[
\binom{N-k}{q}+k\binom{N-k}{q-1}.
\]

Equation (13) leaves exactly \(\binom{k}{3}\) annihilator dimensions in that space. Subtracting gives (2), since \(N-k=4s+2\). The highest residual attains this rank, proving exactness of the universal minimum.

## Comparison with the raw space

The [primitive Hodge raw reduction](20261027-primitive-hodge-raw-infinity-reduction.md#global-dimension-bound) proves that, on a nonempty open of the full primitive Hodge coefficient family, the actual residual space

\[
\mathcal Q_\alpha
=\{\rho_vC_\alpha(u_1(v)):u_1\text{ satisfies the raw infinity equation}\}
\]

has dimension at most

\[
\begin{aligned}
\mathfrak B_s&=2n\,d_1+8\binom n3d_3,\qquad n=3s+3,\\
d_1&=\binom{3s+3}{s}
 +(3s+2)\binom{3s+1}{s-1}-1,\\
d_3&=3\binom{3s+1}{s-1}
 +3s\binom{3s-1}{s-2}.
\end{aligned}
\tag{14}
\]

Adjacent-binomial cancellation gives the exact simplification

\[
\boxed{\quad
\mathfrak B_s=P(s)\binom{3s+3}{s}-6s-6,\qquad
P(s)=\frac{16s^4+96s^3+128s^2+48s+18}{3}.
\quad}
\tag{15}
\]

For example,

\[
\frac{\binom{3s+1}{s-1}}{\binom{3s+3}{s}}
=\frac{s(2s+3)}{(3s+3)(3s+2)},
\qquad
\frac{d_3}{\binom{3s+3}{s}}
=\frac{s(2s+3)(2s^2+9s+1)}
{(3s+3)(3s+2)(3s+1)},
\]

which immediately yield (15).

**Proposition.** For every integer \(s\ge10\),

\[
\boxed{\qquad r_s>\mathfrak B_s.\qquad}
\tag{16}
\]

For \(s\ge2\), monotonicity of binomial coefficients up to the middle gives

\[
\binom{4s+2}{2s+3}
=\binom{4s+2}{2s-1}
\ge\binom{4s+2}{3}
\ge\binom{2s+4}{3}.
\]

Therefore

\[
r_s\ge(2s+4)\binom{4s+2}{2s+2}.
\tag{17}
\]

Polynomial division gives

\[
\frac{P(s)}{2s+4}
=\frac83s^3+\frac{32}{3}s^2+8-\frac{13}{s+2}
<F(s):=\frac83(s^3+4s^2+3).
\tag{18}
\]

Put \(T_s=\binom{4s+2}{2s+2}/\binom{3s+3}{s}\). Its consecutive ratio is exactly

\[
\frac{T_{s+1}}{T_s}
=\frac{4(s+1)(2s+5)(4s+3)(4s+5)}
{(2s+1)(3s+4)(3s+5)(3s+6)}
>\frac94.
\tag{19}
\]

After clearing the positive denominator, the last inequality has numerator

\[
26s^4+143s^3+133s^2+82s+120>0.
\]

Since \(F\) has nonnegative coefficients and degree three,

\[
\frac{F(s+1)}{F(s)}
\le\left(\frac{s+1}{s}\right)^3
\le\left(\frac{11}{10}\right)^3<\frac94
\qquad(s\ge10).
\tag{20}
\]

The exact initial scalar inequality is

\[
3\binom{42}{22}-11224\binom{33}{10}
=502469709300>0,
\tag{21}
\]

which is \(T_{10}>F(10)\). Equations (19)--(21) prove \(T_s>F(s)\) for all \(s\ge10\). Together with (15), (17), and (18), this proves (16). Equation (21) is an initial check in an induction between explicit dimension bounds; it is not an exterior matrix or rank instance.

## Actual odd coefficient

Fix an \(\alpha\) for which (14) holds. For each nonzero \([R]\in\mathbb P(\mathcal Q_\alpha)\), equation \(\beta R=0\) imposes at least \(r_s\) independent linear conditions on \(\beta\in\Lambda^qW\). The bad-pair incidence consequently has dimension at most

\[
\dim\Lambda^qW-r_s+\dim\mathcal Q_\alpha-1.
\tag{22}
\]

When \(s\ge10\), this is strictly smaller than the coefficient dimension. Projection over the projective residual space is proper, so its image is a proper closed set. Hence a nonempty Zariski-open set of actual odd coefficients satisfies

\[
\boxed{\qquad
R\in\mathcal Q_\alpha,\quad\beta R=0
\quad\Longrightarrow\quad R=0.
\qquad}
\tag{23}
\]

For a full raw linear pencil kernel, multiplying its mixed equation by the same universal vector gives exactly

\[
\beta\,\rho_vC_\alpha(u_1(v))=0.
\tag{24}
\]

Thus (23) upgrades its leading symbol to the strong equation for every odd \(q\ge23\). One actual \(\beta\) occurs in every polynomial coefficient of (24). No Hodge restriction or separate choice of odd coefficient at different weights is needed.

The established strong-symbol theorem then makes the leading term vector-Koszul on its coefficient open. Intersecting (23) with the known nonempty full-forced-vanishing open in the same fixed-\(\alpha\) odd coefficient fiber eliminates the full raw linear kernel. The formal fiber intersection and full-pencil conclusion may be assembled separately from this rank theorem.

This threshold concerns the raw linear kernel. Vanishing of the full compatible quadratic obstruction requires an additional argument; it does not follow merely from the absence of raw linear kernels.
