# Complete nonic wall character census

Status: complete exact character and orbit count for the rank-nine torus in the [coupled nonic construction](nonic-coupled-filtration.md). The count also records the symmetry-forced kernel from the [effective exterior-module obstruction](nonic-wall-character-obstruction.md). This is not a full physical rank certificate.

## Result

The \(T^9\)-invariant family cannot supply the required raw kernel bound \(920\). Every invariant physical nine-form, including every \(C=\sum_{i=1}^4a_i b_i\) with invariant physical six-forms \(b_i\), has

\[
h_C^{11}\ge29208.
\]

The existing incoming-injection witness and rank semicontinuity strengthen this to the uniform raw bound

\[
\dim\ker(C:E^{11}\longrightarrow E^{20})\ge29673.
\]

Dropping just the spectator torus still forces raw kernel at least \(12345\). Allowing unrestricted coefficients on one entire local seven-dimensional block, while retaining the other three local tori, still forces raw kernel at least \(1221\). The initial [obstruction proof](nonic-wall-character-obstruction.md) identifies actual effective exterior modules and includes the incoming-boundary argument; the [cyclic-module extension](nonic-wall-reduction.md) also retains zero-character local Frobenius factors and strengthens its bounds. These conclusions concern full coefficient families, not only one seed.

The complete [JSON record](nonic-wall-character-census.json) has all seventy canonical cases, including their weights, orbit cardinalities, source dimensions, incoming dimensions, complete ideal-layer dimensions, and reduced sizes. The [executable census](nonic-wall-character-census.py) uses only integer polynomial arithmetic:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-wall-character-census.py
```

## Local character

Write \(W_i=\langle z_i,x_{i1},y_{i1},x_{i2},y_{i2},x_{i3},y_{i3}\rangle\), with the cubic \(a_i\) from the coupled construction, and put \(Z=\langle x,y,z_0\rangle\) for the three spectator variables. The four local weight types and their exterior characters are:

| Type | Representative | Number of weights | Exterior character \(E_\lambda(t)\) |
| --- | --- | ---: | --- |
| \(0\) | \((0,0)\) | 1 | \(1+t+3t^2+5t^3+5t^4+3t^5+t^6+t^7\) |
| \(S\), short | \((1,0)\) | 6 | \(t+2t^2+3t^3+3t^4+2t^5+t^6\) |
| \(L\), long | \((1,-1)\) | 6 | \(t^2+t^3+t^4+t^5\) |
| \(D\), double short | \((2,0)\) | 6 | \(t^3+t^4\) |

Here the two basic local weights are \((1,0),(0,1)\), and the third \(x\)-weight is \((-1,-1)\). The spectator zero-weight character is \(1+t+t^2+t^3\); each of its two nonzero weight characters is \(t+t^2\).

The local decomposition used in the prior filtration certificate gives

\[
E_\lambda(t)=(1+t^3)F_\lambda(t)+H_\lambda(t),
\]

with

| Type | \(F_\lambda(t)\) | \(H_\lambda(t)\) |
| --- | --- | --- |
| \(0\) | \(1+t+3t^2+t^3+t^4\) | \(3t^3+3t^4\) |
| \(S\) | \(t+2t^2+t^3\) | \(2t^3+2t^4\) |
| \(L\) | \(t^2\) | \(t^3+t^4\) |
| \(D\) | \(0\) | \(t^3+t^4\) |

No new local rank verification is required for this census: these are the characters already used in the certified ideal filtration.

## Complete orbit rule

A canonical case is a composition

\[
c_0+c_S+c_L+c_D=4
\]

together with spectator type \(e=0\) or \(e=1\), where \(e=1\) represents either nonzero spectator weight. There are

\[
\binom73\cdot2=70
\]

cases. The normalizer and block-permutation orbit has cardinality

\[
\frac{4!}{c_0!c_S!c_L!c_D!}\,
6^{c_S+c_L+c_D}\,
\begin{cases}1,&e=0,\\2,&e=1.\end{cases}
\tag{1}
\]

The sum of (1) over all seventy cases is \(3\cdot19^4=390963\), the number of all possible torus characters in the exterior algebra. Exactly sixty-seven cases occur in degree eleven. The three absent cases are \((D,D,D,D;e=0)\), \((D,D,D,D;e=1)\), and \((L,D,D,D;e=1)\), whose minimum degrees exceed eleven. The degree-eleven source occupies \(376707\) individual weights.

For a specified ordered tuple of local types, let \(E_\lambda(t)\) be the product of its four local exterior characters and the chosen spectator character. Then

\[
\dim E^{11}_\lambda=[t^{11}]E_\lambda(t),
\qquad
\dim E^2_\lambda=[t^2]E_\lambda(t).
\tag{2}
\]

Exterior duality and opposite-weight symmetry give \(\dim E^{11}_\lambda=\dim E^{20}_\lambda\) in every case.

## Ideal layer and physical reduction

For each local factor write \(E=F\oplus H\oplus I\) as a graded vector space, with \(I\cong F[3]\). The exact character of the \(j\)-th associated ideal layer is

\[
\operatorname{Hilb}\bigl((\operatorname{gr}_J^jE)_\lambda;t\bigr)
=
\sum_{S\subseteq\{1,2,3,4\}}
\binom{|S|}{j}\,t^{3j}\,
\operatorname{Hilb}(\Lambda Z_{\lambda_Z};t)
\prod_{i\in S}F_{\lambda_i}(t)
\prod_{i\notin S}H_{\lambda_i}(t).
\tag{3}
\]

Terms with \(|S|<j\) are zero. Summing the degree-eleven coefficients of (3) over \(j\ge2\) gives

\[
j_\lambda=\dim(J^2)^{11}_\lambda.
\]

On the already proved nonempty open where \(C\) is injective on \(J^2\) and on \(E^2\), the incoming radical has dimension \(i_\lambda=\dim E^2_\lambda\). It is disjoint from \(J^2\). Moreover \(J^2\) is isotropic for the wall pairing, because \(C\in J\) and \(J^5=0\). Removing its hyperbolic partner and the incoming radical leaves the square reduced block size

\[
r_\lambda=\dim E^{11}_\lambda-2j_\lambda-i_\lambda.
\tag{4}
\]

For a nonzero weight, the pairing couples \(\lambda\) and \(-\lambda\); their equal \(j_\lambda\) dimensions account for the factor two in (4). For the zero weight the same formula is ordinary alternating-form reduction.

| Quantity | Sum over all individual weights | Maximum at one weight |
| --- | ---: | ---: |
| \(E^{11}\) | 84672315 | 31623 |
| Incoming \(E^2\) | 465 | 23 |
| \((J^2)^{11}\) | 912966 | 2906 |
| Reduced size \(r_\lambda\) | 82845918 | 25788 |

The maximum of every displayed quantity occurs at weight zero. The full invariant physical six-form space has dimension \(1635\); four independently chosen multipliers therefore have \(6540\) scalar parameters before the map \((b_i)\mapsto\sum_i a_i b_i\) identifies redundant parameters.

The zero-character raw matrix is alternating of odd size \(31623\). Its incoming radical already has odd dimension \(23\), and its reduced size is the even number \(25788\). Thus ordinary zero-weight parity supplies no additional reduced kernel. It would be incorrect to impose this same parity test separately on every nonzero character merely from opposite-weight duality.

## Forced effective parity

Three nonzero-character orbit families have additional structure beyond their character dimensions. Their complete physical weight modules identify with shifted supercommutative algebras whose effective source degree is odd. The induced multiplication pairing is therefore alternating even at a nonzero weight. This is an explicit module calculation, not an assumption that the coefficient is invariant under a Weyl-group element.

| Local pattern | Spectator type | \(E^{11}_\lambda\) | \(E^2_\lambda\) | \((J^2)^{11}_\lambda\) | Number of weights | Forced \(H^{11}\) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| \(L,L,D,D\) | zero | 5 | 0 | 0 | 7776 | 7776 |
| \(L,L,L,D\) | nonzero | 5 | 0 | 0 | 10368 | 10368 |
| \(L,L,L,L\) | zero | 35 | 0 | 0 | 1296 | 1296 |
| Total | | | | | 19440 | 19440 |

Each listed block has odd dimension and hence at least one kernel vector. The weight spaces are distinct and absent from \(E^2\), so all these vectors survive in cohomology. This proves a construction obstruction before any large wall-matrix computation.

Retaining local zero-character factors strengthens this count. The algebra \(E_{i,0}\) is itself Frobenius of socle degree seven: the complement of a zero-weight monomial also has zero weight, and the top pairing is nondegenerate. It is the regular module of the local invariant algebra. Therefore it can be tensored with the long and doubled-short cyclic modules in the same argument.

For a pattern containing no short type, set

\[
m=2c_L+3c_D+e,\qquad r=11-m.
\]

Its complete physical weight module is a degree-\(m\) shift of a Frobenius algebra of socle degree \(31-2m\). The wall pairing on its effective degree \(r\) is alternating when \(r\) is odd. The following additional odd-dimensional cases have no incoming degree-two space:

| Local pattern | Spectator type | Effective source degree | \(E^{11}_\lambda\) | Number of weights |
| --- | --- | ---: | ---: | ---: |
| \(0,0,0,D\) | nonzero | 7 | 1329 | 48 |
| \(0,0,L,L\) | zero | 7 | 1129 | 216 |
| \(0,L,L,D\) | nonzero | 3 | 37 | 5184 |
| \(0,L,D,D\) | zero | 3 | 37 | 2592 |
| \(0,D,D,D\) | nonzero | 1 | 5 | 1728 |
| Additional total | | | | 9768 |

Thus the eight disjoint orbit families force \(19440+9768=29208\) cohomology dimensions. The generic incoming \(465\)-space is disjoint from these weights, giving raw kernel at least \(29673\); closedness extends the bound throughout the coefficient family. This is the stronger count stored in `forced_h11_cyclic_frobenius`. The older field `forced_h11_effective_pairing` preserves the three-pattern count for traceability.

The remaining fifty-nine nonzero-source canonical cases have no additional lower bound asserted by this census. A zero value in either field does not assert injectivity.

## Symmetry scope

The retained \(T^9\) symmetry is too restrictive despite the successful second-ideal-layer certificate. Dropping only the spectator factor remains too restrictive, and completely releasing only one local torus factor also remains too restrictive. Within the strategy of retaining whole independent local tori, at least two local factors must be released.

A diagonal subtorus can break several local symmetries with fewer character relations. The present count does not exclude every such subtorus, and it does not certify any larger family. A future construction must account for how the displayed forced modules mix after symmetry is reduced.
