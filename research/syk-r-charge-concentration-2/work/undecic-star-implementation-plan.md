# Undecic symmetric-star implementation plan

**Current status.** The [safe adapter micro fixture](undecic-safe-backend-result.md) is accepted: both rank stages reached the unique overlap-safe PLUQ entry, and the exact G2 symmetric contract passed. Production independent certificate gates remain pending: full physical B versus LU, saved X versus physical B, physical Schur identity, and residual rank certification. The historical implementation and computation record below is preserved.

The separate safe rank and Schur wrappers supersede the original production entry points. No physical matrix, factorization, or rank of the \(q=11,n=35,p=12\) candidate has been constructed. A single type `050` pilot awaits the sole heavy-job launcher's explicit selection after the current nonic stages; no bulk run is authorized. The [candidate route](undecic-five-fano-route.md) supplies the family and structural gates. Those gates do not establish a physical rank.

The proposed native limits are **3 GiB per dense array, 8 GiB process peak budget, and 300 seconds per native stage**, with only one heavy stage running. Use the prime \(251\) and balanced float32 field storage. Double storage for prime \(32003\) would violate the array cap on the largest undecic stars and is not part of this production plan.

## Exact resource count

The [accounting script](undecic-star-resource-plan.py) and [record](undecic-star-resource-plan.json) retain exact integer dimensions, byte counts, all twelve orbit representatives, sparse-support bounds, and hashes of the existing nonic source files. The script only convolves local disjoint-subset degree counts; it does not construct a matrix.

Write \(m=\dim W\), \(n=\dim U\), \(d=m+n\), and \(h=n-m\). The selected coordinate stars avoid the unique incoming coordinate in the two incoming-dimension-one cases. Specifically, type \(140\) uses coordinate \(1\), giving \(17314\times33221\), and type \(041\) uses coordinate \(1\), giving \(17685\times33999\). Avoiding that coordinate removes one known forced row defect; it does not establish that \(B\) has full row rank.

| Type \((n_0,n_1,n_O)\) | Coordinate, zero based | \(m\) | \(n\) | \(h\) | \(B\) bytes | \(X,Y,S\) base bytes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| \(050\) | 1 | 14,220 | 27,365 | 13,145 | 1,556,521,200 | 2,186,539,300 |
| \(140\) | 1 | 17,314 | 33,221 | 15,907 | 2,300,753,576 | 3,215,440,980 |
| \(230\) | 15 | 16,085 | 31,463 | 15,378 | 2,024,329,420 | 2,924,772,576 |
| \(041\) | 1 | 17,685 | 33,999 | 16,314 | 2,405,089,260 | 3,372,691,104 |
| \(131\) | 8 | 16,292 | 32,242 | 15,950 | 2,101,146,656 | 3,096,469,200 |
| \(221\) | 1 | 16,227 | 31,803 | 15,576 | 2,064,269,124 | 2,992,461,120 |
| \(032\) | 1 | 16,652 | 33,031 | 16,379 | 2,200,128,848 | 3,255,031,428 |
| \(122\) | 8 | 16,434 | 32,582 | 16,148 | 2,141,810,352 | 3,166,041,472 |
| \(023\) | 1 | 16,794 | 33,371 | 16,577 | 2,241,730,296 | 3,326,340,820 |
| \(113\) | 1 | 16,872 | 33,130 | 16,258 | 2,235,877,440 | 3,251,730,064 |
| \(014\) | 1 | 17,232 | 33,919 | 16,687 | 2,337,968,832 | 3,414,226,948 |
| \(005\) | 0 | 17,856 | 34,444 | 16,588 | 2,460,128,256 | 3,470,209,600 |

For a successful full-row-rank star, factor and solve each own one \(4mn\)-byte matrix. Solve overwrites the reloaded factor's upper-right subarray and writes \(X\), without retaining a second full factor in memory. Schur assembly owns \(X,Y\), each \(4mh\) bytes, and \(S\), of \(4h^2\) bytes. Thus its dense base is exactly

\[
8mh+4h^2=4hd.
\]

The maxima over the chosen stars are:

* \(B\): \(2460128256\) bytes, \(2.291173\) GiB.
* Either \(X\) or \(Y\): \(1184781312\) bytes, \(1.103414\) GiB.
* \(S\): \(1113823876\) bytes, \(1.037329\) GiB.
* Simultaneous \(X,Y,S\): \(3470209600\) bytes, \(3.231885\) GiB.
* \(B\) triplets: at most \(18525960\) bytes.
* Both halves of \(D\): at most \(16077400\) bytes on disk, or \(19292880\) bytes for twelve-byte native entries. The native implementation must check `sizeof(SparseEntry)==12`.

The support bounds count each allowed coefficient position once for each compatible ordered source pair, before zero coefficients are removed. They come from local \(3^7\)-state disjoint-subset enumeration and bivariate polynomial convolution over five regions. They are exact support-size bounds, not ranks.

