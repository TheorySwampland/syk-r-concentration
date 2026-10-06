# G2 secondary-bound review

Date: 2026-10-06. Reviewer: Lacia, `/root/upstream_map/uniform_eight_fresh_review`. Verdict: **PASS for the complete final source, without further correction.**

Reviewed source: `msg/two-variable-g2-secondary-bound.md`, relative to the research unit. Its verified SHA-256 is `3311869a6474463e1f3e91ef2984576009f9848d0b5e543b8dfac34beb605663`. The complete review uses this final source, whose $v=3$ pair sums are $(2,1,0)$; the superseded initial hash is not the bound source.

## Independence and method

This reviewer did not discover, derive, draft, or supply preliminary checks for the source. The author and the named contributor are not counted as fresh reviewers. The complete source was read, including its physical coefficient calculation, determinant-fiber argument, projective semicontinuity, imported definitions, and final scope. The present reviewer independently derived the primitive and secondary formulas and checked the symbolic equations by hand.

The existing uninvolved child `string_edge_audit` separately checked the Fano calculation, derivative quotient, secondary conditions, actual determinant fibers, and open-stratum argument at the final hash. It returned PASS with no residual issue; the present reviewer independently checked each of those arguments as part of the whole-source audit.

No numerical rank trial, sampled matrix test, differential-matrix construction, coefficient search, certificate replay, source edit, aggregate edit, or commit was made. Only this review is written.

## Old block and exact coefficient space

The archived complete independent G2 review has precisely the seven signed coefficients in source equation (1). Its accepted seven-dimensional statements give $H_\varphi^3$ and $H_\varphi^4$ of dimension $27$, zero cohomology elsewhere, the perfect exterior pairing between those two groups, and the isomorphism $\varphi:\Lambda^2V\to\Lambda^5V$. These are the only imported G2 conclusions needed here. The doubled determinant, Casimir spectrum, and later action certificates are not proof premises.

Tensoring with the free spectator gives the displayed support $[3,5]$ in dimension eight. It fits the weighted setup with $q=3,r=1,s=8,\ell=3$ and Frobenius top degree $8=2\ell+q-1$. Thus the allowed spaces are exactly $P=\Lambda^2V\oplus zV$ and $Q=V\oplus\mathbb Cz$.

Every old quadratic sends a bottom class into the zero old group $H_\varphi^5$. The $zV$ part evaluates into $zH_\varphi^4$. On the rank-seven vector-evaluation locus this gives $P_a=\Lambda^2V$ and $\rho=7$. The odd evaluation has independent old and spectator components $Va\oplus\mathbb Cza$, so its rank is $8$ and $Q_a=0$. Every member of $P_a$ kills every bottom class in cohomology, making the first relative-product summand zero; $Q_a=0$ makes the second zero. Hence $u=27,\rho=7,\epsilon=8,\mathcal C_a=0$ on this open, as asserted.

## Physical secondary and derivative quotient

For old quadratic $B,C$, the products $Ba,Ca$ are old degree-five forms, and the accepted degree-two-to-five isomorphism supplies unique primitives. The actual secondary is $[Bc-Cb]$. Its outgoing product with $\varphi$ is zero because $B,C$ are even and commute. The incoming degree-four image is exactly $\varphi V$; it is not omitted. Since the secondary has no spectator factor, quotienting by the full odd action is the same as quotienting its old component by $Va$.

For $B=\iota_v\varphi$, contraction of $\varphi a=0$ gives $\varphi\iota_va=Ba$. Contracting $\varphi c=Ca$ then gives

$$
(\iota_v\varphi)c-C\iota_va
=\varphi\iota_vc+(\iota_vC)a.
$$

The first term is an actual incoming boundary and the second an allowed vector action. Thus derivative legs disappear only after the stated quotient, and the projected alternating operation descends in each argument to $\Lambda^2V/J$.

The operation also depends only on the bottom class. Replacing a representative by $a+\lambda\varphi$ replaces its primitives by $b+\lambda B,c+\lambda C$, and the new terms cancel as $BC-CB=0$. A fixed linear representative section therefore makes the secondary linear and regular in the class parameter, with no hidden representative dependence in the later family argument.

## Fano grading and the explicit class

