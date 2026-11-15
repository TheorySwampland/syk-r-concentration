# Scalar maximum drift under quartic noise

Status: two rational $N=10$ Hamiltonians give rigorously certified positive OU drift at a unique central maximum and a unique full-spectrum maximum of a bilinear diagonal. The pair-averaging term is strictly negative in both examples, and the coherent term reverses its sign. Exact characteristic-polynomial root isolation and Arb interval arithmetic certify the complete quartic-noise generator without using floating eigendata. These are finite-size pointwise counterexamples to scalar maximum damping, awaiting independent review; no large-$N$ or typical-iid conclusion is claimed.

The [entry](../ENTRY.md) was reread in full. This is a new scalar-drift probe, distinct from the earlier even-moment obstruction and ordinary ETH diagonalization diagnostics. All calculations use $N=10$, positive parity, $D=16$, $M=\binom{10}4=210$, and the exact prescribed normalization

$$
H(J)=\sum_IV_IJ_I,
\qquad V_I=\Gamma_I/\sqrt{210},
\qquad A=i\gamma_1\gamma_2=-Z_1,
\qquad \mathcal L=\sum_I\partial_I^2-\sum_IJ_I\partial_I.
$$

## Exact branch formula

At a simple eigenvalue $E_j$, write $\psi=\psi_j$, $a_j=\langle\psi,A\psi\rangle$, and

$$
R_j=\sum_{k\ne j}\frac{P_k}{E_j-E_k}.
$$

For one coefficient direction $V=V_I$, normalized eigenvector perturbation in the parallel gauge gives

$$
\psi'=R_jV\psi,
\qquad
\psi''=2R_jVR_jV\psi-2\langle V\rangle_jR_j^2V\psi
-\langle VR_j^2V\rangle_j\psi.
$$

Consequently the complete directional Hessian is

$$
\begin{aligned}
\partial_I^2a_j={}&2\langle R_jV_I\psi,A R_jV_I\psi\rangle\\
&+4\operatorname{Re}\langle\psi,A R_jV_IR_jV_I\psi\rangle\\
&-4\langle V_I\rangle_j\operatorname{Re}\langle\psi,A R_j^2V_I\psi\rangle\\
&-2a_j\langle\psi,V_IR_j^2V_I\psi\rangle.
\end{aligned}
\tag{1}
$$

Positive radial scaling of $J$ preserves every eigenprojector, so $J\cdot\nabla a_j=0$. Thus summing (1) over all 210 quartic directions gives $\mathcal La_j$ exactly. No coefficient subsampling or independent-entry replacement is made.

Let $F=\max_j|a_j|$, or restrict the maximum to the prescribed central band. If its maximizer $j_*$ is unique and $a_{j_*}\ne0$, then locally

$$
F=\operatorname{sgn}(a_{j_*})a_{j_*},
\qquad
\mathcal LF=\operatorname{sgn}(a_{j_*})\mathcal La_{j_*}.
\tag{2}
$$

For the central maximum also require that no eigenvalue is exactly at $\pm1$, so its index set is locally unchanged. These are open conditions. Formula (2) does not differentiate across a selector-switch surface.

The [exact diagonal flow](diagonal-noise-flow.md) separates (1) into

$$
\mathcal La_j
=2\sum_{k\ne j}\frac{c_{jk}(a_k-a_j)}{(E_j-E_k)^2}
+\text{coherent term},
\qquad
c_{jk}=\sum_I|\langle k|V_I|j\rangle|^2.
\tag{3}
$$

At a full-spectrum absolute maximizer, the first term multiplied by $\operatorname{sgn}(a_j)$ is nonpositive. There is no such automatic sign for a restricted central maximum because outside-band states still contribute. The retained central example nevertheless has a negative pair term, isolating the coherent obstruction there as well.

## Interior central witness from an iid draw

Use NumPy's `default_rng(27348).standard_normal(210)`, with coefficients in lexicographic order of `combinations(range(10), 4)`. The supplied Jordan–Wigner builder uses the first mode as the most significant bit. The unique central maximizer is index 8 in zero-based ordering and has positive $a_j$. The tables retain the discovery-stage decimal approximations; the rigorous certificate below applies to the rounded rational inputs.

| Quantity | Original iid coefficient vector | Coefficients rounded to six decimal places |
| --- | ---: | ---: |
| Selected energy | $0.1404450512546933$ | $0.1404450322120490$ |
| Central maximum $F$ | $0.1189280015055247$ | $0.1189288136280165$ |
| Margin above second-largest central absolute diagonal | $0.0053212007954720$ | $0.0053228721386244$ |
| Nearest eigenvalue gap | $0.0445491514872269$ | $0.0445492606710451$ |
| Smallest distance of any eigenvalue from either band edge | $0.0023524845926279$ | $0.0023524844090947$ |
| Signed pair drift | $-0.9776762575217306$ | $-0.9777835860372477$ |
| Signed coherent drift | $2.760126785501382$ | $2.760112148728315$ |
| Total $\mathcal LF$ | $1.782450527979651$ | $1.782328562691068$ |

