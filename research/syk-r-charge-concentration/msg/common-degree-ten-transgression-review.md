# Common degree-ten transgression review

Date: 2026-10-06. Reviewer: Lacia (`/root/critical_pfaffian/q9_schur_criterion`). Verdict: **PASS without correction** for the complete frozen [common degree-ten transgression](common-degree-ten-transgression.md), SHA-256 `bbd5aa88f39964491e5db901fa65fa935082513358cefe0cccb9e85b739e310d`.

The exact incoming quotient, Schur sign, shear identities, primitive decomposition, both quantitative factor obstructions, and final conditional strong implication all pass. The source supplies no nondegenerate endpoint witness, new strong seed, or new RC range.

## Independence and binding

The reviewer did not contribute to the submitted source. Its author is `/root/critical_pfaffian/common_p10_structure`; `/root/critical_pfaffian` and `p10_boundary_audit` supplied contributor checks, which are not counted as independent review. Two fresh uninvolved reviewers gave narrower passing audits: `q9_schur_criterion/p10_star_review` checked the star signs, factorials, factorization, diagonal minor, and every cohomology number; `q9_schur_criterion/p10_gcw_review` checked all three complete GCW source/review pairs and the final intersection. The present reviewer separately read the complete source and all directly used accepted source/review pairs and checked the entire argument.

No exterior matrix, rank trial, determinant evaluation, or earlier certificate replay was performed. The only computation was scalar binomial arithmetic. No source, accepted aggregate, or commit was changed. The Markdown style skill is applied.

All six direct source/review pairs were read in full and their hashes verified:

| Accepted source | Source SHA-256 | Complete review SHA-256 |
| --- | --- | --- |
| [Strong-odd symplectic Schur](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur.md), [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur-independent-review.md) | `0ab8f9d036e145a560d6daaf408a2ab3c9ade005a072712e5408c135ff780e13` | `aaa30c186ffe43f790db9d85f7839b75c86c5647022d524c30485e3322967bcf` |
| [Primary Lefschetz compression](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-primary-lefschetz-compression.md), [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-primary-lefschetz-compression-independent-review.md) | `1484a12ca882ca94726cdd6e67c02af8b0bbca5733dc92603a32c7fd47bdd2cf` | `2ec241ae583d39466725b2de4bbed56bd5d227624c040234814430756b644808` |
| [Odd symplectic seed](odd-symplectic-seed-schur.md), [review](odd-symplectic-seed-review.md) | `b1be3a6cd78a469707ebdca472e7cece4b37b600cf96b78753fd5bd380b1213c` | `ec5f7fd0cc57ffb1d61340fc5368cd29267ff710a6c86fdf68e7bc24fefcf7c0` |
| [Quintic inheritance and dimension twenty-five](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md), [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25-fresh-review.md) | `cb046634bcffec9632f2c784f90f41d6ed3b6dffdf61febfe2e49b5df3bddeb3` | `57a3088463706aece78556bcb6f8649045aaf34b110ded784874b40618f376c8` |
| [Septic second boundary](septic-second-boundary-concentration.md), [review](septic-second-boundary-review.md) | `e9e3a2cef37942e71ac8c3cf16ef387e6d5334749b2c7c86938d1251564b4026` | `7a451d491d450e913c0f292a4e1ce1f896a6005e58a296078d3dd7c1f2a343f8` |
| [Nonic first boundary](q9-first-boundary.md), [review](q9-first-boundary-review.md) | `bbb2abf18562d78c6b2fd96fc28c35a7dadaa50dcd56cff9e058634e4d017052` | `d877c2ea815adf128a5901a4e943448dac128af2bd91f7bf9b68138797358cd4` |

For the power-question scope, the complete [four-form-power source](fourform-power-uniform-progress.md), SHA-256 `f131adf27d2111f8201da85fc923a6b801060d7271bf05a57ab08deda3b2fb94`, and its [whole review](fourform-power-uniform-review.md), SHA-256 `e328ae83513bb8cdf58085beb9a45f1c576e5c4dd061c1adb5f7e703fceef7a8`, were also read. Their earlier computational results are accepted context; no positive power certificate is a premise of the present obstruction.

## Exact cycle and boundary

