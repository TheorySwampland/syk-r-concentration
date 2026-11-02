# Depth-zero all-label handoff

Date: 2026-11-01. Status: this batch is frozen at Owner's weekly-quota stop. The actual lift parity and surviving-root gap are proved uniformly. Generic all-label injection and RC remain unresolved.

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

## Exact remaining obligation

Prove that the retained scalar $\langle\tau X^\vee,VWX\rangle$ is nonzero at every selected crossed root. Equivalently, prove nonvanishing of the explicit finite scalar recurrence in the lift note. The source inverse, actual self-spin projection, full cokernel, physical boundary normalization, parity selection, and inter-root coupling have all been fixed; the scalar nonvanishing itself remains open.

A successful uniform nonvanishing proof would combine with the gap and quadrupole theorem to give one actual spin-two direction repairing the entire matched kernel at each $(h,c)$. It would then establish generic injection on every full depth-zero channel. That implication is conditional here.

The [bare polarization-coordinate obstruction](depth-zero-howe-lift.md) is retained to prevent reuse of an incorrect shortcut. Its exact exchange symmetry and source injection do not make that bare family a model of the product kernel. Likewise simple roots of the compression do not alone establish a nonzero actual normal.

No finite physical-parameter rank computation was performed in this batch. All branch files are frozen; no symbolic command process remains live. The parent controls the repository commit and the requested goal pause.