The winner itself is far from a band edge. The positive drift is not caused by a switch or by the pair-averaging term. Since its diagonal is positive and exceeds all central absolute diagonals, it is also the unique central signed maximum.

The complete original and rational coefficient vectors, integer matrix numerator, and all eigensystem values are in [maximum-drift-witness.json](maximum-drift-witness.json).

## Full-spectrum witness within the pure-quartic family

Start with `default_rng(598).standard_normal(210)`. Multiply by $0.01$ precisely the coefficients whose quartic monomials commute with $A$, leaving the anticommuting coefficients unchanged. A quartic anticommutes with $A$ exactly when its support contains one of Majorana labels 1 and 2 but not both. This changes only the evaluation Hamiltonian. The noise generator in (1) still sums every original, equally normalized iid quartic direction.

This remains a pure-quartic Hamiltonian. It lies near the subspace anticommuting with $A$, where each nonzero-energy eigenstate has zero $A$ diagonal. The observed positive drift occurs after a small commuting perturbation removes the equal-absolute-value pairing.

The unique full-spectrum maximizer is index 6 in zero-based ordering, again with positive $a_j$:

| Quantity | Controlled coefficient vector | Coefficients rounded to six decimal places |
| --- | ---: | ---: |
| Selected energy | $-0.2351021864902836$ | $-0.2351021661244266$ |
| Full-spectrum maximum $F$ | $0.0046739454658315$ | $0.0046737626426005$ |
| Margin above second-largest absolute diagonal | $0.0005689795325255$ | $0.0005689459410185$ |
| Nearest eigenvalue gap | $0.0467825191667710$ | $0.0467824899838205$ |
| Signed pair drift | $-0.1628648536290868$ | $-0.1628549015084191$ |
| Signed coherent drift | $0.9859816867217579$ | $0.9859842387076958$ |
| Total $\mathcal LF$ | $0.8231168330926710$ | $0.8231293371992767$ |

This is also the unique full-spectrum signed maximum. The coherent term overwhelms a strictly negative pair term. The full rational data are in [maximum-drift-global-witness.json](maximum-drift-global-witness.json).

## Computational record

[maximum_drift_probe.py](maximum_drift_probe.py) evaluates all terms in (1), and [maximum_drift_control.py](maximum_drift_control.py) explores the commuting-block and allowed quartic-source pencils. Both reuse the explicit Majorana action in [diag_probe.py](diag_probe.py). [maximum_drift_witness.py](maximum_drift_witness.py) reproduces and preserves rational witnesses.

The initial iid batch used seeds 0 through 999. Its extension used seeds 1000 through 50999. Among the combined 51,000 samples, no full-spectrum positive maximum drift was found, but five central positive drifts occurred. This negative full-spectrum sampling signal did not establish a maximum principle: the controlled batch found 579 positive full-spectrum drifts among 15,000 pencils based on 1,000 underlying seeds. Those pencils are correlated controlled inputs, not 15,000 iid disorder draws. The full summaries and strongest examples are retained in [maximum-drift-probe.json](maximum-drift-probe.json), [maximum-drift-probe-extended.json](maximum-drift-probe-extended.json), and [maximum-drift-control.json](maximum-drift-control.json).

The exact radial derivative $\sum_IJ_I\partial_Ia_j=0$ was checked numerically in the iid scan, with maximum recorded error below $9\times10^{-12}$. Full 210-direction centered finite differences of the actual central maximum at seed 27348 gave $1.7824190$, $1.7824467$, and $1.7824463$ at coefficient steps $0.003$, $0.001$, and $0.0003$. None of the 420 perturbations at each step changed the selected index. Direct finite differences of the rational global maximum were also positive with no index change; cancellation error grows at the smallest step. These are diagnostics of the analytic formula, not interval certificates.

Reproduction commands from the repository root include:

```sh
uv run research/syk-strong-subsystem-eth/work/maximum_drift_probe.py --samples 1000 --keep-records --output <output.json>
uv run research/syk-strong-subsystem-eth/work/maximum_drift_probe.py --seed-start 1000 --samples 50000 --output <output.json>
uv run research/syk-strong-subsystem-eth/work/maximum_drift_control.py --samples 1000 --output <output.json>
uv run research/syk-strong-subsystem-eth/work/maximum_drift_witness.py --seed 27348 --commuting-scale 1 --central --output <output.json>
uv run research/syk-strong-subsystem-eth/work/maximum_drift_witness.py --output <output.json>
```

## Interval certificate

The rational inputs have standardized coefficients with denominator $10^6$. Their files also preserve the integer real and imaginary numerators of

$$
B=\sum_IJ_I\Gamma_I=\sqrt{210}\,H.
$$

Working with $B$ and coefficient directions $\Gamma_I$ leaves every coefficient derivative of the eigenprojector unchanged, and avoids normalization radicals in the matrix entries. The central band becomes $[-\sqrt{210},\sqrt{210}]$ in this representation.

