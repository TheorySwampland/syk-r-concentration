# Generic injection on the complete first-depth label-two channel

Date: 2026-11-01. Status: complete uniform derivation, pending independent review. For every integer $h\ge3$, a generic relative recombination of the irreducible spin net is injective on the entire critical $M_{1,2}$ body channel. The theorem has no coefficient-rank or quadratic-shadow restriction. It does not establish full second-compound or RC exactness.

The [entry](../ENTRY.md) was reread in full. The proof uses the complete [matched spectrum](first-depth-spectrum.md), the actual normal coefficient calculated below, and the [quadrupole repair theorem](quadrupole-repair.md). No finite physical parameter instance or numerical exterior rank certificate is used.

## Actual nine-dimensional body channel

Put $n=2h$, $U=\operatorname{Sym}^{n}\mathbb C^2$, and retain the actual spin net

$$
\Omega_0=xF-yH-zE.
$$

The body channel is $M_{1,2}$, whose critical source and target are

$$
(M_{1,2})_1=S_1\otimes V_2,\qquad
(M_{1,2})_3,
\qquad
\dim(M_{1,2})_1=\dim(M_{1,2})_3=9.
$$

The source has no Cartan relation. The target is its actual quotient, and every calculation uses its Frobenius pairing, not a free target replacement.

For an invertible relative coefficient recombination $g$, write $\Omega_g=\Omega_0\circ g$. The theorem is

$$
\boxed{
\Lambda^2\Omega_g:
\Lambda^2U\otimes(M_{1,2})_1
\longrightarrow
\Lambda^2U^*\otimes(M_{1,2})_3
\text{ is injective for generic }g,\quad h\ge3.}
\tag{1}
$$

Since a relative witness is an actual ternary alternating net, (1) also gives a nonempty open in the full space of actual ternary nets.

The physical symplectic type of this channel is

$$
V_{\operatorname{Sp}_{2h+2}}(2^{h-2},1^2).
$$

All its multiplicities are restored throughout by tensoring. The theorem does not concern only selected highest body coefficients.

For reference, the full root-coordinate quadratic multiplication table, normalized by the actual isomorphism $y^2:(M_{1,2})_1\to(M_{1,2})_3$, is saved in [first-depth-body.json](first-depth-body.json). Its basis is

$$
xe^2,\ xef,\ xf^2,\ ye^2,\ yef,\ yf^2,\ ze^2,\ zef,\ zf^2.
$$

The [body implementation](first_depth_body.py) derives all six maps from the actual matrix inverse form; the $y^2$ Frobenius Gram determinant is $-729/8192$ in its stated normalization. The complementary [Cartesian operator formula](first-depth-body-operator.md) gives the same complete body multiplication without a coordinate table. Neither interface replaces the target quotient.

## Complete matched kernel

Write $R_T$ for total spin $T$ and $H=h(h+1)$. The complete matched-spectrum theorem proves that only odd total spin can occur in the kernel of $K_0=\Lambda^2\Omega_0$. Its possible irreducibles have highest multiplicity one and satisfy precisely one of

$$
\boxed{
\mathcal R_1:\ T(T+1)=2H,
\qquad
\mathcal R_2:\ T(T+1)=3H+6.}
\tag{2}
$$

For each equation there is at most one nonnegative $T$. The stable odd highest space has dimension five. All even-spin blocks and every representation boundary are already retained in the cited spectrum calculation.

The only upper-boundary roots are $n=4,T=3$ in the first family and $n=12,T=11$ in the second. The former lies outside $h\ge3$. The latter is the depth-one case of the [top-resonance normal theorem](top-resonance-pairing.md), and its full normal is already proved injective. Every other admissible root in (2) lies in the stable five-dimensional block.

This classification describes the entire matched kernel on $M_{1,2}$. No unclassified source is removed before the deformation.

## Actual axial normal coefficient

Take the literal axial family

$$
\Omega_\lambda=xF-\lambda yH-zE.
$$

