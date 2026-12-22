# A coupled collision lift and the obstruction to a single chain

Date: 2026-10-28. Status: the recurrence, chain-extension dimension, and first-two-row obstruction below are proved by the displayed general argument and symbolic identities; independent review pending.

The projected absorption in [the bare third-normal calculation](bare-mixed-third.md) does not extend by simply choosing one common chain of D preimages and scalar coefficients. For every even $q\ge32$, the first two actual target rows already give an inconsistent eight-equation, seven-unknown system in this ansatz. This remains true when the needed D chain exists. Independently, a chain through the final possible source degree is unavailable for a positive-dimensional part of the bare kernel.

These are obstructions to the specified coupled-lift ansatz. They do not prove that the full bare third class is nonzero: independent preimage choices and field-valued source corrections outside one chain remain available. No new complete RC range or collision determinant theorem is claimed.

## Shared coefficient and chain

Use the actual mixed family and source corrections of [mixed collision](mixed-collision.md), [the two-copy second normal](highest-mixed-second.md), and [the bare third normal](bare-mixed-third.md). Put

$$
q=2s,\qquad |C|=2s,\qquad |D|=4s.
$$

Let v,w be one common pair of generic centered weight directions, and write $f_v,f_w$ for their weighted lowering operators on the respective Boolean blocks. Take

$$
\xi\in P_s(T_C),\qquad
\eta\in P_{s+1}(T_D),\qquad f_w^2\eta=0.
\tag{1}
$$

The last condition retains the actual second-normal kernel of the bare boundary source. Set

$$
\eta_{-1}=f_w\eta,\qquad \eta_0=\eta,
$$

and, when possible, choose a single chain

$$
\eta_k\in P_{s+1+k}(T_D),\qquad
f_w\eta_{k+1}=\eta_k.
\tag{2}
$$

All powers and preimages in (2) use the same actual w. For source index k define the separate primitive field

$$
z_k=f_v^k\xi\otimes\eta_{k-1}
\in P_{s-k}(T_C)\otimes P_{s+k}(T_D).
\tag{3}
$$

Its C/D capacities are $2k,q-2k$, and its total primitive index is q. For $1\le k\le s-1$ it has middle and one-step highest old-kernel copies. At $k=0$ only the middle copy exists, and at $k=s$ the highest copy is again absent because the D capacity is zero.

The middle source at k=0 satisfies the first-normal condition:

$$
f_w\eta_{-1}=f_w^2\eta=0.
$$

All other k in (3) are nonboundary old-kernel types and have zero first normal.

## Exact row recurrence

For $0\le l\le s-2$, define the target pair

$$
R_l=(s-l-2,s+l).
\tag{4}
$$

Its capacities are $2l+4,q-2l$, and the complete old cokernel has four string coordinates. The second normal of source (3) can reach $R_l$ by precisely three maximal-lowering channels:

$$
\begin{array}{c|c|c}
\text{Source index}&\text{Coefficient}&\text{Resulting field}\\ \hline
k=l&C^2&f_v^{l+2}\xi\otimes\eta_{l-1}\\
k=l+1&CD&f_v^{l+2}\xi\otimes f_w\eta_l\\
k=l+2&D^2&f_v^{l+2}\xi\otimes f_w^2\eta_{l+1}.
\end{array}
\tag{5}
$$

The chain equations make all three fields in (5) equal. Let $C_l,M_l,D_l$ denote the actual corrected C², CD, and D² scalar string matrices on source index l, after the complete old-image quotient. They have two columns, middle and highest, except at the two endpoints just described. Their source corrections and coefficient normalizations are those in the linked proofs; no block is chosen independently of the original H,G family.

If $c_k$ is the vector of scalar coefficients on the available source copies of $z_k$, cancellation of every target pair is therefore exactly the banded system

$$
\boxed{C_lc_l+M_{l+1}c_{l+1}+D_{l+2}c_{l+2}=b_l,
\qquad 0\le l\le s-2.}
\tag{6}
$$

The row is multiplied by its common field $f_v^{l+2}\xi\otimes\eta_{l-1}$. Equation (6) retains the collateral outputs that are lost by considering only the projection onto $R_0$.

This is a necessary system for a full lift in the scalar single-chain ansatz. It does not parameterize every possible field-valued correction. In particular, different source copies may admit independent choices in the kernels of the D lifting maps; those choices are excluded by (2)–(3).

