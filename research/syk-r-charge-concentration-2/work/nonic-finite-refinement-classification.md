# Finite refinement classification

Status: exact local quotient classification and sufficient incoming-injection criterion. **All \(1199\) nonzero refinement profiles are now excluded as wall-witness candidates** by the [single-Fano-factor obstruction](nonic-single-fano-obstruction.md), because every refinement retains a full Fano sign subgroup. The classification and incoming criterion below remain valid independently of that exclusion.

The rank-eleven binary grading has \(599\) nonzero even extra-row orbits under its coordinate normalizer, together with \(600\) odd extra-row orbits. Of the even orbits, \(129\) have an explicit incoming-injective coefficient obtained from three homogeneous Fano cubics. The other \(470\) are not decided by that particular incoming criterion; this historical screening distinction does not leave their wall-witness status unresolved.

The base grading is the one in [finite-character incoming injection](nonic-finite-character-incoming.md): two full seven-dimensional \(\mathbb F_2^3\) blocks, two seven-dimensional blocks projected to \(\mathbb F_2^2\), and spectator characters \(1,1,0\).

## Extension row

An additional binary row is a vector
\[
\delta\in\mathbb F_2^{31}.
\]
Adding any row of the existing eleven-dimensional row space \(H\) gives the same extended grading. Thus extensions are classified first in \(\mathbb F_2^{31}/H\), then under coordinate permutations normalizing the base grading. The zero quotient class does not increase the rank and must be excluded.

Every existing row has even Hamming weight. Therefore the parity of \(\delta\) is well defined on the quotient. Requiring
\[
\sum_{j=1}^{31}\delta_j=0
\]
keeps the total coordinate character zero, and hence retains the self-pairing alternating form on each character sector of the wall map.

## Full block

For a full block, the base row space is the three-dimensional binary simplex code \(H_{\mathrm{full}}\subset\mathbb F_2^7\). Its seven nonzero words all have weight four. The quotient has dimension four and sixteen elements.

Under \(\operatorname{GL}_3(\mathbb F_2)\), it has exactly four orbits:

| Type | Representative | Quotient orbit size | Row parity |
| --- | --- | ---: | ---: |
| \(F_0\) | \(0\) | \(1\) | \(0\) |
| \(F_1\) | One coordinate unit vector | \(7\) | \(1\) |
| \(F_6\) | All ones except one coordinate | \(7\) | \(0\) |
| \(F_7\) | All ones | \(1\) | \(1\) |

The seven unit classes are distinct because their pairwise differences have weight two and cannot be simplex words. Their complements give seven distinct even classes. Neither constant class occurs in these two sets, so the table exhausts all sixteen quotient elements. The group is transitive on the seven coordinate labels.

For implementation, \(F_6\) may equivalently be represented by two coordinates \(a,b\), rather than six coordinates: its difference from the complement of coordinate \(a+b\) is the simplex word supported on the complement of the Fano line \(\{a,b,a+b\}\).

## Partial block

Write the partial block as one neutral coordinate \(z\) and three nonzero character pairs
\[
(u_1,v_1),\quad(u_2,v_2),\quad(u_3,v_3).
\]
Let \(e=\delta_z\). A pair is mixed if its two extra bits differ. The local normalizer can swap the coordinates of each pair and permute the three pairs. Adding an existing row flips both bits in any chosen two pairs.

The charged-coordinate quotient has five orbits:

| Type | Pair-bit representative | Description | Quotient orbit size | Charged parity |
| --- | --- | --- | ---: | ---: |
| \(P_0\) | \(00,00,00\) | No mixed pair, even number of \(11\) pairs | \(1\) | \(0\) |
| \(P_1\) | \(11,00,00\) | No mixed pair, odd number of \(11\) pairs | \(1\) | \(0\) |
| \(M_1\) | \(01,00,00\) | One mixed pair | \(6\) | \(1\) |
| \(M_2\) | \(01,01,00\) | Two mixed pairs | \(6\) | \(0\) |
| \(M_3\) | \(01,01,01\) | Three mixed pairs | \(2\) | \(1\) |

