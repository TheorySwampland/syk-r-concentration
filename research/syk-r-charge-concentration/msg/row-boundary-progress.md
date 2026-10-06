# An exact complex for the first-row boundary

Date: 2026-10-06. Frozen exploratory source for fresh whole-source review. The accepted [width refinement](veronese-width-progress.md) and result 15 of [the result record](../output/RESULT.md) are inputs. The [branching report](row-branching-probe.md) supplies an independently checked exact row extractor, orbit presentation, and adapted coboundary identification. The separate [generation report](row-generation-literature.md) supplies the primary-source audit and the explicit generation obstruction. The differential graded module support bounds and their bounded-defect comparison received a focused independent check. No accepted source was changed and no new finite certificate was run.

## Result and remaining target

The unresolved first-boundary representation problem now has an exact four-term chain presentation with explicit relations. It retains precisely the first row \(3q+1\), rather than all larger rows. Its four terms mirror the physical exterior-degree residue chain \(0,q,2q,3q\) after the accepted duality and transpose; this presentation does not itself simplify their ranks. The terms admit normal forms with total mixed-label budgets \(0,q,2q,3q\). There is also an actual differential graded module structure under disjoint matching products, with a uniform finite bound on chain generators and defining trace generators.

These statements do not yet prove the required middle exactness. The adapted pure-special-block filling is well-defined but equals a normalized matching coboundary; its anticommutator is a weighted Laplacian, whose invertibility is the remaining homology problem. The different operation of adjoining a pure complementary block is not a map of complexes. Bounded mixed-label support alone does not force bounded-degree homology: a separate explicit family exhibits nonzero fixed-width classes in arbitrarily large homological degree with an even smaller mixed-label budget.

Fix odd \(q\ge3\), coefficient degree \(d\ge1\), and put
\[
n=qd+2q+1,\qquad r=3q+1,\qquad b=n-r=q(d-1).
\]
The accepted bound excludes all widths below \(r\) from
\[
\widetilde H_{d-1}(\mathsf M_q(n);\mathbb C).
\]
The desired additional exclusion is exactly
\[
[\mu],\qquad \mu=(r,\nu),\quad |\nu|=b.
\]
The already known full stable vanishing covers \(d\le q+2\); the unresolved general range begins at \(d=q+3\).

