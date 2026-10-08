# Universal lower-gap bootstrap

Date: 2026-10-08. Author: Lacia (`/root`). Status: complete candidate for independent review. This note combines the accepted exceptional-locus growth theorem with the Buchsbaum–Eisenbud criterion. It proves no new generic RC parameter pair.

## Statement

Let $q\ge3$ be odd, $V=\mathbb C^N$, $S=\operatorname{Sym}((\Lambda^qV)^*)$, and $\mathcal C\in S_1\otimes\Lambda^qV$ the universal form. Suppress coefficient grading shifts and write

\[
F_j=S\otimes\Lambda^jV,
\qquad D_j=\mathcal C\wedge-:F_j\longrightarrow F_{j+q},
\qquad
\mathcal H^p=\ker D_p/\operatorname{im}D_{p-q}.
\]

Negative exterior degrees mean zero. The incoming quotient is

\[
Q_p=F_p/\operatorname{im}D_{p-q}.
\tag{1}
\]

**Theorem.** Fix $p\ge0$ and $N\ge2p+q+1$. For every integer $0\le j\le p-q$, assume that a generic $q$-form in dimension

\[
n_j=2j+q+1
\tag{2}
\]

has cohomology zero in every physical degree $0\le k\le j$. This is an empty list of hypotheses when $p<q$. Then $Q_p$ and $\mathcal H^p$ are reflexive $S$-modules. In particular,

\[
h^p_{\mathrm{gen}}(N,q)=0
\quad\Longleftrightarrow\quad
\mathcal H^p=0
\quad\Longleftrightarrow\quad
\mathcal H^p_d=0\text{ for every coefficient degree }d\ge0.
\tag{3}
\]

The hypotheses concern earlier physical degrees only. In particular they do not assume the vanishing on the left side of (3).

**Corollary.** For each fixed odd $q\ge3$, the following statements are equivalent:

* RC holds in every dimension $N\ge q$.
* GCW holds in every dimension $N\ge q$.
* For every $N\ge q$ and every $p\ge0$ with $N\ge2p+q+1$, the entire universal module $\mathcal H^p$ is zero.

The last statement concerns the strict lower window. No vanishing theorem for universal polynomial cohomology above the upper window is asserted.

## Accepted geometric input

For fixed $j$, let

\[
\mathcal B_{n,j}
=\{C\in\Lambda^q\mathbb C^n:
H_C^k\ne0\text{ for some }0\le k\le j\}
\tag{4}
\]

be the full lower-gap bad locus. This affine locus is closed. When it is proper in dimension $n_0$, the accepted [conormal-shadow theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/lower-gap-bad-locus-shadow-codimension-growth.md), with its [complete independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/lower-gap-shadow-codimension-growth-independent-review.md), gives

\[
\operatorname{codim}\mathcal B_{n_0+s,j}
\ge\binom{q+s}{q}\qquad(s\ge0).
\tag{5}
\]

This is upstream result 65. Its frozen source hash is `c243f84dd5e8979951effe92006a4ea5a318dcc56e2f11e325f1bc35f4424483`. The theorem applies to the full union (4), with all incoming boundaries included. It is not a codimension assertion for an arbitrary isolated rank stratum.

The same input includes propagation of a full lower gap under adjoining a variable: if a quotient by one line has the gap, the actual cone sequence gives the gap upstairs. Thus every proper starting locus in (2) remains proper at dimension $N$.

## Rank-drop ideal

Set $a=p\bmod q$ and $\ell=(p-a)/q$. First suppose $\ell\ge1$. For each residue degree

\[
j=a,a+q,\ldots,p-q,
\]

the hypotheses and propagation give generic exactness at every degree through $j$ in dimension $N$. Consequently the generic rank of $D_j$ is

\[
r_j=\sum_{u\ge0}(-1)^u\binom N{j-uq}.
\tag{6}
\]

