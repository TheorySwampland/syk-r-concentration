# The primitive factor of the two diagonal star blocks

Date: 2026-11-15. Status: the exact diagonal factorization, primitive recursion, and necessary mixed-rank bound below have complete algebraic derivations, pending independent review. They do not prove injection of the full star Schur operator.

The [entry](../ENTRY.md) was read in full. The actual even-compound inverse and star Schur reduction in [the repaired transfer](repaired-star-transfer.md), the middle body decomposition in [the jet note](star-jet-reconstruction.md), and the [ordinary-compound Gram identity](compound-gram-pencil.md) are accepted inputs. No finite physical instance or numerical rank certificate is used.

## The actual three-degree setting

Let $M=M_{s,2c}$ with $c\ge1$, and set

$$
\mathcal B=M_{s+c-1},\qquad
\mathcal Z=M_{s+c},\qquad
\mathcal W=M_{s+c+1},\qquad
b=\dim\mathcal B=\dim\mathcal W,\qquad p=s+1.
$$

Thus $\dim\mathcal Z=b+p$. The Frobenius form on $\mathcal Z$ is denoted by $\Phi$. For each nonzero node $t_i$, put $f_i=x+t_i y$, let $G_i=(f_i^2)^{-1}:\mathcal W\to\mathcal B$, and let

$$
P_i=\ker(f_i:\mathcal Z\to\mathcal W),\qquad
R_i=f_iG_i:\mathcal W\to\mathcal Z.
\tag{1}
$$

The same symbol $f_i$ on different graded pieces always denotes actual multiplication. We have $f_iR_i=I_{\mathcal W}$ and

$$
\mathcal Z=f_i\mathcal B\oplus P_i,\qquad \dim P_i=p.
\tag{2}
$$

Let $X_0,Y$ both have dimension $h$. Let $D:Y\to X_0$ be the lower-bidiagonal body matrix with diagonal $f_i$ and subdiagonal $z$, as in the repaired transfer. All its occurrences use the same nodes. The full alternating net, with root $r=e_h$ last, is

$$
\Omega=
\begin{pmatrix}
0&D&ya\\
-D^{\mathsf T}&0&-ze_{h-1}\\
-ya^{\mathsf T}&ze_{h-1}^{\mathsf T}&0
\end{pmatrix},
\qquad a=(a_0,\ldots,a_{h-1})^{\mathsf T}.
\tag{3}
$$

Orient the star source as $r\wedge(X_0\oplus Y)$. Write its exact Schur operator as

$$
\mathsf S(a)=
\begin{pmatrix}
S_{XX}(a)&S_{XY}(a)\\
S_{XY}(a)^*&S_{YY}
\end{pmatrix}.
\tag{4}
$$

Directly from the bipartite even block, $S_{XX}$ is quadratic in $a$, $S_{XY}$ is linear in $a$, and $S_{YY}$ is independent of $a$. This is the actual correlated family, not independent block data.

## The rectangular middle complement

On $E_0=X_0\otimes Y\otimes\mathcal B$, define

$$
F_D=D^{\mathsf T}\otimes I_Y:
E_0\longrightarrow Y\otimes Y\otimes\mathcal Z,
\qquad J_Y=\tau_Y\otimes\Phi.
\tag{5}
$$

Here $\tau_Y$ exchanges the two $Y$ factors. The cross block of the even compound is exactly

$$
B_D=F_D^*J_YF_D.
\tag{6}
$$

It is invertible by the triangular even-compound theorem. Therefore $F_D$ is injective, its image is nondegenerate for $J_Y$, and the actual orthogonal projector onto its complement is

$$
Q_D=I-F_DB_D^{-1}F_D^*J_Y.
\tag{7}
$$

The complement has a literal middle-kernel description:

$$
\boxed{
\operatorname{im}Q_D
=\ker(F_D^*J_Y)
=Y\otimes\ker(D:Y\otimes\mathcal Z\to X_0\otimes\mathcal W).
}
\tag{8}
$$