Reserve **3 GiB for library workspace and 64 MiB for metadata/runtime storage**. Adding these reserves and the actual corresponding sparse bound to each case's dense base gives a maximum planned Schur peak of \(6774002624\) bytes, \(6.308782\) GiB. The analogous factor-stage budget is below \(5.354\) GiB. These are conservative planning totals, not a proof of a library allocation bound. The wrapper should monitor process RSS and terminate a stage at the proposed 8 GiB budget; that observation is sampled and may overshoot briefly. Record observed peak RSS and the enforced time budget in every stage report.

The existing saved nonic full-star run provides a scale reference only: its \(1.693\)-GiB factor array peaked at \(2.588\) GiB, and its \(2.149\)-GiB Schur base peaked at \(2.724\) GiB. No old job should be repeated for this plan.

## Disk budget

Retain the first pilot completely: literal coefficient and basis files, \(B,D\) triplets, raw \(B\) factor, solved \(X\), unfactored \(S\), and all certificates. The same retention across all twelve cases has the following worst-case raw binary budget:

| Artifact | All-case bytes | GiB |
| --- | ---: | ---: |
| Raw \(B\) factor | 26,069,753,260 | 24.279350 |
| Solved \(X\) | 12,741,508,944 | 11.866455 |
| Unfactored \(S\) | 12,188,936,724 | 11.351832 |
| \(B\) triplet | 169,399,280 | 0.157765 |
| \(D\) triplet | 163,746,680 | 0.152501 |
| Basis and coefficient, conservatively duplicated per case | 12,242,128 | 0.011401 |
| **Total** | **51,345,587,016** | **47.819304** |

Allow another 64 MiB for JSON/certificate text. No raw residual factor is needed for the first implementation: \(S\) is written before in-place residual factorization, and the certificate preserves the exact ordered pivot minor. Saving every residual factor would add \(11.351832\) GiB and is outside this default retention plan.

The reported free disk is approximately 75 GiB, with roughly 5 GiB still expected for the last nonic cases. Hence the expected post-nonic free disk is 70 GiB; complete undecic raw retention would leave about 22.1 GiB. Before each case, require that available disk covers the remaining planned raw artifacts plus a 16 GiB reserve. Also impose a 55 GiB cumulative undecic output budget. Atomic new-file publication is included in the raw final artifact total; no same-path overwrite that briefly doubles a large artifact is planned.

If actual free disk fails this guard, stop before the next production case and retain the completed work. Optional byte-for-byte compression can then archive closed undecic raw arrays one file at a time, with SHA-256 checked after decompression before replacing a raw artifact by its archive and restoration manifest. Compression ratio is not assumed in the budget. Canonicalizing float entries modulo \(251\) is a field-equivalent encoding, not necessarily byte-for-byte compression, and must not be described as lossless recovery of the original factor. Existing nonic raw files are outside this retention change.

## Symmetric contract

Use the literal pairing

\[
Q_C(\alpha,\beta)=\operatorname{top}(\alpha\wedge C\wedge\beta).
\]

At source degree twelve this is symmetric. Partition its monomial basis by the presence of the selected coordinate:

\[
Q=
\begin{pmatrix}
0&B\\ B^{\mathsf T}&D
\end{pmatrix}.
\]

The direct path first proves \(\operatorname{rank}B=m\). Let the retained PLUQ column order split \(U\) into pivot indices \(P\) and free indices \(R\), and set

\[
B_P=C_P,\qquad X=C_P^{-1}B_R,\qquad
Y=\tfrac12D_{PP}X-D_{PR}.
\]

Then

\[
S=D_{RR}+X^{\mathsf T}Y+Y^{\mathsf T}X
=D_{RR}+X^{\mathsf T}D_{PP}X-X^{\mathsf T}D_{PR}-D_{RP}X.
\]

The Schur engine must verify \(D=D^{\mathsf T}\), use the **plus** transpose combination, and preserve every resulting diagonal entry. The original monomial diagonal is zero because its support repeats, but \(S\) can have nonzero diagonal. No alternating-rank parity rule applies.

Writing \(F=D_{PR}-D_{PP}X\), the substitution

