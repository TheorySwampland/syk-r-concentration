# Nonic twelve-auxiliary extension review

Date: 2026-10-06. Reviewer: `/root/pfaffian_review`. Verdict: **PASS for the complete frozen source, without correction.**

The four maximal auxiliary maps are correct and each has a nonempty injectivity open in the same coefficient space. Their simultaneous intersection removes every degree at most thirteen in the exact one-operator model. Actual exterior duality gives support `[14,23]` on dimension 37, hence generic GCW and the fixed RC conclusion at `(q,N)=(9,37)`. No dimension-36 statement, strongness at dimension 37, or universal induction follows.

## Source and premise binding

The complete new source was read after freezing and its hash checked:

    msg/nonic-auxiliary-twelve.md
    01a60cfe5c254e27b66028edb3a353e825dbd5db00573ae7ca91dba05bb0a6ef

The accepted foundation and dimension-33 assembly retain the following verified hashes. Their complete proofs were reviewed previously by this reviewer and are reused without a new audit or certificate replay.

| File in `msg/` | SHA-256 |
| --- | --- |
| `nonic-seed-bridge.md` | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` |
| `nonic-seed-bridge-review.md` | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |
| `nonic-eight-auxiliary-extension.md` | `ec334ea3983aeac3fa33988aa77ce0b96ff2a422a3b4c5f521a4cdb9c696a8fa` |
| `nonic-eight-auxiliary-extension-review.md` | `a20374b85edce235d877710a9d8e17e85a181a2c4bc6d1f26e61c583fac8ea1a` |

The new argument also imports two accepted analytic conclusions. The density theorem and its complete independent review were read, and the cubic theorem's exact statement, acceptance entry, and final transcription acceptance were checked. These premises have the following verified hashes, with paths relative to `input/upstream/`:

| Source or review | SHA-256 |
| --- | --- |
| `work/exterior-product-density-rank-stratum-injectivity.md` | `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079` |
| `work/exterior-product-density-compressed-independent-review.md` | `1910472578f594369c81da1a3ac3a58092cbe663acc215e50058ceee8b00a58b` |
| `output/cubic-concentration-all-dimensions.tex` | `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c` |
| `work/cubic-all-dimensions-tex-final-status-addendum.md` | `6f8468f03d689fd0703fda0752041e17a86449256ba2ea7b79346d765136b5a4` |

Entries 46 and 21 in the immutable upstream `output/RESULTS.md` verify the accepted scopes of these two results. The cubic theorem and its historical certificates are accepted premises; this report does not claim a new proof or replay of them. The fixed GCW-to-RC implication is the previously reviewed frozen baseline with SHA-256 `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`.

## Independence and method

This reviewer did not contribute to the new twelve-variable construction, its drafting, or its developmental checks. Previous involvement consists of independent reviews of the accepted strong-21 premise, foundation, and dimension-33 argument. The existing child `/root/pfaffian_review/invariant_audit`, also uninvolved in the new derivation, read the complete frozen source and independently checked the four maps, degree reduction, signs, and product argument. It returned PASS against the source hash above. The present reviewer independently checked the whole source.

No exterior multiplication matrix or numerical rank was computed, and no historical certificate was replayed. A short standard-library calculation through `uv` checked only the four binomial dimension counts and file hashes. No new agent thread was created. The Markdown style skill was used for this report. Only this new review was written; no source, accepted artifact, aggregate, or TeX file was edited, and no commit was made.

## Exact model and complete maximal map

The accepted foundation supplies an actual strong nonic pair `(D,L)` on dimension 25 with support `[9,16]`, depth three, and the exact one-operator model. Its eight string types are

    (9,4),(10,4),(10,3),(11,3),
    (11,2),(12,2),(12,1),(13,1).

Every displayed term in the new form has total degree nine: the auxiliary degrees are nine, seven, five, and three, accompanied by old powers of degrees zero, two, four, and six. Thus this is an actual nonic exterior coefficient. On a string beginning in degree `a`, all old degrees have parity `a`, so the tensor sign is the common scalar `(-1)^a`. Removing that scalar gives exactly left multiplication by

    delta=tau+t sigma+t^2 rho+t^3 Psi

on `C[t]/(t^r) tensor Lambda X`. No distinct sign is lost between the terms or between two components of a string, and all displayed auxiliary coefficients multiply on the left.

For each string length, the smallest start makes the largest required offset in physical degrees at most thirteen. These largest offsets are respectively `1,2,3,4` for lengths `1,2,3,4`. At offset `d=r`, the source is the sum of `t^j Lambda^(r-2j)X` and the target is the sum of `t^j Lambda^(r+9-2j)X`, with `0<=j<r` and exterior degrees in range. Expansion gives exactly the four maps printed in the source.

| Map | Source dimension | Target dimension | Required target component |
| --- | --- | --- | --- |
| `T1` | 12 | 66 | `Lambda^10 X` |
| `T2` | `66+1=67` | `12+220=232` | `Lambda^11 X`, `t Lambda^9 X` |
| `T3` | `220+12=232` | `1+66+495=562` | `Lambda^12 X`, `t Lambda^10 X`, `t^2 Lambda^8 X` |
| `T4` | `495+66+1=562` | `12+220+792=1024` | `t Lambda^11 X`, `t^2 Lambda^9 X`, `t^3 Lambda^7 X` |

In particular `T3` includes its actual `tau alpha` top-exterior row. The missing power-zero row of `T4` would be in `Lambda^13 X`, which is zero on dimension twelve; its omission is correct. Polynomial powers outside the relevant truncated string are likewise zero.

## Reduction to the largest offset

Let `v=sum_j t^j alpha_j` be a nonzero kernel vector at a nonnegative offset `d<r`, so `alpha_j` has auxiliary degree `d-2j`. Choose one nonzero component and an auxiliary monomial `b` of degree `r-d` such that `alpha_j b` is nonzero. Such a monomial exists: choose a nonzero monomial coefficient of `alpha_j` and multiply by disjoint variables. The resulting degree is `r-2j<=r<=4<12`, and the selected output coefficient cannot cancel with another coefficient after multiplication by that fixed monomial.

The different powers of `t` remain independent, so `vb` is a nonzero vector at offset `r`. Associativity gives `delta(vb)=(delta v)b=0`, contradicting injectivity there. This proves injectivity at every smaller nonnegative offset. It also applies to the string of the same length with the later starting degree; that string merely uses a smaller subset of these offsets and possibly the opposite overall sign.

Offsets below zero have no source. Incoming maps into a physical degree `p<=13` would come from `p-9<=4`, below every old string start. This absence is a statement about the exact cohomology model; it does not incorrectly assert absence of incoming maps in the original exterior chain space.

## Accepted auxiliary existence and product injection

The density theorem applies exactly to `(q,p,N)=(9,1,12),(7,2,12),(5,3,12)`. Each has `p<q` and `N=q+2p+1`. It therefore supplies nonempty opens for the required maps of `tau`, `sigma`, and `rho` separately.

At `(q,N)=(3,12)`, the accepted cubic GCW window is `[5,7]`. Vanishing of degree-four cohomology gives

    ker(Psi:Lambda^4 X->Lambda^7 X)=Psi X.

Vanishing in degree two, where there is no incoming differential, gives injectivity of `Psi:Lambda^2 X->Lambda^5 X`. Top exterior duality then gives surjectivity of `Psi:Lambda^7 X->Lambda^10 X`. These are exactly the three properties used; in particular the nonzero incoming image `Psi X` in degree four is retained.

Fix such a cubic. The linear map `sigma -> sigma Psi` onto `Lambda^10 X` is surjective; interchanging the two odd factors changes only its sign. The set of ten-forms whose multiplication `X->Lambda^11 X` is invertible is a nonempty open. For a symplectic quadratic `omega` on twelve variables, multiplication by `omega^5` has this property: in a Darboux basis it sends each basis vector to a nonzero multiple of the corresponding complementary eleven-form, giving an invertible paired matrix. This is also the degree-one instance of ordinary symplectic Lefschetz theory.

The inverse image of that open under the surjective linear map is a nonempty open of seven-forms. The independently known injectivity open for `sigma:Lambda^2X->Lambda^9X` is nonempty in the same irreducible space. Their intersection therefore supplies both properties simultaneously. Product injectivity also implies `sigma` is outside `Psi Lambda^4X`, since membership there would give `sigma Psi=0` by `Psi^2=0`.

## Four nonempty injectivity opens

For `T1`, the density theorem gives the required injective `tau`.

For `T2`, choose injective `sigma:Lambda^2X->Lambda^9X` and choose `tau` outside its 66-dimensional image in the 220-dimensional nine-form space. The second row `sigma alpha+tau c=0` first forces `c=0` and then `alpha=0`. No extra property of the first row is needed.

For `T3`, set `sigma=0` and use the separate density witnesses for `rho:Lambda^3X->Lambda^8X` and `tau:X->Lambda^10X`. The second and third rows then give `tau beta=0` and `rho alpha=0`. Both inputs vanish. The first row remains in the actual map but is unnecessary for this injectivity proof.

For `T4`, set `rho=0` and use the fixed cubic and simultaneously chosen `sigma` from the preceding paragraph; `tau` may be arbitrary. The third row gives `Psi alpha+sigma gamma=0`. Exclusion of `sigma` from `Psi Lambda^4X` forces `gamma=0`, after which the cubic kernel equality gives `alpha=Psi a` for some `a` in `X`. The second row is now `sigma beta=0`, so its injectivity forces `beta=0`. The first row becomes `sigma Psi a=0`, and product injectivity forces `a=0`. Therefore all inputs vanish.

Each of these is an existence proof for a nonempty full-column-rank open in the common affine space of tuples `(tau,sigma,rho,Psi)`. This parameter space is irreducible. Its four nonempty opens therefore intersect. The zero coefficients used to prove separate nonemptiness are witness choices, not simultaneous constraints imposed on the resulting tuple. All four maps retain their shared actual exterior coefficients.

## Actual assembly and quantifier

At a tuple in that intersection, the largest-offset maps and the wedge argument make every string differential injective in each physical degree at most thirteen. Different strings remain separate summands. There are no incoming maps there in the exact model, so its cohomology vanishes in all these degrees. The accepted model transfers those vanishings to the actual nonic form on `25+12=37` variables.

Actual principal exterior duality pairs degrees `p` and `37-p`. It therefore removes every degree at least twenty-four. The remaining support bound is `[14,23]`, precisely the integer solution of `|2p-37|<=9`. This is closed GCW, with no assertion that its endpoint groups vanish.

The cohomology dimension in a fixed degree is its fixed chain dimension minus the ranks of the incoming and outgoing polynomial differential matrices. Each required vanishing is open in the full nonic coefficient space. The constructed actual witness satisfies the finitely many vanishings simultaneously, so their intersection is a nonempty full coefficient open; irreducibility makes it dense. The accepted fixed GCW-to-RC implication gives RC at this parameter pair, with the zero-index residue treated exactly as in the frozen conjecture.

The proof uses finitely many parameter choices at dimension twelve and yields the new complete dimension 37. It does not require a numerical rank, genericity within an arbitrary prescribed coefficient slice, an infinite intersection, or compatibility across dimensions. It does not prove dimension 36 or turn the resulting closed-window witness into a strong seed. The whole frozen source passes with these scope limits intact.
