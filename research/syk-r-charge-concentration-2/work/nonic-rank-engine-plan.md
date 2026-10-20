# Exact rank engine for the nonic torus wall

Date: 2026-10-20. Author: Lacia research team. Status: completed exact rank and Schur backend, followed by a stopped finite-character batch. The original torus planning sections are retained as historical estimates.

Subsequent update: the full \(T^9\)-invariant family was excluded by the [character obstruction](nonic-wall-character-obstruction.md), and its larger wall probes were stopped. The native [rank engine](nonic-wall-rank-engine.cpp) and [build wrapper](nonic-wall-rank-engine.py) were completed for possible future coefficient families. The [small fixture record](nonic-wall-rank-engine-smoke.json) covers both fields, all three input formats, exact ordered-minor extraction, input hashes, and the allocation gate; the largest checked fixture is \(6\times6\). No full-wall benchmark was run. The proposed \(T^9\) continuation below is historical and must not be restarted without a new family passing the obstruction gate.

## Implemented finite-group reduction

The later finite \(\mathbf F_2^{11}\)-character family supplied an actual successful full-wall computation in character \(329\). Its fixed physical coefficient and literal basis are preserved in [the finite-star manifest](nonic-finite-star-manifest.json). The cross-block \(B\), of size \(15808\times28756\), attained full row rank over \(\mathbf F_{251}\). Native factor retention and [the exact solve](nonic-finite-star-solve.json) produced \(X=B_P^{-1}B_Q\) without a second factorization.

The [partial batch ledger](nonic-finite-wall-certificate.md) now records twelve completed canonical character walls. Other characters revealed a [universal local-degree obstruction](nonic-finite-wall-obstruction.md), excluding this entire coefficient family. All remaining numerical work on it has stopped. The successful character certificates and reusable backend remain valid.

The [Schur engine](nonic-wall-schur-engine.cpp) and [its wrapper](nonic-wall-schur-engine.py) use the actual sparse \(U\times U\) pairing \(D\), reordered by the saved column permutation, and compute

\[
Y=\tfrac12D_{PP}X-D_{PQ},\qquad
S=D_{QQ}+X^TY-Y^TX.
\]

This uses one sparse–dense multiplication and one exact finite-field FFLAS multiplication. It never allocates dense \(D\). The code first verifies \(D^T=-D\), then verifies the final zero diagonal and skew symmetry. The same prime, coefficient, original \(U\) basis, factor hashes, and matrix construction hashes are linked by [the physical provenance record](nonic-finite-star-schur-provenance.json).

The [actual exterior integration check](nonic-wall-schur-exterior-check.py), with [its result](nonic-wall-schur-exterior-check.json), uses a cubic on nine variables and the literal \(84\times84\) alternating wall pairing. It forces a nontrivial column permutation, verifies every reduced entry against direct \(N^TDN\), and obtains physical rank \(80=2\cdot28+24\).

For the nonic character \(329\), the [full Schur certificate](nonic-finite-star-schur-rank.json) gives

\[
\operatorname{rank}S=12948,\qquad
\operatorname{rank}Q_C=2(15808)+12948=44564.
\]

The original-order residual determinant is \(75\), and the selected cross-block determinant is \(202\), so the full physical wall determinant is

\[
202^2\cdot75\equiv108\pmod{251}.
\]

The solve took \(5.782\) seconds; the Schur build and rank took \(19.992\) seconds, including \(0.411\) seconds for the sparse product, \(11.656\) seconds for the exact dense multiplication, and \(4.998\) seconds for the residual rank. The peak resident size was \(2925166592\) bytes, about \(2.724\) GiB. Both \(X\) and the \(12948\times12948\) residual matrix were retained in the unit's temporary directory.

The float sparse accumulation is exact: balanced residues have magnitude at most \(125\), and reduction occurs after at most \(1073\) products. The actual maximum \(D_{PP}\) row degree was only \(72\), so each unreduced accumulator has magnitude at most \(72\cdot125^2+125=1125125<2^{24}\). The dense multiplication uses field-aware FFLAS reduction, not a raw floating-point product.

This proves this one physical character block at the recorded coefficient. It does not by itself establish the required kernel bound over every character. The full-wall runtime here is a measured reduction result; the older dense extrapolation below concerns a different, now excluded torus architecture.

## Decision

