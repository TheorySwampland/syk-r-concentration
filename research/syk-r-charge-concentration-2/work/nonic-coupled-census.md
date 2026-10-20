# Coupled cubic census at the nonic wall

Date: 2026-10-20. Author: Lacia research team. Status: exact dimension census and partial generic injectivity theorem; no full wall-rank witness. This is an exploratory derivation, not an independent review.

## Result

For a nonic coefficient on a 31-dimensional space, the wall source is \(E^{11}\), and the current requested raw kernel bound is \(920\). Consider disjoint cubic generators \(a_i\in\Lambda^3V_i\), with \(\sum_i\dim V_i=31\), and allow all coefficients

\[
C=\sum_{i=1}^k a_i b_i\in J^9,\qquad
b_i\in E^6,\qquad
J=(a_1,\ldots,a_k).
\]

The multipliers \(b_i\) are arbitrary six-forms on the complete space. The coefficient family therefore allows coupling between every block.

An exhaustive census of all 391 partitions into blocks of size at least three leaves exactly eight partitions compatible with the common-kernel bound \(920\). Every surviving partition has actual common annihilator zero in degree eleven, using the exact local generic profiles. Their dimensions are:

| Block partition | \(\dim(J^2)^{11}\) | \(\dim(J^3)^{11}\) | One-active second-layer dimensions, in block order |
| --- | ---: | ---: | --- |
| \(7+7+7+10\) | 931677 | 1860 | \(18528,18528,18528,24765\) |
| \(7+7+8+9\) | 929598 | 1860 | \(19221,19221,19221,24765\) |
| \(7+8+8+8\) | 912966 | 1860 | \(24765,24765,24765,24765\) |
| \(3+6+7+7+8\) | 1209336 | 4074 | \(738,5676,12408,12408,12408\) |
| \(3+7+7+7+7\) | 1275090 | 4128 | \(0,5676,5676,5676,5676\) |
| \(4+6+7+7+7\) | 1209336 | 4074 | \(738,5676,12408,12408,12408\) |
| \(3+3+3+7+7+8\) | 1429122 | 6798 | \(738,738,738,9585,9585,9585\) |
| \(3+3+4+7+7+7\) | 1429122 | 6798 | \(738,738,738,9585,9585,9585\) |

For every one of these eight actual ideals, generic multiplication by \(C\in J^9\) is injective on \((J^3)^{11}\). The elementary coefficient-incidence bound is

\[
\binom{17}{6}=12376.
\]

The same argument gives simultaneous injection on every one-active second-layer subspace for the partition \(3+7+7+7+7\) and for both six-block partitions. In either six-block case it also gives injection on each two-active second-layer subspace supported on a pair among the first three small blocks: each such subspace has dimension \(5676\).

The four-block partition \(7+8+8+8\) minimizes the size of the entire second layer. The five-block partition \(3+7+7+7+7\) minimizes the largest one-active subspace and admits its full one-active conclusion with the elementary incidence bound alone. These are different optimization criteria; neither is a full wall-rank witness.

The separate [singleton incidence continuation](nonic-singleton-incidence.md) supplies the missing singleton bounds: a rank bound \(27248\) for the three four-block partitions, and \(18382\) for the two five-block partitions whose largest singleton dimension is \(12408\). Together with the elementary cases above, this establishes simultaneous injection on every one-active second-layer subspace for all eight architectures, on the stated local geometric opens. It is not needed for the elementary claims in this note.

