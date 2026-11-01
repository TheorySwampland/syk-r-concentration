# The exact block-arrow compound transfer

Date: 2026-11-01. Status: the full block elimination, explicit transfer coefficients, and uniform fixed-bottom obstruction below have complete derivations, pending independent review. They retain arbitrary moving or ramified kernel sources. They do not prove that the body commutator observations are realized as independent higher normal equations, and do not prove generic compound injection or RC.

The [entry](../ENTRY.md) was reread in full. This note supplies an actual-net interface for the [joint body detector](label-two-higher-jet.md), using the accepted [primitive defect identity](axial-star-schur.md) and [positive-label body rank theorem](body-commutator-rank.md). No physical parameter instance or numerical rank is used.

## The body normalization

Let $\mathcal B=M_{s,2c}[s+c-1]$, where $c\ge1$, and let $\mathcal B_+$ be its degree-two target. Choose body coordinates $t,u,v$ for which multiplication by $t^2$ is an isomorphism $\mathcal B\to\mathcal B_+$. Write

$$
\phi(q)=(t^2)^{-1}(q\wedge-),\qquad q\in S_2\langle t,u,v\rangle,
$$

and put

$$
A=\phi(tu),\quad B=\phi(tv),\quad
X=\phi(u^2),\quad C=\phi(uv),\quad Z=\phi(v^2),\quad\phi(t^2)=I.
\tag{1}
$$

The map $\phi$ is a linear evaluation of quadratic polynomials in actual body multiplication. It is not an algebra homomorphism. In particular, $X$ need not equal $A^2$, and $C$ need not equal either $AB$ or $BA$.

Let $\mathcal P$ denote the middle primitive body, and retain the actual maps

$$
L_u=\Pi u,\quad L_v=\Pi v:\mathcal B\to\mathcal P,
\qquad
R_u=(t^2)^{-1}u,\quad R_v=(t^2)^{-1}v:\mathcal P\to\mathcal B.
$$

The accepted primitive factorization is

$$
\boxed{
X-A^2=R_uL_u,\quad
C-AB=R_uL_v,\quad
C-BA=R_vL_u,\quad
Z-B^2=R_vL_v.}
\tag{2}
$$

Consequently $[A,B]=R_vL_u-R_uL_v$. Every operator in (2) is supported on Lefschetz spin one. For the full positive-label module, $\dim\mathcal P=s+1$ and $\operatorname{rank}[A,B]=2(s+1)$.

## The literal compound block

Split the auxiliary space as $U=\mathbb Ce_0\oplus W$, where $\dim W=2h$, and consider the actual alternating net

$$
\Omega=
\begin{pmatrix}
0&\ell^{\mathsf T}\\
-\ell&M
\end{pmatrix},
\qquad
M=tJ+uK+vL,\qquad
\ell=ua+vb.
\tag{3}
$$

Here $J,K,L$ are alternating matrices on $W$, $J$ is nonsingular, and $a,b$ are constant columns. All entries of (3) are coefficients of the same three alternating matrices on $U$. The notation uses fixed bases to identify their column spaces; every construction is equivariant under the corresponding auxiliary basis changes.

In fact (3) is a normal form on a dense open of the full actual-net space. The coefficient of $t$ in a generic odd alternating net has rank $2h$. Choose $e_0$ in its kernel and a complement $W$, then put its nondegenerate restriction into the fixed form $J$ by an auxiliary congruence. Its star entries are now zero, while the unrestricted $u,v$ coefficients have exactly the two arbitrary stars $a,b$ and the two arbitrary alternating bottom matrices $K,L$ in (3). Thus retaining unrestricted $K,L,a,b$ in this note does not impose a sparse-family restriction on the generic-net problem.

Use $\Lambda^2U=(e_0\wedge W)\oplus\Lambda^2W$. For a column $a$, let

$$
\iota_a(w_1\wedge w_2)=(a^{\mathsf T}w_1)w_2-(a^{\mathsf T}w_2)w_1,
$$

