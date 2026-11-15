# Nonvanishing rank certificates for quartic annihilators

Date: 2026-11-15. The entry was reread in full. Status: exact certificates prove generic compressed corank one and genuine simple critical zeros for two actual \(N=26\) stabilizer families. A block-sum argument extends one family to arbitrarily large target sizes. These are existence and stratum results, not a proof of the central-density assertion for every critical state.

## Result

For each of the following quartic-flat positive-parity stabilizer states, the complete real quartic annihilator contains a Hamiltonian with a simple zero at that state:

* The extended Golay \(24\)-Majorana state with a final parity pair.
* The nonproduct self-dual \([26,13,6]\) code state defined in [full quartic critical geometry](full-quartic-critical.md).

For a specified stabilizing octad in each case, the corresponding octad-sector compressed annihilator has generic corank exactly one. The same is true of the full annihilator on positive parity. Thus the earlier conditional Hessian bounds, respectively \(4000\) and \(5096\), apply to actual nonempty simple-zero strata.

The Golay construction also gives a simple-zero annihilator and generic compressed corank one for the direct-sum Golay code with a final pair at every

\[
N=24m+2,\qquad m\geq1.
\tag{1}
\]

The finite certificates use integer coefficients and modular rank, rather than small floating-point eigenvalues.

Hamiltonians and gap bounds in this note use the unnormalized sum \(\sum_AJ_AQ_A\). Dividing by \(\sqrt{\binom N4}\) gives the problem's normalization and preserves every zero, rank, and criticality assertion.

## Exact finite-dimensional representation

The calculation is preserved in [stabilizer-compression-rank.py](stabilizer-compression-rank.py). At \(N=26\), choose thirteen independent commuting Hermitian Pauli stabilizers \(S_i\) for the relevant self-dual code, with the full parity word first and the selected octad second. Their prescribed \(+1\) joint eigenstate is \(\psi\).

The script constructs commuting Hermitian Pauli destabilizers \(D_i\) satisfying

\[
D_iS_j=(-1)^{\delta_{ij}}S_jD_i.
\]

The basis vectors \(D^\chi\psi\), \(\chi\in\mathbb F_2^{13}\), are orthonormal. Positive parity and positive selected-octad eigenvalue fix the first two character bits to zero, leaving \(2^{11}=2048\) basis vectors.

For a quartic \(Q_A\), write

\[
Q_A=i^\nu D^\alpha S^\beta.
\]

Its exact action in this basis is

\[
Q_A(D^\chi\psi)
=i^\nu(-1)^{\beta\cdot\chi}D^{\chi+\alpha}\psi.
\tag{2}
\]

Every matrix entry belongs to \(\mathbb Z[i]\). The code and destabilizer construction, the scalar phases, and the commutation identities are checked by integer bit operations.

The selected annihilator generators are

\[
K_{d,A}=Q_A(I-S_d),
\qquad |d|=8,\quad A\subset d,\quad |A|=4.
\tag{3}
\]

Each is an actual real linear combination of two quartics and annihilates \(\psi\). Only generators commuting with the selected octad are retained. On the character \(\chi\), (2) is multiplied by \(1-(-1)^{\chi(d)}\). The matrix therefore has an exactly zero first row and column, rather than a numerically small eigenvalue.

## Modular certificate

Reduce \(\mathbb Z[i]\) to \(\mathbb F_{257}\) by sending \(i\) to \(16\), since \(16^2=-1\bmod257\). A nonzero reduced minor is a nonzero Gaussian-integer minor and hence a nonzero complex minor.

The executed results are:

| Code | Selected octad | Number of integer generators | Distinct quartic coefficients | Matrix dimension | Rank over \(\mathbb F_{257}\) |
| --- | --- | ---: | ---: | ---: | ---: |
| Golay plus pair | \(0x1f25\) | 256 | 493 | 2048 | 2047 |
| Nonproduct \([26,13,6]\) | \(0x6c3a\) | 256 | 489 | 2048 | 2047 |

Both matrices have an exact zero first row and column. Thus their complementary \(2047\times2047\) minor is nonzero, and their complex corank is exactly one.

The complete integer generator lists, coefficient vectors, stabilizer choices, and rank outputs are stored in:

* [Golay compression certificate](golay-compression-certificate.json).
* [Nonproduct compression certificate](nonproduct-compression-certificate.json).

The initial executions used:

    uv run --with numpy --with python-flint python research/syk-sine2-universality/work/stabilizer-compression-rank.py --code golay --count 256 --output research/syk-sine2-universality/work/golay-compression-certificate.json
    uv run --with numpy --with python-flint python research/syk-sine2-universality/work/stabilizer-compression-rank.py --code nonproduct --count 256 --output research/syk-sine2-universality/work/nonproduct-compression-certificate.json

Their finite-field rank computations took approximately \(1.7\) and \(1.4\) seconds, respectively, using python-flint \(0.9.0\). The saved generator lists are authoritative; the seed is not needed to reproduce them. The script also accepts a saved certificate directly:

    uv run --with numpy --with python-flint python research/syk-sine2-universality/work/stabilizer-compression-rank.py --certificate <certificate.json>

## Explicit completion to a globally simple zero

Let \(H_0\) be one of the certified integer Hamiltonians, and \(S\) its selected octad. It commutes with \(S\), and its \(S=+1\) block has precisely the single zero \(\psi\). Split the octad support into tetrads \(A,B\), and write

