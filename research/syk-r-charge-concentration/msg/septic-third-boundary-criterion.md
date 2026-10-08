# Septic third-boundary minor criterion

Date: 2026-10-06. Author: Lacia (`/root/upstream_map/nonic_seed_scope_review`). Status: complete conditional criterion, frozen for fresh whole-source review. The parent proposed the omission threshold; the author and `/root/upstream_map/nonic_seed_scope_review/third_boundary_quotient_check` independently checked the theorem hypotheses and the new all-line quadratic incidence. These contributors are not fresh reviewers. No minor is constructed or certified here, and no numerical rank search or historical certificate replay was performed.

## Statement

For a generic seven-form on 27 variables, let $h_{10}(27,7)$ denote its degree-ten cohomology dimension. The already accepted GCW statements at dimensions 26 and 27 imply

$$
h_{10}(28,7)\le\max\{0,h_{10}(27,7)-7\}.
$$

Consequently, $h_{10}(27,7)\le7$ suffices for generic GCW and the fixed RC statement at dimensions 28 and 29. An equivalent sufficient input is a nonzero actual middle minor with omission $k\le2932$ at $(n,q,p)=(27,7,10)$: its size must be at least

$$
\binom{27}{10}-2932=8{,}433{,}353.
$$

The minor may be principal or nonprincipal, but it must use the original shared seven-form coefficients. This note supplies neither such a minor nor the required endpoint bound. The existing GCW27 statement permits degree-ten cohomology and does not imply that bound.

## Accepted coefficient theorem and preceding window

Use the accepted top-domain rank-$q$ theorem with

$$
(n,q,p,t,r,m)=(27,7,10,6,9,1),
\qquad t=q-1,\quad r=p-1,\quad m=\lfloor r/q\rfloor.
$$

Its numerical hypotheses hold: $27\ge p+q+1=18$ and $7\ge m+3=4$. Its remaining requirements are $H_B^9=0$, quotient degree-nine exactness on a nonempty open of lines, and quotient degree-two exactness on an open whose complement has codimension at least four. Degree two is the sole preceding boundary-resolution degree $r-q$.

The independently accepted septic second-boundary assembly gives full coefficient opens with support $[10,16]$ at dimension 26 and $[10,17]$ at dimension 27. The latter supplies $H_B^9=0$ and the entire lower gap. To obtain the required good-line open, fix one line $v_0\subset V=\mathbb C^{27}$. The map $\Lambda^7V\to\Lambda^7(V/v_0)$ is surjective, so the inverse image of the GCW26 open is nonempty and open. For each $B$ in this inverse image, quotient degree-nine exactness holds at $[v_0]$ and remains open as the line varies. Thus it holds on a nonempty line open $W$. No degree-nine assertion on every line is used.

## Every line quotient has a generic quadratic gap

Let $Q$ be the rank-26 universal quotient bundle on $\mathbb P(V)$. Pairs $(v,[\beta])$ with $0\ne\beta\in\Lambda^2(V/v)$ form the projective bundle $\mathbb P(\Lambda^2Q)$, of dimension

$$
26+\binom{26}{2}-1=350.
$$

For each pair, the coefficient condition $\beta\wedge(B\bmod v)=0$ has codimension at least $\binom{24}{7}=346104$ in $\Lambda^7V$. To verify this directly, choose a basis of $V/v$ in which the $e_1e_2$ coefficient of $\beta$ is nonzero. Restrict the seven-form input to the complementary 24-space. Projecting the product onto terms containing both $e_1,e_2$ gives that nonzero coefficient times $e_1e_2$ times the input. This restriction is injective and proves the claimed rank bound. The coefficient quotient from $V$ to $V/v$ is surjective, so the same bound holds on the full original coefficient space.

The incidence defined by this vanishing is closed in $\mathbb P(\Lambda^2Q)\times\Lambda^7V$. The parameter bundle is projective, so its projection to coefficient space is closed. Its fibers over the parameter bundle have codimension at least 346104; hence its coefficient image has codimension at least

$$
346104-350=345754>0.
$$

Outside that image, every line quotient has injective multiplication in degree two. Since $2<7$, there is no incoming differential in that degree, so $H_{B\bmod v}^2=0$ for every line. The coefficient theorem may therefore take $U=\mathbb P(V)$; its empty bad-line locus satisfies the required codimension-four bound. This proves the additional boundary hypothesis, rather than extrapolating the preceding degree-one two-plane-ideal argument.

## Incoming rank and actual minor

Put

$$
M=\binom{27}{10}=8{,}436{,}285,
\qquad b=\binom{27}{3}=2925.
$$

The actual middle pairing is $A_B(x,y)=[B\wedge x\wedge y]_{\mathrm{top}}$ on $\Lambda^{10}V$. Its rank equals that of $B:\Lambda^{10}V\to\Lambda^{17}V$. The incoming map is $B:\Lambda^3V\to\Lambda^{10}V$. On the accepted GCW27 open, $H_B^3=0$ and there is no incoming differential into degree three, so this map is injective and has rank $b$.

