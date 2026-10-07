# Degree-ten evidence retention

Date: 2026-10-07. Lacia, research lead. This record describes storage and reproducibility; the complete mathematical acceptance decision belongs to the source and its independent review.

## Local vector bank

The original 75 highest-vector banks remain unchanged in [the author artifact directory](strong-quintic25-sl2-degree-ten-artifact/). They contain 2,516,169,063 canonical uint32 little-endian entries, totaling 10,064,676,252 bytes. Their exact paths, shapes, sizes, and SHA-256 digests are recorded in the [complete archive index](strong-quintic25-sl2-degree-ten-artifact/certificate-index.json) and the [corrected independent input manifest](strong-quintic25-sl2-degree-ten-audit-H-manifest-v2.json).

The index SHA-256 is `9ca492657a41426de3fdff84b1e18d5f1a96ee0ef03356853821c38124ebc7df`; the corrected manifest SHA-256 is `fbfab6ea9368c8e8e4b84229052b0c9236f795dea2ccf6b31b46a731f0f82d98`. The original files are neither removed nor replaced by these hashes.

The unit's [exact ignore rule](../.gitignore) excludes only these large `spin-*-H.u32le` banks from Git, together with the rebuildable author executable. A Git checkout alone therefore does **not** contain the complete retained-vector witness. Full verification requires the preserved local banks or regeneration from the bound coefficient, seed, projector, sources, and execution recipe. Such regeneration is a new computation; the accepted record does not claim it has been performed again.

## Versioned evidence

The completed evidence batch includes the complete author archive index, summary, all per-spin JSON records and raw tuple masks, and every author Gram upper triangle. The independent artifact directory supplies its own reconstructed Gram triangles, source and raising-target masks, pivot records, logs, and complete result. Each family of Gram upper triangles has 58,728,390 entries, totaling 234,913,560 bytes. Identical author and independent triangle contents can share Git objects after their complete comparison.

The frozen source, arithmetic contract, accepted coefficient, incoming-rank premise, exact execution commands, build and assembly identities, run record, source reviews, metadata adapter, and failure-preservation records are also versioned. The first adapter's prelaunch failure remains separate from the corrected adapter and the sole physical audit.

The independent plan deliberately hashes and then removes its temporary coefficient, raising-operator, sparse-kernel, image, and full-Gram work arrays after recording each block. Its full Gram is reconstructed independently before elimination; the retained upper triangle and complete symmetry check determine the matrix. These temporary arrays are not described as retained files. The complete original highest-vector banks remain available for a future independent reconstruction.

## Executable

The author executable remains at `work/strong-quintic25-sl2-degree-ten-build/generator`, with SHA-256 `7111720739fb63c81607939489d9f931c49d6eb47809e16c32e2b9a3f93173af`. Its [build record](../work/strong-quintic25-sl2-degree-ten-build/build-record.json) and the executed source are versioned. The independent executable and assembly retain their separately recorded system-temporary build paths and hashes in the [independent build record](strong-quintic25-sl2-degree-ten-audit-build.json); those native build artifacts are reproducible implementation outputs, not substitutes for the stored mathematical certificate.

## Completed acceptance

The [whole-source review](strong-quintic25-sl2-degree-ten-review.md) passes the mathematical implication and complete physical reconstruction. The [comparison record](strong-quintic25-sl2-degree-ten-audit-comparison.json) confirms agreement of all retained Gram bytes, determinants, and pivot records. Canonical result 57 accepts strong25 and the four new quintic concentration dimensions. No reconstruction is pending for this witness.