and write $(a\wedge M)w=a\wedge Mw$. Then direct expansion of the two exterior factors gives

$$
\boxed{
\Lambda^2\Omega=
\begin{pmatrix}
\ell\ell^{\mathsf T}&M\iota_\ell\\
-\ell\wedge M&\Lambda^2M
\end{pmatrix}.}
\tag{4}
$$

Indeed $\Omega e_0=-\ell$ and $\Omega w=(\ell^{\mathsf T}w)e_0+Mw$. Their wedge is

$$
e_0\wedge\ell(\ell^{\mathsf T}w)-\ell\wedge Mw.
$$

The same expansion on $w_1\wedge w_2$ gives the upper-right term $M\iota_\ell$ and the lower-right term $\Lambda^2M$. Thus (4) is the ordinary compound, not a corrected compound or an independently chosen quadratic block matrix.

Apply the actual body evaluation (1) entrywise and write

$$
P=\phi(\ell\ell^{\mathsf T}),\quad
H=\phi(M\iota_\ell),\quad
G=\phi(\ell\wedge M),\quad
D=\phi(\Lambda^2M).
\tag{5}
$$

On the open where $D$ is invertible, the complete normalized compound kernel is exactly

$$
\boxed{
\ker\Lambda^2\Omega
\xrightarrow{\sim}
\ker\mathcal S,\qquad
\mathcal S=P+HD^{-1}G,\qquad
w\longmapsto(w,D^{-1}Gw).}
\tag{6}
$$

This follows by solving the second block equation $-Gw+Dz=0$ and substituting into the first. No source coefficient is held constant in (6). It is an isomorphism over every coefficient field where $D$ is invertible and over the formal power-series ring around $M=tJ$, because $D_0=\Lambda^2J\otimes I$ is invertible. It therefore also holds after any ramified substitution of the deformation parameters. The eliminated exterior-square component is the entire component $\Lambda^2W\otimes\mathcal B$.

For comparison only, if $\phi$ were a multiplicative evaluation into a field, the Schur complement would vanish identically. In that commutative setting,

$$
(\Lambda^2M)^{-1}(\ell\wedge Mw)=M^{-1}\ell\wedge w,
\qquad \ell^{\mathsf T}M^{-1}\ell=0,
$$

so $M\iota_\ell(\Lambda^2M)^{-1}(\ell\wedge M)=-\ell\ell^{\mathsf T}$. The nonzero actual operator (6) therefore measures the failure of multiplicativity created by the complete body quotient. This comparison is not used to replace any actual body map.

## All independent star coefficients still leave a uniform kernel

First fix the entire bottom block to $M=tJ$, while allowing every entry of $a,b$ to vary. Put $\sigma=a^{\mathsf T}J^{-1}b$. In this case

$$
H=(J\iota_a)\otimes A+(J\iota_b)\otimes B,
\qquad
G=(a\wedge J)\otimes A+(b\wedge J)\otimes B,
$$

and $D=\Lambda^2J\otimes I$. The auxiliary identity

$$
J\iota_c(J^{-1}d\wedge w)
=(c^{\mathsf T}J^{-1}d)Jw-d(c^{\mathsf T}w)
$$

then evaluates (6) completely:

$$
\boxed{
\begin{aligned}
\mathcal S_0={}&aa^{\mathsf T}\otimes(X-A^2)
+bb^{\mathsf T}\otimes(Z-B^2)\\
&{}+ab^{\mathsf T}\otimes(C-BA)
+ba^{\mathsf T}\otimes(C-AB)
+\sigma J\otimes[A,B].
\end{aligned}}
\tag{7}
$$

Every body factor in (7) is one of the primitive defects (2). Thus the whole star family remains supported on Lefschetz spin one, even though all of its $4h$ star coefficients are independently variable.

