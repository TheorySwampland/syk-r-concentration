# Coherent drift estimate

Date: 2026-11-15. Status: exact algebra, new operator-norm estimates, and a conditional microscopic cancellation bound, pending independent review. The outstanding input is an upper bound on an absolute microscopic Stieltjes trace. No new numerical calculation was performed.

## Result and remaining input

The adaptive coherent covariance in [translation Ward](translation-ward.md), equation (20), can be controlled without first proving that every microscopic eigenvalue velocity is constant. The quartic polynomial structure gives the sharper operator bounds

\[
\boxed{\quad
\|\|B_4\|\|_{L^q}=O_q(N^{-1/2}),\qquad
\|\|W\|\|_{L^q}=O_q(N^{-1/2}),\qquad
\|\|Z_W\|\|_{L^q}=O_q(N^{1/2})
\quad}
\tag{1}
\]

for every fixed \(q<\infty\). Here \(\|\cdot\|\) is matrix operator norm; the notation and the exact drift \(Z_W\) are recalled below.

For \(R_w=(b_NH-w)^{-1}\), define

\[
\mathcal L_N(w)=\operatorname{Tr}|R_w|
=\sum_i|b_N\lambda_i-w|^{-1}.
\tag{2}
\]

With the cutoff in \(X=\tau W^2\) retained, the normalized coherent contribution to the \(p\)-th microscopic loop equation is bounded by

\[
\boxed{\quad
\frac{|\mathcal C_{N,p}^{W}(\boldsymbol w)|}
{1+\mathbb E\mathcal R_N^{p+1}}
\le \frac{C_{p,K}}{a_NN^{3/2}}\,
\|\mathcal L_N(w_1)\|_{L^{p+1}},
\qquad \mathcal R_N=\max_j|s_N(w_j)|.
\quad}
\tag{3}
\]

This holds uniformly for arguments in a fixed compact \(K\subset\mathbb C\setminus\mathbb R\), and \(a_N\) is the deterministic mobility from the loop normalization. Consequently, the upper moment estimate

\[
\sup_{w\in K}\|\mathcal L_N(w)\|_{L^q}=O_{q,K}(\log D)=O_{q,K}(N)
\tag{4}
\]

would make the entire retained coherent contraction vanish at rate \(O((a_N\sqrt N)^{-1})\). Estimate (4) is an upper counting requirement, not an eigenvector ETH statement or an assertion of level repulsion. It is not presently established for SYK at the required scale. A weaker mixed-moment condition, stated below, also suffices.

Only this coherent component is covered. The residual covariance loop equations and canonical density matching remain separate unresolved requirements.

## Convention

Use \(N=8k+2\ge18\), \(M=\binom N4\), \(D=2^{N/2-1}\), \(H=M^{-1/2}\sum_AJ_AQ_A\), and \(\tau=D^{-1}\operatorname{Tr}_{+}\). Let

\[
R^2=\tau H^2,\quad F=\tau H^3,\quad a=F/R^2,
\quad B_4=P_4(H^2),\quad Y=\tau B_4^2,
\]

\[
W=B_4-aH,\quad X=\tau W^2,
\quad \ell=6\binom{N-4}{2},\quad
y_N=2\ell/M,\quad \beta_N=y_N/2.
\]

The coefficient vector field \(V\) in translation-ward.md satisfies \(VH=W\), \(VR^2=0\), and has Gaussian score \(S_N=(M+1)a\). Its exact adaptive direction drift is

\[
Z_W=VW-(S_N+V\log X)W.
\tag{5}
\]

The known fixed-moment estimates are

\[
\|a\|_{L^q}=O_q(N^{-3}),\quad
\|\|H\|\|_{L^q}=O_q(\sqrt N),\quad
\|Y\|_{L^q}=O_q(y_N),\quad y_N\asymp N^{-2}.
\tag{6}
\]

For the \(Y\) moment statement, each coefficient of \(B_4\) belongs to second Gaussian chaos; the fixed-chaos moment inequality, followed by Minkowski in coefficient space, bounds all fixed moments of \(\sqrt Y\) by a constant times \(\sqrt{\mathbb EY}\). Required fixed inverse moments of the Gaussian radius are bounded for all sufficiently large \(M\). No inverse moment of \(X\) is used in the quantitative bound.

## A sharper norm for the quadratic quartic field

The deterministic quartic estimate in the supplied local-law source gives

\[
\|B_4\|\le C N\sqrt Y.
\tag{7}
\]

Together with (6), this only gives \(\|\|B_4\|\|_{L^q}=O_q(1)\). The following exact conditional covariance improves it by \(N^{-1/2}\).

