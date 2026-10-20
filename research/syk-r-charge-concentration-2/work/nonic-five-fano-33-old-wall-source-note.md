# Source description for the common-288 old character

Date: 2026-10-20. Status: source-only algebraic reduction, exact small-polynomial arithmetic, and a future basis-construction specification. No basis list, coefficient sample, matrix, rank, graph, or numerical job was generated. The companion [old-wall plan](nonic-five-fano-33-old-wall-plan.md) records the proposed execution route.

Select the old quotient character

\[
\chi=(1,1,2,2,1)\pmod{H_2},
\qquad H_2=\langle(1,1,1,1,0),(0,0,0,0,3)\rangle.
\]

The accepted [character census](nonic-five-fano-33-h2-kernel-census.json), row key \((0,2,2,1)\), gives wall dimension \(37748\), incoming dimension zero, and common-kernel dimension \(288\). Its four old-character common dimensions are \(0,144,0,144\). This note specializes the sources to that row; it does not recompute the census.

## Exact factor

Write \(F\) for the first twenty-eight coordinates, \(z\) for partial label \(3\), and \(P\) for partial labels \(4,5,6,7\). The zero-based coordinate of \(z\) is \(28\); those of \(P\) are \(29,30,31,32\). Keep the original coordinate order.

Modulo the partial relation \(\langle3\rangle\), the allowed source character is the deleted-label class \(\{1,2\}\). A source in this class has exactly one coordinate from \(\{4,7\}\), exactly one from \(\{5,6\}\), and may independently contain \(z\). Consequently its partial degree-two factor is

\[
\mathcal R
=\operatorname{span}\{e_{45},e_{46},e_{57},e_{67}\}.
\]

Let

\[
c_0=(1,1,2,2),\qquad c_1=(0,0,3,3)=c_0+(1,1,1,1).
\]

For a degree \(k\), put

\[
E_k=(\Lambda^kF)_{c_0}\oplus(\Lambda^kF)_{c_1}.
\]

Then the complete degree-twelve source is

\[
W_\chi=(zE_9\oplus E_{10})\otimes\mathcal R.
\tag{1}
\]

Every nonzero wall pairing uses complementary members of \(\mathcal R\), exhausting all four coordinates in \(P\). Thus every coefficient term containing any coordinate of \(P\) vanishes on this wall. Only

\[
C_{\mathrm{rel}}=C_9+zC_8
\]

contributes, where \(C_9,C_8\) are forms on \(F\), each with old full character either \(0\) or \((1,1,1,1)\).

Let \(Q_{29}\) be the actual degree-ten symmetric wall pairing for \(C_{\mathrm{rel}}\) on \(F\oplus\langle z\rangle\), restricted to \(zE_9\oplus E_{10}\). Using the ordered basis above for \(\mathcal R\),

\[
J_{\mathcal R}=
\begin{pmatrix}
0&0&0&1\\
0&0&-1&0\\
0&-1&0&0\\
1&0&0&0
\end{pmatrix},
\qquad J_{\mathcal R}^2=I.
\]

The exact tensor identity is

\[
\boxed{Q_{33,\chi}=Q_{29}\otimes J_{\mathcal R}.}
\tag{2}
\]

There is no additional tensor sign: the partial factors have even degree two. Choose canonical ascending masks on the first twenty-nine coordinates and append the partial pair; this is the original thirty-three-coordinate ordering. In particular,

\[
\operatorname{rank}Q_{33,\chi}=4\operatorname{rank}Q_{29},
\qquad
\ker Q_{33,\chi}=(\ker Q_{29})\otimes\mathcal R.
\tag{3}
\]

For the coordinate star at \(z\), canonical source masks use \(e_I\wedge z\) for \(|I|=9\). With \(\operatorname{vol}_{29}=\operatorname{vol}_F\wedge z\), the star-to-nonstar entry is

\[
Q_{29}(e_Iz,e_J)
=-\operatorname{top}_F(e_I C_9 e_J),
\]

