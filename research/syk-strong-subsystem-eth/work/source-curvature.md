# Source curvature and exact eigenstate slopes

Status: deterministic identities and a quantitative sufficient criterion for the exact diagonal observable. No required source-rigidity or curvature estimate is asserted for quartic SYK. The microscopic denominators are retained throughout.

The subsequent [global degeneracy theorem](global-degeneracy-curvature.md) proves that, for every fixed Hermitian source $A$, the iid selected-sector pencil $H(J)+tA$ is simple for all real $t$ almost surely. Thus the simple-branch interval assumptions below are automatic for each fixed source in this ensemble. The quantitative curvature bounds remain unproved; the general deterministic statements below retain their original hypotheses.

## Setup

Work in the selected positive-parity sector, of dimension $D$, and set

$$
H_t=H+tA,\qquad A=i\gamma_1\gamma_2,\qquad A^2=I.
$$

Order the eigenvalues increasingly as $\lambda_1(t),\ldots,\lambda_D(t)$, and let $\psi_j(t)$ be normalized eigenvectors. On an interval where the relevant level is simple, put

$$
a_j(t)=\lambda_j'(t)=\langle\psi_j(t),A\psi_j(t)\rangle,
\qquad
w_{jk}(t)=|\langle\psi_j(t),A\psi_k(t)\rangle|^2.
$$

The normalization of $A$ gives the exact row identity

$$
\sum_{k\ne j}w_{jk}(t)=1-a_j(t)^2.
$$

All formulas below are deterministic for a fixed disorder realization. Statements on a source interval require simplicity there. A concrete gap condition ensuring this for a tracked level is given below; no uniform absence of crossings is being assumed without that condition.

## Positive curvature susceptibility

Differentiating the eigenvector equation in the parallel gauge gives

$$
\lambda_j''(t)
=2\sum_{k\ne j}\frac{w_{jk}(t)}
{\lambda_j(t)-\lambda_k(t)}.
$$

The positive quantity controlling its absolute value is

$$
\chi_j(t)=\sum_{k\ne j}
\frac{w_{jk}(t)}{|\lambda_j(t)-\lambda_k(t)|},
\qquad
|\lambda_j''(t)|\le2\chi_j(t).
$$

This retains the matrix-element weights rather than replacing every denominator by the nearest gap. It has an exact positive, punctured-resolvent representation. Let $Q_j=I-|\psi_j\rangle\langle\psi_j|$, with the source parameter temporarily suppressed. Then

$$
\boxed{\quad
\chi_j=\frac2\pi\int_0^\infty
\langle A\psi_j,\,
Q_j((H_t-\lambda_j)^2+\eta^2)^{-1}Q_j
A\psi_j\rangle\,d\eta.
\quad}
$$

The integrand is

$$
\frac1\eta\operatorname{Im}
\langle A\psi_j,(H_t-\lambda_j-i\eta)^{-1}A\psi_j\rangle
-\frac{a_j^2}{\eta^2}
=\sum_{k\ne j}\frac{w_{jk}}{(\lambda_j-\lambda_k)^2+\eta^2}.
$$

The subtraction removes the exact eigenstate pole; it cannot be omitted or estimated by a smooth density. Integration gives $1/|\lambda_j-\lambda_k|$ term by term.

If $\zeta_j=\sum_{k\ne j}w_{jk}/(\lambda_j-\lambda_k)^2$ is the fidelity susceptibility, then

$$
\chi_j\le\sqrt{(1-a_j^2)\zeta_j}.
$$

This is another exact weighted bound, but no uniform control of $\zeta_j$ is supplied here.

## Odd source displacement

For a simple branch on $[-h,h]$, Taylor's formula with integral remainder gives

$$
\begin{aligned}
\frac{\lambda_j(h)-\lambda_j(-h)}{2h}-a_j(0)
=\frac1{2h}\int_0^h(h-t)
\bigl(\lambda_j''(t)-\lambda_j''(-t)\bigr)\,dt.
\end{aligned}
$$

This exact form is useful if a source symmetry controls the *odd part of the curvature*. It allows cancellation between positive and negative source values. A bound using only positivity is

$$
\boxed{\quad
\left|a_j(0)-\frac{\lambda_j(h)-\lambda_j(-h)}{2h}\right|
\le\frac1h\int_{-h}^{h}(h-|t|)\chi_j(t)\,dt.
\quad}
$$

Thus controlling the odd displacement at a finite source does not by itself control the slope at zero. The required additional estimate is an integrated, gap-weighted curvature bound on the same branch.

## A sufficient rigidity criterion

Suppose that, on a high-probability event, all levels with $\lambda_j(0)\in[-1,1]$ remain simple for $|t|\le h_{0,N}$ and admit comparison curves $b_j(t)$ satisfying

$$
b_j(t)=b_j(-t),\qquad
\sup_{j,\,|t|\le h_{0,N}}
|\lambda_j(t)-b_j(t)|\le\delta_N.
$$