Suppose a genuine $(M-k)$ minor polynomial is nonzero. Its nonvanishing gives a nonempty full coefficient open with $r_{10}\ge M-k$. Intersect it with the GCW27 open, the fixed-line pullback of GCW26, the all-line quadratic-gap open, and, for the generic recurrence, the open where $h_B^{10}$ attains its generic minimum. These are finitely many nonempty opens in the same irreducible affine coefficient space, so their intersection is nonempty. Since $B^2=0$, the entire incoming image lies in the middle kernel, and

$$
h_B^{10}=M-r_3-r_{10}\le k-2925.
$$

Thus $k\le2932$ implies $h_B^{10}\le7$. The specialization certifying the minor need not itself satisfy all the other conditions. The incoming boundary forces every nonzero minor to omit at least 2925 vertices: otherwise its nonvanishing open would contradict the incoming-rank open. The pairing is symmetric because $p=10$ is even. There is no alternating-rank parity restriction, so omission 2925 is not excluded by parity, nor are any of the integer omissions from 2925 through 2932 excluded on that ground. No attainability claim is made.

## Cone, spectator, and scope

Choose one admissible $B$ from the common open and write $h=\dim H_B^{10}$. The accepted theorem gives rank at least seven, for every nonzero $[\alpha]\in H_B^{10}$, to the actual coefficient evaluation

$$
\Lambda^6V\longrightarrow H_B^{16},\qquad a\longmapsto[a\alpha].
$$

Its target retains the actual boundary quotient by $B\Lambda^9V$. Products of cycles remain cycles. The incidence of $([\alpha],a)$ with $[a\alpha]=0$ has dimension at most $h-1+\dim\Lambda^6V-7$. If it dominates the coefficient space, the generic projective action kernel has dimension at most $h-8$; otherwise generic action kernels vanish. Thus a generic single coefficient $a$ has kernel dimension at most $\max(0,h-7)$. In particular, when $h\le7$, one $a$ acts injectively on the whole $H_B^{10}$; this is not an interchange of classwise and simultaneous quantifiers.

For the actual seven-form $F=B+z\wedge a$, the literal cone sequence is

$$
H_B^{j-7}\xrightarrow{a}H_B^{j-1}\longrightarrow H_F^j
\longrightarrow H_B^j\xrightarrow{a}H_B^{j+6}.
$$

The old lower gap gives $H_F^j=0$ for $j<10$, and $H_B^9=0$ identifies $H_F^{10}$ with the action kernel. This proves the generic recurrence in the statement. Under $h\le7$, exterior duality on 28 variables removes all degrees at least 18, giving support $[11,17]$, exactly GCW28. One free spectator gives support $[11,18]$, exactly GCW29. At each dimension, the actual witness makes the finite intersection of forbidden-degree vanishing opens nonempty in the full coefficient space. The accepted fixed GCW-to-RC implication then applies, with no extra requirement on the odd-dimensional zero-index residue. No conclusion at dimension 30 or beyond follows from this criterion alone.

## Frozen source binding

The complete following source and review pairs were read; historical certificate replays were imported through their accepted reviews. All digests are SHA-256, and no listed source was changed.

| Artifact | Digest | Role |
| --- | --- | --- |
| [Top-domain theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-candidate.md) | `3a19f79c34c02aa4d83f07d1a4d9872afb974917eb64e2d3c9adcbdd68ce07e5` | Actual coefficient rank with the boundary quotient |
| [Completed top-domain review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-compressed-review.md) | `a0b7cf2edcd315d43c6cb99b60080f4ac66529af5e14316e5d4d04162de7656e` | Acceptance with precisely the four hypotheses |
| [Preceding concentration assembly](septic-second-boundary-concentration.md) | `e9e3a2cef37942e71ac8c3cf16ef387e6d5334749b2c7c86938d1251564b4026` | Generic GCW26 and GCW27 |
| [Completed concentration review](septic-second-boundary-review.md) | `7a451d491d450e913c0f292a4e1ce1f896a6005e58a296078d3dd7c1f2a343f8` | Complete acceptance, including fixed RC |
| [Preceding boundary criterion](septic-second-boundary-criterion.md) | `9ad8d28088318610dde4d3c68e65ffe84f21cde766808f26ba08fce34d4a478b` | Earlier cone and generic-intersection specialization |
| [Completed criterion review](septic-second-boundary-criterion-review.md) | `8434cff32d4bf8fd610349c03b65af3840618e25b52925e095dca3b339d85f07` | Full hypothesis, incidence, and fixed-window audit |

The preceding criterion treated quotient boundary degrees zero and one only. The projective-bundle argument above supplies the new degree-two requirement. This conditional source requires a separate fresh whole-source review before promotion; a later certificate must independently establish its own actual minor.
