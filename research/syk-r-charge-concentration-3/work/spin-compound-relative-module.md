# Relative spin compound module and a persistent critical kernel

Date: 2026-10-28. Status: the actual torsion sequence, relative scalar Tor calculation, and injected critical second-compound classes below are proved. The remaining compound channels and incidence action are not classified. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full. Let $h\ge2$, $q=2h+1$, $r=h+1$, $U=\operatorname{Sym}^{2h}H$, and $S=\operatorname{Sym}(\operatorname{Sym}^2H)$. Keep the body forms B fixed. For any $g\in\operatorname{GL}(S_1)$, put $\Omega_g=\rho_h(gX)$, let $P_g$ be its signed submaximal Pfaffian vector, and write $A_g=S/(P_g)$ and $Q_g=\operatorname{coker}\Lambda^2\Omega_g$.

All shifts below are standard S shifts; a shift by one is physical exterior degree two. The subscript g denotes the relative coefficient change, not an independent replacement of matrix entries.

## Uniform critical obstruction

Let $Q_B$ be the nondegenerate dual quadratic defining the body harmonics, and let $Q_g^{\rm sc}$ be the dual quadratic for the scalar ideal $(P_g)$. Write

$$
\mathscr H_g=
\ker\!\left(Q_B(\partial):S_{h+1}\to S_{h-1}\right)
\cap
\ker\!\left(Q_g^{\rm sc}(\partial):S_{h+1}\to S_{h-1}\right).
\tag{1}
$$

Then there is an actual injection

$$
\boxed{
V_{\operatorname{Sp}(E)}(1,1)\otimes\mathscr H_g
\ \hookrightarrow\
\operatorname{Tor}_1^S(Q_g,\Lambda W)_{q+3},
\qquad W=E_{2r}\otimes H\oplus\mathbb Cz.}
\tag{2}
$$

Every class in (2) lies outside the canonical Pfaffian image in the ordinary second-compound kernel. Moreover

$$
\boxed{
\dim\mathscr H_g=
\begin{cases}
2h+3,&Q_g^{\rm sc}\text{ is proportional to }Q_B,\\
4,&Q_g^{\rm sc}\text{ is not proportional to }Q_B.
\end{cases}}
\tag{3}
$$

Thus every invertible relative change, including generic axial and full GL3 changes, retains a noncanonical critical kernel. In the nonconformal case its certified dimension is $4h(2h+3)$, since $\dim V_{\operatorname{Sp}(2h+2)}(1,1)=h(2h+3)$. Equation (2) is a lower bound on the full compound Tor, not an exhaustion of its other body channels.

## The actual finite-length torsion

The frozen [ordinary-compound resolution](spin-compound-cokernel.md), transported by g, is

$$
0\longrightarrow S(-2h-2)
\xrightarrow{P_g}S(-h-2)\otimes U
\xrightarrow{P_g\wedge-}S(-2)\otimes\Lambda^2U
\xrightarrow{\Lambda^2\Omega_g}S\otimes\Lambda^2U^*
\longrightarrow Q_g\longrightarrow0.
\tag{4}
$$

Its finite-length torsion is

$$
\boxed{H^0_{\mathfrak m}(Q_g)=A_g(-1),\qquad
1\longmapsto[\Omega_g].}
\tag{5}
$$

In particular this is a physical shift of two, not standard S shift two.

