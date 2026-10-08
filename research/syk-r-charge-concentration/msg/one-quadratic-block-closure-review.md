# One-quadratic block closure review

Date: 2026-10-06. Reviewer: Lacia, /root/upstream_map/uniform_eight_fresh_review. Verdict: **PASS for the complete frozen source, without correction**, bound to SHA-256 94dd658abacb344757b5e60fed7117e0562cfb506b1c6fb3f8220c94c38c54ec.

The finite block condition is an exact support criterion under the stated strong full-depth seed premise. Separate witnesses for the required block opens may be combined by irreducibility. Both constructions make the first two block conditions nonempty in their stated ranges. The common-line and common-factor arguments have the claimed restricted-family scope and retain incoming boundaries correctly.

At $s=2q$, the bounded factored tuple fails the longest block, while still witnessing nonemptiness of the length-two open. This is consistent with the source's separate-open argument and supplies no higher-block existence claim.

## Source binding and independence

The [entire reviewed source](one-quadratic-block-closure.md) was first read after its explicit freeze. All directly named proof and review dependencies were read in full, and their hashes match:

| Source or complete review | SHA-256 |
| --- | --- |
| [Block closure source](one-quadratic-block-closure.md) | 94dd658abacb344757b5e60fed7117e0562cfb506b1c6fb3f8220c94c38c54ec |
| [Uniform model reduction](odd-q-quadratic-model-reduction.md) | 28eb6b1a38edaa731a6d394b750092c52808e871c9893530442a2eb29a1852ef |
| [Complete model review](odd-q-quadratic-model-reduction-review.md) | 52778100885d8d80b34d4eb13d9c086377908e3d1355f190b2e57be1a6a7f7c0 |
| [One-operator foundation](nonic-seed-bridge.md) | fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81 |
| [Complete foundation review](nonic-seed-bridge-review.md) | 077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800 |
| [Generic injection source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md) | 69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079 |
| [Complete injection review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-compressed-independent-review.md) | 1910472578f594369c81da1a3ac3a58092cbe663acc215e50058ceee8b00a58b |

The foundation pair had been fully read during an earlier assignment; its unchanged hashes were rechecked here. The accepted model's depth foundation and complete review had likewise been fully read previously. The fixed baseline's model, closed-window convention, and duality were previously read at SHA-256 774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365. Transitive accepted premises are imported through their complete reviews. No later septic product-rank certificate or concentration assembly is needed by the new proof.

This reviewer did not derive, draft, or supply preliminary checks for the source. The newly assigned child /root/upstream_map/uniform_eight_fresh_review/bounded_block_check separately audited the bounded lower-degree construction and its $s=2q$ limitation, returning PASS. The present reviewer independently checked that argument and every other source claim.

Verification was analytic, with file-hash checks. No rank search, numerical computation, certificate replay, source edit, immutable-input edit, aggregate edit, or commit was performed. Only this new review was written, using the Markdown style skill.

## Exact finite block condition

The accepted uniform reduction applies to an actual strong full-depth pair at $q=2h+3$. It supplies equality of ambient cohomology supports with the two shifts of the smaller actual exterior complex, not merely an inclusion. Its positive paired-string multiplicities are essential and are proved in the bound source by the alternating-binomial recurrence. Thus every possible string type really occurs.

The smaller coefficient is

$$
C'=\sum_{k=0}^{h}\omega^k\eta_{q-2k}
$$

on dimension $2h+s$. The accepted reduction requires its support to lie in

$$
[\ell,u]
=\left[\left\lceil\frac{s}{2}\right\rceil-1,\,
q-2+\left\lfloor\frac{s}{2}\right\rfloor\right].
$$

Ordinary symplectic decomposition on the $2h$-space contains every length $1\le r\le h+1$ with positive primitive multiplicity. Its start is $j=h-r+1$. On such a string, multiplication by $C'$ is, up to the constant nonzero parity sign $(-1)^j$, the differential

$$
\delta_r=\sum_{0\le k<r}t^k\eta_{q-2k}
$$

on $\mathbb C[t]/(t^r)\otimes\Lambda X$, shifted by $j$. The degree-two variable is even, and every coefficient degree $q-2k$ is odd; hence the differential has degree $q$ and square zero. The pure auxiliary coefficient preserves the decomposition as well.

With $e=\lceil s/2\rceil-h-1$, subtracting the string start from the required lower endpoint gives

$$
\ell-j=\left\lceil\frac{s}{2}\right\rceil-1-(h-r+1)
=e+r-1.
$$

All primitive multiplicities are positive and the complexes form a direct sum, so absence of smaller cohomology below $\ell$ is equivalent to the full list of block vanishings in condition (1). Incoming differentials in each block are retained in those cohomology groups; the criterion is not a zero-kernel test in general.

Actual exterior duality on the smaller dimension supplies the upper endpoint, since

$$
(2h+s)-\ell=2h+1+\left\lfloor\frac{s}{2}\right\rfloor
=q-2+\left\lfloor\frac{s}{2}\right\rfloor=u.
$$

