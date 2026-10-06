# Septic sixteen-auxiliary extension review

Date: 2026-10-06. Reviewer: `/root/pfaffian_review`. Verdict: **PASS for the complete frozen source, without correction.**

The accepted product premise, cubic exactness, and generic line-quotient reconstruction leave exactly one kernel direction and provide an actual quintic with nonzero action from that kernel to the cokernel. The resulting perturbation makes the third maximal map injective. The strong-fifteen depth witness supplies the other two maps. Their full-space open intersection gives an actual septic form with support `[16,23]` on dimension 39, hence generic GCW and fixed RC at `(q,N)=(7,39)`.

This is a new isolated odd-dimensional conclusion. It does not establish any intervening even dimension, strongness of the output, or an all-dimensional septic theorem.

## Source binding and premise boundary

The complete new source was read after freezing, and its SHA-256 was independently checked:

    msg/septic-sixteen-auxiliary-extension.md
    ca1bbe51ca81d774ea70cb90ef31e9e3e02f7be71071c1fc3938ae079018946d

The product source and its complete independent proof-and-replay review were read in full. Their accepted conclusion is imported without a new computation. The code and output were hash-checked only to bind that accepted premise; neither was executed.

| Product artifact in `msg/` | Verified SHA-256 |
| --- | --- |
| `cubic-septic-product-sixteen.md` | `78779b9a61d4c732d5f9814d0af4f81ab53c552328a6fd7a59412a167bc6bb53` |
| `cubic-septic-product-sixteen-review.md` | `c66ffb056aa6726639bcaf6f6dd2145990981952516d1365e17a164ac0b6177b` |
| `cubic-septic-product-sixteen.py` | `9c4ccea6197e23850714083c388c57f59a6fef2ec4c1588119df931739d2161b` |
| `cubic-septic-product-sixteen.json` | `07d1b4d93a1ff9d0f6e0972d5ce86e4cfaa4fd3600941926aa08ee7223304bb3` |

That completed review establishes rank exactly 558 for the actual cubic-septic product on the 560-dimensional cubic source and a nonempty rank-558 open in the full pair space. The universal alternating upper bound and one accepted nonzero integer minor give exact corank two in characteristic zero. No auxiliary-block rank or septic physical-matrix rank is imported from it.

The principal-image reconstruction source and its complete independent review were read in full. The critical-fifteen theorem's statement, its explicit intermediate depth inheritance in Section 8, and the corresponding section of its completed review were checked for the new use here. The previously accepted one-operator and strong-23 depth premises were reused without a new audit or replay. Their verified bindings are:

