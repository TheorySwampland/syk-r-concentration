# Closure of the odd spectator trace class

Date: 2026-10-28. Status: the complete spectator noncanonical-next source vanishes on the stated common generic relative open. The inhomogeneous trace class is retained and then eliminated. Independent review pending. This is a consequence of frozen inputs, not a new audit or a positivity assertion.

The unit entry was reread in full. The new point is the exact degree of the spectator next scalar Tor. It lies below the already-proved scalar second-Tor threshold, so an additional augmented norm is unnecessary.

## The retained actual trace condition

Put $h\ge2$, $r=h+1$, $q=2h+1$, and $W=Z\oplus\mathbb Cz$ with $\dim Z=4r$. Let $A_g=S/(P_g)$ be the actual relative scalar quotient and let $\Omega_g$ act through the fixed body forms. Retain the spaces and maps of [the conormal comparison](relative-quadric-conormal-comparison.md):

$$
\mathcal V=
\operatorname{Tor}_2^S(A_g,\Lambda W)_{4r}\otimes U,
\qquad
\theta:\mathcal V\to\mathcal C,
\qquad
\iota:\mathcal P_n\to\mathcal C,\quad
\chi\mapsto[\chi I_U],
\quad n=2h+2.
\tag{1}
$$

The whole noncanonical-next source is the actual intersection

$$
\left\{([Y],\chi):
\theta[Y]=\iota\chi,\quad
[\operatorname{tr}Y+2\chi]=0
\text{ in }(A_g\otimes\Lambda W)_n\right\}.
\tag{2}
$$

All scalar canonical boundaries in [Y] and all incoming gradient boundaries remain as in that exact comparison. The second condition in (2) is not discarded.

## The decisive spectator degree

Because the three S generators act inside $\Lambda Z$ and the spectator z has physical degree one,

$$
\Lambda W=\Lambda Z\oplus z\Lambda Z
$$

is a direct decomposition of actual graded S-modules. Consequently

$$
\boxed{
\mathcal V_z
=z\,\operatorname{Tor}_2^S(A_g,\Lambda Z)_{4r-1}\otimes U.}
\tag{3}
$$

The subscript on the right is $4r-1$, not $4r$. The frozen [scalar/body tensor-Kostant theorem, equation (22)](spin-body-tor.md) gives

$$
\operatorname{Tor}_2^S(A_{\mathrm{id}},\Lambda Z)_D=0
\qquad(D<4r).
\tag{4}
$$

In particular the group on the right of (3) vanishes at the matched point.

This is also the degree of the already-established first-order map
$\Omega:U\otimes\Lambda^{q}Z\to U\otimes\Lambda^{q+2}Z$
whose kernel is only its Pfaffian image. It is not a new assertion about the more difficult next even body degree.

## Openness for the same relative coefficients

For each fixed h, all graded dimensions of $A_g$ are constant as g varies in $\operatorname{GL}_3$: the modules are related by the actual invertible coordinate transport. Keep $\Lambda Z$ fixed.

Use the diagonal S-bimodule Koszul complex for
$A_g\otimes\Lambda Z$ in total physical degree $4r-1$. Its terms are finite vector bundles of constant rank, and its differentials are the same coefficient-dependent difference actions used in the [derived tensor bridge](spin-body-derived-tensor.md). No compatible diagonal $\operatorname{Sp}_4$ action is needed away from the matched point.

Homology vanishing is open for this finite complex. Explicitly, the adjacent differential ranks have their maximal compatible sum at the matched point by (4); both ranks remain at least those values on a neighborhood, and their sum cannot exceed the middle dimension because the maps still compose to zero. Hence the second homology remains zero there.

Intersect this nonempty open with the actual first-factor, conormal-comparison, and scalar-Tor opens already retained in the preceding notes. These have the stated matched witnesses or established common relative intersections. Therefore

$$
\boxed{\mathcal V_z=0}
\tag{5}
$$

on a nonempty common Zariski-open set of relative changes, uniformly for every $h\ge2$. This argument does not assert (5) for every invertible real relative change.

## The scalar class and its unique lift both vanish

The exact conormal sequence is

$$
0\to\mathcal H_{2,z}\to\mathcal V_z
\xrightarrow{\theta_z}\mathcal C_z
\xrightarrow{\zeta_z}\mathcal H_{1,z}\to0.
\tag{6}
$$

Thus (5) gives $\mathcal H_{2,z}=0$ and makes $\zeta_z$ an isomorphism. The [fixed-truncation conductor theorem](conormal-truncation-conductor.md) proves that the literal scalar-matrix map $\iota_z$ is injective, with all conormal boundaries retained. The actual identity from the conormal comparison is

$$
\kappa_z=h\,\zeta_z\iota_z.
\tag{7}
$$

Consequently $\kappa_z$ is injective as well. Equivalently, in the explicit intersection (2), $[Y]=0$ by (5), and then
$\theta_z[Y]=\iota_z\chi$
forces the literal field $\chi=0$. Its trace condition is therefore zero as a class, not removed by an unproved positivity or choice of representative.

This proves

$$
\boxed{\mathcal T_{{\rm alt},z}=0.}
\tag{8}
$$

The pure-factor vanishing alone would not have proved (8). The additional inputs are the scalar-next degree (3), its matched vanishing and actual relative openness, and the retained scalar-matrix injectivity. They eliminate both terms of the inhomogeneous comparison.

In representatives, a zero scalar Tor class Y is an allowed canonical boundary, and the unique accompanying conormal lift changes by exactly the established incoming gradient boundary. Thus no unquotiented source class is left hidden by setting $[Y]=0$.

The frozen canonical-next description has no spectator contribution: its body types $0$ and $(1,1)$ occur in the even sector. Hence (8) also gives, on the same common relative open,

$$
\boxed{
\ker\left(
\Lambda^2\Omega_g:
\Lambda^2U\otimes z\Lambda^{2r-3}Z
\longrightarrow
\Lambda^2U^*\otimes z\Lambda^{2r+1}Z
\right)=0.}
\tag{9}
$$

The canonical second-compound incoming source has body degree zero and therefore no spectator component, so (9) is literal injectivity in this sector.

## Transfer to the actual general-net open

The same scalar-gap openness can be intersected with the established generic framed-net conditions; it is not necessary that all conditions hold at the same special spin point.

The framed space of ternary skew-matrix nets is irreducible. Restrict to its nonempty open where the scalar Pfaffian quotient has the accepted compressed/pure graded dimensions, the product map giving $I_\Phi^2=\mathfrak m^{2h}$ is invertible, and the actual first-factor and conormal complexes have their stated grades. These conditions have spin witnesses. On this open the finite scalar/body Koszul terms again have constant graded dimensions, so the matched spin scalar gap supplies a nonempty open with $\mathcal V_z=0$.

The fixed-truncation scalar-matrix injection is net-independent once the actual conormal comparison applies; see [the conductor proof](conormal-truncation-conductor.md). The newly established generic-net jet test supplies another nonempty actual open in [the primitive jet theorem](spin-net-primitive-jet.md). All these nonempty opens intersect in the same irreducible framed-net space. On that intersection the argument (6)–(8) applies with the actual net coefficients unchanged.

This transfer asserts generic closure of the spectator trace class under those exact hypotheses. It does not assert closure for every real net or for a net where the compressed/pure or comparison hypotheses fail.

The even noncanonical-next intersection remains the unresolved full-body part. No new apolar norm, finite instance, numerical rank calculation, independent proof review, RESULT edit, or commit was used.
