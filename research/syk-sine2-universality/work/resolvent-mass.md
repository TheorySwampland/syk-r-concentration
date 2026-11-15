# Resolvent mass and analytic subtraction

Date: 2026-11-15. Status: an unconditional microscopic derivative estimate for the coherent loop contribution, an exact subtraction of its real background, and a quantitative limitation of the available scalar inputs. No upper counting theorem at mean-spacing scale is proved.

Subsequent [background cancellation](background-cancellation.md) improves the subtraction to use only the original source moments and incorporates the real background into a combined residual criterion. Its separate vanishing is no longer required by that route. The original scalar alternatives below remain sufficient, and the residual unitary comparison remains open.

## Progress

The absolute trace requirement in [coherent drift](coherent-drift.md) can be bypassed for every positive-order derivative in the distinguished microscopic spectral variable. With its notation and normalization,

\[
\boxed{\quad
\frac{|\partial_{w_1}^{\,k}\mathcal C^{W,\chi}_{N,p}(\boldsymbol w)|}
{1+\mathbb E\mathcal R_N^{p+1}}
\le\frac{C_{p,k,K}}{a_NN^{3/2}},
\qquad k\ge1.
\quad}
\tag{1}
\]

This is a microscopic estimate: every \(w_j\) stays in a fixed compact subset of \(\mathbb C\setminus\mathbb R\), so the physical imaginary part is of order \(D^{-1}\). It uses the exact Ward reduction and the operator-norm estimate already proved in coherent-drift.md, with no microscopic local law. The superscript \(\chi\) initially denotes the retained coherent contribution. The cutoff-removal corollary below extends this estimate to the full coherent contribution, with a superexponentially small error.

The remaining part is a real, spectral-parameter-independent background insertion. It is not controlled merely by knowing all the derivatives in (1). The explicit construction below shows why polynomial-scale local laws and the loop normalization cannot automatically bound absolute microscopic resolvent mass.

## Convention

Write \(b_N=\pi Dd_N\), with \(d_N\) bounded above and below by positive constants,

\[
R_w=(b_NH-w)^{-1},\quad s_N(w)=\operatorname{Tr}R_w,
\quad \mathcal L_N(w)=\operatorname{Tr}|R_w|,
\]

\[
\Xi=\prod_{j=2}^p s_N(w_j),\qquad
\mathcal R_N=\max_{1\le j\le p}|s_N(w_j)|.
\]

Let \(\chi_N\) be the retained fixed-fraction cutoff in \(X\), and set

\[
A_N=\frac{\chi_NZ_W+(V\chi_N)W}{X}.
\]

This Hermitian matrix is independent of the spectral parameters. The exact identity and bound from coherent-drift.md are

\[
\mathcal C^{W,\chi}_{N,p}(\boldsymbol w)
=\frac{D}{a_NMb_N}\mathbb E[\operatorname{Tr}(A_NR_{w_1})\Xi],
\qquad
\|\|A_N\|\|_{L^q}=O_q(N^{5/2}).
\tag{2}
\]

All statements below concern this combined signed coherent contribution. They do not estimate its \(T^W\) and \(K^W\) pieces separately.

## Positive-order derivative

For Hermitian \(H\),

\[
\operatorname{Tr}|R_w|^2
=\frac{|\operatorname{Im}s_N(w)|}{|\operatorname{Im}w|}.
\tag{3}
\]

Since \(\partial_w^kR_w=k!R_w^{k+1}\), for \(k\ge1\),

\[
\begin{aligned}
|\operatorname{Tr}(A_NR_w^{k+1})|
&\le\|A_N\|\operatorname{Tr}|R_w|^{k+1}\\
&\le\frac{\|A_N\|\,|\operatorname{Im}s_N(w)|}{|\operatorname{Im}w|^k}.
\end{aligned}
\tag{4}
\]

There is no factor \(D^{1/2}\) here. The square of the resolvent kernel is integrable at large unfolded energy, unlike its absolute first power.

