# Polynomial resonant width cannot amplify Schur damping

Status: at every fixed polynomial spectral resolution, the localized damping coefficient is asymptotically only the trivial value $\eta$ if the real-pencil resonant width grows as any positive power of $L$. This is a quantitative obstruction for the actual quartic Gaussian bath, not only a comparison model. It leaves slower-growing resonant widths open. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. The result uses the complementary current bounds in [channel-schur-damping.md](channel-schur-damping.md), the exact damping coefficient in [localized-damping-frame.md](localized-damping-frame.md), and the supplied mesoscopic counting law.

## Statement

Use either the full deterministic Schur construction of [gaussian-schur-reconstruction.md](gaussian-schur-reconstruction.md) or its broad-source restriction with fixed original-energy radius $R>E_*$. Let $r=1,2$, $\Phi_r=\Sigma_3^r$, $K=\sqrt L G$, and write

$$
A=\lambda_4^r K,\qquad
S(a+i\eta)=W^\dagger(D_{\rm c}-a-i\eta)^{-1}W,
$$

with the obvious restriction of $A$ in the broad-source case. Set

$$
T=A-a-\operatorname{Re}S,\qquad
\mathcal D=\eta I+\operatorname{Im}S,\qquad
P_w=\mathbf1_{[-w,w]}(T).
$$

For $P_w\ne0$, the maximal full Loewner coefficient is

$$
g_*(a,\eta,w)
=\sup\{g:\mathcal D\ge gP_w\}
=\|P_w\mathcal D^{-1}P_w\|^{-1}.
$$

Fix $0<\alpha<1/2$, $\beta>0$, and $E_*<\infty$. On events of probability tending to one, uniformly over

$$
|a|\le E_*\sqrt L,\qquad L^{-\beta}\le\eta\le1,\qquad w\ge L^\alpha,
$$

one has $P_w\ne0$ and

$$
\boxed{\quad
1\le\frac{g_*(a,\eta,w)}{\eta}
\le1+C_{\alpha,\beta,E_*}L^{-2\alpha}.
\quad}
\tag{1}
$$

The constant can also depend on the fixed broad-source radius when that representation is used. Thus the combination $g_*/\eta\to\infty$, $w\to\infty$ required by the preceding criterion cannot be achieved with polynomially growing $w$ at polynomially small $\eta$.

The conclusion does not exclude, for example, $w=\log\log L$. No bound in (1) is asserted for such a width.

## Complementary spectral moment

The established current argument gives, for every fixed integer $m\ge0$,

$$
\|W\|\le C,\qquad
\|(D_{\rm c}\,\cdot-\cdot\,A)^mW\|\le C_m.
\tag{2}
$$

These bounds hold uniformly on the same Jacobian event. In the full construction, replacing the right generator $K$ by $\lambda_4^rK$ changes it by an $O(1)$ operator, since $\|K\|=O(L)$ and $1-\lambda_4^r=O(L^{-1})$. The change commutes with $K$, so the fixed-order binomial expansion used for the broad-source construction remains bounded. The induction through the complementary compression is identical to equations (12)–(13) of [channel-schur-damping.md](channel-schur-damping.md).

Let $v$ be a unit source eigenvector, $Av=(a+b)v$, with $b>0$. Equation (2) gives

$$
\|(D_{\rm c}-a-b)^mWv\|\le C_m.
$$

Splitting the complementary spectral measure into $|x-a-b|\le b/2$ and its complement yields

$$
\|(D_{\rm c}-a-i\eta)^{-1}Wv\|^2
\le\frac C{b^2}+\frac{C_m}{\eta^2b^{2m}}.
\tag{3}
$$

The adjoint resolvent satisfies the same estimate. Therefore

$$
\begin{aligned}
\|S(a+i\eta)v\|+\|S(a+i\eta)^\dagger v\|
&\le\frac Cb+\frac{C_m}{\eta b^m},\\
\langle v,\mathcal Dv\rangle
&\le\eta\left(1+\frac C{b^2}
+\frac{C_m}{\eta^2b^{2m}}\right).
\end{aligned}
\tag{4}
$$

This controls the real self-energy on $v$ as an operator vector, not merely its scalar expectation.

## A weakly damped vector inside the real-pencil window

Choose a source eigenvalue with

