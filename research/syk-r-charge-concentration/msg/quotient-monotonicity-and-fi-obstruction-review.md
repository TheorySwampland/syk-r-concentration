# Quotient monotonicity and FI obstruction review

Date: 2026-10-06. Reviewer: Lacia, `/root/upstream_map/uniform_eight_fresh_review`. Verdict: **PASS for the complete frozen source, without correction.**

Reviewed source: `msg/quotient-monotonicity-and-fi-obstruction.md`, relative to the research unit. Its verified SHA-256 is `d360a2f0d2cd602d4ad033906ebd2c5b5daeb253bac8cf5835823f9f32bc4dac`.

## Independence and method

This reviewer had no discovery, derivation, drafting, or preliminary-check involvement in the source. The entire written proof, every stated conclusion, the imported short-range and index interpretations, and the cited external theorem scopes were checked. The source was not changed.

The existing uninvolved child `string_edge_audit` independently checked the exact cone sequence, zero-quotient construction, bad-locus projection, and disjoint-volume control, including zero and small ambient dimensions. It returned PASS at the bound hash. The existing uninvolved child `bounded_block_check` independently checked the root-of-unity identity, ordinary FI dimension bound, dual and centered-band scope, and disjoint-volume control, and returned PASS at the same hash. Its independent child separately confirmed the polynomial identity and volume calculation. The present reviewer independently checked all of these arguments and verified the external citations directly.

The review used analytic reasoning, source reads, and hash checks. It performed no numerical rank trial, differential-matrix construction, certificate replay, aggregate edit, or commit.

## Actual quotient and mapping cone

Exterior functoriality gives

$$
(\Lambda f)(C\alpha)=((\Lambda^qf)C)(\Lambda f)(\alpha),
$$

so every linear map induces the asserted degree-preserving map of complexes and hence a map on cohomology. No injectivity or surjectivity assertion follows from functoriality alone.

Place $x$ before the old factors and write an element as $\alpha+x\beta$. For odd $q$,

$$
(D+xB)(\alpha+x\beta)=D\alpha+x(B\alpha-D\beta).
$$

The exact sequence of complexes with subcomplex $x\Lambda U$ and quotient $\Lambda U$ has connecting action $B$. In degree $p$, the incoming connecting map is $B:H_D^{p-q}\to H_D^{p-1}$ and the outgoing one is $B:H_D^p\to H_D^{p+q-1}$. This gives exactly the kernel/cokernel sequence in equation (1), including the contribution of every incoming boundary. The quotient map's image is the displayed kernel; the source correctly does not replace that image with all of $H_D^p$.

## Zero-quotient bound

The coefficient $C\in\Lambda^qV$ canonically defines an alternating $q$-linear form on $V^*$. If its restriction to a $k$-space $L$ is zero, the condition on a new vector is the kernel of a linear map from $V^*$ to $(\Lambda^{q-1}L)^*$. Thus it imposes at most $\binom{k}{q-1}$ independent equations, and its solution space contains $L$.

Under the proposed hypothesis, at every $k\le d-1$ the solution space has dimension at least

$$
N-\binom{k}{q-1}
\ge d+\binom{d-1}{q-1}-\binom{k}{q-1}
\ge d>k.
$$

This is strict even in the final extension step. Adding a vector outside $L$ keeps the alternating form zero on the enlarged subspace, since terms with repeated new vectors vanish. The final inclusion $L\hookrightarrow V^*$ dualizes to a surjection $V\twoheadrightarrow L^*$, whose projected coefficient is zero. This proves the theorem with the stated threshold for every coefficient.

At $d=q+1$, the bound becomes $N\ge q+1+q=2q+1$. The zero coefficient in dimension $d>q$ has nonzero $H^0$, strictly below its lower window endpoint. At $d=q$ the window includes degree zero, and the source correctly makes no bad-quotient conclusion there.

The complete accepted density theorem and its whole-source review imply GCW at $N=2q+1$, since this lies in $q\le N\le3q$. Hence actual accepted good forms also have the asserted coefficient-dependent bad quotient. For a fixed surjection $f$, the map $\Lambda^qf$ is surjective, so the inverse image of any separately known nonempty good open is nonempty and open. These two assertions have different quotient quantifiers and are fully compatible. The source neither deduces generic quotient control nor rules it out.

