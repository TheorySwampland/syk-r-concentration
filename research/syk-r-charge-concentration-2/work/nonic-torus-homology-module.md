# Local torus homology module

Status: exact rational local construction, with actions also reduced modulo \(32003\). The local calculation is complete; no full physical wall rank is asserted.

## Constructor

The [executable constructor](nonic-torus-homology-module.py) constructs

\[
H=\operatorname{Ann}(\phi)/(\phi),\qquad
\phi=z(x_1y_1+x_2y_2+x_3y_3)+x_1x_2x_3+y_1y_2y_3,
\]

using the coordinate order \(z,x_1,y_1,x_2,y_2,x_3,y_3\). Set

\[
w_1=(1,0),\qquad w_2=(0,1),\qquad w_3=(-1,-1),
\]

with \(x_i\) of weight \(w_i\), \(y_i\) of weight \(-w_i\), and \(z\) of weight zero.

Exact rational elimination is performed separately in each exterior degree and torus weight. The largest such monomial space has dimension five. The code chooses a basis for the incoming image, extends it to a basis for the outgoing kernel, and retains the additional vectors as literal exterior representatives for \(H\). It then multiplies each representative by each of the seven actual actor lifts from the [quotient constructor](nonic-torus-quotient-constructor.py), and reduces the resulting cycle modulo the actual incoming image.