\[
(w,p,r)=
\bigl(w'-C_P^{-\mathsf T}Fr',\ p'-Xr',\ r'\bigr)
\]

has determinant one and transforms \(Q\) by congruence to

\[
\begin{pmatrix}0&C_P\\C_P^{\mathsf T}&D_{PP}\end{pmatrix}\oplus S.
\]

Consequently,

\[
\operatorname{rank}Q=2m+\operatorname{rank}S,\qquad
\det Q=(-1)^m\det(C_P)^2\det S.
\]

For any equally sized ordered free-index lists \(I,J\), the literal physical minor obeys

\[
\det Q[(W,P,I),(W,P,J)]
=(-1)^m\det(C_P)^2\det S[I,J].
\]

This includes a nonprincipal residual PLUQ minor, with different ordered row and column lists. Preserve both lists and do not replace one by the other. If index lists are sorted later, include the row and column permutation signs. In the retained factorization order with unit lower factor, the pivot-product determinant already refers to that ordered minor. The factor \((-1)^m\) is essential for odd \(m\), including type \(041\).

The unique incoming coordinate in type \(140\) or \(041\) is forbidden for the full-row direct path on the incoming-injection open: \(C x_i\) is a nonzero wall radical vector entirely in the coordinate-\(i\) star. Thus it gives a nonzero left kernel vector of \(B\). The selected alternative stars avoid this particular obstruction. A failed full-row test must publish its exact rank, pivot minor, and factor; it must stop the direct Schur path without silently assuming full rank. A general rank-deficient star method would then be a separate mathematical and implementation step.

## Implementation boundary

Create separately named undecic native sources and wrappers. Keep the closed nonic files unchanged. The JSON resource record retains their SHA-256 values before new work. New source manifests should record the copied source's original digest and the new source's own digest; include wrapper and included-source digests in compile cache keys and reports.

The changes needed are narrow:

* Copy the in-place rank engine into an undecic source, parameterize its 3 GiB array cap and 8 GiB peak budget, and retain its ordered exact PLUQ minor/factor contract. Preserve factors on a successful rank computation even when rank is deficient.
* Copy the Schur wrapper/engine into undecic files, bind it to the undecic rank source, implement the symmetric contract above, and apply the two-array-plus-residual resource check before allocation. Free \(X,Y\) before residual factorization. Use bounded exact sparse accumulation and exact modular FFLAS operations as in the existing implementation.
* Implement a separate constructor with `uint64_t` masks, `popcountll`/`parityll`, and parity-prefix propagation through the shift by 32. The ambient all-mask is \((1\ll35)-1\). Basis records are little-endian `<Q>`, coefficient records `<QH>`, and matrix triplets remain `<IIH>`. Permit explicit ambient and form degrees satisfying \(n=2p+q\) so the same constructor can run the tiny physical fixtures; production fixes \((n,p,q)=(35,12,11)\).
* Enumerate only the selected degree-twelve character pair and the allowed degree-eleven old characters \(0,v\). A 17/18-coordinate meet-in-the-middle basis builder has \(2^{17}+2^{18}\) half masks, not \(\binom{35}{12}\) source masks. Preserve increasing unsigned-mask order and stable coordinate partition.
* Preserve the literal coefficient file before any physical construction. The proof provenance chain is coefficient/basis/constructor hashes, \(B,D\) hashes, rank certificate and factor hashes, solve-certificate and \(X\) hashes, then \(S\) and its ordered pivot minor. Validate every parent hash and dimension before reuse. Report the lifted physical minor determinant, including \((-1)^m\).

The fixture should be one new actual \(q=3,n=7,p=2\) Fano/G2 three-form, with wall dimension 21, star \(6\times15\), and symmetric residual dimension 9. Choose a deterministic nontrivial basis order, and require agreement between its direct physical wall and the star reconstruction, a full-rank residual, nonzero residual diagonal, nontrivial factor ordering, and a correct lifted determinant. This is a new physical fixture for the changed contract, not a replay of old nonic checks.

The same fixture script should exercise the actual 64-bit constructor through a tiny high-bit physical input. One suitable case is \(n=35,q=3,p=16\): two disjoint sixteen-subsets and their complementary three-subset, with a bit at or above 32 in the coefficient and high bits in source supports. Construct only its \(2\times2\) physical principal block and compare the nonzero exterior signs against a direct integer wedge calculation. This requires no large basis enumeration or rank job and catches truncated mask IO and incomplete parity propagation.

After this implementation and fixture are accepted, the first proposed production pilot is type \(050\), which has the smallest cross array and residual. The sole heavy-job launcher should run preparation, construction, \(B\) factorization, saved-factor solve, and Schur rank sequentially, with each completed stage retained. Only a successful full-row \(B\) certificate unlocks its Schur step. A timeout or budget stop reports the incomplete stage and keeps previous certificates; it does not trigger an automatic rerun with increased limits.

## Scope of a future result

If the residual has rank \(r\), the certificate establishes physical wall rank \(2m+r\) for its literal finite-field coefficient and hence the corresponding generic characteristic-zero lower bound in this same physical family. The desired raw wall nullity is zero for the ten incoming-zero orbits and one for types \(140\) and \(041\). The separate incoming-injection open may be intersected with a wall-minor open. Symmetry may transport a representative witness throughout its orbit. None of these conclusions is supplied by the present resource plan, zero common annihilator, or support matching alone.
