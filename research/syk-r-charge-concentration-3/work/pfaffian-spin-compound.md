# Spin compound operator and primitive detection

Date: 2026-10-28. Status: the primitive detector and its uniform rank estimate below are proved for every $q\ge7$. The full first-wall Pfaffian complex and all compound degrees are not declared exact.

The unit [entry](../ENTRY.md) was reread in full. This note studies the actual operator in [the three-dimensional span](pfaffian-three-span.md). The full body decomposition and its Tor calculation belong to the separate spin-body notes; they are not duplicated here. No finite parameter rank enumeration or hyperkähler positivity is assumed.

## Actual operator and an explicit kernel channel

Put $q=2r-1$, $\dim E=2r$, $Z=E\otimes H$ with $\dim H=2$, and $W=Z\oplus\mathbb Cz$. The three actual two-forms $B_+,B_0,B_-$ are those of the candidate. Let

$$
\Omega=\rho_{r-1}
\begin{pmatrix}B_0&B_+\\-B_-&-B_0\end{pmatrix}
$$

on $U=\operatorname{Sym}^{2r-2}H$.

For a Lagrangian $L\subset E$, let
$c_L=\operatorname{vol}(L\otimes H)\in\Lambda^{2r}Z$.
The span of these vectors is the irreducible module

$$
P_r\cong\mathbb S_{\langle2^r\rangle}E.
\tag{1}
$$

Its highest vector is
$\prod_{i=1}^r(e_i\otimes a)(e_i\otimes b)$.
Every $B_\epsilon$ annihilates $c_L$: in a symplectic splitting $E=L\oplus L'$, each term of $B_\epsilon$ contains an $L\otimes H$ vector already present in $c_L$. The three symplectic contractions annihilate $c_L$ as well, because $L$ is isotropic. Hence

$$
B_\epsilon P_r=B_\epsilon^*P_r=0,
\qquad
U\otimes P_r\subseteq
\ker(\Omega:U\otimes\Lambda^{q+1}W\to U\otimes\Lambda^{q+3}W).
\tag{2}
$$

These are explicit actual kernel vectors, independent of an abstract representative of a Tor class.

## Primitive detector

Let $\mathcal B=\langle B_+,B_0,B_-\rangle$. For full generic $\eta\in\Lambda^qW$, the kernel channel (2) detects every quadratic form outside this three-space:

$$
\boxed{
\left\{\gamma\in\Lambda^2W:
\eta\wedge\gamma\wedge c=0\ \text{for all }c\in P_r
\right\}
=\mathcal B
\qquad(r\ge4).}
\tag{3}
$$

The inclusion $\mathcal B$ is automatic from (2). The reverse inclusion is proved below by an actual coefficient-incidence estimate.

Write
$\eta=\eta_0+z\eta_1$ with
$\eta_0\in\Lambda^{2r-1}Z$ and
$\eta_1\in\Lambda^{2r-2}Z$.
Represent $\gamma$ modulo $\mathcal B$ as $a+zv$.
Then (3) is injectivity of

$$
\Phi_\eta:
(\Lambda^2Z/\mathcal B)\oplus Z\longrightarrow P_r^*,
\qquad
\Phi_\eta(a,v)(c)
=[c(\eta_1a-\eta_0v)]_{\mathrm{top},Z}.
\tag{4}
$$

The source has projective dimension

$$
d_r=\binom{4r+1}{2}-4=8r^2+2r-4.
\tag{5}
$$