Here $q=2a+1$, $a=2,3,4$, and $N=2a+21=q+20$. The old symplectic space has half-dimension $10+a$. Hard Lefschetz gives precisely the isomorphism

$$
L^a:E^{10}\longrightarrow E^{10+2a},
$$

so $F_P(v)=T(Pv)$ is well-defined in degree ten for every $v\in E^9$. Multiplication by $P$ again has degree $11+2a$, perfectly dual to $E^9$.

With $z$ written on the left, direct exterior multiplication gives

$$
C(u+zv)=Pu+z(L^au-Pv).
$$

The negative sign comes from moving the odd $P$ past $z$. The cycle equations are exactly $u=F_P(v)$ and $K_P(v)=0$. Projection to $v$ is therefore an isomorphism of the full degree-ten cycle space with $\ker K_P$; its inverse is the explicitly defined lift $v\mapsto F_P(v)+zv$.

The entire incoming degree is $10-q=9-2a$. Its old and $z$-components are $\xi\in E^{9-2a}$ and $\eta\in E^{8-2a}$, and

$$
C(\xi+z\eta)=P\xi+z(L^a\xi-P\eta).
$$

As $\xi,\eta$ vary independently, the projected image is exactly

$$
J_P=L^aE^{9-2a}+PE^{8-2a}.
$$

The minus sign does not change this sum of subspaces. Moreover,

$$
F_P(L^a\xi-P\eta)=T(L^aP\xi)=P\xi,
$$

because $P^2=0$ and $P\xi$ has degree ten. This verifies the unique cycle lift of each projected boundary and proves both $J_P\subseteq\ker K_P$ and the equality between $\dim J_P$ and the actual incoming rank. It requires no injection of the incoming map and no assumed dimension for its image. In particular the source has not replaced the boundary space by the line $\mathbf CP$ except in the specific residual nonic quotient where that line is appropriate.

Consequently the canonical quotient is exactly

$$
H_C^{10}\simeq\ker K_P/J_P.
$$

This is a literal cohomology calculation at $p>q$, independently of the earlier boundary-free Schur theorems.

## Pairing and Schur sign

Since $F_P(v)$ has even degree ten,

$$
\int_W F_P(v)L^aF_P(w)
=\int_W F_P(v)Pw
=\int_W P F_P(v)w.
$$

Exchanging the two degree-ten factors gives positive sign, so $S_P$ is symmetric. The perfect pairing of $E^{11+2a}$ with $E^9$ identifies its radical with $\ker K_P$. As $J_P$ lies in that radical, the induced pairing on $E^9/J_P$ exists and has radical $\ker K_P/J_P$. This proves every identification in source equation (6), including the quotient form rather than merely a numerical corank subtraction.