These are actual ranks of the universal matrices over $\operatorname{Frac}(S)$. In particular the adjacent rank sums equal the free-module dimensions at every term before $F_p$.

Let $I_j\subset S$ be the ideal of the $r_j\times r_j$ minors of $D_j$. Its zero locus consists of coefficients at which the outgoing rank is smaller than its generic value. At every specialization the incoming rank is at most its own generic value. Therefore

\[
\operatorname{rank}D_j(C)<r_j
\quad\Longrightarrow\quad
h_C^j
=\binom Nj-\operatorname{rank}D_{j-q}(C)
-\operatorname{rank}D_j(C)>0.
\]

Thus

\[
V(I_j)\subseteq\mathcal B_{N,j}.
\tag{7}
\]

The direction of (7) is essential. A possible simultaneous drop of the incoming rank makes the cohomology larger; it cannot offset the outgoing drop.

Put

\[
i=\frac{p-j}{q},\qquad 1\le i\le\ell.
\]

Since $N-n_j\ge2(p-j)=2qi$, (5) and (7) give

\[
\operatorname{height}I_j
\ge\binom{q+N-n_j}{q}
\ge\binom{q+2qi}{q}
\ge i+2.
\tag{8}
\]

For the last elementary inequality, $\binom{q+x}{q}\ge x+1$ for $q\ge1$ and $x\ge0$, and $2qi+1\ge i+2$ for $q\ge3$, $i\ge1$. All minors used here have positive size: $j+q\le N$, so the universal wedge matrix is nonzero. The polynomial ring is regular and Cohen–Macaulay; hence ideal grade equals height.

## Resolution and reflexivity

Consider the finite free complex

\[
0\longrightarrow F_a\xrightarrow{D_a}F_{a+q}
\longrightarrow\cdots\longrightarrow
F_{p-q}\xrightarrow{D_{p-q}}F_p.
\tag{9}
\]

In homological indexing, $F_p$ has index zero and $D_j$ has index $i=(p-j)/q$. The complex relation is the literal identity $\mathcal C^2=0$. The rank sums from (6) and the grade bounds (8) satisfy the Buchsbaum–Eisenbud exactness criterion. Thus (9) is exact at every term of positive homological index, and it is a free resolution of $Q_p$ after appending its cokernel.

