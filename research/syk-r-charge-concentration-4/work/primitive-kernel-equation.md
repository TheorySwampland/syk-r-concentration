# The actual primitive kernel equation and antisymmetric lift

Date: 2026-11-01. Status: the quotient differential operator, exact crossed-radical equation, and unique polynomial lift below have complete derivations; independent review is pending. No bound on the mixed radical or its antisymmetric part is claimed.

The [entry](../ENTRY.md) was reread in full after the research resumed. The full [primitive next-kernel embedding](primitive-next-embedding.md), [critical first-factor injection](../../syk-r-charge-concentration-3/work/spin-compound-product-kernel.md), and body presentation are accepted inputs. The calculations retain symbolic degree and auxiliary spin. No finite physical parameter matrix or numerical rank certificate is used.

## A low-order operator represents every label-two target

Let $S=\mathbb C[x_1,x_2,x_3]$, $Q=x_1^2+x_2^2+x_3^2$, and $\mathcal H_j=\ker(\Delta:S_j\to S_{j-2})$. In the complete body module $M_{s,2}$, with $s\ge0$, the critical source is free:

$$
(M_{s,2})_s=S_s\otimes\mathbb C^3.
$$

The first Cartan relation is $\nabla\mathcal H_{s+2}$ in degree $s+1$. At the critical target degree $s+2$, the entire relation space is

$$
\mathcal R_{s+2}=S_1\nabla\mathcal H_{s+2}
\subset S_{s+2}\otimes\mathbb C^3.
\tag{1}
$$

There is no relation dependency in this degree: the next shift in the complete body resolution is $s+4$. In particular $\dim\mathcal R_{s+2}=3(2s+5)$.

Define the constant-coefficient vector operator

$$
\boxed{\mathcal Lp=\Delta p-2\nabla\operatorname{div}p.}
\tag{2}
$$

**Target theorem.** The operator (2) gives an actual isomorphism

$$
\boxed{
\overline{\mathcal L}:(M_{s,2})_{s+2}
\xrightarrow{\sim}S_s\otimes\mathbb C^3.}
\tag{3}
$$

Indeed, for every $F\in\mathcal H_{s+2}$ and coordinate $x_j$,

$$
\Delta(x_j\nabla F)=2\partial_j\nabla F,
\qquad
\operatorname{div}(x_j\nabla F)=\partial_jF,
$$

so (2) kills (1). Under the ordinary Fischer pairing, the transpose of (2) is multiplication by

$$
\mathcal L^*=QI_3-2xx^{\mathsf T}.
\tag{4}
$$

Its determinant is $-Q^3$, which is nonzero in the polynomial ring. Thus multiplication by (4) is injective on polynomial vector fields, and (2) is onto in every homogeneous degree. Its kernel in degree $s+2$ has dimension

$$
3\binom{s+4}{2}-3\binom{s+2}{2}=3(2s+5).
$$

This equals the dimension of (1), proving that its kernel is exactly the full relation space. Equation (3) follows.

The theorem does not invert $Q$ in the body algebra. It replaces the complete target quotient by one explicit differential operator.

For an arbitrary actual ternary alternating net $\Omega(x)$ on an auxiliary $U$, write a source as a vector $X=(X_i)$ of skew auxiliary matrices with entries in $S_s$. The ordinary compound is represented by the vector of matrices $\Omega X_i\Omega^{\mathsf T}$. Its entire label-two raw kernel is therefore the literal polynomial equation

$$
\boxed{
\Delta\bigl(\Omega X_i\Omega^{\mathsf T}\bigr)
-2\partial_i\sum_j\partial_j
\bigl(\Omega X_j\Omega^{\mathsf T}\bigr)=0
\quad(i=1,2,3),
\qquad X_i^{\mathsf T}=-X_i.}
\tag{5}
$$

All three auxiliary matrices in $\Omega$ are shared throughout (5). The body source is complete, including all lower harmonics. The equation works uniformly in $s$ and does not require a matched or relative spin net.

There is a useful equivalent description of the relation space in the primitive case $s=h-1$. If $p$ is homogeneous of degree $h+1$, then $\mathcal Lp=0$ precisely when

$$
p=H+Q\nabla\operatorname{div}H,
\qquad \Delta H=0.
\tag{6}
$$

