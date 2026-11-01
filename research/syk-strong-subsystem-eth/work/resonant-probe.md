# Resonant bath-window probe

## Status

One fixed-disorder sample at each of $N=18,26$ shows substantial mixing between the cubic low-coupling singular subspace and narrow quartic bath-energy windows. In every tested window of full width $N^{-1/2}$, coherent vectors retain at least about half the mean total coupling strength. This excludes nearly uncoupled vectors confined to those particular finite-matrix windows. It does not settle the interacting eigenstate mass balance, the large-$N$ geometry, or strong subsystem ETH.

The finite-size qualification is material: the singular spectrum has no gap separating its lower and upper halves, and the mean normalized squared singular value of its lower half changes only from $0.215$ at $N=18$ to $0.206$ at $N=26$. These sizes have not reached the asymptotic half-zero singular-value law proved in [cubic coupling](cubic-coupling.md). Here “dark” denotes the lower half of singular directions, not an actual kernel or a proven nearly zero sector.

## Reproduction and definition

The code is [resonant_probe.py](resonant_probe.py). Data are [resonant-probe.json](resonant-probe.json) for $N=18$ and [resonant-probe-26.json](resonant-probe-26.json) for $N=26$. Commands from the repository root are:

```sh
uv run research/syk-strong-subsystem-eth/work/resonant_probe.py --N 18 --actual-block
uv run research/syk-strong-subsystem-eth/work/resonant_probe.py --N 26 --output research/syk-strong-subsystem-eth/work/resonant-probe-26.json
```

The seeds are $648010$ and $656010$, matching the preceding diagonalization samples. The Hamiltonian is rebuilt once while separately accumulating the terms with no first-mode Majorana. Thus the blocks are the exact decomposition

$$
H_+=\begin{pmatrix}A&B\\ B^\dagger&D\end{pmatrix},\qquad
A=(H_0+K)_+,\quad D=(H_0-K)_-,
$$

with $H_0$ and $K$ independent of $B$. The positive bath sector pairs with the first-mode state $|0\rangle$ and the negative bath sector with $|1\rangle$. The bath-sector dimension is $d=2^{(N-2)/2-1}$: $128$ and $2048$, respectively. The mean physical squared coupling is

$$
v_N=\mathbb E\tau(BB^\dagger)
=\frac{2\binom{N-2}{3}}{\binom N4}.
$$

Write $B=USV^\dagger$ with ascending singular values. Define $P_{\rm dark}^+$ from the first $d/2$ columns of $U$, and $P_{\rm dark}^-$ from the first $d/2$ columns of $V$. For each sector, $Q_I$ is a spectral projector of $H_0$ with

$$
I=\left[e-\frac{c}{2\sqrt N},e+\frac{c}{2\sqrt N}\right],
\qquad e\in\{-0.75,0,0.75\},\quad c\in\{0.5,1,2,4,8\}.
$$

The full width, not the half-width, is $c/\sqrt N$. The calculation records the complete spectra of $Q_IP_{\rm dark}Q_I$ on $\operatorname{Ran}Q_I$ and of

$$
v_N^{-1}Q_IBB^\dagger Q_I\quad(+\text{ sector}),\qquad
v_N^{-1}Q_IB^\dagger BQ_I\quad(-\text{ sector}).
$$

The former eigenvalues are squared cosines of principal angles, including possible zero values. The minimum of the latter spectrum gives an exact lower bound on the total coupling strength for every coherent vector in the selected window. At $N=18$, the same diagnostics also use the actual diagonal blocks $A,D$. The $N=26$ run restricts the window comparison to $H_0$ and took $56$ seconds; about $1.9$ GiB resident memory was observed.

## Singular structure and transport

All squared singular values in this table are divided by $v_N$.

| $N$ | Lower-half mean | Lower-half maximum | Upper-half minimum | Upper-half mean | Global minimum |
| --- | --- | --- | --- | --- | --- |
| 18 | 0.21545 | 0.64913 | 0.67824 | 1.81376 | $1.38\times10^{-4}$ |
| 26 | 0.20605 | 0.65160 | 0.65313 | 1.77347 | $2.22\times10^{-7}$ |

