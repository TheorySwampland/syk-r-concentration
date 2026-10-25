# Carrier exclusion and compatible kernel

Date: 2026-10-25. Author: Lacia.

Status: uniform analytical progress, awaiting independent review. The exact RC proposition remains neither proved nor refuted. This batch extends secondary exclusion from Lagrangian support to ordinary carriers of proportional dimension, proves quadratic secondary closure under endpoint nullity at most two, and extends seed-annihilator rigidity through excess $q-2$. It also isolates the actual mixed and fixed-column kernel problems while ruling out several proposed shortcuts. No complete RC range is added.

The [unit entry](../ENTRY.md) was reread in full. The preceding [spectral continuation](continuation-20261025-spectral.md), committed at `46a5954`, supplies the starting state. No finite exterior instance, enumeration, or numerical rank certificate is used.

## Ordinary carrier

Write $q=2p+5$, $N=3q-3=2n$, $n=3p+6$, and $k=q-4$. For an even multiplier $H\in\Lambda^{q-5}W$ whose middle map is invertible, let

$$
\mathcal K_{H,\eta}
=\ker(\eta H^{-1}\eta:\Lambda^kW\longrightarrow\Lambda^{2q+1}W).
$$

The [ordinary carrier theorem](ordinary-carrier-secondary-exclusion.md) proves that, for every odd $q\ge15$, one nonempty open of full actual pairs $(H,\eta)$ satisfies

$$
\boxed{
0\ne c\in\mathcal K_{H,\eta}
\quad\Longrightarrow\quad
\dim\operatorname{supp}(c)>N/2.
}
$$

Every symplectic rank of the carrier is included. The proof first uses a fixed power $H_0=X^p$. A coisotropic carrier lies in the closure of every symplectic-group orbit of carriers of its dimension. Proper coefficient incidence then transfers the coisotropic bound to every ordinary carrier. The relevant source family is projective and independent of $X$, which permits promotion to a full-pair open without a moving-$X$ union.

More generally, for $0\le r\le p-1$, put

$$
b_{p,r}=\binom{n-r}{2p+5},\quad
a_{p,r}=\binom{n+r}{2p+1},\quad
t_{p,r}=n^2-r^2,
$$

$$
R_{p,r}=\binom{2p+5+r}{p-1}\binom{2p+1-r}{p-1-r}.
$$

The sufficient inequalities are $b_{p,r}>t_{p,r}$ and $R_{p,r}>a_{p,r}-1+t_{p,r}$. They exclude every source on an $(n+r)$-plane. The [proportional estimate](proportional-carrier-secondary-exclusion.md) proves these inequalities at $r=\lfloor p/2\rfloor$ for every sufficiently large $p$, giving

$$
\boxed{
\dim\operatorname{supp}(c)\ge\lfloor7N/12\rfloor.
}
$$

On the same nonempty full-pair open, every ordinary $n$-plane $U$ satisfies

$$
\boxed{
\mathcal K_{H,\eta}\cap
\bigl((U)^{k-\lfloor p/6\rfloor}\cap\Lambda^kW\bigr)=0.
}
$$

The second statement also constrains sources with full ordinary support. Its entropy threshold differs from the carrier threshold, since it counts a larger family of sources. The eventual first degree is not evaluated.

The separate [two-Lagrangian theorem](two-lagrangian-source-exclusion.md) excludes every actual source in $\Lambda^kV_1+\Lambda^kV_2$, simultaneously over all Lagrangian pairs, for odd $q\ge31$ at $H_0=X^p$. Its degeneration retains the complete limiting source space inside the first filtration thickening. This statement does not include border sums and has not been promoted to full $H$.

## Rank-two defect

The [rank-two polynomial theorem](balanced-kernel-rank-two-defect.md) supplies a dimension bound independent of the number of variables. If $K\subset S\otimes A$ is saturated, $K_0=K_1=0$, and $T\subset K_2$ has generic polynomial rank at most two, then

$$
\boxed{\dim T\le5.}
$$

The bound is sharp even for kernels of linear matrices. The proof saturates the fraction-field span of $T$ to a reflexive rank-two module $F$. Its determinant has degree between two and four, and a primitive quadratic section gives

$$
0\longrightarrow S(-2)\longrightarrow F
\longrightarrow I(2-c)\longrightarrow0,
\qquad 2\le c\le4,
$$

where $I=S$ or $I$ is unmixed of height two. In the only remaining case, $I_1=0$ forces $\dim I_2\le4$. The proof uses the classification of unmixed height-two ideals of multiplicity two and an explicit linkage calculation at multiplicity three.

For balanced $\gamma$ on $V$ of dimension $3q-2$, fix $x$ and set $\eta=\gamma\bmod x$,

$$
F_\eta=H_\eta/(\Lambda(V/\mathbb Cx)\,H_\eta^{q-1}),
\qquad G_\eta=F_\eta^q.
$$