For the converse direction, taking divergence of $\mathcal Lp=0$ gives $\Delta\operatorname{div}p=0$. Set

$$
H=p-\frac{Q}{2h+1}\nabla\operatorname{div}p.
$$

The homogeneous differentiation identities give $\Delta H=0$ and $\operatorname{div}H=\operatorname{div}p/(2h+1)$, proving (6). This keeps the exact lower-harmonic repair in every relation.

## The complete matched primitive parameter

For the rest of this note, fix the matched irreducible spin net with $q=2h+1$, $h\ge2$. Use the invariant auxiliary form and choose its signed Pfaffian vector $P=(P_a)$ so its coordinates form a basis of $\mathcal H_h$. The physical symplectic factor $V_{\operatorname{Sp}_{2h+2}}(1,1)$ is restored after the multiplicity calculation.

At the primitive body degree, the middle module is

$$
M_h=(S_h\otimes\mathbb C^3)/\nabla\mathcal H_{h+1}.
$$

The accepted embedding gives the whole next first-factor kernel through

$$
\Psi:S_{2h-1}\xrightarrow{\sim}K_+,
\qquad
Y_R=\Phi_B^{-1}P(\partial)\mathcal F_hR,
\qquad
\mathcal F_hR=Q\nabla R-2h\,xR.
\tag{7}
$$

Here $\Phi_B$ is the actual middle Frobenius identification. Its inverse is explicitly given in the embedding note. Equation (7) retains the entire odd-spin sum, including the noncanonical summands.

Choose arbitrary parameters $R_b\in S_{2h-1}$ for every external auxiliary index $b$, and set

$$
Y_{ab}=\Psi(R_b)^a\in M_h.
\tag{8}
$$

Choose the specified degree-$h$ polynomial representatives from (7). The matrix $Y$ has vector-polynomial entries. Define

$$
V_a=\sum_bP_bY_{ab}\in S_{2h}\otimes\mathbb C^3,
\qquad
\mathcal J_hV=x\cdot\Delta V-2h\operatorname{div}V.
\tag{9}
$$

**Crossed-radical theorem.** The full crossed form vanishes against every test precisely when

$$
\boxed{\mathcal J_hV_a=0\quad\text{for every }a.}
\tag{10}
$$

To prove this, pair (8) with a crossed test generated by parameters $S_a$. The actual body Frobenius pairing first gives

$$
\sum_{a,b}\langle Y_{ab},P_b(\partial)\mathcal F_hS_a\rangle_{\rm Fischer}
=\sum_a\langle V_a,\mathcal F_hS_a\rangle_{\rm Fischer}.
$$

The Fischer transpose of $\mathcal F_h$ is exactly $\mathcal J_h$, proving (10). Derivatives in (9) act after multiplication by $P_b$; treating this as an uncrossed Gram contraction would change the equation.

The criterion is independent of the representatives in (8). For $P\in\mathcal H_h$ and $F\in\mathcal H_{h+1}$,

$$
\mathcal J_h(P\nabla F)=0.
\tag{11}
$$

Indeed, harmonicity gives $\Delta(P\nabla F)=2\sum_j(\partial_jP)\partial_j\nabla F$, and Euler's identity for $\nabla F$ gives $x\cdot\Delta(P\nabla F)=2h\nabla P\cdot\nabla F$. Its divergence is $\nabla P\cdot\nabla F$, so (11) follows.

## An exact and unique Cartan correction

Define the actual multiplication-gradient map

$$
\mathcal C_h:U\otimes\mathcal H_{h+1}
\longrightarrow S_{2h}\otimes\mathbb C^3,
\qquad
(F_b)_b\longmapsto\sum_bP_b\nabla F_b.
\tag{12}
$$

**Correction theorem.** The map (12) is an isomorphism onto $\ker\mathcal J_h$.

Its image lies in that kernel by (11). Also $\mathcal F_h$ in (7) is injective: Euler's identity gives

$$
x\cdot\mathcal F_hR=-QR,
$$

so a zero output implies $R=0$. Its transpose $\mathcal J_h$ is therefore onto, and

$$
\dim\ker\mathcal J_h
=3\binom{2h+2}{2}-\binom{2h+1}{2}
=(2h+1)(2h+3),
\tag{13}
$$

the dimension of the source in (12).