Its compound derivative at $\lambda=1$ is

$$
\boxed{K'_{\mathrm{ax}}=-xyFH+2y^2HH+yzHE.}
\tag{3}
$$

Use the same matched Clebsch–Gordan highest basis as in the spectrum note:

$$
(J,L,c)=(T-2,2,0),(T,2,2),(T+2,2,4),(T,1,1),(T,0,0).
$$

Let $M(n,T)$ be the actual highest Frobenius matrix with each row divided by its nonzero auxiliary highest norm, as in that note. Let $M_{\mathrm{ax}}(n,T)$ be the matrix obtained by replacing the six compound terms by the three terms (3), using exactly the same source and target pairing. Its complete entries are saved in [first-depth-axial.json](first-depth-axial.json).

The exact cofactor scalar is

$$
D(n,T)=\operatorname{tr}\!\bigl(\operatorname{adj}M(n,T)\,M_{\mathrm{ax}}(n,T)\bigr).
\tag{4}
$$

The [normal implementation](first_depth_axial.py) computes (4) by Gaussian elimination over the dual-number extension of $\mathbb Q(n,T)$. Both parameters remain indeterminates, and every entry is an actual exterior-multiplication coefficient.

Write

$$
D(n,T)=\frac{\mathcal N(n,T)}{T^2(2T-1)(2T+1)}.
$$

Reduction of its numerator by the two exact resonance equations gives the following uniform identities:

$$
\boxed{
\begin{aligned}
\mathcal N\pmod{n^2+2n-2T(T+1)}
={}&191102976\,T^4(T-3)(T+1)^5\\
&{}\times(T+4)(2T+5)(T^2+T+4),
\end{aligned}}
\tag{5}
$$

and

$$
\boxed{
\begin{aligned}
\mathcal N\pmod{3n^2+6n+24-4T(T+1)}
={}&-18874368\,(T-3)^2(T-2)^2(T+1)\\
&{}\times(T+3)^2(T+4)^2(2T+5)\\
&{}\times(T^4+2T^3+25T^2+24T-72).
\end{aligned}}
\tag{6}
$$

Every stable physical resonance for $h\ge3$ has odd $T>3$. Thus every displayed factor is nonzero. In (6), the last polynomial is positive for $T\ge2$, since its value at two is $108$ and all its nonconstant coefficients are positive. The common denominator is also nonzero.

At a stable resonance the matched highest block has corank exactly one. Its adjugate therefore pairs precisely its right kernel with its left cokernel. The actual Frobenius symmetry identifies that left test with the Weyl translate of the same kernel highest vector. Hence (5)--(6) prove a nonzero self-projection of the **full cokernel normal**, rather than merely a nonzero unprojected response. The auxiliary row divisors are nonzero and independent of the deformation parameter, so they do not change this conclusion.

The boundary $n=12,T=11$ is not inferred from the stable five-dimensional formula. Its absent auxiliary summand must be deleted; its nonzero full-cokernel coefficient is supplied separately by the top-resonance theorem at $s=1$.

## From one coefficient to the complete kernel representation

The relative axial direction is a sum of a scalar and a weight-zero spin-two tensor. Its scalar part is proportional to the original net scaling, so its compound derivative vanishes on $\ker K_0$. Auxiliary coordinate-change tangents also vanish in the full kernel-to-cokernel normal.

For a multiplicity-one kernel representation $G\cong R_T$, the spin-two summand occurs once in $\operatorname{Hom}(G,G^*)$. Thus the nonzero self-projection established by (5) or (6) identifies the full relative spin-two normal family on $G$ with a nonzero scalar multiple of the standard quadrupole operator space. This is a consequence of an actual nonzero compound coefficient; it is not an assumed generic-matrix action.

The quadrupole repair theorem provides a nonsingular member for every integer $T\ge1$ except $T=3$. Its explicit family is

$$
3J_z^2-T(T+1)I+\frac{\epsilon}{2}(J_+^2+J_-^2).
\tag{7}
$$

If the axial term has zeros at weights $\pm m$, then $T(T+1)=3m^2$. Except at $T=3,m=2$, its exact two-step Schur coefficient is nonzero and there is no off-diagonal contribution at that order. This proves that the determinant of (7) is a nonzero polynomial in $\epsilon$.

Every current kernel spin has $T>3$, so the exception does not occur. On the second resonance family the axial quadrupole is already nonsingular: a zero would require

$$
m^2=H+2,
$$

which lies strictly between $h^2$ and $(h+1)^2$ for $h\ge2$. The first family may use the biaxial component in (7); both components are actual symmetric traceless relative coefficient recombinations.

## No cross-cancellation between the two kernel families

If both resonance families occur, let $T_2>T_1$ be their odd spins. They cannot coincide because the two equations in (2) would give $H+6=0$. Their difference is even. If it were two, subtraction in (2) would give

$$
4T_1+6=H+6,\qquad H=4T_1.
$$

Combining with $T_1(T_1+1)=2H$ gives $T_1=7$ and $H=28$, which is not $h(h+1)$ for an integer $h$. Therefore

$$
\boxed{|T_2-T_1|>2.}
\tag{8}
$$

An equivariant spin-two normal cannot connect these two representations, by Clebsch–Gordan. The scalar part is already zero. Thus the self-projections described above are the full normal blocks on the entire matched kernel, with no omitted cross term between them.

Choose one actual relative spin-two direction of the form (7) outside the finite union of determinant-zero sets for the at most two kernel representations. It makes the full first normal injective on $\ker K_0$. Tensoring with the complete symplectic multiplicity preserves that injection.

## Actual generic injection

Let $D$ be the actual relative-net direction just chosen and consider $\Omega_t=\Omega_0+tD$. In the complete compound source and target, split off an invertible block of $K_0$. Its exact Schur complement on the old kernel begins with $t\nu_D$. The first normal is injective on the whole old kernel, so this Schur complement has a nonzero full-column minor. The resulting determinant of the actual square compound matrix is therefore not the zero polynomial in $t$.

For generic complex $t$, the corresponding coefficient recombination remains invertible and the whole channel (1) is injective. This proves a nonempty relative-coefficient open, and hence a nonempty open of the full actual ternary-net parameter space, for every $h\ge3$.

The same parameter is used in every kernel block: first choose one $\epsilon$ for which all the at most two quadrupole determinants are nonzero, then use the single actual line $\Omega_t=\Omega_0+tD_\epsilon$. An invertible relative recombination preserves the height-three Pfaffian condition. The accepted first-factor rank open contains the matched point and therefore also holds for generic $t$ on this line. Intersecting these finitely many nonempty opens retains the proved full-column minor; no independently chosen direction is assigned to a repeated coefficient or to a different kernel summand.

Restoring the physical multiplicity, the result is

$$
\boxed{
\Lambda^2\Omega:
\Lambda^2U\otimes
\left[V_{\operatorname{Sp}_{2h+2}}(2^{h-2},1^2)
\otimes(M_{1,2})_1\right]
\hookrightarrow
\Lambda^2U^*\otimes
\left[V_{\operatorname{Sp}_{2h+2}}(2^{h-2},1^2)
\otimes(M_{1,2})_3\right]
}
\tag{9}
$$

on a nonempty actual-net open. No rank bound is imposed on the source tensor.

The range $h=2$ is deliberately excluded. There this body channel coincides with the known persistent relative-harmonic channel, and its complete generic injection is obstructed. For $h\ge3$ the persistent channel has a different body depth, so (9) does not contradict its retained kernel.

The theorem closes the entire first positive depth of label two. The generic raw coefficient-rank floor of four is already proved separately; the remaining full kernels in higher body depths, eta-cohomology corrections, higher compounds, and the all-dimension RC proposition remain separate.