For the middle form $\int_V Cxy$, the old-old term is $\int_WL^auu'$. Each old-$z$ cross term is $-\int_WuPv'$, with the matching transposed sign, and the $z$-$z$ block vanishes. The inverse old block sends that cross term to $-F_P(v')$. Its quadratic Schur product is therefore $S_P$, and the actual Schur complement is $-S_P$. The sign in the source is correct; it does not affect the radical.

## Cohomology of the quotient and primitive layer

The ideal $(L^a)$ is preserved by multiplication by $P$, so $R_a=\Lambda W/(L^a)$ has the stated odd differential. Its degree-$9+q$ part is zero because the Lefschetz isomorphism exhausts $E^{10+2a}$. Thus every element of $R_a^9$ is a cycle, while its incoming image is that of $P:R_a^{8-2a}\to R_a^9$. Taking this actual image gives

$$
H_P^9(R_a)
=\frac{E^9}{L^aE^{9-2a}+PE^{8-2a}},
$$

with neither incoming term omitted. The operator $K_P$ is exactly the lift through $L^a$, followed by a second multiplication by the same $P$. Its induced symmetric pairing is therefore a constrained quadratic transgression on this cohomology, not a freely chosen symmetric map.

Degree nine lies below the symplectic middle in every row. In its Lefschetz decomposition, the ideal $L^aE^{9-2a}$ comprises exactly the summands with power $L^j$, $j\ge a$. Hence

$$
R_a^9\simeq\bigoplus_{j=0}^{a-1}L^j\mathcal P_L^{9-2j}.
$$

This gives primitive orders $(9,7)$, $(9,7,5)$, and $(9,7,5,3)$. The remaining incoming domains are respectively $R_2^4,R_3^2,R_4^0$, as stated. In particular the last image is exactly the span of $[P]$, of dimension one or zero according as that class is nonzero or zero. It cannot be discarded. The ambient symplectic dimensions and these incoming maps differ across rows, so no inter-row isomorphism or rank transfer follows from the table.

The coefficient degree $q=2a+1$ is also below the old middle. Its full primitive decomposition is exactly $P=\sum_{h=0}^aL^{a-h}\rho_{2h+1}$. No higher-order primitive coefficient is missing.

## Exact shear

Replacing $P$ by $P+L^a\ell$ adds only elements of $L^aE^{9-2a}$ to $PE^{8-2a}$, and the reverse replacement gives equality of the two $J$ spaces. The inverse Lefschetz map gives

$$
F_{P+L^a\ell}(v)=F_P(v)+\ell v.
$$

The difference between the two $K$ operators is

$$
P\ell v+L^a\ell F_P(v)+L^a\ell^2v
=P\ell v+\ell Pv=0.
$$

Here $\ell^2=0$, the even $L^a$ commutes with $\ell$, and both $P$ and $\ell$ are odd. Thus $K$, $J$, and the quotient pairing are unchanged, not merely isomorphic in rank. The linear primitive term is precisely the coefficient change induced by the shear of the extra generator. The effective coefficient freedom is consequently in primitive orders $3,5,\ldots,q$.

## Top-primitive obstruction after boundaries

If $\rho_q=0$, every term of $C$ has a common $L$ factor, yielding the displayed $C=L\kappa_{q-2}$. Its $zL^{a-1}$ component makes $\kappa_{q-2}$ nonzero. Its odd degree gives $\kappa_{q-2}^2=0$, so all its products into degree ten are cycles.

The general product-space bound is valid. Fix a nonzero degree-$d$ coefficient on $I$. Use columns indexed by $(10-d)$-subsets $J$ of the complement and rows $I\cup J$. Another selected column $J'$ could contribute only if $J'\subseteq I\cup J$ and $J'\cap I=\varnothing$, hence $J'\subseteq J$. Equal cardinalities force $J'=J$. The resulting minor has nonzero diagonal, up to exterior signs, and proves dimension at least $\binom{N-d}{10-d}$.

For $d=q-2$, the complementary dimension is always $22$. Subtracting the dimension of the entire incoming domain is a valid upper bound on boundaries. At $q=5$, the nonzero incoming vector $C\in\Lambda^5V$ is killed by multiplication by $C$, giving the additional subtraction by one from that upper bound. Exact scalar arithmetic gives:

| $(q,N)$ | Cycle lower bound | Incoming upper bound | Cohomology lower bound |
| --- | ---: | ---: | ---: |
| $(5,25)$ | $\binom{22}{7}=170544$ | $\binom{25}{5}-1=53129$ | $117415$ |
| $(7,27)$ | $\binom{22}{5}=26334$ | $\binom{27}{3}=2925$ | $23409$ |
| $(9,29)$ | $\binom{22}{3}=1540$ | $29$ | $1511$ |

Since all three final bounds are positive, a nonzero top primitive coefficient is necessary for exactness at degree ten in the fixed slice. The proof does not need the incoming upper bounds to be attained, does not assert that the bounds are sharp, and does not assert sufficiency of the primitive condition. Factoring a proposed degree-raising construction by another symplectic element retains the offending odd factor and therefore does not remove the cohomological obstruction.

## Covariant power specialization

For $\Theta=\omega^2+z\tau_3$, the even summands commute and $(z\tau_3)^2=0$, so

$$
\Theta^5=\omega^{10}+5z\omega^8\tau_3.
$$

Put $m=10+a$ and $\tau_3=\rho_3+\omega\ell$. The reviewed symplectic-star identity applies individually to these Lefschetz strings and gives

$$
\mathcal F(\omega^{10})=\frac{10!}{a!}\omega^a,
\qquad
\mathcal F(\omega^8\rho_3)=-\frac{8!}{(a-1)!}\omega^{a-1}\rho_3,
\qquad
\mathcal F(\omega^9\ell)=\frac{9!}{a!}\omega^a\ell.
$$

All powers lie within their primitive strings and every factorial argument is nonnegative for $a=2,3,4$. These identities do not require the earlier $p<q$ parameter restriction.

With the reviewed orientation and symplectic identification, the dual of the horizontal term is $z\mathcal F(\omega^{10})$, whereas the old odd dual component of the vertical term has a minus sign. Hence

$$
\widetilde C
=z\mathcal F(\omega^{10})-5\mathcal F(\omega^8\tau_3)
=\omega^{a-1}\left(
\frac{10!}{a!}z\omega
+\frac{5\cdot8!}{(a-1)!}\rho_3
-\frac{5\cdot9!}{a!}\omega\ell
\right).
$$

This verifies the signs, factor $5$, factorial constants, and common power in source equation (17). The cubic factor is nonzero because of its nonzero $z\omega$ component. Its square vanishes, and the same degree-ten product-space argument with $d=3$ gives cycle bounds $\binom{22}{7}=170544$, $\binom{24}{7}=346104$, and $\binom{26}{7}=657800$. Subtracting the same full incoming upper bounds gives respectively

$$
117415,\qquad343179,\qquad657771.
$$

These are lower bounds on actual cohomology after boundaries, not merely on the radical of the full middle pairing. They obstruct the stated symplectic-horizontal power slice only. The reviewed unrestricted four-form-power question was posed for $p<q$; no full-rank conclusion from that range is imported here, and no unrestricted power family is ruled out.

## Accepted generic premise and conditional strong implication

The complete accepted sources and reviews give the following full-space nonempty GCW opens:

| Pair | Accepted support containment | Relevant accepted construction |
| --- | --- | --- |
| $(5,25)$ | $[10,15]$ | The quadratic port gives a dimension-24 witness; an unused coordinate gives dimension 25, followed by full-space semicontinuity. |
| $(7,27)$ | $[10,17]$ | The reviewed second-boundary cone gives a dimension-26 witness; an unused coordinate gives dimension 27, followed by full-space semicontinuity. |
| $(9,29)$ | $[10,19]$ | The reviewed first-boundary cone gives a dimension-28 witness; an unused coordinate gives dimension 29, followed by full-space semicontinuity. |

These are support containments, not claims that both endpoints are generically nonzero. Their accepted computational and earlier theorem premises are imported through the complete reviews. No new replay or assertion about a prescribed sparse witness is needed.

An actual $P$ making the quotient pairing nondegenerate would give $H_C^{10}=0$. In the full affine coefficient space $\Lambda^qV$,

$$
h_C^{10}=\binom N{10}-r_{10-q}(C)-r_{10}(C).
$$

The rank sum is lower semicontinuous and at most $\binom N{10}$ because consecutive differentials compose to zero. Its attaining that value is therefore open, and the hypothetical endpoint witness makes this open nonempty. This argument remains valid when the dimension of $J_P$ varies; it does not require a determinant of fixed size on a global quotient bundle.

Intersect this nonempty open with the independently established GCW open in the same full irreducible coefficient space. On their intersection degree ten vanishes, and exterior duality removes degree $N-10=q+10$. The remaining support is exactly bounded by $[11,q+9]$, namely $[11,14]$, $[11,16]$, and $[11,18]$ in the three rows. The reasoning does not assume that the symplectic slice itself meets the accepted GCW open, nor that the original endpoint witness satisfies every other vanishing.

## Acceptance scope

The earlier Schur sources establish the Gram mechanism in their boundary-free ranges; the primary compression already demonstrates the need for actual boundary quotients. The submitted source correctly adds the degree-ten quotient and its consequences without claiming those earlier mechanisms as new. The full incoming space, including the nonic class $[P]$, is retained throughout.

All new identities, inequalities, constants, and conditional implications pass at the frozen source hash. Degree ten is the permitted lower endpoint of the closed GCW interval $[10,q+10]$ in every row. Positive special-family cohomology there therefore does not refute GCW or RC. Nondegeneracy of the quotient transgression remains unproved; no new strong witness, transfer between the three interaction orders, unrestricted power obstruction, or universal RC conclusion follows.
