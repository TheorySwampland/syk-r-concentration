# The first actual fourth-label normal map

Date: 2026-10-28. Status: the actual source, first normal compression, valid standard-channel test, and its uniform coefficient-rank bound below are proved. No injective compression on the entire remaining even source has been proved.

The unit [entry](../ENTRY.md) was reread in full. Inputs are the [canonical-next source theorem](spin-net-canonical-source.md), [spectator trace closure](spin-compound-spectator-trace.md), [canonical eta exclusion](pfaffian-canonical-second-eta.md), and [strong cubic-primitive theorem](pfaffian-second-primitive.md). The even conductor and its actual incoming equivalence remain in the companion source analysis; this note does not replace that source by a chosen splitting.

## The source at a generic ternary net

Let q=2h+1 be odd and at least nine. Put

$$
W=Z\oplus\mathbb Cz,\qquad
\dim W=2q+3,\qquad
\dim Z=2q+2.
$$

Let L be the fixed actual three-space of body two-forms. Choose an actual framed ternary skew net Omega_0 with entries in L, and a full generic eta, on the common opens of the input theorems. Set

$$
M=H_\eta(W),\qquad
A=\Lambda^2U\otimes M^{q-1},\qquad
B=\Lambda^2U^*\otimes M^{q+3},
$$

$$
Q_0a=\Omega_0a\Omega_0,\qquad
K_0=\ker(Q_0:A\to B),\qquad
C_0=\operatorname{coker}(Q_0:A\to B).
\tag{1}
$$

These are the actual eta-cohomological source and cokernel.

There is no incoming eta boundary in source degree q−1. The strong cubic-primitive theorem therefore identifies K_0 with literal tuples satisfying

$$
\boxed{\eta a=0,\qquad Q_0a=0.}
\tag{2}
$$

The generic spectator theorem makes the odd-spectator raw compound source zero. Thus every a in K_0 is a tuple in Lambda to the q−1 of Z, with no spectator factor.

The canonical-next raw source is P wedge U on the generic net open, and its eta-closed part is zero. Consequently K_0 maps injectively to the quotient of the even raw kernel by that canonical subspace. This is not a splitting of the raw kernel. A quotient class belongs to K_0 only if it has an actual eta-closed representative, and that representative is then unique. An eligible scalar Tor or conductor class is not by itself a vector of K_0.

The actual remaining representatives can be obtained from the [conductor description](conormal-truncation-conductor.md) and [even normal form](even-conductor-jet-factorization.md), retaining the trace-zero condition and the incoming body equivalence. All normal maps below act on those literal eta-closed ordinary-compound representatives.

## The first normal compression and its eta repair

Take an actual two-form xi outside L and a constant scalar alternating matrix D. Set

$$
\Omega(t)=\Omega_0+tD\xi.
$$

Then

$$
Q(t)=Q_0+tQ_1+t^2Q_2,
$$

with

$$
\boxed{
Q_1a=\xi(Da\Omega_0+\Omega_0aD),
\qquad
Q_2a=\xi^2DaD.
}
\tag{3}
$$

For fixed eta the first normal map is exactly

$$
\boxed{
\nu_{D,\xi}:K_0\longrightarrow C_0,
\qquad
a\longmapsto[Q_1a].
}
\tag{4}
$$

The target expression is an eta cycle because a is one. The cokernel in (4) is the actual quotient

$$
C_0=
\frac{\ker(\eta:\Lambda^2U^*\otimes\Lambda^{q+3}W
\to\Lambda^2U^*\otimes\Lambda^{2q+3}W)}
{\eta(\Lambda^2U^*\otimes\Lambda^3W)
+Q_0\ker(\eta:\Lambda^2U\otimes\Lambda^{q-1}W
\to\Lambda^2U\otimes\Lambda^{2q-1}W)}.
\tag{5}
$$

In particular, the Q_0 image in (5) uses eta-cycle sources.

A first-order continuation of a_0 in K_0 exists if and only if there is an actual correction a_1 such that

