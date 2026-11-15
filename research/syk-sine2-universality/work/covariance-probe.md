# Covariance probe

Run date: 2026-11-15. This is a finite-dimensional diagnostic of the local covariance assumptions in [the microscopic route](microscopic-route.md) and [the stationary-window criterion](stationary-window.md). It supplies no universality evidence at asymptotic resolution and no proof of either criterion.

## Result

At both permitted sizes, the adjacent-level interaction mobility \(DT_{ij}\) is close to one. The diffusion of the corresponding eigenvalue gap has nearly the same mobility. Raw diagonal diffusion \(DK_{ii}\) differs slightly because nearby eigenvalue noises are correlated; removing the radial mode changes the result negligibly at \(N=18\).

Every number below is the mean over 16 independent coupling samples. The uncertainty is the standard error computed from the 16 sample means, not from treating eigenvalues within a sample as independent.

| Quantity | \(N=10\), \(D=16\) | \(N=18\), \(D=256\) |
| --- | ---: | ---: |
| \(DK_{ii}\), four central levels | \(0.95173\pm0.00575\) | \(1.03459\pm0.00407\) |
| \(DT_{ij}\), three adjacent central pairs | \(1.00903\pm0.00336\) | \(1.00772\pm0.00253\) |
| \(DK_{ij}\), the same pairs | \(-0.05764\pm0.00336\) | \(0.02431\pm0.00280\) |
| \(Dg_{ij}\), gap diffusion mobility | \(1.00894\pm0.00548\) | \(1.00997\pm0.00473\) |
| \(T_{ij}/[(K_{ii}+K_{jj})/2]\) | \(1.06193\pm0.00605\) | \(0.97479\pm0.00462\) |
| \(T_{ij}/g_{ij}\) | \(1.00248\pm0.00747\) | \(0.99865\pm0.00462\) |

Here

\[
g_{ij}=\frac{K_{ii}+K_{jj}-2K_{ij}}2.
\]

For the gap \(\lambda_j-\lambda_i\), the instantaneous noise variance is \(2g_{ij}\) and the mutual repulsion is \(2T_{ij}/(\lambda_j-\lambda_i)\). Thus \(T_{ij}/g_{ij}=1\) is the unitary ratio after accounting for shared noise. It tests a less restrictive condition than setting \(K_{ij}=0\) for neighboring levels.

The pooled sample standard deviations of the pair ratio \(T_{ij}/g_{ij}\) were \(0.06170\) at \(N=10\) and \(0.03580\) at \(N=18\); its ranges were \([0.90919,1.18479]\) and \([0.92822,1.07909]\). The pooled standard deviations of \(DT_{ij}\) were \(0.02443\) and \(0.01911\). These describe finite-sample variation and should not be read as asymptotic rates.

At \(N=10\), the raw diagonal ratio is close to the trace-zero GUE finite-dimensional value \(D/(D-1)=16/15\). At \(N=18\), the positive covariance of adjacent noises is visible: the mean correlation coefficient is \(0.02351\), and it explains much of the discrepancy between raw diagonal and interaction mobilities. The origin and asymptotic behavior of this covariance have not been established by the probe.

The radial contribution to \(DK_{ii}\) averaged \(0.00401\) at \(N=10\) and \(1.5\times10^{-5}\) at \(N=18\). Removing it changes the mean gap ratio from \(1.00248\) to \(1.00407\), and from \(0.998647\) to \(0.998653\), respectively. The observed positive covariance at \(N=18\) therefore cannot be attributed to the radial contribution alone.

## Scale limitation

These sizes do not enter the small-anticommutation regime used in the asymptotic energy-width argument. In fact,

\[
\alpha_{10,4}=104/210\approx0.49524,
\qquad
\alpha_{18,4}=1512/3060\approx0.49412.
\]

Both are close to one half, so the exact averaged transition variance \(4\alpha R^2\) is close to its uniform-kernel value \(2R^2\). A mobility of order one is therefore unsurprising at these sizes. The data neither supports nor rules out eventual growth of a local mobility of order \(\sqrt N\), and does not determine the shape of the transition kernel.

The chosen four levels reached maximum absolute energy \(0.47056\) at \(N=10\) and \(0.02893\) at \(N=18\). The first selection occupies a substantial part of a 16-level spectrum; it should not be described as an asymptotically microscopic sample.

## Method

The [script](covariance-probe.py) constructs the exact positive-parity block of

\[
H=-\binom N4^{-1/2}\sum_{a<b<c<d}J_{abcd}\gamma_a\gamma_b\gamma_c\gamma_d,
\qquad J_{abcd}\sim\mathcal N(0,1).
\]

Jordan–Wigner Majoranas act by a bit flip and a phase. Every quartic monomial is stored as a signed permutation of the even-popcount computational basis, avoiding a dense matrix for each monomial. Only the Hamiltonian itself is diagonalized densely.

For each sample, the four eigenvalues of smallest absolute value are selected and sorted by energy. They are consecutive in the ordered spectrum. The script computes all quartic matrix elements within these four eigenvectors and then