Under the accepted stable transpose and determinant cancellation, a tail \([\nu]\) here contributes \(\mathbf S_{\nu'}\mathbb C^r\) to the dual universal first-boundary cohomology. Transposition precedes evaluation: there is no additional bound on \(\ell(\mu)\). Saturation makes a nonzero retained class a genuine generic defect at physical degree \(q\). This torsion-free assertion is specific to the accepted first-boundary setting; it is not asserted for arbitrary physical degree. Excluding this layer would settle the first gap and its spectator consequences, not all higher degrees of universal RC.

## Exact row extraction

Partition the labels as \(R\sqcup T\), with \(|R|=r\), \(|T|=b\). For a label set \(U\), let \(e_U\) average over \(\mathfrak S_U\). For any \(\mathfrak S_n\)-representation \(H\), define
\[
Q_r(H)=H^{\mathfrak S_R}\Big/
\sum_{t\in T}H^{\mathfrak S_{R\cup\{t\}}}.
\]
Then
\[
\boxed{Q_r(H)=
\bigoplus_{\mu_1=r}M_\mu\otimes[(\mu_2,\mu_3,\ldots)]}
\]
when \(H=\bigoplus M_\mu\otimes[\mu]\). In particular this is an exact functor and commutes with matching-chain homology.

For a direct proof, let \(\mathsf C_U\) be the transposition class sum on \(U\). On \(H^{\mathfrak S_R}\),
\[
A_r:=\sum_{t\in T}e_{R\cup\{t\}}
=\frac{bI+\mathsf C_{[n]}-\mathsf C_R-\mathsf C_T}{r+1}.
\]
Pieri restriction decomposes \([\mu]^{\mathfrak S_R}\) into \([\lambda]\) with \(\mu/\lambda\) a horizontal \(r\)-strip. If that strip uses columns \(j_1<\cdots<j_r\), the numerator of the eigenvalue of \(A_r\) on this summand is
\[
\sum_{j\notin\{j_1,\ldots,j_r\}}\lambda'_j
+\sum_{a=1}^r(j_a-a).
\]
This is nonnegative and vanishes exactly when \(\mu_1=r\); the retained \(\lambda\) is then the tail of \(\mu\). Averaging idempotents are orthogonal projections for an invariant Hermitian inner product, so
\[
\ker A_r=\bigcap_t\ker e_{R\cup\{t\}},
\qquad \operatorname{im}A_r=\sum_tH^{\mathfrak S_{R\cup\{t\}}}.
\]
This identifies the quotient with the exact zero eigenspace, and its spectral projector commutes with the boundary. The [branching report](row-branching-probe.md) gives the full content calculation.

Bare row invariants retain every first row at least \(r\). Sign restriction to \(\mathfrak S_R\) instead detects a column-length condition. Neither alone performs this extraction. The quotient above supplies the missing distinction without relying on exactness of unipotent invariants.

## A four-term relation complex

An invariant oriented \(k\)-matching is represented by a tuple
\[
[T_1,\ldots,T_k],\qquad T_i\subseteq T,
\]
of pairwise disjoint subsets with \(0\le|T_i|\le q\), total defect
\[
a=\sum_i(q-|T_i|)\le r,
\]
and at most one empty \(T_i\). A defect counts the number of labels of that block lying in \(R\). Two empty subsets mean two pure \(R\)-blocks; swapping them reverses orientation, so their row average is zero. The boundary deletes one entry with its ordinary alternating sign.

For \(t\in T\) and disjoint \(U_i\subseteq T\setminus\{t\}\), put \(a_i=q-|U_i|\), \(a=\sum_i a_i\le r+1\). The quotient imposes the explicit trace relation
\[
\boxed{(r+1-a)[U_1,\ldots,U_k]
+\sum_i a_i[U_1,\ldots,U_i\cup\{t\},\ldots,U_k]=0.}
\]
A zero coefficient omits that term. In particular, when \(a=r+1\) the first tuple is not admitted and is omitted. These relations, together with the oriented tuple convention, present \(Q_rC_\bullet\) exactly.

If a tuple leaves a label \(t\) unused, its defect is at most \(r\), and the first coefficient is positive. The relation expresses it as a sum with one more occupied \(T\)-label and one less defect. Iterating shows that every quotient term is spanned by tuples covering all of \(T\). Such tuples have defect \(qk-b\). Thus the only possible chain terms and their defect budgets are

| Number of occupied blocks | Chain degree | Defect after covering all \(T\) |
| --- | --- | --- |
| \(d-1\) | \(d-2\) | \(0\) |
| \(d\) | \(d-1\) | \(q\) |
| \(d+1\) | \(d\) | \(2q\) |
| \(d+2\) | \(d+1\) | \(3q\) |

Lower terms vanish because their total block capacity is less than \(|T|\); higher ones do not exist since \(\lfloor n/q\rfloor=d+2\). Equivalently, the unused-label symmetric factor in a lower term has size greater than \(r\), so its exact-row extraction is zero by Pieri. The required homology is at the second term from the bottom.

At the target term at most \(q\) blocks meet \(R\); all others are pure \(q\)-blocks of \(T\). The normal forms are a spanning set, not a free basis: further trace relations remain among them.

## An actual differential graded module

The bounded-support observation does give a precise module statement, provided its differential is retained.

For a finite set \(S\), let \(G_q(S)\) be augmented matching chains, regraded so that a matching with \(k\) blocks has degree \(k\), including the empty matching in degree zero. Disjoint union of oriented matchings gives products
\[
G_q(S)\otimes G_q(S')\longrightarrow G_q(S\sqcup S')
\]
obeying the graded Leibniz rule. Unused labels are part of the indexing set and belong to the empty-matching coefficient factor. This is the polarized Koszul differential graded algebra.

Keep \(R\) fixed and let \(T\) vary. Set
\[
E_r(T)=G_q(R\sqcup T)^{\mathfrak S_R},\qquad
M_r(T)=Q_rG_q(R\sqcup T).
\]
Both are differential graded modules under disjoint products with \(G_q\). For the quotient assertion, if \(u\) is invariant under \(\mathfrak S_{R\cup\{t\}}\) for an old label \(t\in T\), then \(u\wedge v\), with \(v\) supported on a disjoint new set, has the same invariance. Hence every defining trace subspace maps into a defining trace subspace of the larger quotient. The differential and products already commute with these symmetries.

There are uniform finite support bounds on generators of this chain presentation.

* As a graded module over \(G_q\), \(E_r\) is generated by orbit chains whose every block meets \(R\) and whose every \(T\)-label is occupied. There are at most \(r\) such blocks and at most \(r(q-1)\) such \(T\)-labels. To obtain this factorization, split off all pure \(T\)-blocks and all unused \(T\)-labels; the remaining tuple is exactly the stated core. This factorization is unique at the orbit-basis level, up to the usual exterior ordering sign.
* The trace submodule is generated over \(G_q\) by traces on at most \((r+1)(q-1)+1\) labels of \(T\). Before applying a trace, treat its distinguished \(t\) as a member of the enlarged special set \(R\cup\{t\}\). Factor off all blocks disjoint from that set and all other unused labels. The remaining blocks involve at most \((r+1)(q-1)\) ordinary labels, together with the distinguished \(t\). The trace commutes with the factored product.

These are bounds on a uniform chain-level presentation. They do not claim a bound on generators of its homology as a module over the homology algebra.

For one pure \(q\)-block \(e\) on new labels, the precise differential identity is
\[
\partial(e\wedge c)=\iota(c)-e\wedge\partial c,
\]
where \(\iota\) includes the old matching and leaves the new labels unused. Thus adjoining \(e\) is not a chain map. One cannot replace the displayed differential graded module by a module over a zero-differential exterior algebra and infer propagation in \(d\).

## Why bounded mixed support does not finish the proof

The natural stable Koszul homology algebra has indecomposables in every bidegree \((d,1)\). One elementary family is obtained from
\[
f_j=x_0^{q-1}x_j,\quad 0\le j\le d,
\]
by taking
\[
z_d=\sum_{j=0}^d(-1)^j
f_0\wedge\cdots\wedge\widehat{f_j}\wedge\cdots\wedge f_d\otimes x_j.
\]
Pairwise coefficient cancellation makes it a nonzero cycle, and there is no incoming term at coefficient degree \(1-q\). Excess-zero homology consists only of the scalar unit, so an excess-one class cannot be a product of two positive homology classes. Linear substitutions preserve homological degree. The [generation report](row-generation-literature.md) supplies the complete proof.

For odd \(q\), the obstruction persists at bounded first row: the explicit strand formula in [Raicu, Theorem 6.4](https://ems.press/content/serial-article-files/32122?nt=1), together with the symmetric determinant power \(\det^{q-1}\), gives
\[
\mathbf S_{(q^d,1)}\subset\mathcal K_{d,1}^{(q)}
\qquad\text{for every }d\ge1.
\]
For this comparison family, perform the same exact row extraction with \(r=q\) and \(n=qd+1\). The complementary set has size \(q(d-1)+1\); at the middle term, an all-complement-covered tuple therefore has defect only \(q-1\). Hence at most \(q-1\) mixed blocks coexist with nonzero homology in every \(d\).

This is a concrete counterexample to an inference based solely on bounded mixed-block count. It is not a class in the target excess \(2q+1\), and it supplies no RC counterexample. A successful induction must use the target trace coefficients or a proved additional homological operation, not the support count alone.

## Failure of the immediate contraction

Before trace quotienting, the empty tuple-entry acts as a cone vertex, representing a pure \(R\)-block. Removing that contractible cone gives a relative complex retaining defects \(r-q+1,\ldots,r\). At \(r=3q+1\), these are \(2q+2,\ldots,3q+1\).

That cone is not preserved by the trace maps. In the displayed relation, start with one empty entry and total defect \(r\). Inserting the distinguished unused label into the empty entry has coefficient \(q\); the resulting tuple has no empty entry and defect \(r-1=3q>r-q\), so it lies outside the cone. The other terms retain an empty entry. The [branching report](row-branching-probe.md) gives explicit tuples in every unresolved degree.

Therefore one cannot combine the all-complement-covered reduction, whose target defect is \(q\), with the relative cone cutoff and declare the target zero. Those operations do not commute.

There is, however, a precise adapted filling after passing to all-complement-covered representatives. Equip the original oriented matching chains with their orthonormal matching basis, and let \(\partial^*\) be the adjoint boundary. It commutes with every label permutation and hence with the exact-row projector. It therefore descends to \(Q_rC_\bullet\), with its induced inner product.

On an all-complement-covered representative with \(s\) unused labels, all those labels belong to \(R\). The coboundary adds each of their \(\binom{s}{q}\) possible \(q\)-blocks. After row averaging these are the same normalized empty-entry orbit. Thus
\[
\partial^*[T_1,\ldots,T_k]
=\binom sq[\varnothing,T_1,\ldots,T_k].
\]
If the tuple already has an empty entry, the right side is zero by the two-pure-block orientation relation. This identifies the proposed filling on the spanning normal forms with the well-defined operator \(h=\partial^*/\binom sq\).

At the target degree, \(s=2q+1\); the degree immediately below has \(s=3q+1\). Hence
\[
\boxed{\partial h+h\partial
=\frac{\partial\partial^*}{\binom{2q+1}{q}}
+\frac{\partial^*\partial}{\binom{3q+1}{q}}.}
\]
Both coefficients are positive. The kernel of this operator is exactly \(\ker\partial\cap\ker\partial^*\), which represents the target homology. Thus the adapted filling does descend, but calling it a contraction would assume the required vanishing. The [branching report](row-branching-probe.md) gives the independent derivation. Positivity of this weighted Laplacian alone supplies no strict lower bound on its spectrum.

## Scope of generation results

Ordinary FI transitions do not give the desired degree-raising operation. Adding at least \(q\) new labels induces zero on every matching homology group, by the chain homotopy \(c\mapsto e\wedge c\) using a new disjoint \(q\)-block. Thus fixed-degree stable homology is zero. A quantitative application of [Gan–Li, Theorem 5](https://arxiv.org/pdf/1712.00890), recorded in the [generation report](row-generation-literature.md), gives total death only at \(n\ge2qi+3q+1\), where \(i=d-1\); the desired diagonal is \(n=qi+3q+1\). This general bound misses it by \(qi\).

The inspected \(\Delta\)-module and Veronese master-syzygy results fix the Tor index while varying other parameters. The present index grows with \(d\). Topological noetherianity does not provide a homology-generator bound in these moving degrees. These are limitations of the stated tools, not a proof that every enhanced categorical approach must fail.

## Open step

The remaining task is concrete: prove exactness at the defect-\(q\) term of the four-term trace quotient, uniformly in \(d\), or construct a verified nonzero class there. The exact projector prevents contamination by wider rows, and the differential graded module presentation identifies which operations really exist. The adapted filling has been identified with the weighted Laplacian, so a useful new mechanism must prove a strict spectral bound on this exact-row complex or control homology generators using information stronger than the number of mixed blocks. No such vanishing beyond \(d\le q+2\) is asserted by this report.
