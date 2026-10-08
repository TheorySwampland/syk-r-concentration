# Strong quintic 25 spin-two repair

Date: 2026-10-06. Author: Lacia. Status: analytic theorem and conditional completion criterion, prepared for fresh review. The unit entry and input guide were read, and the Markdown style skill is applied. No invariant baseline with the required cohomology is asserted to exist. No differential matrix was constructed, no numerical rank trial or certificate replay was performed, and no input or previously frozen source was changed.

## Result

Write $V_j=\operatorname{Sym}^{2j}\mathbb C^2$ for the spin-$j$ representation, and put

$$
E=V_6\oplus S_1\oplus S_2\oplus S_3\oplus S_4,
\qquad S_i\cong V_1.
$$

Thus $\dim E=25$. For a quintic $C\in\Lambda^5E$, cohomology always means the actual exterior complex

$$
d_C=C\wedge-,
\qquad
H_C^a=\frac{\ker(d_C:\Lambda^aE\to\Lambda^{a+5}E)}
{\operatorname{im}(d_C:\Lambda^{a-5}E\to\Lambda^aE)}.
$$

The following statements are proved below.

* Every $SL_2$-invariant quintic $C$ has a fixed spin-$25$ module $W\cong V_{25}$ embedded in $H_C^{10}$. In particular, $h_C^{10}\ge51$, so no such invariant quintic is strong.
* An explicit rational physical quintic $\eta_2\in\Lambda^5E$, of spin two and weight zero, has nondegenerate paired restriction to $W$. After identifying $W$ with its dual by its invariant symmetric form, the restriction is a nonzero scalar multiple of $3J_z^2-650$.
* **Conditional completion:** suppose an actual invariant quintic $C_0$ satisfies $H_{C_0}^a=0$ for all $a<10$, and the displayed embedded $W$ is all of $H_{C_0}^{10}$. Then $C_0+t\eta_2$ is strong for generic $t$, with cohomology supported in degrees $11$ through $14$. If $C_0$ is rational, a rational $t$ can be chosen.

The conditional hypothesis concerns cohomology, not the entire radical of the degree-ten exterior pairing. Its incoming space $C_0\wedge\Lambda^5E$ remains in that radical and has dimension $\binom{25}{5}-1=53129$ under the stated hypothesis.

The representation-theoretic obstruction and repair do not require any previously constructed strong thirteen- or nine-dimensional form. The accepted [quintic strong21 assembly](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-so3-complete-baseline-and-strong21.md) is related motivation for separating an invariant baseline from a physical symmetry-breaking repair; it is not a premise of the theorem here. The earlier [invariant exterior ideal argument](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-so3-full-fusion-obstruction.md) is also related, but its standard-species hypothesis does not directly cover the representation used here.

## Representation

Use the standard rational polynomial model. On $V_j$, the vector

$$
x^{j+m}y^{j-m}
$$

has spin weight $m$, with $-j\le m\le j$. Let $u_m=x^{6+m}y^{6-m}$ denote the basis of $V_6$, and let $p_i,z_i,n_i$ be the weight $1,0,-1$ basis of $S_i$, represented by $x_i^2,x_iy_i,y_i^2$.

Decompose the physical space by the sign of its weight:

$$
E=E_+\oplus E_0\oplus E_-,
$$

$$
E_+=\langle u_1,\ldots,u_6,p_1,\ldots,p_4\rangle,
\quad
E_0=\langle u_0,z_1,\ldots,z_4\rangle,
\quad
E_-=\langle u_{-1},\ldots,u_{-6},n_1,\ldots,n_4\rangle.
$$

These spaces have dimensions $10,5,10$, respectively. Choose their ordered top wedges

$$
a_+\in\Lambda^{10}E_+,\qquad
a_-\in\Lambda^{10}E_-,
\qquad
\eta_z=u_0\wedge z_1\wedge z_2\wedge z_3\wedge z_4.
$$

Fix a nonzero rational volume functional $\nu:\Lambda^{25}E\to\mathbb C$. Its scalar normalization is immaterial. Every $SL_2$ representation has trivial determinant, so this volume is invariant.

The vector $a_+$ has spin weight

$$
1+2+3+4+5+6+4=25
$$

and is killed by the raising operator: raising any positive basis vector either gives zero or gives another basis vector already occupied in the wedge. It therefore generates an irreducible

$$
W=\langle SL_2\cdot a_+\rangle\cong V_{25}\subset\Lambda^{10}E.
\tag{1}
$$