while the nonstar entry is

\[
Q_{29}(e_I,e_J)
=\operatorname{top}_F(e_I C_8 e_J),
\qquad |I|=|J|=10.
\]

The physical constructor must retain these literal exterior signs. No coefficient is independently reassigned between repeated occurrences or tensor copies.

## Dimension arithmetic

The local Fano polynomials for zero and nonzero old character are

\[
Z(t)=1+7t^3+7t^4+t^7,
\qquad
R(t)=t+3t^2+4t^3+4t^4+3t^5+t^6.
\]

The full-source polynomial is

\[
F(t)=R(t)^4+Z(t)^2R(t)^2,
\]

with

\[
\begin{array}{c|rr|r}
&c_0&c_1&\text{total}\\ \hline
\text{degree }9&1744&1518&3262\\
\text{degree }10&3304&2871&6175
\end{array}
\tag{4}
\]

The partial source polynomial is \(4t^2(1+t)\), so the full thirty-three-variable star has dimensions

\[
m=4(3262)=13048,\qquad n=4(6175)=24700,
\qquad m+n=37748.
\]

All \(288\) common vectors contain \(z\); removal therefore gives \(m'=12760,n'=24700\). For any of the other four partial coordinates, exactly half the source vectors and half the common vectors contain that coordinate. Its corresponding reduced split is instead

\[
18874-144=18730,\qquad 18874-144=18730.
\]

The \(z\)-split is preferred because it exposes (2), rather than because the unreduced thirty-three-variable cross array is small.

For coefficients on \(F\), direct coefficient extraction gives

\[
\begin{array}{c|rr|r}
&\text{old character }0&\text{old character }(1,1,1,1)&\text{total}\\ \hline
\text{degree }9&1372&1744&3116\\
\text{degree }8&294&765&1059
\end{array}
\tag{5}
\]

Thus exactly \(4175\) of the \(6664\) old coefficient positions can affect this character wall. The future construction should freeze one coefficient on all \(6664\) positions and project it to these \(4175\), preserving consistency with other character blocks. It must not resample a separate coefficient for this reduced wall.

## Common 72-space

The common kernel in the twenty-nine-variable source is \(zA_F\), where \(A_F\subset E_9\) has dimension \(72\). Every element in its monomial basis has full old character \(c_1=(0,0,3,3)\).

An explicit support description is available. Choose one of the last two full blocks, and put five source coordinates there, leaving complement

\[
\{4,7\}\quad\text{or}\quad\{5,6\}.
\]

There are two choices of block and two choices of complement. Complete the source by either:

* A Fano line in one of the first two full blocks, together with singleton \(\{3\}\) in the other last block. There are \(2\cdot7=14\) choices.
* A degree-four support of character \(3\) in the other last block, leaving both first blocks empty. There are four choices.

The resulting count is

\[
2\cdot2\cdot(14+4)=72.
\tag{6}
\]

These sources annihilate every permitted degree-nine coefficient on \(F\). A character-zero coefficient has degree pattern \((3,3,3,0)\), up to permutation. Each displayed source disables complementary Fano lines in at least two blocks, so no such coefficient can be disjoint from it. A character-all-one coefficient must use local character \(1\) in every block. Neither pair \(\{4,7\}\) nor \(\{5,6\}\) contains a subset of character \(1\), so that branch is also impossible.

This constructs \(72\) distinct common rows. The previously recorded exact total \(288\), together with the four identical partial factors in (2), proves that these are the complete common rows in the reduced twenty-nine-variable source. No new support enumeration is required for this identification.

After removing them, the star row halves have dimensions \(1744\) and \(1518-72=1446\). Hence

\[
Q_{29}=0_{72}\oplus Q_{\mathrm{red}},
\qquad
\dim Q_{\mathrm{red}}=3190+6175=9365,
\]

and

\[
\boxed{\dim\ker Q_{33,\chi}=288+4\dim\ker Q_{\mathrm{red}}.}
\tag{7}
\]

