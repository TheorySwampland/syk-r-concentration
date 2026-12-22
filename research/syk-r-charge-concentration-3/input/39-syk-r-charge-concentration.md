# 39. Finite-N R-charge concentration in the standard N=2 SYK model

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/a5bb99673778f7c67bf9b8126ac7dc0559afe355/research/hep-th-open-problems-significance-2026-09-28.md#problem-39) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/a5bb99673778f7c67bf9b8126ac7dc0559afe355/research/evaluation-criteria-v2-2026-09-28.md) · [Research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/a5bb99673778f7c67bf9b8126ac7dc0559afe355/research/records/hep-th-bps-additions-2026-09-29.md)

Stable problem ID: 39. Reviewed 2026-09-29. **Well-posedness: Pass. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/a5bb99673778f7c67bf9b8126ac7dc0559afe355/research/records/full-current-significance-review-2026-10-08.md#problem-39).

**Specified proposition — RC.** For every odd integer $q\ge3$ and every integer $N\ge q$, set
$$
V_N=\mathbb C^N,\qquad E_N=\Lambda^\bullet V_N,\qquad
d_C(\alpha)=C\wedge\alpha,\qquad C\in\Lambda^q V_N.
$$
Exterior powers outside degrees $0,\ldots,N$ are zero. Since $q$ is odd, $d_C^2=0$. Define
$$
H_C^p=
\frac{\ker(d_C:\Lambda^pV_N\longrightarrow\Lambda^{p+q}V_N)}
{\operatorname{im}(d_C:\Lambda^{p-q}V_N\longrightarrow\Lambda^pV_N)},
\qquad h_C^p=\dim_{\mathbb C}H_C^p.
$$
For $a\in\{0,\ldots,q-1\}$, define
$$
\chi_a(N,q)=
\sum_{\substack{0\le p\le N\\p\equiv a\;(\mathrm{mod}\ q)}}
(-1)^{(p-a)/q}\binom Np,
\qquad
\operatorname{Cent}_{N,q}(a)=
\underset{\substack{0\le p\le N\\p\equiv a\;(\mathrm{mod}\ q)}}{\arg\min}
\left|p-\frac N2\right|.
$$
Prove that a nonempty Zariski-open dense subset
$U^{\mathrm{RC}}_{N,q}\subset\Lambda^q\mathbb C^N$ exists such that, for every $C\in U^{\mathrm{RC}}_{N,q}$ and every residue $a$ with $\chi_a(N,q)\ne0$, writing $\operatorname{Cent}_{N,q}(a)=\{p_a\}$, one has
$$
h_C^p=
\begin{cases}
|\chi_a(N,q)|,&p=p_a,\\
0,&p\ne p_a
\end{cases}
\quad\text{for every }0\le p\le N
\text{ with }p\equiv a\pmod q.
$$
The open set may depend on $(N,q)$, but must work simultaneously for every indicated residue and degree. Genericity refers to the **full complex coefficient space**, not to a chosen sparse or structured family. No large-N qualification or fixed cubic interaction is substituted.

**Precision A.** The ground field, parameter ranges, differential, cohomology, index, center, genericity and quantifier order determine a single finite-dimensional algebraic statement. The center is unique whenever the index is nonzero: the only tied case has $N$ odd and $a\equiv(N-q)/2\pmod q$, and its index vanishes. All maps are finite matrices whose entries are linear in the coordinates of $C$; there is no operator-domain or limiting prescription to choose. Nonemptiness of the required open set is the conclusion, not a missing definition.