Indeed, after the fixed Frobenius identifications, $F_D^*J_Y=(D\otimes I)\tau_Y=\tau(I\otimes D)$. This proves (8), with all graded maps retained. The restriction of $J_Y$ to (8) is nondegenerate because it is the orthogonal complement of the nondegenerate image in (6). It is not asserted to be positive.

The middle map $D:Y\otimes\mathcal Z\to X_0\otimes\mathcal W$ is surjective: solve its lower-triangular equations using the right inverses $R_i$. Its kernel has dimension $hp$. More explicitly, every kernel vector $\pi=(\pi_0,\ldots,\pi_{h-1})$ is uniquely parameterized by arbitrary $\eta_i\in P_i$ through

$$
\boxed{
\pi_{-1}=0,\qquad
\pi_i=-R_i z\pi_{i-1}+\eta_i
\quad(0\le i<h).
}
\tag{9}
$$

Thus (8) is a space of dimension $h^2p$ with an exact, ordered, node-dependent primitive parameterization. It is not a collection of freely chosen detector rows.

Interchanging $X_0,Y$ and $D,D^{\mathsf T}$ gives the companion construction

$$
F_{D^{\mathsf T}}=D\otimes I_{X_0},\qquad
J_X=\tau_{X_0}\otimes\Phi,
$$

$$
\boxed{
\operatorname{im}Q_{D^{\mathsf T}}
=X_0\otimes\ker(D^{\mathsf T}:X_0\otimes\mathcal Z\to Y\otimes\mathcal W),
\qquad \dim\operatorname{im}Q_{D^{\mathsf T}}=h^2p.
}
\tag{10}
$$

The latter kernel has the backward recursion

$$
\pi_h=0,\qquad \pi_i=-R_i z\pi_{i+1}+\eta_i.
\tag{11}
$$

## Exact factorization of each diagonal star block

Define the actual middle maps

$$
T_Y:Y\otimes\mathcal B\longrightarrow Y\otimes Y\otimes\mathcal Z,
\qquad T_Y(u)=e_{h-1}\otimes zu,
$$

$$
T_X:X_0\otimes\mathcal B\longrightarrow X_0\otimes X_0\otimes\mathcal Z,
\qquad T_X(u)=a\otimes yu.
\tag{12}
$$

Then

$$
\boxed{
S_{YY}=T_Y^*J_YQ_DT_Y,
\qquad
S_{XX}(a)=T_X^*J_XQ_{D^{\mathsf T}}T_X.
}
\tag{13}
$$

For the first identity, set $a=0$ in (3). The full net is then bipartite, with rectangular block obtained by adding the row $ze_{h-1}^{\mathsf T}$ to $D$. Its complete cross Gram map is $[F_D,T_Y]$. Eliminating its invertible $E_0$ block gives precisely the first expression in (13). In the full compound, this elimination is the $YY$ part of the accepted even-compound Schur reduction: the remaining even exterior-square blocks exchange $\Lambda^2X_0$ and $\Lambda^2Y$ and contribute no $YY$ self-pairing. Restoring $a$ cannot change $S_{YY}$ by its degree and block position in (4).

For the second identity, temporarily set the border entry $-ze_{h-1}$ to zero while leaving the subdiagonal $z$ in $D$. The net becomes bipartite with sides $X_0$ and $Y\oplus\mathbb Cr$. Orient its cross source with $Y\oplus\mathbb Cr$ first. The star source is then exactly $r\wedge X_0$, and its cross Gram map is $[F_{D^{\mathsf T}},T_X]$. The same elimination proves the second formula. Restoring the root border cannot affect $S_{XX}$: its two occurrences in a self-pairing both come from $ya$, whereas the other border contributes only to the opposite self-pairing or the mixed block.

In particular,

$$
\boxed{
\operatorname{rank}S_{XX},\operatorname{rank}S_{YY}\le h^2(s+1).
}
\tag{14}
$$

No equality is asserted. The projected images in (13) can have a nonzero radical for the inherited indefinite middle form.

## Literal source kernel and necessary mixed rank

The projected middle maps have an exact kernel before the final Gram compression. Define

