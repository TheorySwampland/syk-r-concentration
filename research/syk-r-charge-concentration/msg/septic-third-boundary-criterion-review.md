# Septic third-boundary criterion review

Date: 2026-10-06. Reviewer: Lacia, /root/upstream_map/uniform_eight_fresh_review. Verdict: **PASS for the complete conditional source, without correction**, bound to SHA-256 ca81e31314fe01d631478ff90b6b1b40e941c37a6a8a032d9bc106e1eff5fae8.

The accepted GCW26/27 inputs and the new all-line quadratic incidence supply every hypothesis of the actual rank-seven coefficient theorem at $(n,q,p)=(27,7,10)$. The generic recurrence is valid. A genuine middle minor omitting at most 2932 rows and columns supplies the needed endpoint bound and would prove GCW28/29 and the fixed RC statements.

This is a conditional reduction. The source constructs no such minor and proves no bound $h_{10}(27,7)\le7$. Consequently this review establishes no new unconditional concentration dimension. The preceding GCW27 result allows the endpoint in degree ten.

## Binding and method

The [entire reviewed source](septic-third-boundary-criterion.md) was first examined after its freeze. All six bound dependency mains and reviews were read in full, and their hashes checked:

| Source or completed review | SHA-256 |
| --- | --- |
| [Third-boundary criterion](septic-third-boundary-criterion.md) | ca81e31314fe01d631478ff90b6b1b40e941c37a6a8a032d9bc106e1eff5fae8 |
| [Top-domain theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-candidate.md) | 3a19f79c34c02aa4d83f07d1a4d9872afb974917eb64e2d3c9adcbdd68ce07e5 |
| [Complete top-domain review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-compressed-review.md) | a0b7cf2edcd315d43c6cb99b60080f4ac66529af5e14316e5d4d04162de7656e |
| [Preceding concentration assembly](septic-second-boundary-concentration.md) | e9e3a2cef37942e71ac8c3cf16ef387e6d5334749b2c7c86938d1251564b4026 |
| [Complete concentration review](septic-second-boundary-review.md) | 7a451d491d450e913c0f292a4e1ce1f896a6005e58a296078d3dd7c1f2a343f8 |
| [Preceding boundary criterion](septic-second-boundary-criterion.md) | 9ad8d28088318610dde4d3c68e65ffe84f21cde766808f26ba08fce34d4a478b |
| [Complete criterion review](septic-second-boundary-criterion-review.md) | 8434cff32d4bf8fd610349c03b65af3840618e25b52925e095dca3b339d85f07 |

The concentration review had been fully read during this reviewer's preceding assignment; its unchanged bytes were checked here. The preceding assembly's initial pending wording is resolved by that complete accepted review and current result 11. Upstream acceptance entry 71 was checked for the top-domain theorem's precise conditional scope. Historical determinant replay and transitive rank lemmas are imported through the complete accepted reviews rather than recertified.

The model, exact index, closed-window definition, duality, and fixed GCW-to-RC implication in the [fixed baseline](../input/conjectures.baseline.tex) were read during the preceding assignment. Its bound hash is 774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365.

This reviewer did not derive, draft, or contribute preliminary checks to the new criterion. A newly assigned child, /root/upstream_map/uniform_eight_fresh_review/quadratic_incidence_check, independently checked the universal quadratic incidence and the classwise-to-simultaneous action bound, returning PASS. The present reviewer independently checked the entire source, including those arguments.

Only standard-library integer arithmetic, run through uv, was used to check the displayed binomial values. No matrix-rank search, historical certificate replay, source edit, immutable-input edit, aggregate edit, or commit was performed. Only this new review was written, using the Markdown style skill.

## Exact coefficient-theorem hypothesis

The accepted theorem concerns the actual boundary quotient and uses

$$
(n,q,p,t,r,m)=(27,7,10,6,9,1).
$$

Here $q$ is odd, $p\ge q$, $n\ge p+q+1$ reads $27\ge18$, and $q\ge m+3$ reads $7\ge4$. Its substantive cohomology requirements specialize as follows:

| Requirement | Evidence |
| --- | --- |
| $H_B^r=H_B^9=0$ | Full GCW27 open with support $[10,17]$ |
| $H_{B\bmod v}^9=0$ on a nonempty line open $W$ | Pullback of the full GCW26 open, support $[10,16]$, along one fixed quotient |
| $H_{B\bmod v}^{r-q}=H_{B\bmod v}^2=0$ on $U$, with complement codimension at least four | New quadratic incidence gives the condition on every line, so $U=\mathbb P(V)$ |
| $q\ge m+3$ | $7\ge4$ |

Since $m=1$, degree two is the only preceding boundary-resolution degree. There is no omitted degree $r-2q$. The earlier two-plane-ideal proof established only degrees zero and one, and is not substituted for this new degree-two hypothesis.

