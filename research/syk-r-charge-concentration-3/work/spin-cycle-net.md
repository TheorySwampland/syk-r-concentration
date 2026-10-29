# The sparse odd-cycle net and its actual body moment

Date: 2026-10-28. Status: the explicit height-three family, matching-product identities, body-conic restriction, and all-factor residue pairing below are proved. Independent review pending. The remaining even conductor radical is not eliminated.

The unit [entry](../ENTRY.md) was reread during this exploration pass. The scalar inverse is proved separately in [the cycle inverse note](spin-cycle-inverse.md), and the complete graph contraction is recorded in [the cycle lift note](spin-cycle-lift.md). This note fixes their shared coefficients and relates them to the actual body pairing and trace condition.

## An explicit correlated Pfaffian plane

Let $q=2h+1$ with $h\ge2$. Index vertices and edges by $\mathbb Z/q\mathbb Z$, represented by $0,\ldots,q-1$. Choose ternary linear forms $\ell_j(x)$ such that every three coefficient rows are independent. Define the alternating matrix

$$
\Omega_{j,j+1}=\ell_j,\qquad
\Omega_{j+1,j}=-\ell_j,
\tag{1}
$$

including the cyclicly oriented closing edge $(q-1,0)$; all other entries vanish. In these signs its Pfaffian kernel column is

$$
\boxed{P_i=\prod_{k=0}^{h-1}\ell_{i+1+2k}.}
\tag{2}
$$

Deleting vertex i leaves an even path with one perfect matching, proving (2). The adjacent Pfaffian identities are literal:

$$
\boxed{
\ell_iP_{i+1}=\ell_{i-1}P_{i-1},\qquad
P_iP_{i+1}=\frac{\prod_j\ell_j}{\ell_i}
=\prod_{j\ne i}\ell_j.}
\tag{3}
$$

The last expression in (3), not a division in the body algebra, defines the displayed polynomial.

At every nonzero coefficient point, at most two edge forms vanish. If two cycle edges are removed, the two resulting path vertex counts sum to the odd number $2h+1$, so one path is odd and the other even. Their matching numbers sum to h. The cases of zero or one vanished edge also have a matching of size h. Thus some actual matching product in (2) is nonzero at every projective point, giving

$$
\boxed{\operatorname{rank}\Omega(x)=q-1\quad(x\ne0).}
\tag{4}
$$

The Pfaffian ideal has height three, and its actual Buchsbaum–Eisenbud complex is exact:

$$
0\to S(-2h-1)\to S(-h-1)^q
\xrightarrow{\Omega}S(-h)^q\to S\to A_\ell\to0.
\tag{5}
$$

In particular the q polynomials in (2) are linearly independent, $A_\ell$ is compressed Gorenstein with socle degree $2h-2$, and all previously proved ternary-net inverse-system constructions apply to this same net.

A uniform parameterization satisfying the coefficient hypothesis is

$$
\ell_j=x_1+t_jx_2+t_j^2x_3,
\qquad t_0,\ldots,t_{q-1}\text{ distinct}.
\tag{6}
$$

Every relevant determinant is Vandermonde. Neither (4) nor (6) is a body-rank assertion.

