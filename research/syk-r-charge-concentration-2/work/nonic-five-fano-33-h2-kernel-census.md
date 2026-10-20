# Common-kernel location for the nonic five-block perturbation

Date: 2026-10-20. Author: Lacia research team.

Status: new exact character and support counts for a possible perturbative architecture. No physical coefficient, actual coefficient kernel, multiplication rank, or coupling minor has been computed.

The best four-charge family has a common degree-twelve kernel of dimension \(78\,624\), concentrated in **four normalizer orbits and 360 quotient characters**, with at most **288 dimensions in one character**. Among its 26 inequivalent extra charge directions, exactly two remove the common annihilator. Both pair common-kernel spaces of total dimension at most **576**. This identifies a possible continuation through old character blocks, while leaving the actual old kernels and their physical coupling unresolved.

## Old family

Use the \(33\)-variable coordinate architecture of the [first family](nonic-five-fano-33-route.md), with four full Fano blocks and the partial block \(\{3,4,5,6,7\}\). Put

\[
a=(1,1,1,1,0),\qquad b=\tau=(0,0,0,0,3),\qquad
H_2=\langle a,b\rangle.
\]

Since \(\tau\in H_2\), the old affine coefficient coset is \(H_2\) itself:

\[
\mathcal C_{H_2}=\bigoplus_{\eta\in H_2}(\Lambda^9V)_\eta,
\qquad \dim\mathcal C_{H_2}=6664.
\tag{1}
\]

It is the minimizing case `w585` of the [four-charge gate](nonic-five-fano-33-four-charge-gate.md). Its old quotient grading has rank thirteen. Let

\[
A_\chi=\bigcap_{C\in\mathcal C_{H_2}}
\ker\!\left(B_C|_{(\Lambda^{12}V)_\chi}\right),
\qquad k_\chi=\dim A_\chi,
\tag{2}
\]

where \(B_C(x,y)=\operatorname{top}(x\wedge C\wedge y)\) and \(\chi\in G/H_2\).

The spaces \(A_\chi\) are common kernels of an entire coefficient family. They are not asserted to be the complete kernels of one coefficient.

## Normalizer class

Within the natural block coordinate group, the normalizer of \(H_2\) fixes \(a\) and \(b\) separately: their supports in the four full blocks and the partial block distinguish them. It consists of the four local stabilizers of label \(1\), permutations of the four full blocks, and the partial-block stabilizer of the deleted pair \(\{1,2\}\).

For the full characters, record the counts \((n_0,n_1,n_O)\), where \(O\) is any of the other six labels. Adding \(a\) exchanges \(n_0,n_1\); choose \(n_0\le n_1\). There are nine full types, with multiplicity

\[
m_{\rm full}=
\frac{4!\,6^{n_O}}{n_0!n_1!n_O!}
\begin{cases}
1,&n_0<n_1,\\
\tfrac12,&n_0=n_1.
\end{cases}
\tag{3}
\]

Modulo \(b\), the three partial types have representatives \(r=0,1,4\) and multiplicities \(1,1,2\). Thus there are \(9\cdot3=27\) quotient-character classes, accounting for all \(8192\) characters. Removing the zero class gives the 26 inequivalent extra directions used below.

## Exact common-kernel count

