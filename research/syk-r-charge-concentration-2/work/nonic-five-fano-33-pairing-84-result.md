# Structural zero in the nonic common-space pairing

Date: 2026-10-20. Author: Lacia research team.

Status: completed negative source gate. The literal \(84\times84\) common-space pairing is **identically zero**, before any coefficient choice or rank elimination. All source artifacts and the single deterministic coefficient assignment are retained. No resampling, rank attempt, or factor check was run after this negative result.

## Exact result

Use the old family \(H_2=\langle(1,1,1,1,0),(0,0,0,0,3)\rangle\) and extra direction \(w=(0,1,1,1,0)\) from the [common-kernel census](nonic-five-fano-33-h2-kernel-census.md). The selected quotient characters are

\[
\chi=(2,0,0,0,1),\qquad
\psi=(3,0,0,0,1)\equiv\chi+w\pmod{H_2}.
\]

The [left basis](nonic-five-fano-33-pairing-84-basis-a.json) and [right basis](nonic-five-fano-33-pairing-84-basis-b.json) each contain the complete \(84\)-element monomial basis of the corresponding common space \(A_\chi,A_\psi\). These are common kernels of the entire old coefficient family, not asserted to be complete kernels of an actual old coefficient.

For every one of the \(84^2=7056\) pairs of recorded supports,

\[
S\cap T\ne\varnothing.
\]

Consequently the literal physical pairing satisfies

\[
T_D(e_S,e_T)=\operatorname{top}(e_S\wedge D\wedge e_T)=0
\]

for every allowed \(D\), and indeed for every degree-nine form \(D\). The [physical entry table](nonic-five-fano-33-pairing-84-entry.json) has **zero structurally nonzero entries**. There are no coefficient-sharing cancellations to analyze: every entry vanishes directly by support overlap.

Thus

\[
\boxed{\operatorname{rank}T_D=0.}
\]

This is a structural statement, stronger than rank zero at the sampled coefficient. There is no positive-order nonzero minor. The negative-source stop condition applied before Gaussian elimination, so no candidate rank or factorization certificate was generated.

## Construction

The [constructor](nonic-five-fano-33-pairing-84.py) filters local complement subsets by the required old character. A memoized suffix count retains only paths reaching total complement degree \(21\) whose complement contains no degree-nine coefficient of charge in \(H_2\). It then emits only the surviving common supports. No full \(354\,817\,320\)-element wall basis is enumerated.

Each basis record retains the four old-character contributions, local charge-filtered counts, and suffix-DP state counts. The physical coordinate order is the four full blocks labelled \(1,\ldots,7\), followed by the partial block labelled \(3,4,5,6,7\). A basis vector uses its support in increasing coordinate order.

The constructor also emits all \(6893\) perturbation monomials of old charge in \(w+H_2\), using degree-pruned, charge-filtered local enumeration. The [coefficient record](nonic-five-fano-33-pairing-84-coefficient.json) fixes the single assignment over \(\mathbb F_{251}\):

```text
seed = SYK-R/q9/n33/H2/w584/common84/2026-10-20/v1
value(mask) =
    int.from_bytes(SHA256(seed_ascii + b":" + mask.to_bytes(8,"little")), "big")
    mod 251
```

The SHA256 expression denotes the complete digest. Zero coefficient values are retained. The assignment was not changed after construction and has not been resampled.

For a disjoint pair the prescribed table convention would be the sign of \(e_S\wedge e_U\wedge e_T\), with \(U\) the complementary coefficient support, multiplied by its coefficient index. In the present table every pair already intersects, so every signed index is zero. The [evaluated matrix](nonic-five-fano-33-pairing-84-matrix.json) is correspondingly zero.

The [frozen manifest](nonic-five-fano-33-pairing-84-manifest.json) binds the constructor, both bases, all coefficient assignments, the physical table, the evaluated matrix, and the two predecessor records. Its SHA256 is

```text
eeb033e5b3d447d30e0482f41075fe203ec9655aef8de3e9547cb3157f1eb436
```

It explicitly records that no rank had been computed when it was written.

## Scope

The full-block stabilizer fixing label \(1\) transports \(\{2,3\}\) to \(\{4,5\}\) or \(\{6,7\}\), while preserving the old family and the new coefficient coset. Hence the structural zero also holds for the other two pairs in this same partial-type-\(1\) orbit. The six partial-type-\(4\) pairs form a different orbit and have not been evaluated here.

This closes the proposed common-to-common first-order gate for the three selected pair types. It does **not** imply that the first-order form on the full actual old kernels is zero. A common vector may pair with a vector in \(K(C_0)/A\), and higher-order Schur terms may act through an old nonsingular complement. Those mechanisms remain unresolved. The calculation supplies no actual old-kernel completeness, global wall bound, or new RC dimension.

## Resource record

The sole executed stage was `prepare`. It took \(0.042\) seconds and approximately \(30.1\) MB peak resident memory. The six new source JSON files total \(300\,783\) bytes. Including the constructor and this note, the complete new artifact set is far below the authorized \(10\) MiB limit. No FFLAS, old factor, full wall basis, dependency installation, or numerical rank routine was used.
