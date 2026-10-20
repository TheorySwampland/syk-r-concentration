# Analytical plan for one merged nonic wall

Date: 2026-10-20. Status: analytical reduction and resource arithmetic only. No new source constructor, coefficient assignment, physical basis, matrix, rank, or job was prepared or launched.

The successful [old-wall pilot](nonic-five-fano-33-old-wall-result.md) suggests a direct merged wall that can bypass an explicit second-order construction. It includes every order of the perturbation in one physical matrix; invertibility of that matrix remains unproved.

## Character and pairing

For \(w=(0,0,1,1,0)\), the selected old character and its translate are

\[
\chi=(1,1,2,2,1),\qquad
\chi+w=(1,1,3,3,1).
\]

They are distinct modulo \(H_2\). Both old blocks have dimension \(37\,748\), common dimension \(288\), and incoming dimension zero. The old-family normalizer exchanges their types, but does not preserve an arbitrary literal coefficient assignment. The completed pilot therefore does not separately certify the translated block at the same sampled coefficient.

After adjoining \(w\), the full-block source coset on \(F_{28}\) is

\[
\{1122,\ 0033,\ 1133,\ 0022\}.
\]

The first two characters give the completed \(9437\)-dimensional \(29\)-variable factor; the second pair gives another factor of the same dimension. The merged degree-ten source has dimension

\[
d=18\,874=6524+12\,350,
\]

where \(6524\) monomials contain \(z\). The original merged \(33\)-variable block has dimension \(4d=75\,496\), and the same partial wedge form gives

\[
Q_{33,\mathrm{merged}}=Q_{29,\mathrm{merged}}\otimes J_4.
\]

Relative to the two old source blocks,

\[
Q_{29,\mathrm{merged}}=
\begin{pmatrix}
Q_{0,\chi}&T_D\\
T_D^{\mathsf T}&Q_{0,\chi+w}
\end{pmatrix}.
\]

The \(144\) old common vectors in the two \(29\)-variable factors must **remain in this matrix**. They are common only to the old coefficient family; deleting them would remove the modes the new coefficients are intended to lift.

## Shared coefficient

The surviving full-block coefficient characters are

\[
\{0000,\ 1111,\ 0011,\ 1100\}.
\]

Only \(C_{00}=C_{F,9}+zC_{F,8}\) contributes to the odd/odd partial factor. With

\[
Z(t)=1+7t^3+7t^4+t^7,\qquad
R(t)=t+3t^2+4t^3+4t^4+3t^5+t^6,
\]

the new character \(0011\), and likewise \(1100\), contributes

\[
[t^9]Z^2R^2=1518,\qquad
[t^8]Z^2R^2=781.
\]

For example, the second coefficient is \(46+14\cdot32+14\cdot17+49=781\). The complete surviving coefficient count is therefore

| Component | Old \(H_2\) part | Added coset part | Total |
| --- | ---: | ---: | ---: |
| \(C_{F,9}\) | 3,116 | 3,036 | 6,152 |
| \(zC_{F,8}\) | 1,059 | 1,562 | 2,621 |
| **Surviving \(C_{00}\)** | **4,175** | **4,598** | **8,773** |

The full \(33\)-variable enlarged family has \(13\,460\) coefficient positions, as recorded in the accepted eight-charge census. A future pilot must use one shared coefficient assignment on those positions and project its \(8773\) surviving records. The diagonal blocks, off-diagonal block, and four tensor copies cannot be sampled independently.

If the current old coefficient is retained, copy its \(6664\) values literally and assign the \(6796\) new positions once. Then the projected \(4175\) old values remain fixed and the \(4598\) new projected values are copied from that same extension. A direct rank certificate requires no separate full-rank premise for either diagonal block.

## Bounded numerical requirement

A future direct factor would occupy

\[
4d^2=1\,424\,911\,504\ {\rm bytes},
\]

within the existing three-GiB array cap. A conservative triplet bound is

\[
6524\cdot6152+12\,350\cdot8773
=148\,482\,198
\]

records, because a source containing \(z\) excludes every \(z\)-coefficient. The complete oracle would compare \(d^2=356\,227\,876\) entries.

| Retained or reserved object | Bytes |
| --- | ---: |
| Physical triplets, conservative bound | 1,484,821,980 |
| Full factor | 1,424,911,504 |
| Two mathematical order files | 150,992 |
| Source allowance | 16,777,216 |
| One worst failed identity residual | 3,562,278,760 |
| Metadata allowance | 67,108,864 |
| Untouched free reserve | 17,179,869,184 |
| **Fresh free space required** | **23,735,918,500** |

The factor peak plan with three GiB of workspace and \(64\) MiB of metadata is \(4\,713\,245\,840\) bytes. With the existing \(256\times1024\) tiled oracle and worst support bound, its peak plan is \(3\,595\,717\,908\) bytes, including one GiB of workspace. Both fit the existing eight-GiB process limit. The maximum integer dot bound is \(1\,179\,625\,000<2^{53}\). These arithmetic bounds do not establish that a stage will finish within \(300\) seconds.

Thus the direct merged matrix is a concrete alternative to explicit kernel projection and second-order solves. A successful full-rank certificate would eliminate the old common modes in this merged character block. Other enlarged-family characters and the global target would remain separate.
