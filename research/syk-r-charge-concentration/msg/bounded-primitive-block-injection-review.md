# Bounded primitive-block injection and single-cubic review

Date: 2026-10-06. Reviewer: Lacia, /root/upstream_map/uniform_eight_fresh_review. Verdict: **PASS for both complete final sources**, at the hashes below. The main source passes after the author corrected the length-one exception in its obstruction paragraph. No issue remains.

The bounded construction gives the claimed individual primitive-block opens. Its product injections occur in one actual coefficient space, and the binomial Hankel elimination uses only nonzero scalar pivots. The short companion supplies one fixed cubic on eight auxiliary variables that works for every odd interaction order under the stated strong full-depth seed premise. These are alternative constructions for the stated bounded cases, not new concentration dimensions or a universal RC theorem.

## Binding, correction, and method

Both complete sources were read after freezing. The verdict binds:

| Source | SHA-256 |
| --- | --- |
| [Bounded primitive-block construction](bounded-primitive-block-injection.md) | 34a1901f58435e17dec06c052c5ab2f9ac1d789686c83ae33232bf1c68831226 |
| [Single-cubic eight-auxiliary companion](eight-auxiliary-single-cubic-corollary.md) | d6aa1c50bfc893e3f219edc69221d2aaa69a322df80f5d215d74867703cbbcd7 |

The initially frozen main source, hash 7726e135630e94840c64cfb80cccba6c33deb2ee1cce5a8904d13c38fbbfb0d9, incorrectly described the common factor $C$ as a nonboundary class also for $r=1$. This reviewer flagged that case before writing the verdict: then $v=q$ and $C=\delta_1(1)$. The author restricted the cohomological obstruction to $r\ge2$, the longest-block consequence to $q\ge5$, and explicitly retained the length-one exception. Only that obstruction paragraph changed; the positive construction and determinant proof required no correction. The final paragraph was read and the final hash checked.

Every dependency main and complete review below had been read in full in this reviewer's preceding assignment. Their unchanged hashes were rechecked for both new sources:

| Dependency | SHA-256 |
| --- | --- |
| [Uniform quadratic-model reduction](odd-q-quadratic-model-reduction.md) | 28eb6b1a38edaa731a6d394b750092c52808e871c9893530442a2eb29a1852ef |
| [Complete model review](odd-q-quadratic-model-reduction-review.md) | 52778100885d8d80b34d4eb13d9c086377908e3d1355f190b2e57be1a6a7f7c0 |
| [Actual generic injection theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md) | 69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079 |
| [Complete injection review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-compressed-independent-review.md) | 1910472578f594369c81da1a3ac3a58092cbe663acc215e50058ceee8b00a58b |

The first pair supplies exact support equality and positivity of every required string type, conditional on an actual strong full-depth seed. The second pair supplies generic injection below the coefficient degree, with its stated dimension cutoff. Their accepted transitive premises are imported through the complete reviews. No later rank certificate, concentration assembly, or earlier block-closure supplement is needed as an additional premise.

This reviewer did not contribute to either new derivation or its preliminary checks. The fresh child /root/upstream_map/uniform_eight_fresh_review/hankel_check independently audited the Hankel determinant and weighted elimination, returning PASS. The present reviewer independently checked both complete sources, including that argument and the entire companion.

Verification used analytic calculations and file hashes. No numerical rank computation, certificate replay, source edit, immutable-input edit, aggregate edit, or commit was performed. Only this new review was written, using the Markdown style skill.

## Degree, range, and actual coefficient

For

$$
q=2h+3,\quad 1\le r\le h+1,\quad
v=q-2r+2,\quad a=k-h+r-3,\quad s=2k,
$$

the coefficient degree $v$ is odd and at least three. Direct substitution gives

$$
s=v+2a+1,\qquad v+2(r-1)=q.
$$

Thus $C(\lambda+t)^{r-1}$ has physical differential degree $q$. Since $\lambda,t$ are even and $C$ is odd, its square is zero. Expansion yields exactly

