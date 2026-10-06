# Row-boundary review

Date: 2026-10-06. Reviewer: Lacia (`/root/critical_pfaffian`). Verdict: **PASS at the frozen hashes below.** This is a fresh whole-source review of the main report and both new supporting reports. Lacia did not participate in their derivation. No extra agent thread, finite rank computation, certificate replay, accepted-source edit, or commit was used.

## Source binding

The following complete sources were read and checked:

| Source | SHA-256 |
| --- | --- |
| [Row-boundary progress](row-boundary-progress.md) | `a658a4199bbfe39cc0c6dcb3b6b3ddaf376f8e73cd36bd1c4f606b72cfec4f65` |
| [Exact row branching](row-branching-probe.md) | `1c8925e29006e2aa211de3162e85c7d10f5465d0740415bed518942916e1347e` |
| [Generation obstruction](row-generation-literature.md) | `0ce137f094b796f86974f505f1cdd29e16e6e8cd4601a64a7b7e35c278acf3da` |

The accepted [width refinement](veronese-width-progress.md), at hash `4ae4e01c03b06790a6704163cdf5899841fd1eac82ab2e29a08f01e68a28d177`, and [universal bridge](../work/veronese-bridge.md), at hash `4163ed0c0591260bd93ad0057318ea1dd0b35c13fb5a24c6724efeb13d266a9c`, were read for their exact hypotheses and imported conclusions. Result 15 of [the result record](../output/RESULT.md) was also read. Their existing vanishing certificates and accepted proof audits were not repeated.

One domain clarification was requested and incorporated: the main now takes coefficient degree $d\ge1$, so $b=q(d-1)$ is a valid set cardinality. Its previous hash was `5f81b59014337c5251a4a2acf9d06460273e858cc65bcc9de53cfdb48df4b34b`. The $d=0$ case is already zero by the accepted width result. No substantive mathematical correction was required.

## Exact row projector

The fixed-superset quotient is correct. On the $\mathfrak S_R$-invariant subspace, normalized averaging gives

$$
e_{R\cup\{t\}}=\frac{1+\sum_{i\in R}(it)}{r+1}.
$$

Summing in $t$ gives the stated transposition-class operator. Its action on a Pieri summand indexed by a horizontal $r$-strip $\mu/\lambda$ is scalar with numerator

$$
b+c(\mu)-c(\lambda)-\binom r2.
$$

For each selected column $j$, the removed box has content $j-\lambda'_j-1$. Summing these contents, using $b=\sum_j\lambda'_j$, recovers the two nonnegative sums in the source. Their simultaneous vanishing forces the selected columns to be $1,\ldots,r$ and every other column of $\lambda$ to be empty. This is exactly $\mu_1=r$, and removing one box in every column gives the tail partition. If $\mu_1<r$, no such strip exists.

The positive-semidefinite sum of averaging projections has kernel equal to the intersection of their kernels; its image is the sum of their images. This identifies the denominator of $Q_r$ exactly, rather than merely giving an inclusion. A common spectral projector can be taken in the finite group algebra for the fixed $n$, so it commutes with all equivariant chain maps. Exactness and commutation with homology follow. The statement concerns the first row, not the number of rows.

## Orbit relation and four-term presentation

The orbit basis and its normalization pass. A nonempty complementary intersection pins its block; only two or more pure $R$-blocks allow an orientation-reversing stabilizer. With at most one empty tuple entry, the row average is nonzero, and averaging commutes with deletion. Thus the boundary has precisely the usual alternating coefficients.

For an enlarged special set of size $r+1$, the distinguished label is unused with probability $(r+1-a)/(r+1)$ and belongs to block $i$ with probability $a_i/(r+1)$. Conditional normalized averages are the target orbit vectors. Multiplying by $r+1$ gives the trace formula without an omitted orbit-size factor. Its zero-coefficient conventions correctly handle an inadmissible first tuple at $a=r+1$ and oversized inserted blocks at $a_i=0$. These images span the full denominator because the enlarged-row orbit vectors span its invariant subspace.

