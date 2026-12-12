# Claim and evidence map · 结论与证据对照

Section and equation numbers are shared by the [Chinese](output/pdf/paper-zh.pdf) and [English](output/pdf/paper-en.pdf) articles. The TeX links below lead to the common text of each argument. The [formalization guide](lean/README.md) links the original theorem types to the archived outputs.

下表中的“纸面证明”指本稿有完整论证。“已编译”限于所链接的原始目标与假设。“条件推论”说明已编译的蕴含式仍需哪些输入。未获 Comparator 接受的局部结果不能作为第 63 题的验收记录。

## Probability bound · 角度概率

| Paper | Claim and scope | Evidence |
| --- | --- | --- |
| [§1, Theorem 1.1](tex/statement.tex) | Optimizing over parity-averaged inputs fixed before the frame is drawn gives the same exponent for each tail, their union and their intersection at the paired thresholds (1.5). The positive-parity vacuum attains the exponent. | Mathematical proof in §§2–6. The single-mode purity exponent has a [recorded Lean proof](lean/record/PairOneAudit.txt). Finite-size extremality for general $m$ and simultaneous optimization after seeing $U$ are outside the conclusion. |
| [§2, Lemmas 2.1–2.2](tex/variance.tex) | One measurement tree simultaneously approximates every even coefficient through degree $2m$. The error is $O_m(N^{-1/8})$, with a separate discarded weight. The two-slot remainder has Frobenius norm $o(\sqrt N)$. | Mathematical proof. The abstract [split implication](lean/SYK/Consequence.lean) assumes an admissible split. |
| [§3, (3.6)–(3.10)](tex/tilt.tex) | A conditional sphere divergence identity gives a uniform $O(1/N)$ mean squared projection error. The range may be zero or change rank. Three radial bounds yield the three scales in (3.9). | Mathematical proof. The projection is fixed during differentiation and is absent from the rotation net. |
| [§4, (4.1)–(4.7)](tex/replacement.tex) | After uniform control on the rotation group, the same coordinate change annuls the off-diagonal entries within each group for both matrices. The two replacements start from the same frame, each retaining the other original group. | Mathematical proof. [Ordered-word replacement](lean/record/ReplacementAudit.txt) and [fixed residual tests](lean/record/ResidualAudit.txt) give conditional components. |
| [§5, (5.1)–(5.5)](tex/exponent.tex) | The weighted product bound and the two coefficient expansions control the tilted moments. Each marginal gives the same exponent, so the Haar union does too. The input supremum is taken before the dimension limit. | [Two-copy record](lean/record/TwoCopy.txt) covers the required one-sided estimate. The paper also takes an absolute value. [The pointwise record](lean/record/AtlasReplacementAudit.txt) assumes successful tests. The common rate is proved on paper. |
| [§6, (6.1)](tex/vacuum.tex) | For each $b<r<1$ the same event makes the compressed vacuum covariance close to $rJ_0^{\oplus m}$. Its log probability is $\frac{mN}{2}\log(1-r^2)+O_{m,r}(\log N)$. | Mathematical construction for the intersection. See [comparison](comparison.md) for existing Gaussian distributions. |
| [§11, (11.1)](tex/discussion.tex) | The sum over even subsets of real parts of products of ordered complex coefficients is bounded without requiring orthogonality within the lists. | [`twoCopy_raw_weighted_le`](lean/SYK/TwoCopy.lean) allows separate states and real weights. A complex coefficient on nonorthogonal inputs is generally different from its alternating extension. |

## Ensemble · 实际系综