The external input is [Buchsbaum–Eisenbud, *What Makes a Complex Exact?*, §1, Corollary 1, pp. 260–261](https://eisenbud.github.io/papers/pdfs/1973-002.pdf): for a finite free complex, the generic rank sums and grade at least the map's homological index imply exactness at positive indices. Its primary statement and indexing were read directly. In (8) we have two additional units of grade, which supply reflexivity as follows.

Localize at an arbitrary prime $\mathfrak p\subset S$ of height $h$. If a map of index $i$ satisfies $i+2>h$, (8) implies $I_j\not\subseteq\mathfrak p$, so some maximal-rank minor is a unit in $S_{\mathfrak p}$. A matrix with such a minor and no larger nonzero minor splits into an identity block and a zero block.

Starting at the left end of the localized exact resolution, split off these identity blocks. A canceled block is a two-term contractible direct summand. The adjacent differential has zero components on its target because the composition is zero; removing that block therefore preserves the rank-minor condition for the remaining differential. Continuing through every index

\[
i\ge\max(1,h-1)
\]

leaves a free resolution of length at most $\max(0,h-2)$. If the initial length is already smaller, no cancellation is needed. The local depth bound for a finite free resolution consequently gives

\[
\operatorname{depth}_{S_{\mathfrak p}}(Q_p)_{\mathfrak p}
\ge\min(h,2).
\tag{10}
\]

The quotient has positive rank. Indeed its incoming rank is at most $\binom N{p-q}<\binom Np$ when $p\ge q$ and $N\ge2p+q+1$. Inequality (10) excludes every positive-height prime from its associated primes, so $Q_p$ is torsion-free; it also proves Serre's condition $S_2$. Over the normal domain $S$, these imply that $Q_p$ is reflexive.

When $p<q$, the quotient $Q_p=F_p$ is free, and this conclusion holds without a resolution or geometric hypothesis.

Since $D_pD_{p-q}=0$, the outgoing map descends to a map $Q_p\to F_{p+q}$ with kernel $\mathcal H^p$. Its image is torsion-free, being a submodule of a free module. The depth lemma applied to

\[
0\longrightarrow\mathcal H^p\longrightarrow Q_p
\longrightarrow\operatorname{im}D_p\longrightarrow0
\]

gives depth at least two at every prime of height at least two; torsion-freeness handles primes of smaller height. Thus $\mathcal H^p$ is reflexive as well, including the possibility that it is zero.

## Generic consequence

Localization at $\operatorname{Frac}(S)$ is exact and commutes with the homology of this finite free complex. Therefore

\[
\operatorname{rank}_S\mathcal H^p=h^p_{\mathrm{gen}}(N,q).
\]

A torsion-free module of rank zero is zero. This proves (3), with all coefficient degrees retained.

For the all-dimensional corollary, the fixed conjecture's [exact equivalence](../input/conjectures.baseline.tex) already identifies all-dimensional RC with all-dimensional GCW. GCW at each even dimension $n_j=2j+q+1$ supplies all earlier hypotheses of the theorem, and GCW at the target dimension supplies the left side of (3). Conversely, universal lower-window vanishing gives generic lower-window vanishing by localization. Ordinary exterior duality at each specialized generic coefficient then gives the upper physical window, and hence GCW. This converse uses physical duality, without asserting an analogous torsion-free duality for the universal modules.

Under the [accepted Veronese bridge](../work/veronese-bridge.md), the corollary also makes all-dimensional RC equivalent to the entire collection of strict lower-window Schur-width exclusions, in every coefficient degree. This global equivalence does not require a separate unproved saturation premise in higher physical layers.

## Current consequence and limit

Accepted cubic GCW in every dimension now yields

\[
q=3,\quad N\ge2p+4
\quad\Longrightarrow\quad
\mathcal H^p_d=0\quad\text{for every }d\ge0.
\tag{11}
\]

This includes all physical layers, not just the first two incoming layers. It is a universal polynomial strengthening of an already accepted generic theorem, and adds no cubic RC case.

The current consecutive even-dimensional coverage also gives the following uniform consequences. The ranges here count physical degrees $p$, not coefficient degrees; every claimed universal vanishing holds for all coefficient degrees.

| Interaction order | Universal lower-window vanishing | Reflexivity and generic/universal equivalence |
| --- | --- | --- |
| $q=5$ | $0\le p\le17$, $N\ge2p+6$ | $0\le p\le22$, $N\ge2p+6$ |
| $q=7$ | $0\le p\le15$, $N\ge2p+8$ | $0\le p\le22$, $N\ge2p+8$ |
| $q=9$ | $0\le p\le10$, $N\ge2p+10$ | $0\le p\le19$, $N\ge2p+10$ |

For vanishing, the last required critical even dimensions are respectively $40$, $38$, and $30$; extension preserves the full gap at all larger dimensions for each fixed degree. For reflexivity at the larger physical degrees, the last earlier degree is $p-q$, so the same accepted critical inputs suffice. The accepted coverage is recorded at the start of [RESULT](../output/RESULT.md). No inference uses one of the still-unproved critical dimensions $42$, $40$, or $32$.

The first potentially failing critical physical degree for any fixed $q$ therefore has a torsion-free universal cohomology module: all its earlier hypotheses are already true by minimality. A nonzero universal class there would be a genuine generic defect. This does not construct such a class, exclude its existence, bound its coefficient degree more sharply, or prove the remaining width exclusions. The full fixed RC objective remains unresolved.