\[
Q_AS=\varepsilon Q_B,\qquad \varepsilon\in\{-1,1\}.
\]

Then

\[
K=Q_A-\varepsilon Q_B=Q_A(I-S)
\]

is quartic, vanishes on the positive octad sector, and is \(2Q_A\) on the negative sector. If \(L\) is the sum of absolute values of the coefficients of \(H_0\), then \(\|H_0\|\leq L\). For the integer \(t=L+1\), set

\[
H_*=H_0+tK.
\tag{4}
\]

The positive octad block is unchanged. On the negative block, the smallest singular value is at least

\[
2t-L=L+2>0.
\tag{5}
\]

Hence \(H_*\) has exactly one zero on the full positive-parity space, with eigenvector \(\psi\).

The explicit completions are:

| Code | \(L\) | \(t\) | \(A\) | \(B\) | \(\varepsilon\) | Negative-sector gap lower bound |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| Golay plus pair | 1956 | 1957 | \(0x125\) | \(0x1e00\) | \(-1\) | 1958 |
| Nonproduct | 2088 | 2089 | \(0x3a\) | \(0x6c00\) | \(+1\) | 2090 |

Their final integer quartic coefficients are saved in [Golay simple-zero witness](golay-simple-zero-witness.json) and [nonproduct simple-zero witness](nonproduct-simple-zero-witness.json). Equation (5) proves full simplicity without a second large matrix rank computation.

Since the code has no weight-four word, \(\psi\) is quartic-flat. Thus the simple zero is a critical eigenvalue of the complete quartic coefficient family, not merely of the annihilator subspace. The known real tangent ranks give Hessian rank at least \(4000\) and \(5096\), respectively. These are locally integrable critical points.

## Generic rank, not only one coefficient vector

Fix either state \(\psi\). Every member of its complete quartic annihilator kills \(\psi\), so the compressed rank can never exceed \(2047\), and the full positive-parity rank can never exceed \(4095\).

The certified compressed minor is a polynomial in the real annihilator coefficients and is not identically zero. Its nonvanishing set is Zariski open and dense. The completion (4) likewise makes the determinant on \(\psi^\perp\) nonzero, proving a nonempty Zariski-open full simple-zero set.

Consequently generic compressed corank one and generic full corank one both hold for these actual stabilizer annihilators. This establishes the previously missing nonvanishing-minor step for these two code states. It does not prove the same statement for an arbitrary self-dual code.

The assertion transports to their positive-parity stabilizer-sign variants under even Pauli conjugation, and to their Spin orbits. Those conjugations preserve the real quartic coefficient space.

## Arbitrarily large Golay block family

Every quartic appearing in the Golay certificate and its completion is supported on the first twenty-four Majoranas. The positive-parity \(N=26\) space, with the final pair parity locked to the first block, is naturally isomorphic to the full \(24\)-Majorana spinor space. Therefore \(H_*\) defines a \(24\)-Majorana quartic Hamiltonian \(h\) with a unique zero on its full spinor space.

Take \(m\) disjoint copies of this block and append a final parity pair. Let

\[
H(w)=\sum_{j=1}^m w_jh_j.
\tag{6}
\]

Even operators on disjoint blocks commute and act as ordinary tensor factors. Every eigenvalue of (6) is a sum \(\sum_jw_j\lambda_{a_j}\), where the \(\lambda_a\) are the finitely many eigenvalues of \(h\). Except for the tuple of unique zero eigenvalues, its coefficient vector \((\lambda_{a_1},\ldots,\lambda_{a_m})\) is nonzero. Avoiding a finite union of proper real hyperplanes in \(w\)-space makes every such sum nonzero.

Thus (6) has a unique zero on the full \(24m\)-Majorana space, carried by the product of the block zero states. Choose the final pair parity to make the total state positive. Its direct-sum stabilizer code is quartic-flat, and the positive-parity \(N=24m+2\) Hamiltonian has a genuine simple critical zero.

The same argument can simultaneously avoid additional zero sums in the selected-octad compression of the first block. That compressed first block has only its prescribed zero, by the certificate. Hence its full-model octad compression also has corank one for a suitable generic \(w\).

It follows by polynomial nonvanishing that the complete quartic annihilator of this product-code state has generic full and selected-octad compressed corank one at every size (1). This is an existence theorem for an unbounded sequence of actual model sizes, rather than a product-state exclusion or an assumed simple-zero hypothesis.

## Scope and next step

The certificates remove the existence and generic-corank caveats for these two \(N=26\) families and the repeated Golay block family. They do not bound the generic compressed kernel for every quartic-flat stabilizer state, much less every nonstabilizer critical eigenstate. They also do not control how local density constants behave near multiple zero eigenvalues.

The later [RM32 rank lift](rm32-rank-lift.md) adds a certified thirty-two-Majorana block. Combining it with the Golay block extends the specified simple-critical family to every target \(N=8k+2\) with \(k\ge6\), while leaving the arbitrary-state and multiple-zero gaps intact.

A complementary combinatorial route, [annihilator peeling](annihilator-peeling.md), gives a hierarchy-plus-real-triangle sufficient condition for a nonvanishing compressed minor. Its application to an arbitrary code requires proving that the requisite sequence and terminal phase occur. The exact finite certificates here establish actual instances without assuming that general condition.