| Source or completed review | Verified SHA-256 |
| --- | --- |
| `msg/nonic-seed-bridge.md` | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` |
| `msg/nonic-seed-bridge-review.md` | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |
| `msg/odd-q-eight-auxiliary-extension.md` | `917c3e5f4ca868c3142fbbc2ad2adccd1c0c549422bdaaf37d6e2b21a87684f4` |
| `msg/odd-q-eight-auxiliary-extension-review.md` | `48df4f614dc400d01fd401ff09a5a23df6272355eab0353ad50ca7f712f77a79` |
| `msg/septic-larger-auxiliary-extension.md` | `fa8207fb2507bb7454248130e443086ab2e60c1e2750bf3e26e60eddfdb51f1b` |
| `msg/septic-larger-auxiliary-extension-review.md` | `474641905f31d0b459996a33fd0428faaa4086be392073c2a8bd0b9409e23f5a` |
| `input/upstream/work/principal-image-reconstruction-and-annihilator-tail.md` | `9f6a069f1950f02c4e1d9d9f7c7de996dce9ee30ad9659f4f605952646b47468` |
| `input/upstream/work/principal-image-reconstruction-generator-gap-review.md` | `2671ca77c4dadc5ecf3c1cf716de9d65704881096d74ad3f3abf10729f07e2f3` |
| `input/upstream/work/q7-critical-quartic-seven-quotient-jet-closure.md` | `b2689a2e6ffcdcfdf844ce66fe08eb26a92a369564880df443e19ec17e8742ae` |
| `input/upstream/work/q7-critical-quartic-seven-quotient-jet-closure-scaling-fresh-review.md` | `693b45937b6308777bedccb9d2099309e55e1d203f05fd688847f7b530fdff03` |
| `input/upstream/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md` | `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8` |
| `input/upstream/work/all-odd-q-lefschetz-depth-and-conditional-first-gap-fresh-review.md` | `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4` |
| `input/upstream/output/cubic-concentration-all-dimensions.tex` | `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c` |
| `input/conjectures.baseline.tex` | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |

The cubic theorem and fixed GCW-to-RC implication are unchanged accepted inputs. Transitive seed certificates and rank-lemma proofs remain imported through their completed reviews. The new source also directly proves its required reconstruction specialization, so no unsupported extension of that theorem's usual uniform range is presumed.

## Independence and method

This reviewer did not discover, derive, draft, or participate in the developmental checks of the new dimension-39 construction. Prior involvement consists of independent reviews of accepted old foundations and the separate dimensions 33, 35, and 37. Those do not constitute involvement in the new strong-fifteen witness, reconstruction specialization, or kernel repair.

The existing child `/root/pfaffian_review/invariant_audit`, also uninvolved in the new derivation, independently read the complete frozen source and returned PASS for its reconstruction proof, exact residual kernel, relative-cokernel test, perturbation minor, first two witnesses, and full assembly. The present reviewer independently checked the entire source and its direct premise scopes.

No matrix was constructed, no rank was computed, and no certificate was replayed. A short standard-library calculation through `uv` checked only file hashes and three binomial source/target dimension counts. No new agent thread was created. The Markdown style skill was used for this new report. No source, accepted artifact, aggregate, or TeX file was edited, and no commit was made.

## Exact model, degree range, and maximal map

The accepted strong-23 depth assembly supplies support `[9,14]` and depth two for one actual quadratic. Depth and exterior duality give centers 11 or 12 and exactly the possible string types

    (9,3),(10,3),(10,2),(11,2),(11,1),(12,1).

The one-operator theorem applies at differential degree seven, including the pure auxiliary septic coefficient. Therefore the actual form `D+sigma+L rho+L^2 Psi` is computed by the stated shifted `R/(t^r)` complexes with differential `sigma+t rho+t^2 Psi`. The old degree on a string has constant parity, giving just the common sign `(-1)^a`. The displayed left-coefficient signs are consequently correct.

The required lower vanishing is through physical degree fifteen. An incoming model map would start at degree at most eight, below the old bottom nine. The largest offsets for the three lengths are four, five, and six. Direct expansion gives exactly the three maps in the source; their independently checked dimensions are:

| Length | Largest offset | Source dimension | Target dimension |
| --- | --- | --- | --- |
| 1 | 4 | 1820 | 4368 |
| 2 | 5 | 4928 | 9828 |
| 3 | 6 | 9948 | 16368 |

In particular the length-three source has only the three components of auxiliary degrees six, four, and two. The parameter satisfies `t^3=0`, so there is no scalar fourth component. Every surviving target row and every term in those rows is present.

The right-wedge reduction to the largest offset is valid. For a nonzero lower-offset kernel vector, choose one nonzero `t` component and a monomial multiplier preserving a nonzero coefficient while raising the offset to the maximum. The resulting auxiliary degree is at most six, below sixteen, so this choice exists. The chosen coefficient and different powers of `t` cannot cancel. Associativity preserves the kernel equation, contradicting largest-offset injection. Thus the three maximal tests cover every needed degree of every allowed string.

## Strong-fifteen depth witness

The accepted critical-fifteen theorem gives a nonempty full open with `S:Lambda^4U->Lambda^11U` invertible and cohomology supported in `[5,10]`. Its Section 8 explicitly performs depth-two inheritance along `7->11->15->19`. Stopping at fifteen is legitimate: each preceding step adds four variables and has `d+2h=2+4=6=q-1`, with an independently strong target. This supplies a pair `(S,omega)` satisfying `omega^2:H_S^5->H_S^9` injective. It is not an inference from the terminal nineteen-dimensional statement by restriction, and it does not use the invalid direct eight-variable jump.

The critical injection implies every lower multiplication map by `S` is injective, by completing a nonzero lower-degree kernel to degree four. Take `X=U plus Cy`, `sigma=S`, and `rho=y omega^2`. These are actual auxiliary forms of degrees seven and five.

For the first map, the decomposition `alpha=alpha4+y alpha3` gives `S alpha4-y S alpha3`. Different `y`-degrees and the two known injections force both components to vanish.

For the second map, write `alpha=alpha5+y alpha4` and `beta=beta3+y beta2`. Its rows are exactly

    S alpha5-y S alpha4,
    S beta3+y(omega^2 alpha5-S beta2).

The minus signs come from moving the odd form `S` past `y`; the even form `omega^2` contributes no sign. Vanishing forces `alpha4=0` and `beta3=0`. It also makes `alpha5` a cycle with `omega^2 alpha5=S beta2`, so `omega^2[alpha5]=0` in `H_S^9`. Depth injectivity gives `[alpha5]=0`. There are no incoming boundaries in degree five, so `alpha5=0` as a form. Lower injectivity then kills `beta2`. Both first-map opens are therefore nonempty.

## Generic line-quotient reconstruction

The deterministic reconstruction parameters are `(N,q,u,a,t)=(16,7,4,6,5)`, with `a+t=q+u=11<=16` and `a<q`. The usual density-based uniform range would require `N>=17`, so it alone does not justify this application. The new source correctly supplies its missing quotient hypothesis through the accepted critical-fifteen theorem.

Fix a line `Cy`. The projection of septic coefficient spaces to `X/Cy` is surjective, so the inverse image of its critical degree-four open is a nonempty full coefficient open on `X`. For a form there, write `sigma=S+y theta`. If a degree-four vector `alpha4+y alpha3` is killed, reduction modulo `y` gives `S alpha4=0`, hence `alpha4=0`. The remaining equation gives `S alpha3=0`, hence `alpha3=0`. Thus the global degree-four map is injective as well.

For this fixed `sigma`, the good quotient lines form a nonempty open set of projective lines, containing `Cy`. Rank of the quotient multiplication is an algebraic bundle-map condition, so this is a genuine open and hence dense subset of the irreducible projective space. No assertion about every quotient is needed.

Suppose now that `alpha Lambda^5X` is contained in `sigma Lambda^4X`. Global injectivity defines a unique linear map `Q:Lambda^5X->Lambda^4X` with `alpha x=sigma Q(x)`. For a good line `Cv` and `x=vz`, reduction modulo `v` makes the left side zero and quotient injectivity forces `Q(vz)` to be divisible by `v`.

For fixed `Q`, the condition `v Q(vz)=0` for all `z` is polynomial in `v,z`. It holds on a dense open of lines and therefore for every line. If the input is a decomposable five-volume, its image under `Q` must then be divisible by each of its five independent factors. A four-form cannot have those five factors unless it is zero. Decomposable volumes span the source, so `Q=0`.

Consequently `alpha Lambda^5X=0`. A nonzero degree-six coefficient can be multiplied by a disjoint five-monomial with a nonzero output coefficient, because `6+5<=16`; hence `alpha=0`. This proves the full reconstruction property for every `sigma` in the nonempty coefficient open just constructed. In particular, for any later nonzero `alpha0`, some actual quintic has `rho alpha0` outside `sigma Lambda^4X`. The order of these factors causes no sign, since `alpha0` has even degree six.

## Exact one-dimensional residual kernel

The product corank-two open, the cubic concentration open, and the inverse image of the reconstruction open are nonempty opens in the same irreducible pair space. Their intersection supplies a single actual pair `(Psi,sigma)` with all required properties. Nothing is presumed about the additional properties of the product certificate's particular integer pair.

For `T=Psi sigma`, exact corank two means `dim ker(T:Lambda^3X->Lambda^13X)=2`. This implies injectivity on `Lambda^2X`. Indeed a nonzero quadratic `gamma` has at most two independent linear wedge annihilators: three independent factors would force it to contain a degree-three volume. Therefore `dim(gamma X)>=14`. If `T gamma=0`, the whole of that subspace would lie in the two-dimensional cubic kernel, a contradiction.

The cubic window on dimension sixteen is `[7,9]`. Exactness in degrees three and six gives

    ker Psi on Lambda^3X = C Psi,
    ker Psi on Lambda^6X = Psi Lambda^3X.

The nonzero cubic itself belongs to `ker T`. Choose a second basis vector `a` for that two-dimensional kernel. Then `alpha0=Psi a` is nonzero by the first kernel identity.

At `rho=0`, a kernel vector of the third maximal map obeys

    sigma alpha=0,
    sigma beta=0,
    Psi alpha+sigma gamma=0.

Left-multiplying the last row by `Psi` gives `T gamma=0`, so `gamma=0` by quadratic injection. Then `alpha=Psi b` for some cubic `b`; the first row becomes `-T b=0`. Thus `b` lies in `span{Psi,a}`, and `alpha` lies in the line spanned by `alpha0`. Global septic injection in degree four kills `beta`. Conversely `(alpha0,0,0)` satisfies all three equations. This proves the exact kernel equality, not merely a lower bound.

## Relative-cokernel action and perturbation

The reconstruction property gives an actual quintic `rho` with `rho alpha0` outside `sigma Lambda^4X`. In the line of actual coefficient tuples with quintic `epsilon rho`, the third map is `M0+epsilon M1`, and its first variation sends the kernel generator to `(0,rho alpha0,0)`.

This vector is in `im M0` exactly when its middle component is in `sigma Lambda^4X`. Necessity follows from the middle row of `M0`. For sufficiency, choose a degree-four `beta` with `sigma beta=rho alpha0`; the input `(0,beta,0)` maps to `(0,rho alpha0,0)`, since the old quintic coefficient is zero. This verifies the actual relative-cokernel test; a merely nonzero middle component would not have sufficed.

The chosen variation therefore induces a nonzero map from the one-dimensional kernel to the cokernel. Choose a source complement to the kernel and target coordinates detecting its injective image under `M0`. Choose an additional target functional annihilating that entire image and nonzero on `M1(alpha0,0,0)`. The maximal minor using this functional and the invertible old block has linear coefficient in `epsilon` equal, up to the fixed basis-order sign, to the old determinant times that nonzero value.

Every other possible first-order contribution leaves either the zero kernel column or the zero extra row at `epsilon=0`. Hence the coefficient cannot cancel. This determinant is a nonzero polynomial, so the actual map has full column rank for generic scalar `epsilon`. Constant changes of target coordinates or row functionals do not weaken the rank conclusion. This proves a nonempty length-three injectivity open without constructing a matrix or replacing repeated coefficients by independent entries.

## Simultaneous tuple, actual window, and scope

All three maximal maps are polynomial in the same full affine triple space. Their separate witnesses prove that each injectivity open is nonempty. Irreducibility makes the finite intersection nonempty, even though the special formulas used to prove nonemptiness differ. The final tuple is required only to satisfy the three injectivity conditions.

For every tuple in this intersection, the maximal-offset and right-wedge arguments make the exact model injective in every physical degree through fifteen. There are no incoming model differentials there, so the actual septic complex has no cohomology in that range. Exterior duality on dimension 39 then removes every degree from twenty-four upward. The remaining support is `[16,23]`, exactly the closed septic window.

The finitely many forbidden-degree vanishings are open in the full actual septic coefficient space. The constructed coefficient satisfies all of them, so this gives a nonempty full coefficient open, not merely an open in the common-quadratic family. The fixed GCW-to-RC theorem supplies the required dimensions in every nonzero-index residue. The endpoints sixteen and twenty-three are allowed in the odd-dimensional zero-index residue; they are not asserted to vanish.

Together with the earlier separately reviewed results, the covered set becomes `{7,...,27} union {29,31,33,35,37,39}`. Dimension 28 remains the first uncovered septic dimension. No intermediate even window, strong output, recursive strong construction, or universal RC result follows.

**Final disposition: PASS for the complete frozen source.** The strong-fifteen depth use, generic quotient reconstruction, exact residual kernel, nonzero cokernel action, actual perturbation, and full generic assembly all hold with the stated dependency and scope boundaries. No source correction or additional certificate replay is required.
