# Nonic finite refinement obstruction

Status: proved by an exact monomial-support argument and character parity. Refining the spectator charges in the current finite grading gives \(670\) unavoidable degree-eleven cohomology classes and raw wall kernel at least \(1135\), exceeding the parity-effective target \(919\).

## Refined family

Keep the two full Fano charge regions and two projected charge regions of the [finite character construction](nonic-finite-character-census.json). Replace the final spectator charge list \((1,1,0)\) in \(\mathbb F_2\) by \((1,2,3)\) in \((\mathbb F_2)^2\). The new character group is \(G'=(\mathbb F_2)^{12}\). Its full invariant nine-form space has dimension \(7044\).

The character-only gate appears favorable: the largest wall block shrinks from \(44564\) to \(24372\), and the alternating parity lower bound is \(238\) genuine classes. However, the refined coefficient space has a nonzero common annihilator.

The [executable census](nonic-finite-refinement-census.py) and [exact record](nonic-finite-refinement-census.json) preserve all \(432\) common-annihilator source monomials, their characters, the unique obstructing support profile, and every parity contribution. No wall matrix was allocated.

## Common annihilator

Consider a degree-twenty available set with region sizes

$$
(7,7,2,2,2).
$$

Both full Fano regions are entirely available. In each projected region, choose two coordinates having distinct nonzero charges. There are \(12\) such pairs: choose two of the three nonzero charges, then choose one of the two coordinates carrying each charge. In the spectator region, choose any two of its three coordinates.

The only invariant subset degrees available in a full Fano region are

$$
\{0,3,4,7\}.
$$

Each of the three chosen two-coordinate regions has no nonempty invariant subset. Hence the possible total invariant degrees within the available set are

$$
\{0,3,4,7\}+\{0,3,4,7\}
=\{0,3,4,6,7,8,10,11,14\}.
$$

Degree nine is absent. The complementary degree-eleven monomial therefore wedges to zero with every invariant physical nine-form.

The number of these monomials is

$$
1\cdot1\cdot12\cdot12\cdot3=432.
$$

The exact support census shows that this is the only failing available-degree profile. Thus the common annihilator has dimension exactly \(432\), not just at least \(432\). To see why a monomial census determines the entire common annihilator, fix any invariant coefficient monomial: multiplication by it sends distinct disjoint source monomials to distinct target monomials. A nonzero coefficient of a source linear combination can therefore be detected whenever its support admits an invariant degree-nine complement.

These \(432\) monomials have zero character in both full regions, nonzero character in both projected regions, and nonzero spectator character. There are

$$
3\cdot3\cdot3=27
$$

such characters, with \(16\) annihilator monomials in each. None occurs in \(E^2\): a nonzero charge in each of these three independent regions requires at least three exterior factors. Consequently all \(432\) classes survive the incoming boundary quotient.

## Disjoint parity contribution

On a nonempty open with incoming rank \(465\), each character contributes at least

$$
\bigl(\dim E^{11}_\chi-\dim E^2_\chi\bigr)\bmod2
$$

cohomology classes, because the wall matrix is alternating. The refined character census gives precisely three contributing type orbits:

| Nonzero full-region count | Nonzero projected-region count | Spectator character | Character count |
| ---: | ---: | --- | ---: |
| 2 | 0 | Zero | 49 |
| 1 | 0 | Nonzero | 42 |
| 2 | 0 | Nonzero | 147 |
| Total | | | 238 |

Every one has zero projected-region character, whereas all common-annihilator characters have nonzero character in both projected regions. The two contributions are disjoint. Therefore

$$
\dim H^{11}\ge432+238=670
$$

on the incoming-injective open, and

$$
\dim\ker(C:E^{11}\to E^{20})\ge465+670=1135.
$$

The incoming-injective open is nonempty: the product of three invariant local stable cubics used in the [finite character proof](nonic-finite-character-census.md) does not involve the spectator coordinates and remains invariant under this refinement.

Both bounds extend throughout the invariant coefficient space by upper semicontinuity of cohomology dimension and raw-kernel dimension. In particular, special coefficients with smaller incoming rank cannot supply a smaller raw wall kernel.

## Consequence

This spectator refinement cannot meet the desired raw bound \(919\). The unrefined \(G=(\mathbb F_2)^{11}\) family has zero common annihilator and remains the active finite-grading candidate. Its [coordinate-star calculation](nonic-finite-star-reduction.md) uses the original spectator charges \((1,1,0)\).
