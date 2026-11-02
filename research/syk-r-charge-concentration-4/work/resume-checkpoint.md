# Active research checkpoint

Updated 2026-11-01. The exact all-odd-$q$, all-$N$ RC objective remains unresolved and the goal is active. Owner explicitly resumed after the historical quota pause; that old pause does not authorize another automatic pause. The prior research batch is committed and synchronized as `10716cf`. Read the [entry](../ENTRY.md) in full on recovery, then the [result](../output/RESULT.md) and [continuation](continuation.md). All new derivations await independent review; do not start a review campaign.

## Established scope

* Every generic nonzero raw second-compound source has coefficient rank at least four for odd $q\ge9$; rank-at-most-four sources have zero scalar projection.
* Full $M_{1,2}$, $M_{0,4}$, $M_{3,0}$, $M_{2,2}$, $M_{1,4}$, and $M_{0,6}$ injections close every relative source degree through two. The [full kernel lies in the body ideal cube](raw-third-ideal-layer.md). No full RC range is proved.
* [Depth-zero crossed scalars](depth-zero-casimir-compression.md) are exact Casimir-compression determinants with simple real roots. The actual lift parity and normal nonvanishing remain open in general. The [normal identity](depth-zero-crossed-normal.md) retains the moving embedding.
* [Every label-two next kernel](uniform-label-two-next.md) has the complete quotient-polynomial parameterization. Its [crossed equation](uniform-label-two-crossed.md) and [correction inverse](uniform-label-two-correction.md) retain scalar ideal membership and actual antisymmetry. No mixed-radical bound is proved.
* The complete axial reduction through quartic order is saved. The full leading star rank is $(4h-3)(s+1)$, the repaired cubic rank is $4(s+1)$, and the lowest-spin quartic compression is invertible with dimension $(2h-1)(s+1)$. The actual generic axial nullity is at most $2h\dim M_{s,2c}[s+c-2]$, retaining the graph into higher components.
* [Two-plane annihilator descent](body-middle-two-plane.md) proves no common normalized $A,B$ eigenvector for any positive label. Actual realization of the detector words by higher Schur equations is unproved.

## Completed binary batch

The following notes are complete and frozen:

* [Binary reduction](body-binary-reduction.md), [primitive quotient](body-primitive-quotient.md), and root's [binary action](body-primitive-binary-action.md): the actual map $\mathcal D=zE-xF$ from $N^P$ to $N^Q$ is a nonzero scalar multiple of the canonical hidden-binary quotient $\mathcal C_{c,s}\twoheadrightarrow\mathcal C_{c-1,s}$. The reverse action generally does not intertwine.
* [Restricted metric](body-primitive-metric.md): $\mathcal D_P^\dagger\mathcal D_P=\frac23c(c+1)(s+c+1)(s+c+2)I$, without claiming the ambient adjoint product preserves $P$.
* [Deeper body recursion](body-depth-commutator.md): $\ker C_j\cong\ker((j-2)^2C_{j-2}-H)$ for $2\le j\le c$, with the complete shifted spectrum.
* [Primitive conic model](depth-zero-primitive-conic.md): the whole depth-zero annihilator is $\mathbb C[X,Z,D]/(D^2+4(c+1)^2XZ,(X,Z,D)^{c+1})$, with explicit norms and critical Lefschetz lifts.
* [Lift coordinate](depth-zero-lift-coordinate.md), [artificial shifted first-factor injection](depth-zero-shifted-first-factor.md), and [actual normal curvature](depth-zero-normal-curvature.md) are complete. They are not an all-label actual injection theorem.

## Decisive Kronecker-family obstruction

The old open top-$\Xi$ mixed-pairing target is now closed negatively. Do not reopen it as an injection candidate.

* [Exact cycle reduction](cycle-pairing-reduction.md) has surjective $D$, $\dim\ker D=hb$, and the residual $(P_0,H_0;H_0^*,B)$.
* [CI lattice classification](ci-cross-lattice.md) and [full body cross kernel](body-cross-kernel.md) give
  $\dim\ker B=hc(s+1)(s+c+1)+\sum_{m=c}^{s+c}\kappa_m(h)$ for $h\ge s+c$, with complete periodic balanced defects.
* [Mixed-interface theorem](cycle-mixed-interface.md) proves all unequal-string cross kernels map only to balanced target quotients. For every top alternating $\Xi$ and actual third form $v$,
  $\dim\ker\Lambda^2\Omega\vert_{M_{s,2c}}\ge h(s+1)[(c-\frac12)s+c^2]>0$.
  The actual source lift is $(0,f,-g)$, so $P_0$ cannot repair it. This is a restricted-family obstruction, not a generic-net or RC counterexample.
