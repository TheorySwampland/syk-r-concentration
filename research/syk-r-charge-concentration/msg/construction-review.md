# Independent review of construction limitation

The precise mathematical claims in [matching-probe.md](matching-probe.md) and [novel-bridge.md](novel-bridge.md) pass independent review, including the incorporated scope clarification for the degree-one discussion below. The raw full-support acyclic matching bound is sharp, including for restrictions of a matching on the full differential graph. The commuting-pair family has the claimed protected cohomology and, for every \(N>3q\), violates the RC cohomology requirement in a nonzero-index residue. The degree-raising product has the stated GCW obstruction. None of these results is a counterexample to the generic fixed conjecture, and none proves a new RC parameter pair.

The reviewer read `ENTRY.md`, `input/README.md`, and the complete fixed conjecture before checking both notes in full. The checks below reconstruct their arguments directly. A separate reviewer independently checked the commuting-pair parameter cases and the product argument. Neither author was used to establish the review conclusions. No input file was modified, and no accepted numerical certificate was replayed.

## Source

SHA-256 identifies the reviewed version. Paths are relative to the unit.

| Source | SHA-256 |
| --- | --- |
| `ENTRY.md` | `f1f39c2e6509f904cfc575b92549ef9f7900abc290fbd55f509f1199032b9c02` |
| `input/README.md` | `aa6f8f001bd43c7516a20527c0a7c2e086b0e897a499dc199d3f1da70b3ecc96` |
| `input/conjectures.baseline.tex` | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |
| `msg/matching-probe.md` | `772ccbf1eb8150f389ef36d65dce6c6334a2297fa94895515da7bf8b82aa553a` |
| `msg/novel-bridge.md` | `3a8290871c16e52a5856489e27fcc8ba1603b11328c11915f9d2e2c5add04c43` |
| `input/upstream/output/cubic-concentration-all-dimensions.tex` | `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c` |

Only the compatibility and unequal-fusion section, lines 56–94, of the last source was inspected for the contextual statement about the accepted cubic proof. Its numerical seed certificates and the accepted uniform theorem through \(3q\) are outside this review; the two new obstruction proofs do not depend on them.

## Matching bound

For a matching \(A_i\subset B_i\) between the \(p\)- and \((p+q)\)-levels, each cross-incidence \(A_i\subset B_j\), \(i\ne j\), gives the directed path \(A_i\to B_j\to A_j\) after reversal. A directed cycle among these pair indices would therefore give a directed cycle in the reversed bipartite graph. Reverse topological ordering consequently gives

\[
i<j\implies A_i\not\subset B_j.
\]

Writing \(r=N-q\), \(D_j=[N]\setminus B_j\), this becomes \(A_i\cap D_j\ne\varnothing\) for \(i<j\), whereas \(A_i\cap D_i=\varnothing\). The sizes are \(|A_i|=p\), \(|D_i|=r-p\), with \(0\le p\le r\).

For \(r>0\), the Vandermonde vectors in the note have every \(r\)-subset independent. Thus the wedge-pairing matrix

\[
K_{ij}=\left(\bigwedge_{a\in A_i}v_a\right)
\wedge\left(\bigwedge_{d\in D_j}v_d\right)
\]

is triangular with a nonzero diagonal. Its rank equals the number of matched pairs and is at most \(\dim\Lambda^p\mathbb C^r=\binom rp\), because its rows and columns factor through the exterior pairing. This handles \(p=0\) and \(p=r\) as well: triangularity itself then forces at most one pair. When \(r=0\), the sole possible degree is \(p=0\), and the graph has one edge. The bound is proved in every stated case.

The restriction from a full differential-graph matching is valid. On the two retained degree levels, an edge is reversed exactly when it belonged to the original matching between those levels. Matched edges leading to other degrees disappear upon restriction. Thus a directed cycle in the restricted graph would remain a cycle in the full reversed graph; no additional hypothesis concerning the other degree levels is needed.

For sharpness, fix \(T\) of size \(q\). The pairs \(A\leftrightarrow A\cup T\), with \(A\cap T=\varnothing\), have no cross-incidence within a fixed degree. They can also be used simultaneously in all degrees: sources contain no element of \(T\), while targets contain every element of \(T\), so no vertex appears twice. Every unmatched upward edge strictly increases the number of occupied elements outside \(T\); every matched downward edge preserves that number. Any cycle would need an upward edge because degree strictly decreases along every downward edge. Hence no cycle exists. Multiplication by \(e_T\) has exactly these independent nonzero columns, establishing the decomposable rank \(\binom{N-q}{p}\).

