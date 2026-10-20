# Exact common-kernel saturation in one old nonic block

Date: 2026-10-20. Status: accepted finite-field rank certificate and characteristic-zero consequence for the single frozen old coefficient and selected character. The parent launcher executed the three numerical stages once; no numerical stage was rerun.

For

\[
\chi=(1,1,2,2,1)\pmod{H_2},
\]

the reduced \(9365\times9365\) physical wall is **invertible over \(\mathbb F_{251}\)**. The complete factor oracle checked all \(87\,703\,225\) entries and found zero residual. Its ordered pivot determinant is \(102\pmod{251}\).

Restoring the \(72\) literal common rows in the \(29\)-variable factor and using the exact tensor identity gives

\[
\operatorname{rank}Q_{33,\chi}=4\cdot9365=37\,460,
\qquad
\dim\ker Q_{33,\chi}=37\,748-37\,460=288.
\]

The known common kernel already has dimension \(288\). Hence, for this literal coefficient,

\[
\boxed{\ker Q_{33,\chi}=A_\chi.}
\]

The same equality holds for the integer lift in characteristic zero: the nonzero finite-field minor gives rank at least \(37\,460\), while the field-independent common \(288\)-space gives the matching upper bound. No dense kernel extraction was needed.

## Certificate

The [archived factor certificate](nonic-five-fano-33-old-wall-pilot-result/Q-check-certificate.json) binds the [literal preparation](nonic-five-fano-33-old-wall-pilot-input/manifest.json), [physical constructor](nonic-five-fano-33-old-wall-pilot-Q-construction.json), [safe factor candidate](nonic-five-fano-33-old-wall-pilot-Q-rank.json), and [complete identity](nonic-five-fano-33-old-wall-pilot-result/Q-check-identity.json).

The physical triplet stream contains \(341\,898\) nonzero records and occupies \(3\,418\,980\) bytes. The retained factor occupies \(350\,812\,900\) bytes. The complete residual file is empty. Physical row degrees range from \(14\) to \(155\).

The exact identity uses the complete mathematical row and column orders, checks every leading pivot, and compares every physical entry. Its integer-product bound is \(585\,312\,500<2^{53}\). It performs no random residual test or second rank computation.

| Stage | Outer elapsed seconds | Sampled aggregate peak bytes | Result |
| --- | ---: | ---: | --- |
| Construction | 0.247 | 99,467,264 | Complete physical square |
| Factorization | 3.536 | 536,788,992 | Candidate rank \(9365\) |
| Complete factor identity | 8.790 | 573,734,912 | Exact rank accepted |

The [final outer record](nonic-five-fano-33-old-wall-pilot-runtime-check-factor-terminal.json) and [accepted stage record](nonic-five-fano-33-old-wall-pilot-check-factor-stage.json) retain the separate launcher and native-chain evidence. All stages stayed within the immutable \(300\)-second, sampled eight-GiB process, and three-GiB array limits.

The [small result archive](nonic-five-fano-33-old-wall-pilot-result/archive.json) preserves byte-identical copies of the native identity, certificate, oracle launch/runtime records, logs, and outer-supervisor source. Its creation read no matrix, factor, permutation, or residual array. Those original arrays remain at their recorded logical paths.

## Meaning and boundary

This gives the actual old kernel in the selected block and an invertible retained complement. The common/common first-order pairing vanishes by the [fixed-coordinate proof](nonic-five-fano-33-common-pair-gate-result.md), so this block has no additional actual-kernel vector beyond its common space.

The result does not establish the rank of a translated character block at the same literal coefficient, a perturbative Schur term, an enlarged-family wall, or a new RC parameter. No kernel, perturbation, or second-order numerical stage was run.
