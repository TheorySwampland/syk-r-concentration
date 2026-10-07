# Noncentrality of the uniform matching Laplacian

Date: 2026-10-08.

Status: a uniform operator obstruction, independently checked at the coefficient and orientation level. This note proves no new RC instance or width exclusion. The full unit entry, input guide, fixed conjecture, Veronese bridge, saturation note, and width progress and literature audit were read.

## Statement

Let \(q\ge3\), \(d\ge2\), \(s\ge2\), and \(n=qd+s\). Let \(C_{d-1}\) be the complex chain space of oriented \(d\)-block matchings in the complete \(q\)-uniform hypergraph on \([n]\). Write \(\rho:\mathbb C[\mathfrak S_n]\to\operatorname{End}(C_{d-1})\) for the natural represented group algebra, and let

\[
\Delta=\partial^*\partial+\partial\partial^*
\]

be the augmented simplicial Laplacian, using the orthonormal oriented-simplex basis.

**Theorem.** Under these hypotheses,

\[
\Delta\notin\rho\bigl(\mathbb C[\mathfrak S_n]\bigr).
\tag{1}
\]

In particular, no linear combination or polynomial expression in symmetric-group class sums gives this Laplacian exactly. The theorem holds for both parities of \(q\); the odd case contains the Veronese application.

## Actual operator and orientation

An oriented matching is written

\[
\sigma=[A_1,\ldots,A_d],
\]

where the \(A_i\) are disjoint \(q\)-subsets. Reordering the blocks multiplies the bracket by the sign of that reordering. Permutations of the underlying vertices act on every block and preserve its slot; there is no internal orientation of a block. Set

\[
F=[n]\setminus\bigcup_{i=1}^d A_i,
\qquad |F|=s.
\]

With

\[
\partial[A_1,\ldots,A_d]
=\sum_{i=1}^d(-1)^{i-1}[A_1,\ldots,\widehat{A_i},\ldots,A_d],
\]

the complete Laplacian formula is

\[
\Delta\sigma
=\left(d+\binom{s}{q}\right)\sigma
+\sum_{i=1}^d
\sum_{\substack{B\subseteq A_i\cup F,\ |B|=q\\
1\le |B\cap A_i|\le q-1}}
[A_1,\ldots,A_{i-1},B,A_{i+1},\ldots,A_d].
\tag{2}
\]

Binomial coefficients are zero when their lower index exceeds the upper index. The replacement bracket in (2) uses the same slot as the removed block.

To verify (2), the down term first deletes one block and then adds a block disjoint from the surviving matching. The two omission signs cancel when the new block is placed in the deleted slot. It contributes \(d\) to the diagonal and coefficient \(+1\) to every distinct such replacement. The up term contributes one diagonal term for every \(q\)-subset of \(F\), and coefficient \(-1\) to replacements by a block contained wholly in \(F\). Exactly these disjoint replacements cancel. All remaining replacements meet the removed block, giving (2).

Define the occupied-block exchange operator

\[
T\sigma
=\sum_{1\le i<j\le d}
\sum_{a\in A_i}\sum_{b\in A_j}
[(a\ b)A_1,\ldots,(a\ b)A_d].
\tag{3}
\]

The selection of transpositions depends on the input matching. Thus (3) is an operator definition, not the action of a fixed group-algebra sum. It respects the orientation relation. Relabeling vertices relabels exactly its summation terms, so

\[
T\rho(g)=\rho(g)T
\quad\text{for every }g\in\mathfrak S_n.
\tag{4}
\]

Every term of \(T\) preserves the union of the occupied blocks.

## A nonzero commutator coefficient

Choose an oriented matching

\[
\sigma=[A,B,A_3,\ldots,A_d],
\]

distinct \(a_1,a_2\in A\), a vertex \(b\in B\), and distinct free vertices \(f,g\in F\). Put