Let $d_x$ be the generic degree-$(q-2)$ nullity of $\gamma$ on two-plane quotients through $x$. The orthogonal quadratic kernel embeds $G_\eta^*$ into a quadratic polynomial space of generic rank at most $d_x$. Thus, for every odd $q\ge7$,

$$
\boxed{
d_x\le2\ \Longrightarrow\ \dim G_\eta\le5
\ \Longrightarrow\ F_\eta^j=0\ (j>q)
\ \Longrightarrow\ R^{q+3}=0.
}
$$

The last two steps use the previous small-defect theorem and $(R^{q+3})^*\cong F_\eta^{2q-6}$. The injective curvature map therefore removes the quadratic secondary prolongation. A surviving quadratic obstruction requires $d_x\ge3$, or $d_x\ge4$ when the endpoint alternating matrix has even size. The needed generic bound on $d_x$ remains unproved, and higher prolongations remain separate.

Without an endpoint hypothesis, the [residual shadow theorem](secondary-residual-shadow-rank.md) improves the necessary generator bound for the critical residual piece. For odd $q\ge15$,

$$
\boxed{
F_\eta^{2q-6}\ne0
\quad\Longrightarrow\quad
\dim G_\eta\ge
\left\lceil\frac{\sqrt{8q^2+64q+49}-17}{2}\right\rceil
=\sqrt2\,q+O(1).
}
$$

The new ingredient realizes the relevant cyclic shadow dimensions as literal products $aH_\eta^q$; it does not assume that cohomology embeds into the exterior algebra. Exact exterior shadow bounds then apply. Iterating only these scalar inequalities does not improve their first-step bound in the stated range. Further progress requires the actual simultaneous primitive relations.

## Growing seed rigidity

At the even seed $N=3q+1$, put

$$
S=\binom{3q}{q-1},\qquad C_q=\binom{(5q-1)/2}{2q+1}.
$$

Under the explicit eventual inequality

$$
2q^2+q-2\le10^{-9}
\min\left\{\frac{S}{192q},\frac{2C_q}{q-1}\right\},
$$

the [growing-annihilator theorem](seed-growing-annihilator-rigidity-20261025.md) proves

$$
\boxed{
R_\beta\ne0\quad\Longrightarrow\quad
\dim\operatorname{Ann}(a)^q\ge S+q-1
\quad\text{for every }0\ne a\in\mathcal R_\beta.
}
$$

Here $\mathcal R_\beta$ is the raw common-radical space, including incoming boundaries. The theorem holds on the full primitive coefficient open without assuming that the primitive derivative vanishes. An annihilator of dimension at most $S+q-2$ forces an actual vector factor, and the established affine factor locus then forces the common radical to vanish.

The [growing shadow chart](seed-growing-shadow-chart-20261025.md) produces an actual graph over an arbitrary subspace of codimension at most $q-3$. The new [division theorem](seed-small-codimension-division-20261025.md) works over projective space: generic-vector division descends to a morphism between exterior powers of the tautological quotient bundle, and the codimension-two extension property gives one fixed vector factor. It avoids assumptions about integrality of arbitrary Grassmannian linear sections. Its isolated endpoint counterexample has too much curvature to satisfy the seed hypotheses.

Consequently, the existence of even one line quotient with

$$
\dim H_{\beta\bmod z}^{q}\le q-3
$$

would close the common-radical problem under this threshold. Such a quotient witness is not established. Vanishing for the full multiplier family also does not yet give joint injectivity for two multipliers.

## Fixed-column compatibility

Fix a symplectic-power multiplier $D$ on the balanced odd base. The [quadratic infinity kernel](20261025-quadratic-infinity-kernel.md) gives an exact description without a minimal-corank hypothesis:

$$
\boxed{G_D^*\cong\mathcal Z_2/(\tau S_1D).}
$$

The space $\mathcal Z_2$ consists of quadratic kernels of the actual homogeneous matrix $T_h=\beta_hD^{-1}\beta_h$, with two explicit divisibility conditions on the support hyperplane. These conditions retain the polynomial primitive and cycle correction; an arbitrary quadratic kernel is insufficient.

At that hyperplane, the [corank-two alignment theorem](20261025-corank-two-primitive-alignment.md) proves generic boundary alignment for the degenerate symplectic power and identifies the actual special-fiber radical. In its notation, the radical dimension is

$$
\binom{3q-5}{q}-\binom{3q-5}{q-2}
-\binom{3q-3}{q-3}+1.
$$

The first normal form is a primitive alternating pairing restricted to this radical. Its maximal-rank assertion remains an actual quadratic coefficient problem.

Conditional on generic corank one, the [Pfaffian comparison](20261025-pfaffian-infinity-comparison.md) determines the contribution at infinity exactly:

$$
\boxed{
\Delta_\omega=\Delta_T+(\tau_q+\zeta)H_\infty,
\qquad
G_D^*\cong H^0(\mathcal O(\zeta-d)),
\qquad \zeta\in\{0,1,2\},
}
$$

where