More precisely, suppose $\sigma\ne0$, the open generic case. A symplectic basis change on $W$, together with a nonzero rescaling of $e_0$, reduces the pair to $a=e_1$, $b=f_1$ and

$$
J|_{\langle e_1,f_1\rangle}=
\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad\sigma=-1.
$$

On the complementary symplectic space $W_0$, (7) is $-J|_{W_0}\otimes[A,B]$. On the two-dimensional distinguished auxiliary plane, its full block is

$$
\boxed{
\begin{pmatrix}
R_uL_u&R_uL_v\\
R_vL_u&R_vL_v
\end{pmatrix}
=
\begin{pmatrix}R_u\\R_v\end{pmatrix}
\begin{pmatrix}L_u&L_v\end{pmatrix}.}
\tag{8}
$$

The accepted body theorem makes the row in (8) surjective onto $\mathcal P$ and its column injective. Therefore, on every full $M_{s,2c}$ with $c\ge1$,

$$
\boxed{
\operatorname{rank}\mathcal S_0=(2h-2)\,2(s+1)+(s+1)
=(4h-3)(s+1).}
\tag{9}
$$

This is the full generic rank throughout the fixed-bottom star family, with the full symplectic body multiplicity restored by tensoring. It is not merely the rank of a first derivative in that family.

The same auxiliary normalization of $a,b$ is allowed in the full family with unrestricted $K,L$. It merely transforms those two actual bottom matrices by the same congruence. Therefore, on a dense open of the full net space, the two stars can be fixed to these canonical edges from the outset. The independent star coordinates do not supply extra generic normal directions after auxiliary congruence is removed; their effect is absorbed into the transformed internal matrices.

For label two, $\dim\mathcal B=3\binom{s+2}{2}$, so the exact generic nullity is

$$
\boxed{
\dim\ker\Lambda^2\Omega
=2h\,3\binom{s+2}{2}-(4h-3)(s+1)
=(s+1)(3hs+2h+3)>0.}
\tag{10}
$$

Special star parameters cannot have a smaller nullity, by rank semicontinuity. Thus arbitrary independent star coefficients with a fixed symplectic bottom do not realize enough higher body observations to prove injection at any label-two depth. Internal bottom-edge variation is necessary for this proposed bridge. This is a restriction on the family (3) with $K=L=0$, not on a generic full ternary alternating net.

## Every higher transfer coefficient in the actual internal variation

Even after the stars have been fixed, part of the apparent internal freedom is still an auxiliary coordinate change. For an arbitrary constant column $\beta\in W$, take

$$
G_\beta=
\begin{pmatrix}1&\beta^{\mathsf T}\\0&I_W\end{pmatrix}.
$$

The congruence $\Omega\mapsto G_\beta^{\mathsf T}\Omega G_\beta$ fixes the entire $t$ coefficient and both star columns, and changes precisely

$$
\boxed{
K\longmapsto K+\beta a^{\mathsf T}-a\beta^{\mathsf T},
\qquad
L\longmapsto L+\beta b^{\mathsf T}-b\beta^{\mathsf T}.}
\tag{10a}
$$

This follows by multiplying the three block matrices in (3). The two shifts use the same $\beta$ and are actual alternating matrices. They are not two independently available internal controls.

The complete compound transforms by