\[
\begin{aligned}
A_0&=A\setminus\{a_1,a_2\},\\
X&=A_0\cup\{f,g\},\\
Y&=A_0\cup\{g,b\},\\
Z&=(B\setminus\{b\})\cup\{f\},\\
\tau&=[Y,Z,A_3,\ldots,A_d].
\end{aligned}
\]

We will prove

\[
[\tau](T\Delta-\Delta T)\sigma=1,
\tag{5}
\]

where the coefficient is measured in the displayed orientation of \(\tau\).

First consider \(\Delta T\sigma\). The initial \(T\)-step preserves the original occupied support \(U\). By (2), the subsequent \(\Delta\)-step changes at most one occupied block. It can therefore introduce the originally free vertices \(f,g\) only together into that single new block. In \(\tau\), they lie in two different blocks. Hence

\[
[\tau]\Delta T\sigma=0.
\tag{6}
\]

Now consider \(T\Delta\sigma\). Since the final \(T\)-step preserves occupied support, its intermediate matching must have occupied support

\[
U'=(U\setminus\{a_1,a_2\})\cup\{f,g\}.
\]

The only original block containing the two removed vertices is \(A\). Thus (2) forces the unique intermediate matching

\[
\eta=[X,B,A_3,\ldots,A_d].
\]

This replacement has coefficient \(+1\), because

\[
|A\cap X|=q-2\ge1.
\]

The exchange \((f\ b)\) takes \(\eta\) to \(\tau\), with the displayed slot order. It is the unique contributing exchange. Indeed,

\[
|X\cap Y|=|B\cap Z|=q-1,
\qquad
|X\cap Z|=|B\cap Y|=1.
\]

A single exchange leaves \(q-1\ge2\) vertices in each affected block. Consequently the final block arising from \(X\) must be \(Y\), and the final block arising from \(B\) must be \(Z\); reversed assignment is impossible, including when \(q=3\). This forces the exchanged vertices to be \(f,b\). Every other occupied block is unchanged in both \(\eta\) and \(\tau\), and cannot participate: a block affected by a single exchange retains \(q-1\) of its own vertices, whereas all other target blocks are disjoint from it. Thus additional occupied blocks produce no alternate path. There is no block-order sign in the surviving path, and

\[
[\tau]T\Delta\sigma=1.
\tag{7}
\]

Equations (6) and (7) establish (5).

By (4), \(T\) commutes with every operator in \(\rho(\mathbb C[\mathfrak S_n])\). The nonzero commutator (5) therefore proves (1).

## Scope

Both \(T\) and \(\Delta\) are \(\mathfrak S_n\)-equivariant. In the isotypic decomposition

\[
C_{d-1}\cong\bigoplus_\mu [\mu]\otimes M_\mu,
\qquad
\Delta=\bigoplus_\mu I_{[\mu]}\otimes D_\mu,
\]

an equivariant operator belongs to the represented group algebra precisely when every \(D_\mu\) is scalar. Thus the theorem also proves that the genuine matching Laplacian acts nonscalarly on at least one irreducible multiplicity space. It does not identify that partition, or establish nonscalarity specifically on the target layer \(\mu_1=s+q\).

For the first-boundary Veronese problem, \(s=2q+1\), so the theorem applies to every \(d\ge2\). It strengthens the earlier [transposition-sum mismatch](veronese-width-progress.md) to an obstruction against every exact represented group-algebra formula. Class-sum inequalities, a decomposition involving additional equivariant operators, and direct control of the multiplicity spaces remain possible. No eigenvalue bound or homological width exclusion follows from (1) alone.

A bounded search for `noncentral`, `non.central`, `commutator`, and `class.sum` in the unit's matching- and Veronese-named sources, including the upstream archive, found the earlier transposition mismatch but not this commutator argument. This is a local duplication check, not a literature novelty claim. The proof above uses no external theorem beyond finite-group semisimplicity for the optional isotypic interpretation.
