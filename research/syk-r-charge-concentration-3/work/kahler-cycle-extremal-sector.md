# The extremal sector of a common Kähler cycle body

Date: 2026-10-28. Status: the uniform actual block-rank witness below proves that the pure holomorphic and antiholomorphic annihilator mechanism does not persist throughout the common Kähler family. It also identifies the precise limit of bidegree-only arguments in the old U-degree-one sector. It does not prove vanishing of the other body kernels, critical Tor, or full cohomology.

The unit [entry](../ENTRY.md) was reread in full. The diagonal Boolean specialization is already excluded in the stated range by [pfaffian-boolean-obstruction.md](pfaffian-boolean-obstruction.md); that theorem is accepted input and is not rechecked here. The scalar net below is the actual odd-cycle net of [spin-cycle-net.md](spin-cycle-net.md), with all Pfaffian components retained. No finite parameter enumeration or numerical rank calculation is used.

## Common complex structure and the old annihilator sector

Let $q=2h+1$ with $h\ge2$, and put $L=q+1=2h+2$. Fix

$$
Z_{\mathbb C}=V\oplus\overline V,
\qquad\dim V=L,
\qquad W=Z_{\mathbb C}\oplus\mathbb Cz.
$$

Choose three positive Hermitian $(1,1)$ forms $B_1,B_2,B_3$ for this one complex structure. In fixed dual bases, write their Hermitian matrices as $H_1,H_2,H_3$. The conventional common factor $i$ in a real Kähler form is absorbed in the fixed coefficient identification; it has no effect on the kernel statements below.

Let $U$ have dimension q and let the actual ternary alternating net be

$$
\Omega(x)=\sum_{j=1}^3x_jA_j,
\qquad
\Omega(B)=\sum_{j=1}^3A_j\otimes B_j.
$$

Use the complete Pfaffian form

$$
\Psi=\exp(\Omega(B))\omega_U=\sum_{k=0}^hP_k,
\qquad C=\eta+\Psi,
\qquad\eta\in\Lambda^qW.
\tag{1}
$$

The extremal source is

$$
\mathsf S_+=U\otimes\Lambda^{L-1}V
\subseteq\Lambda^{q+1}(U\oplus W).
\tag{2}
$$

On this source, $P_0$ vanishes because its U factor is the full volume. For $k\ge2$, the body part of $P_k$ has type $(k,k)$, so its product with $\Lambda^{L-1}V$ has holomorphic degree $L-1+k>L$ and is zero. The only surviving Pfaffian equation is therefore $P_1$.

Through the exterior-volume identifications

$$
\Lambda^{L-1}V\simeq V^*\otimes\det V,
\qquad
\Lambda^{q-1}U\simeq U^*\otimes\det U,
$$

this equation is exactly the actual square block map

$$
\boxed{\mathsf F=\sum_{j=1}^3A_j\otimes H_j:
U\otimes V^*\longrightarrow U^*\otimes\overline V,}
\tag{3}
$$

up to fixed nonzero volume signs. It is not the scalar value of $\Omega$ at a point. Its repeated matrix coefficients are retained.

For $q\ge5$, the $P_1$ output has U degree $q-1$, whereas $\eta\mathsf S_+$ has U degree one. These are distinct direct summands. Thus

$$
\ker(C|_{\mathsf S_+})\subseteq\ker\mathsf F,
\tag{4}
$$

for every full choice of $\eta$. The antiholomorphic source
$\mathsf S_-=U\otimes\Lambda^{L-1}\overline V$ has the conjugate-transposed counterpart of (3).

## A fixed positive noncommuting triple

Since L is even, take

$$
H_1=I_L,
\qquad
H_2=X=\bigoplus_{a=1}^{h+1}
\begin{pmatrix}1&0\\0&2\end{pmatrix},
$$

$$
H_3=Y=\bigoplus_{a=1}^{h+1}
\begin{pmatrix}2&1\\1&2\end{pmatrix}.
\tag{5}
$$

All three matrices are positive Hermitian, and their coefficient span has dimension three. The third has genuine off-diagonal entries. Moreover

$$
\boxed{YX-XY=
\bigoplus_{a=1}^{h+1}
\begin{pmatrix}0&1\\-1&0\end{pmatrix},}
\tag{6}
$$

so this commutator is invertible for every h in the stated range.

This triple is outside the simultaneous Boolean Darboux family. Relative to the nonsingular form $B_1$, a family of forms diagonal on the same Darboux pairs has commuting relative endomorphisms $B_1^{-1}B_j$. For (5), their commutator has the nonzero blocks (6), together with the corresponding dual blocks. Noncommutation is invariant under a simultaneous change of basis.

## The literal odd-cycle equations

Index the q edges and vertices by $0,\ldots,q-1$ with the cyclic orientation of the accepted cycle net. Begin with the coefficient specialization

