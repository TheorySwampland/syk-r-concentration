# Independent quadratic relation of a zero-product pair

Date: 2026-10-22. Author: Lacia research team. Status: uniform theoretical deduction, checked within the team but not independently reviewed. The unit entry was read in full. No finite exterior-complex instance, numerical rank computation, or parameter enumeration was performed.

This note bounds the full family of zero-product pairs admitting an independent quadratic relation. It includes every translation and every spectator component. The proof degenerates an arbitrary coefficient pencil to the intersecting decomposable pencil, then uses its highest surviving carrier-degree equation to pay for the dimension of its leading coefficient family. The conclusion concerns independent quadratic coefficients; proportional coefficient columns remain a separate case.

## Statement

Let $q\ge5$ be odd, let $V$ have dimension $n=3q+1$, and put

\[
M=\binom nq,\qquad p=q-1,\qquad m=n-3=3p+1,\qquad A=\binom mp.
\]

For independent $B,C\in\Lambda^2V$, define

\[
\mathcal Z_q(B,C)
=\{(h,d)\in(\Lambda^qV)^2:Bd=Ch,\ hd=0\}.
\tag{1}
\]

**Theorem.** For every such coefficient pair,

\[
\dim\mathcal Z_q(B,C)
\le M-g(p)A<M-n^2,
\tag{2}
\]

where

\[
g(p)=
\frac{(p+2)(147p^3+262p^2+145p+21)}
{2(p+1)(2p+3)(3p+2)(13p+14)}
>\frac34.
\tag{3}
\]

Consequently, the union of these zero-product families over all independent ordered coefficient pairs has dimension strictly less than $M-n$.

The outputs in (1) are not required to be independent or factorless for this bound. Adding those restrictions can only reduce the dimension.

## Degeneration

**Lemma.** Every two-dimensional subspace of $\Lambda^2V$ has $\operatorname{GL}(V)$-orbit closure containing

\[
P_0=\langle xy,xz\rangle
\tag{4}
\]

for three independent vectors $x,y,z$. Moreover,

\[
\dim\mathcal Z_q(B,C)\le\dim\mathcal Z_q(xy,xz).
\tag{5}
\]

**Proof.** Work in the projective Grassmannian $\operatorname{Gr}(2,\Lambda^2V)$. A Borel subgroup has a fixed point in every nonempty projective orbit closure. Such a fixed two-plane is invariant under the diagonal torus, so it is spanned by two exterior basis monomials. Invariance under upper triangular substitutions makes those two monomials a downward-closed set of two pairs of indices. The only such set is $\{\{1,2\},\{1,3\}\}$. Thus (4) is the unique Borel-fixed two-plane.

For the dimension assertion, let $\mathcal S$ be the tautological rank-two bundle on the Grassmannian. The outputs form the bundle $\operatorname{Hom}(\mathcal S,\Lambda^qV)$. In a local basis $B,C$ of $\mathcal S$, an output map has values $h,d$, and the two conditions are exactly $Bd-Ch=0$ and $hd=0$. A change of basis multiplies each expression by its determinant, using that $q$ is odd. The conditions therefore define a closed cone in this bundle. Its projectivization is proper over the Grassmannian, so fiber dimension is upper semicontinuous. The general linear group identifies fibers along an orbit; passage to its closure gives (5). Affine cone dimensions differ from their nonempty projectivizations by one, and the zero-only case causes no exception. $\square$

## Carrier expansion

Fix $V=\langle x,y,z\rangle\oplus W$, with $\dim W=m$, and set $B=xy$, $C=xz$. Decompose the outputs by their degree in $x,y,z$.

The carrier-degree-two part of $Bd=Ch$ forces the degree-zero coefficients of both outputs to vanish because $xy,xz$ are independent. Its carrier-degree-three part gives the normal form

\[
\begin{aligned}
h={}&xP+yQ+zR
+xy\alpha+xz\beta+yz\gamma+xyz\eta,\\
d={}&xS+yT-zQ
+xy\delta+xz\varepsilon+yz\zeta+xyz\theta,
\end{aligned}
\tag{6}
\]

where

\[
\begin{gathered}
P,Q,R,S,T\in\Lambda^pW,\\
\alpha,\beta,\gamma,\delta,\varepsilon,\zeta\in\Lambda^{p-1}W,\\
\eta,\theta\in\Lambda^{p-2}W.
\end{gathered}
\]

All six middle coefficients and both final coefficients are unrestricted by $Bd=Ch$. The degree $p$ is even, so the five leading coefficients commute. The carrier-degree-two part of $hd=0$ is

\[
Q^2+RT=0,\qquad PQ+RS=0,\qquad PT-QS=0.
\tag{7}
\]

These are the three minors of

\[
\begin{pmatrix}R&Q&P\\-Q&T&S\end{pmatrix}.
\]

The carrier-degree-three part is the single equation

\[
P\zeta+R\delta+Q(\alpha-\varepsilon)+T\beta-S\gamma=0.
\tag{8}
\]

