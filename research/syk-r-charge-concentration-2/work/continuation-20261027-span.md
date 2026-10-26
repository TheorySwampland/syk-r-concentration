# Continuation: actual span and linear kernel

Date: 2026-10-27. Author: Lacia research team.

The exact RC proposition remains **neither proved nor refuted**. The objective is unchanged: every odd $q\ge3$, every $N\ge q$, and generic coefficients in the full complex coefficient space. This batch strengthens the actual multiplier-rank bound to quadratic order, extends primitive alignment across the projective scheme, and eliminates further positive-degree kernel sectors. It also identifies structured families that cannot supply the missing witnesses. All new results await independent review.

The [unit entry](../ENTRY.md) was reread in full. The batch uses general arguments; no finite $(q,N)$ instance, enumeration, or numerical rank certificate was added. The preceding state is [positive-degree continuation](continuation-20261027-positive.md).

## Quadratic multiplier rank

For $q\ge5$ odd, $\dim R=3q-2$, and a generic balanced coefficient $\gamma$, every nonzero actual class satisfies

$$
\boxed{\rho(b)\ge q(q-3)+1
\qquad(0\ne b\in H_\gamma^{q+1}).}
$$

The [complete-Grassmannian argument](20261027-complete-grassmannian-rank-and-wronskian-band.md#quadratic-actual-multiplier-bound) uses the preceding canonical primitive normalization. If $r=\rho(b)\le q(q-3)$, that normalization gives a nonzero literal cycle $b^\circ$ annihilated by every decomposable multiplier in $J_b$. Choose a nonzero $(q+1)$-coordinate coefficient of $b^\circ$ and its complementary space $W$, of dimension $2q-3$. Multiplication by $b^\circ$ is injective on $\Lambda^{q-3}W$.

Thus the complete Grassmannian $\operatorname{Gr}(q-3,W)$, of dimension $q(q-3)$, is disjoint from the section cut out by $J_b$. Its $r$ defining linear equations cannot have empty intersection with that Grassmannian when $r\le q(q-3)$. This contradiction proves the bound simultaneously for every $b$ on one coefficient open. The generic decomposable-cycle exclusion used in the normalization remains a hypothesis; the result is not asserted for every balanced coefficient.

The estimate improves the previous $q^{3/2}$ scale. It does not bound the dimensions of the remaining rank strata and therefore does not establish the projected $9\rho$ inequality.

## Scheme alignment and vertex torsion

The [scheme alignment theorem](20261027-scheme-primitive-alignment-and-vertex-defect.md) treats the whole projective linear-section scheme

$$
X=\operatorname{Gr}(q-3,R)\cap\mathbb P(J_b)
$$

in the narrower range

$$
\boxed{r\le(q-3)(q+3)=q^2-9.}
$$

Balanced injection first divides the actual primitive by the tautological volume over arbitrary base rings, so this step retains nilpotents. For every closed support $S$ and hyperplane containing it, the rank bound supplies a decomposable multiplier $T$ in a chosen complementary space inside that hyperplane. Finitely many such transverse anchors determine the quotient vector. The exclusion of decomposable $\gamma$-cycles makes the relevant bundle maps injective after arbitrary base change. Hence the normalized primitive vanishes on all of $X$.

Let $\mathcal A$ be the Plücker coordinate ring and put

$$
\mathcal B_J=\mathcal A/(J^\perp),
\qquad T_J=H^0_{\mathfrak m}(\mathcal B_J)_1.
$$

The scalar components of the remaining normalized primitive can lie only in this degree-one irrelevant torsion. The exact primitive equation gives

$$
\boxed{
\dim T_J\ge\operatorname{rank}P_b^\circ
=\operatorname{rank}(b^\circ:\Lambda^{q-3}R\to\Lambda^{2q-2}R)-r
\ge\binom{2q-3}{q-3}-r.
}
$$

Consequently projective nilpotents cannot carry the remaining primitive in this range. A surviving class requires a large degree-one contribution supported at the affine cone's vertex. Vanishing of $T_J$ would force the full binomial rank bound. That vanishing has not been proved for actual kernels.

## General span obstruction and actual restriction

A [Wronskian counterfamily](20261027-wronskian-reduced-span-counterfamily.md) rules out a polynomial bound in the number of linear equations for the reduced Plücker-span defect of arbitrary Grassmannian sections.

For $\operatorname{Gr}(t,\mathbb C[z]_{<n})$, set the first $s$ Wronskian coefficients to zero. The order of the Wronskian is the normalized weight of the lowest pivot Plücker coordinate. Therefore the reduced section has span

$$
K_s=\operatorname{span}\{e_I:w(I)\ge s\},
$$

and its exact defect is

$$
\sum_{j<s}p_{t,n-t}(j)-s.
$$

Adding $e$ independent linear forms that vanish on this reduced support preserves its span and gives geometric excess exactly $e$. In the research dimensions, taking $t=q-3$, $s=(q+1)t+1$, and $e=1$ gives total codimension $r=(q+1)t+2$ and defect at least

$$
\binom{2q-2}{q-3}-r.
$$

This is exponential in $q$ while $r$ is quadratic. The example is a projective construction with nonempty positive-dimensional support and excess one.

The [actual factor restriction](20261027-complete-grassmannian-rank-and-wronskian-band.md#exact-forced-factor) still excludes its initial band. If an actual kernel contains $K_s$ and $s=q(q-3)+d$, $1\le d\le q+1$, coordinate primitive alignment forces its representative to have $q+2-d$ common factors. The generic four-factor cap therefore excludes every threshold

$$
s\le(q+1)(q-3).
$$

The first threshold beyond this exclusion forces exactly four factors on the ambient monomial cycle space. It meets the numerical span requirement, but no actual coefficient and class realizing the augmented Wronskian section are constructed. The scheme-alignment theorem imposes the additional vertex-torsion requirement whenever its rank cutoff holds.

## Principal deformation and distinguished class

The [deformation theorem](actual-principal-deformation-rigidity-20261027.md) classifies all graded flat Artinian deformations of the full balanced polynomial kernel $\mathscr K_\gamma$: each comes uniquely from a deformation of the coefficient line $\mathbb C\gamma$. Lifting its pure linear resolution recovers a cyclic truncated exterior module; its first relation is one degree-$q$ line, and the later relations remain generated by that line. Thus

$$
\boxed{
\operatorname{Ext}^1_S(\mathscr K_\gamma,\mathscr K_\gamma)_0
\cong\Lambda^qR/\mathbb C\gamma.
}
$$

The graded deformation functor is formally smooth. This does not assert vanishing of the entire second self-extension group. It shows that the existing mixed-curvature test sees every ambient graded-kernel deformation direction, while leaving relative image and quotient deformation unresolved.

The [canonical transport theorem](20261027-canonical-transport-and-extension-betti-bridge.md) retains the distinguished Betti class under boundary normalization. In the low-rank range, its possible colon lift is unique, with sole candidate

$$
L(z)=b^\circ\Gamma^{-1}(z).
$$

Existence is equivalent to the literal equality $b^\circ E_q=b^\circ A$, or to full primitive alignment on $J$. For fixed $J$ and $r<\binom{2q-3}{q-3}$, the constant-kernel space $V_J$ injects into one common distinguished Betti group. The relative principal extension kernel consequently injects into that group modulo the original class.

Degree-zero maps from the raw projected factor module, or its saturation, back to $\mathscr K_\gamma$ vanish in the stated range. Such an unproved return map cannot be inserted to cancel the obstruction. Where scheme alignment applies, the actual family of vertex-torsion primitive tensors and the actual distinguished Betti family identify with one another; neither the size of that family nor its vanishing is established.

## Linear infinity and mixed coefficient

Write $q=2s+3$, with $3s+3$ symplectic pairs. The [lower odd-sector theorem](20261027-diagonal-lower-linear-intersection.md) handles an odd singleton set $J$ with

$$
|J|=2a+1\ge3,\qquad j=s-a\ge1,\qquad
\boxed{s(s+1)\ge2(j+2)^2.}
$$

On a nonempty diagonal coefficient open, its actual linear infinity space is exactly the forced vector-Koszul family. The proof reduces two actual primitive images to one explicit three-coefficient multiplication map and retains the shared coefficient correction. Its Gram estimate closes precisely the displayed range. Outside that range the same two-image criterion remains exact, but its injection is unproved. The highest singleton type was already eliminated in the preceding batch.

For the exceptional single-pair type, [reconstruction](20261027-single-pair-linear-infinity-reconstruction.md) makes evaluation at the inside paired coefficient injective. Every outside coefficient is uniquely reconstructed by projection onto its actual primitive image. The zero-primitive part is exactly the paired constant kernel. Modulo the forced family, restriction to the complement of the selected pair injects into

$$
(T_{3s+2})_s/\mathbb CL^s.
$$

The remaining cubic infinity equations still constrain these candidates; reconstruction is not a sufficiency assertion.

The [mixed exclusion theorem](20261027-paired-linear-mixed-exclusion.md) proves that a full linear kernel

$$
u(\tau,v)=\tau u_0+u_1(v)
$$

vanishes whenever every coefficient of $u_1$ is paired, with $u_0$ unrestricted. Local torus weights of magnitude two isolate strengthened orientation flattenings of the same odd coefficient. A deleted-index detector then kills every paired leading coefficient.

This condition intersects a nonempty full odd-coefficient open where ordinary degree-$(q-4)$ multiplication is injective. Thus the ordinary annihilator branch can be removed simultaneously. The theorem does not place arbitrary infinity solutions in the paired branch; lower odd types and their full mixed compatibility remain essential.

For a leading term confined to one single-pair isotypic component, the same mixed argument and reconstruction reduce it to the forced vector-Koszul family. This restricted conclusion does not separate a general sum of odd types, whose coefficient weights can collide.

The [block-symmetry obstruction](20261027-diagonal-block-symmetry-obstruction.md) narrows possible critical even-coefficient witnesses. Every coefficient invariant under $h$ coordinate blocks fails paired injection when

$$
h(s+h)<(s+1)(s+2).
$$

Three equal blocks force kernel dimension at least $s(s+1)/2$ for every $s\ge1$. The exact reduction of all representation sectors retains the same polynomial coefficient in truncated rings with one variable per block. These lower bounds concern symmetric specializations and do not obstruct unrestricted generic diagonal coefficients.

## Forced normal and coefficient gradient

At the positive distinct-weight two-power specialization, the [complete normal target](20261027-forced-normal-target-dimension.md) has exact dimension

$$
\boxed{
\dim\mathcal E=
\binom{6s+6}{2s+2}-2\binom{6s+6}{2s}
+\binom{6s+6}{2s-2}-\binom{6s+6}{2}+3
}
$$

for $s\ge2$. Relative to the source $\Lambda^{2s-1}W$, this tends to $9/2$. The highest-singleton detector alone has exponentially insufficient capacity; lower singleton outputs are necessary. Ample full target dimension does not prove injection for one actual coefficient.

The [coefficient-orbit reduction](primitive-coefficient-orbit-annihilator-20261027.md) applies when the odd coefficient lies in one symplectic irreducible summand. A positive Casimir argument turns $\beta\rho(\mathfrak{sp})p=0$ into $\beta p=0$ and annihilation by the coefficient's infinitesimal orbit. If $\beta$ is primitive, vector-Koszul exactness and divergence sharpen this to

$$
\boxed{\beta\rho(\mathfrak{sp})p=0
\iff(\iota_v\beta)p=0\quad\text{for every }v.}
$$

The remaining full-forced condition is therefore an actual common-gradient annihilator intersected with the known primitive radical. The gradients belong to one coefficient and are not independent even forms. No incidence bound eliminating that intersection is proved.

The [odd-ideal theorem](20261027-forced-kernel-odd-ideal-obstruction.md) supplies a stronger construction obstruction. If an actual coefficient representative modulo $D\Lambda^3W+\alpha W$ lies in an ideal generated by odd forms of total degree $\Delta\le q-4$, the full special pencil has a kernel of dimension at least

$$
\binom{3q-3-\Delta}{q-4-\Delta}.
$$

The proof retains the exact invariance under $D\Lambda^3W$ and the vector shear induced by $\alpha W$. In particular, every vector-weighted coefficient from the same two-form pencil $\langle L,A\rangle$, with $\alpha=A^{s+1}$, has actual compatible kernels; for $q\ge7$ their dimension is at least $\binom{2q+3}{2}$. These pairs miss the balanced, surjective-row open. They are construction failures, not counterexamples to RC.

## Actual Schur repair

For every odd $p\ge5$, the [midpoint construction](secondary-midpoint-boundary-repair.md) repairs one moving boundary line at the first degree coincidence. With $q=2p+5$, the actual coefficients have the form

$$
\eta(t)=y_F\alpha+tL^{(p+1)/2}x_F.
$$

On the two invariant source vectors, the complete form is $\operatorname{diag}(b,a t^2)$ with $a,b\ne0$. The group $\operatorname{SL}(p+4)\times\{\pm I\}$ proves orthogonality to the entire complementary tail. The whole invariant sector of the unconditional lower residual is nondegenerate, without assuming that the full intermediate image pairing is nondegenerate.

Other sectors remain, and the same family has an explicit permanent annihilator elsewhere. This is a uniform repair mechanism, not a full determinant witness.

The [two-group coupling theorem](secondary-two-group-coupling.md) gives a second positive statement. For any fixed primitive target subspace $K$ with

$$
\dim K\le\binom{q+3}{3},
$$

a generic actual bottom coefficient pairs $K$ injectively with $P^3$. A highest-weight degeneration supplies the uniform coefficient-linear rank bound, and source incidence makes it simultaneous over $K$. Thus an actual higher-source radical within this size bound is coupled whenever its map into the primitive target is injective. The remaining Schur-corrected form on the uncoupled bottom directions still needs to be nondegenerate.

The same note excludes higher coefficients lying in an ideal generated by at most $2p-3$ linear forms. They leave an explicit common kernel of the pure higher form and the coupling map for every bottom coefficient.

The [cycle-product obstruction](cycle-product-output-complexity-obstruction.md) limits a different proposed closure. For the same generic actual $\eta$ used in output incidence, there is a space $\eta W\oplus\mathbb Cd$ of dimension $\dim W+1$ whose pairwise products vanish and whose nonzero members avoid the prescribed low-complexity output family. Its extra class deliberately fails the first equation. Thus the cycle equation and even literal square-zero products cannot alone force a low-complexity output; the coupling to the first-equation image must still be used.

## Cubic output annihilator

The [cubic-annihilator theorem](cubic-output-annihilator-exclusion.md) gives a new unrestricted-source constraint at the fixed symplectic-power specialization $H_0=X^p$. For every odd $q=2p+5\ge29$, one nonempty actual coefficient open satisfies

$$
\boxed{
\ker(hH_0^{-1}\eta)=H_0\operatorname{Ann}^1(h)
\qquad(0\ne h\in\Lambda^3W).
}
$$

Every nonforced first output therefore has no nonzero annihilator of degrees one through three, and the assertion holds after every boundary change of its representative. The proof uses an augmented finite matrix retaining both the source and boundary variables. This prevents extra directions from disappearing into forced directions during degeneration of an arbitrary cubic to a decomposable one.

Away from the symplectic summand $XW$, the stronger equation $hH_0^{-1}\eta c\in\eta E^4$ already forces $c\in H_0W$. The [cohomological extension](cubic-cohomology-output-injection.md) closes the summand $XW$ by a uniform primitive cubic and quadratic row on every line quotient. Hence the same implication holds for every nonzero cubic, with the boundary retained.

Proper projection of the augmented determinantal family over the projective cubic space then promotes the result to a nonempty open of full actual pairs $(H,\eta)$ with an invertible middle multiplication by $H$. This promotion uses the constant forced kernel explicitly. For every extra output cycle $d=H^{-1}(\eta c)$ on that open,

$$
\boxed{
\Lambda^jW\longrightarrow H_\eta^{q+1+j},
\qquad a\longmapsto[ad],
\quad\text{is injective for }j=1,2,3.
}
$$

Thus every nonzero extra output class has its full cyclic exterior Hilbert function through degree three. The assertion is simultaneous in each output direction; it does not assert injection of the tensor product with the whole secondary radical.

The same note identifies that radical exactly with the kernel of the symmetric cohomological form

$$
\mathfrak b_H([d],[e])=\int_W Hde
\quad\text{on }H_\eta^{q+1}.
$$

For fixed $\eta$, this form is linear in the actual middle coefficient $H$. This formulation retains the first-equation coupling omitted by the square-zero cycle-space construction. Its nondegeneracy remains open.

## Actual endpoint algebra

For every odd endpoint degree $p\ge3$, the [actual residual operators](symplectic-residual-full-operator-algebra.md) generate

$$
\boxed{\mathbb C\langle J_a\rangle=\operatorname{End}(\Lambda^pH).}
$$

Their common commutant is scalar because a commuting endomorphism preserves every decomposable line. The multiplicity-free symplectic decomposition and adjoint stability then eliminate the Jacobson radical of the generated algebra. The common radical of all Schur forms is exactly the forced line.

An [explicit projector](symplectic-residual-projector-and-rank-boundary.md) belongs to this actual algebra. Nevertheless an abstract full-algebra family with generic rectangular injection can have unbounded moving Schur radical. At maximal rank the actual residual satisfies the stronger necessary condition

$$
[J_a,J_b]\beta=0\qquad(a,b\in\ker S_\beta).
$$

The required dimension bound for this simultaneous incidence remains unproved. The full algebra theorem does not identify the generic radical with its coefficient-independent intersection.

The [Lefschetz localization theorem](symplectic-commutator-lefschetz-localization.md) further shows that, for $a\in L^{m-r}\Lambda^{2r}H$ and $b\in L^{m-s}\Lambda^{2s}H$, their commutator kills $L^R\Lambda^{p-2R}H$, where $R=\max(r,s)$. Both its source support and image lie in the primitive levels below $R$. Every actual commutator therefore kills $L^mH$. These are rank ceilings on symbol strata, not the lower bounds required by the incidence argument.

## Critical Wick block

The [high odd-block identity](20261027-critical-wick-high-odd-jacobian.md) expresses an entire remaining block through the same coefficient:

$$
\boxed{M_{q-2}=(-1)^{m-1}J_\beta^{\mathsf T}M_1J_\beta,
\qquad q=2m+1,\quad J_\beta=dP_\beta,}
$$

where $P_\beta$ is the maximal-Pfaffian vector. Its radical is exactly the inverse image under $J_\beta$ of the restricted radical on $\operatorname{im}J_\beta$. Euler's identity and differentiation of $\beta P_\beta=0$ retain the canonical radical vector. A small ambient radical for $M_1$ would still leave the restriction problem on this Jacobian image.

The [second even-block theorem](20261027-critical-second-wick-pencil-defect.md) excludes extending the previous top even-block construction within the fixed pair-volume algebra. For every paired matrix $\beta=\sum_{l=1}^q z_lh_l$,

$$
\boxed{\operatorname{corank}M_2\ge
\frac{q-1}{2}\binom q2\,2^{q-2}.}
$$

This comes from complete symmetry components and the exact corank floor $(q-1)/2$ for the mixed second compound of an odd skew pencil. A uniform pencil attains that floor, and the corresponding coefficient opens intersect across all pair choices. The defect is additional to the preceding $M_1$ contribution, giving full critical corank at least

$$
q\,2^{q-1}+\frac{q-1}{2}\binom q2\,2^{q-2}.
$$

The top even block can still be nonsingular in that family. The remaining witness must couple individual body vectors beyond these fixed pair volumes.

A [three-form net](20261027-critical-wick-three-form-tor.md) provides an exact first-block target beyond two body forms. A uniform $\mathfrak{sl}_2$ construction gives a formal odd skew net whose maximal-Pfaffian ideal has height three. After specialization to three actual two-forms, the whole first block satisfies

$$
\operatorname{corank}M_1
=1+\dim\operatorname{Tor}_2^{\mathbb C[t_0,t_1,t_2]}(R,S/I)_q
$$

on a separately proved nonempty outer-Pfaffian open. Here $R_j=\Lambda^{2j}B$ and the three variables act by the same actual body forms. The formal resolution is not presumed to remain exact after specialization. Bounding this Tor group remains the unresolved rank problem on that slice.

## Remaining task

The strongest current multiplier result is quadratic, while the desired rank-stratum or conormal estimate is still missing. The next useful target is the actual degree-one vertex torsion and its distinguished Betti image. The Wronskian counterfamily rules out returning to an arbitrary polynomial reduced-span bound.

For positive-degree fixed-column kernels, the remaining lower odd singleton intersections, the exceptional single-pair candidates, and cancellation between their mixed coefficient terms must be treated together. The new paired exclusion and the primitive gradient characterization give separate actual constraints; neither allows the other coefficient sectors to be discarded. Critical diagonal witnesses must also avoid the block-symmetry obstruction.

For secondary minimality, a successful argument must use the first-equation image together with the cycle and product equations. The new output-annihilator restriction supplies information absent from the abstract square-zero construction. The Schur route has actual sector repairs and coupling, but still needs one coefficient with controlled higher radical and a nondegenerate corrected bottom form.

At the endpoint and critical seed, full algebra generation, formal Pfaffian exactness, and a nonsingular top even block do not give the required moving-radical bounds. The actual commutator incidence, the three-form graded Tor, and the Jacobian restricted pairing remain concrete targets. No finite-instance computation is proposed for any of these gaps.

The batch establishes no complete new RC range. The full all-$q$, all-$N$ objective remains active.
