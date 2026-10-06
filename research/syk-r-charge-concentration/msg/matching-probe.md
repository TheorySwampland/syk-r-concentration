# Raw matching obstruction for exterior multiplication

This note concerns \(d_C=C\wedge-\), where \(C\in\Lambda^q\mathbb C^N\), with the full generic coefficient support. It records an elementary sharp obstruction to proving the target ranks by an acyclic matching on the unmodified support graph. The argument is a skew set-pair/Bollobás-type exterior-algebra argument; no novelty claim is made. It does not obstruct sparse specializations, elimination followed by matching, or nonadditive coefficient valuations.

The unit's `ENTRY.md`, `input/README.md`, and complete fixed conjecture were read before deriving the argument. No accepted numerical certificate was replayed. The proof below is self-contained.

## Statement

Fix \(0\le p\le N-q\). The two-term support graph has a source vertex for each \(p\)-subset \(A\subset[N]\), a target vertex for each \((p+q)\)-subset \(B\subset[N]\), and an edge \(A\to B\) exactly when \(A\subset B\). Its coefficient is a sign times \(c_{B\setminus A}\).

A matching is called acyclic when reversing every matched edge leaves a directed acyclic graph. Every such matching has cardinality at most

\[
\binom{N-q}{p}.
\]

The bound is sharp. Moreover, if an acyclic matching is given on the full differential graph, its number of matched edges between degrees \(p\) and \(p+q\) obeys the same bound. Thus a raw algebraic discrete Morse matching cannot provide more pivots in any degree than one decomposable \(q\)-form already supplies.

## Proof

Write the matched pairs as \(A_i\subset B_i\), \(1\le i\le m\). For \(i\ne j\), a cross-incidence \(A_i\subset B_j\) gives a directed path

\[
A_i\longrightarrow B_j\longrightarrow A_j
\]

in the reversed graph. Consequently the directed graph on the pair indices, with an arrow \(i\to j\) for each cross-incidence, is acyclic. Order its indices in reverse topological order. Then

\[
i<j\quad\Longrightarrow\quad A_i\not\subset B_j.
\]

Set \(r=N-q\) and \(D_i=[N]\setminus B_i\), so \(|A_i|=p\), \(|D_i|=r-p\), and

\[
A_i\cap D_i=\varnothing,
\qquad
A_i\cap D_j\ne\varnothing\quad(i<j).
\]

For \(r>0\), choose distinct complex numbers \(t_1,\ldots,t_N\) and vectors

\[
v_j=(1,t_j,\ldots,t_j^{r-1})\in W=\mathbb C^r.
\]

Every \(r\) distinct vectors are independent by the Vandermonde determinant. Define

\[
a_i=\bigwedge_{s\in A_i}v_s\in\Lambda^pW,
\qquad
\delta_i=\bigwedge_{s\in D_i}v_s\in\Lambda^{r-p}W,
\]

using increasing index order in each wedge. Fix a nonzero identification \(\Lambda^rW\cong\mathbb C\). The matrix \(K_{ij}=a_i\wedge\delta_j\) is lower triangular with nonzero diagonal: an intersection forces a repeated vector above the diagonal, whereas diagonal disjointness gives \(r\) distinct vectors. Hence \(K\) has rank \(m\). Since \(K\) factors through the vector space \(\Lambda^pW\),

\[
m\le\dim\Lambda^pW=\binom rp.
\]

If \(r=0\), necessarily \(p=0\), and the support graph has only one source and one target, so the same conclusion holds directly.

For a full differential-graph matching, restrict to its matched edges between these two degrees. Any directed cycle in the restricted two-term graph would already be a directed cycle in the full graph. This gives the asserted degree-by-degree obstruction without assuming that the full matching itself has only two levels.

## Sharpness

