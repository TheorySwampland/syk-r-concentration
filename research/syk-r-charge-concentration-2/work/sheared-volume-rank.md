# Sheared volume rank

Date: 2026-10-20. Author: Lacia research team.

Status: complete direct calculation, not independently reviewed. The unit's `ENTRY.md` was read in full. This note excludes an apparently rich replacement family without computing a large matrix. It does not establish a new RC parameter.

## Two-volume formula

Let \(V\) have dimension \(n\), and let \(u,v\in\Lambda^qV\) be nonzero decomposable forms with supporting \(q\)-planes \(U,W\). Suppose

\[
\dim(U\cap W)=q-r,\qquad r>0.
\]

For nonzero scalars \(a,b\), put \(C=au+bv\). The source-graded multiplication rank polynomial is

\[
\boxed{
\sum_{d\ge0}\operatorname{rank}
  \bigl(C:\Lambda^dV\longrightarrow\Lambda^{d+q}V\bigr)z^d
=(1+z)^{n-q-r}\bigl(2(1+z)^r-1-z^r\bigr).
}
\tag{1}
\]

This holds for both parities of \(q\) and \(r\).

To prove it, choose a direct-sum decomposition

\[
V=K\oplus X\oplus Y\oplus Z,\qquad
\dim K=q-r,\quad \dim X=\dim Y=r,\quad
\dim Z=n-q-r,
\]

with \(U=K\oplus X\), \(W=K\oplus Y\). Rescaling the two volume forms reduces \(C\) to

\[
C=\operatorname{vol}_K
  \bigl(\operatorname{vol}_X+\operatorname{vol}_Y\bigr).
\]

Every source with positive \(K\)-degree is annihilated. On \(\Lambda(X\oplus Y)\), use the decomposition of each exterior algebra into its empty state, its top state, and its intermediate-degree subspace. A source having intermediate degree in both factors is annihilated. An intermediate-degree source in one factor and the empty state in the other maps injectively to that intermediate-degree source times the other factor's top state. These two sectors contribute

\[
2\sum_{j=1}^{r-1}\binom rjz^j.
\]

The remaining four-dimensional corner is spanned by \(1,\operatorname{vol}_X,\operatorname{vol}_Y,\operatorname{vol}_{X\oplus Y}\). Multiplication has rank one from source degree zero and rank one from source degree \(r\), with any exterior sign in the latter map affecting neither rank. Its contribution is \(1+z^r\). The resulting polynomial is \(2(1+z)^r-1-z^r\). Finally, the spectator factor \(\Lambda Z\) contributes \((1+z)^{n-q-r}\), proving (1).

At the wall \(n=2p+q\), taking the degree-\(p\) coefficient gives

\[
\boxed{
\operatorname{rank}
  \bigl(C:\Lambda^pV\longrightarrow\Lambda^{p+q}V\bigr)
=2\binom{2p}{p}-2\binom{2p-r}{p}.
}
\tag{2}
\]

The equality uses
\(\binom{2p-r}{p-r}=\binom{2p-r}{p}\), with the usual zero convention. If \(U=W\), the nonzero sum is decomposable and has rank \(\binom{n-q}{d}\) in source degree \(d\); a cancelling sum is zero.

## Parity projection of a shear

Write \(V=A\oplus B\), with \(\dim A=q\), choose a basis \(a_1,\ldots,a_q\), and let \(b_i\in B\). Define

\[
P(t)=\bigwedge_{i=1}^q(a_i+t b_i),\qquad
C_{\mathrm{even}}=\frac{P(1)+P(-1)}2,\qquad
C_{\mathrm{odd}}=\frac{P(1)-P(-1)}2.
\tag{3}
\]

Let \(r=\dim\operatorname{span}\{b_i\}\). The graph planes of the maps \(a_i\mapsto b_i\) and \(a_i\mapsto-b_i\) intersect in the kernel of that map, so their intersection dimension is \(q-r\). Thus for every \(r>0\), both parity projections have the exact rank polynomial (1), and both have the wall rank (2).

For \(r=0\), \(C_{\mathrm{even}}=\operatorname{vol}_A\) and \(C_{\mathrm{odd}}=0\). For \(r>0\), the many higher replacement coefficients in (3) do not increase the wall rank beyond that of the [one-replacement family](second-order-colored-matching.md), whose formula is exactly (2).

In particular, at full shear rank \(r=q\), the two current wall targets give:

| \(q\) | \(n\) | Source dimension | Exact rank | Raw kernel dimension |
| ---: | ---: | ---: | ---: | ---: |
| 9 | 31 | 84672315 | 1410708 | 83261607 |
| 11 | 35 | 834451800 | 5408286 | 829043514 |

These raw kernels are far above the current targets \(919\) and \(595\), respectively. Smaller shear rank only reduces the rank in (2).

This obstruction concerns the complete even or odd projection. A truncated expansion such as the zeroth and second replacement terms is not covered when \(r\ge4\), because the complete even projection then also contains higher replacement terms. Likewise, a family with arbitrary two-form replacement coefficients is not identified with (3).

## Bounded decomposable sum

For any expression \(C=\sum_{i=1}^t c_i\) with each \(c_i\) a decomposable \(q\)-form, rank subadditivity gives

\[
\operatorname{rank}
  \bigl(C:\Lambda^dV\longrightarrow\Lambda^{d+q}V\bigr)
\le t\binom{n-q}{d}.
\tag{4}
\]

Consequently a wall raw-kernel target \(T\) requires

\[
t\ge
\left\lceil
\frac{\binom{2p+q}{p}-T}{\binom{2p}{p}}
\right\rceil.
\tag{5}
\]

At \((q,p,T)=(9,11,919)\), this requires at least \(121\) decomposable summands. At \((11,12,595)\), it requires at least \(309\). These are necessary conditions only.

For example, a root-of-unity filter selecting one residue class of replacement orders has an expression

\[
\frac1m\sum_{j=0}^{m-1}\zeta^{-aj}P(\zeta^j),
\qquad \zeta^m=1,
\]

with at most \(m\) decomposable summands, so it is subject to (4). The conclusion also applies to limits of such sums: every larger minor vanishes on all sums satisfying (4), and hence vanishes on their algebraic closure.

Thus a small sum of sheared volumes, including its degenerations, cannot reach the present wall targets. Arbitrary two-form replacement coefficients and genuinely truncated replacement families remain outside this obstruction.
