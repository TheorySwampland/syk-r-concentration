# Local-source spectral flow

Status: the exact local diagonal is reduced to a source derivative, and the independent quartic law gives uniform near-evenness of the entire ordered source spectrum at scale $N^{-1}$. The sharper scale uses the subsequent cubic-specific coefficient bound. It controls finite source secants uniformly over all eigenvalue indices, but does not yet control the derivatives at zero; the precise missing quantity is an integrated microscopic curvature remainder. The derivation has not received independent review.

The later [global degeneracy theorem](global-degeneracy-curvature.md) makes the simple-source-branch requirement automatic: for each fixed Hermitian $A$, almost surely all ordered branches of $H+tA$ are simple and real analytic for every real $t$. It gives no quantitative minimum gap or bound on the signed remainder below.

The [entry](../ENTRY.md) was reread in full. The [realized resonant-kernel obstruction](resonant-kernel-obstruction.md) is taken as established rather than revisited. Because that obstruction concerns coherent quasimodes, this route works directly with exact eigenvalues and their derivatives.

## Exact source

Work in the prescribed positive-parity sector, of dimension $D=2^{N/2-1}$, and put

$$
A=i\gamma_1\gamma_2,
\qquad H_t(J)=H(J)+tA.
$$

Let $\lambda_1(J,t)\le\cdots\le\lambda_D(J,t)$ be the ordered eigenvalues. At the almost-surely simple spectrum at $t=0$, Hellmann–Feynman gives

$$
a_j(J):=\langle\psi_j,A\psi_j\rangle
=\partial_t\lambda_j(J,0).
$$

Thus the one-mode strong diagonal target asks for these derivatives to vanish uniformly over the central indices. This identification retains the exact microscopic eigenvalue branches.

## An independent symmetry-breaking block

Fix one Majorana label $r\notin\{1,2\}$. Split the independent Gaussian coefficients into

$$
H=H_{\bar r}+H_r,
$$

where $H_r$ contains precisely the quartic supports containing $r$, while $H_{\bar r}$ contains the remaining supports. These two coefficient families are independent.

The antiunitary $T_r$ constructed in [hyperpfaffian-dephasing.md](hyperpfaffian-dephasing.md) preserves positive parity and obeys

$$
T_rH_{\bar r}T_r^{-1}=H_{\bar r},
\qquad T_rH_rT_r^{-1}=-H_r,
\qquad T_rAT_r^{-1}=-A.
$$

Write $g$ for the real Gaussian coefficient vector of $H_r$. Conditional on $H_{\bar r}$, ordered spectra therefore satisfy exactly

$$
\boxed{\quad
\lambda_j(g,t)=\lambda_j(-g,-t).
\quad}
\tag{1}
$$

In particular, the conditional mean $\mathbb E_g\lambda_j(g,t)$ is an even function of $t$. The source-odd response

$$
F_j(g,t)=\lambda_j(g,t)-\lambda_j(g,-t)
$$

is odd under $g\mapsto-g$, and has conditional mean zero for every index and source value.

At $g=0$, the spectrum is exactly even in the source. Whenever its level is simple, its slope at zero is therefore exactly zero. The actual independent quartic model is the symmetry-breaking Gaussian perturbation of this pencil, rather than a perturbation whose size can be compared with microscopic spacings.

## Uniform near-evenness theorem

**Proved.** For every fixed $h_0<\infty$, there are constants $C,c>0$ such that

$$
\boxed{\quad
\Pr\!\left[
\sup_{|t|\le h_0}\max_{j\le D}
|\lambda_j(J,t)-\lambda_j(J,-t)|
>C N^{-1}
\right]\le Ce^{-cN}.
\quad}
\tag{2}
$$

The estimate includes all ordered eigenvalues, rather than only a typical index or a trace statistic. It is valid whether or not eigenvalues become degenerate away from zero.

### Conditional Gaussian Lipschitz bound

Let $M=\binom N4$. Factoring out $\gamma_r$, the difference between two realizations of $H_r$ is a Hermitian cubic Clifford sum with real coefficients, up to a scalar phase and multiplication by a unitary. The sharper deterministic estimate from [cubic-coefficient-norm.md](cubic-coefficient-norm.md) gives

$$
\|H_r(g)-H_r(g')\|_{
\mathrm{op}}
\le\frac{C_3\sqrt N}{\sqrt M}\|g-g'\|_2
\le C N^{-3/2}\|g-g'\|_2.
\tag{3}
$$

The cubic supports here omit $r$; restricting the coefficient family does not weaken that deterministic estimate. The fixed matrix $H_{\bar r}+tA$ is immaterial to the bound.

Weyl's inequality makes every ordered eigenvalue $\sigma_N$-Lipschitz in $g$, where $\sigma_N\le CN^{-3/2}$. The odd response $F_j(g,t)$ is consequently $2\sigma_N$-Lipschitz. Its conditional mean is zero by (1). Gaussian concentration gives

$$
\Pr_g\bigl(|F_j(g,t)|>u\mid H_{\bar r}\bigr)
\le2\exp\!\left(-\frac{u^2}{8\sigma_N^2}\right).
\tag{4}
$$

