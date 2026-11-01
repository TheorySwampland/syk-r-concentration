# Exact quartic cancellation on the primitive commutator kernel

Date: 2026-11-01. Status: the universal body transition identities and quartic cancellation below have complete derivations, pending independent review. The projection of $[B^2,A^2]$ from the spin-one commutator kernel back to itself is identically zero in every positive even body label. Its full output is retained: it factors through Lefschetz spin two. This determines the body term in the separate quartic auxiliary Schur calculation without asserting that all higher-order survivors are removed.

The unit [entry](../ENTRY.md) was read in full before this axial continuation. The notation and actual full-module input are those of [body-commutator-rank.md](body-commutator-rank.md) and [primitive-cubic-map.md](primitive-cubic-map.md). No finite physical-parameter calculation or new matrix campaign is used.

## Full source and exact primitive maps

Fix $M=M_{s,2c}$ with $s\ge0,c\ge1$, put $m=s+c$, and retain the critical source $\mathcal B=M_{m-1}$. Let $e=y$, $f$ its Lefschetz lowering operator, and $[e,f]=H_y$, where $\mathcal B$ has weight $-2$.

The middle primitive space is $\mathcal P\subset M_m$, with projector $\Pi$. Put

$$
\begin{gathered}
A=(e^2)^{-1}ex,\qquad B=(e^2)^{-1}ez,\qquad
R_x=(e^2)^{-1}x|_{\mathcal P},\quad R_z=(e^2)^{-1}z|_{\mathcal P},\\
L_x=\Pi x,\qquad L_z=\Pi z,\qquad
\mathcal C=[A,B],\quad
\mathcal I=\operatorname{im}\mathcal C,\quad
\mathcal K=\ker\mathcal C\cap\mathcal B_{J=1}.
\end{gathered}
$$

The preceding results supply the orthogonal direct sum

$$
\mathcal B=\mathcal B_{J\ge2}\oplus\mathcal I\oplus\mathcal K,
$$

and the actual isomorphisms

$$
W=A R_z-B R_x:\mathcal P\xrightarrow{\sim}\mathcal K,
\qquad
N=L_xB-L_zA=-W^*.
\tag{1}
$$

Here $N|_{\mathcal K}$ is an isomorphism and $WN$ is invertible on $\mathcal K$. Adjoints use the nondegenerate primitive and critical pairings from the cited notes. Let $P_{\mathcal K}$ be the corresponding orthogonal projection.

## The actual short-root triple

Write $G_x=E$, $G_z=F$ for the flavor operators and define

$$
U_x=[f,E],\qquad U_z=[f,F].
$$

The required actual $\mathfrak{sp}_4$ brackets are

$$
\begin{gathered}
[f,U_i]=0,\qquad[e,U_i]=2G_i,\\
[E,U_x]=[F,U_z]=0,\qquad
[E,U_z]=[F,U_x]=-2f.
\end{gathered}
\tag{2}
$$

These normalizations agree with $[E,e]=x$, $[F,e]=z$, $[f,x]=-2E$, and $[f,z]=-2F$. For example, they can be read directly in the defining abstract symplectic matrix presentation $\left(\begin{smallmatrix}A&B\\ C&-A^{\mathsf T}\end{smallmatrix}\right)$: take $e$ and $f$ to have symmetric off-diagonal block $\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$, $E,F$ to have Levi blocks $E_{12},E_{21}$, and $x,z$ to have upper blocks $2E_{11},2E_{22}$. Then $U_x,U_z$ have lower blocks $2E_{22},2E_{11}$. This verifies a Lie algebra identity, not a physical-parameter matrix instance.

For $p\in\mathcal P$, the spin-one ladder identities give

$$
\boxed{R_i p=-\tfrac12U_i p.}
\tag{3}
$$

Indeed $eR_i p=-G_i p$ by the cubic-map theorem, and applying $f$ gives $2R_i p=-U_i p$.

Let $Q=fe|_{\mathcal B}$, whose spin-$J$ eigenvalue is $J(J+1)$. From $eT_i=(1-\Pi)i$, where $T_x=A,T_z=B$, one obtains $T_i=Q^{-1}fi$. Because $fR_jp=0$, equations (2)–(3) give

$$
\boxed{T_iR_jp=Q^{-1}G_iU_jp.}
\tag{4}
$$

## The symmetric transition has no spin-one part

Put $v=G_iU_jp$. Equations (2) imply

$$
fv=U_iU_jp,\qquad f^2v=0.
$$

At weight $-2$, this places $v$ entirely in spins one and two. On those two spins, $ef=Q-2$ has eigenvalues zero and four. Thus

$$
\begin{aligned}
\operatorname{pr}_{J=1}v
&=v-\tfrac14efv\\
&=\tfrac12(G_iU_j-U_iG_j)p.
\end{aligned}
\tag{5}
$$

Combining (4)–(5) yields