$$
K_z=\ker\left[
(D^{\mathsf T},ze_{h-1}):
(X_0\oplus\mathbb Cr)\otimes\mathcal B\to Y\otimes\mathcal Z
\right],
\qquad k_z=\dim K_z,
$$

$$
K_a=\ker\left[
(D,ya):
(Y\oplus\mathbb Cr)\otimes\mathcal B\to X_0\otimes\mathcal Z
\right],
\qquad k_a=\dim K_a.
\tag{15}
$$

Both first square blocks are injective on $\mathcal B$, since each $f_i:\mathcal B\to\mathcal Z$ is injective. Hence the root coordinate determines each kernel vector uniquely. Equation (7) now gives

$$
\boxed{
\ker(Q_DT_Y)\cong Y\otimes K_z,
\qquad
\ker(Q_{D^{\mathsf T}}T_X)\cong X_0\otimes K_a.
}
\tag{16}
$$

For example, $Q_DT_Yu=0$ means exactly that $T_Yu$ lies in $\operatorname{im}F_D$. Its unique inverse there supplies all the nonroot coordinates in (15), separately for the untouched $Y$ factor. This proves (16) including the actual lift. Consequently

$$
\operatorname{rank}S_{YY}\le h(b-k_z),\qquad
\operatorname{rank}S_{XX}\le h(b-k_a),
\qquad k_z,k_a\ge\max\{b-hp,0\}.
\tag{17}
$$

If the complete operator (4) is injective, the mixed block must be injective on every diagonal radical in the appropriate direction. In particular it must be injective on the literal spaces in (16). Therefore a necessary condition is

$$
\boxed{
\operatorname{rank}S_{XY}\ge h\max\{k_z,k_a\}
\ge h\max\{b-h(s+1),0\}.
}
\tag{18}
$$

This keeps the old first-factor source kernel inside the exact full-star question. The mixed block is essential whenever $b>h(s+1)$; neither diagonal primitive detection nor scalar interpolation alone can supply full injection in that range.

## Exact mixed quotient on the first-factor source

There is also an inverse-free first-factor description followed by one actual quadratic inverse of the mixed action on $Y\otimes K_z$. Put $X=X_0\oplus\mathbb Cr$ and write

$$
\ell_j=D_j+z\delta_{j,h-1}r,\qquad
L=(\ell_0,\ldots,\ell_{h-1}),
\qquad \Xi=a r^{\mathsf T}-r a^{\mathsf T}.
$$

An element of $Y\otimes K_z$ is a family of literal first-factor solutions

$$
p^{(j)}\in X\otimes\mathcal B,\qquad L^{\mathsf T}p^{(j)}=0
\quad\text{in }Y\otimes\mathcal Z.
$$

Let $u_j=p^{(j)}_r$ and $v_j=a^{\mathsf T}p^{(j)}_{X_0}$. Its complete cross source is $e=\sum_jp^{(j)}\wedge u_j^{\rm aux}$, where $u_j^{\rm aux}$ denotes the $j$th auxiliary basis vector of $Y$, distinct from the body coefficient $u_j$.

The cross-block equation vanishes literally because $L^{\mathsf T}p^{(j)}=0$. Its only uncorrected output is

$$
\boxed{
H(e)=y\sum_j(au_j-rv_j)\wedge\ell_j
\quad\text{in }\Lambda^2X\otimes\mathcal W.
}
\tag{19}
$$

The necessary and sufficient remaining condition for a full compound kernel with zero $\Lambda^2X$ source is

$$
\boxed{[H(e)]=0\quad\text{in }
\operatorname{coker}(\Lambda^2L:\Lambda^2Y\otimes\mathcal B\to\Lambda^2X\otimes\mathcal W).}
\tag{20}
$$

If (20) holds, its unique $\Lambda^2Y$ source repair cancels (19); this repair has no other output. Uniqueness follows from the invertible top block $\Lambda^2D$. Thus (20) is an exact full-kernel condition on this literal source subspace, not just a necessary pairing test.

For an explicit fixed quotient chart, define $E_z$ by

$$
\Lambda^2L(w)=\Lambda^2D(w)+r\wedge E_z(w).
$$

In coordinates,

