# The primitive crossing has an exact compact Gram

Date: 2026-11-01. Status: the quadratic tensor, central norm, and primitive metric identities below have complete derivations; independent review is pending. They determine the inherited positive Hermitian Gram of the actual crossing $zE-xF$ and the exact scalar $NW$ in every positive even body label. The statement concerns restricted maps between the indicated primitive spaces; it does not assert that an ambient product of operators preserves those spaces or that a higher Schur recursion is already established.

The [entry](../ENTRY.md) was read in full. The actual body representation and root normalization are those of [the quartic body calculation](body-quartic-cancellation.md), and the complete primitive crossing is the map in [the cubic theorem](primitive-cubic-map.md). No physical-parameter instance, numerical rank calculation, or external scalar-to-matrix positivity principle is used.

## Two pairings and the actual normalization

Fix $M=M_{s,2c}$ with $s\ge0$, $c\ge1$, and $m=s+c$. Let $e=y$, $f$ its Lefschetz lowering operator, and $H_y=[e,f]$. The flavor operators satisfy $[E,F]=H$. Put

$$
U_x=[f,E],\qquad U_z=[f,F],\qquad
\mathcal D=zE-xF.
\tag{1}
$$

The middle primitive space is $P\subset M_m$, with orthogonal Lefschetz projector $\Pi$. In particular $eP=fP=0$. Its flavor character is

$$
\operatorname{ch}_H P=\sum_{i=0}^{s}t^{2s-4i}.
\tag{2}
$$

Throughout this note $\dagger$ denotes the positive Hermitian adjoint inherited from the actual compact exterior realization. It is distinct from the bilinear Frobenius adjoint $*$ used in the Schur notes. The normalization is

$$
\boxed{f=4e^\dagger,\qquad E^\dagger=F,
\qquad U_x^\dagger=4z,\quad U_z^\dagger=4x.}
\tag{3}
$$

Indeed $y$ is one half of a sum of orthonormal symplectic pairs, so its normalized Lefschetz lowering is four times its exterior adjoint. The flavor raising and lowering are adjoints in the orthonormal flavor basis. The last two identities follow by taking the adjoint of the defining commutators in (1). The actual finite body channel inherits this positive form.

Let $Q=\mathcal D P\subset M_{m+1}$. The previous theorem identifies $\mathcal D_P:=\mathcal D|_P:P\xrightarrow{\sim}Q$. Both spaces retain their inherited compact metrics. The expression $\mathcal D_P^\dagger\mathcal D_P$ below means the Gram of this restricted map, or equivalently $\Pi\mathcal D^\dagger\mathcal D|_P$. No invariance of $P$ under the ambient operator $\mathcal D^\dagger\mathcal D$ is presumed.

## An actual quadratic five-dimensional tensor

Define five quadratic enveloping operators

$$
\begin{aligned}
\mathcal V_+&=\mathcal D+eH,\\
\mathcal V_0&=[f,\mathcal V_+]
=(2-H_y)H+zU_x-xU_z,\\
\mathcal V_-&=\tfrac12[f,\mathcal V_0]
=E U_z-F U_x-fH,\\
\mathcal T_+&=(H_y-2)E+xf+eU_x,\\
\mathcal T_-&=(H_y-2)F+zf+eU_z.
\end{aligned}
\tag{4}
$$

The extra term $eH$ in $\mathcal V_+$ is essential. The operator $\mathcal D$ alone commutes with $x,z$ only on $\operatorname{Ann}(y)$, whereas $\mathcal V_+$ is an actual highest vector in the quadratic enveloping algebra.

Using the actual root brackets in the quartic body note gives the complete commutator table

$$
\begin{array}{c|ccccc}
&\mathcal V_+&\mathcal V_0&\mathcal V_-&\mathcal T_+&\mathcal T_-\\ \hline
[e,-]&0&2\mathcal V_+&\mathcal V_0&0&0\\
[f,-]&\mathcal V_0&2\mathcal V_-&0&0&0\\
[E,-]&0&2\mathcal T_+&0&0&-\mathcal V_0\\
[F,-]&0&-2\mathcal T_-&0&\mathcal V_0&0.
\end{array}
\tag{5}
$$