Consequently the lower block list is necessary and sufficient for the entire required support interval. For odd $s$ this is the stronger smaller-model strong window, as the source states. Ordinary GCW at that smaller odd dimension would not suffice. The case $h=0$ has only the scalar length-one block and is included without a symplectic factor.

For fixed $r$, these are finitely many cohomology vanishings in a fixed finite graded complex. Its matrices depend polynomially on the common affine coefficient space

$$
\mathcal P=\bigoplus_{k=0}^{h}\Lambda^{q-2k}X.
$$

Vanishing is open because cohomology dimension is chain-space dimension minus the sum of adjacent ranks. Each block open is a condition on this same irreducible space; coefficients unused by the block remain free. If every required block open has a witness, their finite intersection is nonempty. The final tuple need not preserve any of the special coefficient factorizations used to produce those witnesses. No nonemptiness of an unsupplied block is inferred.

## Strong-seed construction and the incoming boundary

Suppose $\sigma$ is strong on $U$ with bottom $d$ and $E$ is an actual even $(q-3)$-form inducing the stated injection on $H_\sigma^d$. For $X=U\oplus\mathbb Cy$,

$$
s=2d+q-1,\qquad e=d.
$$

The length-one complex has differential $\sigma$ and its cohomology is $H_\sigma\otimes\Lambda(y)$. It begins at $d$, exactly as required.

For length two, let $A=\Lambda U\otimes R_2$ with differential $\sigma$. Its cohomology is $H_\sigma\otimes R_2$. The added operator $tE$ has even degree $q-1$, and the full differential is the literal cone $\sigma+ytE$. With $y$ written on the left,

$$
(\sigma+ytE)(a+yb)=\sigma a+y(tEa-\sigma b).
$$

Equivalently, transfer from $\sigma$ is exact at first order because two perturbing insertions contain $y^2$. The induced action is the actual cohomological action of $E$, with the usual old-parity sign. No old contraction is required to commute with $E$.

The model begins at $d$. Its degree-$d$ part is only $H_\sigma^d$, and its image is $yt\,E(H_\sigma^d)$. The factor $yt$ is nonzero in $R_2\otimes\Lambda(y)$, so the assumed injection makes this map injective. Lower groups are absent, and the potential incoming model degree $d-q$ lies below the bottom. Thus all cohomology through degree $d$ vanishes, precisely the length-two requirement $a<d+1$.

The proof remains valid for $d\ge q$. In that range the original exterior chain complex can have incoming chains and nonzero boundary images in the tested degrees. Passing first to $H_\sigma$ or using the exact cone sequence retains them; no chain-level zero-kernel claim replaces the given cohomological injection.

For $E=u^h$, its degree is $2h=q-3$, and full depth supplies exactly the required bottom action. Realizing $t$ as the product of two new physical variables gives $\sigma+abyE$ of degree $q$. This is a same-interaction-order seed construction, with its strongness and action premises intact.

## Bounded construction from degree $q-2$

Let $q=2h+3\ge7$ and $s=2k$ satisfy $q+1\le s\le2q$. Then

$$
a=k-h-1,\qquad 1\le a\le h+2<q-2.
$$

Here $e=a$, so the length-two condition asks for vanishing in every total degree at most $a$. For $\eta_q=\lambda B$ and $\eta_{q-2}=B$, its differential is multiplication by $(\lambda+t)B$. At degree $a$, the entire source is $\Lambda^aX\oplus t\Lambda^{a-2}X$, and the two outputs are exactly

$$
(\alpha,\beta)\longmapsto
(\lambda B\alpha,\;B\alpha+\lambda B\beta).
$$

All displayed signs agree because $\lambda$ and $t$ have even degree.

The accepted injection theorem applies to the $(q-2)$-form $B$ in degree $a$ at the exact cutoff

$$
s=(q-2)+2a+1,\qquad a<q-2.
$$

It gives a nonempty open of actual $B$ with the required injection. For $a\ge2$, the second use of that theorem also meets its exact cutoff:

$$
s=(q+2)+2(a-2)+1,\qquad 0\le a-2<q+2.
$$

This gives a nonempty open of $(q+2)$-forms injecting on $\Lambda^{a-2}X$, including the direct scalar-source case $a=2$.

Symplectic Lefschetz gives surjectivity of

$$
\lambda^2:\Lambda^{q-2}X\longrightarrow\Lambda^{q+2}X
$$

precisely in the range used here: the source degree satisfies $q-2\ge k-2$, equivalently $k\le q$. Therefore the preimage of that second injection open is nonempty in the same $B$-space. It intersects the first injection open by irreducibility. No independent choice of the two induced coefficients is made.

If the displayed two-row map kills $(\alpha,\beta)$, its second row and injectivity by $B$ give $\alpha=-\lambda\beta$. Substitution into the first yields $B\lambda^2\beta=0$, so the second injection gives $\beta=0$ and then $\alpha=0$. For $a=1$, the $\beta$ source is absent and the second row $B\alpha$ already proves injection.

