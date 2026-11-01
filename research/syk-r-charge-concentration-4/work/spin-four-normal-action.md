# The actual spin-four normal and its surviving quotient

Date: 2026-11-01. Status: complete uniform derivations of an explicit one-parameter spin-four witness, its injective scalar-prolongation normal and determinant order, and an exact six-mode survivor family for the highest spin-four direction. Generic scalar/body-Tor vanishing was already established in the predecessor unit; no new generic vanishing range is claimed. The full ordinary-compound normal remains governed by a specified connecting quotient. No full rank-three exclusion, full compound injection, or RC conclusion is claimed.

The [entry](../ENTRY.md) was reread in full. The [actual transverse normal](spin-net-normal-space.md), [persistent harmonic rank bound](anisotropic-spin.md), and accepted predecessor Pfaffian/body identities are starting points. The two new calculations are recorded in [the normal pairing and inverse-form calculation](spin-four-pairing.md) and [the explicit Pfaffian variation](spin-four-pfaffian-variation.md). No finite physical instance or numerical rank certificate was used.

The accepted [generic first-primitive Tor theorem](../../syk-r-charge-concentration-3/work/spin-net-primitive-jet.md) already proves generic scalar/body-Tor vanishing for every $h\ge3$ by a null-conic inverse-form witness and an open-set intersection. The contribution here is its realization along a specified actual affine net line through the matched spin point, with an injective first normal and exact leading minor order $t^{2h+3}$, together with the full-compound quotient that still remains.

## A genuine transverse witness removes the scalar/body Tor

Put $q=2h+1$, $h\ge3$, $U=\operatorname{Sym}^{2h}\mathbb C^2$, and $S=\mathbb C[x_1,x_2,x_3]$. In Cartesian matched coordinates let $J_1,J_2,J_3$ be the skew-adjoint spin generators, and take the actual alternating net

$$
\boxed{\Omega_t=\sum_{i=1}^3x_i(J_i+tJ_i^3).}
\tag{1}
$$

Every odd power $J_i^3$ remains skew-adjoint. Its tangent is a genuine spin-four normal modulo auxiliary congruence and an irrelevant scalar inclusion tangent.

Let $P_t$ be the Pfaffian vector, and work on its nonempty height-three open. Write $A_t=S/(P_t)$. The complete scalar/body first Tor at the first relevant degree is

$$
\operatorname{Tor}_1^S(A_t,\Lambda W)_{2h+2},
\qquad W=E_{2h+2}\otimes\mathbb C^2\oplus\mathbb Cz.
$$

The accepted body-resolution degree argument confines this Tor to the full symplectic type $V_{\operatorname{Sp}_{2h+2}}(1,1)$. It uses only the initial Pfaffian generator degree $h$, so it continues to apply to actual nets near the spin point. The spectator contributes no class in this degree.

The multiplicity calculation is the literal map

$$
p_t:\operatorname{span}(P_{t,1},\ldots,P_{t,2h+1})\otimes V_2
\longrightarrow
\mathcal M_h:=
\frac{S_h\otimes V_2}{\nabla\mathcal H_{h+1}},
\tag{2}
$$

where $\mathcal H_j$ denotes the fixed body harmonic polynomials of degree $j$. Its kernel is the actual scalar/body-Tor multiplicity. At $t=0$, it is $\mathcal H_{h+1}$, while the image is the nondegenerate matched sum of spins $h$ and $h-1$.

