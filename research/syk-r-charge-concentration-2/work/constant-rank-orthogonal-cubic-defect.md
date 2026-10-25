# Cubic jet defect in a constant-rank orthogonal bundle

Date: 2026-10-25. Author: Lacia research team.

Status: an exact symbolic family and a limitation of the bundle-only approach, awaiting independent review. Constant rank, the orthogonal twist, complete quadratic generation, vanishing in degrees zero and one, and a common double zero do not improve the general cubic lower growth to quadratic growth. The complete first-jet defect in the family below has dimension $\binom{r+2}{3}$ and generic image rank $r$. This is not a balanced exterior coefficient. Its base has dimension $r+2$, so it does not settle the actual regime where the projective base dimension is much larger than bounded endpoint nullity. The [unit entry](../ENTRY.md) was reread in full. No finite physical instance, enumeration, or numerical rank computation is used. The Markdown style skill was applied.

The preceding [higher-rank note](balanced-kernel-higher-rank-constraint.md#formal-symmetry-does-not-remove-cubic-growth) retained formal symmetry and a double zero but lost constant rank at the chosen point. The present construction retains the bundle conditions and computes the entire jet defect.

## Shifted linear pencil

Fix $R\ge3$, put $V=\mathbb C^{R+2}$ with basis $e_0,\ldots,e_{R+1}$, and let

$$
S=\mathbb C[x_0,\ldots,x_R].
$$

On $\mathbb P^R$, define the two covector rows

$$
a(x)=\sum_{i=0}^R x_i e_i^*,
\qquad
b(x)=\sum_{i=0}^R x_i e_{i+1}^*.
\tag{1}
$$

They are independent at every nonzero $x$. Indeed, $a=0$ forces $x=0$; if $b=\lambda a$, its first coordinate gives $\lambda x_0=0$. For $\lambda=0$, $b=0$ already forces $x=0$. For $\lambda\ne0$, the subsequent coordinates successively force every $x_i=0$.

Consequently there is an exact sequence of vector bundles

$$
0\longrightarrow\mathcal E\longrightarrow
V\otimes\mathcal O
\xrightarrow{(a,b)}\mathcal O(1)^2
\longrightarrow0,
\qquad \operatorname{rank}\mathcal E=R.
\tag{2}
$$

The associated graded kernel has no constant vector. It also has no linear vector. To see the latter directly, write a hypothetical vector as $(\ell_0,\ldots,\ell_{R+1})$. The equation $\sum_{i=0}^R x_i\ell_i=0$ makes the coefficient matrix $A$ of $(\ell_0,\ldots,\ell_R)$ skew-symmetric. The equation $\sum_{i=0}^R x_i\ell_{i+1}=0$ gives

$$
A_{i+1,j}=A_{i,j+1}\qquad(0\le i,j\le R-1).
\tag{3}
$$

Thus $A$ is constant along each antidiagonal. It is therefore symmetric as well as skew-symmetric, so $A=0$. The second equation now gives $x_R\ell_{R+1}=0$, completing the assertion. Hence

$$
H^0(\mathcal E)=H^0(\mathcal E(1))=0.
\tag{4}
$$

## Complete quadratic generator

Define

$$
M(x)=\iota_{b(x)}\iota_{a(x)}:
\Lambda^3V\longrightarrow V.
\tag{5}
$$

Its image is contained in the kernel of both rows. For every nonzero $x$, the image is exactly $\mathcal E_x$: contraction by two independent covectors maps $\Lambda^3V$ onto their common kernel. Thus (5) gives a surjective bundle map

$$
\Lambda^3V\otimes\mathcal O\longrightarrow\mathcal E(2).
\tag{6}
$$

The map from its constant parameter space to quadratic polynomial vectors is injective. Indeed, if $M(x)\theta=0$, fix a remaining index $k$ and put $C_{ij}=\theta_{ijk}$. Comparison of coefficients of $x_i x_j$ gives

$$
C_{i,j+1}=C_{i+1,j}\qquad(0\le i,j\le R),
\tag{7}
$$

where the diagonal case says $C_{i,i+1}=0$. The skew-symmetric matrix $C$, now indexed from $0$ to $R+1$, is constant on antidiagonals, so it vanishes. Since this holds for every $k$, $\theta=0$.

These are all quadratic sections. The degree-one part of the row map in (2) has source and target of the same dimension:

$$
(R+2)(R+1)=2\binom{R+2}{2}.
$$

Its kernel is zero by (4), so it is surjective. Multiplication by polynomials makes every higher-degree part surjective too. In degree two this gives

$$
\begin{aligned}
h^0(\mathcal E(2))
&=(R+2)\binom{R+2}{2}-2\binom{R+3}{3}\\
&=\binom{R+2}{3}.
\end{aligned}
\tag{8}
$$

Together with injectivity, this identifies $H^0(\mathcal E(2))$ with $\Lambda^3V$ through (5). No resolution theorem is needed for the calculation.

## Orthogonal completion

Dualizing (2) gives

$$
0\longrightarrow\mathcal O(-1)^2
\longrightarrow V^*\otimes\mathcal O
\longrightarrow\mathcal E^*\longrightarrow0.
\tag{9}
$$

Thus $\mathcal E^*$ is globally generated and $H^0(\mathcal E^*)=V^*$. Since $R\ge3$, the intermediate cohomology of line bundles in (9) also gives

$$
H^0(\mathcal E^*(-1))=H^0(\mathcal E^*(-2))=0.
\tag{10}
$$

Put

$$
\mathcal K=\mathcal E\oplus\mathcal E^*(-2),
\qquad
A=V\oplus(\Lambda^3V)^*.
\tag{11}
$$

The first summand embeds in $V\otimes\mathcal O$ by (2), and the second embeds in $(\Lambda^3V)^*\otimes\mathcal O$ by dualizing (6) and twisting by $-2$. This gives a subbundle $\mathcal K\subseteq A\otimes\mathcal O$ of constant rank $2R$. The hyperbolic pairing supplies

$$
\mathcal K\cong\mathcal K^*(-2).
\tag{12}
$$

Its quadratic generator map is the symmetric block matrix

$$
\kappa(x):A^*=V^*\oplus\Lambda^3V\longrightarrow A,
\qquad
\kappa(x)=
\begin{pmatrix}
0&M(x)\\
M(x)^{\mathsf T}&0
\end{pmatrix}.
\tag{13}
$$

It has rank $2R$ at every projective point. By (8)--(9), it identifies $A^*$ with the complete space $H^0(\mathcal K(2))$ and generates that bundle everywhere. Equations (4) and (10) give

$$
H^0(\mathcal K)=H^0(\mathcal K(1))=0.
\tag{14}
$$

The construction also remains a kernel of a linear matrix. The second summand in (11) is the kernel of

$$
(a\wedge-,b\wedge-):
(\Lambda^3V)^*\otimes\mathcal O
\longrightarrow
(\Lambda^4V)^*\otimes\mathcal O(1)^2.
\tag{15}
$$

For independent $a,b$, that kernel is $a\wedge b\wedge V^*$, which is the image of $M^{\mathsf T}$ and has dimension $R$. Hence the direct sum of (2) and (15) is the required linear kernel presentation. Its polynomial kernel is saturated.

## Complete double-zero defect

Let $p=[1:0:\cdots:0]$. The complete space of parameters whose quadratic sections have zero first jet at $p$ is

$$
T_p=\{u\in A^*:j_p^1\kappa_u=0\}.
\tag{16}
$$

Since (13) is the intrinsic orthogonal image of the restricted constant functionals, this is also the annihilator of the first-jet span of the embedded bundle, exactly as in the [actual orthogonal jet description](balanced-kernel-orthogonal-line-geometry.md#first-generator-defect).

Set

$$
U=\operatorname{span}(e_2,\ldots,e_{R+1})
=\ker a(p)\cap\ker b(p).
$$

**Theorem.** The entire space in (16), not only a subspace, is

$$
\boxed{T_p=0\oplus\Lambda^3U.}
\tag{17}
$$

First examine $\theta\in\Lambda^3V$. Decompose it uniquely as

$$
\theta=e_0\wedge e_1\wedge u
+e_0\wedge\alpha+e_1\wedge\beta+\gamma,
\qquad
\alpha,\beta\in\Lambda^2U,\quad\gamma\in\Lambda^3U.
$$

The value $M(p)\theta$ is $u$, so a zero first jet requires $u=0$. The derivatives with respect to $x_j$ then give

$$
\iota_{e_2^*}\alpha=0,
\qquad
\iota_{e_{j+1}^*}\alpha
=\iota_{e_j^*}\beta
\quad(2\le j\le R).
\tag{18}
$$

Relabel the basis of $U$ by $u_1=e_2,\ldots,u_R=e_{R+1}$. The latter identities say that row $i$ of the skew coefficient matrix of $\beta$ equals row $i+1$ of that of $\alpha$, for $1\le i\le R-1$. Skew-symmetry then forces the same antidiagonal recurrence (3) for $\alpha$. Hence $\alpha=0$, and all but possibly the final row of $\beta$ vanish. Skew-symmetry kills that row too. Conversely, both constant covectors $a(p),b(p)$ kill $\gamma\in\Lambda^3U$, so its value and first derivative under (5) vanish. This proves the second-block assertion.

For the first block, let $v\in V^*$. The value of $M^{\mathsf T}(p)v$, up to a fixed harmless sign, is $e_0^*\wedge e_1^*\wedge v$. Thus $v$ lies in $\operatorname{span}(e_0^*,e_1^*)$. The derivative in $x_1$ kills its $e_1^*$ coefficient, and the derivative in $x_2$ kills its $e_0^*$ coefficient. Therefore this block contributes nothing, completing (17).

On $T_p$, the quadratic generator is contraction by the restrictions

$$
a|_U=\sum_{j=2}^R x_j e_j^*,
\qquad
b|_U=\sum_{j=1}^R x_j e_{j+1}^*.
\tag{19}
$$

They are independent over the fraction field: their minor on $e_2,e_{R+1}$ is $x_2x_R$. Their contraction map on $\Lambda^3U$ therefore has image rank $R-2$. Since the parameter map is injective, (17) gives

$$
\boxed{
\dim T_p=\binom R3,
\qquad
\operatorname{rank}_{\operatorname{Frac}S}\kappa(T_p)=R-2.
}
\tag{20}
$$

Putting $r=R-2$ yields the asserted cubic family $\dim T_p=\binom{r+2}{3}$ for every $r\ge1$.

## Generic line splitting

The line invariant also agrees with the defect-image rank. On a general line $\ell$ through $p$, the four constant coefficient covectors of the two restricted rows are independent. For example, the direction $x_2$ gives $e_0^*,e_1^*,e_2^*,e_3^*$, so independence holds on a nonempty open set of directions for every $R\ge3$.

It follows that $h^0(\mathcal E|_\ell)=R-2$. The bundle is a subbundle of a trivial bundle, so all splitting degrees are nonpositive. Its determinant has degree $-2$, and exactly $R-2$ summands have degree zero. The other two summands must both have degree $-1$. Therefore

$$
\mathcal E|_\ell\cong
\mathcal O^{R-2}\oplus\mathcal O(-1)^2,
$$

and hence

$$
\boxed{
\mathcal K|_\ell\cong
\mathcal O(-2)^r\oplus\mathcal O(-1)^4\oplus\mathcal O^r,
\qquad r=R-2.
}
\tag{21}
$$

Thus the analogue of the generic endpoint line nullity is exactly $r$, as is the generic rank in (20). The cubic jet defect is compatible with the same orthogonal line-splitting pattern as in the actual kernel theorem.

## Fixed-fiber observation and scope

For any actual quadratic section $s\in H^0(\mathcal K(2))$ with zero first jet at $p$, the quadratic Taylor coefficient belongs to the fiber $\mathcal K_p$. Since no higher polynomial terms occur, all values of $s$ belong to that same fixed fiber. For a kernel of a linear matrix $L(x)$, the same statement follows by writing $x=zp+w$: the polynomial section depends only on $w$, and the coefficient of $z$ in $L(zp+w)s(w)=0$ gives $L(p)s(w)=0$.

The regular orthogonal pairing also shows that these values are isotropic for the fixed form on $\mathcal K_p$: the leading fourth-order coefficient of the identically zero quadratic pairing is precisely that fixed-fiber pairing. This does not imply that the span of values at different points is totally isotropic; polarization gives a sum of cross terms, not their separate vanishing. In the family above the entire image is already in the isotropic first summand $\mathcal E_p$, so even that stronger property does not remove cubic growth.

All bundle conditions listed at the start are retained, including the complete generator space and the complete first-jet defect. The missing feature is the actual balanced exterior construction. There is also a dimension restriction: the family has base $\mathbb P^{r+2}$ and bundle rank $2r+4$. It therefore rules out a universal quadratic bound based only on these bundle axioms, but leaves open a stronger estimate that uses the actual large base dimension $3q-3$, the specific exterior origin, or both. No new unconditional secondary vanishing or RC range follows from this construction.
