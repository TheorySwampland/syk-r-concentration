# Curvature and support continuation

Date: 2026-10-23. This general-theory batch follows [the symplectic continuation](continuation-20261023-lefschetz.md) and commit d3a7c4b. The unit entry was read in full on resumption. The exact all-$q$, all-$N$ RC proposition remains neither proved nor refuted, and established RC coverage is unchanged. No finite exterior instance, enumeration, numerical multiplication-rank certificate, or independent mathematical audit was performed.

## Corank-two injection

Write $q=2s+3\ge5$, $m=3q-1$, and $n=m/2$. The [all-degree corank-two theorem](corank-two-almost-lefschetz.md) extends the preceding row result to the entire almost Lefschetz range. For odd $q\ge7$, one generic coefficient $\beta\in\Lambda^qW$ satisfies

$$
\eta^{n-1-p}:H_\beta^p\hookrightarrow H_\beta^{m-2-p}
\qquad(q\le p\le n-2)
$$

simultaneously for every two-form $\eta$ of rank at least $m-2$. The actual boundary-alignment implication is stronger and does not require a cycle in the source. Every smaller nonnegative power is injective as well. For $q\ge5$, the same conclusions hold over any fixed family of at most three parameters.

The proof retains the triangular coefficient slice $\beta_0+x\gamma$ used by the row theorem. At source degree $q+t$, the coupled primitive tensor has minimum slice rank $\operatorname{Cat}_{s+t+4}$ and slope less than $11/24$, while its tail has minimum rank $\operatorname{Cat}_{s+t+5}$ and slope less than $1/10$. Exact adjacent-binomial ratios propagate the estimates through $0\le t\le s-1$. The refined $t=0$ estimate and the increasing Catalan factor for $t\ge1$ absorb the moving two-form parameter space throughout $q\ge7$.

Consequently a fixed suitable four-dimensional quadratic space $L$ has every nonzero member injective on $H_\beta^q$, and also on $H_\beta^{q+2}$ when $q\ge9$. This is memberwise injection in several degrees; it does not establish simultaneous row injection or permit cancellation of arbitrary polynomial combinations of the quadrics.

## Four-column compatibility

The [compatibility-net theorem](four-column-compatibility-net.md) fixes one generic quadratic quartet $Q_i$, with $Q_1=\omega$ symplectic, and the four actual columns $\omega^{s-1}Q_i$. Every nonzero member of $L=\langle Q_i\rangle$ has corank at most two. If $[a]$ belongs to the common column kernel, put $c=\omega^{s-1}a$ and use the unique primitives

$$
Q_i c=\beta b_i,\qquad b_i\in\Lambda^{q-2}W.
$$

The six actual cycles $k_{ij}=Q_i b_j-Q_j b_i$ give cohomology classes $\kappa_{ij}\in H_\beta^q$, invariant under changes of the source representative. Their triangle identities imply

$$
\dim\operatorname{span}\{\kappa_{ij}\}=0
\quad\text{or}\quad
\dim\operatorname{span}\{\kappa_{ij}\}\ge3.
$$

At dimension three, classify the coefficient net in $\Lambda^2\mathbb C^4$ by its wedge pairing. Restricted wedge ranks one and two, and the common-three-space isotropic net, force a nonzero quadric to kill a nonzero class and are excluded. Two rank-three alternatives remain:

* A nondegenerate net gives an actual quartic $F(Q)$ annihilating its entire three-dimensional class space, where $F$ is a nonsingular quadratic form in the four quadric coordinates. The polynomial identity behind this is $M(Q)^{\mathsf T}M(Q)=F(Q)I_3$ for the literal triangle matrix. The quartet can also be chosen so that $\operatorname{Sym}^2L\to\Lambda^4W$ is injective, ensuring $F(Q)\ne0$.
* A common-factor net reduces to one primitive $b$ and a nonzero residual $r$ with $Ur=0$, $\beta r=0$, and $\beta b=Q_1r$, where $U$ is its complementary three-dimensional quadratic space. Its three classes are $-[Q_jb]$. The relation does not make $b$ a cycle.

The [distinct-pencil theorem](distinct-pencil-koszul-exactness.md) provides the uniform ambient primitive step. Every two-form pencil on dimension $3q-1$ with distinct Pfaffian roots has zero first Koszul homology in coefficient degrees below $q-1$. A quotient line makes it a single odd Kronecker pencil, which degenerates to three balanced symplectic blocks. Their actual Lefschetz-string Tor calculation proves the degree bound, and the quotient-line homology sequence returns it to the even-dimensional pencil. The generic ambient vanishing was already known; the recorded argument establishes the pointwise statement used here.

A suitable generic $L$ has a smooth Pfaffian surface. Each of its plane sections is reduced and contains a line with distinct Pfaffian roots. Hence every three-subspace of the same $L$ contains a good pair, which supplies simultaneous primitives in the common-factor reduction.

If all six compatibility classes vanish, their literal representatives also vanish by the lower gap. Pair exactness gives $b_i=Q_i h$, and the remaining source class maps injectively to the canonical residual