It remains to prove injection, keeping the actual net. Suppose $\sum_bP_b\nabla F_b=0$. Each vector of coefficients $(\partial_iF_b)_b$ is a polynomial syzygy of $P$ in degree $h$. The polynomial Pfaffian resolution supplies a unique $Z_i\in U\otimes S_{h-1}$ with

$$
\Omega Z_i=(\partial_iF_b)_b.
$$

Uniqueness follows because the polynomial kernel of $\Omega$ starts in degree $h$. The right side is a literal middle-body Cartan relation, so $Z$ is killed by the actual critical first-factor map in the primitive channel. That map is injective by the accepted first-factor theorem. Hence $Z=0$, every $\nabla F_b=0$, and every homogeneous $F_b=0$. This proves injection and the claimed isomorphism.

Consequently, for every parameter vector satisfying (10), there is a unique matrix of harmonics $F_{ab}\in\mathcal H_{h+1}$ such that

$$
\sum_bP_b\nabla F_{ab}=-V_a.
\tag{14}
$$

The companion [correction inverse](primitive-correction-inverse.md) now gives this inverse explicitly. It separates the odd total-spin multiplication detector from the even total-spin Poisson detector, with exact nonzero scalars and actual Fischer or spherical adjoints. Thus (14) need not remain an unspecified linear solve.

Set

$$
Z_{ab}=Y_{ab}+\nabla F_{ab}.
\tag{15}
$$

Then $ZP=0$ as a literal polynomial identity. Applying the same polynomial Pfaffian resolution row by row gives a unique matrix of vector polynomials $X$ of degree $h-1$ such that

$$
\boxed{Z=X\Omega^{\mathsf T}.}
\tag{16}
$$

This is the unique first-factor source of the class $Y$. No arbitrary inverse of a rank-deficient matrix is chosen. The construction retains all relation corrections before asking whether the source is alternating.

## Antisymmetry without a matrix inverse

The unique source in (16) is skew if and only if

$$
\boxed{\Omega Z-Z^{\mathsf T}\Omega=0}
\tag{17}
$$

as a vector of polynomial matrix identities. Thus the complete raw primitive kernel is the space of parameters satisfying (10), followed by the unique correction (14), followed by (17).

One direction is immediate. Since $\Omega^{\mathsf T}=-\Omega$,

$$
\Omega Z-Z^{\mathsf T}\Omega
=\Omega(X+X^{\mathsf T})\Omega^{\mathsf T}.
\tag{18}
$$

For the reverse direction, the polynomial product $\Omega_1\Omega_2$ is injective on $U\otimes U\otimes S_{h-1}$. To see this, if its value on $B$ is zero, then

$$
\Omega_2B=P\otimes v
$$

for a constant auxiliary vector $v$, because the polynomial kernel of the first factor is generated by $P$ in degree $h$. Contracting the second auxiliary position with $P$ gives $P(P^{\mathsf T}v)=0$. The coordinates of $P$ are linearly independent, so $v=0$. Then $\Omega_2B=0$, and its source degree is below the first polynomial kernel degree, forcing $B=0$.

Apply this injection to $B=X+X^{\mathsf T}$ in (18). Equation (17) therefore implies $X+X^{\mathsf T}=0$. This proves the equivalence and removes the need to insert the rational spectral inverse of $\Omega$ into the antisymmetry test.

Because every column of $Y$ belongs to $K_+$, the source (16) already satisfies the complete tensor-product kernel equation in the body quotient. The additional condition (17) selects precisely the ordinary second compound. Conversely every raw alternating source gives its unique parameter in (8), satisfies (10), and is recovered by (14)--(16). Nothing is discarded by the reduction.

## What is still missing

Equations (5), (10), and (17) are exact actual-kernel equations. They do not show that the mixed noncanonical parameters vanish. In particular, the established canonical intersection $\mathcal H_{h+1}$ is not an exhaustion of (10) or of (10) together with (17).

The remaining problem is now the rank of two specified polynomial operators on the full $U\otimes S_{2h-1}$ parameter, with the explicit correction inverse linked after (14). That inverse supplies every coefficient but does not itself estimate the rank of (17).

The general target theorem (3) also supplies a faithful uniform starting point for matched or deformed label-two calculations at arbitrary depth. It keeps the actual quotient while avoiding a separate target-relation matrix at every depth. Neither route yet establishes the required full raw-kernel budget, eta exactness, or all-dimension RC.