$$
\phi(\Lambda^2\Omega')
=(\Lambda^2G_\beta)^{\mathsf T}
\phi(\Lambda^2\Omega)(\Lambda^2G_\beta).
$$

In the star/exterior-square splitting, $\Lambda^2G_\beta$ is the constant upper-triangular matrix with diagonal identity and upper-right block $\iota_\beta$. Thus every moving or ramified kernel vector is transported by an invertible constant transformation, without imposing an extra body equation. In particular, on the common open where the old and new bottom blocks $D,D'$ are invertible,

$$
\boxed{\det\mathcal S'=
\frac{\det D}{\det D'}\det\mathcal S.}
\tag{10b}
$$

Indeed the determinant of the full compound is unchanged by this determinant-one congruence, while block elimination gives $\det\phi(\Lambda^2\Omega)=\det D\det\mathcal S$. Formula (10b) is an exact identity of rational functions of the actual net parameters. Consequently the internal shifts (10a) cannot improve the generic rank or yield additional independent detector equations merely because their formal walk expansions contain new monomials.

Now let

$$
M_\epsilon=tJ+\epsilon(uK+vL),\qquad\ell=ua+vb.
$$

Write $D=D_0+\epsilon D_1+\epsilon^2D_2$, $H=H_0+\epsilon H_1$, and $G=G_0+\epsilon G_1$. All coefficients are explicit:

$$
\begin{aligned}
D_0={}&\Lambda^2J\otimes I,\\
D_1={}&(J_1K_2+K_1J_2)|_{\Lambda^2W}\otimes A
+(J_1L_2+L_1J_2)|_{\Lambda^2W}\otimes B,\\
D_2={}&\Lambda^2K\otimes X
+(K_1L_2+L_1K_2)|_{\Lambda^2W}\otimes C
+\Lambda^2L\otimes Z,\\
H_0={}&J\iota_a\otimes A+J\iota_b\otimes B,\\
H_1={}&K\iota_a\otimes X+(K\iota_b+L\iota_a)\otimes C+L\iota_b\otimes Z,\\
G_0={}&a\wedge J\otimes A+b\wedge J\otimes B,\\
G_1={}&a\wedge K\otimes X+(a\wedge L+b\wedge K)\otimes C+b\wedge L\otimes Z.
\end{aligned}
\tag{11}
$$

The subscripts $1,2$ refer to the two auxiliary tensor positions before restriction to $\Lambda^2W$. Every coefficient in (11) uses the same four actual auxiliary data $K,L,a,b$ and the same six body multipliers (1).

Put $E_i=D_0^{-1}D_i$ and $Q_j=D_0^{-1}G_j$. The exact formal transfer is

$$
\boxed{
\mathcal S(\epsilon)=P+
(H_0+\epsilon H_1)
\sum_{r\ge0}(-\epsilon E_1-\epsilon^2E_2)^r
(Q_0+\epsilon Q_1).}
\tag{12}
$$

At any prescribed order only finitely many words occur. The body factors appear in the displayed order and cannot be reordered. Formula (12) is consequently an exact walk expansion in actual coefficients; its quadratic steps include $X,C,Z$, with their defects from (2), as well as the linear normalized steps $A,B$.

Scaling all star entries by an independent parameter $\delta$ changes $P,H,G$ by $\delta^2,\delta,\delta$, respectively. Therefore the whole transfer is exactly $\delta^2\mathcal S(\epsilon)$. The star scale creates no additional higher normal equations by itself.

## The moving-source equation still required

For a formal source $w(\epsilon)=\sum_{j\ge0}\epsilon^jw_j$, write $\mathcal S(\epsilon)=\sum_{i\ge0}\epsilon^i\mathcal S_i$. The necessary and sufficient equations are

$$
\boxed{\sum_{i=0}^{n}\mathcal S_iw_{n-i}=0\qquad(n\ge0).}
\tag{13}
$$

The other source component is uniquely $D(\epsilon)^{-1}G(\epsilon)w(\epsilon)$ by (6). Equation (13) also applies after a ramified reparameterization. The successive obstruction is the class of the higher response after every lower repair has been retained; it is not simply $\mathcal S_nw_0$.

The joint body-detection theorem says that the family $[A,B]A^k$ and $[A,B]BA^k$ has zero common kernel in label two. Equations (11)--(13) identify what an actual realization proof must establish: a permitted choice of the original skew matrices must make the successive repaired transfer conditions force those observations on its leading source. The fixed-bottom theorem (10) shows that freely varying only the star entries cannot do this. No argument here establishes the required condition for the unrestricted internal matrices $K,L$; independent compound entries or the omission of the repair terms in (13) would change the problem.