Only the endpoint estimates at the chosen $\pm h$ are needed for the following bound. Define

$$
\mathcal C_N(h)=
\max_{\lambda_j(0)\in[-1,1]}
\frac1h\int_{-h}^{h}(h-|t|)\chi_j(t)\,dt.
$$

Then, for every $0<h\le h_{0,N}$,

$$
\boxed{\quad
\max_{\lambda_j(0)\in[-1,1]}|a_j(0)|
\le\frac{\delta_N}{h}+\mathcal C_N(h).
\quad}
$$

In particular, if $\chi_j(t)\le B_N$ uniformly on those branches, then $\mathcal C_N(h)\le hB_N$. Choosing $h$ near $\sqrt{\delta_N/B_N}$ gives the familiar square-root tradeoff. A convenient sufficient pair of conditions is

$$
\delta_NB_N\longrightarrow0,
\qquad
\frac{\delta_N}{h_{0,N}}\longrightarrow0.
$$

They imply the desired maximum slope tends to zero. One can use $h=\min(h_{0,N},\sqrt{\delta_N/B_N})$; the bound is at most $2\sqrt{\delta_NB_N}+2\delta_N/h_{0,N}$, with the evident convention when $B_N=0$.

If the comparison curves have a small odd part instead of exact evenness, an additional term
$\max_j|b_j(h)-b_j(-h)|/(2h)$ is retained. Evenness merely in distribution does not supply the samplewise endpoint estimate needed here.

This criterion concerns exact eigenvalue branches and therefore targets the original diagonal supremum. It is not a mesoscopic trace or coherent-window criterion. Neither of its quantitative inputs has been proved in this exploration.

## What the nearest-gap bound actually costs

Let

$$
g_j=\min_{k\ne j}|\lambda_j(0)-\lambda_k(0)|.
$$

Weyl's inequality and $\|A\|=1$ give a gap of at least $g_j-2|t|$ for $|t|<g_j/2$. This also guarantees the relevant ordered branch remains simple. The involution row identity gives

$$
\chi_j(t)\le
\frac{1-a_j(t)^2}{g_j-2|t|}
\le\frac1{g_j-2|t|}.
$$

The resulting explicit curvature cost is

$$
\frac1h\int_{-h}^{h}\frac{h-|t|}{g_j-2|t|}\,dt
=1-\frac{g_j-2h}{2h}
\log\frac{g_j}{g_j-2h},
\qquad 0<h<g_j/2.
$$

It is $h/g_j+O(h^2/g_j^2)$ for $h/g_j\to0$, and is at most $2h/g_j$ when $h\le g_j/4$. Hence a rigidity error $\delta_N$ controls the slope by this crude argument only when it is small relative to the relevant microscopic gap:

$$
|a_j(0)|\lesssim\sqrt{\delta_N/g_j}.
$$

Uniformity requires a corresponding statement about the minimum gap among the selected branches. Replacing $g_j$ by a macroscopic density scale would invalidate the argument. The weighted susceptibility criterion above is potentially weaker and more useful, but estimating it is a separate eigenvector-resolvent problem.

## Ky Fan curvature flux

Convexity supplies additional exact structure. Let

$$
S_r(t)=\sum_{j=1}^r\lambda_j(t),\qquad
\mathcal K_r(t)=-S_r''(t),\qquad
\mathcal K_0=\mathcal K_D=0.
$$

The bottom Ky Fan sum is concave. Cancellation of all internal eigenvalue pairs gives the explicit nonnegative flux

$$
\boxed{\quad
\mathcal K_r
=2\sum_{i\le r<k}
\frac{w_{ik}}{\lambda_k-\lambda_i}\ge0,
\qquad
a_j'=\mathcal K_{j-1}-\mathcal K_j.
\quad}
$$

There is an exact gap-weighted conservation law:

$$
\boxed{\quad
\sum_{r=1}^{D-1}
(\lambda_{r+1}-\lambda_r)\mathcal K_r
=D-\sum_{j=1}^D a_j^2.
\quad}
$$

To prove it, interchange the sums. Every pair $i<k$ contributes its weight times
$\sum_{r=i}^{k-1}(\lambda_{r+1}-\lambda_r)/(\lambda_k-\lambda_i)=1$.
The remaining expression is $2\sum_{i<k}w_{ik}$, which equals the right-hand side by $A^2=I$.

This identity explains why a convexity-only estimate should not discard its rank dependence. The positive Ky Fan curvatures contain the aggregate off-diagonal mass of all states across a cut. To recover one slope one takes the difference of neighboring fluxes, where substantial cancellation can occur. Bounding the two fluxes separately loses that cancellation. The weighted identity controls an average diagonal square; it does not turn that average into the largest diagonal.

The source route therefore has a precise next target: a samplewise odd spectral-displacement estimate together with useful control of the weighted curvature, or of its odd-in-source cancellation. A signed spectral average, distributional source symmetry, or ordinary mesoscopic rigidity alone does not furnish those inputs.
