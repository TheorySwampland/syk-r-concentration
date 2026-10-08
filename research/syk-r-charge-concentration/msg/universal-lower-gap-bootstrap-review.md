# Independent review of universal lower-gap bootstrap

Date: 2026-10-08. Reviewer: Lacia (`/root/kernel_wall_whole_review`). Verdict: **PASS for the complete source and its stated scope.** No mathematical correction is required.

## Source binding and independence

The complete reviewed source is [Universal lower-gap bootstrap](universal-lower-gap-bootstrap.md), SHA-256 `a57cdc735fccb94c0d7f2d158e0edf30367fb71b03be9e36dd28858f031c51bc`. Its hash was checked before this review was written. The source was not edited.

The reviewer did not contribute to the derivation. An initial analytic check of the proposed argument was followed by reading and independently checking every section of the frozen complete source. The read-only checker `/root/kernel_wall_whole_review/dependency_quantifier_check` separately checked the Buchsbaum–Eisenbud indexing, rank equations, local cancellation, and reflexivity argument; its agreement was not substituted for the complete review.

The geometric input and its complete review were read with their actual quantifiers:

* [Lower-gap bad-locus shadow codimension growth](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/lower-gap-bad-locus-shadow-codimension-growth.md), SHA-256 `c243f84dd5e8979951effe92006a4ea5a318dcc56e2f11e325f1bc35f4424483`.
* [Independent shadow review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/lower-gap-shadow-codimension-growth-independent-review.md), SHA-256 `f404a57a7173088c83a1dc2a4b63d7581f4d0bdae272d92efa41449a30d49374`.

The [accepted Veronese bridge](../work/veronese-bridge.md), SHA-256 `4163ed0c0591260bd93ad0057318ea1dd0b35c13fb5a24c6724efeb13d266a9c`, and its [complete review](veronese-review.md), SHA-256 `e464d4785ad3ef6ac5f63a0428327d24aa198f6279077c7fa169995ebee85139`, supply the representation-theoretic translation. The fixed conjecture's all-dimensional equivalence was checked directly. The accepted finite-dimensional coverage was read from [RESULT](../output/RESULT.md). No certificate, rank experiment, parameter scan, or plethysm computation was replayed.

## Geometric hypothesis and rank ideal

For every required earlier degree \(j\), the hypothesis gives a proper **full** lower-gap bad locus at \(n_j=2j+q+1\). This is the hypothesis needed by the accepted shadow theorem. Exactness at degree \(j\) alone would not suffice.

Full-gap propagation to larger dimension is valid. For example, adjoining spectator variables gives a direct sum of exterior-degree shifts of the original complex; vanishing in every degree through \(j\) removes every summand that could contribute through \(j\). The accepted cone argument gives the same propagation for forms whose one-line quotient has the gap.

At the target dimension, generic exactness before \(F_p\) gives the actual rank recurrence
\[
r_j+r_{j-q}=\binom Nj,\qquad r_{a-q}=0,
\]
and hence the alternating sum in source equation (6). Thus the ranks used in the determinantal ideals are established, rather than merely named.

At any specialization the incoming rank cannot exceed its generic value. If the outgoing rank is smaller than \(r_j\), the displayed recurrence forces positive cohomology at \(j\). Therefore
\[
V(I_{r_j}(D_j))\subseteq\mathcal B_{N,j}.
\]
The direction of this inclusion is correct. Simultaneous incoming rank loss strengthens the conclusion.

For homological index \(i=(p-j)/q\ge1\),
\[
N-n_j\ge2qi,\qquad
\operatorname{height}I_{r_j}(D_j)
\ge\binom{q+2qi}{q}\ge i+2.
\]
The last estimate follows already from \(\binom{q+x}{q}\ge x+1\) and \(2qi+1\ge i+2\). Every rank is positive because \(j+q\le N\), so an exterior basis monomial disjoint from a decomposable \(q\)-form has nonzero image. The full coefficient ring is a regular Cohen–Macaulay domain, making grade equal to height.

## Exactness criterion

