# The exact locality threshold for monomial harmonic obstruction

Date: 2026-10-07. Author: Lacia, research lead. Status: complete elementary derivation, awaiting independent whole-source review together with the [endpoint transfer calculation](local-band-construction.md). The Markdown style skill is applied. No rank computation, finite parameter enumeration, or accepted-certificate replay is used.

This result screens a possible construction with unbounded dimension. Every fixed interval range below $2q-2$ fails concentration on an explicit unbounded sequence of even dimensions. At range $2q-2$, the same obstruction disappears exactly, while the actual transfer problem remains open. Neither statement is a counterexample to full-space generic RC or evidence that the threshold family succeeds.

## Harmonic support criterion

Fix the standard orthonormal exterior basis of $E_N=\Lambda\mathbb C^N$. Let $q\ge3$ be odd and let

$$
C=\sum_{I\in\mathcal F}c_Ie_I,\qquad c_I\ne0,
$$

where $\mathcal F$ is its actual set of $q$-element supports. A basis vector $e_S$ represents a nonzero harmonic cohomology class if and only if

$$
I\cap S\ne\varnothing
\quad\text{and}\quad
I\cap S^c\ne\varnothing
\qquad\text{for every }I\in\mathcal F.
\tag{1}
$$

Indeed, in $d_Ce_S$ the nonzero terms are indexed by supports disjoint from $S$. Distinct such supports produce distinct output sets $I\cup S$, so no coefficient cancellation is possible. In $d_C^*e_S$ the nonzero terms are indexed by supports contained in $S$. Their output sets $S\setminus I$ are likewise distinct. Thus (1) is exactly $d_Ce_S=d_C^*e_S=0$.

The actual incoming image is accounted for: a nonzero vector in $\ker d_C^*$ cannot be a $d_C$-boundary if it is harmonic, since for $e_S=d_Cu$ one would have

$$
\|e_S\|^2=\langle d_Cu,e_S\rangle
=\langle u,d_C^*e_S\rangle=0.
$$

Different harmonic basis vectors give linearly independent classes by the same orthogonality argument. More generally, if (1) holds for a permitted support family, those vectors are harmonic for every coefficient choice in that family, including choices with some zero coefficients.

## Complete interval family

For $q\le R\le N$, let

$$
\mathcal F_{N,q,R}
=\{I\subset[N]: |I|=q,\ \max I-\min I\le R-1\}.
$$

These are all the $q$-subsets contained in some consecutive interval of length $R$. Every permitted set extends to such an interval inside $[N]$, including sets near either boundary. Consider the full linear coefficient space supported on $\mathcal F_{N,q,R}$; its open full-support locus has every permitted coefficient nonzero.

On that locus, (1) is equivalent to the following condition on every consecutive $R$-site window $W$:

$$
R-q+1\le |S\cap W|\le q-1.
\tag{2}
$$

The upper inequality says that no $q$-subset of $W$ lies inside $S$, and the lower inequality says that no $q$-subset lies inside $S^c$. Conversely, these two inequalities cover every permitted edge. A set satisfying (2) remains harmonic for arbitrary coefficients in the same family.

## Obstruction below the threshold

**Proposition.** Fix odd $q\ge3$ and a range $q\le R\le2q-3$. For every sufficiently large even integer $t$, every coefficient supported on $\mathcal F_{tR,q,R}$ fails the fixed RC statement in dimension $N=tR$.

Put $s=R-q+1$. Choose any binary word of period $R$ containing exactly $s$ occupied sites, and repeat it $t$ times to define $S\subset[tR]$. Every consecutive $R$-window contains exactly $s$ occupied sites. Since

$$
1\le s\le q-2<q-1,
$$

condition (2) holds. Therefore $e_S$ is a nonzero class in degree $p=ts$ for every allowed coefficient. Its deviation is

$$
N-2p=t(2q-2-R).
\tag{3}
$$

The factor on the right is positive. Taking any even $t$ with

$$
t(2q-2-R)>q
\tag{4}
$$

places this class strictly below the closed central window. Dimension $N=tR$ is even, so every residue has nonzero Euler index under the fixed baseline. This is a failure of the exact fixed RC quantifier within this entire structured coefficient family, not merely a zero-index endpoint defect.

For each such $N$, varying the $s$ occupied sites of the period gives at least $\binom Rs$ independent classes in degree $ts$. Missing coefficients can only preserve these particular harmonic vectors. The case $R<q$ has no permitted monomial and is trivially unusable in large dimension.

Consequently a construction with interval range bounded by $2q-3$ cannot provide RC witnesses in every sufficiently large dimension at fixed $q$. This does not exclude other infinite successful subsequences. The explicit failure sequence prevents an all-dimensional proof using only this fixed-range family.

## Exact behavior at the threshold

Set $R=2q-2$. On the full-support locus, equation (2) becomes

$$
|S\cap\{i,\ldots,i+R-1\}|=q-1
\qquad(1\le i\le N-R+1).
\tag{5}
$$

Subtracting two consecutive equations gives

$$
\mathbf1_S(i+R)=\mathbf1_S(i)
\qquad(1\le i\le N-R).
\tag{6}
$$

Thus every monomial harmonic vector is exactly the initial segment of an $R$-periodic binary sequence with $q-1$ occupied sites per period. Conversely every such sequence satisfies (5), so this is a complete characterization of the monomial harmonic vectors for full support.

Write $N=aR+r$, where $a\ge1$ and $0\le r<R$. If the initial $r$ sites of a period contain $k$ occupied sites, the harmonic degree is

$$
p=a(q-1)+k,
\qquad
\max(0,r-q+1)\le k\le\min(r,q-1).
\tag{7}
$$

For each allowed $k$, the exact number of monomial harmonic vectors in that degree is

$$
\binom rk\binom{R-r}{q-1-k}.
\tag{8}
$$

The first factor chooses the occupied sites in the partial period and the second chooses the remainder of the full period. Together they determine a unique set $S\subset[N]$. This count is a coefficient-independent lower bound on actual cohomology for every coefficient in the band family, and the exact count of harmonic basis vectors when all permitted coefficients are nonzero.

The support estimate is

$$
|2p-N|=|2k-r|
\le\min(r,R-r)\le q-1<q.
\tag{9}
$$

Hence all these forced monomial classes lie strictly inside the closed window. In odd dimension the integer deviation is odd, so the bound improves automatically to $q-2$ and does not force either zero-index endpoint. No conclusion about nonmonomial harmonic vectors follows. In particular, (8) is not a formula for the complete cohomology, whose Euler indices can be much larger.

For $R\ge2q-1$, the two sides of (2) are incompatible already in one full window, so full support admits no harmonic exterior basis vector at all. This absence likewise supplies no exactness theorem.

## Consequence for the proposed construction

Range $2q-2$ is the smallest complete interval range that avoids this uniform low-degree monomial obstruction. This justifies testing it before larger local families. The [companion transfer source](local-band-construction.md) gives the actual cone sequence and a nonzero quadratic homological-perturbation term for every odd $q$. Thus passing the monomial test is only a preliminary filter: a proof still needs a compatible boundary model controlling those matrix-valued operations as $N$ grows.

The result neither supplies a generic coefficient with the desired ranks nor rules out the full threshold family. The remaining question is its actual cohomology beyond the explicitly characterized basis vectors. Existing finite seed certificates are not inputs to this argument.