This is a bound on the number of pivots supplied by an acyclic matching of the original full inclusion graph. It does not bound the rank of the generic wedge matrix or the pivots obtainable from a residual matrix after elimination. Both notes preserve this distinction.

## Determinant color

The displayed three-block matrix has the correct exterior signs for odd \(q\). For example, the \(e_{AB}\) component of \(C\wedge e_A\) is \(-c_B\), while its component in \(C\wedge e_B\) is \(c_A\). Its only two supported determinant terms have opposite signs and the identical monomial \(c_Ac_Bc_D\). Their cancellation is exact, rather than a numerical accident or a choice of coefficient weight.

Grouping the full determinant expansion by exponent vector gives the stated signed coefficient \(a_\gamma\). Since the \(c_T\) are independent coordinate variables of the full coefficient space, the determinant polynomial is nonzero exactly when some \(a_\gamma\ne0\). A unique minimum-weight matching has an exponent realized by exactly one matching, so its signed coefficient is \(\pm1\). A unique minimum exponent shared by several matchings requires a separate noncancellation check; the example shows why this condition cannot be dropped.

For weights \(w_T=\sum_{v\in T}x_v\), the displayed telescoping identity is correct because each supported entry has \(A_{\sigma(i)}\subset B_i\). Every determinant term then has the same weight. Such weights cannot distinguish either different permutations or different coefficient exponent vectors. Nonadditive coefficient weights can distinguish some exponent vectors, but cannot split the matchings within a fixed exponent vector.

The final valued-field observation is also correct. A nonzero decomposable form has rank \(\binom{N-q}{p}\) after a change of basis over the field. A unique term of least finite valuation cannot cancel in an evaluated determinant, so it cannot occur in a larger minor of that decomposable form. When a Plücker coordinate vanishes, its terms are excluded, equivalently assigned valuation \(+\infty\); uniqueness must concern a finite minimum. No converse concerning realizability of valuations follows or is claimed.

## Protected cohomology

Write \(q=2k+1\), \(k\ge1\), and \(N=r+2m\). Every monomial in \(C=\sum_i x_i f_i(t)\) adds one \(U\)-vector and \(k\) complete pairs in \(W\). It preserves occupancy parity separately in each pair. Hence the decomposition by these parities is a direct sum of subcomplexes.

In the sector with every pair odd, each pair has exactly one occupied basis vector. Multiplication by any positive-degree monomial in the \(t_j\) vanishes, so this entire sector is a zero-differential direct summand. Its degree \(m+a\) dimension is \(2^m\binom ra\). Because the parity sector is a direct summand, these classes cannot be boundaries coming from another sector. This proves the first bound without assuming any coefficient is nonzero or any \(f_i\) is independent.

Let \(X=x_1\wedge\cdots\wedge x_r\). Every \(X\wedge\alpha\), \(\alpha\in\Lambda^sW\), is a cycle. All boundaries have \(W\)-degree at least \(q-1\), since the differential is homogeneous of \(W\)-degree \(q-1\). The image therefore has zero intersection with the subspace of \(W\)-degree \(s<q-1\). This proves the second injection for arbitrary linear combinations, not merely for individual basis monomials.

The classes at degrees \(m\) and \(r\) are nonzero, so GCW requires \(r\le q\) and \(|r-2m|\le q\). In particular, \(2m\le r+q\) and \(N\le2r+q\le3q\). These are necessary conditions only, as the note states.

## Exact RC obstruction

Put \(L=(N-q)/2\) and suppose \(N>3q\). The frozen index lemma says that all residues have nonzero index at even \(N\); at odd \(N\), precisely the residue of \(L\) has zero index. Showing an outside-window class alone would not suffice at odd \(N\). The source's additional argument does suffice.

If \(r>q\), let \(a=\lceil(r-q)/2\rceil-1\). Since \(r-q\ge1\), one has \(0\le a\le r\). Thus

\[
p=m+a=\lceil L\rceil-1
\]

is a protected degree and satisfies \(p<L\). For odd \(N\), \(L\) is an integer and \(p=L-1\), whose residue differs from the unique zero-index residue because \(q\ge3\). For even \(N\), there is no omitted residue. This gives a nonzero class where RC requires zero in either parity.

If \(r\le q\), then \(N>3q\ge q+2r\), giving \(r<L\). The class \(X\) suffices unless its residue has zero index. In that exceptional case \(N\) is odd, \(L-r\) is a positive multiple of \(q\), and therefore