When there is no mixed pair, adding a base row changes two constant pair bits and preserves their sum modulo two. This leaves the two types \(P_0,P_1\).

When at least one pair is mixed, any constant pair can be toggled by simultaneously toggling that pair and one mixed pair. A swap within the mixed pair restores its chosen orientation. Thus all constant pairs can be made \(00\), and only the number of mixed pairs remains. For mixed count \(k\ge1\), the quotient orbit size is
\[
\frac{\binom3k\,2^k\,2^{3-k}}4=2\binom3k.
\]
The five sizes sum to sixteen. The neutral bit \(e\) is independent, giving ten local orbits in the full five-dimensional partial-block quotient.

## Spectator and neutral coordinate

For the two charged spectator coordinates, adding the existing spectator row flips both bits. The only quotient invariant is their mixed bit
\[
s=\delta_x+\delta_y\in\mathbb F_2.
\]
The third spectator coordinate is neutral.

The three neutral coordinates—the neutral coordinate in each partial block and the neutral spectator coordinate—have the same base character. Their coordinates can therefore be permuted arbitrarily, even across the original region boundaries. Only the total number
\[
h\in\{0,1,2,3\}
\]
of extra ones on these three coordinates is needed in the global classification.

This neutral-coordinate permutation reduces the global search. Keeping a separate neutral bit attached to each partial block would retain unnecessary copies of equivalent refinements.

## Global orbit

A canonical extra-row orbit is specified by:

* An unordered pair of full-block types from \(\{F_0,F_1,F_6,F_7\}\): ten choices.
* An unordered pair of charged partial-block types from \(\{P_0,P_1,M_1,M_2,M_3\}\): fifteen choices.
* The spectator mixed bit \(s\): two choices.
* The total neutral-one count \(h\): four choices.

There are \(10\cdot15\cdot2\cdot4=1{,}200\) such orbits before imposing parity. If \(p_F,p_P\) are the sums of the table parities of the two chosen full and partial types, the even-row condition is
\[
p_F+p_P+s+h=0\pmod2.
\]
For each pair of unordered type choices, exactly four of the eight \((s,h)\) choices satisfy this equation. Hence there are \(600\) even orbits including the zero class, and
\[
\boxed{599}
\]
independent rank-twelve refinements with trivial determinant character.

These reductions exhaust the coordinate-permutation normalizer. The nonzero base-character configuration has two connected binary matroid components of seven distinct multiplicity-one characters, two components of three multiplicity-two characters, and one isolated multiplicity-two character. A character automorphism preserving the coordinate multiset can only interchange components of the same type. The corresponding internal automorphisms are the displayed general linear groups, together with permutations inside equal-character fibers. The three zero-character coordinates form their own freely permutable fiber.

## Homogeneous cubic criterion

Call a local cubic homogeneous if every one of its monomials has the same extra parity \(\kappa\in\mathbb F_2\), while its base character is zero. Here the required nondegeneracy is the explicit condition
\[
\phi:\Lambda^2W\overset{\sim}{\longrightarrow}\Lambda^5W.
\]
It also implies injection in degrees zero and one, as proved in the incoming note.

### Full block criterion

In a full block, all base-invariant cubics are sums of the seven Fano line monomials. The seven \(3\times3\) character blocks in the local degree-two multiplication map show that nondegeneracy requires every line coefficient to be nonzero. Thus all seven line extra parities must agree.

The line parity is zero on simplex rows and one on the all-one row. Conversely, if all line parities agree, subtract that common parity times the all-one row. The remaining row has zero sum on every Fano line, so its values satisfy
\[
\delta(a+b)=\delta(a)+\delta(b)
\]
and are a linear functional on \(\mathbb F_2^3\). Therefore only two full-block types admit a homogeneous nondegenerate cubic:

