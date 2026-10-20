# Undecic pilot 050 B result

The first physical undecic pilot cross block has independently certified rank

\[
\operatorname{rank}_{\mathbb F_{251}} B=14220,
\qquad
B\in\mathbb F_{251}^{14220\times27365}.
\]

Its left nullity is zero and its right nullity is 13145. This result concerns B only; no undecic X, D, S, residual rank, or full wall rank is certified here.

## Certificate

The fixed parameters are orbit type `050`, ambient dimension 35, source degree 12, coefficient degree 11, coordinate 1 (zero based), prime 251, and seed `202610200351211251`. The literal preparation and physical constructor were each run once. B contains 1,068,395 nonzero triplets in 10,683,950 bytes.

The safe factorization produced a rank-14220 candidate. The separately implemented full rectangular checker then verified **all 389,130,300 entries** of `B[row_order,column_order]=L*U`, with zero residual entries. It checked the complete permutations, integral balanced factor entries, every nonzero U pivot, and the ordered pivot-minor determinant, which is 2. Its canonical integer dot bound was 888,750,000, below \(2^{53}\); the checker uses direct binary64 arithmetic without FFLAS or FFPACK.

| Retained record | SHA256 |
| --- | --- |
| [Final acceptance certificate](undecic-pilot-050-B-certificate.json) | `6b1229a1e99f6fdfb036ca99f084ee8f65cee0e53e939fe8e5b6ab71775d4374` |
| [Complete native identity check](undecic-pilot-050-B-factor-identity.json) | `4d0c2d7693cc4a83eda71346da9bd991add83d702a721a8049c1667bb921eedc` |
| [Supervised check stage](undecic-pilot-050-B-check-stage.json) | `655b386ca31fa805c9820423066b4e8fb51a3af09d9c8eb9e626370153b59afc` |
| Physical B triplets | `95031647cda41b9169002d1005e406728bdf01e5cb8073e0b7a0f4c97f061450` |
| Retained float32 factor | `5a019ff6579bdde15c3967ec82ec66d467200f69b488c511f5ae46cf353bb8b9` |

The complete residual stream is empty, with SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Raw matrices, the factor, and explicit permutation arrays remain under the unit's `tmp/undecic-pilot-050` prefix; the acceptance certificate binds their paths and hashes to the literal coefficient, bases, preparation, constructor, safe factorization, and checker source and executable.

## Resource

The full identity check completed in approximately 55.22 seconds with native peak resident memory 1,726,611,456 bytes. It retained the 300-second stage limit, 8-GiB process cap, 3-GiB single-array cap, and one-heavy-job rule. The durable wrapper adopted the existing candidate; it did not rerun the factorization or the check.

The next undecic phase still requires separate authorization and independent physical kernel, Schur identity, and residual-rank certificates.
