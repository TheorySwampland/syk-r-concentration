# Fresh review of quadratic Lefschetz inheritance and quintic dimensions 24 and 25

Date: 2026-10-01. Reviewer: `/root/scaling_fresh_review`.

Verdict: **PASS for the complete frozen source.** Conditional on the separately established existence of a strong form in the next dimension, the four-spectator construction and weighted cone propagate bottom quadratic injectivity by four variables. The accepted strong quintics in dimensions 5, 9, 13, 17, and 21 satisfy all required premises. This proves an actual 24-variable GCW witness, a 25-variable spectator witness, and generic GCW and RC in both dimensions. Combined with the previously accepted range, the quintic coverage is every `5<=N<=25`.

The source does not construct a strong quintic on 25 variables, prove the next induction premise, settle dimension 26, or resolve the universal RC goal. No source correction is required.

## 1. Source binding, independence, and accepted inputs

The complete source was read and its SHA-256 verified:

    quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md
    cb046634bcffec9632f2c784f90f41d6ed3b6dffdf61febfe2e49b5df3bddeb3

This reviewer received the intended audit scope before the source was frozen but did not read a draft, audit a proof fragment, or contribute a derivation. The first assignment was paused before the source was opened. The present full audit began only after the resumed assignment and frozen source binding. Thus the review is independent of the author, the agent that independently rediscovered the argument, and the preliminary conceptual checks disclosed in the source.

The following complete input sources were read and their current hashes verified:

| Input | SHA-256 |
|---|---|
| `q5-canonical-nine-auxiliary-form.md` | `ef661cbd4cc410a22ab027c075d8838d15861233566da3309e03674a4bb8db0f` |
| `q5-restricted-C9-C13.md` | `4e68be223ad95ea26633befdf1ebcd0cbd5d5ade4f0b760409f93aae5ded1c40` |
| `q5-restricted-C13-C17-existence.md` | `6473f7495ae9d9b681eb4bc723cb6cc75ae568eab284ed0a58e06f36edacfa4f` |
| `q5-so3-complete-baseline-and-strong21.md` | `b38205550bc6d8b15a8024e5929fc25f19465a2af423cafbf9ba52ca0bda279a` |
| `quintic-three-auxiliary-quadratic-port-criterion.md` | `80c3b51b5abe2add0c578e09afd834017b9eb6eefea6b4303e107e7a79d5a23c` |
| `quintic21-three-reductions-fresh-review.md` | `b523a4c47a8f47932988157d09196b7ac5d67ea4642cf12b1f7177764bea2fd4` |

The already completed strong-seed reviews were also read in full and their present hashes checked:

| Accepted review | SHA-256 |
|---|---|
| `q5-canonical-nine-auxiliary-independent-review.md` | `98506bded9457b55778181f81132f7754644c515ea1db1d715da2d8ee4fc26d7` |
| `q5-C13-literal-independent-review.md` | `a3299e88908cb9efa73b1c3c70fd890b3c435a25132f2e35724bd1e1202262c3` |
| `q5-restricted-C13-C17-independent-review.md` | `f711cd40d4e5806ce0c8f7813268edf510733948de431ab5be04c275158306b4` |
| `q5-so3-strong21-assembly-independent-review.md` | `99df693e2e41beac709dddd9170c574d30690d1eadc5e3301a1507cbab350222` |

The earlier historical source hashes retained by the dimension-9 and dimension-17 reviews are correctly distinguished from their later status/formatted versions. Their mathematical strongness conclusions match the present sources. The strong21 source retains its original submission header, while the completed source-bound assembly review and RESULTS item 28 explicitly accept its existence conclusion. That stale header is not an unresolved mathematical premise.

These are previously accepted existence theorems, not new rank computations performed in this audit. In particular, this review does not claim to rerun the dimension-13/17 certificates or the large strong21 baseline ranks. Their recorded scope and independent verification history are preserved. The new inheritance and its deductions are checked in full below.

The closed-window definition, residue-index definition, and GCW-to-RC implication were checked in `notes/n2-syk-r-charge-concentration/conjectures.tex`, SHA-256 `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`. That document was read only.

No user-custom skill, `SKILL.md`, workflow, dedicated skill script, rank probe, remote action, aggregate edit, or TeX edit was used. The only computation was small exact integer convolution and Euler-index arithmetic.

## 2. The old quadratic strings and every four-spectator summand

For a strong quintic on `N=2m+3`, cohomology is supported in degrees `m,m+1,m+2,m+3`. Exterior Poincare duality pairs the first with the fourth and the second with the third. Multiplication by an even quadratic is adjoint, up to an irrelevant fixed sign, under these perfect pairings. Thus injectivity of

    L_0:U_0 -> U_2

implies surjectivity of `L_0:U_1 -> U_3`, both of rank `a=dim U_0=dim U_3`. In particular `b>=a`. Multiplication by `L_0^2` raises degree by four and therefore vanishes on this supported module.

Choosing homogeneous complements gives exactly the stated quadratic-operator strings: `a` strings `(m,m+2)`, `a` strings `(m+1,m+3)`, and `b-a` singletons in each of degrees `m+1,m+2`. This requires only the one injective map and its dual, not an ambient or full-module Lefschetz property.

