# Exact rank of the repaired fixed child

The [final certificate](nonic-pluq-safe-child-certificate.json) proves that the unchanged \(8901\times8901\) child over \(\mathbb F_{251}\) has exact rank \(7986\) and nullity \(915\). The repaired factor satisfies every entry of the factorization identity, and the triangular structure supplies both rank bounds. This result covers only the fixed child; the full \(B\) and all \(16\) shared orbit results remain on hold.

## Repair

Following the [overlapping-copy localization](nonic-pluq-overlap-result.md), the [factor engine](nonic-pluq-safe-st-engine.cpp) uses the uniquely named local recursion `FFPACK::_PLUQ_nonic_safe_st` and [overlap-safe S/T matrix moves](nonic-pluq-safe-st.inl). The four recursive call sites, basecase threshold \(256\), compiled FFLAS arithmetic, and permutation-index algebra are preserved.

The [preparation manifest](nonic-pluq-safe-child-manifest.json) fixes the original input and saved child snapshot. The active input matches that snapshot both entrywise and by hash, with the original stride \(17802\); padding remains unchanged. All \(349\) entered recursive calls complete. The safe S and T paths each execute \(87\) times. The [candidate factor record](nonic-pluq-safe-child-factor.json) retains the new factor and permutations without itself asserting a certified rank.

## Exact rank argument

The independent [residual checker](nonic-pluq-safe-st-residual-engine.cpp) verifies the complete identity
\[
A[p,q]=LU,\qquad
L\in\mathbb F_{251}^{8901\times7986},\qquad
U\in\mathbb F_{251}^{7986\times8901}.
\]
Its [residual certificate](nonic-pluq-safe-child-residual.json) checks all \(8901^2=79227801\) entries and finds zero mismatches. It also verifies bijective row and column permutations, finite integral balanced input and factor entries, a unit lower-trapezoidal \(L\), an upper-trapezoidal \(U\), and all \(7986\) nonzero leading U diagonal entries.

The identity gives \(\operatorname{rank}A\le7986\). The leading \(7986\times7986\) blocks of \(L\) and \(U\) are invertible, giving the reverse inequality. The resulting ordered pivot minor has determinant \(172\pmod{251}\).

The checker uses direct binary64 `cblas_dgemm` on canonical integer residues, followed by integer reduction modulo \(251\). Every dot product is bounded by \(556312500<2^{53}\); all product entries are checked to be finite integers within the bound. It uses neither FFLAS nor FFPACK, performs no rank elimination, and checks the whole matrix. This is an exact identity-and-structure certificate, not a probabilistic probe result.

## Artifact

The [parent wrapper](nonic-pluq-safe-child.py), two native engines, and local PLUQ source are frozen and hashed in the manifest. The input is the same snapshot used for the failed trace; the new factor has a different hash.

| Fixed artifact | SHA256 |
| --- | --- |
| Final certificate | `f70904eec9df145cae7fae2038f491725a8cc3a002c838d46a0e6e873406fca8` |
| Preparation manifest | `e21af8186dee0543170f37371beaf53d15e73087d0edc09fbd6affa2025d0c2e` |
| Candidate factor record | `58ba28e838444ca38edd16f8595c28de959465710ed955ff93f00dfa461161b7` |
| Complete residual certificate | `4a0f9498fea5fab68101e32e405bd4a7888f87df8b6950cebec0d648111fc341` |
| Unchanged active input | `386c9e2ef360ccdf1c6707aefea1d6d387a06b24c7498436281078097ed7392b` |
| New packed factor | `9aafc50b5848b4f5b8291465a054cfdf0aa268ce71f75039fe655390eb7ab51f` |

The factor stage took \(3.522\) s and the independent check \(6.306\) s; the combined run took \(9.993\) s. Peak resident storage was \(1329643520\) bytes, approximately \(1.330\) GB. Original evidence and earlier closed notes remain unchanged. This fixed-child repair and certificate remain pending independent review; no full-\(B\) or orbit restoration follows from this batch.
