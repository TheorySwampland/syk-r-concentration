# Mixed rank-ten wall plan

This is an algorithm and resource plan for the quotient of the old \(G_{11}\) grading by \(v=(1,1,0,0,1)\), encoded as \(1033\). The coefficient family has dimension \(20\,053=11\,485+8\,568\), with actual coefficients \(C(t)=C_0+t\gamma\), where \(C_0\) has old charge zero and \(\gamma\) has old charge \(1033\). No complete mixed-family rank result is claimed here.

The authorized \((00,b=1)\) pilot is now complete: its actual second-order form has rank \(442\), proving generic \(H^{11}=0\) on that additional six-character orbit. The [result note](nonic-mixed-second-order-result.md) gives the proof, retained minor, hashes, and measured resources. The completed stage commands below are recorded for reproducibility and refuse implicit reruns.

The [star census](nonic-mixed-grading-star.json) and [full local Hall gate](nonic-mixed-grading-full-hall.json) are planning evidence. The Hall gate passes all eighteen normalizer orbits. Incoming injection of dimension \(465\) is inherited from the old coefficient subfamily. These facts do not establish maximal wall rank.

## Reuse boundary

The old type \((a,b,e)\) counts nonzero characters in the two full regions and the two partial regions, followed by the spectator bit. Write \(O\) for one of the six full-region characters other than zero and the distinguished vector one. The new orbit merges the following old types:

| Full type | Old pair for each \(b=0,1,2\) | Existing conclusion |
| --- | --- | --- |
| \(00\) | \(0b0+2b1\) | \(b=0\) already has raw nullity \(10\), equal to incoming dimension |
| \(01\) | \(1b0+1b1\) | Unresolved |
| \(0O\) | \(1b0+2b1\) | Unresolved |
| \(11\) | \(2b0+0b1\) | \(b=2\) already has full rank |
| \(1O\) | \(2b0+1b1\) | Unresolved |
| \(OO\) | \(2b0+2b1\) | \(b=2\) already has full rank |

The three completed new orbits cover \(334\) characters and require no further rank calculation. Their generic conclusion follows by intersecting nonempty rank-open subsets of the common old coefficient family. This does not assert that independently transported old numerical witnesses have identical coefficients.

Literal numerical reuse has a stricter condition: both summands, every stored basis, and every matrix must refer to one common \(C_0\) in one common coordinate system. Independently relabeling the two old representative characters generally changes \(C_0\) differently. A common coordinate permutation is safe. Another safe choice is to conjugate the whole quotient family, retaining one saved summand and computing its actual partner, then transport the complete witness back with one recorded permutation.

The directly reusable unresolved pair \((00,b=1)\) is especially economical: its literal old characters are \(64\) and \(1097\), exactly the saved cases `010` and `211` at the same coefficient seed. The pair \((00,b=2)\), with characters \(320\) and \(1353\), also matches saved literal bases, but case `020` has only a completed star factorization.

## Retained artifact

The completed batch retained raw B factors only for old cases `000`, `010`, `020`, and `220`. Their sizes are respectively \(1\,413\,277\,460\), \(1\,416\,330\,336\), \(1\,515\,797\,504\), and \(1\,818\,299\,392\) bytes. The nine spectator-one cases retain sparse B input and ordered pivot certificates, but no raw solve factors.

Raw, unfactored Schur matrices and solved X arrays survive for `000`, `010`, and `220`; their Schur dimensions are \(10\,972\), \(10\,990\), and \(12\,948\). Their raw physical nullities are \(10\), \(452\), and \(0\). The Schur PLUQ factors were not retained. Necessary solve-factor reconstruction therefore has a real cost even where the old rank needs no new search.

For `010`, the known Schur minor has size \(10\,538\). Its full rank is already certified. Extracting and factoring that particular minor recovers the \(452\)-dimensional kernel; it does not search for a better old rank. The implementation preserves the old certificates and factors.

## Formal reduction

In one merged character block the actual physical matrix is
\[
M(t)=
\begin{pmatrix}
A&tG\\
-tG^T&D
\end{pmatrix},
\qquad
G_{ij}=\operatorname{top}(e_i\wedge\gamma\wedge e_j).
\]
Every repeated entry comes from the same actual coefficient of \(\gamma\).

