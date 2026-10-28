# The ordinary second spin compound and a uniform exceptional channel

Date: 2026-10-28. Status: the second-compound resolution, complete action on the specified primitive body channel, and infinite exceptional family below are proved. Independent review pending. The incidence action and other compound channels remain separate obligations.

The unit entry was reread in full. This note concerns the ordinary exterior power $\Lambda^k\Omega$. It does not identify that map with a Pfaffian flattening, a trace-corrected map, or a Sam–Weyman differential.

The Casimir and Pell conclusions concern the matched isotropic identification of the spin coefficient space with the three body forms. They do not assert persistence under an independent anisotropic recombination of those forms. The ordinary compound-resolution statements retain their stated grade-three hypotheses.

## The actual compound kernel

Put $q=2h+1$, $r=h+1$, $U=\operatorname{Sym}^{2h}H$, and $S=\operatorname{Sym}(\operatorname{Sym}^2H)$. The actual spin-h matrix $\Omega=\rho_h(X)$ is viewed as skew-symmetric using the invariant bilinear form on U. Let P be its signed submaximal Pfaffian vector. The accepted scalar identities give

$$
\Omega P=0,\qquad P\in S_h\otimes U,\qquad
I_h=(P_1,\ldots,P_{2h+1}),\qquad \operatorname{grade}I_h=3.
\tag{1}
$$

Standard S degree one has physical degree two. Retain the actual module

$$
Q_k=\operatorname{coker}\left[
\Lambda^k\Omega:S(-k)\otimes\Lambda^kU
\longrightarrow S\otimes\Lambda^kU^*\right].
\tag{2}
$$

All representation statements involving U below are for $\operatorname{SL}(H)$; no suppressed determinant twist is used to infer a $\operatorname{GL}(H)$ assertion.

Over the fraction field, $\Omega$ has one-dimensional kernel spanned by P. The exterior-power kernel identity therefore gives, inside the unshifted free module,

$$
\boxed{
\ker(\Lambda^k\Omega)=
\ker(P\wedge-:S\otimes\Lambda^kU\to S\otimes\Lambda^{k+1}U).}
\tag{3}
$$

Both equalities are polynomial equations with free targets, so equality over the fraction field gives equality over S. The quotient by the canonical image $P\wedge\Lambda^{k-1}U$ is exactly the kth cohomology of the exterior Koszul complex for P. The shift in (2) is added after this unshifted statement.

The grade-three hypothesis implies

$$
H^i(P\wedge-;S)=0\qquad(i<3).
\tag{4}
$$

Here is a direct justification. Choose a regular sequence of length three in $I_h$. Multiplication by any $c=\sum_j a_jP_j$ is null-homotopic on the exterior Koszul complex, with homotopy contraction by $(a_j)$. For a nonzerodivisor c, use the short exact sequence of free complexes for multiplication by c and reduction modulo c. Induction on the chosen regular-sequence length shows that cohomology below that length vanishes: the induced multiplication map is zero, and the preceding reduced cohomology group is zero. This proves (4). For $k\ge3$, the cohomology in (3) must be retained, rather than replaced by the scalar quotient.

## Exact resolution for the second compound

For $h\ge2$, (3)–(4) give $\ker\Lambda^2\Omega=P\wedge(S\otimes U)$ and $\ker(P\wedge-:S\otimes U\to S\otimes\Lambda^2U)=SP$. Hence

$$
\boxed{
0\longrightarrow S(-2h-2)
\xrightarrow{P}S(-h-2)\otimes U
\xrightarrow{P\wedge-}S(-2)\otimes\Lambda^2U
\xrightarrow{\Lambda^2\Omega}S\otimes\Lambda^2U^*
\longrightarrow Q_2\longrightarrow0.}
\tag{5}
$$

The shifts are standard S shifts. All entries have positive degree, so this is the actual minimal resolution. Its maps use the same $\Omega$ and P; no generic entries are substituted. The generic rank of $Q_2$ is $2h$, so it cannot be identified with the finite algebra $S/I_h$.

## A complete primitive body channel

Let E be symplectic of dimension $2r$ and $Z=E\otimes H$. Substitute the actual three invariant two-forms B into S. Choose the full body channel $(a,b)=(r-1,0)=(h,0)$ in [the body decomposition](spin-body-decomposition.md). Its symplectic factor is

$$
\mathcal V_h=V_{(2^h)}^{\operatorname{Sp}(E)},
\tag{6}
$$

and its multiplicity space has $\operatorname{Sp}_4$ highest weight $(1,1)$. Its three physical degrees and factors are

$$
\begin{array}{c|ccc}
\text{Physical degree}&2r-2&2r&2r+2\\ \hline
\operatorname{GL}(H)\text{ factor}
&\det^hH&\det^hH\otimes\operatorname{Sym}^2H&\det^{h+2}H.
\end{array}
\tag{7}
$$

The bottom and top are one-dimensional under $\operatorname{SL}(H)$. Multiplication of two B variables between them is the nonzero invariant quadratic pairing on $\operatorname{Sym}^2H$. Indeed this is the actual invariant apolar module for the first power of the discriminant quadratic: its degree-two harmonic component vanishes and its discriminant component does not. This is the $s=1,b=0$ case of [the complete body presentation](spin-body-tor.md), not an independent choice of quadratic coefficients.

The entire map on this primitive channel is therefore

$$
\Lambda^2U\otimes\mathcal V_h\otimes M_{h,0}^{2r-2}
\longrightarrow
\Lambda^2U^*\otimes\mathcal V_h\otimes M_{h,0}^{2r+2}.
\tag{8}
$$