Differentiate (2), use (4), and apply Hölder to \(\|A_N\|\mathcal R_N^p\). The denominator satisfies

\[
\frac{(\mathbb E\mathcal R_N^{p+1})^{p/(p+1)}}{1+\mathbb E\mathcal R_N^{p+1}}\le1.
\]

Because \(D/b_N\asymp1\), \(M\asymp N^4\), this proves (1). Derivatives are taken only in \(w_1\); differentiating another argument also differentiates \(\Xi\) and is a different statement.

### Finite difference

For two nonreal parameters \(w,v\), the resolvent identity and scalar Cauchy–Schwarz give

\[
\begin{aligned}
|\operatorname{Tr}[A_N(R_w-R_v)]|
&\le |w-v|\,\|A_N\|\operatorname{Tr}|R_wR_v|\\
&\le\frac{|w-v|\,\|A_N\|}{\sqrt{|\operatorname{Im}w\operatorname{Im}v|}}
\sqrt{|s_N(w)s_N(v)|}.
\end{aligned}
\tag{5}
\]

Consequently the normalized difference between \(\mathcal C^{W,\chi}_{N,p}(w,w_2,\ldots)\) and \(\mathcal C^{W,\chi}_{N,p}(v,w_2,\ldots)\) is also \(O((a_NN^{3/2})^{-1})\), using a denominator whose maximum additionally includes \(|s_N(v)|\). This comparison is valid even when the two arguments lie in different half-planes.

### Removal of the cutoff

The [coherent cutoff theorem](coherent-cutoff.md) proves \(\mathbb P\{X<y_N/16\}\le Ce^{-cN^2}\). Every fixed spectral derivative of the omitted projected covariance contraction has the same type of deterministic bound as the undifferentiated one: each derivative only increases a resolvent power, whose norm stays bounded on the fixed nonreal compact set. The bound is \(C_{p,k,K}D^{p+1}/a_N\). Therefore

\[
\frac{|\partial_{w_1}^{\,k}\mathcal C^{W}_{N,p}(\boldsymbol w)|}
{1+\mathbb E\mathcal R_N^{p+1}}
\le\frac{C_{p,k,K}}{a_NN^{3/2}}
+\frac1{a_N}e^{-cN^2+O_{p,k,K}(N)},\qquad k\ge1.
\tag{5a}
\]

The finite-difference estimate extends in the same way. Thus these derivative and difference statements are unconditional for the full bounded projected covariance contribution when \(a_N\) is bounded below; they do not require uniform inverse moments of \(X/y_N\).

## Exact real-background subtraction

Fix \(v=i\), and define the real random variable

\[
B_N=\operatorname{Re}\operatorname{Tr}(A_NR_i).
\]

Because \(A_N\) is Hermitian and \(\operatorname{Im}R_i\) is positive,

\[
|\operatorname{Im}\operatorname{Tr}(A_NR_i)|
\le\|A_N\|\operatorname{Im}s_N(i).
\]

Together with (5), this gives an exact decomposition

\[
\operatorname{Tr}(A_NR_w)=B_N+E_N(w),
\qquad
|E_N(w)|\le C_K\|A_N\|\bigl(|s_N(w)|+|s_N(i)|\bigr)
\tag{6}
\]

on nonreal compact sets. Thus

\[
\mathcal C^{W,\chi}_{N,p}(\boldsymbol w)
=\frac{D}{a_NMb_N}\mathbb E[B_N\Xi]
+\text{an error of normalized size }O((a_NN^{3/2})^{-1}).
\tag{7}
\]

The unresolved term in (7) has no dependence on \(w_1\), although it can depend on the other parameters through \(\Xi\). For \(p=1\), it is a real scalar. This isolates precisely what an analytic-cancellation route must determine: the joint real-background moment, not the entire absolute trace.

At a mesoscopic anchor \(w_0=ib_N\eta_0\), the crude operator bound does give