If \(K_A,K_D\) span the old kernels, the first induced matrix is
\[
T=K_A^TGK_D.
\]
Over \(\mathbb F_{251}(t)\),
\[
\operatorname{rank}M(t)
\ge \operatorname{rank}A+\operatorname{rank}D+2\operatorname{rank}T.
\]
This is a lower bound, not a universal equality: higher Schur terms can increase rank after the first term vanishes.

When \(D\) is invertible, eliminate it exactly:
\[
\operatorname{rank}M(t)
=\dim D+\operatorname{rank}\!\left(A+t^2GD^{-1}G^T\right).
\]
Writing \(K\) for a basis of \(\ker A\), the next kernel Schur matrix is
\[
t^2H_2+O(t^4),
\qquad
H_2=K^TGD^{-1}G^TK.
\]
Consequently a nonzero \(r\)-minor of \(H_2\) proves
\[
\operatorname{rank}M(t)\ge\operatorname{rank}A+\dim D+r.
\]
This is a leading-coefficient certificate for an actual coefficient pencil. It need not certify every nonzero finite-field value of \(t\). The nonzero coefficient modulo \(251\) proves the corresponding integer polynomial is not identically zero, hence supplies characteristic-zero existence and a nonempty rank-open set.

For the authorized pilot, \(A=A_{010}\) has rank \(38\,754\) in dimension \(39\,206\), while \(D=A_{211}\) is invertible in dimension \(39\,124\). Thus \(\dim K=452\). A rank-\(442\) certificate for \(H_2\) proves raw nullity at most \(10\) in the merged dimension \(78\,330\). The actual ten incoming vectors are constant kernel vectors of the effective Schur matrix; rank \(442\) is therefore maximal. Together with the incoming open condition, it gives \(H^{11}=0\) on this one orbit.

## Kernel recovery

The stored star decomposition is
\[
A=\begin{pmatrix}0&B\\-B^T&F\end{pmatrix},
\quad
B=[B_P,B_Q],\quad X=B_P^{-1}B_Q,\quad
N=\binom{-X}{I},\quad E=N^TFN.
\]
Let \(R,C\) be the already certified row and column indices of an invertible rank-sized minor of \(E\), and let \(Q\) be the ascending complement of \(C\). Set
\[
Z_C=-E[R,C]^{-1}E[R,Q],\qquad Z_Q=I.
\]
Because the rank of \(E\) is already known, \(Z\) spans its kernel. The corresponding full physical kernel is
\[
K=
\begin{pmatrix}
B_P^{-T}(FNZ)_P\\
NZ
\end{pmatrix}.
\]
The native stage restores the saved original W row order and U column order. It streams the large B factor, retaining only its compact square triangular part, and stages the other allocations instead of holding all arrays simultaneously.

The free identity coordinates of \(K\) are retained. They allow the ten literal incoming vectors \(V=C_0\wedge E^2_{64}\) to be expressed as \(V=KC_{\rm in}\) without another solve. The production consistency check verifies \(KC_{\rm in}=V\), \(\operatorname{rank}C_{\rm in}=10\), and \(H_2C_{\rm in}=0\). These are checks of the new pipeline's actual basis and sign conventions.

## One-solve coupling

The partner is
\[
D=\begin{pmatrix}0&b\\-b^T&0\end{pmatrix},
\qquad b\in\mathbb F_{251}^{19562\times19562}.
\]
Stream the actual sparse cross matrix into
\[
U=G^TK=\binom{U_W}{U_U},
\qquad Z=b^{-1}U_W.
\]
Only one triangular solve is needed:
\[
H_2=U_U^TZ-Z^TU_U.
\]
The new native engine saves \(K,U,Z,H_2\), pivot data, source hashes, and input hashes before destructive rank factorization. Its sparse accumulation reduces each target row after at most \(1073\) balanced products, so every float operation remains exact before reduction modulo \(251\).

## Authorized pilot sequence

The sole production launcher is the rank-engine agent. The coefficient preparation has fixed one seed, `202610201033452442`, over \(\mathbb F_{251}\); \(8544\) of the \(8568\) allowed perturbation coefficients are nonzero. The [preparation manifest](nonic-mixed-second-order-manifest.json) links the unchanged \(C_0\), original W/U bases, combined physical bases, and all coefficient hashes.