Under binary labels, every signed line in $\varphi$ has grade zero. The sum of all seven nonzero grades is zero, so a degree-six basis monomial missing label $i$ has nonzero grade $i$. Consequently every form $a_S$ in equation (7) is a cycle. The grade-zero degree-three space has seven line monomials and the single incoming line $\mathbb C\varphi$, giving a six-dimensional cohomology component.

If all Fano line sums of $S$ equal $c$, the total line sum is $3\sum_iS_i=7c$, while the sum over the three lines through $v$ is $2S_v+\sum_iS_i=3c$. Hence $S_v=c/3$ for every $v$. This proves both surjectivity onto the six-dimensional component and the precise constant-vector kernel.

For $S=(1,1,0,1,0,0,0)$, the seven signed-line weights are exactly $(2,2,1,2,1,1,0)$. They are nonconstant, so the class is nonzero. The degree-four monomials in $e_va_S$ come from the four lines not containing $v$; they are distinct. In its grade, the only possible boundary is the line generated by $e_v\varphi$. The four corresponding weights are not all equal for any $v$, so every $[e_va_S]$ is nonzero. Their grades are distinct, proving actual vector-evaluation rank seven without a matrix rank test.

All those vector actions have nonzero grade. Grade-zero projection therefore kills $Va$. Likewise the incoming degree-four boundaries have nonzero grade. The grade-zero degree-four target is thus a literal six-dimensional kernel, paired perfectly with grade-zero degree-three cohomology. The restriction of the exterior pairing is perfect because degree-seven volume has grade zero and distinct grades cannot pair into it.

## Seven matching components and the primitive formula

For fixed nonzero $v$, the other six labels partition into three disjoint pairs with binary sum $v$. Signed pair monomials may be chosen so that the three incident Fano terms are $e_v(\Omega_1+\Omega_2+\Omega_3)$. Each of the other four Fano lines meets every pair once, so wedging it with any $\Omega_i$ gives zero. This verifies the actual grade-$v$ calculation, including the absence of omitted terms.

The derivative direction is $\Omega_1+\Omega_2+\Omega_3$, and the coefficient-sum-zero plane complements it over $\mathbb C$. The seven grades therefore give the asserted direct decomposition $\Lambda^2V=J\oplus\bigoplus_vW_v$, with dimensions $7+7\cdot2=21$.

The signed bivectors have even degree and commute. Comparing the coefficient of $e_v\Omega_i\Omega_j$ gives exactly

$$
d_i+d_j=b_ix_j+b_jx_i.
$$

The unique solution is obtained by adding the two equations involving $i$ and subtracting the third, then dividing by two. For the fixed basis $B=\Omega_1-\Omega_2$, $C=\Omega_2-\Omega_3$, direct substitution yields

$$
Bc-Cb=\frac32\bigl((x_1-x_2)\Omega_1\Omega_2
+(x_3-x_1)\Omega_1\Omega_3
+(x_2-x_3)\Omega_2\Omega_3\bigr).
$$

This confirms the coefficient and all relative signs in equation (12). The three coefficients sum to zero, also directly checking closure. Alternation on the two-dimensional $W_v$ gives the determinant multiplier for an arbitrary pair in that component.

The inverse preserves the Fano grading, so primary arguments of different grades yield secondary grade equal to their nonzero sum and contribute nothing to the grade-zero projection. Derivative arguments have already been removed by the incoming and odd-action quotient. Thus equation (13) is the complete necessary grade-zero condition for the actual full primary pair; it is not an assumption of independently variable secondary entries.

## Five independent conditions

Only the complementary incident Fano line can pair nontrivially with each term $\Omega_i\Omega_j$ of the secondary. The top exterior orientation contributes a common nonzero sign for the fixed grade. The resulting scalar is therefore, up to $\pm3/2$, the determinant in equation (14). Adding $S_v$ or $T_v$ to all entries of the corresponding row changes no determinant.

Every row of the final pair-sum table checks directly. In particular, for $v=3$ the pairs $(12,47,56)$ have sums $(2,1,0)$, consistently with the third equation of (15). The $v=7$ row is constant and contributes no equation.

The first two equations give

$$
T_5=T_2+T_3-T_4,
\qquad T_6=T_1+T_3-T_4.
$$

The fourth is then redundant. The third yields $T_7=T_1+T_2+T_3-2T_4$. The fifth reduces to $T_2=T_4$, and the sixth to $T_1=T_4$. Conversely the resulting two-parameter solution satisfies every equation. Thus its space is exactly $\operatorname{span}\{\mathbf1,S\}$.

