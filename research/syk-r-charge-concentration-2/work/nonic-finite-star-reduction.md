# Nonic finite star reduction

Status: the first complete character-wall certificate passed. For one actual invariant nine-form over \(\mathbb F_{251}\), the \(15808\times28756\) coordinate-star block has row rank \(15808\), with selected maximal-minor determinant \(202\). Its \(12948\)-dimensional Schur matrix is also invertible, with determinant \(75\). The complete \(44564\)-dimensional character-wall matrix is therefore invertible, with determinant \(202^2\cdot75=108\pmod{251}\).

The later [universal degree obstruction](nonic-finite-wall-obstruction.md) excludes this coefficient family and its extension with free spectators. The exact reduction below remains valid; the [partial rank ledger](nonic-finite-wall-certificate.md) records the stopped batch.

## Family

Give the \(31\) exterior coordinates charges in \(G=(\mathbb F_2)^{11}\), using five independent coordinate regions:

* Two seven-dimensional regions have charges \(1,2,3,4,5,6,7\) in separate copies of \((\mathbb F_2)^3\).
* Two seven-dimensional regions have charges \(1,2,3,0,1,2,3\) in separate copies of \((\mathbb F_2)^2\).
* The three spectator coordinates have charges \(1,1,0\) in a final \(\mathbb F_2\).

The parameter space consists of all invariant physical nine-forms

$$
C=\sum_{\substack{|S|=9\\\bigoplus_{i\in S}q_i=0}}c_S e_S.
$$

It has dimension \(11485\). This is not restricted to the earlier coupled cubic ideal. The [finite character census](nonic-finite-character-census.json) contains \(18\) symmetry orbits of source characters and verifies that the total charge of the exterior top form is zero.

For a character \(\chi\), multiplication \(C:E^{11}_\chi\to E^{20}_\chi\) is represented by the alternating form

$$
Q_C(\alpha,\beta)=\operatorname{top}(\alpha C\beta)
$$

on \(E^{11}_\chi\): every character is its own negative. The matrix entry for two disjoint exterior monomials is the signed coefficient of their degree-nine complement; intersecting monomials pair to zero.

## Coordinate star

Fix a coordinate \(e_v\), and let \(W\subset E^{11}_\chi\) be spanned by monomials containing \(e_v\). Let \(U\) be spanned by the remaining monomials. Then \(W\) is isotropic for every \(C\), since any two of its elements have a common exterior factor. In the ordered basis \(W,U\), the full wall form has matrix

$$
A_C=
\begin{pmatrix}
0&B\\
-B^{\mathsf T}&D
\end{pmatrix}.
\tag{1}
$$

Write \(r=\dim W\), \(u=\dim U\), \(n=r+u\). If \(B\) has row rank \(r\), choose \(r\) pivot columns \(P\subset U\), and write the remaining columns as \(Q\). Thus

$$
B=(B_P\ B_Q),\qquad
T=B_P^{-1}B_Q,\qquad s=\dim Q=n-2r.
$$

Replacing the \(Q\)-basis by \(Q-PT\) makes it orthogonal to \(W\). The resulting residual alternating matrix is

$$
S=
D_{QQ}
-T^{\mathsf T}D_{PQ}
+D_{PQ}^{\mathsf T}T
+T^{\mathsf T}D_{PP}T.
\tag{2}
$$

The block on \(W\oplus P\) is nondegenerate. Further adding \(W\)-components makes the residual basis orthogonal to \(P\), without changing (2), because it is already orthogonal to \(W\). Therefore

$$
\operatorname{rank}A_C=2r+\operatorname{rank}S.
\tag{3}
$$

This reduction retains the actual coefficient \(C\) and all correlations among matrix entries. It makes no generic independence assumption about the entries of \(B,D\), or \(S\).

## Incoming boundary

For other characters, a coordinate star can contain forced incoming boundaries. If a coordinate \(e_w\ne e_v\) has charge \(\chi+q_v\), then

$$
C(e_v e_w)\in W\cap\ker Q_C.
$$

Such a vector prevents full row rank when nonzero. The planned stars therefore require that \(E^1_{\chi+q_v}\) be zero when \(\chi\ne0\), or consist only of \(e_v\) when \(\chi=0\). This is a necessary preliminary gate, not a sufficient row-rank theorem.

Once \(B\) has full row rank, the Schur coordinates of any kernel vector are particularly simple. Write that vector in the ordered basis \(W,P,Q\) as \((w,p,q)\). Its pairing with \(W\) gives

$$
B_Pp+B_Qq=0,\qquad p=-Tq.
$$

The residual kernel coordinate is therefore its original \(Q\)-coordinate \(q\). The projection \(\ker A_C\to\ker S\) is an isomorphism, because the eliminated block \(W\oplus P\) is nondegenerate.

In particular, to retain the actual incoming space \(C E^2_\chi\), project its physical coefficient matrix onto the selected original \(Q\)-rows. Independent row pivots of this projected matrix specify coordinates whose deletion from both rows and columns of \(S\) removes exactly the known incoming radical without changing the rank. No extra solve or assumed independence of the incoming vectors is needed; their actual projected rank is checked directly.

## Nonzero spectator character

All nine character types with nonzero spectator character have a simpler direct reduction, including the three with incoming boundaries.

Write the two charged spectator coordinates as \(x,y\), and put \(V_0=V/\langle x,y\rangle\). Every invariant coefficient has the form