The weight-$25$ space in $\Lambda^{10}E$ is one-dimensional, since its largest possible weight is obtained by occupying precisely all ten positive-weight vectors. Thus (1) is the unique top-spin copy. A Weyl representative sends $a_+$ to a nonzero multiple of $a_-$, so $a_-\in W$.

## Invariant obstruction

Consider the multidegree component using one vector from each of the five irreducible summands:

$$
\mathcal M
=V_6\wedge S_1\wedge S_2\wedge S_3\wedge S_4
\cong V_6\otimes V_1^{\otimes4}
\subset\Lambda^5E.
\tag{2}
$$

The largest spin in $V_1^{\otimes4}$ is four. Consequently

$$
\mathcal M^{SL_2}=0:
$$

an invariant in $V_6\otimes V_1^{\otimes4}$ would require a spin-six summand in $V_1^{\otimes4}$. Projection onto the multidegree component (2) is equivariant. Hence every invariant quintic has zero component in $\mathcal M$, in particular zero coefficient of $\eta_z$.

Every monomial in an invariant quintic has total weight zero. Such a monomial either uses both a positive and a negative coordinate, or uses only zero-weight coordinates. There is only one fivefold monomial of the latter kind, namely $\eta_z$, and its coefficient has just been shown to vanish. Thus every nonzero monomial of an invariant $C$ has a positive coordinate, and

$$
C\wedge a_+=0.
$$

By equivariance, $C\wedge W=0$.

This entire module consists of nonboundary classes. Indeed, the largest spin weight in $\Lambda^5E$ is

$$
6+5+4+3+2=20.
$$

Thus $\Lambda^5E$ has no spin-$25$ summand. For invariant $C$, the incoming map $C\wedge-:\Lambda^5E\to\Lambda^{10}E$ is equivariant, so its image cannot contain the irreducible $W$. Semisimplicity gives

$$
W\cap(C\wedge\Lambda^5E)=0.
$$

We have proved the coefficient-independent injection

$$
\boxed{W\hookrightarrow H_C^{10},\qquad h_C^{10}\ge51.}
\tag{3}
$$

Exterior duality also gives $h_C^{15}\ge51$. This is an obstruction to the specified invariant family, not to generic quintics on $25$ variables.

## Physical repair

Let $\mathsf E,\mathsf F,\mathsf H$ be the standard $SL_2$ raising, lowering, and weight operators, with

$$
[\mathsf H,\mathsf E]=2\mathsf E,\qquad
[\mathsf H,\mathsf F]=-2\mathsf F,\qquad
[\mathsf E,\mathsf F]=\mathsf H.
$$

Use the Casimir normalization

$$
\mathcal C
=\frac14\mathsf H^2+\frac12(\mathsf E\mathsf F+\mathsf F\mathsf E),
$$

which acts on $V_j$ by $j(j+1)$. All matrices of these operators are rational in the chosen polynomial bases.

Every spin in $\mathcal M$ lies between two and ten: first decompose $V_1^{\otimes4}$ into spins at most four, then tensor with spin six. On this particular component, the polynomial

$$
P_2
=\prod_{j=3}^{10}
\frac{\mathcal C-j(j+1)}{6-j(j+1)}
\tag{4}
$$

is exactly the projection onto all copies of spin two. Define the actual physical quintic

$$
\boxed{\eta_2=P_2\eta_z\in\mathcal M\subset\Lambda^5E.}
\tag{5}
$$

Equation (4) is asserted to be the projector on $\mathcal M$; its behavior on the other multidegree components of $\Lambda^5E$ is irrelevant. The quintic (5) is rational and has weight zero, because the Casimir commutes with $\mathsf H$.

### Nonzero projection

There is a direct nonvanishing check which does not construct a coefficient matrix. Ordinary polynomial multiplication is an equivariant map

$$
V_1^{\otimes4}\longrightarrow V_4,
\qquad
z_1\otimes z_2\otimes z_3\otimes z_4
\longmapsto x^4y^4.
$$

Compose this with the eighth transvectant $V_6\otimes V_4\to V_2$, in the convention

$$
(f,g)_8
=\sum_{i=0}^8(-1)^i\binom8i
\left(\partial_x^{8-i}\partial_y^if\right)
\left(\partial_x^i\partial_y^{8-i}g\right).
$$

At $f=x^6y^6$ and $g=x^4y^4$, the second factor vanishes unless $i=4$. Therefore

