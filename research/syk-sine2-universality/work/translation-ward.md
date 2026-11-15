# Translation Ward identity

Date: 2026-11-15. The entry, continuation record, stationary-window note, coherent-mode note, and covariance probe were read before this continuation. This note derives an exact coefficient-space flow and quantitative integration-by-parts identities. The flow nearly preserves the Gaussian coupling law on the time needed for a candidate microscopic translation. Its action on microscopic spectral windows is not yet known to be a translation.

Subsequent work gives a [conditional microscopic drift bound](coherent-drift.md) that can bypass pointwise velocity constancy, and proves [fixed-dimensional inverse-moment existence](coherent-inverse-moment.md). The [coherent-cutoff theorem](coherent-cutoff.md) then removes the cutoff from bounded covariance contractions. The [resolvent-mass reduction](resolvent-mass.md) controls their distinguished-source derivatives but leaves a real background mixed moment, alongside the residual contact estimate.

## Notation

Use $H=M^{-1/2}\sum_AJ_AQ_A$, $M=\binom N4$, $D=2^{N/2-1}$, and $\tau=D^{-1}\operatorname{Tr}$. Write

\[
R^2=\tau H^2=|J|^2/M,\quad F=\tau H^3,\quad
B_4=P_4(H^2),\quad Y=\tau B_4^2,
\]

\[
a=F/R^2,\qquad W=B_4-aH,\qquad X=\tau W^2=Y-F^2/R^2.
\tag{1}
\]

Here $a$ denotes the random radial subtraction coefficient; the deterministic mobility remains $a_N$. Define

\[
y_N=\mathbb EY=\frac{12\binom{N-4}{2}}M\sim\frac{144}{N^2},
\qquad \beta_N=y_N/2\sim\frac{72}{N^2}.
\tag{2}
\]

The choice $\beta_N$ is the candidate central velocity scale. The [quartic insertion profile](quartic-insertion.md) proves the averaged central velocity $-\beta_N$ in probability on shrinking mesoscopic windows. None of the identities below assumes a microscopic profile.

Let $b_N=\pi Dd_N$, with $d_N$ deterministic and bounded above and below by positive constants. Use $h_i(w)=(b_N\lambda_i-w)^{-1}$ and $s_N(w)=\sum_i h_i(w)$ as in [stationary-window.md](stationary-window.md).

## Exact vector field

Set $c_A=\tau(Q_AH^2)$, so $B_4=\sum_Ac_AQ_A$. The coefficient-space vector field

\[
v_A=\sqrt M\,c_A=\frac M3\partial_{J_A}F
\tag{3}
\]

induces $dH[v]=B_4$. The cubic polynomial $F$ is harmonic: its monomials have distinct Gaussian labels, since repeated labels would leave the trace of a nontrivial quartic monomial. Thus $\Delta_JF=0$. Euler's identity gives $J\cdot\nabla F=3F$, and consequently

\[
\operatorname{div}v=0,\qquad J\cdot v=MF.
\]

For every smooth test with the necessary Gaussian integrability,

\[
\boxed{\quad\mathbb E[v\cdot\nabla\Psi]=M\mathbb E[F\Psi].\quad}
\tag{4}
\]

Remove the radial component:

\[
V=v-aJ.
\tag{5}
\]

Then

\[
dH[V]=W,\quad V\cdot J=0,\quad |V|^2=MX.
\tag{6}
\]

The function $a=F/R^2$ is homogeneous of degree one, hence $J\cdot\nabla a=a$. It follows that

\[
\operatorname{div}V=-(M+1)a,
\qquad J\cdot V-\operatorname{div}V=(M+1)a=:S_N.
\]

Therefore the radial-free Ward identity is

\[
\boxed{\quad\mathbb E[V\Psi]=\mathbb E[S_N\Psi],
\qquad S_N=(M+1)F/R^2.\quad}
\tag{7}
\]

