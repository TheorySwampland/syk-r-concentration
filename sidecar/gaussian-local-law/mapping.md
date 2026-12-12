# Result map

**Review status, 12 December 2026.** The two papers give the same mathematical argument, with identical theorem and equation numbers. The estimates below are manuscript claims supported by the proofs in this copy. No formal certificate or independent referee acceptance of the final argument is claimed. All numbering below refers to the [English](output/pdf/paper-en.pdf) and [Chinese](output/pdf/paper-zh.pdf) papers unless an earlier note is named explicitly.

## Scope of the estimates

In (1.1)–(1.2) the expected normalized second moment is one. Write $d_N=N^{-5/2}$ and $D=2^{N/2-1}$. For each fixed $A>0$ the event has probability at least $1-N^{-A}$ for sufficiently large $N=8k+2$. The event covers all the indicated arguments simultaneously. A lower cutoff or range used for a limiting statement is deterministic. On the event, individual energies and intervals can be selected from the observed spectrum.

| Location | Estimate | Qualification |
| --- | --- | --- |
| [Theorem 1.1](tex/statement.tex), (1.3) and (1.5) | The interval mass discrepancy is at most $C(N^{-1}\lvert I\rvert+d_N)$. | All bounded real intervals, with either convention at each endpoint. Divide by length for the uniform limit when $h_N/d_N\to\infty$. Relative error against Gaussian mass requires a positive density lower bound. |
| [Theorem 1.1](tex/statement.tex), (1.4) and (1.6) | The resolvent error against the Gaussian transform is at most $C(N^{-1}+\exp(-cy/d_N))$ for $y\ge d_N$. | To replace the imaginary part divided by $\pi$ by the density itself, take $h_N\le y\le r_N$, $h_N/d_N\to\infty$ and $r_N\to0$. The two vanishing suprema in Theorem 1.1 also vanish in expectation. |
| [Theorem 1.2](tex/statement.tex), (1.7)–(1.8) | On a fixed compact interval, counts have order $D\lvert I\rvert$ for $\lvert I\rvert\ge L_Kd_N$. The Poisson density has order one for $d_N\le y\le1$. | The hard-window lower bound requires a sufficiently large fixed multiplier. For smaller heights in the stated range, the Poisson kernels can be compared directly. No limiting coefficient at a fixed multiplier follows. |
| [Theorem 2.2](tex/strategy.tex), (2.2)–(2.3) | The supremum of the corrected distribution function error is $O(d_N)$ with high probability and in mean. | The reference density is signed. Its second-moment term is random and of typical size $N^{-2}$. Its fourth and sixth cumulants are computed from the averaged law. The eighth Hermite coefficient comes from the square of the fourth cumulant. |
| [Section 9](tex/conclusion.tex), (9.1)–(9.2) | At shrinking admissible central heights the expected Poisson density tends to $1/\sqrt{2\pi}$. | The order of limits differs from (9.1). Neither eventual finiteness and positivity at fixed size nor the unfolded point-process law is proved here. |

The [significance statement](tex/significance.tex) uses $h=d_N\log N$ for the central count, applies (1.7) only at sufficiently large fixed multipliers and quotes (2.3) for the random correction. The microscopic row indicates an unresolved scale. No assertion about other interaction orders, individual eigenstates or fixed small sizes enters the proof.

## Proof dependencies

| Location | Input and check | Provenance |
| --- | --- | --- |
| [Lemma 2.1 and (2.1)](tex/strategy.tex) | The real structure exchanges the two parity sectors. Their normalized scalar traces agree for each sample. The trace of a marked positive block extended by zero is halved on the full space. | Common ensemble of [11] and [12]. For $e^{it\sqrt N H}$, the frequency conjugate to the original energy is $u=\sqrt N t$. |
| [Lemmas 3.1–3.2](tex/propagation.tex) | The speed bound follows from the two-copy state inequality. A bounded displacement of order $N^{3/2}$ in the dual variables suffices up to time $N^2$. | [11], purity (23), time (5) and the wave construction. [12], single-copy region argument. |
| [Lemmas 4.1–4.2](tex/commutator.tex) | A single commutator changes the grade by two. The band estimate and the iterated commutator bound control the real part of the conjugated quartic polynomial with a loss of order $N^{-2}$. | [11], quartic channel and conjugation method. [12], fixed-power commutator estimates and nonnormal polynomial bound. |
| [Section 5](tex/cutoff.tex) | The derivative factorization (5.2) and retreat in (5.6) pay this loss up to a small fixed multiple of $N^2$. Scalar Plancherel proves (3.1). | [11], moving cutoff. [12], single-wave trace test. The mark is deterministic. The suprema in (3.1) are outside the expectation. |
| [Lemma 6.1](tex/chord.tex) | Connected Wick pairings give the mean and the mean square through $a\sqrt N$ in the variable $u$. | [12], short-time connected bound. The doubled matrix used here encodes the short-time mean square. It plays no role in the long-time propagation. |
| [Lemma 7.1](tex/fluctuation.tex) | A second Gaussian derivative estimate removes the radial term. The diagonal, disjoint and two-site overlap terms have different multiplicities. | [12], fluctuation estimate through second derivatives. |
| [Lemma 8.1 and the three theorem proofs](tex/fourier.tex) | Join the frequency ranges at $a\sqrt N$. The weighted integral is $O(N^{-3+\epsilon})$ for fixed $0<\epsilon<1/2$. Unsmoothing a distribution function costs $O(1/T)$ with $T=c_0N^{5/2}$. Local mass controls the complementary Stieltjes kernel. | [12], Fourier, smoothing and regulator arguments. Both fixed-multiplier bounds follow from (1.3)–(1.4) within this paper. |

