# Exact diagnostic of the retained thirteen-variable zero block

Date: 2026-10-06. Author: Lacia (`generic_obstruction`). Status: the single authorized exact diagnostic is complete and frozen for independent review. The parent authorized one exact rational determinant/kernel diagnostic of the already retained length-three, weight-zero $92\times92$ block from the sole thirteen-variable candidate. This is a new characteristic-zero question about that fixed candidate. No coefficient is changed, no other block is replayed, and no new candidate or full matrix is constructed. The algorithm below was recorded before execution; the retained JSON binds that pre-execution version.

The original complete candidate is `septic-auxiliary13-torus.json`, SHA-256 `20077b2f6eb38770a5ff540fe50a1ff0171fba026c8f7c1a44b847c238beb0f6`. The source and recipe are frozen in `septic-thirteen-fifteen-auxiliary-extension.md`, SHA-256 `5a8cf02b66b378af6c4a365ac52fe7dadfb42f4e4b1bf10ae858d2f51fc70358`. Its other fifty-five block determinants are already nonzero modulo $65521$. This diagnostic imports those recorded results but does not independently certify or replay them.

The diagnostic reads only the selected block for arithmetic. Each recorded entry is the residue of zero or a single signed actual coefficient between $-100$ and $100$. Therefore its unique signed lift in that range is its original integer entry. The implementation additionally reconstructs every entry directly from the retained integer coefficients and the literal inversion sign of the ordered tuple $(I,K,J)$; it verifies equality to that lift. This protects against treating a general modular representative as the original integer matrix.

The exact determinant algorithm is fraction-free Bareiss elimination with row pivoting. At step $k$, after a possible row swap to choose a nonzero pivot $p$, update the trailing entries by

$$
A_{ij}\longleftarrow\frac{pA_{ij}-A_{ik}A_{kj}}{p_{\mathrm{previous}}},
\qquad i,j>k,
$$

starting with previous pivot one. Every division is checked exact using Python integers. The final entry, multiplied by the row-swap sign, is the integer determinant. A column without any possible pivot gives determinant zero. The pivot history and exact result are retained. No reduction modulo a different prime is used.

If and only if the determinant is exactly zero, the same unchanged integer matrix is passed to FLINT's integer nullspace routine. Its returned basis columns are normalized by their integer gcd and leading sign, and every resulting vector is checked by direct integer multiplication against the original matrix. This is an exact kernel of this candidate only. It does not by itself prove an identity for all auxiliary coefficients or a torus obstruction.

The separate script and JSON retain the original artifact binding, diagnostic script and pre-execution note hashes, signed integer entries, pivot history, exact determinant, any exact kernel basis, measured time, and peak process memory. An existing diagnostic JSON causes refusal to repeat the computation. Any positive concentration consequence or claimed symbolic obstruction requires a new complete proof and independent review.

## Exact outcome

The integer determinant is zero, and the exact rational nullity is two. One primitive integer kernel column is the single monomial

$$
\alpha=e_4e_5e_6e_7e_8.
$$

The second retained primitive integer column has ninety-one nonzero entries and zero $\alpha$ coordinate. Both columns were checked by direct integer multiplication against the unchanged reconstructed integer matrix. Their independence is immediate from the $\alpha$ coordinate. The exact dimension of the nullspace is supplied by the integer nullspace routine and must be checked independently before being used as a certified rank statement.

The single execution took $0.137758$ seconds and reported peak process memory $35209216$ bytes; its complete JSON is $45850$ bytes. These are measurements of this diagnostic.

| Artifact | SHA-256 |
| --- | --- |
| `septic-thirteen-zero-block-diagnostic.json` | `af8b27385f5d12fdeb8fde661ab4c971692a31d36ba86ba7bb4e9c1b3908224e` |

The zero determinant is also explained without arithmetic by the monomial obstruction proved separately in `septic-thirteen-torus-obstruction-progress.md`. That proof is a uniform statement for this specified consecutive-weight torus family. The dense second kernel vector remains a fact about this fixed coefficient candidate; it is not presented as a universal coefficient identity. No perturbation or new rank trial has been carried out.