The top-wedge pairing restricted to $P_r$ is nondegenerate: it pairs $c_L$ nontrivially with $c_{L'}$ for complementary Lagrangians, and its radical would be a subrepresentation of the irreducible module (1). Thus contraction ranks computed with a compatible Hermitian product give exactly the evaluation ranks in (4).

## Three highest source types

Under $\operatorname{Sp}(E)\times\operatorname{SL}(H)$,

$$
(\Lambda^2Z/\mathcal B)\oplus Z
=
(\Lambda^2_0E\otimes\operatorname{Sym}^2H)
\oplus(\operatorname{Sym}^2E\otimes\det H)
\oplus(E\otimes H).
\tag{6}
$$

The three highest vectors can be chosen as

$$
(e_1a)(e_2a),\qquad
(e_1a)(e_1b),\qquad
e_1a.
\tag{7}
$$

For a fixed source vector in (4), coefficient evaluation is linear in the full independent pair $(\eta_0,\eta_1)$. Its rank-drop loci are closed and invariant in the projective source (6). Every nonempty such locus contains a Borel-fixed line. The summands in (6) are irreducible with distinct highest weights, so the minimum rank occurs at one of (7).

It remains to bound the ranks of the corresponding one- and two-vector contractions on $P_r$.

## Exact contraction traces

Write $D_r=\dim P_r$ and choose a standard compatible Hermitian product on $Z$. For a unit decomposable vector or two-vector $a$, the operator
$\iota_a^*\iota_a$ is a coordinate-occupation projection on the exterior algebra. Its compression to $P_r$ has eigenvalues in $[0,1]$, and

$$
\operatorname{rank}(\iota_a|_{P_r})
\ge
\operatorname{tr}_{P_r}(\iota_a^*\iota_a).
\tag{8}
$$

This is finite-dimensional projection theory, not a claimed positivity theorem for the coupled spin operator.

The two-particle reduced trace operator on $\Lambda^2Z$ commutes with the compact symplectic group on $E$ and the unitary group on $H$. It is therefore scalar on each summand

$$
\Lambda^2Z
=
\mathcal B
\oplus(\Lambda^2_0E\otimes\operatorname{Sym}^2H)
\oplus(\operatorname{Sym}^2E\otimes\det H).
$$

Its scalar on $\mathcal B$ is zero by (2). Every vector of $P_r$ has exactly $r$ particles in the $a$ half and $r$ in the $b$ half, since the $H$ representation is trivial. Summing occupation of all pairs in the $a$ half gives
$\binom r2 D_r$.
The dimension of $\Lambda^2_0E$ is $(r-1)(2r+1)$, so the scalar on the first nontrivial summand is

$$
c_A=\frac{rD_r}{2(2r+1)}.
\tag{9}
$$

The total two-particle trace is $\binom{2r}{2}D_r$. Subtracting the contribution
$3(r-1)(2r+1)c_A$
and dividing by
$\dim\operatorname{Sym}^2E=r(2r+1)$
gives the scalar on the second summand:

$$
c_B=\frac{(r+1)D_r}{2(2r+1)}>c_A.
\tag{10}
$$

The one-particle reduced trace operator is scalar on the irreducible $E\otimes H$, with value

$$
c_V=\frac{D_r}{2}>c_A.
\tag{11}
$$

Thus every highest type in (7) has evaluation rank at least $c_A$.

## Strictness of the smallest trace bound

For the first highest vector in (7), inequality (8) is strict. Let $A$ be the occupation projection onto forms containing both $e_1a$ and $e_2a$, and let $\Pi$ project onto $P_r$. If rank equalled trace, every nonzero eigenvalue of $\Pi A\Pi$ would equal one. For two orthogonal projections this would imply $A(P_r)\subseteq P_r$.

That invariance fails explicitly. Take the Lagrangian graph

$$
L_t=\langle e_1+t f_2,\ e_2+t f_1,\ e_3,\ldots,e_r\rangle.
$$

The selected part of its volume is, up to one overall sign,

$$
A c_{L_t}
=
(e_1a)(e_2a)
(e_1b+t f_2b)(e_2b+t f_1b)
\prod_{i=3}^r(e_ia)(e_ib).
\tag{12}
$$

Apply the mixed contraction $B_0^*$. Its coefficient linear in $t$ has two nonzero, distinct exterior monomials, obtained by contracting the pairs $(e_1a,f_1b)$ and $(e_2a,f_2b)$. They cannot cancel. Hence $B_0^*A c_{L_t}\ne0$, while $B_0^*P_r=0$. Therefore

$$
\boxed{
\operatorname{rank}\bigl(\iota_{e_2a}\iota_{e_1a}|_{P_r}\bigr)
>c_A.}
\tag{13}
$$

No numerical singular-value or matrix-rank calculation is involved.

## Uniform dimension margin

The symplectic Weyl dimension formula for (1) gives

$$
D_r=
\frac{(r+1)(r+2)}2
\prod_{1\le v<u\le r}\frac{u+v+4}{u+v},
\qquad
\frac{D_{r+1}}{D_r}
=
\frac{4(2r+3)(2r+5)}{(r+4)(r+5)}.
\tag{14}
$$

At $r=4$, this yields $D_4=594$ and $c_A=132=d_4$.
Furthermore,

$$
\frac{c_A(r+1)}{c_A(r)}
=
\frac{4(r+1)(2r+1)(2r+5)}
{r(r+4)(r+5)}
>3,
$$

since subtracting three after clearing the denominator gives
$13r^3+37r^2+8r+20>0$.
On the other hand, $d_{r+1}<3d_r$ for $r\ge2$.
It follows from (8)–(13) that all three highest types have rank strictly greater than $d_r$ for every $r\ge4$. At the initial value, strictness for the first type is supplied by (13), while (10)–(11) are already larger.

## Proper incidence and actual consequence

The incidence of pairs $(\eta,[a:v])$ satisfying $\Phi_\eta(a,v)=0$ has fibers over the projective source of codimension strictly larger than its dimension $d_r$. Its projection into the full $\eta$ coefficient space is therefore a proper closed subset. This proves (3), uniformly for $r\ge4$, equivalently odd $q\ge7$.

In a kernel relation

$$
\Omega\alpha=\eta\gamma
$$

with $\gamma\in U\otimes\Lambda^2W$, pairing against the explicit kernel $U\otimes P_r$ forces each component of $\gamma$ to lie in $\mathcal B$, for generic $\eta$. Thus all nontrivial $\operatorname{Sp}(E)$ source types are removed at once. The remaining primitive source is

$$
U\otimes\mathcal B/\Omega U
\cong
\operatorname{Sym}^{2r}H\oplus
\operatorname{Sym}^{2r-4}H.
\tag{15}
$$

The remaining two invariant types must still be tested against the other actual kernel channels; they are not discarded by the primitive detector alone.

## Ambient degree-q kernel

The body calculation in the separate spin-body Tor notes gives
$\operatorname{Tor}_2^S(A_h,\Lambda W)$
zero below physical degree $4r$.
The Buchsbaum–Eisenbud identification
$\operatorname{coker}\rho_h(X)\cong J_h(h)$
then shows that the actual map
$\Omega:U\otimes\Lambda^qW\to U\otimes\Lambda^{q+2}W$
has no kernel beyond the canonical Pfaffian image $p(B)\cdot W$.

That canonical map is injective. On the $z$ component it is nonzero because $p(B)\ne0$. On $Z=E\otimes H$ it is equivariant for the appropriate diagonal, possibly Chevalley-twisted, $\operatorname{SL}_2$ and the symplectic group on $E$. Its source is irreducible and the map is nonzero: the highest Pfaffian coordinate is a nonzero multiple of $B_+^{r-1}$, which has a nonzero product with a suitable vector of the $a$ half. Hence its kernel is zero. Consequently

$$
\boxed{
\ker(\Omega|_{U\otimes\Lambda^qW})=p(B)\cdot W,
\qquad
\dim\ker\Omega=4r+1=2q+3.}
\tag{16}
$$

This is far below the large-kernel threshold stated in the task and gives no candidate-wide failure by itself. Equation (16) uses the separate completed Tor gap, not an independent recomputation of the body decomposition.

The actual $\eta$ cycle condition, the invariant primitive quotient (15), higher compounds, and the complete Gaussian residual remain necessary for the first-wall question.
