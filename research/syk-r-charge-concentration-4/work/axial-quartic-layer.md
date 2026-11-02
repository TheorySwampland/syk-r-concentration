# The quartic axial normal reaches the second Lefschetz layer

Date: 2026-11-01. Status: the full bulk two-layer block and its exact rank below have complete derivations; independent review is pending. In every body module $M_{s,2c}$ with $c\ge2$, the repaired fourth normal has rank $4(s+1)$ at each auxiliary index $|a|>3$. It removes the spin-one residual and the three-generator part of spin two in that block. The remaining spin-two part and every higher spin are retained. This is not an all-depth injection theorem.

The [entry](../ENTRY.md) was read in full. The inputs are the [repaired quartic bulk formula](axial-quartic-bulk.md), the [exact body quartic transition](body-quartic-cancellation.md), and the [actual two-variable annihilator module](body-middle-quotient.md). No finite physical-parameter enumeration or numerical rank computation is used. The Markdown style skill is applied to this record.

## Full body subspace and pairing

Fix $M=M_{s,2c}$ with $c\ge2$, set $m=s+c$ and $p=s+1$, and retain the critical body $\mathcal B=M_{m-1}$. Let $e=y$. Write $P_0\subset M_m$ for the full middle primitive space, of dimension $p$, and use the established maps

$$
L_i=\Pi_0i,\qquad R_i=(e^2)^{-1}i|_{P_0},
\qquad A=(e^2)^{-1}ex,\quad B=(e^2)^{-1}ez.
$$

Put

$$
\mathcal C=[A,B],\qquad
I=\operatorname{im}\mathcal C=\operatorname{im}(R_x,R_z),
\qquad K=\ker\mathcal C\cap\mathcal B_{J=1}.
$$

Then $\mathcal B_{J=1}=I\oplus K$, with dimensions $2p$ and $p$. The maps

$$
W=AR_z-BR_x:P_0\xrightarrow{\sim}K,
\qquad N=L_xB-L_zA=-W^*
\tag{1}
$$

are the actual middle-crossing isomorphisms. Throughout this note, $*$ uses the nondegenerate Frobenius pairings, not a positivity assumption.

The body transition theorem supplies three pure spin-two maps

$$
U=AR_x,\qquad H_2=\tfrac12(AR_z+BR_x),\qquad Z_2=BR_z,
\tag{2}
$$

with exact highest-string values

$$
\boxed{e^3U=x^2|_{P_0},\qquad e^3H_2=xz|_{P_0},\qquad
e^3Z_2=z^2|_{P_0}.}
\tag{3}
$$

For example, $e^3AR_x=e^2xR_x=x^2$. Each map has zero spin-one part by the body transition identities, and is killed by $e^4$, so no higher Lefschetz part is present.

## The entire second primitive layer

Let $T=\mathbb C[x,z]$ and $\mathcal A=\operatorname{Ann}_M(y)$. The proved actual annihilator structure gives, because $c\ge2$,

$$
\mathcal A_{m+2}=T_2P_0\oplus T_1Q_0,
\qquad Q_0=(zE-xF)P_0,
\tag{4}
$$

with both multiplication maps injective. Their dimensions are respectively $3p$ and $2p$. The map $e^3$ identifies the full critical spin-two part with $\mathcal A_{m+2}$. Hence

$$
\boxed{R_2=(U,H_2,Z_2):P_0^{\oplus3}\hookrightarrow\mathcal B_{J=2}}
\tag{5}
$$

is jointly injective, and its image is precisely the inverse image of $T_2P_0$ under $e^3$.

The two summands in (4) have disjoint flavor-weight congruence classes modulo four. The invariant pairing is nondegenerate on each summand, since it is nondegenerate on the full spin-two part and pairs opposite weights. In particular, the adjoint $R_2^*$ is onto, and its kernel is exactly the inverse image of $T_1Q_0$. This statement retains the full spin-two multiplicity space, rather than identifying only three selected columns.

## Complete commutator after quotienting the first image

The exact identity

$$
[B^2,A^2]=-B\mathcal CA-BA\mathcal C-\mathcal CAB-A\mathcal CB
\tag{6}
$$

controls the whole body output in the first Schur cokernel $\mathcal B/I$.

On $K$, the body transition theorem gives the literal equality

$$
[B^2,A^2]|_K=-H_2N\in\mathcal B_{J=2}.
\tag{7}
$$

On spin two, taking adjoints of (2) gives

$$
L_xA=U^*,\qquad L_zB=Z_2^*,\qquad
L_zA=L_xB=H_2^*.
\tag{8}
$$

The last equality follows also from $N|_{J=2}=0$. Substitution in (6), discarding only its explicit $I$-valued term $-\mathcal CAB$, yields

$$
[B^2,A^2]|_{J=2}\equiv
-WH_2^*+UZ_2^*-Z_2U^*
\pmod I.
\tag{9}
$$