$$
\tau_q=\binom{3q-3}{q}
\frac{q^2-3q-2}{8(q-1)(2q-1)},
$$

and $d$ is the primitive homogeneous degree of the reduced secondary kernel. The previously large affine degree gap is therefore absorbed at infinity. It does not contradict the existence of a kernel. Under this corank hypothesis, only $d\le\zeta\le2$ can contribute to $G_D$. Neither the corank hypothesis nor exclusion of these low-degree kernels is proved.

Independently, the [mixed primitive theorem](20261025-generic-fixed-column-mixed-curvature.md) reduces the remaining column incidence. For a relation $\sum_i\bar F_i\otimes c_i$ in the actual projected product space, write

$$
F_ib=\gamma P_b(F_i),\qquad
Da+\sum_iF_ic_i=\gamma h.
$$

Then

$$
\Psi_{D,b}=P_b(D)a+\sum_iP_b(F_i)c_i+bh
\in\operatorname{Ann}(\gamma)^{2q-2}
$$

is a well-defined literal form, independent of all representative choices. Its rank bounds the codimension of the coefficient image of every rank stratum. After shrinking the generic coefficient open, $\Psi_{D,b}=0$ simultaneously for every surviving $b\in K_D$. The sufficient projected-relation bound $9\rho(b)$ now needs to be proved only on this locus of vanishing mixed curvature; that estimate remains open.

## Mixed coefficient kernel

For the universal secondary quotient $\mathcal Q$, the [even-polarization theorem](secondary-even-polarization-width.md) identifies the exact fixed-$\eta$-degree module. Put $k=q-5$, $U=\Lambda^kW$, $S_H=\operatorname{Sym}(U^*)$, and $D=\dim U$. If $\mathsf A_b=H_\eta^{b,q+1}$ and $\mathsf B_b=H_\eta^{b,2q-4}$ denote universal $\eta$-cohomology, then

$$
\boxed{
\mathcal Q_{\bullet,b}
=\ker\left[S_H\otimes\mathsf A_b
\xrightarrow{H\wedge-}S_H(1)\otimes\mathsf B_b\right].
}
$$

Its rank $\rho_b$ gives

$$
\dim\mathcal Q_{a,b}
=\frac{\rho_b}{(D-1)!}a^{D-1}+O(a^{D-2}).
$$

Thus a bound $O(a^{D-2})$ along an unbounded sequence, for each fixed $b$, would force complete secondary vanishing. The distinguished-vertex deletion is an exact two-column mapping cone whose ordinary residual links have sizes independent of $a$. The central polarization is surjective throughout the allowed width, and its kernel has the desired lower growth order. However, endpoint cokernels persist within the width bound, starting at width $q-2$ for $a>(q-1)(q-3)/3$. Their induced $\eta$-compatibility is essential.

The [mixed Fischer analysis](mixed-fischer-schur-quasimode.md) gives the exact coupled Laplacian and a Schur-complement kernel criterion. For every fixed $b\ge1$, it also constructs actual coherent quasimodes proving

$$
\lambda_{\min}(\Delta_{a,b}),\ \lambda_{\min}(S_{a,b})
\le\frac{\Gamma_{q,b}}{a+1}.
$$

There is no uniform positive spectral gap as $a$ grows. For sufficiently large fixed $b$, a second construction on actual $\eta$-cohomology rules out a positive linear-in-$a$ lower bound even after compression. These are approximate kernels, not secondary homology classes. They leave algebraic injectivity and the Hilbert-growth target open.

## Structural limit and next direction

The [thick Lagrangian cone](thick-lagrangian-dual-rank-cone.md) shows that severe actual even-source dual-Gram rank cannot supply the needed source classification by itself. For $q=2p+5\ge41$, an entire linear family has rank less than $\dim\mathcal A/16$. Generic members have full carrier in every forced representative, maximal Lefschetz height, exponentially large border sum length, and intrinsic Lagrangian thickness

$$
p-\lceil3\sqrt{p+2}\rceil.
$$

The common-coefficient radical and repair equations are not imposed by this construction. It obstructs deductions from Gram rank alone and gives no generic secondary counterexample.

Likewise, the [endpoint body theorem](alternating-endpoint-body-obstruction.md) excludes a broad class of proposed rank witnesses. A coefficient built from one symplectic body form and an arbitrary odd carrier of dimension at most $q+2$ has a large forced endpoint kernel. Even-factor specializations have additional obstructions. The exact Schur reduction produces a smaller actual alternating quadratic matrix, whose generic rank remains unknown.

The next high-value targets are therefore the actual compatible maps: the mixed coefficient kernel or its leading Hilbert coefficient; the projected column-relation rank on $\Psi=0$; and the endpoint bound $d_x\le2$ or a sufficient small seed-quotient witness. The ordinary carrier theorem supplies strong restrictions on a hypothetical secondary source, but the thick low-rank cone prevents replacing these compatible equations by a source-only classification. None of these remaining obligations has been discharged for the original all-$q$, all-$N$ proposition.