The [spin-four calculation](spin-four-pairing.md#actual-net-normal-and-scalar-inverse-form-tangent) identifies the actual net normal with the scalar inverse-form tangent. For (1), its nonzero spin-four component corresponds to

$$
H_4=x_1^4+x_2^4+x_3^4-\frac35Q^2,\qquad Q=x_1^2+x_2^2+x_3^2.
\tag{3}
$$

The resulting first normal of (2), in its actual cokernel
$\mathcal A_{(1,1)}\cong Q S_{h-2}\otimes V_2$, has the exact kernel criterion

$$
\chi_{H_4}(F)=0
\quad\Longleftrightarrow\quad
(\partial_iH_4)(\partial)F=0\quad(i=1,2,3),
\qquad F\in\mathcal H_{h+1}.
\tag{4}
$$

Since $F$ is harmonic, (4) is equivalent to $\partial_i^3F=0$ for every $i$. The apolar algebra

$$
S/(Q,x_1^3,x_2^3,x_3^3)
$$

vanishes in every degree at least four, by the fixed three-variable calculation in the cited note. Therefore the first normal of $p_t$ is injective for every $h\ge3$.

Split the source and target of $p_0$ into its kernel, image, and complements. The invertible old image block persists, and its Schur complement has leading term $t\chi_{H_4}$. An injective leading coefficient gives a nonzero full-source minor of $p_t$. Consequently

$$
\boxed{
\operatorname{Tor}_1^S(A_t,\Lambda W)_{2h+2}=0
\quad\text{on a nonempty actual-net open, for every }h\ge3.}
\tag{5}
$$

All symplectic multiplicities are retained in (5). The same conclusion for the current range $h\ge4$ also has the independent explicit coefficient-family derivation

$$
\Omega_{s,t}=xF-(1+s)yH-zE+t(xE^3-zF^3)
$$

in [the Pfaffian variation note](spin-four-pfaffian-variation.md). Those are two constructive derivations within the exploration, not an independent review.

Thus the scalar/body Tor that persists under every relative $\operatorname{GL}_3$ recombination is removed by the explicit transverse actual line (1), refining the already accepted generic vanishing theorem with a concrete normal mechanism. Equation (5) concerns that specified Tor and does not exhaust the ordinary second-compound kernel.

## The full normal retains a further actual quotient

Let $K=\Lambda^2\Omega_0$, let $\alpha_i=\nabla_\Omega P_i$ be the full ambient Pfaffian gradients, and let a matched persistent source be

$$
X_F=\sum_i\alpha_i\beta_i(F),\qquad
\sum_iP_i\beta_i(F)=0.
$$

For any actual net direction $D$, differentiate $K\alpha_i=P_i\Omega_0$. This gives the exact full-cokernel formula

$$
\boxed{
\nu_D(X_F)=[\Omega_0\chi_D(F)]\in\operatorname{coker}K,
\qquad
\chi_D(F)=\sum_i\dot P_i\beta_i(F).}
\tag{6}
$$

The Pfaffian-gradient correction has been removed only by an actual image of $K$. No coefficient is replaced independently.

The same body Frobenius pairing gives, for every actual raw kernel vector $Y$,

$$
\langle Y,\nu_D(X_F)\rangle
=\int_Z(c_{\Omega_0}Y)\chi_D(F).
\tag{7}
$$

In particular every persistent source has $c_{\Omega_0}X_F=0$, so the first-normal pairing between two persistent sources is identically zero for every direction $D$. A nonzero full normal must be detected by traceful remaining kernel vectors; testing the persistent square block alone cannot prove it.

The accepted torsion extension identifies the exact further quotient:

$$
\boxed{
\mathcal A/\operatorname{im}\delta
\hookrightarrow\operatorname{coker}K,
\qquad[\chi]\longmapsto[\Omega_0\chi],}
\tag{8}
$$

where $\mathcal A=(S/(P)\otimes_S\Lambda Z)_{2h+2}$ and $\delta$ is the actual higher-factor connecting map, with formula and boundaries retained in [the pairing calculation](spin-four-pairing.md#the-exact-connecting-quotient). Therefore the full-normal injectivity sought for (1) would require

$$
\chi_D(\mathcal H_{h+1})\cap\operatorname{im}\delta=0.
\tag{9}
$$

Equation (5) does not prove (9). Likewise, injectivity of the new columns of (2) does not prove nondegeneracy of their body Frobenius Gram form. Neither the traceful noncanonical kernel nor the higher-factor connecting term has been discarded.

## The highest transverse direction retains six exact modes

The single highest normal

$$
\Omega_t=x(F+tE^3)-yH-zE
\tag{10}
$$

has a different exact behavior. It cannot eliminate the whole matched harmonic family, even when every higher perturbation term is retained.

Use spin weights, so the highest spin-four direction has weight $4$. Put $L=h+1$. The old coefficient space of linear body tuples is

$$
U\otimes V_2=R_{h+1}\oplus R_h\oplus R_{h-1},
$$

where $R_j$ denotes spin $j$. Its first summand is the kernel of $p_0$ in (2). The actual middle body target is

$$
\mathcal M_h=(S_h\otimes V_2)/R_{h+1};
$$

its largest spin is $h$, and its weight-$h$ space is the one-dimensional highest line of $R_h$, contained in $\operatorname{im}p_0$.

Write $p_t=\sum_{k\ge0}t^kp^{(k)}$ using the actual Pfaffians of (10). Equivariance of the polynomial Pfaffian construction gives

$$
p^{(k)}:\text{weight }m\longmapsto\text{weight }m+4k.
\tag{11}
$$

This is a statement about the coefficients at the matched point and the covariant parameter; it does not assume Borel invariance of a fixed nonzero deformed net.

Let $W_6\subset R_{h+1}$ be the six highest weight lines, of weights $h-4,h-3,\ldots,h+1$. For a vector $\beta_0$ in any of the top five lines, every $p^{(k)}\beta_0$ with $k\ge1$ has weight above $h$, hence is zero in the actual body target. Thus $p_t\beta_0=0$ identically.

For the remaining weight $m=h-4$, only $p^{(1)}\beta_0$ can be nonzero, and it lies in the unique target weight-$h$ line. Choose $\beta_1$ in the highest line of the source $R_h$ so that

$$
p_0\beta_1=-p^{(1)}\beta_0.
$$

Every $p^{(k)}\beta_1$ with $k\ge1$ again has weight above $h$. Hence the full polynomial identity is

$$
\boxed{p_t(\beta_0+t\beta_1)=0.}
\tag{12}
$$

No correction after the first is required. The corrected tuple is independent of the top-five tuples because its projection to the old $R_{h+1}$ is the original sixth vector.

Let $\alpha_{t,i}$ be the actual ambient Pfaffian gradients of (10). Equations (12) and $K_t\alpha_{t,i}=P_{t,i}\Omega_t$ give literal raw cycles

$$
X_{\beta_0}(t)=\sum_i\alpha_{t,i}\bigl(\beta_{0,i}+t\beta_{1,i}\bigr).
\tag{13}
$$

At $t=0$ they are the six independent matched harmonic sources. Thus they remain independent on a nonempty parameter open. In fact the diagonal torus identifies all nonzero parameter values in (10), with $t$ rescaled by its nonzero spin-four character, and preserves the six-line source filtration. Therefore no exceptional nonzero parameter can lose this rank: its entire orbit would be bad, and the closed bad-rank locus would then contain $t=0$.

Consequently, for every $h\ge3$ and every parameter in this family, the full kernel contains an injected subspace

$$
\boxed{
V_{\operatorname{Sp}_{2h+2}}(1,1)\otimes W_6(t),
\qquad
\dim W_6(t)=6.}
\tag{14}
$$

The source channel is free in degree $h-1$, so no source relation or multiplicity is lost in this construction. The Pfaffian independence and height-three conditions likewise hold throughout this line by their openness at zero and the same torus rescaling.

This also proves that the full first normal of the highest direction is not injective on the matched persistent representation. These modes are not themselves low-rank obstructions: the [rank theorem](anisotropic-spin.md) gives coefficient rank at least $h$ at zero, and the projective closed incidence for rank at most $h-1$, together with the same torus argument, retains that lower bound on the entire six-mode subspace along (10).

## Remaining use of the normal action

The cubic-symmetric direction (1) gives a uniform improvement of the scalar/body-Tor part of the actual compound problem. The highest direction (10) supplies a precise limitation and exact lifts, rather than an omitted higher-order remainder. These findings concern complete specified subspaces and retain every symplectic multiplicity.

The next full-compound obligation is the intersection (9), or a bound on the remaining corrected-factor kernel adequate for eta incidence. For a rank-three locus, source corrections must additionally lie in the determinantal tangent $K_a\otimes B+A\otimes S_a$ described in [the normal-space note](spin-net-normal-space.md); the full cokernel alone does not impose that restriction. No generic rank-three source has been removed by (5) without that further argument.