The accepted theorem's boundary resolution here is the actual map $\Lambda^2Q\to\Lambda^9Q$ followed by its cokernel. Degree-two exactness makes the preceding map injective on every fiber, so the cokernel is locally free on $U$. Its theorem proof uses the actual section and Hom identifications and the vanishing of $H^1(D_9(-1))$ after removing a locus of codimension at least four. The stated degree and dimension bounds place this application inside the reviewed range. No trivialization of the boundary quotient or unrestricted independent matrix action is assumed.

## Good-line open in degree nine

Fix a line $v_0\subset V$. The exterior coefficient quotient

$$
\Lambda^7V\longrightarrow\Lambda^7(V/v_0)
$$

is surjective. The inverse image of the accepted full GCW26 open is therefore nonempty and open in $\Lambda^7V$. For each $B$ there, the quotient cohomology in degree nine vanishes at $[v_0]$.

As the line varies, the quotient exterior spaces are vector bundles and the differential matrices are regular locally. Cohomology vanishing is a rank-open condition. The degree-nine exactness locus in $\mathbb P(V)$ is thus an open set containing $[v_0]$, hence a nonempty good-line open $W$. The proof correctly asks for this condition only on $W$; it makes no degree-nine assertion on every line.

## All-line quadratic incidence

Let $Q$ be the rank-26 universal quotient bundle on $\mathbb P(V)=\mathbb P^{26}$ and set

$$
S=\mathbb P(\Lambda^2Q),\qquad
\dim S=26+\binom{26}{2}-1=350.
$$

A point of $S$ is precisely a line $v$ and a projective nonzero quadratic $\beta$ on $V/v$. Fix one such point. Choose a basis of the quotient for which the $e_1e_2$ coefficient $c$ of $\beta$ is nonzero, and write $W=\langle e_3,\ldots,e_{26}\rangle$. Restrict the seven-form input to $\Lambda^7W$ and project the output to $e_1e_2\Lambda^7W$. Every component of $\beta$ except $ce_1e_2$ disappears under this projection. The resulting map is

$$
\gamma\longmapsto c\,e_1e_2\gamma,
$$

which is injective. Thus multiplication by $\beta$ on the quotient coefficient space has rank at least

$$
\binom{24}{7}=346104.
$$

The coefficient map from $\Lambda^7V$ to the quotient coefficient space is surjective, so the same rank bound holds before quotienting the coefficients. It applies to every nonzero quadratic, without a rank assumption on $\beta$.

The equation $\beta(B\bmod v)=0$ is the zero condition of the universal wedge map using the tautological line over $S$, so it defines a closed incidence in $S\times\Lambda^7V$. Each fiber over $S$ is a linear coefficient space of codimension at least 346104. No constant-rank or kernel-bundle assertion for this incidence is needed: the uniform fiber-dimension bound gives

$$
\dim I\le\dim\Lambda^7V+350-346104.
$$

The bundle $S$ is projective, hence projection to coefficient space is proper. Its image is the closed locus of coefficients with some line quotient and some nonzero quadratic annihilator. The dimension bound gives codimension at least

$$
346104-350=345754>0.
$$

Its complement is therefore a nonempty open in the full coefficient space. For every $B$ there and every line $v$, multiplication by $B\bmod v$ from degree two is injective. Since $2<7$, that degree has no incoming differential, and this is exactly $H_{B\bmod v}^2=0$. Taking $U=\mathbb P(V)$ satisfies the required bad-line codimension bound.

## Common open and actual target quotient

The GCW27 open, the fixed-line pullback of GCW26, the all-line quadratic-gap open, and the open where $h_B^{10}$ has its generic minimum are nonempty in the same irreducible affine space $\Lambda^7V$. Their finite intersection is nonempty. A certified-minor nonvanishing open, if supplied, may be intersected with them as well.

For a $B$ in this common open, the accepted theorem gives rank at least seven for every nonzero cohomology class in the evaluation

$$
\Lambda^6V\longrightarrow H_B^{16},\qquad
a\longmapsto[a\alpha].
$$

The theorem's ambient target quotient is $\Lambda^{16}V/(B\Lambda^9V)$. For a degree-ten cycle $\alpha$, the products $a\alpha$ are cycles, since $a$ has even degree and commutes with $B$. Changing $\alpha$ by $B\gamma$, with $\gamma$ of degree three, changes the product by $B(a\gamma)$ in precisely that degree-nine boundary source. Thus the quotient rank is the actual cohomological coefficient-action rank. No boundary term is lost.

## Incoming rank and minor threshold

The independent integer calculation gives

$$
M=\binom{27}{10}=8436285,\qquad
b=\binom{27}{3}=2925,\qquad
b+7=2932,\qquad
M-2932=8433353.
$$

On the GCW27 open, $H_B^3=0$ and there is no incoming source in degree $3-7=-4$. Therefore $B:\Lambda^3V\to\Lambda^{10}V$ is injective, and its rank is exactly 2925. This derives the full incoming rank from an already accepted premise; it does not assume a new rank certificate.

Top pairing identifies the rank of the actual middle matrix with the outgoing map $B:\Lambda^{10}V\to\Lambda^{17}V$. If one actual minor of size $M-k$ is a nonzero polynomial in the original shared seven-form coefficients, its nonvanishing gives a nonempty full coefficient open where $r_{10}\ge M-k$. On its intersection with the preceding opens,

