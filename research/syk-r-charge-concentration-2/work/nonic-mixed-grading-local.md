# Mixed-grading local gate

Status: the old independent-Fano degree obstruction does not persist in the larger family retaining only the coupled rank-five grading on the two full blocks. All four character types have zero deficit in the exact local-degree support gate. This removes one obstruction; it is not a wall-rank calculation or an existence proof for the desired kernel bound.

## Retained subgroup

Let the two full seven-dimensional blocks have character spaces \(\mathbb F_2^3\oplus\mathbb F_2^3\), and fix nonzero characters \(v_1,v_2\). Every proposed quotient of the old rank-eleven grading by a relation with these first two components retains the rank-five subgroup acting only on these two blocks, with the constraint
\[
t_1\cdot v_1+t_2\cdot v_2=0.
\]
The other seventeen coordinates are unrestricted for this subgroup. Its invariant coefficient family is therefore larger than each proposed mixed rank-ten family, regardless of the remaining components of the relation.

Write \(A\) for the old zero-character local module and \(B=B_v\) for the old weight-\(v\) module. Their Hilbert polynomials are
\[
\begin{aligned}
A(t)&=1+7t^3+7t^4+t^7,\\
B(t)&=t+3t^2+4t^3+4t^4+3t^5+t^6.
\end{aligned}
\]
The invariant exterior algebra on the two blocks is
\[
R=(A\otimes A)\oplus(B\otimes B).
\]
The second summand is new. In particular, if \(z_i\) is the coordinate of character \(v_i\), then \(z_1z_2\) is now an invariant quadratic monomial.

This quadratic actor creates transitions absent from the independent grading. For example, if a Fano cubic monomial in the first block avoids \(z_1\), multiplication by \(z_1z_2\) moves its first local factor from \(A^3\) to \(B^4\). The old source supported in \(A^3\oplus A^7\) consequently has additional target sectors.

## Isotropic ideal

The local calculation in [finite moving-kernel local module](nonic-finite-moving-kernel-local.md) gives
\[
I=A^3\oplus A^7,\qquad
H=B^4\oplus B^5\oplus B^6,
\]
with
\[
IB=H,\qquad HB\subset A^7,\qquad I^2=IH=H^2=0.
\]
Hence
\[
J=(I\otimes A)\oplus(H\otimes B)
\]
is a square-zero ideal of \(R\).

Both \(I\) and \(H\) have dimension eight, while \(A\) and \(B\) each have dimension sixteen. Thus
\[
\dim J=256=\frac12\dim R.
\]
The invariant exterior algebra \(R\) has a perfect top-degree product pairing, so this square-zero ideal is self-annihilating.

The old isotropy therefore survives, but only after adding the paired high-degree \(B\) sector. The resulting degree-eleven source is too small to force a kernel by dimension. With seventeen unrestricted coordinates,
\[
\begin{aligned}
N&=[t^{11}]\,(A(t)^2+B(t)^2)(1+t)^{17}
=2{,}540{,}925,\\
U&=[t^{11}]
\left((7t^3+t^7)A(t)+(4t^4+3t^5+t^6)B(t)\right)(1+t)^{17}
=822{,}014.
\end{aligned}
\]
The isotropic dimension deficit is
\[
2U-N=-896{,}897,
\]
which gives no positive lower bound.

## Exact degree-support gate

The [small constructor](nonic-mixed-grading-local.py) computes the strongest capacitated Hall bound obtained by grouping basis vectors according to:

* Which old character sector in \(\{(\lambda_1,\lambda_2),(\lambda_1+v_1,\lambda_2+v_2)\}\) they occupy.
* Their exterior degrees in the two seven-dimensional blocks.
* Their remaining degree in the seventeen unrestricted coordinates.

The local adjacency is exact: the constructor enumerates disjoint source and actor subsets of seven coordinates and retains actor characters zero or \(v_i\). The two local actors must choose the same old-sector transition. The unrestricted-coordinate multiplicities are binomial coefficients. Integer maximum flow then tests the resulting degree-block support. No exterior multiplication matrix is assembled.

The local stabilizers of \(v_i\), together with interchange of the two blocks, give four character types. Here \(w\notin\{0,v\}\):

| Old representative | Number of quotient characters | Source dimension per character | Degree nodes per side | Maximum supported matching | Deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| \((0,0)\) | \(1\) | \(2{,}540{,}925\) | \(50\) | \(2{,}540{,}925\) | \(0\) |
| \((0,v)\) | \(1\) | \(2{,}536{,}578\) | \(44\) | \(2{,}536{,}578\) | \(0\) |
| \((0,w)\) | \(12\) | \(2{,}609{,}442\) | \(57\) | \(2{,}609{,}442\) | \(0\) |
| \((w,w)\) | \(18\) | \(2{,}682{,}306\) | \(70\) | \(2{,}682{,}306\) | \(0\) |

The orbit sizes sum to \(32\), and the weighted source dimensions sum to \(\binom{31}{11}=84{,}672{,}315\). The [exact record](nonic-mixed-grading-local.json) stores the support counts and matching values.

Reproduce with:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-mixed-grading-local.py
```

## Scope

A full supported matching says only that this local-degree partition has no dimension deficit. Actual matrix entries reuse coefficients and satisfy exterior-algebra identities, so their ranks can be smaller. Additional grading on the seventeen remaining coordinates can also create cuts absent in this larger family. Neither possibility is decided here.

The useful conclusion is that coupling the two full Fano factors genuinely removes the established independent-factor dimension obstruction. The added \(B\otimes B\) sector must be retained in any further analysis.
