# Literal old character 91 result

**Validation hold.** Numerical rank conclusions in this record are provisional following the [exact factorization inconsistency](nonic-mixed-101-minor-diagnostic-result.md) in the shared backend. The historical values are preserved; the [current ledger](nonic-mixed-grading-ledger.json) suspends their acceptance pending diagnosis and repair. This does not assert that every reported value is false.

The physical degree-eleven wall at old character \(91=(3,3,1,0,0)\) is invertible at the unchanged stored coefficient \(C_0\) modulo \(251\). Its [Schur certificate](nonic-mixed-chi91-schur.json) gives

$$
\operatorname{rank}A_{91}=2(16078)+11430=43586=\dim A_{91},
\qquad \det A_{91}=205\pmod{251}.
$$

This is a new literal old-\(210\) character, with no incoming degree-two vector. It is not a recomputation of the canonical old-\(210\) representative \(73\). The conclusion remains pending independent review.

## Construction

The [preparation manifest](nonic-mixed-chi91-manifest.json) fixes the original coordinate charges, literal character \(91\), increasing support-mask order within each piece, and star coordinate \(21\), of charge \(256\). The source has dimension \(43586\), split into \(W\) of dimension \(16078\) and \(U\) of dimension \(27508\). The coefficient has seed `202610213111485251` and binary SHA256 `df746488c9986775810838124fcd1e12f62af8c24367385db81d797b13c94961`; it was not resampled.

In the physical \(W\)-then-\(U\) basis,

$$
A_{91}=
\begin{pmatrix}
0&B\\
-B^T&F
\end{pmatrix}.
$$

The [cross-block factor](nonic-mixed-chi91-rank.json) has full row rank \(16078\). The [pivot solve](nonic-mixed-chi91-solve.json) retains \(X=B_P^{-1}B_Q\), and the [literal \(F\) construction](nonic-mixed-chi91-D-construction.json) uses the same coefficient and basis. The resulting alternating Schur matrix has dimension and rank \(11430\), with determinant \(222\pmod{251}\) in its original order and ordered pivot-minor determinant \(29\pmod{251}\).

## Mixed implication

The [whole-family transport table](nonic-mixed-grading-next.json) pairs this literal block with the saved full old-\(211\) block for \((OO,b=1)\), and with the saved old-\(011\) block of raw nullity four for \((11,b=1)\). At perturbation parameter \(t=0\), the first merged wall is invertible; the second has raw nullity four, equal to its incoming dimension. Thus these two mixed orbits have generic \(H^{11}=0\), covering \(216+6=222\) characters.

Each statement is a nonempty rank-open condition in its mixed coefficient family. Transport the entire coefficient, both bases, and exterior signs by one common coordinate permutation to the selected charge-\(1033\) family. Separate transports of the two old blocks are not used.

The remaining \((1O,b=1)\) orbit uses the saved literal old-\(111\) block, whose physical kernel has dimension \(312\), against this invertible \(A_{91}\). Its second-order form requires the full star inverse, including the nonzero \(F\) and Schur block; this note makes no rank claim about that form.

## Artifact

| Retained raw artifact | Shape | SHA256 |
| --- | --- | --- |
| \(X\) | \(16078\times11430\) | `e2126df160e5b4a7757c4781299c1dffa607bbc6123dda5a3dfaac17753c2e0f` |
| \(S\) | \(11430\times11430\) | `357fd6f5f0394ca812c175244c7cb912da94500fe8a56c5ab7d0416f3242eca9` |
| Sparse \(F\) | \(27508\times27508\) | `a86d8d7115f6e8116071125ee08a36c3d02ad1949e2277adfc5f8675f48e182c` |

The cross factor, complete permutations, sparse inputs, and raw arrays remain under `../tmp/`, linked by the stage certificates. Each stage had a 300-second process limit. Cross factorization took \(17.91\) seconds with peak resident memory \(2.52\) GiB; pivot solve took \(7.16\) seconds; the final Schur stage took \(15.55\) seconds with peak \(2.37\) GiB. Every individual dense array was below \(2\) GiB.