\[
\left|\frac{D}{a_NMb_N}\mathbb E[\operatorname{Tr}(A_NR_{w_0})\Xi]\right|
\le\frac{C_p}{a_NN^{3/2}\eta_0}
\bigl(1+\mathbb E\mathcal R_N^{p+1}\bigr).
\tag{8}
\]

Here \(\|R_{w_0}\|\le(b_N\eta_0)^{-1}\) and \(\operatorname{Tr}|R_{w_0}|\le D/(b_N\eta_0)\). In particular the anchor is small for any polynomial \(\eta_0=N^{-\delta}\), \(\delta<3/2\). But \(w_0\) is exponentially far from the fixed compact sets in unfolded coordinates. Integrating (1) over that distance does not yield a useful bound, and (5) loses its fixed-compact constant. One cannot identify the background in (7) by silently interchanging these scales.

An approach based on differentiated loop equations would likewise have to restore their integration constants and intensity. The existing full-loop characterization theorem has not been applied to a hierarchy with these constants omitted.

## What the mesoscopic law directly supplies

Fix \(\varepsilon\in(0,1/2)\) and put \(\eta_*=N^{-1/2+\varepsilon}\). The supplied local law and its Gaussian concentration estimate imply, on an event \(\Omega_N\),

\[
\#\{i:|\lambda_i|\le r\}\le CDr,
\qquad \eta_*\le r\le1,
\tag{9}
\]

where

\[
\mathbb P(\Omega_N^c)\le C\exp[-cN^{5/2+3\varepsilon}].
\tag{10}
\]

To obtain this event, use the expected resolvent bound at the imaginary dyadic points \(ir\), then the source's concentration probability \(\exp(-cMr^3)\) with a fixed positive deviation. There are only \(O(\log N)\) such heights. The estimate at each height bounds the centered count because the Poisson kernel is at least \((2r)^{-1}\) on \([-r,r]\). Interpolation between adjacent dyadic heights changes only the constant.

For \(w\) in a fixed nonreal compact set, split \(\mathcal L_N(w)\) into \(|\lambda_i|\le\eta_*\) and its complement. Cauchy–Schwarz, (3), and (9) bound the inner part by \(C_K\sqrt{D\eta_*|s_N(w)|}\). Dyadic annuli between \(\eta_*\) and one each contribute a constant by (9), and the remaining tail contributes a constant using the deterministic total count \(D\). Hence, on \(\Omega_N\),

\[
\boxed{\quad
\mathcal L_N(w)
\le C_K\log N+C_K\sqrt{D\eta_*\,|s_N(w)|}.
\quad}
\tag{11}
\]

The exceptional event is harmless for each fixed moment here: \(\mathcal L_N(w),|s_N(w)|\le C_KD\), and (10) dominates every fixed power of \(D\). Thus, for example,

\[
\|\mathcal L_N(w)\|_{L^q}
\le C_{q,K}\log N
+C_{q,K}\sqrt{D\eta_*}\,\|s_N(w)\|_{L^{q/2}}^{1/2}+o(1).
\tag{12}
\]

Against the mixed normalization in coherent-drift.md, Hölder similarly yields at best a numerator of order

\[
\log N+\sqrt{D\eta_*}.
\]

The factor \(N^{-1/4+\varepsilon/2}\) improves the elementary \(\sqrt D\) bound, but the remaining growth is exponential. It does not make the coherent drift estimate vanish.

## A scalar obstruction to automatic closure

The following construction is not a SYK ensemble or a refutation of its conjecture. It shows that a polynomial-scale local density law, trace normalization, and bounded microscopic Stieltjes moments alone do not imply an absolute-trace bound.

Start from an even number \(D\) of symmetric standard-Gaussian quantiles,

\[
\lambda_j^{(0)}=\Phi^{-1}((j-1/2)/D),\qquad 1\le j\le D,
\]

and use \(b=\pi D\rho_G(0)\). Fix \(0<\theta<1\), let \(L\) be an even integer asymptotic to \(D^\theta\), and remove the \(L\) central quantiles. Replace them by \(L/2\) distinct positive levels and their negatives, at unfolded locations