$$
\boxed{
\eta a_1=0,\qquad
Q_0a_1+Q_1a_0=\eta\gamma_1,
\qquad\deg_W\gamma_1=3.
}
\tag{6}
$$

Equivalently, nu of a_0 is zero. Generic eta multiplication is injective on cubic forms, so the primitive gamma_1 is unique once Q_0a_1 is specified. The strong primitive theorem at the ternary point does not set gamma_1 to zero in (6): the new term Q_1a_0 need not lie in the L-squared image.

The strong primitive theorem does show that the two denominator summands in (5) have zero intersection as literal subspaces. Nevertheless, replacing Q_0 of eta cycles by the whole raw image would change the lifting condition. A raw primitive for Q_1a_0 does not automatically have an eta-closed source.

## Passing to actual normal directions

Choose Omega_0 also in the maximal-rank open of the full framed ternary-net family for this fixed generic eta. No value of that rank is assumed. The kernel and cokernel then form vector bundles locally on this open.

For a tangent direction with every entry in L, a local section of the kernel bundle extends a_0. Differentiating it shows that the compressed derivative is zero. Therefore the compression factors through the actual normal coefficient space

$$
\mathcal N=
\Lambda^2U^*\otimes(\Lambda^2W/L).
\tag{7}
$$

This statement uses the full framed ternary-net open, not just a relative three-by-three coordinate orbit. Thus changing xi by an element of L does not change (4) at that generic net point.

For a general normal tensor delta Omega equal to a sum of D_alpha xi_alpha, the map nu is the corresponding sum of (4). A single fourth-label deformation D xi is a decomposable normal tensor. It is a proper subfamily of all independent normal entries, and these two parameter spaces must not be identified.

## The exact dual pairing

Frobenius duality identifies the dual of C_0 with

$$
C_0^*\cong
\ker\left[
Q_0:\Lambda^2U\otimes M^q
\to\Lambda^2U^*\otimes M^{q+4}
\right].
\tag{8}
$$

Use the pairing

$$
\langle b,y\rangle
=\frac12\operatorname{top}_W
\operatorname{tr}(b^{\mathsf T}y)
$$

on alternating matrices. For an actual dual kernel b, cyclic trace and transpose give

$$
\boxed{
\langle b,\nu_{D,\xi}(a)\rangle
=
\operatorname{top}_W
\left[
\xi\,\operatorname{tr}
\bigl(b^{\mathsf T}D(a\Omega_0)\bigr)
\right].
}
\tag{9}
$$

The two derivative terms give equal contributions to the half-trace pairing. Every matrix entry except b has even exterior degree, so moving those entries past b introduces no exterior sign.

Formula (9) is an actual compressed matrix element. An arbitrary raw dual kernel that is not eta-closed cannot be substituted for b.

## A retained standard-channel dual family

Let P1 be the actual standard body bottom

$$
P1=P_r^-\subset\Lambda^qZ
$$

used in the strong cubic-primitive theorem. Every product of two forms in L kills P1. Define

$$
R_\eta=P1\cap\ker(\eta\wedge-).
\tag{10}
$$

Then

$$
\Lambda^2U\otimes R_\eta\subset C_0^*
\tag{11}
$$

through their actual cohomology classes. This is a valid dual family for every actual net with entries in L.

The strong cubic detector identifies the transpose of

$$
\rho_\eta:P1\longrightarrow\Lambda^{2q}W,\qquad r\longmapsto\eta r
$$

with the injective map from Lambda cubed W to P1 dual. Hence, on the stated generic eta open,

$$
\boxed{\rho_\eta\text{ is onto},\qquad
\operatorname{codim}_{P1}R_\eta=\binom{2q+3}{3}.}
\tag{12}
$$

Thus imposing eta-closedness removes a definite finite-codimension space of raw test vectors. It is not legitimate to replace R_eta by P1 merely because the latter is an ambient dual kernel.

## An exact spectator-normal test

Take a spectator normal direction

$$
\delta\Omega=zvD,\qquad v\in Z.
$$