There is no omitted higher-spin component in this equation. The images of $AR_i$ and $BR_i$ lie in spins one and two by the established body transition theorem.

Finally, (6) vanishes modulo $I$ on every $J\ge3$ source. Such a source has the form $e^2u$. The identities $Ae^2u=exu$ and $Be^2u=ezu$ imply $\mathcal CAe^2u=\mathcal CBe^2u=0$, because $\mathcal C$ kills every multiple of $e$. Also $\mathcal Ce^2u=0$. The only remaining term of (6) lies in $I$.

Thus the full induced body commutator on $\ker L$, modulo $I$, is supported on $K\oplus\mathcal B_{J=2}$, with block matrix

$$
\boxed{
[B^2,A^2]\equiv
\begin{pmatrix}
0&-WH_2^*\\
-H_2N&UZ_2^*-Z_2U^*
\end{pmatrix}.}
\tag{10}
$$

Both the higher-spin mixing and the entire source killed by this matrix have now been specified.

## The repaired fourth normal and its exact rank

Let the auxiliary spin be $h\ge2$, write $k=h(h+1)$, and fix an auxiliary central index $a$ with $|a|>3$. The repaired quartic bulk theorem gives the actual fourth obstruction, after quotienting the preceding images,

$$
\mathcal F_a=d_a[B^2,A^2]-\kappa_aWN,
\qquad
d_a=\frac{k(k-2)a}{8},\qquad
\kappa_a=\frac{k^2}{2(a^2-1)}.
\tag{11}
$$

Every bulk source in $\ker L$ lies in the preceding cubic kernel. There is no cubic-normal image at these output indices. Therefore (11), with the body quotient $\mathcal B/I$, is the actual fourth normal on this entire bulk sector; it does not freeze the first source repair.

Combining (10) and (11), its only nonzero body block is

$$
\boxed{
\mathcal F_a|_{K\oplus\mathcal B_{J=2}}
=\begin{pmatrix}
-\kappa_aWN&-d_aWH_2^*\\
-d_aH_2N&d_a(UZ_2^*-Z_2U^*)
\end{pmatrix}.}
\tag{12}
$$

The $K$ block is invertible. Since $N=-W^*$, its Schur elimination changes the full spin-two block to

$$
\boxed{
d_a(UZ_2^*-Z_2U^*)+
\frac{d_a^2}{\kappa_a}H_2H_2^*
=R_2
\begin{pmatrix}
0&0&d_a\\
0&d_a^2/\kappa_a&0\\
-d_a&0&0
\end{pmatrix}
R_2^*.}
\tag{13}
$$

The middle matrix is invertible: $d_a$ and $\kappa_a$ are nonzero in the indicated range. By (5), its left factor is injective and its right factor is onto. Hence the complete spin-two Schur block has rank exactly $3p$ and kernel $\ker R_2^*$.

Consequently the actual bulk fourth normal has the exact rank

$$
\boxed{\operatorname{rank}\mathcal F_a=4(s+1)
\qquad(c\ge2,\ |a|>3).}
\tag{14}
$$

Its kernel is precisely the spin-two $T_1Q_0$ summand together with every $J\ge3$ part. To see that no hidden $K$ repair survives on that kernel, note that $R_2^*v=0$ implies $H_2^*v=0$, so the eliminated $K$ equation forces its $K$ component to be zero. The same argument identifies the retained cokernel. All higher-order work must therefore act on this complete remaining space.

The result is uniform in the full primitive multiplicity $P_0$. It identifies the next boundary selected by the actual deformation: the quartic block detects $T_2P_0$, while the next unresolved spin-two copy is exactly $T_1Q_0$. The later relations of these two actual $T$-modules have not been replaced by free modules beyond their proved degree range.

## The bulk is a direct summand of the actual fourth normal

The support statement can be made at the normal level, rather than inferred only from the original compound. Equip the full central source with the invariant auxiliary pairing times the body Frobenius pairing. In this pairing $p_a$ pairs only with $p_{-a}$. The actual normalized compound is self-adjoint, and its complementary auxiliary Schur elimination preserves self-adjointness. Thus every coefficient $\mathscr S_j$ is self-adjoint for this fixed pairing.

The image and kernel of $\mathscr S_2$ are complementary. On each nonexceptional auxiliary sector this is the proved body decomposition $I\oplus\ker L$. On the exceptional pair, the rank factorization is

$$
\binom{R_z}{-R_x}(L_x,-L_z).
$$

The row composed with the column is $L_xR_z+L_zR_x$, which is invertible: in the actual compact Hermitian metric it equals
$-\tfrac12(R_z^\dagger R_z+R_x^\dagger R_x)$ and is negative definite. Therefore the exceptional image also has zero intersection with the kernel. Since $\mathscr S_2$ is self-adjoint, both summands are nondegenerate for the bilinear pairing.