For example,

$$
[x,\mathcal D]=2ex,\qquad [x,eH]=-2ex,
\qquad [E,\mathcal D]=2eE-xH,
\qquad[E,eH]=xH-2eE,
$$

so both $x$ and $E$ kill $\mathcal V_+$ by commutation. The other entries follow from the same displayed root relations and Jacobi identities. Thus these five operators form the actual five-dimensional vector tensor under the adjoint $\mathfrak{sp}_4$ action. This assertion is established by (5), not inferred from a dimension count.

Their Hermitian adjoints, from (3)–(4), are

$$
\boxed{
\mathcal V_+^\dagger=-\tfrac14\mathcal V_-,\qquad
\mathcal V_0^\dagger=\mathcal V_0,\qquad
\mathcal V_-^\dagger=-4\mathcal V_+,
\qquad\mathcal T_+^\dagger=\mathcal T_-.}
\tag{6}
$$

## The positive central norm

Form the degree-four enveloping operator

$$
\boxed{
\mathcal Z
=-4(\mathcal V_-\mathcal V_++\mathcal V_+\mathcal V_-)
+2\mathcal V_0^2
+4(\mathcal T_-\mathcal T_++\mathcal T_+\mathcal T_-).}
\tag{7}
$$

Equation (5) proves that $\mathcal Z$ commutes with $e,f,E,F$. For instance, its $e$ commutator is the sum of
$-4(\mathcal V_0\mathcal V_++\mathcal V_+\mathcal V_0)$ and
$4(\mathcal V_+\mathcal V_0+\mathcal V_0\mathcal V_+)$, which cancel. Its $E$ commutator similarly cancels between the $\mathcal V_0^2$ term and the two $\mathcal T$ terms. Adjoints give the remaining two cases. These four root operators generate $\mathfrak{sp}_4$, so $\mathcal Z$ is central.

Equation (6) also gives the positive form of exactly the same operator:

$$
\boxed{
\mathcal Z
=16\mathcal V_+^\dagger\mathcal V_+
+2\mathcal V_0^\dagger\mathcal V_0
+\mathcal V_-^\dagger\mathcal V_-
+4\mathcal T_+^\dagger\mathcal T_+
+4\mathcal T_-^\dagger\mathcal T_-.}
\tag{8}
$$

This positivity uses the actual compact Hermitian form, not the middle Frobenius form.

## Its exact eigenvalue

The full body module has symplectic highest weight $(s+2c,s)$. Choose a unit highest vector $v$. It is killed by $e,x,z,E$, and

$$
H_yv=2mv,\qquad Hv=2cv.
\tag{9}
$$

Directly from (4) and the root brackets,

$$
\begin{aligned}
\mathcal V_+v&=0,&\mathcal T_+v&=0,\\
\mathcal V_0v&=-4c(m+1)v,&
\mathcal T_-v&=2(m+1)Fv,\\
\mathcal V_-v&=-U_xFv-2cfv.
\end{aligned}
\tag{10}
$$

For example $[z,U_x]=2(H_y-H)$ and $[x,U_z]=2(H_y+H)$ make the last two terms of $\mathcal V_0v$ equal $-4Hv$. Also $zfv=eU_zv=2Fv$, giving the displayed $\mathcal T_-$ value.

The compact norms needed for (10) are entirely fixed by the brackets:

$$
\begin{gathered}
\|Fv\|^2=2c,\qquad \|fv\|^2=8m,\\
\|U_xFv\|^2=32c(s+1),\qquad
\langle U_xFv,fv\rangle=16c.
\end{gathered}
\tag{11}
$$

For the third equality, use $U_x^\dagger=4z$ and
$zU_xFv=2(H_y-H)Fv=4(s+1)Fv$. For the cross term use $zfv=2Fv$. Consequently

$$
\|\mathcal V_-v\|^2=32c(c+1)(m+1),\qquad
\|\mathcal T_-v\|^2=8c(m+1)^2.
\tag{12}
$$

Substitution into (8), including the $\mathcal V_0$ term, gives the scalar by which this central operator acts:

$$
\boxed{\mathcal Z=32c(c+1)(m+1)(m+2)\,1_M.}
\tag{13}
$$

No physical spin or depth was specialized in this calculation.

## Exact middle crossing metric

The two operators $\mathcal T_\pm$ commute with the Lefschetz triple by (5). They therefore preserve its spin-zero space $P$, while shifting flavor weight by $\pm2$. The character (2) has no such shifted weight. Hence

$$
\mathcal T_+P=\mathcal T_-P=0.
\tag{14}
$$

For $p\in P$ the remaining components satisfy

$$
\mathcal V_+p=\mathcal Dp,\qquad
\mathcal V_0p=f\mathcal Dp,\qquad
\mathcal V_-p=\tfrac12 f^2\mathcal Dp.
\tag{15}
$$

The vector $\mathcal Dp$ is the top of a Lefschetz spin-one string, as already proved in the cubic theorem. With normalization (3),

$$
\|f\mathcal Dp\|^2=8\|\mathcal Dp\|^2,
\qquad
\|f^2\mathcal Dp\|^2=64\|\mathcal Dp\|^2.
\tag{16}
$$

Thus (8), (14), and (15) give

$$
\langle p,\mathcal Zp\rangle=48\|\mathcal Dp\|^2.
$$

Combining this with (13) and polarizing the Hermitian identity proves the exact Gram formula

$$
\boxed{
\mathcal D_P^\dagger\mathcal D_P
=\alpha_{s,c}\,1_P,
\qquad
\alpha_{s,c}=\frac23c(c+1)(m+1)(m+2).}
\tag{17}
$$

In particular the actual generator crossing is an isometry up to the one displayed positive scalar. This does not replace the inherited primitive metric by an arbitrarily chosen binary Cartan metric.

## Exact scalar in the critical Schur maps

Return to the critical map

$$
W=(e^2)^{-1}\mathcal D_P:P\longrightarrow K
$$

and the actual row $N=L_xB-L_zA=-W^*$ from the cubic theorem. The middle Frobenius adjoint of $\mathcal D$ is $-\mathcal D$: the two extra terms from commuting $E$ through $z$ and $F$ through $x$ cancel. Therefore

$$
\boxed{N=\Pi\mathcal D|_{M_{m-1}}.}
\tag{18}
$$

Indeed the critical Frobenius pairing is $G(u,v)=\langle u,e^2v\rangle$, so
$G(Wp,b)=\langle\mathcal Dp,b\rangle=-\langle p,\Pi\mathcal Db\rangle$.

On a spin-one top line, $e^2f^2=4$. Hence

$$
Wp=\tfrac14f^2\mathcal Dp=\tfrac12\mathcal V_-p.
\tag{19}
$$

The image of $eH$ is orthogonal to $P$, so (18)–(19) imply

$$
NW=\tfrac12\Pi\mathcal V_+\mathcal V_-|_P.
$$

Equation (6) and the spin-one norm in (16) give
$\Pi\mathcal V_+\mathcal V_-|_P=-4\alpha_{s,c}\,1_P$. Thus the actual Schur row-column product is exactly

$$
\boxed{
NW=-2\alpha_{s,c}\,1_P
=-\frac43c(c+1)(m+1)(m+2)\,1_P.}
\tag{20}
$$

The restricted compact Gram of $W$ is also explicit:

$$
\boxed{W^\dagger W=4\alpha_{s,c}\,1_P.}
\tag{21}
$$

Since $W:P\simeq K$, equation (20) gives $WN=-2\alpha_{s,c}\,1_K$. These are actual scalar operators with the retained isotropic $x,y,z$ normalization. They sharpen the previous invertibility statements without changing the definition of the bilinear adjoint $*$ or confusing it with $\dagger$.

## Remaining action requirement

The compact metric identity (17) and the exact scalar (20) add pairing data to the actual binary module reduction. They do not identify the compact metric on every deeper binary product, determine all reduced $A,B$ coefficients, or prove that a fully repaired axial Schur operator is conjugate to one for smaller $c$. Such a recursion still has to retain the higher Lefschetz images and the mixed-kernel repairs.
