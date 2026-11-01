# A uniform paired-volume perturbation target

Date: 2026-11-01. Status: the seed, its even Lefschetz action, and the sufficient perturbation criterion below have complete symbolic derivations. The required odd differential rank is unproved. This note supplies no new complete RC range and no generic counterexample.

The [entry](../ENTRY.md) and [specified proposition](../input/39-syk-r-charge-concentration.md) were read in full. The prior [fixed-bidegree obstruction](../../syk-r-charge-concentration-3/work/uniform-induction.md) and [actual mixed extension](../../syk-r-charge-concentration-3/work/mixed-induction.md) remain valid starting points. This route uses a different seed whose complete cohomology admits an actual strong Lefschetz multiplier.

## Seed in every even dimension

Fix odd $q\ge3$ and even $N\ge q+1$. Write

$$
N=2mq+2r,\qquad 0\le r<q,
$$

and decompose

$$
V=\bigoplus_{j=1}^{m}(U_j\oplus W_j)\oplus S,
\qquad \dim U_j=\dim W_j=q,\quad\dim S=2r.
$$

Choose volume forms on each $q$-block and set

$$
C_0=\sum_{j=1}^{m}(\omega_{U_j}+\omega_{W_j}).
$$

Let $M_T=(\Lambda^{>0}T)/(\Lambda^qT)$ for each $q$-block. Künneth gives the exact graded exterior module

$$
\mathcal M_{N,q}=H_{C_0}
=\bigotimes_{j=1}^{m}(M_{U_j}\otimes M_{W_j})\otimes\Lambda S.
\tag{1}
$$

Its Hilbert series is

$$
\operatorname{Hilb}\mathcal M_{N,q}(t)
=\big((1+t)^q-1-t^q\big)^{2m}(1+t)^{2r}.
\tag{2}
$$