This controls every smaller required degree as well. If a nonzero homogeneous kernel vector $\alpha+t\beta$ existed in degree $b<a$, choose an auxiliary monomial of degree $a-b$ preserving a nonzero coefficient of $\alpha$, or of $\beta$ if $\alpha=0$. Such a choice exists because the resulting auxiliary degree is at most $a\le s$, or $a-2\le s$ respectively. Right multiplication commutes with taking the left-multiplication differential, so it would produce a nonzero degree-$a$ kernel vector. This contradicts the preceding calculation.

All these tested degrees are below $q$, and the block has no negative degrees. Their incoming differential sources are absent. Thus injection proves the complete length-two cohomology condition.

The length-one open is separately nonempty by generic $q$-form injection at degree $a-1$, again with

$$
s=q+2(a-1)+1,\qquad a-1<q.
$$

Lower injections follow as above. Each constructed witness supplies a nonempty block open in full $\mathcal P$, so the first two opens may be intersected. This does not assert simultaneous success of the particular factored tuple in every block, nor surjectivity of $\lambda^2$ past $s=2q$.

## Endpoint distinction at $s=2q$

At $s=2q$, put all higher coefficients of the bounded witness equal to zero. The entire smaller actual form is then

$$
C'=(\omega+\lambda)B
$$

on dimension $2h+2q=3q-3$. Since $B$ has odd degree $q-2$, $B^2=0$, and $B$ is a nonzero cycle in degree $q-2$. Its possible incoming degree is $-2$, so it is a nonzero cohomology class. The required smaller lower endpoint is $q-1$. Thus this full factored tuple fails the complete support condition.

The class lies in the symplectic string generated by $1$, which has length $h+1\ge3$. There is no contradiction with the length-two proof: at this endpoint its required lower bound is

$$
a+1=h+3\le2h+1=q-2.
$$

Therefore degree $q-2$ is not forbidden in the length-two block. The tuple genuinely proves that the length-two open is nonempty, while its longest block fails. Irreducibility allows intersection of separately witnessed block opens only after those other opens are independently proved nonempty. The source does not make that missing inference.

## Common-line obstruction

Let $A=\Lambda U\otimes R_r$ with differential $\sigma$, and take any homogeneous even multiplication operator $P$ of total degree $q-1$. It commutes with $\sigma$, so $\sigma+yP$ is the ordinary one-variable cone even if the old coefficients of $P$ are independent and its constant term in $t$ is nonzero.

The cone sequence in degree $d+1$ contains

$$
H_A^{d+1-q}\xrightarrow{P}H_A^d
\longrightarrow H^{d+1}(\sigma+yP).
$$

The first group is zero because $H_A=H_\sigma\otimes R_r$ begins at $d$. The second group is exactly $H_\sigma^d$: positive powers of $t$ would require an old degree below $d$. Exactness therefore injects its $y$-multiple into the new cohomology in degree $d+1$.

For every required block $3\le r\le h+1$, the lower endpoint is $d+r-1>d+1$. The stipulated nonzero $H_\sigma^d$ consequently obstructs that block. The cycle-injection statement itself holds for any $r\ge3$. It uses the cohomology cone sequence, so remains valid for $d\ge q$ and does not presume that low chain spaces or incoming boundary maps vanish.

The obstruction concerns the common $y$ factor. It does not invoke formality for several old operators, and it does not exclude coefficients with independent auxiliary support.

## Common factor and exact scope

For an actual coefficient $Q\beta$ with $Q$ quadratic and nonzero odd $\beta$ of degree $q-2$,

$$
(Q\beta)\beta=Q\beta^2=0.
$$

There is no incoming degree $-2$ source, so $\beta$ is a nonzero cohomology class in degree $q-2$. The inequality

$$
\left\lceil\frac{N-q}{2}\right\rceil>q-2
$$

is equivalent, for integer $N$, to $N\ge3q-3$. This proves exactly the stated GCW failure threshold for every such common-factor coefficient. At $N=3q-4$, the lower endpoint is still $q-2$, so this argument alone would not exclude the class. No alternating-parity premise or special property of the lower-degree coefficient is needed.

Ordinary concentration for $\beta$ does not remove this explicit class. The statement is nevertheless only a limitation of that direct construction, not a refutation of generic GCW/RC or of every possible use of lower-interaction information.

The source retains all missing premises: actual existence of a strong full-depth ambient seed; the strong seed and bottom action in the first construction; and nonemptiness of each further required block open in any proposed closure. The bounded construction proves only the first two opens in its displayed even-$s$ range. The common-line barrier explains why repeating that particular repair does not provide the higher blocks. No reduction from ordinary RC at $q-2$ to their mixed cohomological conditions, unrestricted fusion theorem, new universal concentration result, or universal counterexample is asserted.

## Final disposition

**PASS for the entire source at SHA-256 94dd658abacb344757b5e60fed7117e0562cfb506b1c6fb3f8220c94c38c54ec.** The exact block criterion, common-parameter open intersection, two-block cone construction, bounded lower-degree construction, endpoint distinction, incoming-boundary treatment, common-line obstruction, and sharp common-factor threshold are justified with their stated scope. No correction or computation is required for acceptance.