After the constant-vector kernel is removed, the common annihilator in grade-zero bottom cohomology has dimension one. Perfect pairing with the six-dimensional grade-zero target makes the span of the actual seven secondary values have dimension five. This establishes equation (17) symbolically and with the actual physical coefficients.

## Determinant fiber and open stratum

Each map $W_v\times W_v\to\mathbb C$ is the ordinary determinant of two coordinate columns. Every fiber has dimension three: a nonzero level is an invertible determinant level, and the zero level is the rank-at-most-one hypersurface. The product map from the $28$-dimensional pair space onto $\mathbb C^7$ is surjective and has every fiber of dimension $21$.

The linear map $D$ sending the seven determinant coordinates to their secondary values has kernel dimension two. The inverse image of that kernel consequently has dimension $21+2=23$. This follows from actual fiber dimensions over the entire kernel, including the zero determinant coordinates; no generic-independence substitution is made. Restoring the seven derivative coordinates in each argument adds fourteen free dimensions. Therefore every secondary-solvable pair lies in a set of dimension $37$ inside $P_a^2$ of dimension $42$, proving $\eta(a)\ge5$. Other grade equations can only shrink the solvability locus; equality is not asserted.

On the nonempty rank-seven open in $\mathbb P(U)$, the primary kernel is the fixed old quadratic space and the odd-action image is a rank-eight algebraic subbundle. The secondary is regular in class coordinates and homogeneous quadratic in the pair variables. Globally its zero condition has the standard tautological-line twist, or equivalently is regular on each projective class chart; rescaling the class changes neither its zero locus nor the odd-action subspace.

Projectivizing the pair cone therefore gives a closed family inside the product with the fixed projective pair space. Its projection to the class open is proper, so fiber dimension is upper semicontinuous. Each affine cone contains $P_a\times\{0\}$, hence is nontrivial and has dimension one more than its projectivization. The bound $\dim Y_a\le37$ consequently persists on a nonempty Zariski-open class set. This proves the claimed open persistence rather than inferring it from a nonproper affine projection.

On that open,

$$
2\rho+\epsilon+\eta+\dim\mathcal C_a
\ge14+8+5+0=27=u.
$$

Constructibility of fiber dimension permits refinement by $\eta$. A dense locally closed piece has dimension $26$, strictly below $2\rho+\epsilon+\eta$. This is exactly the reviewed sufficient incidence inequality on that dense piece. It supplies no bound for the complementary class strata.

## Complete dependency and scope

The complete mixed-incidence source and its complete review were read and their hashes checked. The complete weighted criterion and its review were read in the earlier review chain; their unchanged hashes and present application were checked. The complete G2 independent review, Casimir source, and induced-action source were read. Only the explicit seven-variable form, cohomology, duality, and quadratic isomorphism from the independent review enter the proof. No doubled determinant, representation spectrum, or correction certificate was imported or replayed.

| Source or review, relative to the research unit | SHA-256 |
| --- | --- |
| `msg/two-variable-mixed-incidence.md` | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` |
| `msg/two-variable-mixed-incidence-review.md` | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` |
| `msg/two-variable-auxiliary-induction-criterion.md` | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| `msg/even-auxiliary-induction-review.md` | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |
| `input/upstream/work/g2-double-independent-review.md` | `8bd61e961181463f956c1c5c51a5660fbb45eb86a630a4e070ca38bcf373a163` |
| `input/upstream/work/g2-double-casimir-proof.md` | `2758f803f2b1671fe8bc18f969da98d49d951a3f7df66675bef2616337c62ded` |
| `input/upstream/work/g2-double-actions.md` | `b85d4e73bf3f31be8bbbe975ed2b9b1d4bcf48fa3fb93cef25ebed38316c35ec` |

The actual fixed spectator coefficient $E=z$ already injects the entire bottom into $zU$. The source expressly acknowledges that this example proves no new extension. Its new conclusion is the genuine lower bound on the constrained secondary solvability codimension, and the consequent repair of the previously insufficient dense-stratum test. It does not settle the complementary strata, a general old-block inequality, a new concentration parameter, or universal RC.

The complete final source passes without further correction, with the independent component check agreeing with the whole-source audit.