$$
\omega^{s-1}a-\beta h
\in\operatorname{Ann}(\beta)^{2q-4}
\cap\bigcap_i\operatorname{Ann}(Q_i)^{2q-4}.
$$

This residual, the common-factor residual, the nondegenerate quartic kernel, and compatibility ranks four through six remain unexcluded. Thus the classification constrains the actual four-column problem without declaring it solved.

## Middle support exclusion

For $D=\omega^s$, let $S_{\beta,\omega}=\beta D^{-1}\beta$ on $\Lambda^{q-2}W$, as in the preceding continuation. The [support-incidence theorem](symplectic-middle-support-exclusion.md) proves, for one generic coefficient open and every symplectic form,

$$
0\ne b\in\ker S_{\beta,\omega}
\quad\Longrightarrow\quad
\dim\operatorname{supp}(b)\ge\frac{3q-5}{2}
\qquad(q\ge9\text{ odd}).
$$

For all sufficiently large odd $q$, the bound strengthens to $\dim\operatorname{supp}(b)>\lfloor25q/16\rfloor$. Every representative modulo the forced kernel $DW$ obeys the same bound. No explicit onset is claimed for the stronger asymptotic threshold.

For fixed $b$ supported on a $d$-space, first fix $x=\beta b$ and $a=D^{-1}x$. On the remaining coefficient fiber, $\beta a=0$ is an affine-linear equation on $\operatorname{Ann}(b)^q$. A carrier-degree filtration gives an explicit rank lower bound unless $a$ lies in a specified exceptional carrier space. The exceptional image instead has a direct dimension bound. This retains both occurrences of the actual coefficient in $S_\beta$.

The note records a free cutoff $h$ and the resulting coefficient codimension $\kappa_h(q,d)$. Subtracting the support-Grassmannian, projective source, and symplectic-form dimensions proves the stated exclusions. The explicit threshold uses uniform binomial inequalities. The larger threshold uses strict entropy-rate inequalities at $d\sim25q/16$, $h\sim15q/16$. Larger-support parameters remain possible.

The separate [two-volume rank witness](symplectic-middle-rank-witness.md) gives an exact special-coefficient identity

$$
\ker S_{\beta_0}=\operatorname{Ann}(\beta_0)^{q-2}\oplus DW,
\qquad
\operatorname{rank}S_{\beta_0}=2\binom{2q-1}{q-2}-4q+2.
$$

Semicontinuity improves the generic column-corank upper bound to $\binom{3q-1}{q-2}-2\binom{2q-1}{q-2}+q-1$, still exponentially large. The special witness itself has low-degree annihilators. Its block calculation is an exact binomial Toeplitz inverse computation, not a numerical matrix calculation.

The [six-variable lift obstruction](six-variable-middle-lift-obstruction.md) excludes a natural recursive family built from one old coefficient times a quadratic, together with all added-variable odd forms multiplied by old symplectic powers. Modulo the exact $D\Lambda^3$ gauge, a nonzero old-symplectic quadratic coefficient produces an extra odd factor and hence an extra middle-kernel vector. When that coefficient vanishes, at least $14\binom{3q-1}{q-4}$ extra dimensions survive. This restricts that induction family, not unrestricted generic coefficients.

## Intermediate quotient and curvature

The [intermediate incidence theorem](intermediate-cross-module-incidence.md) applies the full zero-product-triple lift count after a further two-plane quotient, rather than immediately after a balanced three-plane quotient. If $u$ is its actual degree-$(q-1)$ cross-module dimension and $e=\binom{3q-1}{q-1}$, the full lift family has dimension at most

$$
3e+\frac{7q+2}{2q+1}u.
$$

The branch $u\le(2/5)e$ has the same coefficient deficit $(q-4)M/[15(3q+1)]$ as before, with $M=\binom{3q+1}{q}$, while its moving quotient cost is only $12q$. Thus for odd $q\ge51$, every relevant intermediate quotient retaining an independent triple satisfies $u>(2/5)e$, on one generic full-coefficient open. No principal cap or FKN threshold is used.

On a balanced three-plane quotient, put $E=\binom{3q-2}{q-1}$, $e_r=\binom{3q-2}{q-2}$, $t=\dim T_{q-1}$, and $t_r=\dim T_{q-2}$. For any actual first transverse direction $c$, let $\rho(c)$ be the rank of its second-order curvature map into the actual cross-map cokernel. The intermediate cross module fits into an exact sequence giving

$$
u=t+t_r-\rho(c).
$$

Every surviving direction therefore obeys

$$
\rho(c)<t+t_r-\frac25(E+e_r).
$$

In particular, one actual direction with $\rho(c)\ge(9q-3)t/(10q)$ excludes a triple even at the largest possible $t\le E$. This converts the remaining large-commutator-kernel branch into a joint large-kernel, low-curvature branch along the entire actual three-direction span.