\[
K_{ij}=M^{-1}\sum_A\langle u_i,Q_Au_i\rangle\langle u_j,Q_Au_j\rangle,
\qquad
T_{ij}=M^{-1}\sum_A|\langle u_i,Q_Au_j\rangle|^2.
\]

The adjacent-pair table contains three pairs per sample, giving 48 pairs at each size. The diagonal table contains 64 levels at each size. All individual records, covariance ratios, checks, and descriptive summaries are in [the JSON result](covariance-probe.json).

## Reproduction

The run used:

```sh
uv run --with numpy research/syk-sine2-universality/work/covariance-probe.py
```

The recorded environment is Python 3.14.6, NumPy 2.5.4, and macOS 27.2 on arm64. Pinning the recorded NumPy version is possible with:

```sh
uv run --with numpy==2.5.4 research/syk-sine2-universality/work/covariance-probe.py
```

The default seed rule is `20261115 + 1000 * N + sample_index`, with sample indices 0 through 15. The script supports only \(N=10,18\), defaults to 16 samples per size, and allows 8 or 12 through `--seed-count`. Every numerical-library thread environment variable is set to one before NumPy is imported. The measured run took approximately 1.0 second and peaked at 63.9 MiB resident memory.

## Internal check

The implementation checked every Majorana square and pair anticommutator, positive parity of every quartic action, and Hermiticity, involution, and zero trace of every quartic action. For every random sample it also checked Hermiticity and zero trace of \(H\), the exact normalization \(\tau H^2=\|J\|^2/M\), and the central eigenvector residual.

The largest normalization error was \(8.9\times10^{-15}\), the largest central eigenvector residual was \(6.4\times10^{-16}\), and every Hamiltonian was exactly Hermitian in the stored floating-point representation. Projected quartic matrix elements were Hermitian to \(3.7\times10^{-16}\). The identity \(T_{ii}=K_{ii}\), symmetry of \(T\), and positive semidefiniteness of the covariance after subtracting the exact radial component also passed.

These checks validate the representation and contractions used in this run. They do not validate a large-N universality assertion.

## Common translation target

The distinction between raw diagonal diffusion and gap diffusion matters for the sufficient criterion in [the stationary-window note](stationary-window.md). Separate absolute bounds on its contact and one-point covariance defects may be stronger than necessary if a local coherent translation mode survives. A simple exact covariance calculation explains the potential cancellation.

In that note's scaled notation, add a hypothetical common-translation covariance

\[
\Delta C_{ij}=r,\qquad \Delta U_{ij}=r\delta_{ij},\qquad r\ge0.
\]

This is what scalar matrix noise would contribute: all eigenvalues receive the same increment, and there is no extra off-diagonal repulsion. Its addition to the generator is \(\tfrac r2(\sum_i\partial_{y_i})^2\), and it changes no gap mobility. Its two resolvent defects are

\[
\Delta\mathcal A(w)=r s_N'(w),\qquad
\Delta\mathcal B(w,v)=r s_N(w)s_N'(v).
\]

Consequently their combined signed contribution to the full loop equation is exactly

\[
r\left(\sum_{j=1}^p\partial_{w_j}\right)
\mathbb E\prod_{j=1}^p s_N(w_j).
\]

For a translation-stationary limiting resolvent field with the appropriate covariance under translation and differentiability of these moments, this common-argument derivative vanishes. The individual absolute defects need not vanish. This supplies a concrete reason to investigate signed cancellations in the full loop equation before insisting on separate \(L^q\) control.

The SYK Hamiltonian has exact zero trace, so a literal global scalar-noise direction is absent. An approximately common translation of a small central window could still be compensated by other levels. The 16-sample probe does not establish such a mode or translation stationarity. The next theoretical target is to identify and control any coherent local covariance contribution, or its Ward cancellation, directly from SYK; the observed gap ratios only motivate examining this possibility.

### Next algebraic target

Let \(B_4=P_4(H^2)\) be the quartic Clifford projection already used in [the microscopic route](microscopic-route.md). The exact identities

\[
K\lambda^2=\frac DM\operatorname{diag}_{H}(B_4),\qquad
\|\nabla_J\tau H^3\|^2=\frac9M\tau B_4^2
\]

identify a candidate coherent mode beyond the radial one. Since \(\mathbb E\tau B_4^2=12\binom{N-4}{2}/M\), the expected gradient norm squared has order \(N^{-6}\). A mesoscopic relation between \(\operatorname{diag}_{H}(B_4)\) and a centered quadratic polynomial of the eigenvalues could therefore generate a smooth covariance mode whose central entries dominate \(D^{-1}\), while largely canceling from nearby gaps.

Subsequent analytic work establishes the [nonradial projection](coherent-mode.md), [norm concentration](quartic-norm-concentration.md), and [central mesoscopic mixed-trace profile and covariance lower bound](quartic-insertion.md). No pointwise approximation on adjacent eigenvectors or failure of the absolute contact criterion at microscopic arguments has been proved. The [translation Ward note](translation-ward.md) now identifies the exact unresolved velocity and direction-variation terms. No additional numerical run was made.