Choose $G_2$ to be the inverse of $\mathscr S_2$ on its image and zero on its kernel. This generalized inverse is self-adjoint. On every bulk image sector it is exactly $(ka)^{-1}\mathcal C^{-1}$, the inverse used in the explicit repair formula. Let $\mathcal K_2=\ker\mathscr S_2$, and view the cubic normal $\mathcal N_3$ as a symmetric form on $\mathcal K_2$. For $v,w\in\ker\mathcal N_3$, the fourth normal is the symmetric bilinear form

$$
\boxed{
\mathfrak F_4(v,w)
=\langle w,(\mathscr S_4-\mathscr S_3G_2\mathscr S_3)v\rangle.}
\tag{15}
$$

This formula retains the full moving-source correction. Indeed $v_1=-G_2\mathscr S_3v$ solves the preceding equation; any other repair differs by an element of $\mathcal K_2$, whose cubic image pairs to zero with $w\in\ker\mathcal N_3$. A further quadratic-image correction pairs to zero as well. The target is canonically the dual of $\ker\mathcal N_3$, equivalently the cubic cokernel. No assumption that the ambient pairing remains nondegenerate on $\ker\mathcal N_3$ is needed.

The entire source

$$
\mathcal V_{\mathrm{bulk}}
=\bigoplus_{3<|a|\le h}p_a\otimes\ker L
\tag{16}
$$

lies in $\ker\mathcal N_3$, and its ambient pairing is nondegenerate. The full column calculation (11)--(12) shows that its output has only the same auxiliary index. It therefore pairs to zero with every source in the remaining auxiliary sectors. Symmetry of (15) gives the reverse vanishing. Consequently (16) is a direct summand of the actual fourth normal, with the exact body block and kernel already proved above. This conclusion uses the normal-level pairing and the actual repair, not merely the symmetry of an unreduced matrix.

## A uniform actual-kernel bound through fourth order

For every positive even label, the [complete quartic boundary theorem](axial-quartic-boundary.md) proves that the spin-one compression on the entire residual spin-one space is invertible, of dimension $(2h-1)p$. The preceding quadratic and cubic normal ranks are $(4h-3)p$ and $4p$. These successive ranks add under formal Schur elimination. Therefore, for generic axial parameter $\lambda$ and $h\ge2$,

$$
\boxed{
\dim\ker(\Lambda^2\Omega_\lambda|_{\Lambda^2U\otimes\mathcal B})
\le 2h\dim\mathcal B-6hp
=2h\dim\mathcal B_{J\ge2}.}
\tag{17}
$$

The initial invertible auxiliary-complement block is already removed in this count; the central source has dimension $2h\dim\mathcal B$. Since $y:M_{m-2}\to\mathcal B$ is injective with image $\mathcal B_{J\ge2}$, the last term is also $2h\dim M_{m-2}$, with a negative graded piece interpreted as zero.

For $c\ge2$ and $h\ge3$, the isolated bulk fourth blocks have total rank $4(2h-6)p$. The remaining fourth boundary has an invertible spin-one compression of dimension $5p$: the two index-three copies and the three exceptional copies. Thus the complete fourth normal has rank at least $(8h-19)p$, including the case $h=3$ when the bulk is empty. Adding the earlier ranks gives the sharper actual bound

$$
\boxed{
\dim\ker(\Lambda^2\Omega_\lambda|_{\Lambda^2U\otimes\mathcal B})
\le 2h\dim\mathcal B-(12h-18)(s+1)
\qquad(c\ge2,\ h\ge3).}
\tag{18}
$$

These are uniform bounds on the actual complete channel kernel. A formal nonzero minor supplies the stated generic parameter open; no numerical rank certificate is used. Each bound tensors with the entire physical symplectic multiplicity factor. Equation (17) recovers the already established adjacent-channel injection when $s=0,c=1$, because no $J\ge2$ part then exists; no new claim about that closed channel is needed.

Neither inequality says that an arbitrary mixed kernel vector has zero spin-one projection. The corrected equations can express that projection in terms of higher-spin coordinates. The proof counts independent equations after retaining those repairs.

## Remaining boundary

The exceptional indices $|a|\le3$ belong to the separate [quartic boundary calculation](axial-quartic-boundary.md). Inverting a spin-one compression in those blocks does not authorize erasing its spin-two coupling. The present exact bulk rank also does not prove that a general mixed raw source has zero projection onto a chosen body summand: higher-order source repairs remain part of the same moving-kernel problem.

No all-depth induction, generic full-channel injection, eta-cohomology result, or RC statement follows yet. A potential continuation is to retain the canonical $T_1Q_0$ kernel above and compute its next actual obstruction, while keeping the exceptional auxiliary sectors and the relations that enter when the Lefschetz depth exceeds $c$.