The successful \(4916\times2094\) associated-graded probe does not need a new rank engine: its owner obtained rank \(2094\) over \(\mathbf F_{32003}\) in approximately \(0.61\) seconds using Sage. The reported matrix has \(218232\) nonzero entries and uses the shared six-form coefficient seed \(202610213109\). Its coefficient data and maximal-minor certificate belong to [the probe](nonic-torus-quotient-probe.py) and [its record](nonic-torus-quotient-probe.json).

For the proposed \(31623\times31623\) zero-character full wall, first remove verified incoming radical directions, finish the smaller associated-graded blocks, and enumerate the symmetry orbits that the actual coefficient family preserves. A full dense rank is feasible in memory with an in-place backend, but extrapolation from the successful probe suggests roughly a quarter hour rather than a few seconds. A shifted scalar Krylov sequence gives a rigorously one-sided rank certificate with small memory, but it requires roughly \(63000\) sparse matrix applications to approach full rank and is not automatically faster.

No full-wall rank, dependency installation, or second mathematical review was launched for this note.

## Local backend

The following statements were checked against the installed executable, headers, or source on this machine.

| Backend | Availability | Relevant behavior |
| --- | --- | --- |
| SageMath | `/usr/local/bin/sage`, version `10.9`; a tiny finite-field rank call succeeded | Dense \(\mathbf F_{32003}\) matrices use the double backend. Dense primes below \(256\) use the float backend. |
| FFLAS-FFPACK | Homebrew `2.5.0_2` | `FFPACK::Rank` computes an in-place PLUQ factorization. `FFPACK::pRank` is also available. Its dylib links Apple Accelerate. |
| Givaro | Homebrew `4.2.2` | `ModularBalanced<float>` uses four-byte entries and permits primes up to \(8191\); large primes within this range can be much slower than small primes because exact accumulation requires more frequent reduction. |
| FLINT | Homebrew `3.6.0` | `nmod_mat_struct.entries` is `ulong *`, so entries take eight bytes on this machine even when the prime fits in sixteen bits. `nmod_mat_lu` is in place; `nmod_mat_rank` accepts a const matrix and should not be assumed to avoid a copy. |
| LinBox | Bundled Sage headers and `local/lib/liblinbox.0.dylib` exist | The C++ rank interface has a Wiedemann method. The inspected implementation uses probabilistic trace checks; its returned rank alone is not the deterministic certificate specified below. |

In particular, Sage's sparse `rank(algorithm="linbox")` is not a request for Wiedemann. The installed `matrix_modn_sparse.pyx` constructs a LinBox sparse matrix and calls `GaussDomain::InPlaceLinearPivoting`. Fill during elimination can defeat an initially small sparse representation.

The inspected local source locations are:

* `/var/tmp/sage-10.9-current/local/lib/python3.14/site-packages/sage/matrix/matrix_modn_dense_float.pyx`
* `/var/tmp/sage-10.9-current/local/lib/python3.14/site-packages/sage/matrix/matrix_modn_dense_double.pyx`
* `/var/tmp/sage-10.9-current/local/lib/python3.14/site-packages/sage/matrix/matrix_modn_sparse.pyx`
* `/var/tmp/sage-10.9-current/local/include/linbox/solutions/rank.inl`
* `/opt/homebrew/opt/fflas-ffpack/include/fflas-ffpack/ffpack/ffpack.inl`
* `/opt/homebrew/opt/givaro/include/givaro/modular-balanced-float.h`
* `/opt/homebrew/opt/flint/include/flint/nmod_types.h`

For reproducible invocation, continue using `uv run --no-project sage -python <script.py>`. A standalone C++ FFPACK implementation can obtain flags from `/opt/homebrew/opt/fflas-ffpack/bin/fflas-ffpack-config`. No standalone C++ build was tested in this support task.

## Memory and time

At \(n=31623\), \(n^2=1000014129\). The entry array alone occupies:

| Entry type | Byte count | GiB |
| --- | ---: | ---: |
| Packed unsigned sixteen-bit storage | 2000028258 | 1.863 |
| Float backend | 4000056516 | 3.725 |
| Double or FLINT limb backend | 8000113032 | 7.451 |

The first row is a storage format, not an available drop-in exact dense elimination backend. A Python list of entries or a dense dictionary is unsuitable at this size. Stream physical entries into one allocated native array. Account separately for the original array, a possible rank copy, factorization workspace, coefficient construction, and other live processes.