The [paired-volume theorem](block-transfer.md#even-lefschetz-theorem) constructs an actual two-form

$$
\beta=\sum_{j,a}u_{ja}\wedge w_{ja}+\beta_S,
$$

where $\beta_S$ is symplectic on $S$, such that

$$
\beta^{N/2-p}:\mathcal M_{N,q}^{p}\xrightarrow{\sim}\mathcal M_{N,q}^{N-p}
\qquad(p\le N/2).
\tag{3}
$$

Indeed the pair theorem supplies an $\mathfrak{sl}_2$ action on every $M_{U_j}\otimes M_{W_j}$, and ordinary exterior Lefschetz supplies one on $\Lambda S$. Their tensor product has raising operator exactly $\beta\wedge$ and center exactly $N/2$. When $m=0$, (1) is merely the original exterior algebra with zero initial differential; this case is not claimed to simplify the problem.

## Actual first differential

For $D\in\Lambda^qV$, exterior multiplication induces the odd differential

$$
\delta_D=D\wedge:\mathcal M_{N,q}^{p}\longrightarrow\mathcal M_{N,q}^{p+q}.
\tag{4}
$$

It squares to zero and commutes with the actual even action in (3). Equation (4) uses the full exterior-module structure of (1): each block degree is constrained to $1,\ldots,q-1$, while the spectator degree is constrained only by $0,\ldots,2r$. In particular any coefficient component of $D$ having block degree at least $q-1$ on one $q$-block acts identically as zero. For cubic interaction, every surviving component therefore uses at most one variable from each $q$-block. The local nonzero maps are the actual alternating $3\times3$ spaces described in [the block transfer](block-transfer.md#exact-first-transfer).

No occurrence of one coefficient is replaced by an independently chosen matrix entry. The even Lefschetz property does not determine the rank of (4).

## A sufficient universal criterion

**Proposition.** Suppose that for every odd $q\ge3$ and every even $N\ge q+1$ there is a form $D\in\Lambda^qV$ such that

$$
H^p(\mathcal M_{N,q},\delta_D)=0
\qquad\text{whenever }|2p-N|>q.
\tag{5}
$$

Then the full all-$q$, all-$N$ RC proposition holds.

**Proof.** Consider the actual one-parameter coefficient $C(t)=C_0+tD$. Filter its complex over $\mathbb C[[t]]$ by powers of $t$. The first transferred differential on $H_{C_0}$ is exactly (4). Equivalently, any contraction of the finite-dimensional $C_0$ complex yields a formal transferred differential

$$
d_{\mathrm{eff}}(t)=t\delta_D+O(t^2),
$$

every coefficient of which has physical degree $q$. After dividing by the unit $t$ over $\mathbb C((t))$, (5) implies vanishing outside the stated physical window: the associated spectral sequence already has zero terms there on its page $H(\mathcal M_{N,q},\delta_D)$, so no later page creates a class there. This is a finite-dimensional formal deformation statement; incoming boundaries are part of the same complex throughout.

Hence the requisite rank sums for the actual matrices of $C_0+tD$ attain the exactness dimensions over $\mathbb C((t))$. Their nonzero minors are polynomials in $t$, so a nonempty Zariski-open set of complex values of $t$ gives an actual coefficient with the same outside-window vanishing. The corresponding rank conditions are nonempty open conditions in the full coefficient space $\Lambda^qV$. There are finitely many relevant degrees, so their intersection is again nonempty and open. Since $N$ is even, this gives precisely RC there by the Euler indices. Adjoining one spectator to each even witness gives the intervening odd-dimensional outside-window vanishing, and $N=q$ is immediate. The resulting full-coefficient opens establish the stated quantifiers. $\square$

Criterion (5) is sufficient, not necessary. A nonzero class on its first transferred page can be removed by a higher transferred differential. Thus failure of (5), even for every $D$ on this particular seed, would not refute RC.

## What is already excluded

The same [block transfer](block-transfer.md#one-extra-generator-does-not-turn-this-into-a-universal-witness) computes the tempting completion $C_0+e\beta^{(q-1)/2}$ exactly when $r=0$. It has at least $q^{2m}$ classes in degree $2m+1$, and nonzero classes also in the next degree. It violates the actual nonzero-index RC profile whenever

$$
m(q-2)>\frac{q+1}{2}.
$$

Consequently a single odd generator multiplying the known Lefschetz power does not supply a universal witness. The failure is a structured-family obstruction and does not apply to arbitrary $D$ in (4).

There is a separate exact limitation: for $m\ge1$, $C_0$ is primitive with respect to the ambient symplectic form $\beta$. Writing $M=N/2$, one has

$$
\beta^{M-q+1}C_0=0,\qquad\beta^{M-q+1}1\ne0.
$$

Any homogeneous contraction of the $C_0$ complex must send $C_0$ to $1$. It therefore cannot commute with $\beta$. The [compatible-contraction obstruction](block-transfer.md#the-lefschetz-action-does-not-admit-a-compatible-contraction) proves this directly; its argument also includes the spectator summand here. One cannot use (3) to omit the higher transfer terms or hold all transferred even actions fixed without further argument.

## Remaining target

The route has produced a genuine strong Lefschetz module in every even dimension, with a fully specified correlated odd differential and an exact transfer criterion. The unresolved step is (5), or a weaker all-order transfer statement that removes its surviving classes. A promising next calculation is theoretical decomposition of (4) under the paired Lefschetz structure, preserving the actual exterior coefficients. Replacing it by a generic abstract highest-weight map would change the problem. No finite $(q,N)$ calculation was performed, and the universal RC truth value remains undecided.

## Two cubic simplifications that fail

The cubic local alternating matrices suggest a simultaneous rotation symmetry and a scalar-direction recursion. Both have exact obstructions, so neither should be used as an implicit simplification of (4).

First let $V=\mathbb C^3\otimes K$, with $\dim K=n$, and let $\operatorname{SO}_3(\mathbb C)$ act diagonally on the first factor. In fact the following statement applies to every odd interaction degree $q$: if $C\in\Lambda^qV$ is invariant under this group, then

$$
\boxed{h_C^{n+k}\ge\binom nk\qquad(0\le k\le n).}
\tag{6}
$$

To prove it, choose a maximal torus, with weight decomposition $V=V_+\oplus V_0\oplus V_-$ of weights $1,0,-1$ and all three dimensions equal to $n$. The maximum weight in $\Lambda V$ is $n$, and its entire eigenspace is

$$
\Lambda^nV_+\wedge\Lambda^\bullet V_0.
$$

Since $C$ has torus weight zero, its differential preserves this eigenspace. A term of $C$ containing any $V_+$ factor vanishes on it; a weight-zero term containing a $V_-$ factor also contains a $V_+$ factor. Its only possible remaining action is therefore its restriction to $\Lambda^qV_0$. A Weyl representative acts by $-1$ on $V_0$, so invariance and odd $q$ force that restriction to be zero. The differential is zero on the whole maximum-weight eigenspace, and no boundary can enter from a different weight. This proves (6).

If $n>q$, its bottom degree is below the closed window. Either this degree has nonzero Euler index, or its next nonzero degree does: in the odd-dimensional zero-index case, the distance to the lower endpoint is a positive multiple of $q$. Hence every such invariant coefficient fails displayed RC. In particular, simultaneous rotationally invariant cubic coefficients on $n\ge4$ blocks fail even with all higher transfer terms retained. The failure concerns this invariant family, not arbitrary correlated local matrices.

Second, choose one direction in each cubic block and let $L$ be their span. An arbitrary cubic coefficient in $L\wedge\Lambda^2V$ includes much more than an arbitrary cubic on those chosen directions: it permits all remaining degrees and coefficients as long as each term meets $L$. The [linear-cover theorem](linear-cover-obstruction.md) proves that the resulting family has forbidden bottom cohomology for $n=2m\ge4$. Its optimized version also excludes every coefficient whose linear covering dimension is at most $q+1$ at the general first wall $N=3q+3$. This obstruction likewise includes all higher transfer terms.

These exclusions leave the actual unrestricted cubic first-transfer problem open. A useful next family must break the simultaneous rotation symmetry and leave the relevant linear-cover ideals, while retaining enough explicit structure to prove the actual matrix ranks.