$$
\ell_0=x_1,\qquad\ell_1=x_2,\qquad\ell_2=x_3,
\qquad\ell_i=x_1\quad(3\le i\le q-1).
\tag{7}
$$

This temporary coefficient point is used only to prove that the actual determinant polynomial is nonzero. The genuine ternary net is obtained below by perturbing inside the same edge-parameter space.

At (7), the block matrix (3) is the q-cycle skew matrix with edge blocks

$$
L_0=I_L,\quad L_1=X,\quad L_2=Y,
\quad L_i=I_L\ (i\ge3).
$$

For a column $(v_0,\ldots,v_{q-1})$, its exact row equations are

$$
L_i v_{i+1}-L_{i-1}v_{i-1}=0,
\tag{8}
$$

with cyclic indices. Set $w=v_2$. Every equation except the row at vertex 2 forces

$$
v_0=Xw,\qquad v_1=Yw,
$$

$$
v_{2a}=Yw\quad(2\le a\le h),
\qquad
v_{2a+1}=Xw\quad(1\le a\le h-1).
\tag{9}
$$

For example, the first distinguished row gives $v_0=Xv_2$, the row after the Y edge gives $v_4=Yv_2$, and the remaining identity edges alternate these two strings. The closing row identifies the odd string with $v_0$, and the row at vertex zero identifies the even string with $v_1$. These are symbolic equations for every odd cycle of the stated length.

The remaining row is exactly

$$
Yv_3-Xv_1=(YX-XY)w=0.
$$

Conversely (9) satisfies all rows whenever this equation holds. Therefore

$$
\boxed{\ker\mathsf F\simeq\ker(YX-XY).}
\tag{10}
$$

Equations (6) and (10) prove that (3) is invertible at (7), uniformly in h. This is a literal elimination of the actual block-cycle equations, rather than a scalar Lefschetz replacement or a numerical rank certificate.

## Perturbation to the genuine ternary cycle net

For the fixed body triple (5), the determinant of (3) is a polynomial in the q ternary edge coefficient rows. It is nonzero at (7), so invertibility persists in a real Euclidean neighborhood of that point.

The condition that every three edge rows are independent is the complement of finitely many nonzero determinant polynomials in the same parameter space. Its real points are dense. The invertibility neighborhood therefore contains actual coefficient rows satisfying every three-row condition. The edge forms can also be kept inside the positive Hermitian cone: each edge block at (7) is positive definite, and that condition is open. If desired, all edge coefficient coordinates can be made strictly positive by choosing small positive perturbations of the zero entries before avoiding the finite determinant loci.

Thus there is a genuine ternary cycle net, with the exact correlated matching-product Pfaffians of [spin-cycle-net.md](spin-cycle-net.md), for which (3) is invertible and all three body generators remain in one Kähler cone. The scalar height-three condition is imposed at this perturbed point; it is not falsely attributed to the repeated-edge point (7).

Because the construction is real, the antiholomorphic block has the same invertibility property. Consequently the actual full differential satisfies

$$
\boxed{\ker C\cap(\mathsf S_+\oplus\mathsf S_-)=0
\quad\text{for every }\eta\in\Lambda^qW}
\tag{11}
$$

at these genuine cycle-body parameters.

The incoming image is also accounted for. Since C has odd exterior degree, $C^2=0$. Any incoming element that belonged to the subspace in (11) would be a cycle there, hence zero. Thus no hidden incoming quotient changes the conclusion in this sector.

## What bidegree alone can force in U degree one

Consider the full U-degree-one source with body bidegree $(r,s)$ satisfying
$r+s=L-1$. Its $P_1$ target has body bidegree $(r+1,s+1)$ and U degree $q-1$. Their dimensions are equal:

$$
\boxed{
q\binom Lr\binom Ls
=q\binom L{r+1}\binom L{s+1},
\qquad r+s=L-1.}
\tag{12}
$$

Thus these bidegrees by themselves do not force a positive kernel for $P_1$. Moreover, bidegree alone kills every $P_k$ with $k\ge2$ exactly at the two extremal pairs $(L-1,0)$ and $(0,L-1)$. If $r,s\ge1$, then $r,s\le L-2$, and the $P_2$ target $(r+2,s+2)$ still lies within the body range. Its vanishing cannot be inferred from occupation count.

The witness (11) eliminates both extremal sectors where the old higher-Pfaffian annihilation argument would have applied automatically. Therefore the Boolean U-degree-one mechanism has no extension to the entire common Kähler family based only on bidegree, scalar odd-skew kernels, or positivity of the three forms.

This does not classify the interior bidegree kernels, sectors with other U degrees, or the spectator sectors. Their actual compound maps, trace corrections, and incoming quotients remain necessary. In particular it does not assert that $T=\Lambda^2\Omega(B)$, $T-\Omega c/h$, or $T-\Omega c/(h-1)$ have the same rank, nor that a positive Kähler basis makes any critical Tor vanish. The accepted diagonal Boolean cohomology obstruction remains unchanged and applies to its own smaller family.
