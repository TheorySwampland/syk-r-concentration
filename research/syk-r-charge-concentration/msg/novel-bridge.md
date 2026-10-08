# A boundary for combinatorial and commuting-pair construction

This report follows a full reading of the unit's `ENTRY.md`, `input/README.md`, and frozen `conj:RC`, together with the accepted [cubic all-dimension proof](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex) and [uniform proof through \(3q\)](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/uniform-concentration-through-3q.tex). The accepted proofs were used as inputs, without replaying their numerical certificates. Markdown follows the `style-markdown` skill.

No new RC dimension is proved here. Two exact obstructions show that natural attempts to extend the uniform argument need additional structure: raw acyclic matching cannot recover even elementary generic injection, and a broad commuting-pair Koszul ansatz cannot cross \(N=3q\). These concern certificate methods or special forms, not the full generic conjecture.

## Raw matching

The complete derivation is in [matching-probe.md](matching-probe.md). For the full support graph of \(C\wedge-:\Lambda^p\mathbb C^N\to\Lambda^{p+q}\mathbb C^N\), every acyclic matching has at most

\[
\binom{N-q}{p}
\]

edges. This is sharp and equals the rank of a decomposable \(q\)-form. The proof converts acyclic ordering into skew set-pair conditions and applies an elementary Vandermonde exterior-power argument. It also applies degree by degree to a matching on the whole differential graph. The parent of the deriving agent independently checked the full argument.

For \(N\ge q+3\), degree-one GCW needs rank \(N\), while the matching bound is \(N-q\). At an isolated odd dimension RC can omit that degree when its residue has zero index. Therefore generic full-support discrete Morse cancellation cannot be the desired universal proof. Sparse specialization, elimination before matching, or signed determinant sums remain viable.

A separate three-block calculation shows why ordinary support matching is inadequate even without acyclicity: for disjoint odd-sized blocks \(A,B,D\), the minor on columns \(A,B,D\) and rows \(AB,AD,BD\) has two perfect matchings with the same coefficient monomial \(c_Ac_Bc_D\) and opposite signs. Arbitrary weights on coefficient colors cannot separate those two terms. The exact replacement criterion is a nonzero signed sum among perfect matchings sharing a coefficient exponent vector. Basis-diagonal weights do not help: every matching has the same total vertex-incidence multidegree.

## Commuting-pair ansatz

Let \(q=2k+1\ge3\), and split

\[
V=U\oplus W,\qquad
U=\langle x_1,\ldots,x_r\rangle,\qquad
W=\bigoplus_{j=1}^m\langle y_j,z_j\rangle.
\]

Put \(t_j=y_j\wedge z_j\), so the \(t_j\) commute and satisfy \(t_j^2=0\). Consider every form

\[
C=\sum_{i=1}^r x_i\wedge f_i(t_1,\ldots,t_m),
\]

where each \(f_i\) is homogeneous of degree \(k\) in the commuting variables \(t_j\). This is the natural realization of a Koszul differential for even forms in the square-zero complete intersection \(\mathbb C[t_1,\ldots,t_m]/(t_1^2,\ldots,t_m^2)\). All coefficients are arbitrary. The dimension is \(N=r+2m\).

**Lemma.** Every such form satisfies

\[
h_C^{m+a}\ge 2^m\binom ra\qquad(0\le a\le r).
\]

Moreover, for each \(0\le s<q-1\), the subspace

\[
(x_1\wedge\cdots\wedge x_r)\wedge\Lambda^sW
\]

maps injectively into \(H_C^{r+s}\).

**Proof.** The parity of the occupancy in every two-dimensional pair is preserved by the differential. In the sector where every pair has odd occupancy, each pair has precisely one occupied vector. Any positive-degree monomial in the \(t_j\) kills that sector. It is consequently a zero-differential direct subcomplex, with underlying vector space

\[
\left(\bigotimes_{j=1}^m\langle y_j,z_j\rangle\right)\wedge\Lambda U.
\]

Its degree-\(m+a\) dimension is \(2^m\binom ra\). There are no incoming maps from another parity sector, proving the first assertion.

For the second assertion, \(x_1\cdots x_r\) kills every summand of \(C\), so the displayed vectors are cycles. Every boundary has \(W\)-degree at least \(q-1\), since multiplication by \(C\) raises \(W\)-degree by exactly \(q-1\). A nonzero vector of \(W\)-degree \(s<q-1\) therefore cannot be a boundary. This proves the lemma.

**Corollary.** If this form satisfies GCW, then

\[
r\le q,\qquad |r-2m|\le q,\qquad N\le3q.
\]

Indeed, the protected cohomology at degree \(m\) has \(|2m-N|=r\), and that at degree \(r\) has \(|2r-N|=|r-2m|\). The inequalities imply \(2m\le r+q\), hence \(N\le2r+q\le3q\). These conditions are necessary, not sufficient.

The argument includes zero coefficient choices and \(r,m\ge0\). A nonzero form additionally requires \(r\ge1\) and \(m\ge k\).

## Exact RC scope of the obstruction

For \(N>3q\), every form in this commuting-pair ansatz fails the frozen fixed-parameter RC statement, even though RC omits one residue when \(N\) is odd.

If \(r>q\), choose

\[
p=\left\lceil\frac{N-q}{2}\right\rceil-1
=m+\left\lceil\frac{r-q}{2}\right\rceil-1.
\]

This degree lies in the protected interval \([m,m+r]\) and strictly below the GCW window. Its residue index is nonzero: for even \(N\) all indices are nonzero; for odd \(N\), this is exactly one degree below the lower endpoint, so it is not the endpoint residue.

If \(r\le q\), then \(N>3q\ge q+2r\), so \(r<(N-q)/2\). The protected \(x_1\cdots x_r\) class already violates RC unless its residue has zero index. In that exceptional case, \(N\) is odd and the positive integer \((N-q)/2-r\) is a multiple of \(q\), hence at least \(q\ge3\). Degree \(r+1\) is still strictly below the window and has nonzero residue index. A nonzero vector \(w\in W\) exists, and the lemma shows that \(x_1\cdots x_r\wedge w\) survives in this degree. This also violates RC.

The matching agent independently checked the protected-sector decomposition, boundary argument, inequality, and the exact nonzero-index refinement. This is a structural obstruction for the stated special family, with no rank computation and no claimed generic counterexample.

## Consequence for the next construction

The cubic proof uses actual mixed cohomology maps and finite compatibility closure; an arbitrary degree-raising product does not preserve these data. For example, for odd \(q\ge5\) and nonzero \(B_3\), the form \(C_q=B_3\wedge\omega^{(q-3)/2}\) has the unavoidable nonboundary lower annihilator \(B_3\), so it cannot give GCW when \(N>q+6\). Multiplication by a symplectic power alone does not transport the cubic theorem to all higher \(q\).

The commuting-pair lemma identifies a stronger failure for a seemingly more flexible alternative. Within a pair-preserving model, adding coefficients of higher odd \(U\)-degree can remove the protected low-\(W\)-degree argument; in particular a pure \(q\)-form on \(U\) changes the all-singleton sector from a zero differential to an actual \(q\)-form exterior complex on a smaller space. Allowing such terms, or terms with singleton pair occupancy, escapes the lemma. No general concentration theorem for either enlarged family has been established here.

The useful surviving direction is a coefficient-sensitive construction: a sparse support with controlled signed matching sums, a genuine transferred differential after elimination, or a representation-theoretic description retaining the full odd multiplication maps. The two obstructions above prevent substituting independent matrix entries or ordinary hard Lefschetz for those correlated maps.