Here $V\Psi$ means $V\cdot\nabla_J\Psi$. This is an identity under the exact coupling law. It does not condition on the eigenvalues, assume that $F$ is Gaussian, or assume independence between $F$ and any local statistic.

## Size of the score

The known exact variance is $\mathbb EF^2=36\binom{N-4}{2}/M^2$. Gaussian radial decomposition gives

\[
\mathbb E(F/R^2)^2
=\frac{\mathbb EF^2}{(1+2/M)(1+4/M)},
\]

and hence

\[
\boxed{\quad
\mathbb ES_N^2
=36\binom{N-4}{2}\frac{(M+1)^2}{(M+2)(M+4)}
=18N^2+O(N).
\quad}
\tag{8}
\]

For every fixed $q<\infty$, $\|F/R^2\|_{L^q}=O_q(N^{-3})$ and $\|S_N\|_{L^q}=O_q(N)$. One way to see this is to use the fixed third-chaos moment bound for $F$, then the independent radial factor $F=R^3\widehat F$. All fixed positive radial moments and the required ratios of them stay bounded as $M\to\infty$.

## A nearly measure-preserving finite flow

Let $\Phi_t$ be the flow of $V$ on coupling space. The identity $V\cdot J=0$ preserves $|J|$, so the flow is complete on every sphere of positive radius: its vector field is smooth on that compact sphere. The origin is fixed. No long-time escape assumption is needed.

Let $\gamma_M$ be standard Gaussian measure on the couplings. For total-variation distance in the convention $\|\mu-\nu\|_{\mathrm{TV}}=\sup_A|\mu(A)-\nu(A)|$, equation (7) yields

\[
\boxed{\quad
\|(\Phi_t)_*\gamma_M-\gamma_M\|_{\mathrm{TV}}
\le\frac{|t|}{2}\mathbb E|S_N|
\le3|t|\sqrt{\binom{N-4}{2}}
\frac{M+1}{\sqrt{(M+2)(M+4)}}.
\quad}
\tag{9}
\]

For completeness, for a bounded smooth $f$ the derivative of $\mathbb Ef(\Phi_tJ)$ equals $\mathbb E[S_N(J)f(\Phi_tJ)]$, by applying (7) to $f\circ\Phi_t$. Integrate in $t$ and use $\mathbb ES_N=0$. The same estimate extends to measurable tests. Equivalently, the pushforward of the signed measure $S_N\gamma_M$ preserves its variation norm under the invertible flow.

Take

\[
t_N(\theta)=\frac{\theta}{b_N\beta_N}.
\]

Then (9) gives

\[
\|(\Phi_{t_N(\theta)})_*\gamma_M-\gamma_M\|_{\mathrm{TV}}
=O\left(\frac{|\theta|N^3}{D}\right).
\tag{10}
\]

If the diagonal velocity $w_i=\langle u_i,Wu_i\rangle$ were $-\beta_N$ on a central window, this time would translate its unfolded positions by $-\theta$. Equation (10) supplies the near-invariance of the underlying measure needed for such a translation argument. The spectral velocity assertion is a separate requirement.

More precisely, a suitable integrated version would control, along this short flow, the error

\[
\sum_i\left(\frac{w_i}{\beta_N}+1\right)
\varphi'(b_N\lambda_i)
\tag{11}
\]

for every compactly supported smooth $\varphi$, together with the local counting needed to pass from these tests to point measures. Such control would imply translation stationarity of subsequential central limits without assuming a Sine law. A polynomial-scale fluctuation of $F$, or an annealed mesoscopic value of $\tau[WP_\eta(H)]$, does not itself prove (11).

## Resolvent Ward remainder

For $\Psi=\prod_{j=1}^p s_N(w_j)$, define $\partial_{\mathrm{tr}}=\sum_{j=1}^p\partial_{w_j}$ and

\[
E_N(w)=\sum_i(w_i+\beta_N)h_i(w)^2,
\qquad
\mathfrak E_N(\boldsymbol w)=\sum_{j=1}^p E_N(w_j)
\prod_{\ell\ne j}s_N(w_\ell).
\]