Choose $u=K\sigma_N\sqrt N$ with a sufficiently large fixed $K$. The exponential index count $D=\exp((\log2)N/2+O(1))$ is absorbed by (4). To cover $|t|\le h_0$, use a grid of spacing proportional to $u$. Since $\|A\|=1$, each ordered eigenvalue is one-Lipschitz in $t$, and $F_j$ is two-Lipschitz. The grid has only $O_{h_0}(N)$ points. Increasing the fixed constant absorbs this polynomial factor and interpolation error. The conditional bound is uniform in $H_{\bar r}$, so averaging it proves (2).

### Uniform finite-source response

For any deterministic $0<h_N\le h_0$, (2) implies

$$
\boxed{\quad
\max_j\left|
\frac{\lambda_j(J,h_N)-\lambda_j(J,-h_N)}{2h_N}
\right|
=O_{\Pr}\!\left(\frac{N^{-1}}{h_N}\right).
\quad}
\tag{5}
$$

In particular, the symmetric secant slopes vanish uniformly when $h_NN\to\infty$. At the natural source scale $h_N\asymp N^{-1/2}$ their maximum is $O_{\Pr}(N^{-1/2})$.

This is an exact ordered-spectrum response estimate at a shrinking source scale. It is not a derivative estimate. Avoided crossings can redistribute the branch response within the source interval while preserving (5).

The same proof applies to any fixed nontrivial Hermitian even Clifford monomial $A_S$. In general $T_rA_ST_r^{-1}=(-1)^{|S|/2+\mathbf1_{r\in S}}A_S$: choose $r\in S$ when $|S|$ is divisible by four, and $r\notin S$ when $|S|$ is two modulo four. The incident quartic coefficient block still factors into a cubic sum. A finite union therefore extends (2)–(5) to the fixed local observable family used for subsystem ETH. It does not extend the derivative conclusion without the corresponding curvature estimates.

## The derivative criterion

The complete deterministic identities are recorded in [source-curvature.md](source-curvature.md). On an interval where the ordered branch is simple, write

$$
\chi_j(t)=\sum_{k\ne j}
\frac{|A_{jk}(t)|^2}{|\lambda_j(t)-\lambda_k(t)|}.
$$

The exact symmetric-secant remainder is

$$
\frac{\lambda_j(h)-\lambda_j(-h)}{2h}-a_j(0)
=\frac1{2h}\int_0^h(h-s)
\bigl(\lambda_j''(s)-\lambda_j''(-s)\bigr)\,ds.
\tag{6}
$$

Only the source-odd curvature enters this identity. The curvature itself is

$$
\lambda_j''(t)
=2\sum_{k\ne j}\frac{|A_{jk}(t)|^2}{\lambda_j(t)-\lambda_k(t)},
$$

so a positive upper bound retains the microscopic denominators:

$$
\left|a_j(0)-\frac{\lambda_j(h)-\lambda_j(-h)}{2h}\right|
\le\frac1h\int_{-h}^h(h-|t|)\chi_j(t)\,dt.
\tag{7}
$$

Combining the new iid estimate with (7), a sufficient additional condition is a source window $h_N\le h_0$ on which the relevant branches are simple and

$$
\frac{N^{-1}}{h_N}\longrightarrow0,
\qquad
\max_{j:\,|\lambda_j(0)|\le1}
\frac1{h_N}\int_{-h_N}^{h_N}(h_N-|t|)\chi_j(t)\,dt
\xrightarrow{\Pr}0.
\tag{8}
$$

Alternatively, it is enough to control the absolute value of the signed remainder in (6); that can be weaker than controlling (7). Neither estimate has been proved here.

For example, a uniform susceptibility bound $\chi_j(t)\le B_N$ would give

$$
\max_{j\text{ central}}|a_j(0)|
\le C\frac{N^{-1}}{h_N}+h_NB_N
$$

on the common event. Choosing the source width optimally would require $B_N=o(N)$, as well as an admissible simple-branch interval containing that width. This is a sufficient hypothesis, not an established property of SYK. Replacing $B_N$ by a reciprocal nearest-level spacing makes the requirement much stronger and exposes the microscopic gap cost rather than eliminating it.

The punctured-resolvent identity in the curvature record gives a positive representation of $\chi_j$ with the eigenstate pole explicitly removed. No mesoscopic resolvent estimate is substituted for that identity near zero spectral resolution.

Subsequent continuation: [source-regularization.md](source-regularization.md) proves that the positive triangular curvature cost cannot vanish at widths $h_N\asymp N^{-1/2}$ or larger, despite the small symmetric secants. It also quantifies the loss from random-source smoothing. The remaining positive-curvature option requires a smaller source width, while a signed-curvature approach must preserve its microscopic cancellation.

## Convexity and Gaussian symmetry do not finish the argument

Ky Fan sums have one-sided curvature and yield exact cross-cut susceptibility identities. However, recovering an individual slope requires differences of adjacent cumulative derivatives. The identity

$$
\sum_{r=1}^{D-1}(\lambda_{r+1}-\lambda_r)
\left[-\left(\sum_{j\le r}\lambda_j\right)''\right]
=D-\sum_j a_j^2
$$

shows that an averaged positive curvature budget can be almost maximal while a small number of slopes remain large. The curvature record gives its derivation and the precise rank cost of bounding the cumulative terms separately.

The new conditional symmetry is stronger than merely knowing the disorder-averaged source density is even: it supplies the simultaneous ordered-spectrum estimate (2). Nevertheless, differentiating that bound without controlling (6) would discard the exact microscopic information on which this task depends. The current advance is uniform finite-source response and an explicit derivative criterion; all-slope concentration remains unresolved.
