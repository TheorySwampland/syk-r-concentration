# Time-average route

## Status

A targeted $N=18$ calculation separates quartic from quadratic SYK in the norm of a compressed finite-time average of $Z_1$. Both averages approach their exact diagonal floor, but the quartic floor is much lower. This supports investigating a dynamical high-moment route; a single size cannot establish a polynomial relaxation scale or uniform decay as $N\to\infty$.

## Definition and reproduction

Let $Q=\mathbf1_{[-1,1]}(H)$ in the positive-parity sector and

$$
B_T=Q\left[\frac1T\int_0^T e^{itH}Z_1e^{-itH}\,dt\right]Q,
\qquad B_0=QZ_1Q.
$$

For band eigenvectors $\psi_j$, write $A_{ij}=\langle\psi_i,Z_1\psi_j\rangle$. The calculation uses the exact matrix

$$
(B_T)_{ij}=A_{ij}e^{iT(E_i-E_j)/2}\operatorname{sinc}\!\left(\frac{T(E_i-E_j)}2\right),
\qquad \operatorname{sinc}(x)=\frac{\sin x}{x}.
$$

The code is [time_average_probe.py](time_average_probe.py), using the same Hamiltonian builder and sample seed $648010$ as the initial diagonalization. The data are [time-average-probe.json](time-average-probe.json). Run:

```sh
uv run research/syk-strong-subsystem-eth/work/time_average_probe.py
```

The data include $\operatorname{Tr}B_T^{2p}$ for $2p=2,4,8,16$, without dimension normalization, and the corresponding infinite-time diagonal powers. The code checks Hermiticity, unchanged diagonal entries, and the exact lower bound $\|B_T\|\ge\max_j|A_{jj}|$ at every time.

## Result

Both samples use $N=18$, positive-parity dimension $D=256$, variance-one spectral normalization, and first tensor factor as the first mode. The quartic sample has $156$ central-band states and diagonal floor $0.2404253441$; the quadratic sample has $163$ central-band states and diagonal floor $0.6207720116$.

| $T/\sqrt N$ | $T$ | $\|B_T\|$, $q=4$ | $\|B_T\|$, $q=2$ |
| --- | --- | --- | --- |
| 0 | 0 | 1.000000 | 1.000000 |
| 1 | 4.243 | 0.924359 | 0.970087 |
| 2 | 8.485 | 0.795669 | 0.941223 |
| 4 | 16.971 | 0.634792 | 0.917897 |
| 8 | 33.941 | 0.480565 | 0.793149 |
| 16 | 67.882 | 0.337436 | 0.689407 |
| 32 | 135.765 | 0.269607 | 0.632539 |
| 64 | 271.529 | 0.251872 | 0.626979 |
| 128 | 543.058 | 0.241963 | 0.621032 |
| Infinite-time diagonal limit | — | 0.240425 | 0.620772 |

For example, at $T=16\sqrt N$, the quartic trace $\operatorname{Tr}B_T^{16}=1.6812\times10^{-7}$ while the quadratic trace is $7.6304\times10^{-3}$. Their diagonal limiting values are $1.3156\times10^{-10}$ and $1.6076\times10^{-3}$, respectively. These are exact finite-matrix computations up to floating-point error, not probabilistic estimates.

The quartic norm has already fallen below $1/2$ at $T=8\sqrt N$, before resolving typical neighboring levels. Approaching its diagonal floor closely at the largest recorded time is less informative about a polynomial scale: at this small Hilbert-space dimension, that time is already comparable to a mean-level-spacing resolution time. No scaling conclusion should be drawn from the last row alone.

## Exact broad-band obstruction

The observed value $\|B_0\|=1$ has an elementary exact explanation. The $\pm1$ eigenspaces of $Z_1$ each have dimension $D/2$ inside the fixed total-parity sector. Whenever $\operatorname{rank}Q>D/2$,

$$
\dim\bigl(\operatorname{Ran}Q\cap\ker(Z_1\mp I)\bigr)
\ge\operatorname{rank}Q-D/2>0.
$$

Consequently $QZ_1Q$ has both eigenvalues $+1$ and $-1$, and its operator norm equals one. The limiting Gaussian spectral mass of the prescribed band $[-1,1]$ is about $0.682689>1/2$, so the supplied global law makes this rank condition hold with probability tending to one. This rules out small operator norm of the entire band compression without any local-quasimode construction. It does not obstruct small diagonal elements in individual energy eigenspaces.

The same argument applies to every traceless local Hermitian involution whose two eigenspaces retain equal dimensions in the global parity sector. For narrower bands with mass below $1/2$, this dimension argument no longer applies, whereas the local-quasimode obstruction may still be useful.