| Type | Cubic parity |
| --- | ---: |
| \(F_0\) | \(0\) |
| \(F_7\) | \(1\) |

The types \(F_1,F_6\) do not admit one.

### Partial block criterion

Set \(p_i=u_iv_i\). Every base-invariant local cubic is a combination of the three monomials \(zp_i\) and the eight monomials selecting one coordinate from each of the three charge pairs.

The base-zero degree-two weight space has basis \(p_1,p_2,p_3\). Its symmetric multiplication pairing is a \(3\times3\) zero-diagonal matrix whose off-diagonal entries are the signed coefficients of \(zp_1,zp_2,zp_3\). Its determinant is twice their product. Thus nondegeneracy forces all three of these coefficients to be nonzero.

Let \(s_i\) be the mixed bit of pair \(i\). The extra parity of \(zp_i\) is \(e+s_i\). Homogeneity therefore forces
\[
\kappa=e+s_1=e+s_2=e+s_3.
\]
The mixed count must be zero or three.

If there are no mixed pairs, write \(b\) for the sum modulo two of their constant bits. The transverse cubic monomials all have extra parity \(b\), while the \(zp_i\) have parity \(e\). One must have \(b=e\). Otherwise a homogeneous cubic containing all \(zp_i\) is divisible by \(z\), and annihilates every two-form \(z\alpha\), making it degenerate.

If all three pairs are mixed and \(e=1\), the augmented local labels become the seven nonzero elements of \(\mathbb F_2^3\). An invariant Fano cubic then supplies a nondegenerate cubic with \(\kappa=0\). The case \(e=0\) differs, up to pair swaps, by adding the all-one row and has a nondegenerate cubic of parity one.

The complete list is:

| Charged type | Required neutral bit | Cubic parity |
| --- | ---: | ---: |
| \(P_0\) | \(e=0\) | \(0\) |
| \(P_1\) | \(e=1\) | \(1\) |
| \(M_3\) | Either \(e\) | \(1+e\) |

The charged types \(M_1,M_2\) admit no homogeneous nondegenerate cubic for either neutral bit.

## Incoming certificate

Suppose three of the four local blocks admit homogeneous nondegenerate cubics \(\phi_i,\phi_j,\phi_k\), and
\[
\kappa_i+\kappa_j+\kappa_k=0.
\]
Then
\[
C_0=\phi_i\phi_j\phi_k
\]
is invariant under the refined rank-twelve grading. The tensor multidegree argument in the incoming note proves
\[
\operatorname{rank}(C_0:\Lambda^2V\to\Lambda^{11}V)=465.
\]
Thus incoming injection holds generically in that refined invariant coefficient space.

For a global canonical orbit, the neutral bits may be assigned to the two partial blocks and the spectator in every way with total \(h\). It suffices that one such assignment admit the cubic product. The neutral-coordinate normalizer then transports the coefficient to any chosen representative of the same orbit.

The resulting finite criterion certifies \(130\) of the \(600\) even orbits including zero, hence \(129\) of the \(599\) genuine refinements:

| Unordered full-block types | Certified even orbits, including the zero extension where applicable |
| --- | ---: |
| \(F_0,F_0\) | \(31\) |
| \(F_0,F_7\) | \(31\) |
| \(F_0,F_1\) | \(12\) |
| \(F_0,F_6\) | \(12\) |
| \(F_7,F_7\) | \(28\) |
| \(F_7,F_1\) | \(8\) |
| \(F_7,F_6\) | \(8\) |
| Every other unordered full pair | \(0\) |

This count uses only the displayed local tables: enumerate the fifteen unordered charged-partial pairs and the eight \((s,h)\) values, impose even total parity, try the at most three neutral-bit placements of total \(h\), and look for a usable three-block subset with even cubic-parity sum.

Failure of this sufficient criterion does not establish an incoming obstruction. An invariant nine-form using other local degrees, or a sum of cubic products that are not individually homogeneous, may still give incoming injection.
