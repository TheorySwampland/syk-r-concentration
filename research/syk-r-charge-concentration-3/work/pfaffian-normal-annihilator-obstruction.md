# The degree obstruction to annihilator-built normal tests

Date: 2026-10-28. Status: the proposed second dual family is zero, and the same degree obstruction excludes every positive-length Omega-word family built from the corresponding entrywise common annihilator. The statements are uniform in q and retain the spectator and arbitrary scalar coefficient dependence.

The unit [entry](../ENTRY.md) was reread in full. The new [adjacent primitive theorem](spin-compound-adjacent-primitive.md) is used as an input, without re-review. It places the remaining raw source in the ideal generated jointly by the three actual body forms. This note checks a proposed new dual-test construction against its required physical degree.

## Current source and the proposed second family

Let

$$
q=2h+1\ge3,\qquad
r=h+1,\qquad
\dim Z=4r=2q+2,\qquad
W=Z\oplus\mathbb Cz.
$$

Write

$$
\mathcal L=(B_+,B_0,B_-)\subset\Lambda W
$$

for the full three-generator ideal. Its degree-(q−1) part is the summed image

$$
B_+\Lambda^{q-3}W+
B_0\Lambda^{q-3}W+
B_-\Lambda^{q-3}W.
$$

It is not the image of one chosen scalar two-form.

For generic framed ternary nets and odd q at least seven, the accepted whole-source inclusion is

$$
\ker\!\left[
\Lambda^2\Omega_0:
\Lambda^2U\otimes\Lambda^{q-1}Z
\to
\Lambda^2U^*\otimes\Lambda^{q+3}Z
\right]
\subseteq
\Lambda^2U\otimes
\bigl(
B_+\Lambda^{q-3}Z+
B_0\Lambda^{q-3}Z+
B_-\Lambda^{q-3}Z
\bigr).
\tag{1}
$$

Consequently the previous raw standard-channel test is blind on the entire remaining raw source in this range. Its eta-closed subfamily is blind there as well. This does not make every actual normal compression zero.

The proposed next dual vector has the form

$$
b_X=\Omega_0X+X^{\mathsf T}\Omega_0,
\qquad
X_{ij}\in
\operatorname{Ann}(\mathcal L^3)^{q-2}.
\tag{2}
$$

It is alternating and has the required dual physical degree q. Formally,

$$
\Omega_0b_X\Omega_0
=
\Omega_0^2X\Omega_0+
\Omega_0X^{\mathsf T}\Omega_0^2.
\tag{3}
$$

Each term contains three actual body-form factors, so the entrywise annihilator condition would indeed make (3) zero. The issue is that its coefficient space is zero.

## The actual symplectic form and its injection range

The fixed body form

$$
B_0=\frac12\sum_i
\bigl[
(e_i a)\wedge(f_i b)
+(e_i b)\wedge(f_i a)
\bigr]
$$

is nondegenerate on Z. Thus Z is a symplectic vector space of dimension 2m with

$$
m=q+1.
$$

For any nondegenerate two-form beta on such a space, exterior Lefschetz linear algebra gives

$$
\boxed{
\beta^k:\Lambda^d Z\longrightarrow\Lambda^{d+2k}Z
\text{ injective whenever }d+k\le m.
}
\tag{4}
$$

One direct verification uses a Darboux basis. Wedge multiplication by beta, contraction by its inverse bivector, and their grading commutator form an sl2 triple on the exterior algebra. Each finite Lefschetz string has nonzero raising maps through its midpoint, which gives (4). At d=m−k the map is an isomorphism onto degree m+k.

Since B_0 has no spectator factor,

$$
\Lambda^dW=\Lambda^dZ\oplus z\Lambda^{d-1}Z
$$

is preserved by every power of B_0. Equation (4) applies separately to the two summands. In particular,

$$
\boxed{
B_0^k:\Lambda^dW\longrightarrow\Lambda^{d+2k}W
\text{ is injective if }d+k\le q+1.
}
\tag{5}
$$