The [coupled curvature theorem](coupled-transverse-curvature-incidence.md) retains further information. Put $\alpha=(q-1)/(2q)$ and $\delta=\alpha t-t_r$. The second-order curvature kernel is an exterior module, so its adjacent rank satisfies $\sigma\ge\max\{0,\alpha\rho-\delta\}$. The original third-stage equation cuts the affine second-coefficient fiber by at least $\sigma$. If $d_\rho$ is the dimension of the actual first-column curvature-rank stratum, the normalized full incidence saving is at least

$$
(t-d_\rho)+(2+\alpha)\rho.
$$

This retains the same first columns and second and third transverse coefficients. It excludes, for example, $t\le E/2$ with an actual direction of rank $\rho\ge(2/5)t$. The intermediate criterion is stronger for that particular example, while the rank-stratum term remains an independent additional saving. No uniform lower bound on the residual curvature ranks or sufficient upper bound on their strata is established.

## Actual isotropic family and row action

The [principal conormal refinement](principal-conormal-quotient-cap.md#small-product-and-isotropic-subspace) applies the sharp common-isotropy theorem to the actual product map on $K/\mathbb C\beta$. When $\dim K^2\le6$, there is an actual zero-product subspace through $\beta$ with

$$
\dim W_0\ge1+\left\lfloor\frac{\dim K+2}{4}\right\rfloor.
$$

This improves the preceding elementary $\lceil(\dim K+6)/7\rceil$ bound. It still gives no common-commutator rank estimate. Balanced lower-gap coefficients alone admit large isotropic subspaces containing line-factor cycles, so that physical hypothesis cannot replace the full lift alignment.

For the four-variable witness base of dimension $3q-1$, the [row-action theorem](row-action-and-line-carrier.md) gives, for odd $q\ge7$, one generic coefficient open on which every $h\notin\mathbb C\beta$ has degree-$(q-3)$ coefficient-action rank at least

$$
R_r=\binom{q+r+2}{r},\qquad
1\le r\le\left\lfloor\frac{q+1}{3}\right\rfloor.
$$

Unique primitives acquire their support factors from injection of $\beta$ itself in degree $q-2$, avoiding a separate all-line hypothesis. Scalar reconstruction on a general support gives the bound with the actual boundary retained.

For common-line row tuples $h_i=xv_i$, the condition reduces exactly to $\sum_i(D_i\bmod x)v_i\in(\beta\bmod x)\Lambda^{q-4}$. Four generic unrestricted multipliers exclude every such tuple whose line-quotient corank is at most $\lfloor(R_r-3q+2)/4\rfloor$. Retaining tuple rank $j$ and carrier-stratum dimension $t_k$ gives the more precise codimension $R_r-t_k-j(k+4-j)+1$. No conclusion for a restricted symplectic-power family is inferred from this unrestricted open.

The companion [forced-corank theorem](line-quotient-forced-corank.md) proves that the line-factor stratum cannot be discarded. Every coefficient has a line quotient of corank at least $r$ when $q\ge20d\log(2d)$, $d=r(r+1)/2$. The symmetric degeneracy class on $\mathbb P(W)$ is nonzero by a uniform power-sum and Schur-character estimate. A lower-gap coefficient therefore has actual isotropic spaces through its line of dimension at least $r+1$, with $r$ growing on the order of $\sqrt{q/\log q}$. This is a compulsory stratum, not a row-kernel counterexample. Its maximum corank still lacks the upper bound needed for complete exclusion.

## Quadratic binary pencil

The [quadratic binary theorem](binary-pencil-quadratic-injection.md) proves that, on the squarefree algebra in $\ell$ variables, one generic configuration of distinct pencil parameters makes every nonzero binary quadratic injective from degree $j$ to degree $j+2$ whenever $\ell\ge2j+3$. Ordinary Lefschetz handles every factorization except two distinct nodal factors. An exact two-node deletion reduces those kernels to a degree-four multiplication problem on two fewer variables; moving the remaining nodes together gives a Lefschetz limit and proves a nonempty open for every possible nodal pair.

In exterior language, a generic diagonal pencil on a $2N$-space gives a three-dimensional quartic space whose every nonzero member injects through degree $N-3$. The earlier theorem treated arbitrary binary degree only in source degrees zero and one. The arbitrary-degree, arbitrary-source theorem is still open, as are the actual principal-cycle and boundary constraints needed by the four-multiplier witness. The note retains exact deletion and divided-difference identities for further work.

## Next target

The first uniform missing group remains $H_C^{q+1}$ at $N=3q+3$, with the full all-$N$ proposition beyond it. The construction route now has memberwise corank-two injection across degrees, a pointwise ambient pair theorem, compatibility-rank restrictions, and moving-symplectic support exclusions. The next useful step must eliminate an actual residual or quartic-kernel branch, or provide sufficient collective row rank; individual injections alone do not do this.

The exceptional-quotient route must now handle large commutator kernels whose actual transverse three-space lies in low curvature-rank strata. The coupled third-layer saving and the relative principal-generation presentation preserve the structure needed for such an estimate. The raw principal cap, large isotropic subspaces, and a generic-matrix analogy do not supply it separately.

All conclusions remain research deductions awaiting independent review. The full research goal remains active and unresolved.