Straightening an unused complementary label reduces the defect by one. It terminates in all-complement-covered tuples, or reaches defect zero with an unused label and kills the tuple. This proves a spanning statement; it does not prove independence. With $b=q(d-1)$, the only possible resulting defects are $0,q,2q,3q$, at block counts $d-1,d,d+1,d+2$. The lower capacity obstruction and upper matching-size obstruction give the same four terms as the Pieri argument. The homology under discussion is at block count $d$, second from the bottom.

The four terms are a presentation of the already existing physical residue chain after the accepted duality and transpose. No new rank statement follows merely from its length or its defect labels.

## Differential graded module

Regrading an oriented $k$-matching to degree $k$ gives the stated Koszul sign in disjoint multiplication. The degree-zero empty matching on a nonempty label set records unused labels; it must not be replaced by the unit on the empty set. In particular, the boundary of a newly occupied block is the unused-label coefficient on those same labels.

Both row invariants and the trace quotient admit the claimed module action. An old enlarged-row invariant remains invariant after multiplication by a chain on disjoint new labels, so products preserve the trace denominator. The boundary preserves it for the same equivariance reason.

The support bounds are valid. Removing every pure complementary block and every unused complementary label leaves a unique orbit core, up to its exterior ordering sign. Each core block consumes at least one of the $r$ special labels and at most $q-1$ complementary labels, giving the bound $r(q-1)$. For a trace generator, carry out the same factorization with the distinguished label included among the $r+1$ special labels. Restoring that label to the complementary indexing set gives $(r+1)(q-1)+1$. Averaging commutes with the removed disjoint product, so these are genuine generator bounds for the chain presentation and trace submodule.

The identity

$$
\partial(e\wedge c)=\iota(c)-e\wedge\partial c
$$

is the ordinary graded Leibniz rule in this indexing. It proves that adjoining an occupied block is a chain homotopy for inclusion, not a degree-raising chain map. The source correctly refrains from converting finite chain generation into finite homology generation over a zero-differential algebra.

## Cone and adapted filling

The original row-invariant complex is the union of $K_r(T)$ and the cone on $K_{r-q}(T)$, with the empty tuple entry as cone vertex. Killing that augmented contractible cone gives the relative chain complex stated in the branching report.

The trace obstruction is genuine: starting with one empty entry and total defect $r$, insertion of the distinguished label into that entry has coefficient $q$ and produces a nonempty tuple of defect $r-1>r-q$. All other terms remain in the cone, so they cannot cancel that orbit vector. The explicit size lists in the report have total defect $r$ for both $q=3$ and $q\ge5$ and leave unused complementary labels throughout the unresolved range. Thus the original cone is not trace-stable.

This does not conflict with the later adapted filling. The matching coboundary $\partial^*$ commutes with all label permutations, preserves both numerator and denominator of the exact-row quotient, and is adjoint to the extracted boundary in its orthogonal realization. For an all-complement-covered orbit, its only available new blocks use the $s=n-qk$ unused special labels. There are $\binom sq$ choices, all giving the same normalized row orbit with a new first empty entry. If an empty entry was already present, their row average is zero by the orientation relation. Therefore the adapted filling is exactly $\partial^*/\binom sq$ where this denominator is positive.

At block count $d$, the two relevant unused-label counts are $2q+1$ and $3q+1$. The anticommutator in the main is consequently the stated positively weighted Laplacian. Its quadratic form is

$$
\frac{\|\partial^*v\|^2}{\binom{2q+1}{q}}
+\frac{\|\partial v\|^2}{\binom{3q+1}{q}}.
$$

Its kernel is the harmonic representative space of the target homology. Descent is proved; invertibility is not. The source preserves this essential distinction.

## Generation obstruction