The universal version with independent edge variables is exactly the Pfaffian presentation of the Stanley–Reisner ring of the cyclic-polytope boundary $\Delta(2h-2,2h+1)$; [Böhm–Papadakis, §6.2](https://arxiv.org/html/0912.2152#S6.SS2) records this same cycle matrix. The present body calculation uses the explicit ternary substitution (1), rather than a consequence of generic Lefschetz theory for that face ring.

## Coordinate values at adjacent line intersections

Let $v_i$ be the coefficient point defined by
$\ell_{i-1}(v_i)=\ell_i(v_i)=0$.
The coefficient hypothesis makes every other edge form nonzero there. Formula (2) gives

$$
\boxed{P(v_i)=P_i(v_i)e_i,\qquad P_i(v_i)\ne0.}
\tag{7}
$$

Indeed the matching for $P_i$ avoids the two adjacent edges. Every other size-h matching contains exactly one of them: it cannot contain both adjacent edges, and avoiding both would leave the isolated vertex i as its unique unmatched vertex.

Thus, locally at $v_i$, every other Pfaffian has one of those two actual linear factors, with a unit residual product. This is a concrete local divisibility property of the net. It does not say that a body Cartan-jet relation may be evaluated without its incoming quotient.

## A body-aligned chord family

There is a useful constrained subfamily. Write the fixed body null conic as

$$
x_+=u^2,\qquad x_0=uv,\qquad x_-=v^2.
$$

Choose distinct parameters $t_i$ and let edge i be the chord between consecutive conic points:

$$
\boxed{
\ell_i(x)=x_--(t_i+t_{i+1})x_0+t_it_{i+1}x_+.}
\tag{8}
$$

Retain the open condition that no three chord lines are concurrent. It is nonempty for distinct generic vertices; the condition is imposed on this actual family.

Let A be the constant skew adjacency matrix of the oriented cycle and let
$T=\operatorname{diag}(t_i)$. Then the complete coefficient matrix is

$$
\boxed{\Omega(x)=x_-A-x_0(TA+AT)+x_+TAT.}
\tag{9}
$$

On the body conic put $D(u,v)=\operatorname{diag}(v-t_i u)$. Equations (2), (8), and (9) give

$$
\boxed{
\Omega(u^2,uv,v^2)=D(u,v)A D(u,v),\qquad
P_i(u^2,uv,v^2)=\prod_{j\ne i}(v-t_j u).}
\tag{10}
$$

The restricted Pfaffians are therefore a complete Lagrange basis of binary forms of degree $2h$. Their evaluations at the chosen vertices recover (7) explicitly.

There is also a homogeneous identity retaining the normal direction to the conic:

$$
\boxed{
x_+\Omega(x)
=(x_+T-x_0I)A(x_+T-x_0I)
+(x_+x_--x_0^2)A.}
\tag{11}
$$

It remains a literal identity after substituting the actual body forms. Neither $B_+$ nor the diagonal matrix in (11) is inverted in the exterior algebra.

For each pair of chord edges, the product of its two body forms is a Lefschetz isomorphism between the critical degrees on a nonempty parameter open. A direct witness for the individual determinant is obtained by assigning the endpoints of those at most two edges alternately to two distinct spinors: both chord forms then equal the same nonsingular mixed form, whose square is Hard Lefschetz. The vertex parameter space is irreducible, so the finitely many nonzero determinant opens can be intersected with distinctness and the no-three-concurrency open.

This argument concerns pair products only. It does not transfer the full nonedge-block determinant from the unrestricted cycle family: the coincident nonsingular edge witness of the lift note is not a chord configuration of an odd polygon.

## Exact residue pairing for the same coefficients

Let $d=2h-2$ and let L be the q-by-three matrix of edge coefficients. The [cycle inverse theorem](spin-cycle-inverse.md) gives an explicit scalar inverse form. Its summation set is

$$
\mathcal T=
\{(i,j,k):i<j<k,\quad
j-i,\ k-j,\ q+i-k\text{ all odd}\}.
$$

Choose admissible affine offsets $\xi_j$ and define

$$
x_T=-L_T^{-1}\xi_T,\qquad
w_T=
\frac1{\det L_T\prod_{j\notin T}
(\xi_j+\ell_j(x_T))}.
\tag{12}
$$

Then, with the stated orientation normalization,

$$
\Phi_\ell(y)=\sum_{T\in\mathcal T}
w_T\frac{(y\cdot x_T)^d}{d!},
\qquad
\operatorname{Ann}\Phi_\ell=(P).
\tag{13}
$$

The full sum is independent of the auxiliary offsets. The nodes, weights, and Pfaffian matrices in (12)–(13) are correlated functions of the same edge forms. No sign is prescribed for the weights.

The all-factor net inverse theorem now gives the explicit matrix potential

$$
\boxed{
\mathcal T_{i,\ell}(y)=
\sum_{T\in\mathcal T}
w_T\,\mathscr R_i(\Omega(x_T))
\frac{(y\cdot x_T)^{d-i}}{(d-i)!},
\qquad 0\le i\le h-1.}
\tag{14}
$$

This follows by applying the actual cofactor-inverse differential operator to (13). For complementary-degree coefficient vectors F and G, it yields the literal higher-factor pairing

$$
\boxed{
\mathcal B_i(F,G)=
\sum_{T\in\mathcal T}
w_T\,F(x_T)^{\mathsf T}
\mathscr R_i(\Omega(x_T))G(x_T).}
\tag{15}
$$

Thus every higher factor is evaluated by a finite symbolic residue formula, with its full cofactor trace components retained.

## Every critical body channel and incoming quotient

Keep the channel parameters $(a,b)$, $s=h+1-a-b$, and the actual body middle map $\mathcal D_{s,b}$. For scalar factor i in the Z sector, require
$b\equiv i+1\pmod2$ and put

$$
\nu=h-\frac{i+b+3}{2}.
$$

The complete critical middle form from [the body pairing note](spin-compound-middle-moment.md) becomes

$$
\boxed{
\mathfrak Q_{i;s,b;\boldsymbol\ell}(\varphi,\psi)=
\sum_{T\in\mathcal T}w_T\,
\varphi(x_T)^{\mathsf T}
\left[
\mathscr R_i(\Omega(x_T))
\otimes\mathcal D_{s,b}(x_T)
\right]\psi(x_T).}
\tag{16}
$$

Here the final subscript labels the edge family. Both vectors have coefficient degree $\nu$, and
$2\nu+i+(b+1)=d$.

The source is the actual quotient

$$
\frac{(M_{i,\boldsymbol\ell})_\nu\otimes W_1}
{\operatorname{im}\left[
(M_{i,\boldsymbol\ell})_{\nu-s-1}\otimes W_0
\xrightarrow{\mathcal C_{s,b}}
(M_{i,\boldsymbol\ell})_\nu\otimes W_1
\right]},
\tag{17}
$$

where the coefficient module already contains the full scalar first-presentation relations. Equations (16)–(17) retain exactly the relations and incoming boundaries of the previously proved radical criterion. Their radical is the corresponding pure-factor second Tor; the full ordinary compound still has its inhomogeneous trace contribution.

The sum in (16) is an explicit evaluation of that actual map, not a positive norm certificate. In particular, the freedom to change auxiliary offsets does not make the summands independent: their cancellations are built into (13).

## The retained even trace equation

For a raw skew source X, the body contraction has the especially simple cycle expression

$$
\boxed{c_\Omega X=\sum_{j=0}^{q-1}\ell_j(B)\,X_{j,j+1}.}
\tag{18}
$$

Every entry outside the cycle edges is still part of X and must be repaired by the full compound equation. The graph contraction in the lift note does this on its stated open, retaining the actual products and their order.

In the conductor formulation, an eligible class has a unique scalar remainder through

$$
Y^{\mathsf T}=X\Omega+\lambda I_U,\qquad
TX=\lambda\Omega,\qquad
\chi=c_\Omega X-h\lambda.
\tag{19}
$$

Its trace condition is $[\lambda]=0$ modulo the actual Pfaffian body ideal, and the residual pairing is
$\mathscr B(\psi,\chi)=-h\int_Z\psi\lambda_\chi$.
Equations (14)–(18) provide concrete data for evaluating the same net in this condition. They do not yet exclude a repaired square-zero Y when the remainder class vanishes.

No generic-net primitive jet open, relative-spin determinant open, or eta conclusion is transferred to the cycle subfamily without a witness inside that subfamily. The scalar height-three theorem, explicit inverse form, and actual body pairing are uniform; the remaining even conductor-radical rank is open.

No finite physical instance, numerical rank certificate, independent re-review, RESULT edit, or commit was used.