An in-place FFPACK double computation preserves the prime \(32003\) and uses one principal \(7.45\)-GiB array before workspace. A fresh prime such as \(251\) permits Sage's float backend or an in-place float FFPACK implementation. Reducing the same integer coefficients modulo another prime is a new exact specialization: a successful minor still proves a characteristic-zero rank lower bound, but success at the earlier prime cannot be transferred without computation.

The observed rectangular probe time gives the crude estimate

\[
0.61\,
\frac{31623^3}{4916\cdot2094^2}
\simeq 895\ {\rm seconds}.
\]

This extrapolation suppresses different rectangular elimination constants, cache effects, modular accumulation, and threading. It is not a measured full-wall runtime or an upper bound. A sensible planning interval is approximately \(15\)–\(25\) minutes for one dense full-wall block, pending an actual bounded backend benchmark and current memory availability. It should not be multiplied by all characters before the orbit census.

## Incoming quotient without fill

Let \(A\in\operatorname{Mat}_{n}(\mathbf F_p)\) be the actual alternating wall pairing matrix, and let \(K\in\operatorname{Mat}_{n\times k}(\mathbf F_p)\) contain independent incoming vectors. Verify

\[
AK=0,\qquad \operatorname{rank}K=k.
\]

Choose a set \(I\) of \(k\) rows such that \(K_I\) is invertible, and put \(J=I^c\). The coordinate subspace spanned by \(e_j\), \(j\in J\), complements \(\operatorname{im}K\). With \(E_J\) the coordinate inclusion, the invertible change of basis \([K,E_J]\) gives

\[
[K,E_J]^T A[K,E_J]
=
\begin{pmatrix}
0&0\\
0&A_{J,J}
\end{pmatrix}.
\]

Consequently

\[
\operatorname{rank}A=\operatorname{rank}A_{J,J}.
\]

There is no Schur complement and no dense quotient basis. A matrix-free application of the quotient block simply pads a vector with zeros on \(I\), applies \(A\), and restricts the result to \(J\).

This principal-submatrix argument applies to an alternating block, in particular the zero-character block. A block pairing two different opposite characters needs the analogous independent removal of verified left and right kernel directions; its row and column pivot sets need not coincide.

For the proposed \(T^9\) zero-character block, the incoming-domain dimension is expected to be

\[
12+1+\binom52=23,
\]

from the twelve opposite local weight pairs, one spectator pair, and five zero-weight coordinates. This count must be tied to the current character census, and the actual incoming map must have rank \(23\), before removing all \(23\) directions. If these conditions hold, the quotient block has even dimension \(31600\).

## Exact scalar certificate

Let \(A_0\) denote the principal quotient block. Choose an invertible diagonal matrix \(D\), put \(B=DA_0\), and choose vectors \(u,v\). All entries, the prime, and the random seed are fixed before generating the certificate. Diagonal multiplication preserves rank and sparse matrix application cost. It may improve the observed Krylov degree, but that improvement is not required for validity.

Use the shifted scalar sequence

\[
s_t=u^TB^{t+1}v,\qquad t=0,1,\ldots.
\]

For every \(m\), its Hankel matrix satisfies

\[
H_m=(s_{i+j})_{0\le i,j<m}
=
\begin{pmatrix}
u^T\\u^TB\\\vdots\\u^TB^{m-1}
\end{pmatrix}
B
\begin{pmatrix}
v&Bv&\cdots&B^{m-1}v
\end{pmatrix}.
\]

Thus

\[
\operatorname{rank}H_m\le\operatorname{rank}B
=\operatorname{rank}A_0
=\operatorname{rank}A.
\]

An exactly verified nonzero Hankel determinant therefore proves a rank lower bound. The initial extra factor \(B\) matters: an unshifted Hankel matrix can count one zero-eigenvalue direction that contributes nothing to \(\operatorname{rank}B\).

There is also a direct finite-prefix Berlekamp–Massey certificate. Write \(r=\operatorname{rank}B\). The vector \(Bv\) lies in the \(B\)-invariant space \(\operatorname{im}B\) of dimension \(r\). The characteristic polynomial of the restricted operator supplies a recurrence of order at most \(r\) for the whole shifted sequence, hence for every finite prefix. The exact minimum recurrence length \(L\) returned by a correctly implemented Berlekamp–Massey algorithm therefore satisfies

\[
L\le r.
\]

Accordingly, exact Berlekamp–Massey on \(2m\) generated terms with output \(L\ge m\) proves \(\operatorname{rank}A\ge m\). The lower-bound implication has no random-success assumption. Randomness only influences whether the chosen projection obtains a useful \(L\). A recurrence polynomial of degree \(m\) without its minimum-length justification is not enough: unnecessarily high-degree recurrences always exist.

