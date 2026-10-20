# Nonic physical base probe

Status: the bounded batch is complete. It gives exact ranks for 29 canonical small weight blocks of one physical coupled nine-form, with matrix dimensions at most 127. It is not a full-wall certificate.

## Coefficient

The [coefficient record](nonic-wall-coefficient.json) preserves one actual form

$$
C=\sum_{i=1}^{4}\phi_i b_i
$$

over \(\mathbb F_{32003}\). Each \(b_i\) uses the complete 1635-dimensional invariant degree-six space for the earlier \(T^9\) grading. Seed \(2026102131091635\) determines the coefficients. After combining equal supports, \(C\) has 10944 nonzero degree-nine monomials. Every tested block uses this same coefficient record, whose SHA256 is `7a2907de196a2f5c45074281b2be97231a5defb5a80752a306e2c53d5932ae63`.

The [constructor](nonic-wall-probe.py) builds literal exterior multiplication matrices. Each block record preserves its source and target monomial bases, sparse matrix digest, kernel basis, pivot minor, and determinant.

## Result

The first [five-dimensional block](nonic-wall-five-probe.json), of local type \((L,L,D,D)\) with zero spectator weight, has rank \(4\). Its recorded nonzero minor has determinant \(23675\) modulo \(32003\). In its recorded source basis, the normalized kernel vector is

$$
(1,\ 22907,\ 3422,\ 20971,\ 19616).
$$

The [batch record](nonic-wall-base-batch.json) reuses this rank and adds 28 new canonical blocks. All 29 ranks match the cyclic Frobenius lower bound case by case. The six canonical types with nonzero cohomology are:

| Local type | Spectator type | Source dimension | Rank | Character orbit size |
| --- | --- | ---: | ---: | ---: |
| \(0,D,D,D\) | Nonzero | 5 | 4 | 1728 |
| \(L,L,L,D\) | Nonzero | 5 | 4 | 10368 |
| \(L,L,D,D\) | Zero | 5 | 4 | 7776 |
| \(L,L,L,L\) | Zero | 35 | 34 | 1296 |
| \(0,L,L,D\) | Nonzero | 37 | 36 | 5184 |
| \(0,L,D,D\) | Zero | 37 | 36 | 2592 |

Here \(L\) denotes the earlier long local weight and \(D\) the double-short weight. Each listed canonical block has one-dimensional cohomology. The other 23 tested canonical blocks have zero cohomology. All these small blocks have zero-dimensional incoming degree-two source; the stored check that the two differentials compose to zero is therefore vacuous in this batch.

Transporting the resulting nonempty rank-open conditions through the weight symmetries gives generic cohomology dimension exactly \(28944\) on the union of the tested character-type orbits, using the matching cyclic Frobenius lower bound. This is a generic statement in the common coefficient space: the batch did not rank every signed character at the stored coefficient. Intersecting finitely many transported nonempty opens justifies the simultaneous generic statement.

## Consequence

The \(T^9\)-invariant coupled family cannot provide the requested full-wall vanishing. The exact small-block probe attains the known structural defect on all tested types, providing physical kernel representatives that can be used to study symmetry-breaking perturbations. The remaining canonical blocks were not ranked. The full cyclic lower bound also includes an additional \(264\) dimensions from the larger 1129- and 1329-dimensional types, for a total lower bound of \(29208\).

The bounded batch took about \(1.31\) seconds after the first five-dimensional computation. No unchanged rank calculation was repeated.