Differentiating a resolvent along $dH[V]=W$ gives the exact identity

\[
V\Psi=b_N\beta_N\partial_{\mathrm{tr}}\Psi
-b_N\mathfrak E_N(\boldsymbol w).
\]

Consequently,

\[
\boxed{\quad
\mathbb E\partial_{\mathrm{tr}}\Psi
=\mathbb E\left[\frac{S_N}{b_N\beta_N}\Psi\right]
+\frac1{\beta_N}\mathbb E\mathfrak E_N(\boldsymbol w).
\quad}
\tag{12}
\]

The first term has coefficient $L^q$ norm $O_q(N^3/D)$ for every fixed $q$. The second is the precise unresolved microscopic velocity defect. This formula replaces the assertion that a broad coherent fluctuation automatically randomizes the local spectral origin.

## Weighted cancellation of a large common covariance

The candidate common covariance from the $W$ projection would have scaled amplitude

\[
r_N(J)=\frac{D\beta_N^2}{a_NMX}.
\tag{13}
\]

On $X\asymp N^{-2}$ it has order $D/(a_NN^6)$, which may diverge exponentially. Translation stationarity of a limiting process alone would not justify multiplying an unquantified vanishing derivative by $r_N$. A quantitative weighted Ward identity is needed.

The derivative of $X$ has a useful exact bound. Along $V$,

\[
VR^2=0,\qquad VF=3X,
\]

\[
VW=P_4(HW+WH)-\frac{3X}{R^2}H-aW,
\]

and therefore

\[
\boxed{\quad VX=4\tau(HW^2)-2aX,\qquad
|V\log X|\le6\|H\|\quad(X>0).\quad}
\tag{14}
\]

For the bound, use $|a|\le\|H\|$ and $|\tau(HW^2)|\le\|H\|X$. This relative derivative does not blow up as $X$ becomes small.

To avoid assuming any inverse moment of $X$, choose a smooth $\chi$ equal to zero on $[0,1/2]$ and one on $[1,\infty)$, with bounded derivative. Put $x_N\asymp N^{-2}$, $\chi_N=\chi(X/x_N)$, and $\widetilde r_N=\chi_Nr_N$, defined as zero where $X=0$. Applying (7) to the weighted test gives

\[
\boxed{\quad
\mathbb E[\widetilde r_N\partial_{\mathrm{tr}}\Psi]
=\mathbb E[\mathcal S_N^{\mathrm{wt}}\Psi]
+\frac1{\beta_N}\mathbb E[\widetilde r_N\mathfrak E_N(\boldsymbol w)],
\quad}
\tag{15}
\]

where

\[
\mathcal S_N^{\mathrm{wt}}
=\frac{r_N}{b_N\beta_N}
\left[\chi_N(S_N+V\log X)-V\chi_N\right].
\tag{16}
\]

The cutoff derivative is retained explicitly. On its transition region,

\[
|V\chi_N|=\left|\chi'(X/x_N)(X/x_N)V\log X\right|
\le C\|H\|.
\]

For each fixed $q$, $\|H\|_{L^q}=O_q(\sqrt N)$. An elementary proof bounds $\mathbb E\operatorname{Tr}H^{2m}\le D(2m-1)!!$ by Gaussian Wick contraction and operator norm one of every $Q_A$, then chooses $m\asymp\log D$. Combining this with (8), the support $X\ge x_N/2$, and $\beta_N\asymp x_N$ yields

\[
\boxed{\quad
\|\mathcal S_N^{\mathrm{wt}}\|_{L^q}
\le\frac{C_q}{a_N}\left(N^{-3}+N^{-7/2}\right).
\quad}
\tag{17}
\]

Thus the weighted score tends to zero when $a_N$ is bounded below. The exponentially large common-covariance amplitude is not, by itself, an obstruction to signed Ward cancellation.