The smallest singular value is very small, but the entire lower half is not yet close to zero. The absence of a median spectral gap also makes the rank-half projector a geometric diagnostic, rather than a uniquely isolated physical low-energy sector.

For $\|X\|_{2,\tau}^2=d^{-1}\operatorname{Tr}(X^\dagger X)$, the scaled commutators are:

| $N$ | $\sqrt N\|[H_{0,+},P_{\rm dark}^+]\|_{2,\tau}$ | $\sqrt N\|[H_{0,-},P_{\rm dark}^-]\|_{2,\tau}$ |
| --- | --- | --- |
| 18 | 2.30893 | 2.27635 |
| 26 | 2.99066 | 2.98949 |

These are nonzero transport at the proposed resonant scale. Two sizes do not establish a limiting constant or a decay exponent. At $N=18$, replacing $H_0$ by $A,D$ changes these values to $2.37610$ and $2.34449$, respectively.

## Transfer-width calibration

The coefficient in the energy-transfer scale is large enough to matter here. With $L=N-2$, define

$$
a_0=\frac{\binom L4}{\binom N4},\qquad
a_2=\frac{\binom L2}{\binom N4},\qquad
p_{43}=\frac{4\binom{L-4}{2}+4}{\binom L3},\qquad
p_{23}^{\rm even}=\frac{\binom{L-3}{2}+3}{\binom L2}.
$$

The [exact cavity identity](cavity-route.md) gives the ratio of ensemble means

$$
R_N=\frac{\mathbb E\tau((AB-BD)(AB-BD)^\dagger)}{\mathbb E\tau(BB^\dagger)}
=4(a_0p_{43}+a_2p_{23}^{\rm even}),
$$

while the corresponding ratio using $H_0$ in both parity sectors is $R_N^{(0)}=4a_0p_{43}$. Their square roots are ensemble RMS transfer scales, not measured ratios for these particular disorder samples.

| $N$ | Exact $R_N$ | Exact RMS $\sqrt{R_N}$ | $H_0$ RMS $\sqrt{R_N^{(0)}}$ | Leading asymptotic $\sqrt{48/N}$ | $c=1$ full width divided by exact RMS |
| --- | --- | --- | --- | --- | --- |
| 18 | 1.24444 | 1.11555 | 1.06703 | 1.63299 | 0.21129 |
| 26 | 1.13017 | 1.06309 | 1.03594 | 1.35873 | 0.18448 |

Thus the $c=1$ window is only about one fifth of an RMS transfer width at the tested sizes. Asymptotically the ratio tends to $1/\sqrt{48}\approx0.14434$, so width $N^{-1/2}$ is still substantially narrower than the natural coupling-transfer width. The $c=8$ ratios in these samples are $1.6903$ and $1.4758$ instead. Every machine-readable window now includes its width divided by both theoretical RMS values.

At these sizes the transfer RMS is still of order one on the variance-one spectral scale; $N=26$ is not large compared with the coefficient $48$ in the leading asymptotic formula. Therefore near-Haar geometry in the narrowest windows is compatible with the coupling being spread over a much broader part of the bath spectrum. It is not evidence that the large-$N$ resonant geometry must remain globally unstructured. No diagonalization was repeated to add this deterministic calibration.

## Window geometry

For the windows centered at zero with full width $N^{-1/2}$:

| $N$ | Bath parity | Window dimension | Rank fraction $r$ | Observed dark-compression interval | Haar rank-half comparator | Minimum normalized coupling |
| --- | --- | --- | --- | --- | --- | --- |
| 18 | $+$ | 12 | 0.09375 | $[0.25721,0.73805]$ | $[0.20852,0.79148]$ | 0.63175 |
| 18 | $-$ | 12 | 0.09375 | $[0.25253,0.75654]$ | $[0.20852,0.79148]$ | 0.55700 |
| 26 | $+$ | 163 | 0.07959 | $[0.23405,0.76577]$ | $[0.22934,0.77066]$ | 0.50839 |
| 26 | $-$ | 161 | 0.07861 | $[0.24099,0.76887]$ | $[0.23087,0.76913]$ | 0.52371 |

The comparator is the large-dimension spectral edge for an independent Haar-oriented rank-half projector compressed to rank fraction $r<1/2$:

