# Quartic noise susceptibility probe

Status: a finite-size probe measures the row contribution to the reduced curvature budget in [adjacent-cut-cancellation.md](adjacent-cut-cancellation.md). The subsequent [global degeneracy theorem](global-degeneracy-curvature.md) proves the singular curvature is zero, so the expectation of this row is the full reduced budget. The observed central row costs are much smaller than the cumulative Ky Fan cost at the tested sizes. This is exploratory evidence, not an asymptotic upper bound or a rare-disorder estimate. The data are unchanged.

The [entry](../ENTRY.md) was reread in full. This is a new diagnostic of the exact-eigenstate source route; it does not rerun the earlier subsystem-defect checks as a research objective.

## Observable and estimator

Use the problem's variance-one positive-parity Hamiltonian, with $M=\binom N4$, ordered eigenpairs $(E_j,\psi_j)$, and quartic basis $V_I=\Gamma_I/\sqrt M$. Define

$$
c_{jk}=\sum_I|\langle\psi_j,V_I\psi_k\rangle|^2,
\qquad
s_j=2\sum_{k\ne j}\frac{c_{jk}}{|E_j-E_k|}.
\tag{1}
$$

The reduced analytic budget was initially written as $\mathcal B_j=\mathbb E s_j+\sigma_{j-1}+\sigma_j$. The global degeneracy theorem now proves $\sigma_r=0$ at every specified size, so $\mathcal B_j=\mathbb E s_j$. This analytic conclusion does not change the realization-wise estimator or increase its sample count.

For each Hamiltonian draw, independently draw $P=16$ quartic Gaussian perturbations $V^{(b)}=\sum_Ig_I^{(b)}V_I$ with standardized real coefficients and set

$$
s_j^{(b)}=2\sum_{k\ne j}
\frac{|\langle\psi_j,V^{(b)}\psi_k\rangle|^2}{|E_j-E_k|},
\qquad
\widehat s_j=P^{-1}\sum_{b=1}^P s_j^{(b)}.
\tag{2}
$$

Conditionally on the original Hamiltonian, $\mathbb E_b\widehat s_j=s_j$ exactly. The recorded pointwise standard error is the sample standard deviation of $s_j^{(b)}$ divided by $\sqrt P$. Correlations between rows are retained because the same perturbation matrix is used for all rows.

There is also a conservative rigorous conditional tail bound. Each $s_j^{(b)}$ is a positive real Gaussian quadratic form with matrix $A_j\ge0$ and $\operatorname{Tr}A_j=s_j$. Diagonalizing it gives

$$
\operatorname{Var}_b(s_j^{(b)})=2\operatorname{Tr}A_j^2\le2s_j^2.
$$

The elementary Gaussian quadratic-form exponential moment bound consequently yields, for every $t>0$,

$$
\Pr_b\!\left[
|\widehat s_j-s_j|>2s_j\left(\sqrt{t/P}+t/P\right)
\ \middle|\ H\right]\le2e^{-t}.
\tag{3}
$$

Replacing $t$ by $\log(2D/\delta)$ gives a simultaneous statement by a union bound, but it is weak at $P=16$. The empirical standard errors in the data are therefore not simultaneous confidence bands. In particular, maximizing $\widehat s_j$ may introduce selection bias, and its reported pointwise error does not quantify that bias.

At $N=10$ the code additionally sums all quartic coefficient directions exactly, using the same eigenbasis. The table below uses that exact sum at $N=10$, and probe estimates at $N=18,26$.

## Sample and result

Every statistic below restricts source eigenstates to $[-1,1]$, while the sum over target eigenstates in (1) includes the entire selected sector. The pooled median and $99$th percentile pool all central rows at a given size. The mean cost first averages over central rows within each disorder sample, then over disorder samples.

| $N$ | Disorder sample count | Central row count | Pooled median $s_j$ | Pooled $99$th percentile | Mean central cost | Range of within-sample maximum |
| --- | --- | --- | --- | --- | --- | --- |
| $10$ | $10$ | $96$ | $3.2939$ | $5.4854$ | $3.3565$ | $3.0822$–$5.6223$ |
| $18$ | $10$ | $1557$ | $6.7848$ | $10.5270$ | $6.9399$ | $9.2376$–$13.2201$ |
| $26$ | $1$ | $2573$ | $10.9896$ | $14.3799$ | $11.1093$ | $17.5967$ |

For comparison, the pooled mean of the realized cumulative quantity $f_{j-1}(H)+f_j(H)$ on those rows is approximately $12.12$, $192.44$, and $3023.30$, respectively. This is a comparison of realization-wise scales, not an estimate that interchanges the maximum and disorder expectation in $\mathcal B_j$.

The median relative pointwise probe standard error is $8.58\%$, $4.58\%$, and $3.06\%$ for $N=10,18,26$. The $N=10$ table avoids this sampling uncertainty by using the exact coefficient sum. In the single $N=26$ sample, the row attaining the largest estimate has $E=-0.25854$, estimate $17.5967$, and pointwise standard error $1.9861$. The uncertainty of that selected maximum is larger than a fixed-row interpretation would suggest.

The observed reduction from a cumulative rank-scale quantity to a row-scale quantity supports studying the cancellation budget directly. The sample count, especially one draw at $N=26$, cannot establish polynomial growth or control exceptional rows in the large-$N$ limit. Singular curvature is eliminated by the separate theorem, not by these data. No exponent is fitted.

## Provenance and reproduction

The implementation is [noise_susceptibility_probe.py](noise_susceptibility_probe.py). It reuses the normalized Jordan–Wigner Hamiltonian constructor from [diag_probe.py](diag_probe.py), with independent seeds for the Hamiltonian and the perturbations. Data are split into the initial [three-size record](noise-susceptibility-probe.json) and the [small-size supplement](noise-susceptibility-supplement.json). Both contain every eigenvalue, row estimate, pointwise standard error, realized cumulative budget, seed, version, and timing. The small-size data also retain the exact coefficient sum.

The exact commands from the repository root are:

```sh
uv run research/syk-strong-subsystem-eth/work/noise_susceptibility_probe.py --N 10 18 26 --sample 1 --probe 16
uv run research/syk-strong-subsystem-eth/work/noise_susceptibility_probe.py --N 10 18 --seed 631116 --sample 9 --probe 16 --output research/syk-strong-subsystem-eth/work/noise-susceptibility-supplement.json
```

Thus Hamiltonian seeds are $641115$–$641124$ at $N=10$, $649115$–$649124$ at $N=18$, and $657115$ at $N=26$. The perturbation seed is the corresponding Hamiltonian seed plus $10{,}000{,}000$. The initial large sample took approximately $136$ seconds; the supplemental small samples took about $15$ seconds in total. All runs are complete.

Every constructed Hamiltonian passed the existing Hermiticity and coefficient-second-moment checks. Representative eigenvector residuals were below $1.3\times10^{-14}$; the smallest observed spectral gap was $5.64\times10^{-5}$ at $N=26$, above the code's unresolved-gap threshold. Each perturbation also records preservation of its Hilbert–Schmidt norm under the computed eigenbasis transform. These checks support the finite-dimensional calculation; they do not validate a limiting susceptibility estimate.