After the invariant identification $U\simeq U^*$, its spin factor is a nonzero scalar multiple of

$$
\mathcal C=\left.
\sum_\alpha\rho_h(t_\alpha)\otimes\rho_h(t^\alpha)
\right|_{\Lambda^2U},
\tag{9}
$$

where the two bases of $\mathfrak{sl}_2$ are dual for an invariant form. The coefficient two-form representation is identified with the adjoint representation by the actual spin construction. Rescaling the invariant form only rescales (9) by a nonzero scalar.

Normalize the Casimir to act by $j(j+1)$ on spin j. Then

$$
C_{\mathrm{diag}}
=C_U\otimes1+1\otimes C_U+2\mathcal C.
$$

The alternating decomposition is multiplicity-free:

$$
\Lambda^2\operatorname{Sym}^{2h}H
=\bigoplus_{\substack{1\le\ell\le2h-1\\\ell\ {\rm odd}}}
\operatorname{Sym}^{2\ell}H.
\tag{10}
$$

Thus the actual map (8), on the whole summand indexed by $\ell$, has scalar proportional to

$$
\boxed{\ell(\ell+1)-2h(h+1).}
\tag{11}
$$

The common proportionality factor is nonzero. This classifies the full kernel on the primitive channel (6), including all its spin components.

## An infinite exact zero family

Equation (11) vanishes precisely when

$$
(2\ell+1)^2-2(2h+1)^2=-1.
\tag{12}
$$

Define integers $x_t,y_t,h_t,\ell_t$ uniformly by

$$
\boxed{
x_t+y_t\sqrt2=(7+5\sqrt2)(17+12\sqrt2)^t,\qquad
h_t=\frac{y_t-1}{2},\qquad
\ell_t=\frac{x_t-1}{2},\qquad t\ge0.}
\tag{13}
$$

The two factors have norms $-1$ and 1. The recurrence preserves $x_t\equiv3\pmod4$ and $y_t\equiv1\pmod4$, so $h_t$ is integral and $\ell_t$ is odd. Both grow strictly and $h_t\ge2$. Moreover

$$
(2h-1)(2h)-2h(h+1)=2h(h-2)\ge0
$$

for $h\ge2$. Monotonicity of $\ell(\ell+1)$ then implies $\ell_t\le2h_t-1$. Every resulting $\ell_t$ occurs in (10). The actual critical compound kernel therefore contains

$$
\boxed{
V_{(2^{h_t})}^{\operatorname{Sp}(2h_t+2)}
\otimes\operatorname{Sym}^{2\ell_t}H.}
\tag{14}
$$

This is a uniform arithmetic family of exact representation-theoretic zeros, with no finite physical rank calculation or enumeration.

The symplectic factor has an explicit uniform dimension. With $r=h+1$, put $D_r=\dim V_{(2^r)}^{\operatorname{Sp}(2r)}$, whose Weyl product is recorded in [the spin primitive detector](pfaffian-spin-compound.md). Then

$$
\boxed{
\dim\mathcal V_h
=\frac{5r(r+1)}{(r+4)(r+5)}D_r,\qquad
D_r=\frac{(r+1)(r+2)}2
\prod_{1\le v<u\le r}\frac{u+v+4}{u+v}.}
\tag{14a}
$$

Indeed the shifted last highest weight changes from 3 for $(2^r)$ to 1 for $(2^{r-1},0)$. The Weyl-product ratio is

$$
\frac13\prod_{t=2}^r
\frac{(t+2)^2-1}{(t+2)^2-9}
=\frac13\prod_{t=2}^r
\frac{(t+1)(t+3)}{(t-1)(t+5)}
=\frac{5r(r+1)}{(r+4)(r+5)}.
$$

The exact cycle space in (14) therefore has dimension $(2\ell_t+1)\dim\mathcal V_{h_t}$. Comparing this dimension with any incidence target is a separate step.

## The class exceeds the canonical Pfaffian image

Tensor the actual resolution (5) with $\Lambda Z$. For $k=2$, the critical input and output body degrees are $2r-2=2h$ and $2r+2=2h+4$. At target internal physical degree $D=2h+4$, the next free term $S(-h-2)\otimes U$ in (5) is tensored only with body degree zero. Its image has trivial $\operatorname{Sp}(E)$ type. The type $\mathcal V_h$ is nontrivial.

Consequently the kernel (14) cannot be a boundary from $P\wedge U$. Equivalently,

$$
\boxed{
\operatorname{Tor}_1^S(Q_2,\Lambda Z)_{2h_t+4}
\ \supset\
V_{(2^{h_t})}^{\operatorname{Sp}(2h_t+2)}
\otimes\operatorname{Sym}^{2\ell_t}H
\ne0.}
\tag{15}
$$

More precisely, the isotypic part with symplectic type $\mathcal V_h$ is zero unless (11) vanishes for an allowed odd $\ell$, and is exactly $\mathcal V_h\otimes\operatorname{Sym}^{2\ell}H$ when it does. There is at most one such $\ell$ for each h. The source of (8) contains only the bottom multiplicity in (7), and the target contains only its top, so no other field of the same primitive type has been omitted.

Adjoining the exterior spectator z adds the direct S-module summand $z\Lambda Z$ and cannot remove (15). Thus the same extra ordinary-compound kernel occurs for the full exterior body.

The result obstructs extending the frozen $k=1$ Tor gap to every ordinary compound. It does not decide what the independent incidence or deformation differential does to this actual cycle space, and does not by itself show that the full candidate or RC fails. Other primitive channels for $Q_2$ and the further Koszul cohomology for $k\ge3$ remain open.

No finite instance, numerical rank certificate, independent review, RESULT edit, or commit was used.