$$
\frac12\pm\sqrt{r(1-r)}.
$$

It is a comparison model only. No Haar distribution is asserted for the SYK singular vectors or their relative orientation with the bath. The $N=26$ numerical intervals are close to this global random-orientation comparator. Every machine-readable window record contains its rank fraction and this comparator; when $r>1/2$, the recorded full spectral endpoints are $0,1$, as forced by dimension.

The following table takes the worst value across both bath parities and all three window centers. It therefore summarizes the tested coherent combinations, rather than only an average over individual bath eigenvectors.

| $c$ | $N=18$: largest dark weight in a window | $N=18$: smallest normalized coupling | $N=26$: largest dark weight in a window | $N=26$: smallest normalized coupling |
| --- | --- | --- | --- | --- |
| 0.5 | 0.67344 | 0.70592 | 0.69280 | 0.64622 |
| 1 | 0.75654 | 0.55700 | 0.76887 | 0.50839 |
| 2 | 0.86178 | 0.36407 | 0.85994 | 0.36674 |
| 4 | 0.98203 | 0.16162 | 0.96087 | 0.19441 |
| 8 | 1 | 0.02448 | 1 | 0.05200 |

Wider windows can accommodate much darker coherent combinations. At $c=8$, some window dimensions exceed $d/2$, so a vector lying exactly in the lower-half singular subspace is forced by dimension counting. Its coupling remains nonzero because that half-subspace is not an exact kernel at these sizes.

At $N=18$, using $A,D$ instead of $H_0$ gives centered $c=1$ minimum normalized coupling $0.57038$ and $0.55423$, respectively, with dark-weight maxima $0.73707$ and $0.77756$. Thus the independent quadratic diagonal perturbation does not qualitatively change this sample's narrow-window picture.

## Full eigenstate component

For each central eigenstate $\psi=(u,v)$, the code records

$$
p=\|u\|^2-\|v\|^2,\qquad
d_+=\frac{\langle u,P_{\rm dark}^+u\rangle}{\|u\|^2},\qquad
d_-=\frac{\langle v,P_{\rm dark}^-v\rangle}{\|v\|^2}.
$$

These directions depend on the coupling and are not independent bath eigenvectors.

| $N$ | Central-state count | Mean $d_+$ | Mean $d_-$ | Maximum $d_+$ | Maximum $d_-$ | Maximum $|p|$ | Correlation of $p$ with $d_+-d_-$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 18 | 156 | 0.60195 | 0.60140 | 0.77176 | 0.73496 | 0.24043 | 0.52992 |
| 26 | 2579 | 0.56535 | 0.56552 | 0.63084 | 0.63070 | 0.06528 | 0.50248 |

The central eigenstates favor low-coupling directions in both components, while their block masses are substantially closer to balance at $N=26$. At $N=26$, the most polarized state has energy $0.97453$ and dark weights $d_+=0.50885$, $d_-=0.48142$; it is not a state with either component near the dark-weight maximum. The correlation between $|p|$ and the total weighted dark occupation is only $-0.049$ in that sample. Large total dark occupation by itself is therefore not a useful polarization diagnostic here.

## Interpretation and limit

The finite-matrix finding is favorable to a restricted-coupling estimate on narrow bath windows: after fixing a width $c/\sqrt N$ with $c\le2$, no tested coherent window vector comes close to the global small-singular-value directions. Proving an appropriate estimate uniformly in the relevant windows would be substantive new information beyond total-strength concentration for individual bath eigenvectors.

Nevertheless, these results do not distinguish two asymptotic pictures. Under unstructured global random orientation, a central window has rank fraction $r\asymp N^{-1/2}$ and the Haar comparison width shrinks like $N^{-1/4}$. If dark/bright geometry is confined to a resonant energy strip, a nontrivial overlap interval may instead persist at fixed $c$. The two available sizes, which also lack the limiting singular-value separation, cannot resolve this difference. The observed intervals should not be extrapolated to either picture.

Finally, a full eigenvector component is not confined exactly to one such spectral window, and a lower bound on total coupling alone does not force equal block masses. The energy-resolved action of the opposite bath resolvent and dependence of the components on $B$ remain the central gaps identified in [cavity route](cavity-route.md).
