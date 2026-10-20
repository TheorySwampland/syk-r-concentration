# Nonic finite star result

Status: the rectangular rank and subsequent Schur rank are complete. The physical wall for canonical character \(329\) has full rank \(44564\).

The later [universal degree obstruction](nonic-finite-wall-obstruction.md) excludes the full coefficient family despite this successful character block. The [stopped batch ledger](nonic-finite-wall-certificate.md) preserves the other completed cases; this rank and its certificate remain valid.

## Certificate

For the \(G=(\mathbb F_2)^{11}\) invariant physical nine-form family and character \(329\) in the [star reduction](nonic-finite-star-reduction.md), use coordinate \(0\) to split the \(44564\)-dimensional source as \(W\oplus U\). Then

$$
\dim W=15808,\qquad \dim U=28756.
$$

The [coefficient record](nonic-finite-star-coefficient.json) contains all \(11485\) invariant degree-nine supports, with coefficients sampled once using seed \(202610213111485251\) over \(\mathbb F_{251}\). There are \(11442\) nonzero coefficients. The [manifest](nonic-finite-star-manifest.json) fixes the literal source bases, their order and hashes, the coefficient list, and the pairing convention

$$
B_{w,u}=\operatorname{top}(w\wedge C\wedge u).
$$

The [native constructor](nonic-wall-star-stream.cpp) emitted \(1837256\) nonzero entries in \(0.144\) seconds. The resulting sparse stream contains unique entries in packed little-endian `<IIH>` format. Its SHA256 is `6dc34191f5094733a5acfb06deb0eb74a88e9b2cdf10f77da724ad09a4712441`; the [construction record](nonic-finite-star-construction.json) preserves further details.

The single authorized [rank calculation](nonic-finite-star-rank.json) found

$$
\operatorname{rank}_{\mathbb F_{251}} B=15808.
$$

The ordered \(15808\times15808\) pivot minor has determinant \(202\) modulo \(251\). The rank certificate records the actual row and column indices, upper diagonal, all PLUQ permutations, coefficient and constructor hashes, and native engine hash.

The in-place rank computation took \(14.872\) seconds. The dense matrix occupied \(1818299392\) bytes, below the authorized \(2\)-GiB matrix cap. Peak resident memory, including native library workspace, was \(2779021312\) bytes. The run completed within its \(600\)-second limit; it was not restarted.

## Factor

The retained native factor array is at `../tmp/nonic-finite-star-factor.f32`, with format `float32-le-row-major`, dimensions \(15808\times28756\), and SHA256

`93e4c717f3a0eaa6005ef952e3da106402474297e59bf137e090b9549c7f116b`.

It occupies \(1818299392\) bytes and remains outside version control. The rank certificate records its path and the working directory needed to resolve it. The engine supports obtaining \(X=B_P^{-1}B_Q\) from these factors without another rank computation.

## Consequence

The nonzero finite-field minor also certifies a nonzero integer minor for the recorded integer coefficient lift. Thus full row rank holds on a nonempty Zariski-open subset of the invariant physical coefficient family over characteristic zero.

Since \(W\) is isotropic, the full \(44564\)-dimensional alternating wall form has rank at least

$$
2\dim W=31616.
$$

The subsequent [Schur certificate](nonic-finite-star-schur-rank.json), obtained from the retained factors and the same physical coefficient tuple without repeating the rectangular rank, gives

$$
\operatorname{rank}S=12948,\qquad
\det S=75\pmod{251}.
$$

Therefore the actual character-\(329\) wall has rank \(44564\), with

$$
\det A=202^2\cdot75=108\pmod{251}.
$$

This character has no incoming degree-two source, so its degree-eleven cohomology vanishes at the recorded coefficient tuple. The Schur computation took \(19.992\) seconds in total and peaked at \(2925166592\) resident bytes.

The resulting nonempty rank-open condition transports to the \(441\) characters in this type orbit; their finite intersection proves generic vanishing throughout that orbit. Only the canonical character was evaluated in this calculation. The [combined finite-wall ledger](nonic-finite-wall-certificate.md) records the scope of this result together with the other character cases.