The common kernel is monomial, by the argument in the [support proof](nonic-five-fano-33-common-annihilator.md#exact-gate). For a fixed old source character \(c=(c_1,\ldots,c_5)\), its complementary support has local characters \(c_i\) on a full block and \(c_5+3\) on the partial block.

The [new script](nonic-five-fano-33-h2-kernel-census.py) therefore restricts the local complement enumeration to those characters before convolving attainable coefficient degrees. Across the four full blocks it keeps the degree sets for coefficients of local charge zero everywhere and of local charge one everywhere separately. On the partial block, coefficient charges \(0,3\) are independently allowed for either branch. This gives the exact common-kernel count in each old character. Summing the four characters in each \(H_2\)-coset gives \(k_\chi\).

Only the following four quotient-character orbits have nonzero common kernel:

| Full count \((n_0,n_1,n_O)\) | Partial \(r\) | Character multiplicity | Wall dimension | Incoming dimension | \(k_\chi\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| \((0,3,1)\) | 1 | 24 | 37,356 | 4 | 84 |
| \((0,3,1)\) | 4 | 48 | 41,268 | 8 | 84 |
| \((1,2,1)\) | 1 | 72 | 36,488 | 0 | 144 |
| \((0,2,2)\) | 1 | 216 | 37,748 | 0 | 288 |

Their weighted sum is

\[
24(84)+48(84)+72(144)+216(288)=78\,624.
\tag{4}
\]

The other 23 orbits have zero common kernel, which does not imply a nonsingular actual old wall. Subtracting the incoming dimension character by character sharpens the old-family cohomology lower bound to

\[
h_C^{12}\ge
24(84-4)+48(84-8)+72(144)+216(288)
=78\,144
\tag{5}
\]

for every \(C\in\mathcal C_{H_2}\).

The [integer record](nonic-five-fano-33-h2-kernel-census.json) contains all 27 orbit records, accounts for the complete wall dimension \(\binom{33}{12}=354\,817\,320\), and accounts for all \(\binom{33}{3}=5456\) incoming dimensions. The largest old wall has dimension \(47\,766\). Consequently a single raw float32 coordinate-star cross array has the dimension-only bound

\[
4r(d-r)\le d^2\le47\,766^2
=2\,281\,590\,756\ {\rm bytes}
<2.125\ {\rm GiB}.
\tag{6}
\]

This bound excludes factor arrays, Schur arrays and workspace. It establishes no rank or production memory plan.

## Extra charge direction

The [eight-charge gate](nonic-five-fano-33-eight-charge-gate.md) treats

\[
\mathcal C_{H_3}
=\bigoplus_{\eta\in H_2+\langle w\rangle}(\Lambda^9V)_\eta.
\tag{7}
\]

Exactly two of the 26 directions have zero common degree-twelve annihilator:

| Extra direction \(w\) | Encoded label | Full coefficient dimension | New coefficient dimension |
| --- | ---: | ---: | ---: |
| \((0,1,1,1,0)\) | 584 | 13,557 | 6,893 |
| \((0,0,1,1,0)\) | 576 | 13,460 | 6,796 |

Modulo \(H_2\), these split the four full blocks into \(1+3\) or \(2+2\) groups. They remove the fixed common-annihilator obstruction; no physical rank statement follows. Some other directions have small positive common kernels below the raw target, so failure of the zero-common-kernel gate alone does not exclude every other direction as a small-corank witness.

An extra coefficient \(D\) of old quotient charge \(w\) pairs old characters \(\chi\) and \(\chi+w\). The largest paired common spaces have dimensions \(288+288=576\) in both candidates, and the largest common-space coupling rectangle has

\[
288^2=82\,944
\]

entries, or \(331\,776\) bytes in float32. These sizes describe only the fixed spaces in (2).

The exact pair counts are:

| Common dimensions \((k_\chi,k_{\chi+w})\), unordered | Direction 584 | Direction 576 |
| --- | ---: | ---: |
| \((0,0)\) | 3844 | 3820 |
| \((0,84)\) | 36 | 48 |
| \((0,288)\) | 108 | 144 |
| \((84,84)\) | 9 | 0 |
| \((84,144)\) | 18 | 24 |
| \((144,144)\) | 27 | 24 |
| \((288,288)\) | 54 | 36 |

The record contains the corresponding pair counts and maxima for all 26 directions, with literal representatives for the largest pairs.

## Perturbative scope

Fix an actual \(C_0\in\mathcal C_{H_2}\), and let

\[
K_\chi=\ker B_{C_0,\chi},\qquad A_\chi\subseteq K_\chi.
\]

For \(C(t)=C_0+tD\), the first-order form on the actual old kernel pairs \(K_\chi\) with \(K_{\chi+w}\):

\[
\begin{pmatrix}0&P_\chi\\P_\chi^{\mathsf T}&0\end{pmatrix},
\qquad
P_\chi=B_D|_{K_\chi\times K_{\chi+w}}.
\tag{8}
\]

An actual rank-\(s\) minor on the smaller common spaces \(A_\chi\times A_{\chi+w}\) would give rank at least \(s\) for \(P_\chi\), hence at least \(2s\) rank gain in this pair over the rational-function field. The displayed dimensions supply no such minor.

Indeed, the first-order form restricted to the common space alone has rank at most

\[
2\sum_{\{\chi,\chi+w\}}\min(k_\chi,k_{\chi+w})
=
\begin{cases}
43\,416,&w=584,\\
31\,680,&w=576.
\end{cases}
\tag{9}
\]

Its radical therefore has dimension at least \(35\,208\) or \(46\,944\), respectively. These are bounds on the restriction to the common space only. They are not lower bounds for the radical on the full actual kernel: vectors in \(K/A\) can pair with a common vector, and higher Schur terms can lift a first-order residual. Thus direction 584 has a more balanced common-space pairing, without a proved advantage for the actual physical rank.

The old incoming image \(I_0=C_0\wedge\Lambda^3V\) lies in the radical of \(B_D|_{K(C_0)}\). For \(x\in K(C_0)\),

\[
B_D(C_0u,x)=\pm\operatorname{top}(uD(C_0x))=0.
\]

The first-order form accordingly descends to actual old cohomology. Neither a common-space count nor a zero common annihilator removes this incoming image.

The next mathematical requirement is a controlled actual old coefficient kernel and a nonzero physical coupling or higher-order minor. The present counts support exploring that perturbation while retaining the rank-thirteen old blocks; they do not authorize or require a full factorization of a rank-twelve merged wall.

## Proposed next gate

The smallest concrete coupling question uses direction 584 and the old quotient characters

\[
\chi=(2,0,0,0,1),\qquad
\chi+w\equiv(3,0,0,0,1)\pmod{H_2}.
\tag{10}
\]

Both have common dimension \(84\), old wall dimension \(37\,356\), and incoming dimension \(4\). A future source preparation can enumerate just these two common monomial spaces from the charge-filtered complement description, without enumerating either complete wall basis. For \(D\) in the new \(6893\)-dimensional coefficient space, its exact restricted matrix is

\[
T_D(e_S,e_T)=\operatorname{top}(e_S\wedge D\wedge e_T).
\tag{11}
\]

Each of its \(84^2=7056\) entries is either zero or a signed occurrence of an actual allowed coefficient parameter. Repeated occurrences must use the same parameter. The first gate is whether this literal coefficient family has a nonzero coupling minor; a support matching alone would not settle that question.

This is a proposal, not an executed basis construction or matrix calculation. Two lists of \(84\) support masks and one \(84\times84\) symbolic index-and-sign table would be far below \(1\) MiB; a single float32 table would occupy \(28\,224\) bytes. It would need no old wall factor, no inverse, and no rank-twelve merged array. A physical minor here would supply a genuine perturbative rank-gain mechanism, while leaving the complete actual old kernel, its incoming quotient, and the other character pairs as separate obligations.

Direction 576 remains a second candidate. Its common-space pairs are less balanced by (9), so direction 584 gives the smaller initial experiment with a balanced \(84\times84\) pair. Neither comparison proves that direction 584 gives a better final physical wall rank.

## Record

The old-character count and all 26 common-space pairing censuses took \(0.283\) seconds and approximately \(28.7\) MB peak resident memory. The eight-charge gate uses only similarly bounded local-subset calculations. No physical exterior basis, wall matrix, random coefficient, numerical rank, or dependency write was used.

Reproduction of the old-character and pairing count:

```sh
uv run --no-project --no-config --offline python research/syk-r-charge-concentration-2/work/nonic-five-fano-33-h2-kernel-census.py --output research/syk-r-charge-concentration-2/work/nonic-five-fano-33-h2-kernel-census.json
```

With the newly completed nonic \(N=32\) gap, the lower-gap premise of the [\(N=34\) action target](nonic-gap-propagation.md#next-wall-target) is available. These candidate support calculations supply no \(N=34\) wall witness and establish no further RC dimension or universal result.