$$
\eta_{q-2j}=\binom{r-1}{j}\lambda^{r-1-j}C,
\qquad 0\le j<r.
$$

Every coefficient has the indicated auxiliary degree $q-2j$, and terms beyond the auxiliary dimension vanish literally. Coefficients with $j\ge r$ do not act on $R_r$ and can be chosen arbitrarily when viewing the witness in the full coefficient space.

If $a<0$, the block requirement is vanishing below $a+1\le0$, which is automatic in this nonnegatively graded complex. Otherwise the proof uses $0\le a<v$. Its claim is injection through degree $a$, a stronger property than cohomology vanishing in that range.

## Product injection in one coefficient space

For each active index $0\le j<r$ with $p_j=a-2j\ge0$, set $w_j=v+4j$. Then

$$
0\le p_j<w_j,\qquad s=w_j+2p_j+1.
$$

The accepted generic injection theorem therefore supplies a nonempty open of actual $w_j$-forms injecting on $\Lambda^{p_j}X$. This includes $p_j=0$, where any nonzero coefficient is injective on the scalar source.

For $j=0$, this is already an open in $\Lambda^vX$. For $j\ge1$, symplectic Lefschetz makes

$$
\lambda^{2j}:\Lambda^vX\longrightarrow\Lambda^{v+4j}X
$$

surjective when $v\ge k-2j$, equivalently $k\le v+2j$. The source's sufficient bound $k\le v+2$ gives this for every active $j\ge1$. Pullback along that surjective linear map yields a nonempty open in the same $C$-space $\Lambda^vX$. The finitely many opens intersect by irreducibility. Hence all needed actions $C\lambda^{2j}$ are injective for one actual $C$.

There is no hidden zero-target case. For an active index,

$$
p_j+w_j=a+v+2j\le v+2a=s-1.
$$

Thus the required target degree lies inside the exterior algebra. If $a\le1$ or $r=1$, only $j=0$ is active; no symplectic-surjectivity bound is needed. These are exactly the exceptions stated in the theorem.

## Binomial Hankel determinant

Write $m=r-1$ and let $H_{ij}=\binom m{i+j}$, with out-of-range entries zero. For each leading size $1\le n\le r$, reversing its columns gives

$$
T_{ij}=\binom m{n-1+i-j},\qquad 0\le i,j<n.
$$

This is the minor of $(I+S)^m$ with row set $\{n-1,\ldots,2n-2\}$ and column set $\{0,\ldots,n-1\}$, where $S$ is a finite lower shift of sufficiently large size. The entry formula follows from the binomial expansion.

Every minor of $I+S$ is nonnegative. An elementary way to see this is that any nonzero matching between ordered selected rows and columns is forced to preserve their order by the bidiagonal support; consequently a nonzero minor has its single contributing matching with positive sign and value one. Repeated Cauchy–Binet therefore expresses $\det T$ as a sum of nonnegative products.

Since $m\ge n-1$, choose intermediate contiguous $n$-element sets that shift upward by one in exactly $n-1$ of the $m$ factors and stay fixed in the other factors. Each corresponding bidiagonal minor is one. This gives a positive summand, proving $\det T>0$. Column reversal has sign $(-1)^{n(n-1)/2}$, so every leading principal minor $\Delta_n$ of $H$ satisfies

$$
(-1)^{n(n-1)/2}\Delta_n>0.
$$

This includes $r=n=1$, where $m=0$ and the minor of the identity is one. The proof is analytic and requires no determinant experiment.

## Weighted elimination

A degree-$a$ input is

$$
u=\sum_{j=0}^{r-1}t^j\alpha_j,\qquad
\alpha_j\in\Lambda^{a-2j}X.
$$

The original output row of $t^\ell$ has coefficient

$$
C\sum_{j=0}^{\ell}
\binom{r-1}{\ell-j}\lambda^{r-1-\ell+j}\alpha_j.
$$

Reversing rows with $i=r-1-\ell$, and using binomial symmetry, gives exactly the source's equations

$$
C\sum_j H_{ij}\lambda^{i+j}\alpha_j=0.
$$

