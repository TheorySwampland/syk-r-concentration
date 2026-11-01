# Numerical route

## Status

Small exact diagonalizations support the specified central-band claim and a stronger one-mode diagnostic: the largest covariance-matrix norm among central-band eigenstates decreases substantially from $N=18$ to $N=26$. These finite samples establish neither the asymptotic proposition nor a probability bound. No counterexample appeared.

The calculation follows the problem's positive-parity sector, normalization, subsequence $N=8k+2$, fixed band $[-1,1]$, and trace norm without the conventionally inserted factor $1/2$. Numerically resolved eigenvalues were simple in every sample; no attempt was made to optimize over an unresolved eigenspace.

## Reproduction

The implementation is [diag_probe.py](diag_probe.py). Commands from the repository root are:

```sh
uv run research/syk-strong-subsystem-eth/work/diag_probe.py --N 10 18 --sample 10
uv run research/syk-strong-subsystem-eth/work/diag_probe.py --N 26 --sample 1 --covariance-max-N 26 --output research/syk-strong-subsystem-eth/work/diag-probe-26.json
uv run research/syk-strong-subsystem-eth/work/diag_probe.py --N 10 18 --sample 3 --q 2 --output research/syk-strong-subsystem-eth/work/diag-probe-q2.json
```

The data are [diag-probe.json](diag-probe.json), [diag-probe-26.json](diag-probe-26.json), and [diag-probe-q2.json](diag-probe-q2.json). The seed for sample $j=0,\ldots,s-1$ at size $N$ is $630010+1000N+j$. The script records the library version, seed, sector dimension, band count, individual within-sample quantile, extremizing energy, and timing.

The first tensor factor is the most significant bit. Products of Majoranas act rightmost first. For even $q$, the code uses $i^{q/2}\binom Nq^{-1/2}\sum_S J_S\gamma_S$, which equals the specified Hamiltonian for $q=4$. The $q=2$ run is a separate free-model control.

The small tensor-product Jordan–Wigner matrices are compared directly with the bit implementation. Each Hamiltonian is checked for Hermiticity and the exact identity $D^{-1}\operatorname{Tr}H^2=\binom Nq^{-1}\sum_SJ_S^2$. The final script also checks three representative eigenvector residuals and matches the directly traced one-mode distance to $|\langle Z_1\rangle|$. The $N=10,18$ data were rerun with those checks; their largest representative residual was below $3.7\times10^{-15}$. The $N=26$ result was generated just before the residual and explicit Jordan–Wigner checks were added, with the same Hamiltonian and diagnostic implementation. Its Hermiticity error was zero, its second-moment error was $8.0\times10^{-15}$, and its minimum spectral gap was $3.55\times10^{-5}$.

The macOS LAPACK `evd` driver rejected its queried workspace at dimension $4096$. The large-size calculation therefore uses `evr`, which completed successfully. The $N=26$ run took about $107$ seconds including every eigenstate covariance matrix, with roughly $1.5$ GiB resident memory observed. About $34$ seconds were spent in diagonalization.

## Result

Entries with three numbers give the minimum, mean, and maximum over independent disorder samples. Each $\Delta$ itself is a maximum over all computed central-band eigenstates.

| $q$ | $N$ | Sample count | $\Delta_{N,1}$ | $\Delta_{N,2}$ | Maximum central-band covariance norm |
| --- | --- | --- | --- | --- | --- |
| 4 | 10 | 10 | $0.1676,\ 0.4302,\ 0.5573$ | $0.6861,\ 0.7582,\ 0.8564$ | $1$ in every sample |
| 4 | 18 | 10 | $0.1552,\ 0.1920,\ 0.2404$ | $0.2570,\ 0.2862,\ 0.3005$ | $0.5263,\ 0.5466,\ 0.5717$ |
| 4 | 26 | 1 | $0.0652819$ | $0.0886394$ | $0.2003217$ |
| 2 | 10 | 3 | $0.2512,\ 0.4863,\ 0.7113$ | $0.9158,\ 1.0110,\ 1.1753$ | $1$ in every sample |
| 2 | 18 | 3 | $0.4695,\ 0.5497,\ 0.6208$ | $0.7816,\ 0.8233,\ 0.8666$ | $1$ in every sample |