It always lies outside L. Since z squared is zero, its entire compound family is the linear pencil

$$
Q(t)=Q_0+tQ_1.
\tag{13}
$$

Higher source-lifting obstructions may still occur; linearity of the matrix pencil does not make every first-order continuation exact to all orders. The separate [corrected higher-compatibility note](pfaffian-mixed-higher-compatibility.md) retains the repeated transfer terms and their source-kernel ambiguities.

For a in K_0 and r in R_eta, put T=a Omega_0. Both a and Omega_0 have no spectator. Define the ordinary auxiliary matrix

$$
S_{a,r,v}
=\operatorname{top}_Z\bigl(v\,T\,r\bigr).
\tag{14}
$$

Its entries are scalar coefficients; the form inside has degree 2q+2, the top degree of Z. Evaluating nu against all auxiliary alternating matrices times r gives exactly the matrix

$$
\boxed{D S_{a,r,v}+S_{a,r,v}^{\mathsf T}D.}
\tag{15}
$$

Indeed, before taking the Z-top coefficient, the derivative times r is
D(T r)+(T r) transpose D. The spectator z supplies the missing W-top factor.

The scalar congruence map in (15) has zero common kernel in its matrix argument:

$$
DS+S^{\mathsf T}D=0\text{ for all alternating }D
\quad\Longrightarrow\quad S=0
\qquad(q\ge3).
\tag{16}
$$

For an elementary D supported on i,j, entries with a third column kill every off-diagonal entry of S. The i,j entry then says S_ii+S_jj=0. Three distinct indices force every diagonal entry to vanish.

As v ranges over Z, top multiplication by v separates forms in Lambda to the 2q+1 of Z. Consequently the common kernel of these actual dual tests is exactly

$$
\boxed{
\left\{
a\in K_0:
(a\Omega_0)r=0\text{ for every }r\in R_\eta
\right\}.
}
\tag{17}
$$

If a is outside (17), at least one genuine spectator normal has nonzero compressed action on it.

Equation (17) is the common kernel of this explicit test family, not necessarily the whole normal compression. Other actual dual kernels in (8) may detect vectors that lie in (17).

There is a concrete raw blind subspace. If every entry of a is a multiple of L, then every entry of a Omega_0 is in L squared. Since L squared kills P1, such a satisfies

$$
(a\Omega_0)P1=0.
$$

Consequently the test kernel (17) contains

$$
K_0\cap
\bigl(\Lambda^2U\otimes L\Lambda^{q-3}Z\bigr).
$$

No nonzero vector in this intersection is asserted to exist. But its absence has not been proved either, and the raw standard-channel test cannot detect it. Restricting further to R_eta can only enlarge the blind source. Thus this dual family cannot be silently treated as covering every remaining even body channel.

## A uniform normal coefficient-rank bound

There is a quantitative improvement to (16). For every nonzero scalar matrix S of size q,

$$
\boxed{
\operatorname{rank}
\left[D\longmapsto DS+S^{\mathsf T}D\right]
\ge q-2.
}
\tag{18}
$$

If S is a nonzero scalar matrix, the rank is binomial q choose two. If S is not scalar, its projective conjugacy-orbit closure contains a rank-one off-diagonal matrix. To see this directly, first conjugate a nonscalar diagonal matrix by an elementary unipotent if necessary to create an off-diagonal entry. A generic diagonal one-parameter conjugation, followed by projective scaling, isolates a single off-diagonal entry. The congruence-map rank is unchanged by conjugation and can only decrease in that limit.

For S equal to e_1 e_2 transpose, write v=D e_1. The output is v e_2 transpose minus e_2 v transpose. The vector v ranges over the hyperplane with first coordinate zero, and the kernel of this last wedge map is the line through e_2. Its rank is q−2. This proves (18).

Let

$$
\mathcal N_z=\Lambda^2U^*\otimes zZ
$$

be the full space of independent spectator normal entries. For fixed a, consider its actual coefficient-evaluation map