The explicit excess-one cycle is valid for every $d\ge1$. The forms $f_j=x_0^{q-1}x_j$ are independent, so the omitted-factor wedges are independent and the displayed tensor is nonzero. In its differential, each pair cancels because $f_a x_b=f_b x_a$. An incoming boundary would require coefficient degree $1-q<0$ and is absent.

At excess zero, comultiplication followed by exterior multiplication is a nonzero scalar $d$ on $\Lambda^d\operatorname{Sym}^qW$. Hence the only excess-zero homology class is the scalar unit. Products preserve excess, so no excess-one class is a product of two augmentation-ideal classes. Linear substitutions also preserve the homological degree. This proves the claimed infinite supply of algebra indecomposables, with the stated limitation to the natural product and substitution operations.

The bounded-width strengthening has the correct parity and stable-evaluation qualifications. For odd $q$, $\det(v_1,\ldots,v_d)^{q-1}$ is symmetric in the vector slots and gives the rectangular constituent $((q-1)^d)$ in $\operatorname{Sym}^d(\operatorname{Sym}^{q-1})$. After identifying source notation, [Raicu, Theorem 6.4](https://ems.press/content/serial-article-files/32122?nt=1) adds a column of height $d+1$, giving $(q^d,1)$. Its final length is $d+1$; the intermediate evaluation in dimension $d$ does not impose a final dimension cutoff. The comparison row extractor has $r=q$, $n=qd+1$, and defect $q-1$ at its nonzero middle homology. This rigorously defeats an inference based only on bounded mixed support, while remaining outside the target excess $2q+1$.

## Primary-source bound

The quantitative FI substitution was checked directly against [Gan–Li, Theorem 5](https://arxiv.org/pdf/1712.00890). The reindexed chain module $M_r=C_{r-1}$ is induced in degree $qr$ and is projective over $\mathbb C$. Its FI-indecomposable differential is zero because consecutive terms have different supporting set degrees. Thus the hyperhomology degree is $\mathbf t_r=qr$. With $k=i+1$, the theorem gives exactly the displayed generator and relation bounds. Combining the generator bound with the elementary null-homotopy yields death at $n\ge2qi+3q+1$, missing the requested diagonal by $qi$.

The auxiliary source limitations are also accurately stated:

* [Church–Ellenberg, Theorem A](https://arxiv.org/pdf/1506.01022), takes generator and relation degrees as inputs; [Church–Ellenberg–Farb, Theorem 1.3](https://arxiv.org/pdf/1204.4533), gives submodule finite generation over a Noetherian characteristic-zero coefficient ring. Neither statement supplies the missing moving-degree estimate as used here.
* [Snowden, Theorem A](https://arxiv.org/pdf/1006.5248), fixes the syzygy index. [Sam, Theorems 3.3 and 3.6](https://arxiv.org/pdf/1608.01722), gives bounds that can be uniform in the embedding degree and auxiliary dimension while retaining dependence on the Tor index. Those quantifiers differ from uniformity in the present unbounded index.
* [Draisma, Theorem 1 and Corollary 8](https://pure.tue.nl/ws/portalfiles/portal/137137903/polfunctorsJAMS.pdf), concerns topological noetherianity. The source does not promote it to an algebraic homology-generator bound or claim that every enhanced categorical approach fails.

These cited primary statements were inspected; their proofs were not needed as new proof obligations, and no assertion about the current status of every related conjecture is made.

## Final scope

The bridge and width inputs support the stated transpose-first rule, determinant cancellation, first-boundary saturation, and spectator consequence. The accepted stable vanishing through $d=q+2$ is retained as an input. No retained target class is constructed, no later coefficient degree is newly proved to vanish, and no universal RC conclusion is asserted.

The complete source set passes as an exact presentation and an analysis of its limitations. The remaining problem is still exactness at the defect-$q$ term, equivalently the absence of harmonic vectors for its extracted weighted Laplacian. The report does not assume that conclusion in any of its proved reductions.