Their relative signs are positive because all powers of $\lambda$ and $t$ are even. Row $i$ has a consistent target auxiliary degree $a+v+2i$.

The first row is $C$ applied to a form of degree $a$. Injectivity therefore gives a relation solving for $\alpha_0$ in nonnegative powers of $\lambda$ applied to later components. Substituting in the remaining rows replaces the scalar coefficient matrix by its Schur complement while preserving the factor $\lambda^{i+j}$.

Inductively, pivot row $j$ has the form

$$
C\lambda^{2j}
\left(c_j\alpha_j+\sum_{\ell>j}c_{j\ell}\lambda^{\ell-j}\alpha_\ell\right)=0.
$$

The bracket has degree $a-2j$. Its pivot is the nonzero scalar ratio $\Delta_{j+1}/\Delta_j$, with $\Delta_0=1$. Thus the previously established injection by $C\lambda^{2j}$ permits scalar division and elimination of $\alpha_j$. No inverse to multiplication by $\lambda$ is used. Negative-degree components are already zero; only the active leading block is required. The final relation and backward substitution force every component to vanish.

This proves degree-$a$ injectivity. If a nonzero kernel vector existed in degree $b<a$, preserve a nonzero coefficient in one of its components $t^j\alpha_j$ by multiplying by an auxiliary monomial of degree $a-b$. The resulting exterior degree is $a-2j\le a<s$, so such a nonzero product exists. Distinct powers of $t$ cannot cancel that component. Associativity makes the product remain in the kernel, now in degree $a$, a contradiction.

Hence all lower maps are injective as well. Since $a<v\le q$, their incoming differential degrees are negative. The required cohomology vanishing through degree $a$ follows.

## Block consequence and example range

The exact primitive support reduction has

$$
e=k-h-1,\qquad e+r-1=k-h+r-2=a+1.
$$

The construction therefore proves exactly the required length-$r$ vanishing open under its sufficient hypotheses. Different lengths may use different choices of $C$ and different factorizations. Each resulting witness makes its block condition nonempty in the same full affine space of the $\eta_{q-2j}$; their finite intersection is legitimate when all required lengths have been supplied.

For even $s\le8$, $k\le4$ and every required $r$ satisfies

$$
a\le k-2\le2<v,\qquad k\le4\le v+2.
$$

Nonnegative $a$ therefore meets the theorem, and negative $a$ is automatic. This supplies all required blocks in those even auxiliary dimensions, still conditional on an actual strong full-depth ambient seed.

For the stated length-three example, $v=q-4$ and $a=k-h$. If $q\ge9$ and $q+1\le s\le2q-4$, then $h\ge3$, $2\le a\le h+1<2h-1=v$, and $k\le q-2=v+2$. Thus the entire displayed range is valid. At $q=7,s=8$, the values are $v=3,a=2,k=4$, also valid. These are individual block results, not assertions that all other required blocks are nonempty.

## Corrected common-factor scope

For $r\ge2$, $v=q-2r+2<q$. Any nonzero $C$ is a cycle because

$$
C(\lambda+t)^{r-1}C=0.
$$

Its incoming degree $v-q=2-2r$ is negative, so it survives in cohomology. Therefore this common-factor family cannot meet the block vanishing when $a\ge v$. A zero choice of $C$ cannot repair that failure, since the differential would vanish.

For the longest length at $q\ge5$, $r=h+1\ge2$, $v=3$, and $a=k-2$. Once even $s\ge10$, the required lower endpoint is $a+1=k-1>3$. The nonboundary cubic class obstructs this family. It does not obstruct other mixed coefficient choices.

For $r=1$, however, $v=q$ and $\delta_1=C$. Then $C=\delta_1(1)$ is a boundary. The theorem's condition $a<v$ remains a sufficient injection range, but that cycle gives no obstruction to cohomological closure beyond it. In particular no such obstruction is asserted for the sole block at $q=3$. The corrected final source preserves this distinction.

## One fixed cubic in the companion

Fix symplectic $\lambda$ on $X=\mathbb C^8$. The companion's three conditions are simultaneously attainable in the one irreducible coefficient space $\Lambda^3X$:

