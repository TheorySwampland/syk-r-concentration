# Lower-kernel incidence and its conormal obstruction

Date: 2026-10-06. Author: Lacia (`kernel_incidence`). Scope: odd $q\ge5$, $\dim V=3q$. The unit entry and the regular-kernel and semistable-lower-kernel sources were read in full. No generic regular-kernel theorem or new RC range is proved here.

The augmented conormal calculation and its affine/projective incidence bookkeeping were independently checked by `wedge_bad_rank`; the review passes after making the cone stratification explicit.

## Proved restriction

Write $W=\Lambda^qV$, $A=\dim W$, and let $B$ have globally maximal middle multiplication rank and injective multiplication in degree $q-1$. Set $K=\operatorname{Ann}^q(B)$ and $k=\dim K$. If $0\ne\alpha\in K$ has $0\ne a\in\operatorname{Ann}^r(\alpha)$ for $1\le r<q$, then the independently checked [rank-drop calculation](lower-annihilator-rank-drop.md) proves
\[
\dim\operatorname{Ann}^q(\alpha)\ge
\max\left\{k+\binom{2q-r}{q-r},\binom{3q-r}{q-r}\right\}.
\]
The middle nullity has the parity of $A$. In particular a lower-bad form, using $r=q-1$, has nullity at least $2q+1$ and rank jump at least $q+1$. When $k=2$, parity strengthens these to nullity at least $2q+2$ and jump at least $2q$.

This does use reachability by the lower-regular $B$: the square-zero identity $K^2=0$ gives $K\subseteq\operatorname{Ann}^q(\alpha)$, while the nonzero product $Ba$ gives the relative rank bound. The second, unconditional nullity floor comes from $a\Lambda^{q-r}V\subseteq\operatorname{Ann}^q(\alpha)$.

The separate [global codimension cutoff](kernel-geometry-progress.md) gives the stronger generic numerical restriction $\dim\operatorname{Ann}^q(\alpha)>\tfrac12\binom{2q}{q}+1$. Thus the incidence question remaining after that cutoff concerns much larger jumps. The relative shadow retains structural information but does not improve that numerical cutoff at $r=q-1$.

## An augmented conormal test

There is a useful exact formulation which retains both rank conditions, rather than only the middle-rank degeneration.

For a fixed lower-bad $\alpha$, write
\[
L=\operatorname{Ann}^q(\alpha),\qquad
R=\operatorname{Ann}^{q-1}(\alpha),\qquad
T=\operatorname{Ann}^{q+1}(\alpha),
\]
and define the exterior-product subspace
\[
Q_\alpha=L L+R T\subseteq\Lambda^{2q}V.
\]
Here products of vector spaces denote their linear span. Suppose $S$ is a smooth locally closed stratum on which both middle nullity $s=\dim L$ and lower nullity $\dim R$ are constant. At every point of $S$,
\[
T_\alpha S\subseteq Q_\alpha^\perp\subseteq W,
\qquad
\operatorname{codim}_W S\ge\dim Q_\alpha.
\tag{1}
\]
The pairing is the perfect top-degree pairing between $W$ and $\Lambda^{2q}V$.

For the middle condition, the kernel-to-cokernel tangent block gives $\eta L L=0$ for every tangent vector $\eta$. For the lower multiplication map $\Lambda^{q-1}V\to\Lambda^{2q-1}V$, the kernel is $R$ and the dual cokernel identifies with $T$ under top pairing. Its tangent block therefore gives $\eta R T=0$. Intersecting the two necessary tangent conditions proves (1). Only the stratum is required to be smooth; the determinantal schemes need not be smooth or reduced.

Consequently the following pointwise exterior estimate would suffice for generic complete kernel regularity:
\[
\boxed{\dim\bigl(L L+R T\bigr)\ge\dim L
\quad\text{at a general point of every lower-bad reachable stratum}.}
\tag{2}
\]
To verify the dimension implication, stratify the projectivized reachable lower-bad locus into finitely many smooth locally closed strata with constant middle and lower ranks, and let $S$ be the nonzero affine cone over one such stratum. For every $\alpha\in S$, the incidence fiber of $B\alpha=0$ inside the maximal-rank/lower-regular open is an open subset of the $s$-dimensional space $L$. If (2) holds generically on $S$, (1) gives $\dim S+s\le A$. Removing the scalar dimension when using $[\alpha]$ gives incidence dimension at most $A-1$. Hence the bad incidence cannot dominate the $A$-dimensional $B$-space.

This is a sufficient criterion, not an equivalence: tangent equations can give a weaker codimension bound than the actual reduced locus.

## Exact remaining deficit

For any reachable point as above, multiplication by $B$ on $L$ has kernel exactly $K$, so
\[
B L\subseteq L L\subseteq Q_\alpha,
\qquad \dim(BL)=s-k.
\]
Thus (2) asks for at least $k$ independent product directions modulo $BL$:
\[
\dim\bigl(Q_\alpha/(BL)\bigr)\ge k.
\tag{3}
\]
The existing reachable-jump theorem instead bounds the codimension of the middle-rank stratum by only $s-k+1$. At general points of the full reachable discriminant image it even forces $\dim(LL)\le s-k+1$. Therefore a proof through (3) generally needs information from $RT$, or a separate argument showing that the lower-bad locus is a proper smaller locus inside those reachable components. The deep rank-drop bound alone leaves the same $k-1$ dimensional deficit.

No bound (2) or (3) is established uniformly in this note. The [semistable three-block family](../work/semistable-lower-kernel.md) is already excluded by its own orbit incidence count, and it cannot replace the missing estimate for all remaining strata. The new restriction narrows those strata substantially; it does not prove that their incidence is nondominant.