$$
\operatorname{pr}_{J=1}T_iR_jp
=\tfrac14(G_iU_j-U_iG_j)p.
$$

The symmetric sum in $i,j$ is zero: by (2), it is a multiple of $fp=0$, including the diagonal cases. Since the antisymmetric difference is exactly $W$, whose whole image lies in $\mathcal K$, we have the complete transition table

$$
\boxed{
\begin{aligned}
P_{\mathcal K}A R_x&=0,&
P_{\mathcal K}B R_z&=0,\\
P_{\mathcal K}A R_z&=\tfrac12W,&
P_{\mathcal K}B R_x&=-\tfrac12W.
\end{aligned}}
\tag{6}
$$

Taking adjoints gives the corresponding row table on $\mathcal K$:

$$
\boxed{
L_xA=0,\qquad L_zB=0,\qquad
L_zA=-\tfrac12N,\qquad L_xB=\tfrac12N.}
\tag{7}
$$

Every entry in these tables is an actual map on the complete primitive multiplicity space.

## The projected quartic commutator vanishes

Write $R=(R_x,R_z)$, $L=(L_x,L_z)^{\mathsf T}$, and
$\mathsf J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. The universal factorization is $\mathcal C=R\mathsf J L$.

On $\mathcal K$, the row identities (7) give

$$
\mathcal CA=\tfrac12R_xN,\qquad
\mathcal CB=\tfrac12R_zN.
\tag{8}
$$

The exact commutator expansion is

$$
[B^2,A^2]=-B\mathcal CA-BA\mathcal C
-\mathcal CAB-A\mathcal CB.
\tag{9}
$$

The second term vanishes on the source $\mathcal K$, and the third vanishes after projection to $\mathcal K$. The remaining projected terms, by (6)–(8), are

$$
P_{\mathcal K}B\mathcal CA=-\tfrac14WN,
\qquad
P_{\mathcal K}A\mathcal CB=\tfrac14WN.
$$

They cancel. Therefore

$$
\boxed{P_{\mathcal K}[B^2,A^2]|_{\mathcal K}=0}
\tag{10}
$$

for every $s\ge0,c\ge1$. No scalar coefficient in flavor $H$ remains in this projected operator; the cancellation is exact.

## The higher-spin output is retained explicitly

Set

$$
V=A R_z+B R_x:\mathcal P\longrightarrow\mathcal B.
$$

The spin-one projection of $V$ is zero by (6). Moreover the direct multiplication identities give

$$
\boxed{e^3V=2xz|_{\mathcal P},\qquad e^4V=0.}
\tag{11}
$$

At weight $-2$, the second identity permits only spins one and two. The first has just been removed, so $V$ lies entirely in $J=2$. In the actual enveloping algebra, (2)–(4) give the more precise formula

$$
\boxed{V=\tfrac1{12}eU_xU_z|_{\mathcal P}.}
\tag{12}
$$

Indeed the symmetric numerator in (4) is pure spin two, where $Q=6$, and $eU_xU_zp=2(EU_z+FU_x)p$.

There is also no omitted spin-one image in the remaining term of (9). The operator $AB$ preserves flavor weight. The weights of $\mathcal K$ are all congruent to $2s$ modulo four, while the image of $\mathcal C$ has weights congruent to $2s+2$. Since $\mathcal C$ kills every higher Lefschetz spin, this gives $\mathcal CAB|_{\mathcal K}=0$ literally. Hence the **full** output is

$$
\boxed{
[B^2,A^2]|_{\mathcal K}
=-\tfrac12VN
=-\tfrac1{24}eU_xU_zN,
\qquad\operatorname{im}\subset\mathcal B_{J=2}.}
\tag{13}
$$

Thus (10) does not discard an unknown coupling: its entire possible higher-spin coupling is the explicit map (13), and no $J\ge3$ component is present. The rank of $V$ is equivalent, by (11), to the rank of the actual multiplication $xz:\mathcal P\to M_{m+2}$; no vanishing or injection of that multiplication is assumed here.

## Use in the actual quartic Schur calculation

The separate [quartic bulk derivation](axial-quartic-bulk.md) retains both the raw fourth-order coefficient and the full repair through the image of the quadratic Schur term. If its indicated bulk diagonal block has the form

$$
P_{\mathcal K}\left\{
\frac{k(k-2)a}{8}[B^2,A^2]
-\frac{k^2}{2(a^2-1)}WN\right\}|_{\mathcal K},
\qquad k=h(h+1),
$$

then (10) reduces that block exactly to its second term. For the stated bulk range $|a|>3$, its scalar is nonzero and $WN$ is invertible by [primitive-cubic-map.md](primitive-cubic-map.md). The higher-spin coupling (13) remains part of the complete matrix when this invertible diagonal block is eliminated.

This body theorem supplies no assertion about the exceptional small auxiliary weights, later Schur coefficients, eta cohomology, incoming boundaries, or the full corrected Pfaffian differential. Every formula tensors with the full physical symplectic multiplicity of the body channel.