First run the new physical integration check:

```text
uv run --no-project python work/nonic-mixed-second-order-check.py
```

It uses actual cubic exterior forms on nine coordinates, with old charges zero on seven coordinates and one on two spectator coordinates. Two tiny physical fixtures exercise zero and nonzero Schur rank, physical kernel lifting, nontrivial permutations, the one-solve formula, and the incoming identity. The old physical summands have dimension \(42\) each. Native K, U, Z, and H₂ are compared with direct finite-field calculations.

After that check passes, run the following stages sequentially:

```text
uv run --no-project python work/nonic-mixed-second-order.py --stage kernel
uv run --no-project python work/nonic-mixed-second-order.py --stage factor
uv run --no-project python work/nonic-mixed-second-order.py --stage cross
uv run --no-project python work/nonic-mixed-second-order.py --stage coupling
```

Each stage has a hard \(300\)-second process-group limit. Source digests must still match the physical integration record. Existing output records cause refusal rather than an implicit rerun. Closed old certificates are checked for immutability. These commands are new production work; no additional old rank screen or coefficient seed search is authorized.

| Stage | Largest retained array | Planned peak and time |
| --- | --- | --- |
| Recover old `010` kernel | Raw S: \(483\,120\,400\) bytes; arrays are staged | Base arrays below roughly \(1\) GiB; expected below \(30\) seconds |
| Materialize old `211` solve factor | \(1\,530\,687\,376\) bytes | Approximately \(2\) GiB plus workspace; expected below \(30\) seconds |
| Construct literal G stream | Sparse triplets only | Tens of MB expected; below \(30\) seconds estimated |
| Form U, solve Z, form and rank H₂ | Same `211` factor; K is \(70\,884\,448\) bytes | Below \(3\) GiB expected; below \(60\) seconds estimated |

These are resource estimates derived from dimensions, staged allocations, and retained timings, not a new benchmark. Every individual array is below \(2\) GiB and the production peak plan is below \(6\) GiB on the \(24\) GiB machine. Actual elapsed time and resident memory are recorded by each stage.

If \(\operatorname{rank}H_2<442\), preserve every artifact and report the deficiency before any follow-up. No new seed is permitted automatically. Possible explanations include a subfamily radical, or a remaining kernel removable only by higher \(t^4\) terms. In particular, pure \(xy\) old cycles are annihilated by every permitted perturbation \(xF_x+yF_y\); their projection can be inspected if a defect occurs.

## Remaining mixed work

After the pilot, finish only mixed blocks whose required bound remains unproved. The next direct reuse candidate is \((00,b=2)\): complete the missing old `020` solve and Schur stage only as production preparation for that mixed block. If its old nullity already equals its incoming dimension four, the merged block needs no perturbation; otherwise use the same second-order construction with the full old `221` partner.

For the other pairs, literal common-coefficient factors or kernels must first be obtained. Where both kernels are nonzero, attempt the thin first-order matrix \(K_A^TGK_D\) before forming larger Schur terms. Where one old block is full, use the second-order kernel form above. Always carry the observed old nullity into the resource estimate instead of assuming it is small.

A useful common-coordinate transport can reuse a full saved partner. For example, choose perturbation charge \(\eta=(1,2,0,0,1)\) and the canonical full old partner \(\chi'=(1,1,b,1)\). Its mate is \((0,3,b,0)\), realizing type \(0O\). This permits reuse of the literal old `211` or `221` solve factor at the same \(C_0\), while only the missing mate is newly constructed. One coordinate permutation carrying \(\eta\) to \(1033\) then transports the entire coefficient pair and both physical bases into the selected family. This is future work, not an additional authorized pilot stage.

A direct merged-star fallback is not the first choice. Its selected B arrays occupy \(4.96\)–\(6.16\) GiB, and two unresolved residual squares exceed \(2\) GiB. The largest unresolved selected B is \(6\,343\,476\,480\) bytes. These do not fit the frozen one-array backend cap. Such a fallback needs a separately designed tiled implementation and a new explicit resource decision; splitting a large logical array into tiles does not by itself justify bypassing the current cap.