The selected character has no incoming degree-three space, so no incoming quotient is hidden in this reconstruction.

## Completed coarse profile

Only six source degree cells lose rows:

| Cell pattern, respecting the first-two/last-two block types | Number of cells | Original weight per cell | Remaining weight per cell |
| --- | ---: | ---: | ---: |
| \((3,0,5,1)\) | \(4\) | \(21\) | \(7\) |
| \((0,0,5,4)\) | \(2\) | \(12\) | \(4\) |

For the remaining rows in these cells, the degree-five support is the complement of \(\{1,2\}\). In a disjoint all-one coefficient entry, the coefficient must use singleton \(\{1\}\) in that block, so the column support there is forced to be singleton \(\{2\}\). A future cell adjacency test must retain this restriction.

The source degree patterns with no old-character-zero coefficient entry are

\[
(3,3,1,2),\quad(3,0,4,2),\quad(3,0,5,1),\quad(0,0,5,4),
\]

with permutations preserving the two block types. Their total weights are respectively \(294,336,84,24\) before common-row removal, and \(294,336,28,8\) afterward. The remaining \(666\) rows must use the \(3304\)-column \(c_0\) half through all-one coefficients. This total capacity does not obstruct row saturation.

These are completed local profile deductions. They do not prove a global Hall condition for the \(3190\times6175\) cross block, and no graph or flow was executed here. The separate bounded profile gate must retain actual local disjointness and the six corrected cell weights.

## Future source construction

After implementation authorization, build the selected basis by four-block degree/character dynamic programming:

* For each full block, retain its \(128\) local masks grouped by degree and literal character.
* For each prescribed old character \(c_0,c_1\), use suffix degree counts to enumerate only the degree-nine and degree-ten products that can complete the required total.
* The degree-nine lists have sizes \(1744,1518\). Remove exactly the \(72\) masks described in (6) from the second list, retaining them separately for kernel reconstruction.
* The degree-ten lists have sizes \(3304,2871\). Their union has size \(6175\).
* Append the \(z\) bit to the remaining \(3190\) row masks. Combine them with the \(6175\) nonstar masks to obtain the \(9365\)-element reduced physical source.
* Generate the full old \(6664\)-position coefficient support by the analogous five-block degree-nine recursion, freeze one literal coefficient tuple, and retain its \(4175\) positions avoiding \(P\) for this wall. Copy coefficient values and original signs without a new draw.

This specification constructs neither a global \(\Lambda^{12}\mathbb C^{33}\) basis nor a merged perturbation wall. The fixed zero rows are removed before any factorization and retained exactly in the reconstruction (7).

## Storage and rank scope

For one reduced twenty-nine-variable copy, the raw float32 storage is:

| Array | Shape | Bytes |
| --- | --- | ---: |
| Star cross block \(B\) | \(3190\times6175\) | \(78793000\) |
| Nonstar block \(D\) | \(6175\times6175\) | \(152522500\) |
| Full symmetric \(Q_{\mathrm{red}}\) | \(9365\times9365\) | \(350812900\) |
| Residual, conditional on full row rank of \(B\) | \(2985\times2985\) | \(35640900\) |

These byte counts omit factors, index arrays, workspace, and reconstruction storage. They are not runtime or total-memory guarantees.

No full-row-rank premise for \(B\) is supplied. If \(r=\operatorname{rank}B\), then

\[
\operatorname{rank}Q_{\mathrm{red}}
=2r+\operatorname{rank}\bigl(D|_{\ker B}\bigr).
\]

The residual has dimension \(6175-r\), and there are \(3190-r\) unavoidable star-kernel directions. Only when \(r=3190\) is the residual dimension \(2985\). Direct treatment of the \(9365\)-square symmetric matrix avoids assuming that premise.

The intended information gain is the actual dimension and structure of \(K/A\) for one frozen old coefficient, with the known common kernel reattached by (7). No actual old rank, inverse, perturbative coupling, or new RC parameter is established by this source-only note.