There are no further equations: any product of larger carrier degree vanishes. In particular $\eta,\theta$ are free, and (8) retains every interaction between the leading and middle coefficients.

Write

\[
b=\binom m{p-1},\qquad c=\binom m{p+1},\qquad
d_+=\binom m{p+2},\qquad d_-=\binom m{p-2}.
\tag{9}
\]

For a leading tuple $f=(P,Q,R,S,T)$, let $r(f)$ be the rank of

\[
L_f:(\Lambda^{p-1}W)^5\longrightarrow\Lambda^{2p-1}W,
\qquad (u_i)\longmapsto\sum_{i=1}^5 f_i u_i.
\tag{10}
\]

The five combinations $\zeta,\delta,\alpha-\varepsilon,\beta,\gamma$ range independently. Hence (8), as an equation on the six middle coefficients, has rank exactly $r(f)$. Its fiber dimension, including the two final coefficients, is

\[
6b-r(f)+2d_-.
\tag{11}
\]

## Rank estimate

We use the following elementary tensor inequality twice. Give a trilinear tensor $\tau$ Hermitian inner products, and let $Q_1,Q_2,Q_3$ be the commuting orthogonal restriction projections for three subspaces on which $\tau$ vanishes. Then

\[
Q_1+Q_2+Q_3\le 2I+Q_1Q_2Q_3
\]

and $Q_1Q_2Q_3\tau=0$. Taking the inner product with $\tau$ bounds the sum of its three normalized projected squared norms by $2$.

For a tensor obtained from top wedge, the Gram operator in each exterior slot is scalar. In an exterior basis, different basis vectors in a fixed slot have disjoint coefficient supports, and each basis vector participates in the same number of disjoint partitions of the index set. A scalar Gram operator therefore makes that slot's normalized contribution equal to the subspace dimension divided by the slot dimension.

There is also a general constant-rank tangent constraint. If $M_f$ is the linear map defined by a tensor and $Y$ is a smooth constant-rank stratum of its coefficient parameter, then

\[
\tau(T_fY,\ker M_f,\ker M_f^{\mathsf t})=0.
\tag{12}
\]

Indeed, differentiate $M_f u(f)=0$ for a local kernel section and pair with a left-kernel vector. Constant rank supplies such sections spanning the kernel.

Apply this to

\[
\tau((f_i),(u_i),v)=\sum_{i=1}^5\operatorname{top}(f_i u_i v),
\tag{13}
\]

whose three slot dimensions are $5A,5b,d_+$. All three Gram operators are scalar, including the direct-sum index in the first two slots. On a constant-rank-$r$ stratum, the kernel and left kernel have dimensions $5b-r$ and $d_+-r$. Thus (12) and the projection inequality give

\[
\frac{\dim Y}{5A}+\frac{5b-r}{5b}+\frac{d_+-r}{d_+}\le2,
\]

or

\[
\boxed{\quad\dim Y\le\Delta r,\qquad
\Delta=\frac Ab+\frac{5A}{d_+}
=\frac{(p+1)(13p+14)}{2p(2p+1)}.\quad}
\tag{14}
\]

This applies to any subvariety of the rank stratum, in particular to tuples satisfying (7). It estimates the rank of the entire map (10), rather than separately estimating its five summands.

## Leading coefficient

Let $\mathcal Y\subset(\Lambda^pW)^5$ be the zero locus (7). We next prove

\[
\boxed{\quad\dim\mathcal Y\le D_0,
\qquad D_0=\frac{5(4p+3)}{2(3p+2)}A.\quad}
\tag{15}
\]

Rename the five coefficients as $(b_0,a,e,H,D)$ so that the minors are

\[
b_0e+a^2,\qquad b_0D+aH,\qquad aD-eH.
\]

An invertible rescaling of $a$, followed by a rescaling of the first equation, changes these to

\[
Q_1=\frac{b_0e+a^2/2}{\sqrt2},\qquad
Q_2=b_0D+\frac{aH}{\sqrt2},\qquad
Q_3=\frac{aD}{\sqrt2}-eH.
\tag{16}
\]

Let $N_j$ be their symmetric polar matrices on $\mathbb C^5$. Their disjoint matrix supports give

\[
\sum_{j=1}^3N_jN_j^*=\frac38 I_5,
\qquad
\bigl(\langle N_i,N_j\rangle\bigr)_{i,j}
=\operatorname{diag}\left(\frac38,\frac34,\frac34\right).
\tag{17}
\]

For clarity, $N_1$ has entries $1/(2\sqrt2)$ in positions $(b_0,e),(e,b_0),(a,a)$; $N_2$ has entries $1/2$ in the symmetric $(b_0,D)$ positions and $1/(2\sqrt2)$ in the symmetric $(a,H)$ positions; $N_3$ has entries $1/(2\sqrt2)$ in the symmetric $(a,D)$ positions and $-1/2$ in the symmetric $(e,H)$ positions. These entries prove (17) directly.