Extend the old differential across four spectators `X`. Its actual cohomology is `H_D tensor Lambda X`. On this tensor product, `L=L_0+omega` is the sum of the old action and spectator multiplication. Both operators have even degree, so their sum has no parity-dependent relative sign.

The degree-`m+2` source is exhausted by the following four cases:

1. A string `(m,m+2)` contributes `u tensor Lambda^2 X` and `v tensor Lambda^0 X`. Its image in degree `m+4` has coordinates `(omega alpha, alpha+c omega)`. A kernel vector must have `alpha=-c omega`, and then `c omega^2=0`. Nondegeneracy in dimension four makes `omega^2` nonzero, so the kernel is zero.
2. A string `(m+1,m+3)` contributes only `u tensor X`. Its image has the component `v tensor X` equal to the original vector, so is injective.
3. A singleton at `m+1` contributes multiplication `omega:Lambda^1 X -> Lambda^3 X`, an isomorphism for a nondegenerate four-dimensional quadratic.
4. A singleton at `m+2` contributes `omega:Lambda^0 X -> Lambda^2 X`, which is injective.

The target summands from different old strings remain a direct sum. Thus checking the four cases proves the full map in equation (2) injective, with no unexamined cancellations across strings.

## 3. The weighted cone is exact, has the stated degree shifts, and gives an open condition

The generator `eta` is odd and has assigned degree three. On

    B^p = Lambda^p W direct-sum eta Lambda^(p-3)W,

the multiplier `D'+eta L` has degree five and square zero. With `eta` written on the left, its action is literally

    delta(a+eta b)=D'a + eta(L a-D'b).

The minus sign is forced by the odd degrees of `D'` and `eta`. The eta summand is therefore a subcomplex with differential `-D'`, and the quotient is the original `D'` complex. The connecting map in the degree-five long exact sequence is multiplication by `L`, from `H_(D')^p` to `H_(D')^(p+2)`. Its preceding map is from `H_(D')^(p-5)` to `H_(D')^(p-3)`. This proves exactly

    0 -> coker(L:H^(p-5) -> H^(p-3))
      -> H_delta^p
      -> ker(L:H^p -> H^(p+2)) -> 0.

There is no substitution of a physical degree-one auxiliary variable for `eta`; its assigned degree is essential to this calculation.

For the spectator coefficient `D'=D`, the old tensor cohomology begins in degree `m`. At `p=m+2`, both degrees in the cokernel term are below `m`, so that term vanishes. The kernel term vanishes by the four-spectator calculation. Hence the weighted complex has zero cohomology in degree `m+2` at this actual coefficient point.

The chain spaces are fixed finite-dimensional vector spaces as `D'` varies through the entire quintic coefficient space, with `L` fixed. All differential entries are polynomial in its coefficients. Because successive differentials compose to zero,

    dim H_delta^p = dim B^p-rank(delta|B^(p-5))-rank(delta|B^p).

The sum of these ranks is at most `dim B^p`, and its attaining that value is an open condition. The spectator point proves that this open is nonempty, even though the spectator quintic itself need not be strong.

Independent existence of a strong quintic on the new `(N+4)`-dimensional space gives a second nonempty open, defined by finitely many ordinary cohomology vanishings. Both opens lie in the same full affine coefficient space, which is irreducible. They therefore intersect. On the strong intersection, the new bottom is `m+2`, so the same cokernel term again vanishes and weighted vanishing is equivalent to the desired bottom quadratic injection.

This justifies every premise of the inheritance statement. It does not infer strong existence from the nonstrong spectator point, require a strong point in the restricted spectator family, or carry an unchanged coefficient witness from one step to the next.

## 4. Base, maximal quadratic rank, and the finite induction

A nonzero volume quintic in dimension five has cohomology precisely `Lambda^1 V` through `Lambda^4 V`; the maps from degree zero and to degree five remove the two endpoint spaces. With `V=H direct-sum Ce`, `dim H=4`, a nondegenerate quadratic on `H` maps `H` isomorphically to `Lambda^3 H`. It maps `Ce` injectively to `e Lambda^2 H`, a distinct summand. This proves the base bottom injection and supplies a quadratic of rank four.

Adjoining a nondegenerate four-dimensional quadratic increases the rank by four, so a rank-`N-1` quadratic becomes rank `N+3` on dimension `N+4`. This is maximal rank in that odd dimension. Over C the maximal-rank alternating forms constitute one GL orbit. A coordinate change sends the nonempty open constructed for one such quadratic to a nonempty open for any prescribed maximal-rank quadratic. This is a separate generic-D statement for each fixed quadratic, not a simultaneous assertion about all quadratics at one D.

The four accepted strong-existence inputs have precisely the needed bands:

| Dimension | Strong band | Profile |
|---|---|---|
| 9 | `3,...,6` | `(75,125,125,75)` |
| 13 | `5,...,8` | `(1000,1625,1625,1000)` |
| 17 | `7,...,10` | `(13125,21250,21250,13125)` |
| 21 | `9,...,12` | `(171875,278125,278125,171875)` |