| Paper | Claim and scope | Evidence |
| --- | --- | --- |
| [§1, (1.8)–(1.9)](tex/context.tex) | $N=8k+2$, $k\ge1$, positive parity, independent standard real Gaussian quadruples, closed band, first $m$ spins and trace norm without a half. Empty band gives 2. | [Model](lean/ResearchAtlas/Foundation/SYK.lean) and [definition](lean/ResearchAtlas/Atlas0063SykStrongSubsystemEth/Definition.lean). The [measurability record](lean/record/MarginalAudit.txt) covers the worst defect as a random variable. The convergence question is open. |
| [§7, Lemmas 7.1–7.2](tex/ensemble.tex) | All indices are tested in the same frame. Each fixed rotation may have its own null set. One conditions on the sample before taking the finite union. | [Rotation](lean/record/RotationAudit.txt), [selection](lean/record/SelectedAudit.txt) and [transfer](lean/record/Transfer.txt) records. The expected-cardinality refinement is supplied on paper. |
| [§7, Theorem 7.3, (7.2)](tex/ensemble.tex) | The finite estimate with an almost-sure deterministic cap $k_N$, and the fixed-$m$ limit when $\log(1+k_N)=o(N)$. The empty selected maximum is 0. | Compiled in the actual model. [`syk_index_tail`, `syk_selected_tail`, `syk_selected_tendsto`](lean/SYK/Selected.lean) and [their recorded types and axioms](lean/record/SelectedAudit.txt). Equation (7.3) is the inverted finite bound. |
| [§7, Lemma 7.4](tex/ensemble.tex) | For large $N$ the probability of central-band spectral mass below $1/8$ is at most $\exp[-\binom N4/(128\pi^2)]$. | Mathematical proof using the sixth-degree minorant, the sector trace coupling and the Gaussian rotation inequality. This step is needed for (8.1) with the empty-band convention. The [moment implication](lean/record/EmptyBandAudit.txt) is a separate conditional route to convergence without an exponential rate. |
| [§8, Theorem 8.1](tex/band.tex) | The positive-sector dimension contributes $(\log2)/2$ to the upper exponent. The purity threshold implies the positive constant $P_m$ in (1.10). | The [finite transfer](lean/SYK/Consequence.lean) is unconditional. The [recorded rate implications](lean/record/ConsequenceAudit.txt) require a uniform angular upper bound. The positive band threshold there additionally requires an empty-band limit. The paper proves these inputs. |
| [§8, one-mode check](tex/band.tex) | For $m=1$ the optimal purity exponent is $\frac12\log(2-r)$, and (8.5) retains the empty-band probability explicitly. | [Sphere upper bound](lean/record/SphereOneAudit.txt) and [vacuum, rate and spectral transfer](lean/record/PairOneAudit.txt) compiled. The same receipt's limiting band implication uses an empty-band hypothesis. |
| [§9, Theorem 9.3](tex/fidelity.tex) | The sequential fidelity bound gives a smaller trace-norm upper threshold for fixed $m\ge2$. The uniform threshold $2\sqrt{1-2^{-1/4}}$ holds when $4^m=o(N)$. | Mathematical proof, including the finite beta-product estimate (9.3). This growth condition is not used to extend the sharp fixed-$m$ angular law. |
| [§10, Theorem 10.1](tex/interaction.tex) | For fixed $m\ge2$, $(T_m-\sqrt M\,\Delta_{N,m})_+\to0$ in probability. The probability of a defect at most any deterministic $o(N^{-2})$ tends to zero. | Mathematical proof via a fixed interval, quartic projection and a local sign test. There is no assertion of a deterministic positive multiple of $N^{-2}$ with probability tending to one. |
| [§11, limitation](tex/discussion.tex) | The worst single input and the actual joint family of eigenstates are different optimizations. The results leave $\Delta_{N,m}\to0$ in probability undecided. | No full-problem Comparator acceptance is claimed. |

## Earlier numbering · 早期稿件编号

Several unmodified Lean comments refer to the following earlier equation numbers. They are source references only. No separate working manuscript is needed to read or build this copy.

* `angular.md` (2), (4) and (6) correspond to (2.1), Lemma 2.1 and Lemma 2.2. Its (17) is the Pfaffian formula (6.1), and (18) is the monomial conclusion after Theorem 8.1.
* `purity.md` (2) and (26) are the first two lines of (1.7). Its (9) is the first cutoff in (5.2). Equations (17), (19), (22) correspond to (4.3), (4.4), (4.1). Equations (23)–(24) correspond to (5.1), (5.3) and the ordered-word version (11.1). Its (25) and (1) are (8.2) and (1.10).
* The earlier selection formula (6) is (7.2). The exact model is common to both. Ordered indices are reversed between the written proof and the formalization, which is an immaterial fixed permutation.
* The conditional gradient used here is for $T_D=\log D$. Thus the manuscript's $H_i,G_i,X,L$ in (3.2) equal the corresponding quantities of the original purity calculation multiplied by $2/D$. In (3.7) this factor cancels against the denominator to give the original predictor.

旧稿的两组替换在新稿仍从同一标架分别出发。第 3 节把原来的条件积分估计换成在条件球面上直接分部积分。第 7 节单独证明空带的超指数界，第 10 节只对固定区间取极限，再令区间靠近带边。本稿不将这两个步骤归入早期纯度稿的既有结论。