Tensor the polar matrices with top wedge on the exterior slots of degrees $p,p,p+1$. The resulting polar tensor has two input slots of dimension $5A$ and a third slot of dimension $3c$. After normalizing its squared norm to one, each input Gram operator is $I/(5A)$, while the third-slot Gram eigenvalues are

\[
\frac1{5c},\qquad\frac2{5c},\qquad\frac2{5c},
\tag{18}
\]

each repeated $c$ times.

Let $Y$ be a smooth constant-rank stratum of $\mathcal Y$, and let $\rho$ be the rank of the polar map at $f\in Y$. Its kernel $K$ has dimension $5A-\rho$. Since the defining equations are quadratic and vanish on $Y$,

\[
T_fY\subseteq K,\qquad \dim Y\le5A-\rho.
\tag{19}
\]

Its left kernel $J$ has codimension $\rho$ in the third slot. By (18), the normalized projected squared norm on $J$ is at least $1-2\rho/(5c)$. The constant-rank tangent constraint (12) and the projection inequality therefore give

\[
\frac{\dim Y}{5A}+\frac{5A-\rho}{5A}
+1-\frac{2\rho}{5c}\le2,
\]

so

\[
\dim Y\le\left(1+\frac{2A}{c}\right)\rho.
\tag{20}
\]

Maximizing the smaller of (19) and (20), and using $c/A=(2p+1)/(p+1)$, proves (15). This argument uses the actual tangent space of each reduced stratum; it does not require that the displayed equations generate a reduced ideal or form a complete intersection.

## Fiber dimension

On a rank-$r$ stratum of $\mathcal Y$, equations (14) and (15) give

\[
\dim Y\le\min(D_0,\Delta r).
\]

Adding the exact fiber dimension (11), and using $\Delta>1$, yields

\[
\begin{aligned}
\dim\mathcal Z_q(xy,xz)
&\le6b+2d_-+\max_r\bigl[\min(D_0,\Delta r)-r\bigr]\\
&\le6b+2d_-+\left(1-\frac1\Delta\right)D_0.
\end{aligned}
\tag{21}
\]

This includes all varying leading coefficients, all solutions of the coupled middle equation, and both free final coefficients. No choice of a fixed translate replaces their union.

Pascal's identity gives

\[
M=\binom{m+3}{p+1}=c+3A+3b+d_-.
\tag{22}
\]

Substituting (9), (14), and (15) into (21) and subtracting from (22) gives exactly the gap $g(p)A$ in (3). The dimension estimate for every independent pencil follows from (5).

## Uniform comparison

The numerator of $g(p)-3/4$, with denominator

\[
4(p+1)(2p+3)(3p+2)(13p+14),
\]

is

\[
60p^4+119p^3-201p^2-410p-168.
\]

Writing $t=p-4\ge0$, this numerator becomes

\[
60t^4+1079t^3+6987t^2+19054t+17952>0.
\tag{23}
\]

Thus $g(p)>3/4$ uniformly. Since $m=3p+1\ge13$ and $p\ge4$ lies below the middle binomial degree,

\[
\begin{aligned}
\frac34A
&\ge\frac34\binom m4
=\frac{(m-2)(m-3)}{16}\binom m2\\
&>6\binom m2
=3m(m-1)
>(m+3)^2=n^2.
\end{aligned}
\tag{24}
\]

The last inequality is $2m^2-9m-9>0$, valid throughout $m\ge13$. Equations (23) and (24) establish the strict inequality in (2).

Finally, the space of ordered quadratic coefficients has dimension $2\binom n2$. Therefore the incidence and its image in the output-pair space satisfy

\[
\dim\bigcup_{B,C\text{ independent}}\mathcal Z_q(B,C)
\le2\binom n2+M-g(p)A
<M-n.
\tag{25}
\]

No additional pencil-basis parameter is required: the ordered coefficient pair already supplies that basis.

## Scope

The [quadratic-coefficient identity](zero-product-regular-quadratic-coefficient.md) gives $B_i d=C_i h$ for each column of a pure-bivector top-input presentation. Any presentation having an independent column, or an independent linear combination of columns, is therefore covered by (25), irrespective of the number of top inputs or residual parameters. The earlier rank-at-least-six estimate remains stronger for the linear relation space alone because it does not use $hd=0$.

If every linear combination of coefficient columns has proportional entries, the hypothesis here is absent. Such a coefficient space can have a common output direction or a common bivector factor in its rank-one tensor description. The resulting equations can be $Bd=0$ or $Bh=Bd=0$ for a nonzero quadratic coefficient; they do not generally force independent outputs to become proportional. Their full zero-product incidences are treated separately by the [common quadratic-annihilator theorem](zero-product-common-quadratic-annihilator.md), for odd $q\ge5$, and the [one-quadratic-annihilator theorem](zero-product-one-quadratic-annihilator.md), whose moving-family conclusion holds for odd $q\ge7$. Presentations using lower-degree inputs remain outside these theorems.

Thus this result closes the independent quadratic coefficient-pencil branch. It does not by itself establish the full residual incidence bound or a new RC range.