The [saved record](nonic-torus-homology-module.json) contains all 19 nonzero weight modules, their rational representatives, and their rational and finite-field action matrices. Run:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-torus-homology-module.py --output research/syk-r-charge-concentration-2/work/nonic-torus-homology-module.json
```

The importable function `local_module(weight, prime=32003)` returns:

* `basis_degree`: physical degree of each homology basis state.
* `basis_rep`: each literal cycle as `(exterior_mask, coefficient_mod_prime)` pairs.
* `basis_rep_QQ`: the same cycles as `(exterior_mask, numerator, denominator)` triples.
* `action`: seven sparse action matrices, indexed by the existing actor order `1,z,p1,p2,p3,u,tau`; an entry is `(output_state,input_state,coefficient_mod_prime)`.
* `action_QQ`: the corresponding entries with rational numerator and denominator.
* `free_rank_polynomial`: the local multiplication-rank polynomial at the same weight.
* `z_rank` and `z_rank_QQ`: the finite-field and rational ranks of multiplication by \(z\).

## Character and action

The exact local outgoing ranks are

\[
1,7,21,7,1,0,0,0,
\]

and

\[
\operatorname{Hilb}(H)=27t^3+27t^4.
\]

The complete homology weight table is:

| Weight orbit | Orbit size | \(\dim H^3_\lambda=\dim H^4_\lambda\) | \(\operatorname{rank}(z:H^3_\lambda\to H^4_\lambda)\) |
| --- | ---: | ---: | ---: |
| \(0\) | 1 | 3 | 0 |
| \(\{\pm w_i\}\) | 6 | 2 | 2 |
| \(\{w_i-w_j:i\ne j\}\) | 6 | 1 | 0 |
| \(\{\pm2w_i\}\) | 6 | 1 | 1 |

Thus multiplication by \(z\) has total rank \(18\). At zero and long-root weights the module is a direct sum of trivial \(z\)-modules in degrees three and four. At short and doubled-short weights it is a sum of copies of the exterior algebra on \(z\), shifted to begin in degree three.

Every actor of local degree at least two acts as zero on \(H\), since its target homology degree is at least five. The code also checks this using the physical representatives and quotient reduction. The scalar actor is the identity.

For comparison, the corresponding quotient \(F=E/\operatorname{Ann}(\phi)\) has only the following weight types:

| Weight orbit | Rank polynomial \(f_\lambda(t)\) |
| --- | --- |
| \(0\) | \(1+t+3t^2+t^3+t^4\) |
| \(\{\pm w_i\}\) | \(t+2t^2+t^3\) |
| \(\{w_i-w_j:i\ne j\}\) | \(t^2\) |

These polynomials are recorded directly from the same rational outgoing matrices.

## Explicit symmetry transport

The required weight transport can be proved by literal signed coordinate permutations, without invoking a classification of the stabilizer.

For every permutation \(\sigma\in S_3\), choose \(s_i\in\{1,-1\}\) with

\[
\prod_i s_i=\operatorname{sgn}(\sigma).
\]

The transformation

\[
x_i\longmapsto s_i x_{\sigma(i)},\qquad
y_i\longmapsto s_i^{-1}y_{\sigma(i)},\qquad
z\longmapsto z
\]

fixes \(\sum_i x_i y_i\). It also fixes each of \(x_1x_2x_3\) and \(y_1y_2y_3\), because the permutation sign cancels the product of the \(s_i\). It therefore fixes \(\phi\), and permutes \(w_1,w_2,w_3\).

A second transformation is

\[
x_i\longmapsto y_i,\qquad
y_i\longmapsto x_i,\qquad
z\longmapsto-z.
\]

It changes the sign of \(\sum_i x_i y_i\), compensates through \(z\), and exchanges the two cubic volume terms. It fixes \(\phi\) and sends every weight to its negative.

These transformations normalize the displayed torus. They act transitively on each of the three nonzero weight sets in the homology table. The constructor shows that these and the zero weight exhaust all local weights. They also give precisely the three types in the \(F\)-table.

The transformations are defined over the integers with determinant \(\pm1\), so the same transport works modulo \(32003\). They need not preserve the seven chosen monomial actor representatives individually. They do preserve the full torus-invariant physical coefficient space; this is the appropriate space for the generic-intersection argument.

## Three-active reduction

Fix the unique inactive block \(j\), and let

\[
R=\bigotimes_{i\ne j}F_i\otimes\Lambda Z
\]

at any fixed weights of those factors. The three-active diagonal source and target are

\[
\Lambda^2\mathbb C^3\otimes(H_j\otimes R)^5
\longrightarrow
\Lambda^3\mathbb C^3\otimes(H_j\otimes R)^{11}.
\]

Filter this map by the physical degree of the \(H_j\) factor. Multiplication never lowers that degree. Write the relevant local components of each physical multiplier as

\[
b_i=b_i^{(0)}+z_jb_i^{(1)}+\text{terms of local degree at least two}.
\]

Only \(b_i^{(0)}\) contributes to a diagonal block of this filtration. It acts on \(H_j\) by a scalar, leaving its basis vector unchanged. Up to the usual three Koszul signs, the two diagonal maps are therefore

\[
\mu_2:(R^2)^{\oplus3}\longrightarrow R^8,\qquad
\mu_1:(R^1)^{\oplus3}\longrightarrow R^7,
\]

using the same three restricted six-forms \(b_i^{(0)}\). Their multiplicities are respectively \(\dim H_j^3\) and \(\dim H_j^4\). The \(z_jb_i^{(1)}\) terms can only contribute an off-diagonal map from the first source group to the second target group.

Consequently, injection of both \(\mu_2\) and \(\mu_1\) implies injection of the complete three-active map at every local homology weight, regardless of whether its \(z\)-action is zero or invertible. At zero weights of the three \(F\) factors and of the spectator pair, the relevant dimensions are

\[
\dim(R^1,R^2,R^7,R^8)=(4,16,222,222),
\]

so the two scalar matrices have sizes \(222\times12\) and \(222\times48\).

## Filtration sign and coefficient space

The signs in the [coupled filtration](nonic-coupled-filtration.md) can be fixed by identifying a tensor \(a_P\otimes m\) with the physical product \(a_Pm\), with all odd cubic generators written first in increasing order. Since every physical multiplier \(b_i\) has even total degree six,

\[
C(a_Pm)=\sum_i a_i b_i a_Pm
=\sum_i a_i a_P(b_im).
\]

Reordering the odd generators gives exactly the usual Koszul sign. This convention absorbs the signs that would otherwise arise from treating \(I_i\cong F_i[3]\) separately in each tensor factor.

For simultaneous weight-wise rank assertions, the finite intersections must first be taken in one common torus-invariant physical multiplier space. In that space all maps preserve weight, and injection of every weight block implies injection of the whole diagonal map. The explicit normalizer transformations above preserve this coefficient space, so they transport nonempty opens within it. A simultaneous point there then witnesses a nonempty full-rank open in the unrestricted physical multiplier space. Intersecting that unrestricted open with the separate generic third-layer injection open is valid.

Intersecting merely the individual domain-weight injection conditions in an unrestricted coefficient space would be insufficient: images of different weights could mix and cancel. The torus-invariant intermediate space avoids that issue.