For the normalization used in the loop criterion, put $\mathcal R_N=\max_j|s_N(w_j)|$. Hölder gives

\[
\frac{\mathbb E[|\mathcal S_N^{\mathrm{wt}}\Psi|]}{1+\mathbb E\mathcal R_N^{p+1}}
\le\|\mathcal S_N^{\mathrm{wt}}\|_{L^{p+1}}.
\]

The unresolved term in (15) is a signed, weighted velocity defect. An absolute bound on it would be sufficient but could again be stronger than necessary. Removing the cutoff requires control of the omitted region; high probability of $X\asymp N^{-2}$ alone does not automatically control products of microscopic resolvents there. The later [coherent-cutoff theorem](coherent-cutoff.md) supplies an exponential bound sufficient to remove the cutoff from the combined covariance contraction in (20).

## Actual coherent contraction

There is a further distinction between the hypothetical scalar covariance (13) and the actual rank-one projection in coefficient space. Its entries are

\[
K^{W}_{ij}=\frac{w_iw_j}{MX},\qquad
T^{W}_{ij}=\frac{|\langle u_i,Wu_j\rangle|^2}{MX}.
\tag{18}
\]

A common translation would have $K^W_{ij}=\beta_N^2/(MX)$ and $T^W_{ij}=\beta_N^2\delta_{ij}/(MX)$. A mesoscopic diagonal profile does not establish either the required microscopic diagonal constancy or the off-diagonal approximation for $T^W$.

The combined signed contraction nevertheless has its own exact identity. Write $R_w=(b_NH-w)^{-1}$ and $\Xi=\prod_{j=2}^p s_N(w_j)$. Define

\[
Z_W=VW-(S_N+V\log X)W.
\tag{19}
\]

Using $V\operatorname{Tr}(WR_w)=\operatorname{Tr}((VW)R_w)-b_N\operatorname{Tr}(WR_wWR_w)$ and applying the Ward identity with vector field $\chi_NV/X$ gives

\[
\begin{aligned}
&\mathbb E\frac{\chi_N}{X}\left[
\operatorname{Tr}(WR_wWR_w)\Xi
+\sum_{j=2}^p\operatorname{Tr}(WR_w)\operatorname{Tr}(WR_{w_j}^2)
\prod_{\substack{\ell\ge2\\\ell\ne j}}s_N(w_\ell)
\right]\\
&\qquad=\frac1{b_N}\mathbb E\left[
\operatorname{Tr}\left(\frac{\chi_NZ_W+(V\chi_N)W}{X}R_w\right)\Xi
\right].
\end{aligned}
\tag{20}
\]

All terms are integrable for fixed $N$ and nonreal arguments because the cutoff removes $X=0$. The first term on the left is the $T^W$ contraction; the remaining terms are the $K^W$ contact contractions. Multiplication by $D/(a_NM)$ supplies their normalization in the stationary-window loop equation.

Equation (20) eliminates the adaptive coherent covariance in favor of an explicit direction-variation drift. It makes no translation-stationarity assumption. It also makes no claim that the right side is small: its microscopic weighted resolvent estimate is presently missing. It can be preferable to separating the two large left-hand terms in absolute value.

## Present conclusion

The Gaussian measure admits an explicit radial-free flow whose full-law change is $O(N^3/D)$ on the candidate microscopic translation time. The unweighted and covariance-weighted score terms are quantitatively controlled, including derivatives of a cutoff in $X$. This is stronger than merely observing polynomial coherent fluctuations and does not rely on their independence from local eigenvalues.

What remains is the spectral response of that flow. Even the concentrated mesoscopic central velocity does not imply a nearly common microscopic velocity, and stationarity without a rate does not cancel an exponentially large covariance coefficient. Equations (12), (15), and (20) give three precise signed remainders for further work. None is currently shown to vanish at the requested scale, so local translation stationarity and the Sine$_2$ limit remain unresolved.