All dimensions are reproduced by [the executable census](nonic-coupled-census.py) and [its exact output](nonic-coupled-census.json):

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-coupled-census.py
```

## Local profile

Let \(f_n(t)\) record the outgoing ranks of multiplication by the chosen local cubic. The exact generic profiles used for \(3\le n\le10\) are:

| \(n\) | Coefficient list of \(f_n(t)\), starting in degree zero |
| ---: | --- |
| 3 | \(1\) |
| 4 | \(1,1\) |
| 5 | \(1,4,1\) |
| 6 | \(1,6,6,1\) |
| 7 | \(1,7,21,7,1\) |
| 8 | \(1,8,28,28,8,1\) |
| 9 | \(1,9,36,80,36,9,1\) |
| 10 | \(1,10,45,119,119,45,10,1\) |

Explicit forms \(e_{123}\) in dimensions three and four, \(e_1(e_{23}+e_{45})\) in dimension five, and \(e_{123}+e_{456}\) in dimension six attain their displayed profiles. The profiles for dimensions seven, nine and ten follow from the existing [rational local certificate](coupled-cubic-local-certificate.json) and exterior duality. For dimension eight, reuse its seven-dimensional cubic with one spectator variable. Its rank polynomial is exactly \((1+t)f_7(t)\), which attains the dimension upper bound in every degree.

The universal nine-variable rank defect is the exceptional cubic result in [Lundqvist–Nicklasson, Proposition 4.4](https://arxiv.org/html/1803.03563v1#S4). This makes the nine-variable profile a generic maximum, not only a witnessed lower rank. Every other displayed profile reaches the elementary dimension, square-zero or parity upper bound.

These are actual rational local coefficient choices. No new local matrix and no global wall matrix is required for this census.

## Common annihilator

Write \(K_i=\operatorname{Ann}_{E_i}(a_i)\), where \(E_i=\Lambda V_i\). Since the operators act on separate tensor factors,

\[
\operatorname{Ann}_E(J)=\bigotimes_i K_i.
\]

This follows by choosing a complement to each local kernel and decomposing the tensor product by kernel and complement positions. A tensor lies in every extended local kernel precisely when all its positions are local kernel positions.

In degree eleven, this is also the exact common kernel of the family \(J^9\). If \(a_i\alpha\ne0\), its degree is fourteen, and multiplication by a suitable six-form remains nonzero. Thus \(\alpha\) is not killed by every coefficient \(a_i b_i\).

The first nonzero local annihilator degrees for dimensions \(3,4,5,6,7,8,9,10\) are respectively

\[
1,1,1,2,3,3,3,3.
\]

The sums of these starting degrees are at least twelve for each of the eight surviving partitions. Thus their common degree-eleven annihilator is exactly zero. For \(3+7+7+7+7\), it starts in degree thirteen.

For larger blocks the census uses the universal lower bound

\[
k_n(d)\ge
\max\left\{
0,\;
\binom nd-\binom n{d+3},\;
\binom{n-3}{d-3},\;
\binom nd-\binom n{d+3}+\binom{n-3}{d+3}
\right\}.
\]

Here \(k_n(d)\) is the cubic-kernel dimension. The incoming and next outgoing ranks each admit the indicated monomial minor; square-zero multiplication then gives the bound. When \(n=2d+3\) and \(d\) is odd, the middle pairing is alternating, so the bound is raised to the next integer having the parity of \(\binom nd\). The exact generic profiles replace this bound for \(n\le10\).

The common-annihilator lower bound is the coefficient of \(t^{11}\) in the product of the local kernel lower-bound polynomials. Exhaustive partition enumeration gives:

| Cubic block count | Partition count | Minimum forced common kernel | Surviving partition count |
| ---: | ---: | ---: | ---: |
| 1 | 1 | 3108105 | 0 |
| 2 | 13 | 139788 | 0 |
| 3 | 52 | 4197 | 0 |
| 4 | 94 | 0 | 3 |
| 5 | 101 | 0 | 3 |
| 6 | 71 | 0 | 2 |
| 7 | 38 | 27216 | 0 |
| 8 | 15 | 183708 | 0 |
| 9 | 5 | 183708 | 0 |
| 10 | 1 | 649539 | 0 |

An unused spectator may be assigned to one block, so it does not create an omitted partition. The local bounds hold for every cubic of the given block dimension, including a nongeneric cubic that ignores the spectator.

## Exact ideal-layer dimension

Split each actual square-zero cubic complex as a graded vector space:

\[
E_i=F_i\oplus I_i\oplus H_i,\qquad
I_i=a_iF_i,
\]

where \(a_i:F_i\to I_i\) is an isomorphism with degree shift three. The three Hilbert polynomials are

\[
f_i(t),\qquad
\iota_i(t)=t^3f_i(t),\qquad
h_i(t)=(1+t)^{n_i}-(1+t^3)f_i(t).
\]

In the tensor product, \(J^j\) is exactly the direct sum of states with at least \(j\) positions of type \(I\). This is a statement about the actual local multiplication modules. It does not replace the wall coefficient by unrelated matrices.

For a set \(S\) of active positions, put

\[
L_S=(J^2)^{11}\cap\bigcap_{j\notin S}\ker a_j.
\]

Its dimension is the coefficient of \(t^{11}\) in the sum of all tensor-state polynomials having at least two \(I\) positions and permitting an \(F\) position only inside \(S\). This is the finite dynamic-programming count implemented in the script. Taking \(S\) to be all positions gives the full second layer; taking \(S=\{i\}\) gives the one-active table.

For four blocks of size at least seven, every \(H_i\) starts in degree at least three. At physical degree eleven, \(J^3\) can therefore only have three \(I\) positions, one \(F\) position, and total free-base degree two. Hence

\[
\dim(J^3)^{11}
=4[t^2]\prod_i f_i(t)
=4\binom{31}{2}
=1860.
\]

The remaining partitions are counted by the same exact state rule, including their homology in lower degree.

## Coefficient incidence

Fix any one of the eight actual ideals and a fixed source subspace \(T\subset E^{11}\). Because the common degree-eleven annihilator is zero, every nonzero \(\alpha\in T\) has some \(a_i\alpha\ne0\). This is a nonzero fourteen-form. A nonzero monomial coefficient gives

\[
\operatorname{rank}\left[
E^6\longrightarrow E^{20},\quad
b_i\longmapsto b_i a_i\alpha
\right]\ge\binom{17}{6}=12376.
\]

For completeness, this minor can be seen by choosing a nonzero degree-fourteen monomial of \(a_i\alpha\), restricting source monomials to its 17-variable complement, and projecting targets to monomials containing its complete support. Only the selected coefficient contributes to this square block, which is diagonal up to exterior signs.

The complete multiplier space is \(B=(E^6)^k\). For each \([\alpha]\in\mathbb P(T)\), the equation \(C\alpha=0\) imposes at least \(12376\) independent linear conditions on \(B\). If

\[
\dim T\le12376,
\]

the incidence dimension is strictly smaller than \(\dim B\). Its projective projection is closed, so generic \(C\) is injective on \(T\). The map \(B\to J^9\) is surjective, and the rank property depends only on \(C\), so this conclusion holds on a nonempty open in the actual coefficient space \(J^9\).

Apply this argument to \(T=(J^3)^{11}\) and to every one- or two-active subspace whose recorded dimension meets the bound. Finite intersections of these nonempty opens remain nonempty. This proves all elementary positive statements above for one and the same coefficient.

The same argument gives incoming injection. Every nonzero \(\beta\in E^2\) has some \(a_i\beta\ne0\), now a five-form, and its multiplier evaluation has rank at least

\[
\binom{26}{6}=230230>\dim\mathbb P(E^2)=464.
\]

Thus a further nonempty open has

\[
\operatorname{rank}(C:E^2\longrightarrow E^{11})=465.
\]

This open intersects every open already obtained.

## Remaining wall

The complete source dimension is \(\binom{31}{11}=84672315\). The results exclude selected movable kernel strata and fix the incoming rank; they do not control the full kernel. Injection separately on the listed subspaces does not imply injection on their sum.

The wall pairing \(Q_C(u,v)=\operatorname{top}(uCv)\) on \(E^{11}\) is alternating. Its radical is the actual wall kernel, and it contains the incoming image \(CE^2\). On the incoming-injection open, quotienting by that image leaves an alternating pairing of dimension \(84671850\), whose nullity is the actual degree-eleven cohomology. The requested raw bound \(920\) is therefore equivalent on this open to cohomology at most \(455\); alternating parity sharpens these bounds to raw nullity at most \(919\) and cohomology at most \(454\).

Establishing that remaining bound requires a new argument controlling the other wall directions. Neither the vanishing common annihilator nor the partial incidence theorem establishes it.