The indexing and hypotheses were checked against the primary statement in [Buchsbaum–Eisenbud, *What Makes a Complex Exact?*, §1, Corollary 1, pp. 260–261](https://eisenbud.github.io/papers/pdfs/1973-002.pdf), and the formulation in [Stacks Project, Proposition 10.102.9](https://stacks.math.columbia.edu/tag/00MR).

The complex ends at \(F_p\), in homological degree zero. Its relation \(D_{j+q}D_j=0\) is the actual universal identity \(\mathcal C^2=0\), valid for odd \(q\) in characteristic zero. The rank equations hold at every positive-index term, including injectivity at the left end. The established grades exceed the respective indices. Buchsbaum–Eisenbud therefore gives exactness at all positive indices; appending \(Q_p\) gives a free resolution.

No surjectivity onto \(F_p\), and no generic vanishing of \(H^p\), is required or inferred at this stage. This endpoint distinction is necessary for the theorem's earlier-degree-only hypothesis.

## Local cancellation and reflexivity

At a prime of height \(h\), every minor ideal of index \(i\) with \(i+2>h\) becomes the unit ideal. The corresponding matrix has its generic rank on the residue-field fiber. A unit minor of that size splits an identity block; all larger minors vanish identically, so the complementary block is zero.

Cancellation from the left end is justified more precisely as follows. At the current leftmost term, exactness makes the outgoing map injective, so its rank equals the remaining source rank. A unit minor splits off that entire source together with a direct summand of its target. Composition zero makes the next map vanish on the canceled target summand. Removing those zero columns preserves the next map's rank and its maximal-rank minor ideal. The same argument can therefore be iterated.

All indices \(i\ge\max(1,h-1)\) can be canceled. The remaining resolution has length at most \(\max(0,h-2)\), including when the original resolution was shorter. The local depth bound gives
\[
\operatorname{depth}(Q_p)_{\mathfrak p}\ge\min(h,2).
\]
The positive-rank observation is valid: \(p<N/2\), so \(\binom N{p-q}<\binom Np\) when \(p\ge q\). Every localization of \(Q_p\) is therefore nonzero. A positive-height associated prime would have depth zero and contradict the bound. Hence \(Q_p\) is torsion-free. The same inequality gives \(S_2\); over the normal domain \(S\), these properties imply reflexivity.

For \(p<q\), \(Q_p=F_p\) is free and the hypothesis list is empty, exactly as stated.

The outgoing map factors through \(Q_p\), and its image in \(F_{p+q}\) is torsion-free. At a positive-height prime, a nonzero torsion-free module has depth at least one. Applying the depth lemma to
\[
0\longrightarrow\mathcal H^p\longrightarrow Q_p
\longrightarrow\operatorname{im}D_p\longrightarrow0
\]
therefore gives depth at least two for \(\mathcal H^p\) at primes of height at least two. The cases of zero image or zero kernel cause no problem. Since \(\mathcal H^p\subseteq Q_p\), it is torsion-free, and the height-one depth condition follows as well. Thus it is reflexive. This argument does not require flatness of the image or of the cohomology module.

## Generic and all-dimensional consequence

Exact localization gives
\[
\mathcal H^p\otimes_S\operatorname{Frac}(S)
\cong H^p_{\operatorname{Frac}(S)},
\]
whose dimension is the generic physical cohomology dimension. A torsion-free module of rank zero is zero. The universal module is graded, so its vanishing is equivalent to the vanishing of every coefficient-degree component. This proves all three equivalences in source equation (3).

The all-dimensional statement has the correct quantifiers. The [fixed baseline](../input/conjectures.baseline.tex), Proposition “Equivalence after quantifying over all dimensions,” proves all-dimensional RC equivalent to all-dimensional GCW for each fixed odd \(q\). It does not assert fixed-pair equivalence at odd \(N\), and the new source does not need that stronger claim.

At \(n_j=2j+q+1\), every degree \(k\le j\) lies strictly below the GCW window. Thus all-dimensional GCW supplies every geometric hypothesis and the target generic vanishing. Conversely, universal lower-window vanishing gives generic lower-window vanishing. For any fixed \(N\), finitely many open rank conditions can be intersected; ordinary specialized exterior duality gives the upper physical window on the same generic set. This yields GCW. No universal upper-window reflexivity or duality is used.

The accepted bridge identifies \(\mathcal H^p_d=0\) with absence of partitions of width at most \(N\) in \(\mathcal K_{d,N-p}^{(q)}\). Therefore the asserted equivalence with the entire strict-lower-window collection follows. It uses the stable width cutoff \(\mu_1\le N\), without adding a partition-length cutoff. The new bootstrap supplies the saturation implication conditionally from earlier physical degrees; it does not prove any still-unknown width exclusion.

## Range and remaining scope

The cubic consequence follows from accepted all-dimensional cubic GCW at every required critical dimension:
\[
q=3,\qquad N\ge2p+4
\quad\Longrightarrow\quad
\mathcal H^p_d=0\quad\text{for all }d\ge0.
\]
Every physical layer is included.

The numerical ranges in the table follow exactly from the current consecutive even-dimensional coverage:

| \(q\) | Last accepted critical dimension | Largest universally vanishing \(p\) | Largest \(p\) with reflexivity and equivalence |
| --- | --- | --- | --- |
| \(5\) | \(40=2(17)+6\) | \(17\) | \(17+5=22\) |
| \(7\) | \(38=2(15)+8\) | \(15\) | \(15+7=22\) |
| \(9\) | \(30=2(10)+10\) | \(10\) | \(10+9=19\) |

For universal vanishing, propagation from the critical dimension supplies the target full gap at every larger \(N\). For reflexivity, only earlier degrees through \(p-q\) enter. The still-unproved critical dimensions \(42,40,32\) are not used. These are bounds on physical degree, while coefficient degree remains unrestricted.

If a first failing critical degree exists for a fixed \(q\), all required earlier full gaps hold by minimality and propagation. Its universal cohomology is consequently torsion-free, and any nonzero universal class there survives localization. This is a conditional description of a possible first defect; it supplies neither a defect nor its exclusion.

The accepted result strengthens universal polynomial exactness and establishes the stated global reformulation. It proves no new generic RC parameter pair, does not establish a universal upper-window vanishing theorem, and does not resolve the full fixed RC objective.
