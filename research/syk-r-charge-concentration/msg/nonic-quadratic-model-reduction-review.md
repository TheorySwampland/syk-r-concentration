# Nonic quadratic-model reduction review

Date: 2026-10-06. Reviewer: `/root/upstream_map/nonic_bridge_fresh_review`. Verdict: **PASS for the complete final source, without requested correction**, bound to SHA-256 `62ae9ee8012487bccd129b5189dafe72d1db393ebcf39c3eb2160d785dfc6b07`.

The exact support reduction is valid with the same actual auxiliary coefficients and quadratic powers. Its parity distinction is essential: even auxiliary dimension asks for the smaller model's ordinary closed GCW, while odd auxiliary dimension asks for its stronger interior support. At nine auxiliary variables, the two independent odd alternating blocks give

$$
h_F^{12}=h_F^{22}\ge2{,}874{,}609.
$$

The good old pairs form a nonempty open in the full pair parameter space. The cohomology lower bound is a closed determinantal condition, so this inequality extends to every old $D,L$ and every coefficient tuple in the stated family, including a pure auxiliary nine-form. The extension of the separate positive-power singleton bound is valid as well.

These results obstruct the specified family at dimension 34. They neither obstruct arbitrary nonic coefficients nor refute generic RC, and they add no complete RC dimension.

## Source binding

The complete [main source](nonic-quadratic-model-reduction.md) was read after freezing, including a full reading of its final strengthened version. The complete eight-variable source and its newly completed independent whole-source review were also read. The foundation had already been read and independently reviewed in full by this reviewer; its exact bytes and the completed review remain unchanged.