Fix a \(q\)-set \(T\). For every \(p\)-set \(A\subset[N]\setminus T\), match \(A\) with \(A\cup T\). There are exactly \(\binom{N-q}{p}\) such pairs. Between their endpoints, cross-incidence is impossible: \(A\subset A'\cup T\) forces \(A\subset A'\), hence \(A=A'\).

These matchings can also be made simultaneously in all degrees: match every subset \(A\) disjoint from \(T\) to \(A\cup T\). A reversed matched edge changes no element outside \(T\). Every remaining upward edge adds at least one element outside \(T\), since adding exactly the \(q\)-set \(T\) would have been a matched edge. Therefore the number of elements outside \(T\) is nondecreasing along every directed edge and strictly increasing along every upward edge. A directed cycle is impossible.

For the decomposable form \(C=e_T\), the same pairs are the nonzero matrix entries and give rank \(\binom{N-q}{p}\). Thus the obstruction is exact both combinatorially and algebraically.

## Consequence for concentration

For \(q\ge3\) and \(N\ge q+3\), degree \(p=1\) lies strictly below the central window and GCW requires rank \(t_1(N,q)=N\). The raw matching bound is only \(N-q\). Hence a generic full-support acyclic matching cannot prove even this first nontrivial GCW injectivity statement, let alone the universal concentration conjecture. At an isolated odd dimension, RC may omit this degree if its residue has zero index.

This is a limitation of the certificate method, not a rank bound for the actual generic wedge matrix. Sparse choices of coefficient support can delete cross-edges and invalidate the full-support hypothesis. Gaussian elimination can also produce rational entries and a different support graph; the lemma does not bound matching after that operation.

## Repeated-coefficient cancellation

The simplest balanced determinant cycle already occurs with three disjoint \(q\)-sets \(A,B,D\), assuming \(N\ge3q\). Order the blocks \(A,B,D\), write \(e_{AB}=e_A\wedge e_B\), and similarly for the other pairs. In the columns \(e_A,e_B,e_D\) and rows \(e_{AB},e_{AD},e_{BD}\), exterior multiplication has the matrix

\[
\begin{pmatrix}
-c_B&c_A&0\\
-c_D&0&c_A\\
0&-c_D&c_B
\end{pmatrix}.
\]

Here \(q\) is odd. The two perfect-matching determinant terms are \(-c_Ac_Bc_D\) and \(+c_Ac_Bc_D\), so they cancel identically. Assigning separate arbitrary weights to the coefficient colors cannot distinguish these two terms: they have the same color exponent vector. Ordinary Hall matching ignores this cancellation.

## Coefficient-aware replacement

For a selected square submatrix, index its rows by \(B_i\) and its columns by \(A_j\). For every supported permutation \(\sigma\), let \(\gamma_\sigma(T)\) count the entries whose difference \(B_i\setminus A_{\sigma(i)}\) equals \(T\), and let \(s_\sigma\in\{1,-1\}\) be the product of the permutation sign and all exterior signs. Then exactly

\[
\det M=\sum_\gamma a_\gamma\prod_T c_T^{\gamma(T)},
\qquad
a_\gamma=\sum_{\sigma:\,\gamma_\sigma=\gamma}s_\sigma.
\]

The determinant is nonzero if and only if some signed color sum \(a_\gamma\) is nonzero. A unique minimum-weight matching for arbitrary color weights \(w_T\) is a sufficient certificate, since its exponent has signed coefficient \(\pm1\). More generally, a uniquely minimum exponent vector is sufficient if its signed color sum is nonzero. The balanced three-cycle above shows why uniqueness of an exponent vector alone is insufficient.

Weights induced separately from the underlying basis vectors cannot help. Indeed, if \(w_T=\sum_{v\in T}x_v\), then every supported permutation has the same total weight:

\[
\sum_i w_{B_i\setminus A_{\sigma(i)}}
=\sum_i\sum_{v\in B_i}x_v
-\sum_j\sum_{v\in A_j}x_v.
\]

Thus all matching exponent vectors have the same underlying vertex-incidence multidegree, and basis-diagonal tropical degenerations do not separate their terms. To go beyond the bound by a leading-term argument one must use genuinely nonadditive coefficient weights, then control the signed sum for every repeated exponent at the extremum.

A further conditional obstruction follows directly from rank. If a color valuation \(w_T\) is realized by the nonzero Plücker coordinates of a decomposable \(q\)-form over a valued field, no minor larger than \(\binom{N-q}{p}\) can have a unique minimum-weight matching. Such a minimum would force that evaluated minor to be nonzero, contradicting the decomposable form's exact rank. This observation does not require, or assert, a converse characterization of such valuations.