## First two rows of the actual bare problem

Let $b_0$ be the old-quotient vector of the corrected bare $C^2D$ coefficient from [the previous calculation](bare-mixed-third.md). The actual pure-C³ identity supplies

$$
b_1=C_1r_q,
\qquad
r_q=\begin{pmatrix}
2/q^2\\[2pt]
-(11q+6)/(3q^2(2q+1))
\end{pmatrix}.
\tag{7}
$$

Here the field on $R_1$ is $f_v^3\xi\otimes\eta$. Higher D-count maximal third coefficients contain $f_w^2\eta$ or $f_w^3\eta$ and vanish under (1). Thus the first two coupled rows retain the original pure-C³ output together with the mixed output whose projected absorption was previously established.

The seven unknowns consist of one middle coefficient $c_0$ and the three middle/highest pairs $c_1,c_2,c_3$. The first two equations are

$$
\boxed{
\mathcal M_q
\begin{pmatrix}c_0\\c_1\\c_2\\c_3\end{pmatrix}
=\begin{pmatrix}b_0\\C_1r_q\end{pmatrix},
\qquad
\mathcal M_q=
\begin{pmatrix}
C_0&M_1&D_2&0\\
0&C_1&M_2&D_3
\end{pmatrix}.}
\tag{8}
$$

Equivalently, shift $c_1$ by $r_q$. Then the right side becomes $(b_0-M_1r_q,0)$. This shift cancels the pure-C³ row while retaining the change it induces in the C²D row. Treating the two CD coefficients as freely adjustable after that cancellation would omit precisely this coupling.

Sources with $k\ge4$ cannot change either row in (8): their lowest possible target is $R_{k-2}$ by (5). Therefore an inconsistency in (8) obstructs the whole recurrence, regardless of the length of the remaining chain.

## Uniform obstruction in the scalar system

**Theorem.** For every real $q\ge32$, the matrix in (8) has rank seven and its augmentation by the indicated right side has rank eight. Consequently, for every even $q\ge32$, no scalar coefficients on one common chain (2) cancel both rows, whenever their field factors are nonzero.

The exact matrices and right side are recorded in [the symbolic record](collision-coupled-lift-symbol.json), generated by [the general symbolic calculation](collision-coupled-lift-symbol.py). The calculation keeps q indeterminate and constructs the actual derivative coefficients, first source lifts, and old-image quotients. It does not assemble or test a physical exterior matrix at any finite parameter value.

For clarity, the old quotient used in this calculation is fixed explicitly. For each target pair of C capacity $a=2l+4$, order its eight rows as

$$
a_0:[a],\qquad a_1:[a-1,a],\qquad b:[a-2,a-1,a],
\qquad a_-:[a-1,a].
$$

The four old source columns are $K_3,LK_2,L^2K_1,K_2$, with the final column odd. Eliminate row indices $(1,3,4,6)$ in zero-based indexing, leaving indices $(0,2,5,7)$. The old pivot is invertible throughout the stated range. All entries are divided by the same nonzero actual coefficient $g_0$ before this quotient.

The augmented determinant is exactly

$$
\boxed{
\det[\mathcal M_q\mid b]
=\frac{q^8(q-6)(q+1)^5(q+2)^6(q+3)^3(q+4)(2q+1)^2P_{29}(q)}
{\mathcal D(q)},}
\tag{9}
$$

where

$$
\begin{aligned}
\mathcal D(q)={}&45437155466044149596160000\,
(q-5)^2(q-4)^2(q-3)^4(q-2)^4(q-1)\\
&\times(3q+1)(3q+2)(5q+2)(5q+3)\\
&\times(17q^2+31q+12)(49q^2+103q+48).
\end{aligned}
$$

The degree-29 polynomial and all its shifted coefficients are included in the exact record. Its leading coefficient is $17414896896$, and **all thirty coefficients of $P_{29}(32+h)$ are strictly positive**. The symbolic script verifies both the determinant identity and that finite positivity certificate. Every other factor in (9) is positive for $q\ge32$. Hence the augmented determinant is nonzero. Since the unaugmented matrix has seven columns, this proves both ranks and the inconsistency.