A negative exterior degree denotes the zero space. The two spectator sectors cannot cancel one another under this map.

## The proposed triple-annihilator coefficient is zero

For the coefficient degree in (2),

$$
d=q-2,\qquad k=3,\qquad d+k=q+1.
$$

Thus B_0 cubed is injective on Lambda to the q−2 of W. On the pure Z summand it is the exact middle Lefschetz isomorphism; on the spectator summand its source degree is one lower and the map is still injective.

Because B_0 cubed belongs to the ideal power L cubed, this proves

$$
\boxed{
\operatorname{Ann}_{\Lambda W}(\mathcal L^3)^{q-2}=0.
}
\tag{6}
$$

Consequently X and b_X in (2) are zero. Their raw normal pairing is identically zero, and their raw blind source is the whole source. They observe no part of L modulo L squared.

This conclusion precedes every eta condition. Imposing the correct condition eta b_X equal to zero, and then dividing by incoming eta boundaries in degree q, leaves the same zero family. No replacement of eta b_X equal to zero by eta X equal to zero was used.

For comparison, for q at least seven the accepted contraction-space theorem makes the first nonzero common triple-annihilator occur one degree later. The nonzero two-contraction space of the middle body socle lies in degree q−1 and is killed by L cubed; see [the full primitive detector](pfaffian-all-primitive-detector.md). But multiplying such a coefficient by one Omega gives degree q+1, not the dual degree q needed here. That shift does not repair (2).

## Every positive Omega-word length has the same obstruction

Consider any proposed dual family of physical degree q in which each term has j occurrences of Omega_0 and a coefficient tensor X, with j at least one. Scalar auxiliary matrices, transposes, contractions of auxiliary indices, and finite sums are allowed. Every Omega occurrence contributes physical degree two, so the required coefficient degree is

$$
d=q-2j.
\tag{7}
$$

A sufficient entrywise condition for the two further Omega factors in Q_0b to annihilate every term separately would be

$$
X_{\mathrm{entry}}\in
\operatorname{Ann}(\mathcal L^{j+2})^{q-2j}.
\tag{8}
$$

If d is negative, this coefficient space is already zero. Otherwise use k=j+2 in (5):

$$
d+k=q-2j+j+2=q-j+2\le q+1
\qquad(j\ge1).
$$

Hence B_0 to the j+2 is injective in the required coefficient degree. Since that power belongs to L to the j+2,

$$
\boxed{
\operatorname{Ann}_{\Lambda W}
(\mathcal L^{j+2})^{q-2j}=0
\qquad\text{for every }j\ge1.
}
\tag{9}
$$

This proves that the entire positive-word hierarchy based on (8) is empty. It is not merely a failure of its first nontrivial member.

The spectator was retained in (5). Arbitrary polynomial, rational, or formal scalar parameter dependence does not alter the conclusion: the injective maps in (5) are fixed linear maps over the base field, with a linear left inverse on their image, so extension of the scalar coefficient ring preserves injectivity.

At j=0, condition (8) becomes the nonzero degree-q common annihilator of L squared, which is the original standard-channel construction. Its existence is therefore consistent with (9). The accepted source inclusion (1), rather than a degree obstruction, is what makes that original test blind on the remaining source.

## Scope of the failure

The argument excludes an entrywise common-annihilator ansatz. It does not exclude an actual dual kernel b for which

$$
\Omega_0b\Omega_0=0
$$

arises from cancellations between correlated auxiliary matrix terms. In particular, it does not show that every solution of (3) has X equal to zero when the stronger entrywise condition in (2) is removed.

A replacement family must retain such correlated Omega-dependent cancellations, or introduce a different operation with its full correction terms. Applying body contractions to a higher-degree coefficient is not covered by (9), but those contractions do not commute with body multiplication and would require their actual commutator corrections.

The completed conclusion is the uniform zero statement (9). The remaining normal-rank problem is unchanged: the actual even source lies in the full three-generator ideal, the first standard test is blind there, and a genuinely new dual family must be constructed without the empty coefficient spaces in (8).