**Scope: original conjecture / subproblem.** This is exactly the user-supplied Conjecture 1, “RC: finite-N R-charge concentration,” in the standard one-flavor model. It sharpens the macroscopic-index, large-Hilbert-space concentration proposal of [Chang–Chen–Sia–Yang, §1.2, Conjecture 1, v3 dated 23 November 2025](https://arxiv.org/html/2412.06902v3#S1.SS2). It addresses the concentration component for this specified supercharge family; it does not assert the broader supercharge-chaos conjecture.

**Existing baseline.** Euler–Poincaré already determines the signed index in each residue, but does not exclude opposite-parity BPS pairs. Finite-dimensional Hodge theory identifies $H_C^p$ with degree-p zero-energy states of $d_Cd_C^\dagger+d_C^\dagger d_C$. The physical charge convention is $\mathcal R=(p-N/2)/q$.

[Lundqvist–Nicklasson, 9 March 2018, Propositions 4.4–4.5 and 5.1](https://arxiv.org/html/1803.03563v1) prove the cubic profile for $3\le N\le17$, including the exceptional $N=9$ case, and restricted ranges at higher odd degree. Its Question 6.1 asks for stronger generic Hilbert-series information. [Marchesi–Miró-Roig, v2 dated 13 September 2025, Question 6.3 and Remark 6.4](https://arxiv.org/html/2501.15635v2) still describe the related principal-ideal Hilbert-function problem as open.

The newest directly relevant physical source, [Chryssanthacopoulos–Vegh, 12 August 2026, Appendix A.1, Conjecture A.1](https://arxiv.org/html/2608.12160v1#A1.SS1), explicitly assumes its block-rank formula. It reports finite checks for $q=3,5,7,9$ and $q\le N\le14$; its cohomological walk identification is conditional. None of these results proves the requested universal quantifiers.

**Baseline refresh, 2026-10-08.** The checked [arXiv record for Chryssanthacopoulos–Vegh](https://arxiv.org/abs/2608.12160) still has only the August 2026 version. Its [Appendix A.1, Conjecture A.1](https://arxiv.org/html/2608.12160v1#A1.SS1) labels the rank formula conjectural and uses it conditionally. Fresh concentration and generic odd-principal-ideal searches located no universal proof or counterexample for RC. The outstanding contribution is the exact all-q, all-N cohomology profile; finite-instance genericity and known indices do not supply it.

**Pure theoretical physics: Tier 2, lower.** Determines exact BPS fermion-number support and multiplicities in every nonzero-index sector, for all allowed finite models and generic full complex couplings. The finite-dimensional Hodge correspondence already identifies the cohomology with actual ground states, so this supplies information beyond the protected index by excluding cancelling BPS pairs in those sectors. The all-N statement also gives the closed charge-window consequence below. This remains a substantial but bounded contribution to supersymmetric many-body physics; no universal supercharge-chaos principle, spectral gap, or black-hole charge law in other theories is implied.

**Mathematics: Tier 2, lower.** A uniform generic cohomology-support and dimension theorem for multiplication by a single arbitrary odd-degree form in an exterior algebra. It settles exactness away from the center in the specified generic principal-ideal problem and determines the full generic cohomology for even N. This algebraic structure is not supplied by finite rank checks or genericity alone. The target does not determine all odd-N endpoint multiplicities, solve general Hilbert-function conjectures, or provide a method for generic ideals.

**Cross-field contribution.** This is an exact algebraic translation of BPS counting, not only an analogy. Writing $A_C(t)=\operatorname{Hilb}(E_N/(C),t)$ and $P_C(t)=\sum_p h_C^pt^p$, rank counting gives
$$
(1+t^q)A_C(t)=(1+t)^N+t^qP_C(t).
$$
Thus charge-sector cohomology constrains the principal quotient's Hilbert series, while a rank theorem supplies actual supersymmetric ground-state degeneracies.

**Direct consequences and limits.** At one fixed odd N, the statement imposes no condition on its zero-index residue. However, for each fixed odd q the **all-N** version is equivalent to generic vanishing outside the closed window $|2p-N|\le q$. Indeed, even dimensions have no zero-index residue; a witness in dimension $N-1$ extends to odd dimension N with cohomology $H^p\oplus e\wedge H^{p-1}$, and upper semicontinuity transfers its outside-window vanishing to generic forms. The case $N=q$ is immediate. This direct implication is included in the assessment, rather than discarding it because RC's displayed formula omits a residue. Top-wedge duality makes the two endpoint dimensions equal, but their value at $p=(N\pm q)/2$ remains undetermined when N is odd.

The proposition does not include the cubic endpoint selector E3, a complete odd-N Hilbert series, nongeneric couplings, prescribed sparse ensembles, a positive-energy gap, random-matrix statistics, ETH, or concentration in other supersymmetric theories. For fixed q, the specified nonzero-index degrees satisfy $p_a/N\to1/2$; that asymptotic location alone is much weaker than RC.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 lower, medium confidence. Mathematics: Tier 3 upper–Tier 2 upper, medium confidence. The current assessment and reasons for retaining or changing it are recorded in the [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/a5bb99673778f7c67bf9b8126ac7dc0559afe355/research/records/full-current-significance-review-2026-10-08.md#problem-39).

## Well-posedness and open-status check

**Verdict: PASS; retain the exact RC target as A.** Each $(N,q)$ has its own irreducible affine coefficient space. The common generic-rank stratum is nonempty and Zariski open, but this general fact does not specify its ranks. The substantive assertion is that its cohomology has the displayed support; the multiplicity then follows from the Euler index. A single special form with additional cohomology is not a counterexample to a generic statement. A disproof must establish failure of the generic profile for at least one admissible $(N,q)$. Conversely, verified nonvanishing minors for every required degree and pair could prove the statement. Witnesses at only finitely many pairs cannot settle it.

The precise finite-instance argument in [Chang–Chen–Sia–Yang, v3, §1.1, equations (1.8)–(1.9)](https://arxiv.org/html/2412.06902v3#S1.SS1) transfers a suitable rank witness to generic coefficients. It does not construct witnesses uniformly for all q and N. This matters when reading the paper's broader physical description of concentration. The local RC document is the source of the exact all-finite-N version evaluated here, rather than a claim that its full quantifiers are already a theorem in that paper.

The known algebraic counterexample must be scoped correctly. [Lundqvist–Nicklasson, §5](https://arxiv.org/html/1803.03563v1#S5) disprove the older Moreno–Socías–Snellman Conjecture 6.1 at $(N,q)=(21,11)$: the degree-five square multiplication block has even rank and odd dimension. This forces cohomology at $p=5$, exactly the allowed boundary $(N-q)/2$, in a zero-index residue. It therefore refutes that stronger old formula, not RC. Likewise, the cubic $N=9$ endpoint exception is not a violation of the closed window or the nonzero-index assertion. The two conjecture numbers must not be conflated with the present local Conjecture 1.

The fresh search, completed **29 September 2026**, covered the exact SYK paper identifiers, R-charge-concentration proof/theorem queries, generic exterior principal ideals and recent Hilbert-series developments. The August 2026 SYK paper retains its rank statement as conjectural. [Boij–Lundqvist, 24 August 2026, §5](https://arxiv.org/html/2608.22823v1#S5), resolves a different exterior-algebra problem involving two generic quadratic generators, not the present single odd generator. [Fröberg–Löfwall, v2 dated 7 October 2025, published July 2026](https://arxiv.org/html/2504.13591v2), establishes general genericity results without the requested odd-form profile. No proof, claimed universal proof, or counterexample to the precise RC statement was located. The remaining gap is the all-q, all-N concentration theorem. “Supported open” records this bounded source review, not guaranteed coverage of unpublished or unindexed work.

## Source and provenance

The specified statement is Conjecture 1 (RC) of the user-supplied document *Concentration Conjectures for the Standard N=2 SYK Model*, dated 27 September 2026. Local source: `notes/n2-syk-r-charge-concentration/conjectures.tex`. The file was clean relative to source-project commit `b683486960f46b844fff7e0d3f5e090343fbfbf3` when read on 29 September 2026; SHA-256: `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`. This pins the source without linking to or reproducing the private research repository. The local source and repository were not modified.