$$
b\in\left[\frac14L^\alpha,\frac12L^\alpha\right].
\tag{5}
$$

Such eigenvalues exist uniformly over the specified central $a$ with high probability, as justified below. Take a fixed integer $m>1+\beta/\alpha$. For $\eta\ge L^{-\beta}$, (4) becomes

$$
\|(T-b)v\|\le C_{\alpha,\beta}L^{-\alpha},
\qquad
\langle v,\mathcal Dv\rangle
\le\eta(1+C_{\alpha,\beta}L^{-2\alpha}).
\tag{6}
$$

If $w\ge L^\alpha$, every spectral value of $T$ outside $[-w,w]$ is at distance at least $w-b\ge L^\alpha/2$ from $b$. Hence

$$
\|(I-P_w)v\|
\le\frac{\|(T-b)v\|}{w-b}
\le C_{\alpha,\beta}L^{-2\alpha},
\qquad
\langle v,P_wv\rangle\ge1-C_{\alpha,\beta}L^{-4\alpha}.
\tag{7}
$$

In particular $P_w\ne0$. Testing the full inequality $\mathcal D\ge gP_w$ on this same vector gives

$$
g\le
\frac{\langle v,\mathcal Dv\rangle}
{\langle v,P_wv\rangle}
\le\eta(1+C_{\alpha,\beta}L^{-2\alpha}).
$$

Conversely $\mathcal D\ge\eta I$ always gives $g_*\ge\eta$. This proves (1). The argument does not replace the Loewner condition by a compressed lower bound; it tests exactly the full condition.

## Existence of the detuned source eigenvalue

Condition (5) is an interval of width comparable to $L^{-1/2+\alpha}$ in the variance-one spectrum of $G$. Its center stays in a fixed compact central interval, since $|a|\le E_*\sqrt L$ and $\lambda_4^r\to1$.

The supplied [Benigni–Cipolloni source](../input/arxiv-2608.03771v3/source/main.tex), its theorem labeled theo:locallaw and the quantitative counting corollary immediately following it, control these intervals uniformly in either parity sector. One can use smoothing resolution $h=L^{-1/2+\alpha/2}$ in original energy units. This lies above the required $(\log L)^\epsilon L^{-1/2}$ scale. The sharp-window smoothing error is

$$
O\!\left(L^{-\alpha/2}\log L\right)=o(1),
$$

and the fixed-order profile and fluctuation errors also tend to zero. The Gaussian density is bounded below on the compact center range. Thus every interval in (5) contains exponentially many source eigenvalues on the uniform local-law event. In the restricted construction those intervals lie inside $Q_R$ for large $L$ because $R>E_*$.

This invokes the supplied mesoscopic counting theorem only to locate a source eigenvalue. No microscopic gap estimate or source eigenvector statement is used.

## Consequence

The localized Schur criterion survives the earlier broad-band obstruction only if its width and damping resolution are coordinated. At polynomial damping resolution, taking a polynomially expanding resonant subspace again includes source states whose complementary spectral weight is far from the tested energy. Their real-pencil location remains inside that subspace, while their damping is almost exactly $\eta$.

The obstruction rules out a specific parameter range, not the positive residual-frame route. A slower width may still have enough spectral tails to produce $g_*/\eta\to\infty$, and the current fixed-order estimate does not decide that possibility. Any proposed quantitative proof should state its width and resolution together.

There is a direct restriction on the current sufficient upper estimate itself. To make

$$
C\left(\eta/g+\eta/w+w^{-2}\right)
$$

of order $L^{-p}$ for any fixed $p>0$, its last term requires $w\ge cL^{p/2}$. Choose $0<\alpha<\min(p/2,1/2)$. For sufficiently large $L$ this width lies in (1), which forces $\eta/g\ge\eta/g_*=1-o(1)$ at polynomial resolution. Hence this particular estimate cannot certify polynomially small channel mass there. With subpolynomial widths, $w^{-2}$ is instead too large to supply the polynomial accuracy needed by the existing Gaussian-chaos observability bound.

This is a limitation of the displayed estimate, not a lower bound on the actual channel mass. Better control of the imaginary-block norm or a sharper resolvent block argument could avoid the $w^{-2}$ loss. Qualitative decay with slowly growing widths is not ruled out.
