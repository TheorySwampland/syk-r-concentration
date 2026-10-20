# Prepared source for the reduced old nonic wall

Date: 2026-10-20. Status: the single authorized source preparation completed. No physical matrix, native factorization, factor checker, kernel extraction, or perturbation job was launched.

The [preparer](nonic-five-fano-33-old-wall-prepare.py), [single-stage runner](nonic-five-fano-33-old-wall-run.py), and [complete-factor adapter](nonic-five-fano-33-old-wall-factor-check.py) implement the accepted [source plan](nonic-five-fano-33-old-wall-plan.md). The existing generic physical constructor, unique safe PLUQ, and complete sparse factor oracle remain unchanged.

## Frozen source

The archived [preparation manifest](nonic-five-fano-33-old-wall-pilot-input/manifest.json) binds all literal inputs, index maps, the closed mathematical source, and the three new source files. Its SHA-256 is `b76a91a5c9b7f81e272e61c469d024f0986abf98b4821e4cf397bbe96289f0b1`. The [immutable input archive](nonic-five-fano-33-old-wall-pilot-input/archive.json) preserves byte-identical copies of that manifest and all ten raw source files, with original paths, exact index maps, and hashes. The original runtime files remain in place; no physical matrix or factor is included.

* One `random.Random(202610200332912251)` assignment over \(\mathbb F_{251}\) was made in increasing unsigned full-support order: \(6664\) records, of which \(6636\) are nonzero.
* The \(4175\) relevant records were copied literally from that assignment; \(4159\) are nonzero. Projection consumed no random values.
* The complete reduced-ambient source has \(9437\) monomials. The explicit \(72\) common monomials were retained separately and removed, leaving the \(9365\)-element basis for both axes of the direct square.
* The exact source maps and coefficient-projection index map were retained. The source check found zero disjoint pairs among the \(72\cdot3116\) possible common-row/full-coefficient pairs.

The complete coefficient file SHA-256 is `92ce18736927bdde71837dbd692e069d7a8c9fc94c7548daf4b98dd42c3ca0d8`; its projected coefficient is `304a046eec8c2255d2f5a2eab8a1b059717fba754cafa7df7153905562e6fdaf`; the reduced basis is `14db03c65fec9a611505af9d231e5d328ca6c133ed24b9be135a8823b6d599c1`.

The [completed stage record](nonic-five-fano-33-old-wall-pilot-prepare-stage.json) reports \(0.208\) seconds outer elapsed time and \(49\,561\,600\) bytes sampled process-tree peak. The preparer itself reports \(0.123\) seconds and \(31\,817\,728\) bytes peak resident memory. The ten raw source files total \(389\,326\) bytes. The limits were \(60\) seconds and \(512\) MiB.

## Numerical handoff

The [immutable run plan](nonic-five-fano-33-old-wall-pilot-run-plan.json) retains the source pins, exact selected dimensions, output paths, resource accounting, and manual stage order. Each invocation runs exactly one stage and leaves a durable launch marker. Failed artifacts are retained, and implicit retries are rejected.

From the repository root, the sole heavy-job launcher may later select these commands separately:

```sh
uv run --no-project python -B research/syk-r-charge-concentration-2/work/nonic-five-fano-33-old-wall-run.py --stage construct
uv run --no-project python -B research/syk-r-charge-concentration-2/work/nonic-five-fano-33-old-wall-run.py --stage factor
uv run --no-project python -B research/syk-r-charge-concentration-2/work/nonic-five-fano-33-old-wall-run.py --stage check-factor
```

The construction uses explicit pair mode at \((n,p,q)=(29,10,9)\), with the same reduced basis on both axes. The dedicated runner binds the preparation itself because the frozen generic pair wrapper does not accept a preparation manifest. It requires zero omitted complementary rows.

The factor result remains a candidate until the unchanged complete oracle verifies every one of the \(87\,703\,225\) physical entries against the retained factor, its complete mathematical permutations, and its nonzero leading pivots. This path accepts a deficient rank and never assumes full-row rank of a coordinate-star block.

## Complete resource bound

The earlier source plan's one-GiB reservation was a preliminary raw allowance. The immutable implementation plan now includes the entire factor chain and one maximum failed identity residual:

| Retained or reserved object | Bytes |
| --- | ---: |
| Physical triplets, conservative support bound | 357,206,650 |
| Reduced-square factor | 350,812,900 |
| Two complete mathematical order files | 74,920 |
| Source allowance | 16,777,216 |
| One worst failed complete residual | 877,032,250 |
| Metadata allowance | 67,108,864 |
| Untouched free-space reserve | 17,179,869,184 |
| **Fresh free space required** | **18,848,881,984** |

The triplet bound is \(3190\cdot3116+6175\cdot4175\) records. A column containing \(z\) cannot meet a coefficient containing \(z\), giving the sharper first term.

The factor stage's planned peak, including a three-GiB workspace reserve, is \(3\,639\,147\,236\) bytes. The oracle's worst-rank plan is \(1\,746\,460\,794\) bytes, including one GiB of workspace. Both retain the three-GiB single-array and sampled eight-GiB process-tree caps. Each numerical stage has a \(300\)-second outer limit; the factor oracle reserves cleanup time by limiting its native checker to \(285\) seconds. These are planned bounds and enforced sampled limits, not measured numerical-stage peaks.

If the eventual certified reduced rank is \(r\) over \(\mathbb F_{251}\), the original selected block has finite-field rank \(4r\) and nullity \(288+4(9365-r)\). The integer lift has at least that rank. A full reduced rank would make its common \(288\)-space the exact characteristic-zero kernel in this selected block. A deficient finite-field result would not establish exact characteristic-zero nullity.

The prepared source supplies no new rank or RC result.
