# Physical K27

The [K27 adapter](nonic-retained-star-kernel-27-check.py) uses the frozen [generic physical star checker](nonic-star-kernel-residual-engine.cpp) described in [the K24 handoff](nonic-retained-star-kernel-check.md). It leaves the K24 source and manifest unchanged.

The [saved K27 metadata](nonic-mixed-chi27-kernel.json) describes a 42,555 × 1 binary32 file in the original W₁₅₅₈₀ followed by U₂₆₉₇₅ order. The native check verifies every entry of

\[
\begin{pmatrix}0&B\\-B^\mathsf T&D\end{pmatrix}K=0
\]

and checks that physical row 42,554 of K equals 1 modulo 251. That row comes from the exact ordered field `kernel_coordinate_rows=[42554]`.

A pass certifies the saved physical column and its normalization. Completeness additionally follows from a separately certified physical wall-rank lower bound 2 × 15,580 + 11,394 = 42,554. Neither old raw-nullity metadata nor an accepted incoming-rank statement by itself validates the saved K bytes.

The planned base is 47,268,750 bytes; including the 1-GiB reserve gives 1,121,010,574 bytes. The checker retains the same 300-second, 8-GiB RSS and 3-GiB single-array limits and exact integer encoding policy as K24.

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-retained-star-kernel-27-check.py --stage prepare
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-retained-star-kernel-27-check.py --stage run
```

Preparation reads metadata, stats retained files and builds a provenance-bound executable. It does not inspect numerical contents. A successful numerical run writes `work/nonic-retained-star-kernel-27-report.json` with status `physical_star_kernel_verified` and `independent_kernel_columns_certified=1`. The adapter does not rerun the incoming proof or certify a compatible solve.