$$
C=\beta+xy\gamma,\qquad
\beta\in\Lambda^9V_0,\quad\gamma\in\Lambda^7V_0.
$$

The source with nonzero spectator character is

$$
x(\Lambda^{10}V_0)_\lambda
\oplus
y(\Lambda^{10}V_0)_\lambda.
$$

Each summand is isotropic, and they have equal dimension. Taking \(W\) to be the first and \(U\) the second gives

$$
A_C=
\begin{pmatrix}0&B\\-B^{\mathsf T}&0\end{pmatrix},
\qquad
\operatorname{rank}A_C=2\operatorname{rank}B.
\tag{4}
$$

The term \(xy\gamma\) acts as zero on this entire source. Thus one exact square-\(B\) rank certifies the complete wall block, whether or not \(B\) is invertible. A Schur calculation and the row-full-rank preliminary gate are unnecessary.

For the three nonzero-spectator types having incoming dimensions \(6,4,2\), respectively, the expected minimal nullities of \(B\) are \(3,2,1\). Such defects account exactly for the incoming space and do not constitute additional cohomology. The remaining six nonzero-spectator types have no incoming boundary and require invertible \(B\) for zero cohomology.

The resulting preferred plan is nine direct square-\(B\) calculations for nonzero spectator character and nine star-plus-Schur calculations for spectator character zero. The [star census](nonic-finite-star-census.json) preserves the exact dimensions and coordinate-choice data; the already certified character-\(329\) star is retained at its original coordinate \(v=0\).

## First case

Choose nonzero character \(1\) in each of the four local regions and zero spectator character. With bit offsets \(0,3,6,8,10\), this is global character \(329\). The character orbit contains \(441\) elements, and

$$
\dim E^{11}_{329}=44564,\qquad \dim E^2_{329}=0.
$$

Thus there is no incoming boundary in this character block.

Coordinate \(v=0\), the first coordinate of the first full seven-dimensional region, gives

$$
r=15808,\qquad u=28756,\qquad s=12948.
$$

At prime \(251\), a native row-major float matrix for \(B\) occupies exactly

$$
4ru=1818299392\text{ bytes}=1.6934232711791992\text{ GiB}.
$$

The residual matrix \(S\), if reached, would occupy \(4s^2=670602816\) bytes. The complete \(44564\times44564\) wall matrix is not allocated.

For comparison, the absolute minimum coordinate star comes from either charged spectator coordinate and has \(r=10036\), \(u=34528\), but leaves \(s=24492\). Coordinate \(0\) is used because the larger admissible rectangular certificate gives a substantially smaller residual problem.

The single authorized row-rank calculation for \(B\) completed in \(14.872\) seconds. It used a \(600\)-second execution limit and a \(2\)-GiB matrix cap. The dense matrix occupied \(1.693\) GiB; the measured process peak was \(2.588\) GiB including the native rank engine's workspace.

The [rank record](nonic-finite-star-rank.json) reports rank \(15808\) and selected maximal-minor determinant \(202\) modulo \(251\). The [manifest](nonic-finite-star-manifest.json) and [coefficient record](nonic-finite-star-coefficient.json) preserve the actual coefficient tuple, bases, and sparse-entry digest. The native factor array is retained under the research unit's temporary directory, with digest `93e4c717f3a0eaa6005ef952e3da106402474297e59bf137e090b9549c7f116b`, for a subsequent solve and Schur calculation. The same rank job was not repeated.

The [saved-factor solve](nonic-finite-star-solve.json) subsequently took \(5.782\) seconds. The [Schur construction and rank record](nonic-finite-star-schur-rank.json) reports residual rank \(12948\), determinant \(75\), and complete physical wall rank \(44564\), with determinant \(108\). Construction and ranking of the residual took \(19.992\) seconds, with peak process memory \(2.724\) GiB. The residual alternating identity and the same-coefficient provenance were retained; neither the rectangular rank nor the complete wall matrix was recomputed.

## Constructor

All monomials are represented by \(31\)-bit support masks. Character addition is bitwise XOR. A split into \(15\) and \(16\) coordinates enumerates the required degree and character bases from at most \(2^{15}+2^{16}\) half-masks, rather than traversing all degree-eleven monomials.

The coefficient list contains every invariant degree-nine support with one fixed finite-field coefficient. For a source mask, the constructor scans these supports, retains the disjoint ones, and computes the complementary row mask and exterior sign. Each resulting wall entry has a unique degree-nine complement, so distinct coefficient supports do not create duplicate entries.

Only entries between the coordinate star and its complement are emitted for the first job. The sparse stream format is little-endian unsigned \(32\)-bit row, unsigned \(32\)-bit column, and unsigned \(16\)-bit residue. The native rank engine allocates only the rectangular matrix.

## Scope

The certified rectangular rank and invertible Schur matrix prove full rank in the \(44564\)-dimensional character-\(329\) wall block, both over \(\mathbb F_{251}\) and for the corresponding characteristic-zero specialization. The [direct square-block certificate](nonic-finite-case-221-result.md) additionally proves full rank in the \(40384\)-dimensional character-\(1353\) block. These two certificates do not by themselves establish the full wall bound; the other sixteen canonical character types must still be controlled.

If a complete character-block minor is eventually nonzero, coordinate permutations realizing the charge-group automorphisms transport its open condition to the other characters in its orbit. Such opens must be intersected inside the common invariant physical coefficient space before drawing a simultaneous full-wall conclusion.
