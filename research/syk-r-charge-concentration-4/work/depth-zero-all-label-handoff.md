# Depth-zero all-label handoff

Updated 2026-11-15. Status: **the all-label depth-zero injection target is now closed**, pending independent review. The [actual Ward identity and skew-insertion theorem](depth-zero-all-label-injection.md) prove that the weighted correction is zero and give the nonzero complete self-normal for every $c\ge2$, $h\ge2c-1$. The [physical assembly](depth-zero-body-pruning.md) removes the entire $s=0$ boundary from the raw-kernel budget. Positive-depth channels and RC remain unresolved. The sections below preserve the earlier proof chain and identify the obligation that has now been discharged.

## Completed matched theorem

For every $c\ge2$ and $h\ge2c-1$, the full depth-zero $M_{0,2c}$ crossed polynomial is the characteristic polynomial of the real symmetric Casimir compression $J_c$. Its roots $\lambda_j$ are simple, with reflection signs $\varepsilon_j=(-1)^{c-j}$.

The [actual lift-parity theorem](depth-zero-lift-parity.md) proves that a crossed constituent with $\lambda_j=T(T+1)$ lifts to auxiliary exchange sign

$$
\sigma=-(-1)^T\varepsilon_j.
$$

Thus the ordinary second compound retains exactly $\varepsilon_j=(-1)^T$. The proof uses the complete [boundary lift](depth-zero-boundary-lift.md), [fixed formal highest family](depth-zero-formal-highest.md), and [universal formal crossing](depth-zero-formal-crossing.md). It does not continuously vary finite-dimensional representation labels.

The [root-gap theorem](depth-zero-root-gap.md) identifies these surviving spins with the zeros of

$$
\langle h,0;h,c+1\mid T,c+1\rangle
$$

and proves that distinct zeros differ by at least three. Consequently every actual spin-two normal between distinct surviving constituents vanishes. Every surviving spin is at least $c+2\ge4$, so the spin-three quadrupole exception is absent. All physical symplectic multiplicities are retained by tensoring these whole-channel statements with their complete multiplicity spaces.

## Completed actual normal reduction

The [exact lift recurrence](depth-zero-lift-recursion.md) gives every coefficient of the unique actual critical lift, a complete nonzero product-cokernel row, and an explicit finite recurrence for the actual axial normal. Its divisors are independent of $T$, so representation boundaries do not introduce an unstated singular normalization.

The formal grid's second band is

$$
-i(h+\zeta+d-i+1).
$$

The missing $+1$ in an earlier draft was corrected in the formal-family note, the copied parity formula, and the actual lift recurrence. The rank proofs remain valid.

The [invariant normal formula](depth-zero-formal-normal.md) gives

$$
\kappa_c(h,T)
=\frac{6\langle\tau X^\vee,VWX\rangle}
{T(2T-1)(T+1)(2T+3)},
$$

where $V=\Omega_A+\Omega_B+(c+1)D$ and $W=U_A\Omega_B+U_B\Omega_A$, with $U_a=\mathbf J_a\cdot\mathbf J_{\rm tot}$. The [axial projector](depth-zero-axial-projector.md) gives the equivalent ordered chart calculation. The [curvature identity](depth-zero-normal-curvature.md) retains the actual anisotropic RLL defect and the symmetric-fusion leakage; neither is silently replaced by a derivative of the matched polynomial.

The [one-site Gram calculation](depth-zero-one-site-gram.md) also proves the exact positive scalar

$$
\Gamma_c(h)=(c!)^2\frac{d}{dH}
\prod_{r=0}^{c}[H-r(r+1)]>0,
\qquad H=h(h+1).
$$

This is a normalization result. It does not give a sign for the internal vector contraction or the critical-lift repair in the self-normal.

The final [CG normal reduction](depth-zero-cg-normal.md) records the exact kernel identity $WX=(T(T+1)/2-U_{\rm body})(\Omega_A+\Omega_B)X$ and the corresponding retained normal expression. It leaves the same scalar nonvanishing gap.

## The former obligation and its closure

The earlier obligation was nonvanishing of $\langle\tau X^\vee,VWX\rangle$ at every selected crossed root, with the actual critical lift and full cokernel. The [normal split](depth-zero-normal-split.md) reduces it to $t\gamma_c(h)+2(c+1)\delta$. The new [crossed skew insertion](depth-zero-skew-insertion.md) proves $\delta=0$ exactly, and $\gamma_c(h)>0$. This discharges that obligation without replacing the actual normal by a compression derivative.

The [whole-channel theorem](depth-zero-all-label-injection.md) combines this nonvanishing with the gap and quadrupole theorem to give one actual relative direction repairing the entire matched kernel. At fixed $h$, one relative recombination works simultaneously for every physical depth-zero label $c\ge2$, with every symplectic multiplicity retained. The previously accepted $c=1$ injection is intersected with these full-net opens in the physical assembly.

The [bare polarization-coordinate obstruction](depth-zero-howe-lift.md) is retained to prevent reuse of an incorrect shortcut. Its exact exchange symmetry and source injection do not make that bare family a model of the product kernel. Likewise simple roots of the compression do not alone establish a nonzero actual normal.

No finite physical-parameter rank computation was used. The earlier quota pause is historical. Further generic depth-zero closure work is unnecessary without concrete new evidence of an error; the remaining physical channels have positive depth.