[maximum_drift_certificate.py](maximum_drift_certificate.py) reconstructs the integer Jordan–Wigner matrix $B_{\mathrm{num}}=10^6B$ directly from the rational coefficients. It computes its exact characteristic polynomial over $\mathbb Z$ using SymPy and isolates all 16 roots by exact rational Sturm intervals of width at most $10^{-60}$ in the integer-matrix eigenvalue units. The intervals prove that all roots are real and simple. Faddeev–LeVerrier reconstruction then evaluates

$$
P_j=\frac{\operatorname{adj}(\lambda_jI-B_{\mathrm{num}})}{p'(\lambda_j)}
$$

in 512-bit Arb ball arithmetic. The reduced resolvent is formed for $B=B_{\mathrm{num}}/10^6$, and the full covariance $X\mapsto\sum_I\Gamma_IX\Gamma_I$ evaluates the complete generator. This is exactly the standardized-coefficient OU generator of the prescribed normalized Hamiltonian. No floating eigenvalue or eigenvector from the discovery files is used.

The completed [certificate JSON](maximum-drift-certificate.json) records both input SHA-256 hashes, exact characteristic coefficients, rational root intervals, every physical-energy and diagonal ball, and the drift decomposition. Its signed total-drift enclosures are

$$
\begin{aligned}
\mathcal LF_{\mathrm{central}}
&\in 1.7823285626912788001339735929220704
\ \pm\ 3.83\times10^{-35},\\
\mathcal LF_{\mathrm{global}}
&\in 0.82312933719922791454387606308060488
\ \pm\ 3.70\times10^{-36}.
\end{aligned}
$$

In particular it certifies the following strict rational bounds:

| Property | Central witness | Global witness |
| --- | ---: | ---: |
| Total drift lower bound | $17/10$ | $4/5$ |
| Margin over every competing absolute diagonal in the selected index set | $1/200$ | $1/2000$ |
| Nearest gap of the selected eigenvalue | $1/25$ | $1/25$ |
| Distance of every eigenvalue from either physical band edge | $1/1000$ | $1/1000$ |

The pair drift is certified strictly negative and the coherent drift strictly positive in both cases. The selected diagonals are positive, so these are also counterexamples for the respective signed maxima. The certificate deals with explicit finite simple-spectrum points; it assumes no ensemble integrability of squared inverse gaps.

The certificate is reproducible from the repository root with

```sh
uv run research/syk-strong-subsystem-eth/work/maximum_drift_certificate.py
```

## Positive threshold excess

The certified maximum balls also give $F_{\mathrm{central}}>1/10$ and $F_{\mathrm{global}}>1/250$. These thresholds lie strictly below the respective selected maxima, while the winner and band margins above remain strictly positive. Therefore the positive-threshold excesses are smooth in neighborhoods of the witnesses and satisfy

$$
\boxed{
\mathcal L(F_{\mathrm{central}}-1/10)_+>17/10,
\qquad
\mathcal L(F_{\mathrm{global}}-1/250)_+>4/5.
}
$$

For the central witness, $F_{\mathrm{central}}$ is exactly the one-mode subsystem trace defect $\Delta_{10,1}$, because positive parity makes that one-mode reduced state diagonal. Thus the positive drift persists after passing to an actual fixed badness threshold; it is not an effect of evaluating a maximum at zero defect or on a switching boundary.

More generally, for any $C^2$ increasing convex scalar function $\phi$ with $\phi'(F)>0$ at either witness, the exact diffusion chain rule gives

$$
\mathcal L\phi(F)=\phi'(F)\mathcal LF+\phi''(F)\Gamma(F)>0,
\qquad
\Gamma(F)=\sum_I(\partial_IF)^2\ge0.
$$

All derivatives here are finite at the explicit simple-spectrum points. Merely replacing averaged moments by a convex function of scalar worst-state badness therefore does not restore a pointwise no-forcing maximum principle. A comparison retaining positive forcing or additional typical-event assumptions remains possible.

## Scope

The certified strict witnesses rule out the universal pointwise assertion $\mathcal L\max_j|a_j|\le0$ for this quartic family, as well as its corresponding signed-maximum assertion. They also rule out purely negative scalar damping with no forcing at those points. They do not rule out a comparison with an appropriate positive forcing, a high-probability large-$N$ inequality, or a different observable.

Simplicity, selector uniqueness, fixed central-band membership, and strict drift signs persist by continuity on open neighborhoods of the rational inputs. Those neighborhoods have positive probability under the full iid Gaussian coefficient law at $N=10$. No numerical lower bound on that probability, and no lower bound uniform in $N$, is claimed.

The finite-size choice $N=10$ has special covariance geometry and supplies no asymptotic rate. These drift witnesses are not counterexamples to strong subsystem ETH. They establish that passing from positive moments to a scalar maximum does not remove the pointwise coherent-noise obstruction. The complete derivation and certificate remain awaiting independent review.