| File in `msg/` | SHA-256 |
| --- | --- |
| `nonic-quadratic-model-reduction.md` | `62ae9ee8012487bccd129b5189dafe72d1db393ebcf39c3eb2160d785dfc6b07` |
| `nonic-seed-bridge.md` | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` |
| `nonic-seed-bridge-review.md` | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |
| `nonic-eight-auxiliary-extension.md` | `ec334ea3983aeac3fa33988aa77ce0b96ff2a422a3b4c5f521a4cdb9c696a8fa` |
| `nonic-eight-auxiliary-extension-review.md` | `a20374b85edce235d877710a9d8e17e85a181a2c4bc6d1f26e61c583fac8ea1a` |

The complete direct premise sources and reviews behind the foundation were read and hash-checked in the preceding audit, as recorded in `nonic-seed-bridge-review.md`. They include the inverse-four-form seed, unrestricted quartic tail, full adjacent Laughlin theorem, depth theorem, six-variable theorem, and independently certified strong-21 source. The present proof uses their accepted consequences through the frozen foundation. No historical rank certificate or transitive literature proof was replayed.

## Independence and method

The reviewer did not participate in discovering, deriving, or drafting this reduction, the dimension-34 block argument, its strengthening by length-two strings, or its closure argument. Prior participation consists of the completed independent review of the foundation. The author supplied the strengthened final source during this audit, and the reviewer then read that complete version and checked the added block.

A fresh post-freeze child, `/root/upstream_map/nonic_bridge_fresh_review/one_operator_check`, independently read both new main sources and checked the support comparison, alternating-block signs, dense good-pair locus, and determinantal closure. It subsequently read the entire final strengthened source and passed the additional length-two contribution and final bound. This child was not a contributor to either discovery.

The only calculation was a short standard-library integer check of the Hilbert dimensions, paired multiplicities, primitive multiplicities, and the odd sizes 455 and 93. No exterior multiplication matrix, numerical rank, coefficient search, or certificate replay was used. No main source, immutable input, earlier review, aggregate, or TeX file was edited. The Markdown style skill was applied only to this new report.

## Exact dependency consequence

The foundation supplies an actual strong nonic pair $(D,L)$ on dimension 25 with all three depth injections, and gives the exact one-operator model for every allowed auxiliary coupling, including both $L^4\tau_1$ and the pure auxiliary term $\eta_9$. Its finite free-resolution argument preserves physical degree and the graded $\mathbb C[L]$ action. Thus no higher transfer term remains as an unproved premise of the present reduction.

The complete eight-variable source correctly derives the possible strings from strong support and depth. Its auxiliary existence argument is also sound: the accepted cubic seed on seven variables gives an injective two-vector multiplier after adding one spectator; the bad five-form incidence has dimension $7+35=42<56$; and the complement of the fixed 28-dimensional cubic image is another nonempty open. Their intersection supplies one actual simultaneous coefficient choice. Its low-degree table covers every string beginning by degree eleven, including the mixed length-four map. The independently completed whole-source review accepts that complete construction.

For the present note, the directly needed material from that source is the complete string list, its positive multiplicities, and the positive-power singleton bound. Those assertions are independently checked below; no new coefficient search is assumed.

## Complete string profile

Write $t=L$ with degree two. A string beginning at $a$ and having length $r$ has center $a+r-1$. Depth three gives center at least twelve. Since multiplication by the even quadratic is self-adjoint under exterior cohomology duality, a string has a dual string of center $25-(a+r-1)$. Applying the lower center bound to both forces center twelve or thirteen.

Together with support $[9,16]$, this gives exactly

$$
(a,r)=(9,4),(10,3),(11,2),(12,1),
\qquad
(10,4),(11,3),(12,2),(13,1).
$$

The dual starting degree is $25-(a+2r-2)$. Hence the strings of each fixed length are paired exactly as the source states, with equal multiplicities.

Strongness fixes the four independent Hilbert dimensions. The incoming maps in degrees zero through three are injective, and the maps from degrees nine through twelve onto degrees eighteen through twenty-one are surjective. Thus

$$
h_D^p=\binom{25}{p}-\binom{25}{p+9}-\binom{25}{p-9},
\qquad 9\le p\le12.
$$

These are respectively $1{,}562{,}274$, $3{,}091{,}635$, $4{,}403{,}970$, and $5{,}185{,}350$. Comparing successive degrees with the complete string list gives

| Length | Paired starting degree | Multiplicity of each type |
| --- | --- | --- |
| 4 | 9, 10 | $1{,}562{,}274$ |
| 3 | 10, 11 | $1{,}529{,}361$ |
| 2 | 11, 12 | $1{,}312{,}335$ |
| 1 | 12, 13 | $781{,}380$ |

Every multiplicity is positive. In particular, the argument uses the actual presence of every type, beyond merely listing types permitted by the center bound.

## Support comparison with the smaller model

For a symplectic six-dimensional space $W$, multiplication by $\omega$ has strings beginning at $j$ of length $4-j$, for $0\le j\le3$. Their primitive multiplicities are

$$
\binom6j-\binom6{j-2}=1,6,14,14.
$$

The spectator copy $z\Lambda W$ shifts each starting degree by one without changing its length. Shifting both copies by nine therefore produces precisely the eight old string types, all with positive multiplicity.

The exact model for the full coefficient family has differential

$$
\Gamma_H\bigl(t^3\mu_{\Psi_3}+t^2\mu_{\rho_5}+t\mu_{\sigma_7}+\mu_{\eta_9}\bigr).
$$

The term $t^4\tau_1$ is zero on old cohomology because its support has width seven. Every remaining operator preserves each homogeneous cyclic summand, including the term with $t^0$. On a given summand, the parity sign is constant. Its differential is therefore determined by the length, starting degree, and the very same four auxiliary coefficients.

One may choose the string bases as $u,tu,\ldots$ on $H_D$ and as $v,\omega v,\ldots$ on the symplectic model. The identification intertwines the actual operator and all its powers; no separate renormalization of the coefficients or of different powers is needed. A degree-nine shift multiplies the common differential sign by minus one, which changes neither kernels nor images.

Changing a positive multiplicity only repeats or removes duplicate copies of a complex already present. Since no type is absent on either side, it changes cohomology dimensions but cannot change which degrees support cohomology. Thus the cohomology support agrees with the degree-nine shift of the model on $\Lambda W\otimes\Lambda\langle z\rangle\otimes\Lambda X$.

The latter differential is literal exterior multiplication by

$$
C'=\omega^3\Psi_3+\omega^2\rho_5+\omega\sigma_7+\eta_9,
$$

which does not involve $z$. The free spectator decomposition therefore proves exactly

$$
\operatorname{supp}H_F
=(9+\operatorname{supp}H_{C'})\cup(10+\operatorname{supp}H_{C'}).
$$

This is a support identity; it does not assert equality of Hilbert functions or an isomorphism between modules of different multiplicities.

## Window parity

The integer closed GCW window on dimension $25+s$ is

$$
\left[8+\left\lceil\frac s2\right\rceil,
17+\left\lfloor\frac s2\right\rfloor\right].
$$

For both translates of a degree $a$ in the smaller support to lie in it, the necessary and sufficient inequalities are

$$
a\ge\left\lceil\frac s2\right\rceil-1,
\qquad
a\le7+\left\lfloor\frac s2\right\rfloor.
$$

If $s=2r$, this is $[r-1,r+7]$, exactly the ordinary nonic closed window on dimension $s+6=2r+6$. If $s=2r+1$, it is $[r,r+7]$ on dimension $2r+7$, exactly the strong nonic band. The ordinary closed window in the odd case would instead be $[r-1,r+8]$; its two endpoints are deliberately excluded by the reduction.

Consequently the dimension-33 construction corresponds to closed GCW in the restricted model on fourteen variables, and a dimension-35 construction would correspond to closed GCW in the restricted model on sixteen variables. These equivalences do not promote unrestricted smaller-dimensional existence to existence inside the displayed symplectically invariant coefficient family.

## Fifteen-variable parity obstruction

At $s=9$, the smaller form would need support $[4,11]$ on dimension fifteen. Strongness would therefore require injectivity of multiplication by $C'$ in degree three. The top pairing identifies this map with an alternating bilinear form on $\Lambda^3\mathbb C^{15}$: interchanging the two source vectors gives sign $(-1)^{3\cdot3}=-1$.

The source and target dimensions are both $\binom{15}{3}=455$, which is odd. The alternating matrix is singular. Its nonzero degree-three kernel gives cohomology because the incoming degree is $3-9<0$. Thus no nonic coefficient on fifteen variables can have that strong band, and in particular the smaller restricted model cannot have it.

This does not contradict ordinary GCW at dimension fifteen, whose permitted window is $[3,12]$. The contradiction is to the stronger band demanded by the support reduction. It proves failure of GCW34 for the original family with a depth-three old pair before the quantitative and closure arguments.

## Length-four block

For a length-four string beginning at nine, total degree twelve has exactly the source

$$
u\Lambda^3X\oplus tuX.
$$

Its only possible nonzero targets are $t^3u\Lambda^6X$ and $t^2u\Lambda^8X$. The source and target both have dimension $84+9=93$. Direct multiplication gives

$$
(\alpha,y)\longmapsto
(\Psi_3\alpha+\rho_5y,\ \rho_5\alpha+\sigma_7y).
$$

The old parity sign is the same on $u$ and $tu$ and is harmless. The omitted $t^4$ contribution is zero in the string. The omitted pure auxiliary terms have degrees twelve and ten, and $\sigma_7\alpha$ has degree ten, all above nine.

Pairing the two target components with $\Lambda^3X$ and $X$ gives the exact bilinear form displayed in the source. On a diagonal input, $\alpha^2=y^2=0$ because both degrees are odd, and the two mixed terms are

$$
\rho_5y\alpha+\rho_5\alpha y=0.
$$

It is alternating, and characteristic zero makes its matrix skew-symmetric. Its odd size forces a nonzero kernel. Each of the $1{,}562{,}274$ length-four strings beginning at nine contributes at least one independent degree-twelve cycle. This conclusion permits every choice of $\Psi_3,\rho_5,\sigma_7$, and $\eta_9$.

## Length-two block and combined bound

For a length-two string beginning at eleven, degree twelve has source $uX$ only. Powers $t^2$ and above vanish. The pure auxiliary term has degree ten after multiplying the source vector, so it vanishes as well. The remaining differential is precisely

$$
u y\longmapsto tu\,\sigma_7y,
\qquad \sigma_7:X\longrightarrow\Lambda^8X.
$$

Its top pairing is $(y,z)\mapsto\operatorname{vol}_X(\sigma_7yz)$, alternating on the odd-dimensional space $X_9$. Hence its kernel is nonzero. There are $1{,}312{,}335$ such strings, distinct from all length-four summands.

The polynomial differential preserves the direct decomposition into strings. These two sets of cycles consequently cannot cancel across summands. The exact model has no total degree-three space, so no incoming boundary can kill any of their degree-twelve classes. Thus

$$
h_F^{12}\ge1{,}562{,}274+1{,}312{,}335=2{,}874{,}609.
$$

The one-operator theorem transfers this to actual principal cohomology. Exterior duality on dimension 34 gives $h_F^{22}=h_F^{12}$. Both degrees lie outside the required window $[13,21]$.

The arbitrary linear term is included through the exact theorem and $L^4H_D=0$. The arbitrary pure auxiliary nine-form is included through the explicit degree exclusions in both blocks. No chosen contraction, first-order truncation, or absence of mixed higher terms is being assumed.

## Dense good-pair locus

Let $\mathcal A=\Lambda^9V$ and $\mathcal B=\Lambda^2V$. Strongness on dimension 25 is equivalent to invertibility of the critical map in degree eight: strongness makes its kernel zero, and the two exterior dimensions agree; conversely that isomorphism forces every lower map injective and duality gives the upper vanishing. The determinant therefore makes the strong locus a nonempty open in $\mathcal A$.

On this locus all differential ranks are constant. In degrees at most eight they are the source dimensions; the dual ranks give the remaining ones. The kernels and images are consequently algebraic subbundles locally, and their cohomology quotients are vector bundles of the fixed Hilbert dimensions already calculated.

After pulling these bundles to the product with $\mathcal B$, multiplication by the universal quadratic and its powers gives regular bundle maps. Their coefficients retain the actual common dependence on $L$. The three required injections in degrees nine, ten, and eleven are open rank conditions. They define an open subset $G$ of the full pair space $\mathcal A\times\mathcal B$, since the strong locus itself is open.

The independently accepted alphabet and depth bridge supply one point of $G$. Thus $G$ is nonempty. The full pair space is affine and irreducible, so $G$ is dense in it. No assertion that every strong $D$ admits depth three, or that the maps are open without restricting to locally constant cohomology, is needed.

## Closed extension to every old coefficient

For nine auxiliary variables let $\mathcal T$ be the displayed affine coefficient space of $\tau_1,\Psi_3,\rho_5,\sigma_7,\eta_9$. The actual exterior coefficient $F$ is a polynomial function of $(D,L,\mathcal T)$. The preceding argument proves the lower bound on all of $G\times\mathcal T$, a dense open in the irreducible full parameter space.

For every parameter point, including nonstrong $D$ and arbitrary $L$, oddness gives $F^2=0$ and the exact cohomology dimension formula

$$
h_F^{12}=\binom{34}{12}-\operatorname{rank}d_3(F)-\operatorname{rank}d_{12}(F).
$$

The sum of the two ranks is the rank of their block-diagonal matrix. Its entries are polynomial in the actual parameters. Therefore $h_F^{12}\ge2{,}874{,}609$ is a closed determinantal condition. It contains the dense subset $G\times\mathcal T$, and hence contains every parameter point. Exterior duality gives the same degree-22 bound everywhere.

This step does not extend the string decomposition or its no-incoming-boundary statement to bad pairs. Instead it extends the resulting bound using the full cohomology rank formula, which includes both incoming and outgoing ranks at every point. Nor does it require the coefficient map from this parameter space to all nonic forms to be dominant. The conclusion is exactly universal on the specified polynomial family.

For the positive-power family at any fixed auxiliary dimension, the same argument applies to the $781{,}380$ degree-twelve singleton classes proved on $G$. Each singleton is killed by every positive power of $L$, and no incoming degree-three model term exists. Its lower bound is again a closed condition in the corresponding full parameter space, so it extends to arbitrary old $D,L$. This separate assertion excludes a pure auxiliary term, which could act on a singleton. The stronger dimension-34 bound above explicitly includes that term.

## Final disposition

**PASS for the complete final source at SHA-256 `62ae9ee8012487bccd129b5189dafe72d1db393ebcf39c3eb2160d785dfc6b07`.** The exact support identity, changed positive multiplicities, even/odd window distinction, both independent alternating blocks, final lower bound $2{,}874{,}609$, dense good-pair locus, closed extension to all old coefficients, and separate singleton extension are justified. No source correction, numerical rank calculation, or additional certificate replay is required for this verdict.