\[
r+1<L,
\qquad r+1\not\equiv L\pmod q.
\]

Also \(2m=N-r>3q-r\ge2q\), so \(W\ne0\). Choose nonzero \(w\in W\). The class \(X\wedge w\ne0\) survives by the second injection with \(s=1<q-1\). It is outside the window in a nonzero-index residue and violates RC's cohomology condition.

The degenerate cases are covered. If \(r=0\), then \(C=0\), \(X=1\), and \(N=2m\) is even; degree zero supplies the violation. If \(m=0\), then \(C=0\), \(N=r>3q\), and the all-odd-pair sector is the whole \(\Lambda U\), so the first case applies. If \(m<k\), all \(f_i\) vanish in the square-zero algebra, which leaves both protected-subspace arguments intact. Zero coefficient choices never weaken the lower bounds.

Consequently every form in the specified family lies outside any possible RC-good locus when \(N>3q\). The existential generic RC statement concerns a nonempty open subset of the full \(\Lambda^q\mathbb C^N\), so this failure of a prescribed family does not refute it. The statement that an individual form “fails fixed-parameter RC” is accepted in the notes as shorthand for failure of the cohomology profile, not as a negation of the generic existence quantifier.

## Product obstruction

For odd \(q\ge5\), a nonzero \(B_3\) satisfies \(B_3\wedge B_3=0\). Since the power of \(\omega\) has even degree,

\[
(B_3\wedge\omega^{(q-3)/2})\wedge B_3=0.
\]

Thus \(B_3\) is a nonzero degree-three cycle. It cannot be a boundary because the incoming source degree \(3-q\) is negative. Finally, \(3<(N-q)/2\) is equivalent to \(N>q+6\), exactly the threshold claimed for GCW failure. The argument does not require \(\omega\) to be nondegenerate or \(C_q\) to be nonzero. At equality \(N=q+6\), degree three is an allowed closed-window endpoint in the zero-index residue, so this argument correctly asserts nothing there.

The contextual claim about the cubic proof is supported by its displayed mixed maps \(F_{ij}\) and finite closure lemma. The new obstruction does not need to reassess those certificates. The observation about enlarged ansatz families is appropriately conditional: a pure \(q\)-form on \(U\) acts nontrivially on the all-singleton sector as an exterior differential on \(U\), while singleton-pair terms can destroy the parity decomposition. Neither observation proves concentration for the enlarged family.

## Scope clarification

In `matching-probe.md`, line 75, and `novel-bridge.md`, line 17, the degree-one rank \(N\) for \(N\ge q+3\) is always a GCW requirement. At an isolated odd dimension, fixed RC omits degree one exactly when

\[
1\equiv (N-q)/2\pmod q,
\quad\text{equivalently}\quad N\equiv q+2\pmod{2q}.
\]

For example, \((N,q)=(11,3)\) has degree one in its zero-index residue, despite being below the window. The initial review requested an explicit distinction: GCW requires rank \(N\), and fixed RC does also whenever the residue has nonzero index. Both authors' source paragraphs now make this distinction. The claimed limitation on a universal raw-matching proof is unaffected: even \(N\ge q+3\) already require this rank for RC itself, and the all-dimensional RC/GCW equivalence is part of the frozen target. The separate commuting-pair RC argument already made the necessary nonzero-index distinction correctly.

The initial source hashes were `800909c353fec0978cb1cb5a733f4c9b9179f62b4046e6cc00a92c54b9ab4893` for `matching-probe.md` and `d4185fbd96f72044e735ef14fcc5d603e6d946625169d335a501c04c73f812dd` for `novel-bridge.md`. A narrow final recheck inspected each revised paragraph and, in memory, restored its original wording; the resulting whole-file hash equaled the corresponding initial hash. Thus only those two scope paragraphs changed between the full review and the accepted versions identified above.

The phrase that nonadditive weights are needed for a leading-term argument is read specifically as referring to separation by coefficient weight. Directly proving a nonzero signed color sum remains possible without choosing separating weights, as both notes also explain.

## Verdict

Accept the sharp matching obstruction, the determinant-color criterion, the protected-cohomology lemma, the \(N>3q\) exact RC obstruction for the commuting-pair family, and the stated product obstruction. The degree-one GCW/fixed-RC clarification is incorporated and verified. No generic obstruction, new RC witness, universal construction, or additional accepted parameter range follows from this review.