Write the symmetric matrix-valued bilinear form

\[
\mathscr Q(J,J')=
\frac1M\sum_{|A\cap B|=2}J_AJ'_BQ_AQ_B.
\]

Then \(B_4=\mathscr Q(J,J)\). The sum uses ordered pairs, and symmetry follows because the two monomials commute on every retained pair. If \(J,J'\) are independent standard Gaussian vectors, Jensen and the independent rotation
\(J_\pm=(J\pm J')/\sqrt2\) give

\[
\|\|B_4\|\|_{L^q}
\le\|\|\mathscr Q(J,J)-\mathscr Q(J',J')\|\|_{L^q}
=2\|\|\mathscr Q(J_+,J_-)\|\|_{L^q}.
\tag{8}
\]

The first step uses \(\mathbb E\mathscr Q(J',J')=0\), since the original quadratic sum contains no diagonal coupling pair.

Conditional on \(J\), the decoupled field is a Hermitian Gaussian matrix series

\[
\mathscr Q(J,J')=\sum_BJ'_B L_B(J),\qquad
L_B(J)=\frac1M\sum_{A:\,|A\cap B|=2}J_AQ_AQ_B.
\]

Let

\[
\nu_N=\binom{N-6}{2}+8(N-6)+1.
\]

Its conditional matrix variance is exactly

\[
\boxed{\quad
\sum_B L_B(J)^2
=\frac{36}{M}H^2
+\frac{\ell-36}{M}R^2I
+\frac{\nu_N-36}{M}B_4.
\quad}
\tag{9}
\]

To verify (9), fix two quartic labels \(A,C\) in the expanded square. For every intermediate \(B\) counted, \(Q_B\) commutes with both endpoints, so the matrix product reduces to \(Q_AQ_C\). Anticommuting endpoint terms cancel after exchanging \(A,C\). For commuting endpoints, the number of allowed \(B\)'s is:

* \(\ell\) when \(A=C\).
* \(36=\binom42^2\) when \(A,C\) are disjoint.
* \(\nu_N\) when \(|A\cap C|=2\): selecting respectively zero, one, or two elements of the common two-set gives \(1\), \(8(N-6)\), and \(\binom{N-6}{2}\).

Thus the unsimplified variance is \(M^{-1}(\ell R^2I+\nu_N B_4+36B_8)\); substitute \(B_8=H^2-R^2I-B_4\).

Equations (6)–(7), \(\ell,\nu_N=O(N^2)\), and \(M\asymp N^4\) imply

\[
\left\|\left\|\sum_BL_B^2\right\|\right\|_{L^q}
=O_q(N^{-2}).
\tag{10}
\]

Apply the matrix Gaussian-series bound conditionally in the Hilbert-space dimension \(D\): its fixed \(q\)-th norm moment is bounded by \(C_q\sqrt{\log(2D)}\) times the square root of the variance norm. The bound is the moment form obtained by integrating [Tropp, Theorem 4.1](https://arxiv.org/html/1004.4389v7#S4). Since \(\log D\asymp N\), (8)–(10) give

\[
\|\|B_4\|\|_{L^q}=O_q(N^{-1/2}).
\tag{11}
\]

Finally, \(\|\|aH\|\|_{L^q}=O_q(N^{-5/2})\) by Hölder, so the same estimate holds for \(W\).

## Cubic curvature and polynomial subtraction

Define the quartic matrix

\[
C_B=P_4(HB_4+B_4H).
\]

Its coefficient vector is \((\sqrt M/2)\nabla_JY\). Indeed,
\(\partial_{J_A}Y=(2/\sqrt M)\tau[Q_A(HB_4+B_4H)]\).

The second-chaos component of \(Y\) is exactly

\[
Y^{[2]}=2y_N(R^2-1).
\tag{12}
\]

This follows by contracting one pair in the square of each centered quadratic coefficient \(M^{-1}J^\top\mathsf T_AJ\), then using \(\sum_A\mathsf T_A^2=\ell I\). Thus

\[
Y=y_N+2y_N(R^2-1)+Y^{[4]},
\qquad
C_B=2y_NH+C_3,
\tag{13}
\]

where \(Y^{[4]}\) is pure fourth chaos and the coefficients of \(C_3\) are pure third chaos. Orthogonality, \(\operatorname{Var}Y\le14y_N^2/M\), and
\(\operatorname{Var}Y^{[2]}=8y_N^2/M\) show

\[
\operatorname{Var}Y^{[4]}\le6y_N^2/M,
\qquad
\mathbb E\tau C_3^2
=M\operatorname{Var}Y^{[4]}\le6y_N^2.
\tag{14}
\]

Fixed-chaos moment control and the deterministic quartic operator bound then give

\[
\|\|C_3\|\|_{L^q}\le C_qNy_N=O_q(N^{-1}).
\tag{15}
\]

Put \(q_W=\tau(HW^2)/X\) on \(X>0\), with zero extension on \(X=0\). Positivity of \(W^2\) implies \(|q_W|\le\|H\|\). The exact formulas for \(VW\) and \(V\log X\) in translation-ward.md simplify (5) to

\[
\boxed{\quad
Z_W=C_3+c_HH-L_WW,
\qquad
c_H=2y_N-2a^2-\frac{3X}{R^2},
\qquad
L_W=(M+2)a+4q_W.
\quad}
\tag{16}
\]

In particular,

\[
\|c_H\|_{L^q}=O_q(y_N),\qquad
\|L_W\|_{L^q}=O_q(N).
\]

Combining (11), (15), and (16) proves \(\|\|Z_W\|\|_{L^q}=O_q(\sqrt N)\), completing (1). The dominating estimate is the score multiplying \(W\), not the cubic curvature \(C_3\).

## The full signed contraction

Let \(b_N=\pi Dd_N\), where \(d_N\) stays bounded above and below by positive constants, and let \(a_N>0\) be the deterministic loop mobility. Choose \(x_N\asymp y_N\), and let \(\chi_N=\chi(X/x_N)\) be the smooth cutoff from translation-ward.md: it vanishes below \(X=x_N/2\) and is one above \(X=x_N\). In particular,

\[
|V\chi_N|\le C\|H\|
\]

on its transition region. Set

\[
A_N=\frac{\chi_NZ_W+(V\chi_N)W}{X},
\]

with zero extension where the numerator vanishes near \(X=0\). The estimates above give

\[
\|\|A_N\|\|_{L^q}=O_q(N^{5/2}).
\tag{17}
\]

For \(\Xi=\prod_{j=2}^p s_N(w_j)\), the exact coherent Ward identity, including the cutoff derivative, is

\[
\mathcal C_{N,p}^{W}(\boldsymbol w)
=\frac{D}{a_NMb_N}\,
\mathbb E[\operatorname{Tr}(A_NR_{w_1})\Xi].
\tag{18}
\]

Here \(\mathcal C_{N,p}^{W}\) denotes the combined \(T^W\) and \(K^W\) contraction, normalized as in the stationary-window equation. Neither of those potentially large terms has been estimated separately.

The trace duality inequality

\[
|\operatorname{Tr}(A_NR_{w_1})|
\le\|A_N\|\,\mathcal L_N(w_1)
\]

and Hölder with three exponents \(p+1,p+1,(p+1)/(p-1)\) imply

\[
\frac{|\mathcal C_{N,p}^{W}|}{1+\mathbb E\mathcal R_N^{p+1}}
\le\frac{D}{a_NMb_N}
\|\|A_N\|\|_{L^{p+1}}
\|\mathcal L_N(w_1)\|_{L^{p+1}}.
\]

For \(p=1\), omit the third factor and use Cauchy–Schwarz. Since \(D/b_N\asymp1\), \(M\asymp N^4\), and (17) holds, this proves (3).

### Minimal mixed condition

The fixed-moment bound (4) is sufficient but stronger than necessary. Put

\[
\mathcal Q_N=N^{-5/2}\|A_N\|,
\]

whose every fixed \(L^q\) norm is bounded. Directly from (18), it suffices that

\[
\frac{\mathbb E[\mathcal Q_N\mathcal L_N(w_1)\mathcal R_N^{p-1}]}
{1+\mathbb E\mathcal R_N^{p+1}}
=o(a_NN^{3/2})
\tag{19}
\]

uniformly on nonreal compact sets, for each fixed \(p\). This condition allows correlations between the adaptive drift and the spectral trace. An even weaker signed condition can retain the trace in (18) instead of its absolute bound.

### Explicitly harmless polynomial part

The algebra also distinguishes the polynomial contribution from the unknown insertions. Put \(\Lambda_N=\chi_NL_W-V\chi_N\). Then

\[
\chi_NZ_W+(V\chi_N)W
=\chi_NC_3+\chi_Nc_HH+\beta_N\Lambda_NI
-\Lambda_N(W+\beta_NI).
\tag{20}
\]

The \(H\) and \(I\) terms in (20) have small normalized loop contractions without assuming (4): use

\[
\operatorname{Tr}(HR_w)=\frac{D+w s_N(w)}{b_N},\qquad
\operatorname{Tr}R_w=s_N(w).
\]

On the cutoff, \(\|\chi_Nc_H/X\|_{L^q}=O_q(1)\), \(\beta_N/X=O(1)\), and \(\|\Lambda_N\|_{L^q}=O_q(N)\). Hölder against the loop normalization bounds their contributions respectively by \(O((a_NN^4)^{-1})\) and \(O((a_NN^3)^{-1})\).

Thus a direct signed route may concentrate on

\[
\mathbb E\left[
\operatorname{Tr}\left(
\frac{\chi_NC_3-\Lambda_N(W+\beta_NI)}{X}R_{w_1}
\right)\Xi\right].
\tag{21}
\]

These are single-resolvent insertions after the Ward reduction. No pointwise approximation \(W\approx-\beta_NI\) has been used. Under (4), the \(C_3\) part alone is bounded at order \(O((a_NN^2)^{-1})\), while the general \(W\) part is covered by (3).

## A counting interpretation of the missing bound

A concrete sufficient input for (4) is the uniform upper counting estimate

\[
\left\|\#\{i:|b_N\lambda_i-u|\le t\}\right\|_{L^q}
\le C_{q,K}t,
\qquad 1\le t\le b_N,
\tag{22}
\]

for bounded \(u\), all sufficiently large \(N\), and every fixed \(q\). Decompose the absolute trace into dyadic annuli. The interval nearest \(u\) contributes \(O_{L^q}(1)\), and each annulus \(2^j\le|b_N\lambda_i-u|<2^{j+1}\) contributes \(O_{L^q}(1)\) by (22). There are \(O(\log b_N)=O(N)\) annuli up to \(b_N\). Beyond that point the deterministic bound of \(D\) total eigenvalues gives a summable contribution \(O(D/b_N)=O(1)\). Minkowski proves (4).

A deterministic factor \(g_N\) on the right of (22) would instead give \(\|\mathcal L_N\|_{L^q}=O(g_NN)\); this still closes the coherent bound whenever \(g_N=o(a_N\sqrt N)\). This counting hypothesis allows Poisson-size fluctuations and does not impose Sine correlations.

The available SYK mesoscopic law does not prove (22) at its smallest scales. An unnormalized density bound at each fixed \(N\) is also insufficient unless its constants and higher counting moments are controlled uniformly. The elementary inequality
\(\mathcal L_N(w)\le\sqrt{D\,|\operatorname{Im}s_N(w)|/|\operatorname{Im}w|}\)
retains an exponential factor and cannot close (3).

## Scope

The new estimate separates two issues. The actual quartic structure makes the adaptive coherent drift sufficiently small in operator norm. What is still needed for its microscopic signed contraction is a sufficiently mild upper bound on absolute spectral resolvent mass, or the weaker mixed estimate (19). This is a different target from proving that the coherent velocity is pointwise constant on neighboring levels.

The displayed quantitative statement retains the \(X\) cutoff. The subsequent [inverse-moment theorem](coherent-inverse-moment.md) justifies uncut identities at sufficiently large fixed \(N\), but does not provide uniform normalized inverse-moment constants. The later [coherent-cutoff estimate](coherent-cutoff.md) removes the cutoff directly at the bounded covariance level with error \(a_N^{-1}e^{-cN^2+O_p(N)}\). Thus the absolute-trace hypothesis controls the full coherent term. The [resolvent-mass note](resolvent-mass.md) controls its positive-order source derivatives and reduces the remaining insertion to a real background mixed moment. [Background cancellation](background-cancellation.md) then retains this term in a combined residual criterion, avoiding a separate background-vanishing requirement. The residual unitary comparison remains open.

## Source

* [Translation Ward](translation-ward.md), equations (14) and (20): the exact adaptive drift and cutoff-aware coherent contraction.
* [Quartic norm concentration](quartic-norm-concentration.md): the signed matching tensor and \(\operatorname{Var}Y\le14y_N^2/M\).
* [Supplied Benigni–Cipolloni source](../input/arxiv-2608.03771v3/source/main.tex), the deterministic quartic operator estimate used in its isotropic local law: \(\|\sum_A\theta_AQ_A\|\le C N\|\theta\|_2\).
* [Tropp, *User-friendly tail bounds for sums of random matrices*, arXiv:1004.4389v7](https://arxiv.org/abs/1004.4389v7), Theorem 4.1: conditional Gaussian-series norm control. The variance computation (9) and the decoupling step (8) are specific derivations in this note.
