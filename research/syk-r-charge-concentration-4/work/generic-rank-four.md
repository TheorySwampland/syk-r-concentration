# Generic coefficient rank four in one infinite interaction-order class

Date: 2026-11-01. Status: a complete integration of the cited uniform derivations, pending independent review. For every odd \(q\ge11\) with \(q\equiv3\pmod4\), and also for \(q=9\), every nonzero generic raw second-compound source has coefficient rank at least four. In the other interaction-order class, every remaining rank-three source is confined to one explicit complete body isotypic channel. Neither statement proves second-compound injectivity, the first wall, or RC.

The unit [entry](../ENTRY.md) was reread in full. This integration retains the actual-net parameter space, all physical body blocks, and all multiplicity projections. No finite physical-parameter enumeration or numerical rank certificate is used. The subsequent [actual deformation closure](rank-three-deformation-closure.md) removes the final resonant channel and extends the rank-four floor to every odd $q\ge9$; the present note preserves its nonresonant and single-channel reduction.

## Full source and coefficient rank

Fix \(q=2h+1\ge9\), put \(r=h+1\), \(Z=E_{2r}\otimes H_2\), and let \(\dim U=q\). The parameter space of three actual alternating matrices on \(U\) is irreducible. For one such net \(\Omega\), retain

\[
K_\Omega=\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow
\Lambda^2U^*\otimes\Lambda^{q+3}Z.
\]

For a full source tensor \(a\), its coefficient rank \(t(a)\) is the dimension of its body coefficient span. The generic [rank-two theorem](positive-label-rank-two.md) has already excluded \(t\le2\). The [scalar rank-three theorem](scalar-three-chain.md) excludes the full scalar projection for \(t\le3\), and the [complete higher-label theorem](spin-top-body.md), equation (21), excludes every label at least four for \(t\le3\), with no shadow bound.

It remains to retain the exact positive-depth second-label-two analysis rather than replace it with a generic shadow assertion at an unrelated witness.

## Fixed-witness exclusion in every nonresonant positive depth

Use the irreducible actual spin net

\[
\Omega_*=xF-yH-zE,
\qquad U=\operatorname{Sym}^{2h}\mathbb C^2.
\]

Consider one complete block \(M_{s,2}\), \(s\ge1\), in its critical degree \(s\). The following statements all apply to this same fixed witness.

* The [positive-label rank-two theorem](positive-label-rank-two.md) excludes every raw tensor of coefficient rank at most two.
* The [raising-type theorem](spin-raising-type.md), together with the [label-two hook calculation](label-two-hook-obstruction.md), excludes the highest types with trivial raising action or one chain and one line.
* The [label-two small-shadow theorem](label-two-small-shadow-closure.md) excludes rank-at-most-three raw sources with quadratic shadow at most seven at every positive depth. Thus any remaining highest rank-three source at this fixed witness has \(\sigma\ge8\).
* The exact inclusion of actual response images gives \(c(K)+\sigma\le18\), so such a source has \(c(K)\le10\). The [complete auxiliary-chain calculation](spin-chain-response.md) then excludes every interior auxiliary index.
* The [adjoint-body theorem](spin-adjoint-body.md) excludes the entire bottom auxiliary endpoint on the full physical critical exterior body.
* At the remaining top endpoint, the [triangle theorem](label-two-triangle.md) excludes its triangle parameter. The [nontriangle classification](spin-top-label-two-resonance.md), equations (14)–(17), shows that a highest raw tensor exists only if

    \[
    2h=4s+8,
    \quad\text{equivalently}\quad s=\frac{h-4}{2}.
    \tag{1}
    \]

These alternatives exhaust the highest tensors in the closed projective rank-at-most-three raw-kernel locus. Therefore

\[
\boxed{
s\ge1,\quad 2h\ne4s+8
\quad\Longrightarrow\quad
\Omega_*\text{ has no nonzero rank-at-most-three raw source in }M_{s,2}.}
\tag{2}
\]

Equation (2) is an absence theorem for the entire rank-at-most-three locus, not merely for a selected list of highest representatives: a nonempty closed Borel-stable locus would contain a highest point, already excluded by the exhaustive alternatives.

For each nonresonant physical depth, proper projection of the closed incidence of actual nets and projective sources gives a nonempty actual-net open with the same absence. The same fixed witness works simultaneously for all nonresonant depths, of which there are finitely many for a fixed \(q\).

The depth-zero block \(M_{0,2}\) uses its separately accepted complete generic injection, retained in the [full second-label-two source](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-three-space/work/all-depth-five-shadow.md), Section 7. That generic open is not asserted to contain the fixed spin witness; its known fixed-witness resonance is respected.

## One common generic open and full projection

Intersect the finite family of nonresonant positive-depth opens from (2) with the depth-zero injection open, the scalar rank-three open, and the complete higher-label open. Their parameter space is irreducible, so the intersection is nonempty.

For a full raw source with \(t(a)\le3\), projection to any physical body block and application of any functional on its full symplectic multiplicity factor preserve the actual raw equation and cannot increase coefficient rank. On the common open, every projection covered by the preceding paragraph is zero. All multiplicity functionals together separate the entire block. Thus the only possible nonzero body projection is the depth in (1), if it is a positive integer.

If \(h\) is odd, (1) is not integral. If \(h=4\), it is zero and the separate depth-zero generic injection removes it. Hence:

**Theorem.** For every odd interaction order

\[
q\ge11,\qquad q\equiv3\pmod4,
\]

and separately for \(q=9\), a nonempty Zariski-open set of actual ternary alternating nets satisfies

\[
\boxed{0\ne a\in\ker K_\Omega
\quad\Longrightarrow\quad t(a)\ge4.}
\tag{3}
\]

The conclusion is simultaneous for every source in the full raw second-compound body, including all physical channel multiplicities. It is not a finite collection of physical rank checks.

## Localization in the other interaction-order class

If \(h\ge6\) is even, write

\[
s_*=(h-4)/2\ge1,
\qquad q=4s_*+9.
\]

There is exactly one positive resonant depth. Its physical body channel has first label

\[
a_*=r-s_*-2=s_*+3
\]

and second label two. On the same finite intersection of all established opens, every raw source with \(t(a)\le3\) is therefore confined to

\[
\boxed{
V_{\operatorname{Sp}(E_{2r})}(2^{s_*+3},1^2)
\otimes (M_{s_*,2})_{s_*}
\subset\Lambda^{q-1}Z.}
\tag{4}
\]

The full symplectic multiplicity space in (4) is retained. The statement does not assert factorization through a single primitive vector. Nor does the explicit fixed-spin kernel in [the resonance note](spin-top-label-two-resonance.md) establish that a generic net has a nonzero source in (4). Removing that possible projection remains the genuine transverse-deformation problem.

## Exact boundary toward RC

Equation (3) improves the minimum coefficient rank of a raw source. It does not bound the dimension of the image of all higher-rank body coefficient spans in eta incidence. Equation (4) identifies one possible body channel, but does not give its generic raw kernel or its eta-cycle intersection.

All incoming images, eta boundaries, spectator contributions, primitive corrections, and higher terms of the corrected differential remain required. The all-dimensional induction remains separate. Thus no complete RC interaction-order range follows from (3), and the original all-odd-\(q\), all-\(N\) proposition remains unresolved.