Here is a grading check and an actual generator proof. Dualizing (4) gives
$\operatorname{Ext}^3_S(Q_g,S)=A_g(2h+2)$.
Graded [local duality](https://stacks.math.columbia.edu/tag/0A81), with canonical module $S(-3)$, identifies the dual of $H^0_{\mathfrak m}(Q_g)$ with $A_g(2h-1)$. The scalar algebra has socle degree $2h-2$, hence its graded dual is $A_g(2h-2)$, proving the abstract shift in (5).

At every nonzero coefficient point, $\Omega_g$ has rank $2h$ and belongs to $\Lambda^2\operatorname{im}\Omega_g^\#$, so its class in the compound cokernel is zero there. Its polynomial class is nonzero in S degree one, since the presentation relations start in degree two. It therefore spans the one-dimensional lowest torsion degree in (5), and generates the whole torsion module.

The embedding also has literal polynomial lifts. Differentiate the universal Pfaffians with respect to the skew entries before restricting to the g-plane, and define

$$
\alpha_i=\nabla_\Omega P_i\big|_{\Omega_g}\in
S_{h-1}\otimes\Lambda^2U.
$$

With compatible Pfaffian/volume signs,

$$
\boxed{\Lambda^2\Omega_g^\#\,\alpha_i=P_{g,i}\Omega_g.}
\tag{6}
$$

This can be proved on the dense rank-$2h$ locus by a symplectic splitting: the Pfaffian of the nondegenerate block differentiates to its inverse bivector times its Pfaffian, while the other gradients contain the kernel line and are killed by the exterior square. Equivariance gives the identity on that locus, and polynomial continuation gives (6) everywhere. Thus the actual class $[\Omega_g]$ is annihilated by the actual ideal $(P_g)$.

## The torsion-free part retains the higher factor

Contraction by $P_g$ defines an actual degree-zero map from $Q_g$ into

$$
N_g=\ker\!\left[P_g^T:S(h)\otimes U^*\to S(2h)\right].
$$

This module has the length-one resolution

$$
0\longrightarrow S(-1)\xrightarrow{P_g}
S(h-1)\otimes U\xrightarrow{\Omega_g}N_g\longrightarrow0.
\tag{7}
$$

The full sequence is

$$
\boxed{
0\longrightarrow A_g(-1)
\xrightarrow{[\Omega_g]}Q_g
\xrightarrow{\iota_{P_g}}N_g
\longrightarrow M_{1,g}(h-1)
\longrightarrow0.}
\tag{8}
$$

The image of contraction is the first Koszul-boundary module for $P_g$, shifted by $2h$. Its quotient in $N_g$ is the first Koszul homology with that shift.

For a direct identification of the right quotient, let $DP_g$ be the universal Pfaffian derivative restricted to the plane. Differentiating $\Omega_gP_g=0$ gives
$\Omega_gDP_g=-\iota_{P_g}$.
Euler's identity gives $DP_g(\Omega_g)=hP_g$, so the kernel $SP_g$ of $\Omega_g$ already lies in the image of $DP_g$. The right quotient is therefore the cokernel of the actual first presentation $DP_g$ of $M_{1,g}$ from the [higher-factor construction](spin-compound-factor.md), with precisely the shift in (8). The contraction kernel is (5), because it is supported at the origin and its image is torsion-free.

Thus the rank-$2h$ module $Q_g$ is not merely its scalar torsion. The missing saturation quotient is the genuine higher factor $M_{1,g}$. All maps in (8) use the same $\Omega_g,P_g$.

## Relative scalar Tor at its first critical degree

The scalar degree-h ideal piece is

$$
(P_g)_h=\ker Q_g^{\rm sc}(\partial)|_{S_h}.
$$

The [full body resolution](spin-body-tor.md), with the [body grading](spin-body-decomposition.md), shows that at physical degree $2r=2h+2$, the only possible first-Tor body type is $(a,b)=(0,2)$, namely $V_{\operatorname{Sp}(E)}(1,1)$. This remains true for every relative g: the degree argument uses only the initial ideal degree h, not a matched diagonal Sp4 action. In every other channel the scalar quotient has not yet changed the relevant exact free piece.

For this channel the bottom generator is $\operatorname{Sym}^2H$ in physical degree two, and the first relation is the Cartan polarization

$$
\mathcal H_{h+1}(Q_B)\longrightarrow S_h\otimes\operatorname{Sym}^2H,
\qquad F\longmapsto\nabla F.
\tag{9}
$$

It becomes a cycle over $A_g$ precisely when every derivative of F lies in $(P_g)_h$. Since constant-coefficient Laplacians commute with derivatives, this means
$\partial_a Q_g^{\rm sc}(\partial)F=0$
for every a. The latter polynomial has degree $h-1\ge1$, so it must vanish. Therefore

$$
\boxed{
\operatorname{Tor}_1^S(A_g,\Lambda W)_{2r}
=V_{\operatorname{Sp}(E)}(1,1)\otimes\mathscr H_g.}
\tag{10}
$$

The spectator adds no class here because the body first Tor vanishes below $2r$ by the same degree argument. No later body resolution term can enter degree $2r$.

If the two quadratics are proportional, (1) is the ordinary harmonic space of dimension $2h+3$. Otherwise they are relatively prime nondegenerate quadratics in three variables, hence a regular sequence. Apolar duality identifies the dimension of (1) with the degree-$h+1$ Hilbert function of their complete intersection. For every degree $d\ge2$ that function is

$$
\binom{d+2}{2}-2\binom d2+\binom{d-2}{2}=4,
$$

with the usual zero convention for a negative graded piece. This proves (3), including nontransverse intersections of the two conics.

For a generic relative change, the four modes can be taken as the $(h+1)$st powers of the four common null directions of the two dual quadratics. In an axial nonconformal normalization, the common equations can be written as $y_0^2=0$ and $y_+y_-=0$ in dual variables. The inverse-system modes in S are then $x_+^{h+1},x_-^{h+1},x_0x_+^h,x_0x_-^h$. Neither case uses matched Sp4 tensor multiplicities.

## Literal injected second-compound cycles

Fix a vector in the primitive Sp(E) type $(1,1)$ and write its three bottom body generators as $\xi_a$ in the actual $\operatorname{Sym}^2H$ multiplicity. For $F\in\mathscr H_g$, express the polarized derivatives uniquely in the Pfaffian basis:

$$
\partial_aF=\sum_i c_{ia}P_{g,i},\qquad
\beta_i(F)=\sum_a c_{ia}\xi_a.
$$

The body Cartan relation (9) says

$$
\sum_iP_{g,i}(B)\beta_i(F)=0.
$$

Using (6), define the actual compound source

$$
\boxed{
\mathcal C_F=\sum_i\alpha_i(B)\,\beta_i(F)
\in\Lambda^2U\otimes\Lambda^{2h}Z.}
\tag{11}
$$

Then

$$
\Lambda^2\Omega_g(B)\mathcal C_F
=\Omega_g(B)\sum_iP_{g,i}(B)\beta_i(F)=0.
$$

The map in (11) is injective on the full primitive type tensored with $\mathscr H_g$. The body degree-$2h$ piece in this channel is freely
$S_{h-1}\otimes\operatorname{Sym}^2H$:
its first relation occurs only at S degree h. Also the constant-coefficient gradient map
$(c_i)\mapsto\sum_i c_i\alpha_i$
is injective. If its value were zero, contracting with $\Omega_g$ and using Euler's identity would give $h\sum_i c_iP_{g,i}=0$; the Pfaffians are a basis of the scalar harmonic ideal piece, so all coefficients vanish. This proves injection uniformly for every invertible g, without a moving-kernel genericity assumption.

At total physical degree $q+3=2h+4$, the incoming canonical term in (4) has body degree zero. Its Sp(E) type is trivial, so it cannot bound the nontrivial $(1,1)$ cycles (11). This proves the actual Tor injection (2), with all canonical kernel vectors retained.

The extra exterior spectator is a direct S-module summand and cannot remove these cycles. The full kernel in other body channels and the action of a subsequent incidence or eta differential remain separate questions. No conclusion about RC follows solely from (2).

No finite model instance, numerical exterior rank, independent re-review, RESULT edit, or commit was used.
