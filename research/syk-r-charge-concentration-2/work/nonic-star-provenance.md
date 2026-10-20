# Star provenance

The new [adapter](nonic-star-provenance.py) and [native checker](nonic-star-provenance-engine.cpp) check the retained X and Schur files independently of FFLAS/FFPACK. They do not search for a rank, regenerate a factor, or change an accepted ledger. Preparation and compilation are not mathematical certificates.

## Identity

Let B have m rows and n columns, with h = n − m. The actual solve metadata supplies an ordered partition [P,F] of the physical B columns. X has shape m × h and the physical kernel basis N has rows N[P,:] = −X and N[F,:] = I.

* The `x` stage checks all m h entries of B[:,P] X = B[:,F] over GF(251).
* The `schur` stage verifies the complete, duplicate-combined sparse D satisfies the requested symmetric or alternating convention, then checks all h² entries of S = Nᵀ D N. Alternating D must have zero diagonal.

The layout is taken from `solve_certificate.kernel_column_order`. The adapter binds the exact solve certificate to the Schur certificate and records separate SHA256 values for P and F. It does not replace this layout with the pivot order from a later B identity certificate. The latter may use other pivots but must certify full B row rank by a complete factor identity.

For cases 27 and 24, the supplied solve order happens to equal the historical factor order and its free tail happens to be sorted. Neither coincidence is assumed by the native checker or generic interface.

## Arithmetic

Sparse products use signed int64 accumulation with modular reduction. The Schur stage materializes only a tile of D N, reduces it to canonical residues, then uses direct binary64 `cblas_dgemm` for −Xᵀ(DN)[P,:]. Each dot product is bounded by m × 250² < 2⁵³; every product is checked for finite integral encoding and that bound before modular reduction. No full N, full binary64 X, or full D N is allocated.

Retained binary32 X and S entries must be finite integers with absolute value at most 2⁵³. The checker converts each exactly to int64 and reduces it modulo 251. It records the observed minimum, maximum and noncanonical count instead of assuming the historical file used balanced representatives.

Expected input hashes are mandatory. Mapped inputs are hashed before and after use; sparse input passes and the actual order bytes are authenticated. Outputs use fresh paths and no-overwrite publication. A completed identity mismatch publishes the complete sparse residual and exits zero with `identity_verified=false`. Malformed encoding, hash mismatch, invalid shape, resource failure or another incomplete comparison exits nonzero and is not a certificate.

## Resource

Each native stage has a 300-second process limit, an 8-GiB measured RSS limit, and a 3-GiB single-array limit. The wrapper and native checker bind the same allocation formula, with an additional 1-GiB workspace reserve. RSS monitoring is periodic; it is not an operating-system address-space limit.

| Case | Stage | Entries checked | Planned base bytes | Base plus reserve |
| --- | --- | ---: | ---: | ---: |
| 27 | X | 177,534,100 | 899,400,620 | 1,973,142,444 |
| 27 | Schur | 129,846,025 | 1,672,103,932 | 2,745,845,756 |
| 24 | X | 160,963,992 | 825,817,132 | 1,899,558,956 |
| 24 | Schur | 119,705,481 | 1,543,119,300 | 2,616,861,124 |

The executable cache binds the native and adapter source, frozen helper source, resolved compiler, flags, compiler-resolved header closure, SDK library stubs, loaded Mach-O library UUIDs and macOS build. There is no FFLAS or FFPACK dependency.

## Invocation

Preparation reads bounded JSON metadata, stats large retained data and compiles the checker. It does not hash or inspect large matrix contents and does not run any numerical stage. It writes a new manifest; the `x` stage writes the actual order file.

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-star-provenance.py --case 27 --stage prepare
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-star-provenance.py --case 27 --stage x
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-star-provenance.py --case 27 --stage schur
```

Case 24 uses the same sequence with `--case 24`. A native zero exit alone is insufficient: the caller must inspect the stage report status. The wrapper refuses the Schur stage unless the X result and report verify this same preparation manifest. No existing result or partial output is overwritten.

The generic invocation is:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-star-provenance.py --spec <spec.json> --stage <prepare|x|schur>
```

The spec contains exactly these fields; all referenced certificates must already exist and paths are absolute or relative to this research unit:

```json
{
  "schema_version": 1,
  "name": "new-star-provenance-prefix",
  "symmetry": "symmetric",
  "rank_certificate": "work/physical-B-rank.json",
  "solve_certificate": "work/physical-solve.json",
  "schur_certificate": "work/physical-schur.json",
  "d_certificate": "work/physical-D-construction.json",
  "b_identity_certificate": "work/physical-B-factor-identity.json"
}
```

The generic metadata contract matches the retained nonic wrappers and the prepared undecic safe wrappers. D must be tied to the same physical coefficient and B column basis; symmetric D needs the same complete sparse representation as alternating D, rather than an implicit triangular half.

## Consequence

Passing X and Schur checks restores their physical provenance. A separate certified Schur minor then supplies the corresponding physical wall-rank lower bound. It does not by itself verify a saved physical kernel, incoming image or mixed coupling. Those dependencies remain separate gates.
