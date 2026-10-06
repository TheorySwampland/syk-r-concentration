# Two-operator exact model and exterior counterexample review

Date: 2026-10-06. Reviewer: `/root/pfaffian_review`. Verdict: **PASS for both complete frozen sources, without correction.**

The explicit free model is quasi-isomorphic to the original complex in the physical grading. Its one secondary class lies in the stated graded `Ext^2` quotient, is invariant under joint module quasi-isomorphism, and vanishes exactly when joint formality holds. The model remains exact for all permitted polynomial auxiliary couplings when that class is nonzero. The ordered mixed-power formula is correct.

The complete exterior companion also passes. The cubic example has an intrinsic rank-two secondary differential and the claimed cohomology polynomial. Its uniform odd-volume extension produces the stated rank-two effect for every odd interaction degree at least three. These are obstructions to using only primary actions of two quadratic operators; they are not obstructions to generic RC. Neither proposed even-gap application is proved here.

## Source binding and independence

Both new sources were read in full after freezing, and their current SHA-256 values were checked:

| File in `msg/` | Verified SHA-256 |
| --- | --- |
| `two-operator-model-progress.md` | `6f0b45c937f5792eb91ee9f09476db438c5f2cfbf61396b7f13dd31490498d4e` |
| `two-operator-cubic-counterexample.md` | `3696b0a42fda332d5694a8cb0fa03df977d52a0d946841ecc776b9a733281418` |
| `nonic-seed-bridge.md` | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` |
| `nonic-seed-bridge-review.md` | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |

The last two files are the unchanged accepted one-operator precedent, previously reviewed in full. The new abstract theorem is checked directly from its displayed construction; it does not assume an external multi-operator formality theorem or import a strong-form certificate.

This reviewer did not discover, derive, draft, or participate in developmental checking of the new model or counterexample. Prior involvement consists of independent reviews of the accepted one-operator foundation and its applications. The existing child `/root/pfaffian_review/invariant_audit`, also uninvolved in the new derivation, independently read the complete frozen main source and returned PASS for its abstract theorem, gauge, exact model, tensor compatibility, mixed-power formula, and degree scope. The present reviewer independently checked every part of that source and the entire companion certificate.

Verification was algebraic. The exterior identities, the displayed determinant-one minor, and the Hilbert dimensions were checked directly by hand. No numerical rank probe, matrix search, historical certificate replay, new agent thread, source edit, aggregate edit, or commit was performed. File hashes were checked through `uv`. The Markdown style skill was used only for this new review.

## Secondary cycle, gauge, and intrinsic class

Fix a homogeneous cycle lift `i:H->M`. Since `ti-iT` and `ui-iU` are exact cycle-valued maps, homogeneous primitives `A,B` of degree `2-q` exist. The displayed map

    S=tB-uA+AU-BT

has degree `4-q`. Applying `d` gives

    t(ui-iU)-u(ti-iT)+(ti-iT)U-(ui-iU)T=0,

using commutation of both the original operators and their induced actions. Thus its cohomology class is a well-defined degree-`4-q` linear map `kappa:H->H` for the chosen lifts.

Changing `A,B` with fixed `i` adds cycle-valued maps. If their cohomology classes are `a,b`, the change in `kappa` is exactly

    Tb-bT-Ua+aU,

with `a,b` of degree `2-q`. Replacing `i` by `i+dc` and replacing the primitives by `A+tc-cT`, `B+uc-cU` leaves `S` unchanged: its additional terms cancel using `tu=ut` and `TU=UT`. Any other choice reduces to the preceding gauge change. This proves the stated choice independence of the quotient class.

An `R`-linear, degree-preserving chain quasi-isomorphism transports these three lift maps and their identities. After identifying cohomology by the induced isomorphism, it transports `kappa` and the commutator denominator as well. Consequently the class is invariant along a zigzag. This argument also applies to an intermediate free model with infinite underlying vector-space dimension: only the lift identities and the cohomology identification are used.

For a normalized contraction, `A=hti` satisfies `dA=ti-iT`, and similarly `B=hui`. The terms `pAU` and `pBT` vanish because `ph=0`. Hence the contraction formula is exactly

    kappa=p(th u-uh t)i.

It is a representative of the intrinsic class, not an individually canonical map.

## Koszul resolution and graded Ext interpretation

On `R tensor H`, write `A0=t-T` and `B0=u-U`. The map `A0` is injective: a nonzero polynomial vector has a highest power of `t`, which cannot cancel after multiplication by `t-T`. Its quotient is `k[u] tensor H`. The induced `B0` on that quotient is injective by the same highest-power argument in `u`.

If `A0 a+B0 b=0`, reduction modulo `A0` gives `b=A0 c`; injectivity of `A0` then gives `a=-B0 c`. This proves the middle exactness of the displayed resolution and also its injective second map. Evaluation `f tensor v -> f(T,U)v` has the stated quotient because `T,U` commute. Thus the entire free resolution is exact without a regularity assumption on the finite-dimensional module `H`.

In the ordinary graded resolution, the first syzygy generators have degrees `|v|+2` and the second have degree `|v|+4`. A homogeneous `R`-linear map of degree `-q` on the second free term is therefore an arbitrary linear map `H->H` of degree `4-q`. Precomposition with the second boundary sends the two maps of degree `2-q` to precisely `Tb-bT-Ua+aU`. There is no subsequent differential from this last free term. This identifies the quotient with the degree-`-q` component of `Ext_R^2(H,H)`, including the displayed internal grading.

## Explicit free model and its cohomology

The physical shifts of the model generators are correct:

    |z_v|=|v|,
    |a_v|=|b_v|=|v|+2-q,
    |c_v|=|v|+4-2q.

Every differential term has degree `q`. In particular `z_(kappa v)` has degree `|v|+4-q`, exactly `|c_v|+q`. The square on the second-syzygy generator is zero by `TU=UT`; the correction lands in closed zero-syzygy generators. No commutation of `kappa` with `T` or `U` is required, and no additional equation on an arbitrary representative has been omitted.

The proposed map to `M` sends `z,a,b` to `i,A,B`. The cycle `S(v)-i kappa(v)` is exact, so a homogeneous primitive `C(v)` of degree `|v|+4-2q` exists. Sending `c_v` to `C(v)` gives an actual `R`-linear chain map of degree zero.

The direct cohomology proof remains valid despite the correction from the second-syzygy summand into the zero-syzygy summand. A cycle's first-syzygy differential component is the injective map `partial_2` of its second-syzygy component. Hence the latter is zero. Its first-syzygy component lies in `ker partial_1=im partial_2`; subtracting a boundary from the second-syzygy summand removes it, possibly changing the remaining zero-syzygy component. Thus every class has a representative in `F0`.

A boundary entirely in `F0` cannot involve a nonzero second-syzygy vector, since that would leave a nonzero `partial_2` component in `F1`. Its possible `F0` part is therefore exactly `im partial_1`. This gives

    H(P_kappa)=F0/im partial_1=H

as graded `R`-modules. The map to `M` induces the identity because a zero-syzygy representative maps to its chosen cycle lift. It is consequently a quasi-isomorphism, not merely a surjection on cohomology.

## Necessity and sufficiency of joint formality

If the quotient class is zero, represent it by a commutator expression and change `A,B` by the corresponding cycle-valued maps. This makes the resulting cohomology representative `kappa` literally zero. The resulting model `P0` maps quasi-isomorphically to `M` and augments to `H`, by sending the zero-syzygy generators to their labels and all higher generators to zero. The augmentation is a chain map precisely because the correction is now zero; its quasi-isomorphism property follows from the same cohomology calculation. This produces the required physically graded `R`-linear zigzag.

Conversely the intrinsic class is invariant along such a zigzag and is zero for `(H,0)`, where `i=1` and `A=B=0` are permissible. Hence joint formality implies its vanishing. Both directions use the exact definition in the source; no commuting contraction or primary-model assumption is inserted.

The construction also substantiates the claim that this is the one additional extension datum: for fixed graded `H,T,U`, choosing its representative gives a free model of the original complex, and a gauge change can be realized through different choices of lifts. The theorem does not say that every nonzero representative is nonformal when its quotient class is zero.

## Polynomial auxiliary compatibility

Every allowed coefficient has positive odd auxiliary degree `q-2a-2b`. Thus `theta` is odd of total degree `q`, its square is zero, and the sign `(-1)^|m|` makes its tensor differential anticommute with the odd old differential. The variables of `R` are even. The comparison map is `R`-linear of degree zero, so its tensor is a chain map with exactly the displayed sign.

Descending auxiliary degree gives a finite filtration. Every new coefficient raises that degree positively, leaving only the old differential on each associated graded piece. The induced comparison is a direct sum of shifted old quasi-isomorphisms. Induction through the finite filtration short exact sequences therefore proves the tensor comparison is a quasi-isomorphism. Infinite polynomial dimension causes no convergence issue. The finite set of generators and positive polynomial degrees also imply finite dimension in each physical degree.

For actual exterior quadratics, multiplication commutes with the odd old exterior differential and the two quadratics commute with each other. Ordering old variables before auxiliary variables gives precisely the same tensor sign. The model therefore computes the actual coupled exterior complex. If the class vanishes, the additional augmentation to `H` can be tensored by the same argument and gives the primary model. When the class does not vanish, the exact assertion is the free model; the source does not discard other transferred terms or assert primary formality for a special coupling.

## Ordered mixed-power formula

The proposed lifts for `t^a` and `u^b` telescope to `t^a z_v-z_(T^a v)` and `u^b z_v-z_(U^b v)`. Expanding the differential of

    sum_(i,j) t^(a-1-i) u^(b-1-j) c_(T^i U^j v)

then telescopes to the stated secondary commutator minus

    sum_(i,j) t^(a-1-i) u^(b-1-j) z_(kappa T^i U^j v).

Evaluating the latter in cohomology gives exactly the ordered formula

    kappa_(a,b)
      =sum_(i,j) T^(a-1-i) U^(b-1-j) kappa T^i U^j.

Its degree is `2a+2b-q`. The order cannot generally be simplified, because `kappa` is an arbitrary representative rather than an `R`-linear endomorphism. Under the additional commutation hypothesis all terms coincide, giving the stated factor `ab`.

The auxiliary correction sign is consistent with the total tensor convention. For two odd auxiliary coefficients `eta,xi`, the first two-insertion transfer term is `-p Delta h Delta i`. Anticommuting the odd homotopy with old parity makes this `p(t h u-u h t)i` times `eta xi`, in the displayed order. The compatible power homotopies give the same conclusion for the power formula. Gauge changes for those powers are taken with their respective induced operators and homogeneous degrees. The full polynomial result remains the free-model comparison, rather than a universal truncation to this one transferred coefficient.

## Complete cubic exterior certificate

With old basis `a,b,c`, the volume differential has only `1->abc`. Its cohomology is exactly the two three-dimensional spaces in degrees one and two. Both `ab` and `ac` act trivially there, since their possible degree-three products are boundaries and all higher products vanish.

The actual cubic on five variables is

    F=abc+abx+acy=a(bc+bx+cy).

The complementary quadratic has square `-2bcxy`, so is symplectic. Direct expansion gives the four displayed images of `b,c,x,y`, while `Fa=0`. The displayed minor has determinant one: its last two rows force columns four and three, and the remaining two rows force columns two and one; the two permutation transpositions and the two negative entries give positive determinant. Thus the degree-one map has rank exactly four. The maps in degrees zero and two have rank one because `F` and `Fxy=abcxy` are nonzero, with one-dimensional respective source or target. All higher outgoing maps vanish by degree.

These ranks give the exact actual polynomial

    P_F(t)=t+9t^2+9t^3+t^4,

whereas the zero primary differential gives `3t+9t^2+9t^3+3t^4`. The distinction is actual cohomology, not an apparent difference between representatives.

The identities `F(b-y)=-xyab` and `F(c+x)=-xyac` follow directly from those four images and fix the secondary sign. Their leading old classes have no first auxiliary differential, and the residual targets are independent nonzero old degree-two classes times `xy`. No primary differential quotients them out. The rank-two secondary map is the only further possible map, because the auxiliary filtration ends in degree two and the other old source degree cannot contribute. It removes two classes in total degree one and two in degree four, exactly reproducing the polynomial difference.

The contraction with `h(abc)=1` gives `kappa[b]=-[ab]`, `kappa[c]=-[ac]`, and `kappa[a]=0`, as stated. Since `T=U=0`, the entire commutator denominator vanishes, so this rank-two representative is an intrinsic nonzero class.

## Uniform odd-volume certificate

For a volume on odd dimension `q`, old cohomology is exactly `Lambda^1V` through `Lambda^(q-1)V`. The contraction used in the source can contribute to `p(LhK-KhL)i` only in source degree `q-2`, giving

    kappa(v)=f_K(v)L-f_L(v)K.

Perfect wedge duality makes the two functionals independent when `L,K` are independent. The image is their two-dimensional span, so this map has rank exactly two. Every gauge expression vanishes on that source: the degree-`2-q` gauge maps would land in `H^0=0`, and the primary quadratic actions would first land in `H^q=0`. Thus the intrinsic class is nonzero for every stated odd `q`.

With `k=q-2` and two disjoint auxiliary `k`-volumes, the corrected-representative identity in the companion is exact. The old terms cancel because each volume anticommutes with the odd `D`, and the cross terms combine with the sign `xi eta=-eta xi` to give

    eta xi (f_K(v)L-f_L(v)K).

On the primary cohomology, all of the source in old degree `q-2` and auxiliary degree zero survives: the outgoing old degree would be `q`, and there is no negative incoming auxiliary degree. All relevant targets in old degree two and top auxiliary degree `2k` likewise survive: they have no outgoing auxiliary degree and would require incoming old degree zero. Consequently the secondary coefficient retains rank two after passing to primary cohomology.

There is no other nonzero two-insertion term: the old contraction has only that one possible source degree, and multiplication by the full auxiliary product kills every input with positive auxiliary degree. Three insertions have auxiliary degree at least `3k>2k`. The spectral-sequence calculation therefore removes precisely two classes in total degree `q-2` and two in total degree `2q-2`, with no later change. This proves the companion's Hilbert-polynomial formula relative to the cohomology of the possibly nonzero primary differential. It does not mistakenly replace that primary cohomology by the whole tensor space for larger `q`.

Finally, tensoring a hypothetical joint `R`-linear formality zigzag with the stated auxiliary complex preserves quasi-isomorphisms by the finite auxiliary filtration. The explicit Hilbert-polynomial discrepancy therefore independently proves nonformality. Each quadratic separately remains compatible with the accepted one-operator theorem.

## Even-gap scope and disposition

For strong nonic support `[9,16]`, the degree-`-5` class can only have components `H^14->H^9`, `H^15->H^10`, and `H^16->H^11`. The power pair `(4,3)` has secondary degree five and auxiliary coefficient degree four, so the proposed terms fit in seven auxiliaries and can, by degree alone, act from old degree ten to fifteen. The pair `(4,4)` has secondary degree seven, which vanishes on degree ten for this support. These degree statements are exact.

For strong septic support `[9,14]`, the degree-`-3` class has exactly the three listed possible components. The power pair `(3,2)` has secondary degree three, and its linear and cubic auxiliary factors fit in five auxiliaries, permitting a map from old degree ten to thirteen.

None of these degree permissions proves a nonzero useful component, the needed rank, or a simultaneous actual coefficient choice. The model retains the obstruction arising from the actual exterior operators and does not replace it by an independently adjustable map. Accordingly no nonic dimension-32, septic dimension-28, new RC range, or universal RC conclusion is supplied.

**Final disposition: PASS for both complete frozen sources.** The exact model, one secondary extension class, gauge and formality equivalence, every positively filtered polynomial coupling, ordered power formula, cubic counterexample, and uniform odd-volume effect are justified with their stated limitations.