## Version and overlap

The anonymous references [11] and [12] identify the unpublished notes by title. The table gives SHA-256 fingerprints of the source texts used to prepare this copy. These fingerprints distinguish versions for a reader with the notes. None of the files is needed for reproduction or as an external proof premise.

| Reference | Note or equation | SHA-256 |
| --- | --- | --- |
| [11] | Two-copy propagation, (1) and (23) | `ea7f2cf86d2fcecf6b1ed655e60a20749710c67387827d095a7cb10a1704b180` |
| [11] | Frequency concentration, (3) | `ff4657829b293e6174ff3a532278cabf43b7faf999355e738efd9a4c0e0dd4a7` |
| [11] | Reduced purity, (23) | `d1fa7b9a78b5978e816e8d1c49116a1337a1f6bca6bc26a0b7f0bdeb9d2dc164` |
| [11] | Transfer estimates, (5) | `a01be1954a289e2bb0f4b34a097b98a271a42e3c3364e011fa8f8d1a3466f024` |
| [12] | Single-copy estimate | `23e7f43c32416f64949c93b1ca284e5a79bfb2062dbdb126237a6c99cdce8929` |
| [12] | Scalar law at the quadratic time endpoint | `98807672e8d7e3d4be340d728cc7ab878d77c39722094a58b5bcdfb0ccd4df0a` |
| [12] | Mesoscopic law below the transfer width | `0b31292a743e2193c0e4bf70bfd1f285e951639acbacad0051176dfab085415f` |

The two-copy notes [11] already treat the same disorder and give a corrected whole-line distribution function bound $N^{-5/2+\alpha}$ with arbitrarily high polynomial confidence for $0<\alpha<1/2$. Choosing $\alpha<\delta$ gives the scalar leading term at $N^{-5/2+\delta}$. The single-copy notes [12] reach $c_0N^2$ in the scaled time and give $O(N^{-5/2})$ in (2.3). This covers arbitrarily slowly diverging ratios $h_N/d_N$, including logarithmic ratios. A larger time range by an unbounded multiplier would require further control. The review copy reuses both contributions. It claims no separate discovery of their overlapping range.

The earlier compact-energy arguments through $N^{-3/4+\delta}$ and $N^{-3/2+\delta}$, and the finer two-sided estimates obtained by a different method, are historical comparisons. A review of the first range does not certify the later argument. Equations (1.3)–(1.8) here all come from the same corrected distribution and trace estimates.

## Formal status

| Item | Status at the stated snapshot |
| --- | --- |
| Atlas problem 5, statement catalogue `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` | The model, positive block, `centralDensity` and `spectralLaplace` specify the full challenge. The declaration `central_sine_limit` ends in `sorry`. The catalogue marks the formalization `Drafted` and the proof `None`. The November statement reviews concern the translation of the problem. |
| Theorems 1.1, 1.2 and 2.2 and their supporting lemmas | Mathematical proofs in the papers. No corresponding Lean proof, compiled proof or Comparator acceptance is asserted. Compilation of the challenge statement or of a related finite-dimensional lemma would not change this status. |
| Reproducibility checks | XeLaTeX compilation and the [offline checks](script/check.py) concern the documents and selected finite identities. No Lean build or proof revalidation was run for this copy. |

The formal challenge expresses the unit-intensity process limit by Laplace functionals on nonnegative continuous functions of compact support. A scalar estimate for one interval contains no analogous information about joint counts at mean spacing. See the [comparison](comparison.md) for the precise version of the public problem.