$$
\mathrm{ev}_a:\mathcal N_z\longrightarrow C_0,\qquad
\delta\Omega\longmapsto\nu_{\delta\Omega}(a).
$$

Every direction in N_z, including a sum of decomposable directions, still has zero quadratic term in (3), because each of its actual entries contains z.

If a is outside (17), choose r,v with S in (14) nonzero. Restricting the normal parameter to z v D and composing with the valid r-dual tests gives (15). Therefore

$$
\boxed{\operatorname{rank}\mathrm{ev}_a\ge q-2
\qquad\text{for every }a\text{ outside (17)}.}
\tag{19}
$$

This is a rank bound for actual exterior normal coefficients. No arbitrary operator family has been substituted for those coefficients.

One concrete conditional consequence follows. If the test kernel (17) is zero and

$$
\dim K_0\le q-2,
\tag{20}
$$

then a generic normal tensor in N_z gives an injective compression K_0 to C_0. Indeed, over the projective source the evaluation rank in (19) is greater than its dimension, so the incidence of normal tensors killing a nonzero source projects to a proper subset of N_z.

No bound (20), nor the required vanishing of (17), is currently proved for the remaining even source. The consequence is an explicit sufficient criterion, not a completed fourth-label witness.

## The exact eta correction in the test kernel

The loss from P1 to R_eta can be stated without an undefined quotient. Define the actual linear map

$$
T_a:P1\longrightarrow
\operatorname{Mat}(U)\otimes\Lambda^{2q+1}Z,
\qquad
r\longmapsto(a\Omega_0)r.
$$

By (12), condition (17) is equivalent to the existence of a unique linear map S_a such that

$$
\boxed{T_a=S_a\circ\rho_\eta.}
\tag{21}
$$

Thus a source invisible to the retained tests need not annihilate the full raw standard channel. Its products may factor through the actual eta image of that channel. Equation (21) is the eta-cokernel correction that is lost by replacing R_eta with P1.

The stronger raw annihilator statements for the body primitive channel do not remove this correction. Nor does the condition eta a equal to zero automatically make S_a zero: the products in (21) already lie near the top exterior degree, where multiplying them again by eta supplies no additional condition.

## What first normal rank proves about the full family

Let k equal the dimension of K_0, and let r_0 be the rank of Q_0.

* If one actual normal tensor delta Omega has compression of rank d, the nearby family has rank at least r_0+d and hence kernel dimension at most k−d on a nonempty open along that direction.
* If that compression is injective, its rank is k, so the actual family has zero kernel at some nearby coefficient point. This gives a genuine nonzero maximal minor and a nonempty generic injectivity open in the full independent-entry family.
* If the compression merely has positive rank, only a strict decrease of corank has been proved. It does not establish full injection.
* If the family of compressions has zero common kernel, the stacked map from K_0 to the tensor product of C_0 with the normal parameter dual is injective. This does not imply that one evaluated compression is injective. A linear space of singular odd alternating matrices already has zero common kernel without an injective member.
* A witness using a sum of independent normal tensors proves a full-family result. It does not by itself give a witness of the restricted decomposable form D xi with one common fourth label.

For completeness, the rank statement follows by choosing source and target complements to K_0 and the image of Q_0. The invertible rank-r_0 block persists. Its complementary Schur block has first term t times the compression. A nonzero d-minor of that first term yields a nonzero coefficient of order t to the d in a larger minor, proving the rank gain. If d=k, that is a full source-rank minor.

Eta is fixed during this argument. On its generic rank open, the relevant eta kernels and quotients form finite vector bundles, so a genuine injective coefficient point also produces a nonempty open in the joint Omega and eta parameter space. The strong primitive condition itself is not asserted to persist under arbitrary normal deformations; only the actual cohomological rank minor is promoted.

The remaining task is to control the genuine even source against (17), or to enlarge the valid dual test enough to prove an injective normal compression. The current result is the explicit actual normal map and the rank bound (19), with the source extension, eta correction, and distinction between separation and injection retained.