Preserve the algorithm's minimum recurrence span \(L\), including any transient contribution. It need not equal the degree of a connection polynomial after trailing zero coefficients are trimmed. When exactly \(2m\) terms have minimum span \(m\), the leading \(m\times m\) Hankel matrix above is nonsingular; the exact minimum-span verifier is the simpler implementation contract.

Store the physical coefficient list and basis order, the matrix-entry digest, \(p,D,u,v\), every sequence term, and the exact Berlekamp–Massey output with its minimum-length algorithm or discrepancy transcript. A verifier regenerates the same physical signed matrix applications and reruns exact Berlekamp–Massey. Merely saving the scalar terms and a claimed rank does not connect the certificate to the physical wall matrix.

One scalar run costs approximately \(2m\) sparse matrix applications plus \(O(m^2)\) field operations for classical Berlekamp–Massey. Its resident memory can be \(O(\operatorname{nnz}(A)+n+m)\). At \(m\approx31600\), the approximately \(63200\) applications can dominate: with one million nonzero entries this is approximately \(6.3\times10^{10}\) multiply-add contributions. An unoptimized Python loop is unsuitable. The finite-field sparse matvec and polynomial arithmetic need native implementations before this route can be called competitive with dense FFPACK.

Block Wiedemann can process several Krylov vectors together and shorten the sequential iteration count. A block Hankel matrix still factors through \(B\), so any exact block-Hankel rank is a valid lower bound. Its extraction and verification are more involved; do not substitute a Monte Carlo rank estimate from an existing solver for this certificate.

## Structural reduction before the engine

For four odd cubic generators, \(J^5=0\). With \(C\in J\), the physical wall pairing vanishes on \((J^2)^{11}\times(J^2)^{11}\), so this source subspace is isotropic.

Suppose actual physical source vectors \(x_1,\ldots,x_r\in(J^2)^{11}\) and physical vectors \(y_1,\ldots,y_r\) have a nonsingular pairing matrix \(M=(Q_C(x_i,y_j))\). Their \(2r\)-dimensional span has pairing matrix

\[
H=
\begin{pmatrix}
0&M\\-M^T&N
\end{pmatrix},
\]

which is invertible because \(M\) is invertible. This furnishes an immediate rank contribution \(2r\). After completing these vectors to a basis, an exact Schur complement reduces the remaining rank question:

\[
\operatorname{rank}
\begin{pmatrix}
H&F\\-F^T&G
\end{pmatrix}
=2r+\operatorname{rank}\bigl(G+F^TH^{-1}F\bigr).
\]

The existing associated-graded \(2094\)-column certificate suggests a possible \(4188\)-direction removal, but this requires its actual physical lifts and a corresponding physical opposite minor. The associated-graded rank result alone is not being declared such a full-wall certificate here. This reduction is useful only after the structural route supplies those data; its Schur complement can fill densely.

For any character block, a cohomology allowance \(b_\lambda\) and verified incoming rank \(k_\lambda\) require only the lower bound

\[
\operatorname{rank}A_\lambda\ge n_\lambda-k_\lambda-b_\lambda.
\]

Track the character multiplicities and all allowances globally. For illustration, assigning the entire even allowance \(454\) to the \(31623\)-dimensional zero-character block with incoming rank \(23\) gives target rank \(31146\). This is conditional on every other block having the assigned smaller allowance, not an established budget. Reducing the scalar Krylov target from \(31600\) to \(31146\) saves only about \(1.4\%\) of its applications; structural dimension reduction and orbit reduction offer much larger potential gains.

## Historical continuation

The original plan was to continue associated-graded probes, retain their actual shared coefficients and physical lifts, and count the full-wall character orbits under transformations preserving the coefficient family. The excluded torus and finite-character families require no more such calculations. For a future family, separate successful coefficient specializations can establish separate nonempty rank opens whose intersection is nonempty in the same irreducible coefficient parameter space. The specializations need not be identical across orbits, provided that they genuinely belong to that same family and the symmetry transport is proved.

A replacement family must first pass the structural obstruction gates. The completed in-place FFPACK and physical star/Schur implementations are then available when the largest block fits in memory. The shifted-Krylov discussion above remains a possible alternative when its measured sparse application cost justifies the longer sequence; it is not an active calculation.