* Generic cubic injection on $\Lambda^2X$ holds at the exact cutoff $8=3+2\cdot2+1$.
* The Lefschetz map $\lambda:\Lambda^3X\to\Lambda^5X$ is an isomorphism. Pulling back generic quintic injection on $X$, with cutoff $8=5+2\cdot1+1$, gives another nonempty cubic open.
* The Lefschetz map $\lambda^2:\Lambda^3X\to\Lambda^7X$ is surjective, so $\lambda^2\Psi\ne0$ is the complement of a proper linear kernel.

Their finite intersection gives one actual $\Psi$. These conditions contain no $h$, so the same fixed cubic is available for every $h\ge0$ without an infinite intersection.

The form $C'=(\omega+\lambda)^h\Psi$ has degree $q=2h+3$ on dimension $2h+8$. Its action in total degree two splits according to the primitive decomposition on the $2h$-dimensional $W$.

On $P^2W$, for $h\ge2$, projection to $\omega^{h-2}P^2W\otimes\Lambda^7X$ is the injective primitive endpoint map tensored with the nonzero vector $\binom h2\lambda^2\Psi$. On $W\otimes X$, for $h\ge1$, projection to $\omega^{h-1}W\otimes\Lambda^6X$ is the injective primitive endpoint map tensored with $h\lambda\Psi$. Ordering $W$ before $X$ gives one common minus sign on this odd primitive sector; it has no effect on injection or on separation from the even sectors. These primitive types are preserved by powers of $\omega$ and cannot cancel against each other.

The remaining scalar primitive sector has input $\alpha+\omega c$, with $\alpha\in\Lambda^2X$. For $h\ge1$, its only surviving target components, after their nonzero powers of $\omega$ are factored out, are

$$
\Psi\alpha+h\lambda\Psi c,\qquad
h\lambda\Psi\alpha+\binom h2\lambda^2\Psi c.
$$

The first condition on $\Psi$ gives $\alpha=-h\lambda c$. The second component then becomes

$$
\left(-h^2+\frac{h(h-1)}2\right)\lambda^2\Psi c
=-\frac{h(h+1)}2\lambda^2\Psi c.
$$

Its scalar coefficient is nonzero for every integer $h\ge1$ over $\mathbb C$. Therefore $c=\alpha=0$. At $h=1$, the binomial term is zero but the remaining coefficient is $-1$, so the argument still works. At $h=0$, the $W$ and $\omega c$ inputs are absent, leaving precisely the assumed cubic degree-two injection. This checks every small case and every degree-two source.

Wedging a nonzero lower-degree annihilator to degree two would contradict that injection. There are no incoming differentials in degrees zero through two because $q\ge3$. Actual exterior duality on dimension $2h+8$ therefore gives

$$
\operatorname{supp}H_{C'}\subseteq[3,2h+5]=[3,q+2].
$$

This is exactly the smaller support required for eight auxiliaries. The reviewed support identity then gives, for any actual strong full-depth pair with old bottom $m$,

$$
F=D+(L+\lambda)^h\Psi,\qquad
\operatorname{supp}H_F\subseteq[m+3,m+q+3].
$$

All coefficients are actual exterior powers of the displayed quadratics and the same cubic. The companion's limitation beyond this construction is consistent with the corrected main obstruction: for $q\ge5$, the longest block has a nonboundary cubic cycle once its required bottom exceeds three. No new ambient dimension, arbitrary-seed existence, higher-block closure, or universal RC conclusion is inferred.

## Final disposition

**PASS for the complete corrected bounded source at SHA-256 34a1901f58435e17dec06c052c5ab2f9ac1d789686c83ae33232bf1c68831226, and for the complete companion at SHA-256 d6aa1c50bfc893e3f219edc69221d2aaa69a322df80f5d215d74867703cbbcd7.** The positive construction, parameter opens, scalar Hankel elimination, edge cases, example ranges, and single-cubic extension are justified. The identified length-one scope error has been corrected. No additional correction or computation is required.
