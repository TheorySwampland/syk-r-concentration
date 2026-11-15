# Exact current transfer probe

Status: a new finite-size diagnostic resolves the individual terms in the exact current-resolvent criterion. It uses ten iid disorder draws each at $N=10,18$ and one draw at $N=26$, with every central selected-sector eigenstate included. The imaginary current term dominates the fine-resolution bound in the larger tested sizes, while a fixed physical resolution retains a substantial residual term. These data supply no asymptotic or rare-disorder bound. No independent review was commissioned.

The [entry](../ENTRY.md) was reread in full. This probes the newly derived [transfer-rank criterion](majorana-transfer-rank.md) and [grade-sensitive pairing identity](transfer-realization.md), rather than repeating the earlier diagonal or susceptibility calculation.

## Statistic and exact computation

Use $K=\sqrt N H_N$ and its complete positive-parity eigenbasis $\psi_j$, with energies $e_j=\sqrt N E_j$. The opposite-parity basis is the exact particle-hole image $C\psi_j$. For an odd CAR probe family define

$$
T_a(k,j)=\langle C\psi_k,Q_a\psi_j\rangle,
\qquad
R_{j,\eta}(a,b)=\sum_k\frac{\eta^2}{(e_k-e_j)^2+\eta^2}
\overline{T_a(k,j)}T_b(k,j),
$$

and replace the numerator by $(e_k-e_j)^2$ to obtain $F_{j,\eta}$. Thus $F+R=I-i\Gamma^Q$ exactly. The calculation forms these finite spectral sums directly. It uses neither a stochastic trace estimator nor an iterative resolvent solve. The grid is $\eta=3,1,0.3,0.1,0.03,0.01,0.003,0.001$, in physical units. The additional row $\eta=0$ denotes the exact finite-size limit: only $k=j$ is retained in $R$.

The two probe families, now using one-based Majorana labels, are

$$
Q^{(2)}=(\gamma_1,\gamma_2,\gamma_3),
\qquad
Q^{(4)}=(\gamma_1,-i\gamma_2\gamma_3\gamma_4,\gamma_5).
$$

They inspect the bilinear $i\gamma_1\gamma_2$ and the quartic $-\gamma_1\gamma_2\gamma_3\gamma_4$, respectively. The absolute target expectation is $|\operatorname{Im}(F+R)_{12}|$ in either case. The first family controls a three-Majorana covariance norm; the second is the heterogeneous-degree family from the fixed-subsystem reduction. Two families do not exhaust the full two-mode subsystem observable set.

Choose $c$ to be the midpoint of the extreme eigenvalues of $\operatorname{Re}F$, which minimizes $\|\operatorname{Re}F-cI\|$. The recorded rank bound is therefore

$$
\mathfrak b_{j,\eta}
=\underbrace{\lambda_{\max}(\operatorname{Re}F)-\lambda_{\min}(\operatorname{Re}F)}_{\text{real spread}}
+\|\operatorname{Im}F\|+\lambda_2(R)
\ge\|\Gamma^Q\|.
$$

The targeted cross-entry bound is also recorded:

$$
|\langle A\rangle_j|
\le |\operatorname{Im}F_{12}|+\sqrt{R_{11}R_{22}}.
$$

For the quartic family, its second probe is $C$-odd, so $R_{22}=0$ at exact resolution. The targeted bound is then equality. That equality is a convention check, not an independent thermalization estimate.

## Sample and numerical check

The retained [code](transfer_rank_probe.py), [initial data](transfer-rank-probe.json), and [supplement](transfer-rank-supplement.json) include the per-eigenstate terms at every resolution, seeds, spectra in the selected band, and diagnostic errors. Reproduce with:

```sh
uv run research/syk-strong-subsystem-eth/work/transfer_rank_probe.py
uv run research/syk-strong-subsystem-eth/work/transfer_rank_probe.py --N 26 --sample 1 --output research/syk-strong-subsystem-eth/work/transfer-rank-supplement.json
```

The $N=26$ run uses the same `evr` workaround as the existing diagonalization code after the platform's `evd` driver rejected its queried workspace. That failed attempt produced no retained sample; the replacement run finished normally in about 73 seconds. All diagnostic processes are terminal.

| $N$ | Draw | Central eigenstate count | Smallest physical gap over the full sampled spectra | Largest bilinear target | Largest quartic target |
| --- | ---: | ---: | ---: | ---: | ---: |
| 10 | 10 | 96 | $0.14166$ | $0.59599$ | $0.75866$ |
| 18 | 10 | 1555 | $0.0052267$ | $0.21432$ | $0.22337$ |
| 26 | 1 | 2583 | $0.00022009$ | $0.067901$ | $0.072647$ |

The largest full-eigenbasis residual is $2.36\times10^{-14}$. The maximum error in the spectral partition identity $F+R=M(\mathbb R)$ is $1.14\times10^{-14}$, and the real CAR Gram error is below $1.98\times10^{-14}$. The symmetric/antisymmetric transition identities have error below $6.94\times10^{-16}$. The $C$-odd partner amplitude is below $1.53\times10^{-16}$. Every computed rank and targeted cross-entry inequality passed a $10^{-10}$ tolerance.

## Resolution dependence

The following entries are pooled central-state medians of $\mathfrak b_{j,\eta}$ for the bilinear probe, followed in parentheses by the largest value over the sampled states and draws.

| $N$ | $\eta=1$ | $\eta=0.1$ | $\eta=0.01$ | Exact $\eta=0$ |
| --- | --- | --- | --- | --- |
| 10 | $0.7824$ ($1.0584$) | $0.6105$ ($0.9166$) | $0.6067$ ($0.9134$) | $0.6067$ ($0.9134$) |
| 18 | $0.4033$ ($0.6535$) | $0.1611$ ($0.3573$) | $0.1274$ ($0.2933$) | $0.1259$ ($0.2930$) |
| 26 | $0.3070$ ($0.3509$) | $0.06569$ ($0.11634$) | $0.03313$ ($0.08819$) | $0.02915$ ($0.08464$) |

The three component medians explain what this bound measures. At $\eta=1$, the bilinear residual second eigenvalue has medians $0.263,0.265,0.269$ for the three sizes. At $N=26$ and $\eta=0.01$, the respective medians of real spread, imaginary norm, and residual second eigenvalue are $0.002826,0.026979,0.003178$. At exact resolution they are $0.001788,0.027031,0$; the largest covariance norm itself is $0.08236$, compared with the largest exact-resolution bound $0.08464$. The maxima of different summands need not occur in the same state, and medians do not add to the median of their sum.

For the quartic family at $N=26$, the targeted cross-entry bound has median/maximum $0.03731/0.09478$ at $\eta=0.1$ and $0.01404/0.07508$ at $\eta=0.01$. Its exact-resolution maximum is the target value $0.07265$. At $\eta=1$, the real spread median is $0.08388$, much larger than the bilinear family's $0.01878$; different probe degrees need not have the same finite-resolution response. A common scalar current approximation should therefore be pursued at a shrinking resolution, or replaced by the targeted cross-entry criterion.

These data favor studying the correlated imaginary current entry after controlling the positive residual, rather than treating exact atom rank alone as decisive. They do not prove either required estimate. In particular, the $\eta=0$ rows use the actual microscopic spectrum, and do not prescribe a size-uniform regularization scale. Eigenstates from one draw are dependent, pooled counts are not independent sample counts, and the lone $N=26$ draw gives no rare-disorder information. No asymptotic exponent or confidence claim is fitted.