$$
E_z(w)=-z\sum_{i<h-1}D_i w_{i,h-1}.
\tag{21}
$$

The quotient in (20) is identified with $X_0\otimes\mathcal W$ by sending $T_0+r\wedge T_r$ to $T_r-E_z(\Lambda^2D)^{-1}T_0$. Consequently its exact mixed response is

$$
\boxed{
\mathcal M_a(u)=
-yz\,a u_{h-1}-y\sum_jD_jv_j
-E_z(\Lambda^2D)^{-1}
\left(y\sum_j a\wedge D_j\,u_j\right).
}
\tag{22}
$$

All $v_j$ are obtained from the actual first-factor source $p^{(j)}$; they are not independent inputs. The inverse in (22) is the actual quadratic body inverse on the entire $\Lambda^2Y$ source. Its order is part of the formula. Up to the fixed source-target identifications of the Schur chart, (22) is $S_{XY}$ restricted to the first literal kernel in (16).

For $h=1$, the exterior-square spaces in (21)–(22) are zero and that term is omitted. For all $h$, (22) retains the mixed response that is absent from either diagonal factorization. It does not prove this response injective.

## A common middle input cannot replace the literal source

The common-input family in the [jet reconstruction](star-jet-reconstruction.md) has a stronger uniqueness property than its polynomial degree bound suggests. For distinct nonzero nodes $\alpha,\beta$, put

$$
q_t(\xi)=G_t f_t\xi,\qquad \xi\in\mathcal Z.
$$

Then

$$
\boxed{\xi\longmapsto(q_\alpha(\xi),q_\beta(\xi))
\text{ is injective}.}
\tag{23}
$$

Indeed, both values vanish exactly when $f_\alpha\xi=f_\beta\xi=0$. These two independent forms span $x,y$, and the [two-plane annihilator theorem](body-middle-two-plane.md) applies in degree $s+c<s+2c$. Thus $\xi=0$. Once one actual common middle input is known to exist, two distinct zero values already force its vanishing; the inequality between the number of nodes and the polynomial degree is unnecessary for this particular family.

There is an exact two-value range condition as well. With $T_{\beta\alpha}=G_\beta f_\beta f_\alpha$, a proposed pair $(q_\alpha,q_\beta)$ comes from a common middle vector if and only if

$$
\boxed{q_\beta-T_{\beta\alpha}q_\alpha
\in(\beta-\alpha)G_\beta yP_\alpha.}
\tag{24}
$$

The map $y:P_\alpha\to\mathcal W$ is injective by the same two-plane theorem. Hence (24) uniquely recovers $\pi_\alpha\in P_\alpha$ and then $\xi=f_\alpha q_\alpha+\pi_\alpha$. This proves both directions and gives exactly $b+p$ dimensions of admissible two-value data.

By contrast, the actual literal mixed source in (16) has dimension $hk_z\ge h(b-hp)$. Whenever

$$
\boxed{(h-1)b>(h^2+1)p,}
\tag{25}
$$

it cannot be linearly and injectively parameterized by one common middle vector, before imposing further actual mixed equations. This occurs uniformly in the physical depth-zero boundary family $s=0$, $c\ge2$, $h=2c-1$: here $p=1$, $b=c(c+2)$, and

$$
h(b-h)-(b+1)=2(c^3-c^2-1)>0.
\tag{26}
$$

Thus a successful interpolation proof in that family must first eliminate a genuine part of the literal source using the exact mixed response (22), or retain more than one middle input. It cannot identify all of that source directly with the common-input jets. Equations (23)–(26) constrain the proposed bridge; they do not provide an extra kernel of the full compound.

## Remaining issue

Equations (8)–(13) give a smaller actual primitive description of each diagonal star block, with all ordered middle repairs explicit. They do not factor the mixed block through either one of these primitive spaces, and no such rank bound is inferred by polarization. That block includes the coupling through the exchanged exterior-square components of the even auxiliary compound.

The next useful statement would identify the mixed action on the literal spaces (16), together with any additional Gram radical, or show that its full pairing satisfies an adequate uniform nondegeneracy condition. The full chain injection, eta bound, and all-dimension RC statement remain unresolved.