## Projection of the whole failure locus

For a fixed degree $p$, oddness gives $\operatorname{im}d_{p-q}\subseteq\ker d_p$, and therefore

$$
\dim H_C^p=\binom Np-r_{p-q}-r_p.
$$

The sum of these ranks is the rank of the block diagonal map built from the two physical differentials. Thus nonzero cohomology in any forbidden degree is a determinantal closed condition. A finite union over those degrees proves the stated closedness of $\mathcal B_q(V)$, without an independent-entry assumption.

Summing the same dimension identity gives exactly

$$
P_{H_C}(t)=(1+t)^N-(1+t^q)\sum_pr_pt^p.
$$

At $\zeta=e^{\pi i/q}$, $1+\zeta^q=0$ and $1+\zeta\ne0$. Hence $P_{H_C}(\zeta)\ne0$ and $H_C\ne0$ for every actual coefficient. This includes the zero coefficient and ambient dimensions below $q$.

The spectator extension has the exact tensor cohomology $H_C(V)\otimes\Lambda S$. Its old classes survive by tensoring with $1$. With $M=2N+q+1$, the new lower endpoint is $N+\tfrac12$, so every old degree $p\le N$ is strictly outside the new window. At least one such class exists by the preceding identity. Moreover, $M$ is even, so the accepted nonzero even-dimensional residue indices make this a fixed-RC failure as stated. Standard projection back to $V$ returns the original arbitrary coefficient.

Consequently equation (7) is surjectivity onto the entire coefficient space, not merely a dense subset or its closure. It holds even for $N=0$. Any family containing all failure loci and preserved by all surjective linear maps is therefore the whole form functor. The conclusion needs no closedness hypothesis. In particular, the bad loci themselves are not projection compatible: one can project such a bad extension onto a good target in the accepted range.

## External noetherianity scope