$$
(x^6y^6,x^4y^4)_8
=\binom84
\left(\frac{6!}{2!}\right)^2(4!)^2x^2y^2
\ne0.
\tag{6}
$$

This equivariant map to spin two is nonzero on $\eta_z$, so its spin-two projection is nonzero:

$$
P_2\eta_z\ne0.
$$

### Nonzero restriction

For $\eta\in\Lambda^5E$, define the symmetric paired restriction

$$
B_\eta(x,y)=\nu(\eta\wedge x\wedge y),
\qquad x,y\in W.
\tag{7}
$$

Symmetry follows from the even degree ten of both arguments. The map $\eta\mapsto B_\eta$ is equivariant.

Equip the irreducible summands of $E$ with their positive definite $SU_2$-invariant Hermitian metrics, mutually orthogonally, and use the induced metric on exterior powers. The chosen weight bases are orthogonal. The monomial $a_+\wedge a_-$ occupies every nonzero-weight coordinate, so for a fixed $\kappa\ne0$,

$$
B_\eta(a_+,a_-)=\kappa\langle\eta,\eta_z\rangle.
\tag{8}
$$

Here the Hermitian form is taken linear in the first argument, and $\kappa$ includes the volume, wedge sign, and norm normalization.

The Casimir is self-adjoint for this metric, and (4) is an orthogonal projector on $\mathcal M$. Equations (6) and (8) give

$$
B_{\eta_2}(a_+,a_-)
=\kappa\langle P_2\eta_z,\eta_z\rangle
=\kappa\|P_2\eta_z\|^2
\ne0.
\tag{9}
$$

Thus the actual physical spin-two component has nonzero restriction to $W$. This argument does not infer nonzero restriction merely from the dimension of a representation space.

### Nondegenerate restriction

The integer-spin module $W\cong V_{25}$ has a nondegenerate invariant symmetric bilinear form $g$. Use it to identify (7) with an endomorphism $A_\eta$ by

$$
g(A_\eta x,y)=B_\eta(x,y).
$$

The spin-two summand in $\operatorname{End}(V_{25})$ occurs with multiplicity one, and its weight-zero line is spanned by

$$
Q=3J_z^2-25\cdot26\,\mathrm{id},
\qquad J_z=\frac12\mathsf H.
$$

For an elementary normalization check, $\mathsf E^2$ is a highest-weight vector of spin two for the commutator action, and

$$
[\mathsf F,[\mathsf F,\mathsf E^2]]
=3\mathsf H^2-4\mathcal C
=4Q
$$

on $V_{25}$. This proves the displayed description of the weight-zero line.

The operator $A_{\eta_2}$ has spin two and weight zero, and is nonzero by (9). Consequently it is a nonzero scalar multiple of $Q$. Its eigenvalues, up to that common nonzero scalar, are

$$
3m^2-650,\qquad m=-25,-24,\ldots,25.
$$

None is zero: $3m^2$ is divisible by three, whereas $650$ is not. Therefore

$$
\boxed{B_{\eta_2}|_W\ \text{is nondegenerate}.}
\tag{10}
$$

The polynomial projection (4), rather than an abstract freely chosen matrix on $W$, defines the physical repair.

## Conditional completion

Assume now that an actual invariant quintic $C_0$ satisfies

$$
H_{C_0}^a=0\quad(a<10),
\qquad
W\xrightarrow{\;\cong\;}H_{C_0}^{10},
\tag{11}
$$

where the map in (11) is the literal inclusion proved in (3). No existence claim for (11) is made.

### Induced first-order map

Since $C_0$ and $\eta_2$ both have odd exterior degree five,

$$
(C_0\wedge-)(\eta_2\wedge-)
+(\eta_2\wedge-)(C_0\wedge-)=0.
$$

Thus $\eta_2\wedge-$ sends $C_0$-cycles to cycles and boundaries to boundaries, inducing

$$
\mu_{\eta_2}:H_{C_0}^{10}\longrightarrow H_{C_0}^{15}.
\tag{12}
$$

The volume pairing descends to a perfect pairing on exterior cohomology in complementary degrees. One way to see this is that, up to the exterior sign, the transpose of $d_C$ in one degree is $d_C$ in the complementary degree; kernels and incoming images are therefore orthogonal complements. The paired matrix of (12) is precisely (7) on the representatives $W$. Equation (10) consequently makes (12) an isomorphism.