The theorem is not a nonvanishing theorem for the full third cohomology class. It excludes a concrete source ansatz. In particular, adding independent D-kernel terms to different copies of $\eta_1$ or $\eta_2$ can break the common-field factorization (5), and such corrections have not been excluded.

## Existence and limit of a common chain

The chain itself has an exact separate criterion. Write $\mu_N(r)=\binom Nr-\binom N{r-1}$ in the primitive range. For $0\le K\le s-1$, a vector satisfying (1) extends through K upward steps if and only if

$$
\eta\in\operatorname{im}\left(f_w^K:P_{s+1+K}(T_{4s})\to P_{s+1}(T_{4s})\right).
\tag{10}
$$

A single preimage in (10) supplies all intermediate vectors by taking powers of the same lowering operator. The dimension of the extendable part of the kernel in (1) is exactly

$$
\boxed{
\operatorname{rank}\left(f_w^K|_{P_{s+1+K}}\right)
-\operatorname{rank}\left(f_w^{K+2}|_{P_{s+1+K}}\right).}
\tag{11}
$$

Indeed the second term is the rank of $f_w^2$ restricted to the image of the first map. This is an identity for one actual w, without an independence assumption between different powers.

The inherited [generic weighted-lowering theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/weighted-lowering-generic.md) makes the map in (10) onto whenever

$$
4s\ge3(s+1+K)-K,
\quad\text{equivalently}\quad s\ge2K+3.
\tag{12}
$$

This improves a sequence of separate one-step surjectivity bounds. In particular the chain needed for (8), through $\eta_2$, is available for every vector in (1) when $s\ge7$. Thus the obstruction at $q\ge32$ is not caused by failure to choose the first two D preimages.

At the final possible source degree $2s$, take $K=s-1$. The same exact rank formula gives

$$
\operatorname{rank}\left(f_w^{s-1}:P_{2s}\to P_{s+1}\right)
=\mu_{4s}(s+1)-\mu_{4s}(s)+4s-2,
$$

$$
\operatorname{rank}\left(f_w^{s+1}:P_{2s}\to P_{s-1}\right)
=\mu_{4s}(s-1)-\mu_{4s}(s-2).
\tag{13}
$$

For completeness, in the inherited reflection sum the first map has period s, so its cokernel is $\mu_{4s}(s)-\mu_{4s}(1)+\mu_{4s}(0)$. The second has period $s+2$, leaving the single cokernel term $\mu_{4s}(s-2)$. This proves (13) directly from that stated formula.

The bare D-kernel has dimension $\mu_{4s}(s+1)-\mu_{4s}(s-1)$, because $f_w^2:P_{s+1}\to P_{s-1}$ is generically onto. Subtracting the extendable dimension (11) yields the exact terminal-chain defect

$$
\boxed{
\dim\frac{\ker(f_w^2|_{P_{s+1}})}
{\ker f_w^2\cap\operatorname{im}(f_w^{s-1}|_{P_{2s}})}
=\mu_{4s}(s)-\mu_{4s}(s-2)-4s+2>0
\quad(s\ge2).}
\tag{14}
$$

To check positivity uniformly,

$$
\frac{\mu_{4s}(s)-\mu_{4s}(s-2)}{\binom{4s}{s}}
=\frac{2(4s+1)(2s^2+4s+3)}{3(s+1)(3s+1)(3s+2)}>\frac12.
$$

For $s\ge2$, $\binom{4s}{s}\ge\binom{4s}{2}$, so (14) is larger than $4s^2-5s+2>0$. Its asymptotic fraction of the bare D-kernel is $1/3$, by the elementary fixed-shift binomial ratios. Thus a terminal-chain construction omits a substantial source space even before checking the scalar recurrence.

## Remaining mechanism

The common-chain reduction exposes two distinct requirements. Its fields must exist, as controlled by (10)–(14), and its scalar coefficients must satisfy all coupled rows, as in (6). The latter already fails in the range of (9), even when the former is available through those rows.

A continuation must therefore retain additional field freedom. One concrete option is to choose different preimages for the middle and highest D² columns and track their differences in $\ker f_w$ or $\ker f_w^2$ through the collateral C² and CD outputs. Another is to use a source organization that does not factor every row through a single chain. Neither option is ruled out by the present obstruction, and neither has yet supplied a complete lower-normal preimage.