Their source-bound accepted reviews certify existence in the full physical coefficient spaces. The induction needs no compatibility between those historical witnesses and no previously inherited port information. Applying the proved step successively from dimension five therefore establishes the new generic bottom injection at 9, 13, 17, and 21. At the last step it is exactly

    L:H_D^9 -> H_D^11,

for fixed rank-twenty `L` and D in a nonempty strong coefficient open.

For rational Darboux quadratics, all ordinary and weighted differential matrices defining these opens have rational coefficients. A nonempty such open in affine coefficient space has rational points, by Zariski density of rational tuples. Thus the source's rational-existence statement is also valid; it supplies no explicit selected tuple.

## 5. The actual three-auxiliary quintic and absence of higher corrections

Take a strong21 D with the proved quadratic injection and adjoin three ordinary variables. The form `F=D+xyz L` is an actual quintic: `xyz` has exterior degree three and `L` degree two. Choose a homogeneous contraction of the finite D complex onto its cohomology and tensor it with the spectator exterior algebra, preserving auxiliary degree.

Each perturbing insertion raises auxiliary degree by three. The homotopy preserves that degree, so every transfer term with at least two insertions is identically zero on an exterior algebra of three generators. The transferred differential is exactly the induced action `xyz mu_L`. This is a finite exact transfer at the displayed coefficient, not a leading-order approximation or a limit requiring another parameter.

Because multiplication by `xyz` kills every positive spectator degree, only the old auxiliary-degree-zero summands can map nontrivially. The old support and the degree-two action then leave exactly two maps:

    H_D^9  -> H_D^11 tensor Lambda^3 X,
    H_D^10 -> H_D^12 tensor Lambda^3 X.

Their total-degree changes are respectively `9->14` and `10->15`, both equal to five. The first has rank `a` by injection; Poincare duality makes the second surjective of the same rank `a`. No other old or auxiliary summand supports a transferred differential.

The unperturbed tensor support is `9,...,15`. The only terms in total degrees nine and fifteen are respectively the source of the first map and the target of the second. They are completely removed. Hence F has support `10,...,14`, exactly the integer closed GCW window `|2p-24|<=5`.

## 6. Exact profiles, the spectator at 25, and RC

Convolving the old four-term profile `(a,b,b,a)` with `(1,3,3,1)` gives

    a, 3a+b, 3a+4b, 2a+6b, 3a+4b, 3a+b, a.

Each transferred rank removes `a` at both its source and target. After the two maps, the remaining polynomial is

    t^10 [(2a+b)+(3a+4b)t+(2a+6b)t^2
                         +(3a+4b)t^3+(2a+b)t^4].

For `a=171875`, `b=278125`, exact arithmetic gives

    t^10 (621875+1628125t+2012500t^2+1628125t^3+621875t^4).

Independent integer evaluation of

    chi_r(N,5)=sum_j (-1)^j binom(N,r+5j),  r=0,...,4,

gave

    N=21: (278125,278125,171875,0,-171875),
    N=24: (621875,1628125,2012500,1628125,621875),
    N=25: (0,2250000,3640625,3640625,2250000).

Reduction of the old and new displayed polynomials modulo `1+t^5` matches the corresponding Euler lists exactly. This is a small integer calculation, not a differential-matrix rank test.

A further ordinary spectator multiplies the actual F polynomial by `1+t`, giving the witness profile

    t^10 (621875+2250000t+3640625t^2+3640625t^3
                                   +2250000t^4+621875t^5).

Its support `10,...,15` is the closed window `|2p-25|<=5`. The two endpoints are in residue zero, whose Euler index is zero, as independently checked above. The source correctly does not assert that their spectator-witness multiplicity is the generic endpoint multiplicity or that these endpoints vanish. In particular this construction does not establish strong25.

For each of the full coefficient spaces in dimensions 24 and 25, the finitely many vanishings outside the closed window are Zariski-open. The actual witnesses make their intersection nonempty, hence dense. In every nonzero-index residue, the closed window contains exactly the unique nearest degree to the center. Euler--Poincare then fixes its dimension to the absolute residue index. This proves the complete fixed-parameter RC statement, with the same finite intersection controlling all residues and degrees, in each of these two dimensions.

The previous accepted range is `5<=N<=23`; it is explicitly recorded in the strong21 source, its completed assembly review, and RESULTS item 28. Adding the two just-proved dimensions yields exactly `5<=N<=25`, with no gap in that finite interval.

## 7. Acceptance boundary

**PASS without correction.** The new evidence proves the analytic quadratic-injectivity inheritance statement with its separate strong-existence premise, the required ordinary quadratic port on a moving strong21 form, and generic quintic GCW/RC in dimensions 24 and 25.

The argument does not supply the next strong25 premise, determine its zero-index endpoint multiplicities, prove a small-corank statement at dimension 23, or produce GCW at dimension 26. The accepted `h_5(15)<=6` theorem is not used. No compatibility closure or unrestricted all-dimensional induction has been inserted. The universal all-odd-q, all-N RC objective remains unresolved. The reviewed source, every earlier source/review, the aggregates, and the open TeX document were preserved unchanged.