* [Pencil shear](cycle-pencil-shear.md) removes every added top $xP+zQ$.
* Root's [Pfaffian formula](kronecker-extension-pfaffian.md) gives $\Xi=BSA^{\mathsf T}-ASB^{\mathsf T}$ with $S$ arbitrary symmetric, and signed Pfaffians $(p_h,-ySp_{h-1})$. For invertible $S$, the ideal is $(x,z)^{h-1}(x,z,y)$, with projective fat-point length $h(h-1)/2$ and an $h$-dimensional origin term in degree $h-1$.

The surviving full-net directions include bottom $y\Psi$ and off-diagonal $y\Gamma$. The actual [four-neighbor mixed-body action](ci-mixed-body.md), [full third-coefficient matrix](full-third-coefficient.md), and [correlated Gram model](compound-gram-pencil.md) are complete and frozen. On the unequal no-go subspace, the $\Gamma$ self-normal is identically zero, while the bottom $\Psi$ normal is exactly $\langle e,y^2(\Xi\otimes\Psi)e'\rangle$ because both old-lift correction terms vanish by the first-factor equation. All other old-kernel components and cross terms remain.

## Cubic batch

The [growing action floor](cubic-growing-action.md), [curl coefficient-rank bound](cubic-curl-coefficient-rank.md), [rank-two normal response](cubic-curl-response.md), [common-factor specialization](cubic-curl-linear-specialization.md), its [smaller-body bridge](cubic-curl-body-bridge.md), and [volume contraction](cubic-volume-contraction.md) are complete and frozen.

The actual odd endpoint action floor is now $p+\max\{4,2+\lfloor\sqrt{p-1}/48\rfloor\}$ for $p\ge7$. Fixed rank-two and rank-three curl sources have coefficient codimensions at least $2m+1$ and $2m+2$. The endpoint-size criterion is conditional, not a bound on endpoint dimension.

A dominating rank-two curl branch forces a smaller even exceptional coefficient component of codimension one or two, whose full cubic action has dimension at most two and whose degree-four action vanishes. No theorem excludes it.

On a dense full cubic chart, the exact volume-first contraction is
$\mathcal D=(-cI,-BB^{\mathsf T}/f;K(B),cI)$
on six body copies, with explicit cycle map and every incoming boundary. The same three actual $B_i$ appear in both blocks. No concentration claim follows merely from this model.

## Current ownership

* `/root/body_growth` continues physical antisymmetric lift and normal. New artificial-boundary result is being written: at shift $z=h-c$, a tensor-complex calculation on $\mathbb P^1\times\mathbb P^1$ makes all $c$ boundary roots lift antisymmetrically. It is not yet transported to the actual $z=0$ roots. Check final saved note before integration. The bare lift ansatz fails already at the label-two boundary and is not a kernel parameterization.
* `/root/pencil_geometry/higher_axial_schur/axial_depth_recursion` continues the actual Schur bridge. Its next target is an exact all-$J$ normalized $A/B$ recurrence and continued-fraction identity for $s=0$, using the new conic metric. It reports directly to root. No later Schur map is yet identified with a smaller body module.
* `/root/scalar_resonance_gap` finalized the no-go and CI mixed-body coefficients, and has been reactivated for the bottom-$\Psi$ restricted body rank. Root suggested checking whether deep plateau commutation forces its self-pairing on $|j|\ge2$ to vanish; this is only a candidate, not a theorem.
* `/root/compound_dimension` completed and froze the full third-coefficient and Gram notes, and is idle. Its exact normal simplifications above are proved only on the unequal no-go subspace. The actual bottom-normal rank is handed to the scalar branch.
* `/root/global_obstruction` continues actual cubic rank. New concrete target: at $B=(\beta,0,0)$ the degree-$p$ defect is the older odd endpoint $A$, and perturbing $B_2,B_3$ gives two quotient normal maps $A\to T/\beta A$. Injection is unproved. Parent owns volume model, children own exceptional component and common-factor body bridge.

## Execution convention

Only this unit and temporary locations are writable for this exploration. Do not read `AGENTS2.md`, modify `AGENTS.md`, or touch concurrent strong-ETH changes. Use `uv run` for Python. Do not substitute finite physical parameter ranks for the uniform theorem.

Stage and commit only completed unit files in natural batches. Check local references and whitespace; do not repeat unchanged proof calculations or start a review campaign. Concurrent repository commits from the other unit are expected; preserve them and synchronize when conflict-free. Keep the goal active unless Owner explicitly pauses again or the full objective is actually settled.