$$
h_B^{10}=M-r_3-r_{10}\le k-2925.
$$

Hence $k\le2932$ gives the sufficient bound $h_{10}(27,7)\le7$. The stated equivalence of sufficient inputs is also correct: conversely, that generic cohomology bound and the generic incoming rank imply generic middle rank at least $M-2932$, so some minor of that size is a nonzero polynomial. A larger certified minor is also sufficient.

The minor may be principal or nonprincipal. A structural matching or a minor with artificially independent entries does not meet this condition. The specialization witnessing polynomial nonvanishing need not itself satisfy the other generic conditions; intersecting nonempty full-space opens is the valid simultaneous argument.

Because $B^2=0$, the incoming image lies in the middle kernel. A nonzero minor omitting fewer than 2925 rows and columns would define an open intersecting the incoming-rank open and contradict this containment. Thus every genuine nonzero minor must respect $k\ge2925$. The middle pairing is symmetric, since exchanging degree-ten arguments gives sign $(-1)^{100}=1$. There is no alternating-rank parity restriction. The omissions 2925 through 2932 are not excluded by parity, and the source correctly makes no attainability claim.

## One coefficient and the generic recurrence

Fix an admissible $B$ and let $H=H_B^{10}$, $h=\dim H$, and $A=\Lambda^6V$. If $h=0$, the required action bound is immediate. Otherwise form

$$
J=\{([\alpha],a)\in\mathbb P(H)\times A:[a\alpha]=0\}.
$$

For every $[\alpha]$, the coefficient kernel in $A$ has codimension at least seven. Hence

$$
\dim J\le h-1+\dim A-7.
$$

Projection to $A$ is proper because $\mathbb P(H)$ is projective. If its image is proper, generic $a$ has zero action kernel. If it dominates, the generic projective fiber has dimension at most $h-8$, so its vector-space kernel has dimension at most $h-7$. Non-dominating components can be excluded from the chosen coefficient open. In either case a generic single $a$ satisfies

$$
\dim\ker(a:H_B^{10}\to H_B^{16})
\le\max(0,h-7).
$$

This supplies one coefficient acting on the whole cohomology group, not a class-dependent choice. In particular $h\le7$ makes that action injective.

For the actual seven-form $F=B+z\wedge a$ the literal differential is

$$
F(x+z\wedge y)=Bx+z\wedge(ax-By).
$$

Its exact sequence is therefore

$$
H_B^{j-7}\xrightarrow{a}H_B^{j-1}\longrightarrow H_F^j
\longrightarrow H_B^j\xrightarrow{a}H_B^{j+6}.
$$

For $j<10$, the adjacent groups $H_B^{j-1}$ and $H_B^j$ vanish, preserving the entire old lower gap. At $j=10$, $H_B^9=0$ identifies $H_F^{10}$ with the action kernel. Choosing $B$ in the generic-minimum open and then the above $a$ gives an actual witness. The generic minimum in dimension 28 cannot exceed its degree-ten dimension. This proves exactly

$$
h_{10}(28,7)\le\max\{0,h_{10}(27,7)-7\}.
$$

The recurrence itself uses the accepted windows and the proved quotient incidence, not the still-missing minor.

## Conditional window and scope

Under the additional bound $h_{10}(27,7)\le7$, the cone has no cohomology in any degree at most ten. Exterior duality in dimension 28 removes every degree at least eighteen. The support is thus $[11,17]$, exactly the integer closed window

$$
\left[\left\lceil\frac{28-7}{2}\right\rceil,
\left\lfloor\frac{28+7}{2}\right\rfloor\right]=[11,17].
$$

One free spectator tensors cohomology with a two-term exterior algebra, giving support $[11,18]$ in dimension 29, exactly its closed GCW window. At each fixed dimension, the finitely many forbidden-degree cohomology vanishings define opens in the full coefficient space containing the actual witness, so the generic statements have the correct full-space quantifiers.

The fixed baseline then gives RC in every nonzero-index residue with the absolute index as its central multiplicity. At odd dimension 29, the endpoints eleven and eighteen belong to the zero-index residue; no extra multiplicity or endpoint-vanishing condition is imposed.

The source proves no endpoint bound from GCW27 alone: degree ten is an allowed endpoint there. It supplies no actual minor, no new unconditional GCW28 result, and no conclusion at dimension 30 or beyond from this criterion alone. Any independently known result at another dimension is unaffected. A future certificate must establish polynomial nonvanishing in the actual shared coefficients and undergo its own review.

## Final disposition

**PASS for the entire source at SHA-256 ca81e31314fe01d631478ff90b6b1b40e941c37a6a8a032d9bc106e1eff5fae8.** Every numerical and quotient hypothesis of the rank-seven theorem, the new all-line degree-two incidence, the incoming boundary, the actual-minor threshold, the simultaneous coefficient choice, the generic recurrence, and the conditional GCW28/29 and fixed RC consequences are justified. No correction or further rank computation is needed to accept this conditional criterion.