The cited Draisma PDF was checked at version `1705.01419v4`. Section 1.2 defines a closed categorical subspace using both objectwise closedness and compatibility with morphisms. Theorem 1 gives topological noetherianity for a finite-degree polynomial functor over an infinite field. Corollary 3 gives the corresponding noetherianity for invariant closed subsets of the inverse limit under the infinite general linear group. These are exactly the hypotheses distinguished in the source. [Draisma, Theorem 1 and Corollary 3](https://arxiv.org/pdf/1705.01419v4).

Here $V\mapsto\Lambda^qV$ has the required fixed finite degree over $\mathbb C$. The obstruction is the failure family's incompatibility with projections, which the source proves directly. The theorem does not apply to arbitrary unrelated closed loci in separate dimensions. Equation (7) makes the proposed projection-compatible enlargement trivial, but says nothing against applying noetherianity to a different structured incidence object. The cited result is used only for this scope comparison; none of the new algebraic conclusions requires its proof.

## Exponential dimension and ordinary FI generation

The coefficients of $P_{H_C}$ are nonnegative integers, and $|\zeta|=1$. The triangle inequality and the preceding exact evaluation give

$$
\dim H_C=P_{H_C}(1)\ge |P_{H_C}(\zeta)|
=|1+\zeta|^N
=\left(2\cos\frac{\pi}{2q}\right)^N.
$$

For fixed $q\ge3$ the base is greater than one. This is a total-dimension lower bound for every coefficient, independent of GCW and of any choice of compatible maps.

If finitely many vectors in set sizes $d_i\le D$ generate an ordinary FI module, their images under all injections into an $N$-element set span its value there. Compositions of injections are themselves such injections, so no additional iterated generators are missed. The number of images is bounded by $\sum_i(N)_{d_i}=O(N^D)$. The exponential lower bound contradicts this for any proposed FI structure on the total cohomology of any coefficient sequence.

The citation to Church–Ellenberg–Farb was checked in version `1204.4533v4`: Definition 1.2 is the finite-generator definition used here, and Theorem 1.5 asserts eventual polynomial characters and dimensions in characteristic zero. The elementary image count already proves the weaker upper bound required by the source, without a stability-range theorem. [Church–Ellenberg–Farb, Definition 1.2 and Theorem 1.5](https://arxiv.org/pdf/1204.4533v4).

For the dual co-FI interpretation, pointwise finite-dimensional duality preserves the same exponential dimensions and converts a co-FI object into an FI object. That dual FI object therefore cannot be finitely generated. If finite generation is instead meant literally in the category of co-FI modules, finitely many generators can only map to set sizes no larger than their maximum, so eventual nonzero values also exclude it. No extra positive finite-generation assertion about a larger coefficient category is inferred.

## Centered band and fixed degree

At even $N=2n$, GCW permits exactly the $q$ integer offsets

$$
-\frac{q-1}{2}\le a\le\frac{q-1}{2}.
$$

If the chosen coefficients satisfy GCW in those dimensions, the sum of the corresponding cohomology dimensions is the full total dimension. If all $q$ offset sequences were finitely generated FI modules in the variable $n$, their finite direct sum would have polynomial dimension, contradicting the exponential bound along $N=2n$. The premise is explicitly conditional on concentration of the chosen even-dimensional coefficients. The conclusion excludes simultaneous finite generation of all offsets; it does not establish a failure for every individual offset.

For a volume form on a $q$-space, the only nonzero differential is the isomorphism from degree zero to degree $q$. After removing its incoming scalar boundary, its cohomology polynomial is

$$
(1+t)^q-1-t^q.
$$

Oddness of $q$ gives the usual tensor differential for a sum of disjoint volumes. Thus $k$ blocks and $s$ spectators have the exact cohomology polynomial

$$
\bigl((1+t)^q-1-t^q\bigr)^k(1+t)^s.
$$

Its first term is $q^kt^k$. With $k=p+1$, this supplies a witness with vanishing in every degree through $p$ for every $N\ge q(p+1)$. Simultaneous vanishing in finitely many fixed degrees is open by the same physical-rank formula used above, so equation (10) follows generically in the full coefficient space. No incoming boundary is dropped, even when the tested degree exceeds $q$.

The bottom class lies strictly below the GCW window exactly when $kq+s>2k+q$. Equality is an allowed endpoint and is not called a failure. For fixed $q>2$, taking $k$ arbitrarily large gives special actual examples exact through any prescribed finite lower degree but bad later. This verifies the distinction between fixed-charge stability and the moving central boundary. It does not turn these special coefficients into generic counterexamples.

## Bound dependency and final scope

The complete accepted density source and its complete independent review were reread, as were the BGG/global-structure source with its review and the first-failure generator-gap source used for comparison. Their relevant interpretations were checked. The baseline's exact closed window, universal RC/GCW equivalence, and even-dimensional index fact were checked; the current orientation documents and accepted-result boundary were read for scope. The following hashes were recomputed.

| Source or review, relative to the research unit | SHA-256 |
| --- | --- |
| `input/conjectures.baseline.tex` | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |
| `input/upstream/work/exterior-product-density-rank-stratum-injectivity.md` | `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079` |
| `input/upstream/work/exterior-product-density-generator-gap-review.md` | `c469c0acd9b844cfc95ce716a1a350c0782898464bdab58e3973622a6a6b44be` |
| `msg/bgg-global-structure.md` | `82c67804604e76d2de27ade5ec5123c35282b50bbd524cd18e50746a6a7e2021` |
| `msg/bgg-global-structure-review.md` | `fd38937d76a0c4fe91fbb9e9952c9b165a42c00f3166612ea5531d9610e3dfcb` |
| `input/upstream/work/generator-gap.md` | `7e8ea4702d51267c1db4103fe2fc55d782eb92f0467cfe99d53189b0fb544f86` |

The source proves the explicit zero-quotient bound, projection surjectivity of the bad locus, and the total-cohomology obstruction to ordinary FI finite generation. Its scope is exact: these exclude the displayed monotonicity and finite-generation premises, while leaving generic quotient arguments, different structured noetherian objects, and broader coefficient categories open. No new concentration dimension, successful cofinal construction, or counterexample to generic full-space RC is claimed. The complete frozen source passes without correction.
