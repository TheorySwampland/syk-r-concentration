# Clebsch–Gordan node and the remaining self-normal

Date: 2026-11-01. Status: the actual kernel reduction and fused resolvent below are proved. The final self-normal sign remains unresolved. This is the frozen handoff at Owner's quota stop.

The [entry](../ENTRY.md) was reread in full. No fixed-label table or numerical rank computation was used.

## Actual nodal datum

For $M=c+1$, a surviving root satisfies $f_T=\langle h,0;h,M\mid T,M\rangle=0$. The [root-gap recurrence](depth-zero-root-gap.md) gives

$$
\boxed{a_Tf_{T+1}=-a_{T-1}f_{T-1}\ne0.}
\tag{1}
$$

This nonzero boundary datum is exact. Its identification with an actual axial normal or boundary Wronskian is not proved.

## Reduction on the complete critical lift

Use the notation of [the invariant normal](depth-zero-formal-normal.md): $t=T(T+1)$,

$$
L=\Omega_A+\Omega_B,\quad V=L+(c+1)D,
\quad W=U_A\Omega_B+U_B\Omega_A,
\quad U_{\mathrm b}=\mathbf J_{\mathrm b}\cdot\mathbf J.
$$

For an actual critical kernel vector $X$, the exact embedding $\Omega_BX=Y_Av_T$ couples auxiliary $A$ and the complete middle body to spin $h$. The external auxiliary $B$ also has spin $h$, so

$$
U_B\Omega_BX=\frac t2\Omega_BX,
\qquad U_A\Omega_AX=\frac t2\Omega_AX.
$$

Since $U_A+U_B+U_{\mathrm b}=t$, this proves

$$
\boxed{WX=\left(\frac t2-U_{\mathrm b}\right)LX.}
\tag{2}
$$

Thus, for the complete cokernel row $\ell$, the actual projected axial normal is

$$
\boxed{
\ell K'_{\mathrm{ax},T}X
=\frac{2}{(T+1)(2T+3)}
\ell[L+(c+1)D]\left(\frac t2-U_{\mathrm b}\right)LX.
}
\tag{3}
$$

The scalar transfer $D$ commutes with $U_{\mathrm b}$. Every factor in (2)–(3) acts on its actual body level; no bare source ansatz replaces the critical lift.

## Positive ordinary resolvent

Put $j=c/2$, $H=h(h+1)$ and $\mathcal F_c(H)=\prod_{r=0}^{c}[H-r(r+1)]$. The accepted [fused eigenvalues](depth-zero-fused-spectrum.md) simplify exactly to

$$
r_i r'_i=(-1)^c
\frac{\mathcal F_c(H)}{(h-i)(h+c+1-i)}.
$$

Their denominator is the coupled Casimir minus $j(j+1)$. Consequently the full quantized next-kernel embedding obeys

$$
\boxed{
R_c^{t_A}R_c=(-1)^c\mathcal F_c(H)
\bigl(\mathcal C_{A,j}-j(j+1)\bigr)^{-1}.
}
\tag{4}
$$

Every denominator is positive for $h\ge2c-1$. Its trace gives the positive ordinary embedding Gram scalar $\Gamma_c(h)=(c!)^2\mathcal F_c'(H)$, with normalization and telescope recorded in [depth-zero-one-site-gram.md](depth-zero-one-site-gram.md). This does not make the crossed two-site pairing positive.

## Remaining gap

The complete critical coefficients are supplied by [the actual lift recursion](depth-zero-lift-recursion.md), and the complete projected normal by [the axial grid](depth-zero-axial-projector.md). What remains is a uniform nonzero evaluation of (3), or a proved identification with a definite energy using (1). The two terms in [the curvature identity](depth-zero-normal-curvature.md) and its RLL defect cannot be dropped. Neither a simple compression root nor the positive ordinary Gram scalar proves $\kappa_c(h,T)\ne0$.

All work on this branch stopped after saving this record. No generic all-label injection or RC completion is claimed.