\[
y_j=\sqrt L+\delta_j,
\qquad 0<\delta_j<L^{-1},
\]

where the \(\delta_j\) are distinct. The spectrum remains simple and trace zero. A final deterministic rescaling by \(1+o(1)\) can set its normalized second moment exactly to one; the error in that factor is exponentially small as a function of \(N\) when \(D=2^{N/2-1}\), and it does not affect the conclusions below.

Changing \(L\) atoms changes a normalized Stieltjes transform by at most

\[
\frac{2L}{D\eta},
\]

and its \(k\)-th spectral derivative by at most \(2k!L/(D\eta^{k+1})\). Therefore the modification is exponentially invisible at every fixed polynomial scale \(\eta\ge N^{-C}\). This observation applies to any initial spectral family satisfying a chosen polynomial-scale profile; retaining more terms of such a profile cannot detect the modification. For the explicit Gaussian-quantile base, its original Stieltjes error relative to the Gaussian law is at most \(\pi/(D\eta)\), by its \(D^{-1}\) Kolmogorov discrepancy and integration by parts.

Nevertheless, at microscopic arguments in a fixed nonreal compact set, the remaining outer quantiles contribute \(O(L^{-1})\) to the symmetrically paired Stieltjes transform. Indeed their unfolded positive locations are bounded below by a constant times their distance in index from the center. The new clusters contribute

\[
\sum_{j=1}^{L/2}\left(\frac1{y_j-w}+\frac1{-y_j-w}\right)
=\sum_{j=1}^{L/2}\frac{2w}{y_j^2-w^2}
\longrightarrow w.
\tag{13}
\]

Thus \(s_D(w)\to w\) uniformly on those compact sets, and every fixed power in the loop normalization stays bounded. But

\[
\mathcal L_D(w)\ge
\sum_{j=1}^{L/2}\left(|y_j-w|^{-1}+|-y_j-w|^{-1}\right)
\sim\sqrt L=D^{\theta/2}.
\tag{14}
\]

The large absolute mass lies at unfolded distances escaping to infinity. Its real contributions cancel in \(s_D\), while the summed imaginary tail leaves a linear Nevanlinna term. This is exactly the kind of phenomenon that fixed-compact self-normalization does not exclude.

The construction also shows the need to distinguish the full SYK covariance identities from scalar consequences already extracted from them. It does not satisfy the actual Clifford/Gaussian coefficient structure. A successful new SYK argument must use that additional structure to exclude this behavior, rather than infer exclusion from the mesoscopic law alone.

## Remaining route

There are now two concrete alternatives for this coherent component:

* Prove the upper counting moments or absolute trace estimate in coherent-drift.md at scales below \(\eta_*\). The required upper bounds are weaker than level repulsion, but their uniform constants remain unavailable.
* Control the real-background moments \(\mathbb E[B_N\Xi]\) in (7), or show their cancellation with the remaining signed loop terms. All positive-order distinguished-variable derivatives are already small by (1); the integration constant is the unresolved part.

Neither alternative follows from a fixed-N finite central density, a high-probability norm bound, or the known mesoscopic insertion profile. The cutoff-removal theorem addresses an exceptional set and extends the derivative estimates to the full coherent contribution, but does not supply this scalar spectral estimate.

## Source

* [Coherent drift](coherent-drift.md): exact Ward reduction and the adaptive operator bound used in (2).
* [Coherent cutoff](coherent-cutoff.md): the \(e^{-cN^2}\) lower tail used to remove the cutoff in (5a).
* [Supplied Benigni–Cipolloni source](../input/arxiv-2608.03771v3/source/main.tex), Theorem `theo:locallaw` and concentration estimate `eq:concentsimple`: the dyadic event (9)–(10).
* [Stationary window](stationary-window.md): full normalized loop criterion, whose integration constants are retained in the target theorem.