This pairing is well defined on the boundary quotient. For $b=C_0\wedge u$ and $x$ a $C_0$-cycle,

$$
\nu(\eta_2\wedge b\wedge x)=0,
$$

because moving $C_0$ next to $x$ gives $C_0\wedge x=0$. Hence the first-order form annihilates the old incoming image against every old cycle.

### Maximal minor

For completeness, a direct minor argument promotes (12) to an actual deformation result while retaining the moving incoming space.

Let

$$
L=\Lambda^{10}E,\qquad
A(t)(x,y)=\nu((C_0+t\eta_2)\wedge x\wedge y).
$$

Let $B_0=C_0\wedge\Lambda^5E$. The assumptions $H_{C_0}^0=H_{C_0}^5=0$ give

$$
b:=\dim B_0=\binom{25}{5}-1,
$$

since the kernel in degree five is precisely the line spanned by $C_0$. Under (11),

$$
\operatorname{rad}A(0)=B_0\oplus W.
\tag{13}
$$

Choose a fixed vector-space complement $T$ to $B_0$ in $L$, containing $W$. The restriction $K(0)=A(0)|_T$ has radical exactly $W$. Choose a complement $U$ to $W$ in $T$; its restricted form $K_U$ is nondegenerate. In this decomposition,

$$
K(t)=A(t)|_T
=
\begin{pmatrix}
K_U+tP&tR_1\\
tR_1^{\mathsf T}&tR
\end{pmatrix},
\qquad R=B_{\eta_2}|_W.
$$

The Schur complement gives

$$
\det K(t)
=t^{51}\det(K_U)\det(R)+O(t^{52}).
\tag{14}
$$

Its leading coefficient is nonzero by (10). Thus (14) is a nonzero determinant polynomial of size $\dim L-b$; it is not a determinant of the full ambient pairing.

The incoming map $(C_0+t\eta_2)\wedge-:\Lambda^5E\to L$ has rank $b$ on a nonempty open set of parameters containing zero. Indeed a rank-$b$ minor is nonzero at zero, while for every nonzero quintic its own span lies in its degree-five kernel, giving the universal upper bound $b$. Denote this moving image by $B(t)$. Since every odd quintic squares to zero,

$$
B(t)\subseteq\operatorname{rad}A(t).
$$

Where that incoming rank remains $b$ and (14) is nonzero, these bounds coincide:

$$
\operatorname{rank}A(t)\ge\dim L-b,
\qquad
\operatorname{rank}A(t)\le\dim L-\dim B(t)=\dim L-b.
$$

Therefore $\operatorname{rad}A(t)=B(t)$ and

$$
H_{C_0+t\eta_2}^{10}=0.
\tag{15}
$$

This proves maximal rank modulo the incoming image; the full degree-ten pairing remains singular.

### Remaining degree

For each $a<10$, the condition $H_{C_0+t\eta_2}^a=0$ is open in $t$ and holds at zero by (11). Explicitly, it is a rank condition on the block-diagonal combination of the incoming and outgoing differential matrices, whose rank sum is at most $\dim\Lambda^aE$ because $d^2=0$. Finitely many such open conditions can be intersected with the nonvanishing condition (14) and the incoming-rank condition above.

Their intersection is a nonempty Zariski-open subset of the parameter line. There all cohomology through degree ten vanishes. Exterior duality in dimension twenty-five gives vanishing from degree fifteen onward, so

$$
\boxed{\operatorname{supp}H_{C_0+t\eta_2}\subseteq[11,14]}
\tag{16}
$$

for generic $t$. If $C_0$ is rational, every matrix and determinant used above is rational, and the excluded set of parameters is finite; rational $t$ outside it exist.

## Scope

The obstruction (3), the explicit physical construction (5), and its nondegenerate restriction (10) are unconditional statements about the specified representation. The implication (11) $\Rightarrow$ (16) is also proved, with the incoming boundary space retained at every step.

What remains missing is an actual invariant $C_0$ satisfying (11). The proof neither supplies that baseline nor shows that its only cohomological defect is the protected $51$-dimensional module. It does not claim full invertibility of a degree-ten exterior matrix, an actual strong25 witness, or a new RC dimension.

The spin-two nonvanishing and quadrupole calculation received an independent component audit during derivation, including a separate harmonic-product route to the same nonzero physical restriction. This is not a fresh review of the complete source, its conditional hypothesis, or its maximal-minor assembly.