For the $N=26$ sample, $2579$ of the $4096$ positive-parity eigenstates lie in the band. Their one-mode distance has median $0.011889$, $90$th percentile $0.028726$, and $99$th percentile $0.044512$. The corresponding two-mode numbers are $0.039471$, $0.055389$, and $0.070329$. The same state at $E=0.974530$ maximizes both distances.

## Covariance diagnostic

Define the real antisymmetric covariance matrix by

$$
\Gamma_{ab}(\psi)=\langle\psi,i\gamma_a\gamma_b\psi\rangle\quad(a<b),\qquad
\Gamma_{ba}=-\Gamma_{ab},\qquad \Gamma_{aa}=0.
$$

It obeys $\|\Gamma\|_{\mathrm{op}}\le1$, and $\Delta_{N,1}=\max_{\psi\in\mathcal E_N}|\Gamma_{12}(\psi)|$ when the band is nonempty. Moreover,

$$
\sup_{u\perp v,\ \|u\|=\|v\|=1}|u^T\Gamma v|=\|\Gamma\|_{\mathrm{op}}.
$$

Thus a theorem that $\max_{\psi\in\mathcal E_N}\|\Gamma(\psi)\|_{\mathrm{op}}\to0$ would imply the one-mode target, even uniformly over choices of the Majorana pair. This stronger statement concerns interacting eigenstates and cannot follow from spin-rotation invariance alone: every nondegenerate quadratic-SYK eigenstate is fermionic Gaussian, with covariance norm one and $\|\Gamma\|_F^2=N$.

At $N=18$, the mean over disorder of the largest covariance norm is $0.54665$ in the central band and $0.74689$ over the whole spectrum. At $N=26$, the corresponding numbers are $0.20032$ and $0.46612$. The central-band restriction therefore matters already at these sizes. In the $N=26$ band, the covariance norm has median $0.15710$ and $99$th percentile $0.18803$; the maximum occurs at $E=-0.99298$.

For scale only, a Haar random pure vector in the positive-parity sector of dimension $D$ satisfies

$$
\mathbb E_{\mathrm{Haar}}\|\Gamma\|_F^2=\frac{N(N-1)}{D+1},
$$

because each bilinear is traceless and squares to the identity in this sector. This is a comparison model, not an assumption about SYK eigenvectors. The $N=26$ Haar mean is $0.15865$, while the actual central eigenstates in the sample have median $\|\Gamma\|_F^2=0.19787$ and maximum $0.29323$.

## Five-mode caveat

The exact saturation $\|\Gamma\|_{\mathrm{op}}=1$ at $N=10$ is kinematic for every pure state of fixed even parity, rather than evidence against covariance decay in larger systems. Here is a direct argument.

Choose a fermionic Gaussian vacuum maximizing its squared overlap with the state, and rotate that vacuum to $|0\rangle$. The overlap is nonzero because even Fock basis vectors are Gaussian and span the sector. After adjusting phase, write the vacuum amplitude as $a>0$. Stationarity with respect to the real and imaginary pair-creation Bogoliubov directions forces every two-particle amplitude to vanish. In five modes the remaining state has only its vacuum and four-particle components,

$$
a|0\rangle+\sum_{j=1}^5 c_j\,|\{1,\ldots,5\}\setminus\{j\}\rangle.
$$

A number-preserving $U(5)$ rotation maps the four-form to a multiple of $|1234\rangle$, since $\Lambda^4\mathbb C^5$ is the determinant-twisted dual of the fundamental representation and the action is transitive on its unit sphere. The fifth transformed mode is exactly empty in both components. Its occupation polarization has magnitude one, proving $\|\Gamma\|_{\mathrm{op}}\ge1$; the universal opposite inequality gives equality. This derivation is exploratory and has not received an independent review.

## Next step

The targeted [time-average followup](time-average-route.md) computes the norm of the exact compressed time average at $N=18$. It also gives an elementary rank argument showing that the untimed central-band compression of $Z_1$ has norm exactly one whenever the band contains more than half the sector.

The useful analytic target suggested by this probe is uniform suppression of the central-eigenstate covariance norm, not another large numerical sample of fixed-direction matrix elements. It cleanly distinguishes the quadratic control from the quartic data and would settle the $m=1$ case. Higher fixed $m$ still requires control of higher even Majorana moments; covariance alone does not determine a non-Gaussian reduced state. The current sample count, particularly one realization at $N=26$, is too small to infer a decay rate or to address rare disorder realizations.
