# Dunkl closure of the actual Specht intersection

Date: 2026-10-28. Status: the operator identity and closure criterion below are proved, with the stated primary representation-theoretic input; independent review pending. Actual closure is not proved. The polynomial cross term is retained throughout, so stability of the Specht ideal is not being substituted for stability of the multiplier kernel.

The [full Specht interface](gaudin-specht-resolution.md) identifies the actual kernel with a simultaneous syzygy intersection and proves that it has no constant or linear polynomial section. The standard-module structure now gives a criterion for every coefficient degree at once: preservation of this intersection by the specified Dunkl operators would force it to vanish. The exact obstruction to that preservation is an explicit polynomial matrix of degree $p-1$.

## Standard module convention

Let $p\ge2$, $N=3p-1$, $c=1/(2p)$, $R=\mathbb C[a_1,\ldots,a_N]$, and

$$
V=P_p,\qquad W=(T_N)_{p-1},\qquad
B(a)=\star M_{h(a)}:V\longrightarrow W.
$$

For a transposition $s=s_{ij}$, write $S_s=\rho_V(s)$ and $T_s=\rho_W(s)$. These are constant orthogonal involutions. The coefficient action $s^{\mathrm{pol}}$ changes only the variables $a$; the diagonal group action on $R\otimes V$ is $S_ss^{\mathrm{pol}}$.

The standard Dunkl operator on $R\otimes V$ is

$$
\boxed{
\mathsf D_i^V k(a)
=\partial_{a_i}k(a)
-c\sum_{j\ne i}S_{s_{ij}}
\frac{k(a)-k(s_{ij}a)}{a_i-a_j}.}
\tag{1}
$$

Define $\mathsf D_i^W$ in the same way using $T_s$. The divided differences in (1) are polynomial. Constants in the representation factor are killed by these operators.

Let $S:R\otimes V\to I$ be the Specht-generator augmentation in the preceding note. Its singular-polynomial identity gives the genuine intertwining relation

$$
D_i^{\mathrm{scalar}}S=S\mathsf D_i^V.
\tag{2}
$$

For example, expand $S(a)k(a)$ using $S(sa)=S(a)S_s$. The derivative of $S$ cancels the difference of its coefficient vector and leaves exactly (1). Thus $\mathcal Z=\ker S$ is a standard-module submodule. Equation (2) concerns the scalar augmentation, not yet $B$.

## The full cross term

Equivariance of the actual Boolean multiplier gives

$$
B(sa)=T_sB(a)S_s.
\tag{3}
$$

The actual coefficient $h$ is singular at $c=1/(2p)$, so

$$
\partial_{a_i}B
=c\sum_{j\ne i}
\frac{B-T_{s_{ij}}BS_{s_{ij}}}{a_i-a_j}.
\tag{4}
$$

Insert (3)--(4) into the two sides of (1). The terms involving $k(sa)$ cancel, giving the exact identity

$$
\boxed{
\mathsf D_i^W(Bk)-B\mathsf D_i^Vk=\mathcal E_i k,
\qquad
\mathcal E_i
=c\sum_{j\ne i}
\frac{(I-T_{s_{ij}})B(I+S_{s_{ij}})}{a_i-a_j}.}
\tag{5}
$$

This is the full standard-module Leibniz defect. No same-site scalar connection has been assumed.

Although written as a divided difference, each summand in $\mathcal E_i$ is polynomial. Its numerator changes sign under $a\mapsto s_{ij}a$, by (3), so it is divisible by $a_i-a_j$. Thus $\mathcal E_i$ is a specified polynomial matrix homogeneous of degree $p-1$.

For the actual polynomial kernel $\mathcal K=\ker B$, (5) says

$$
\boxed{B\mathsf D_i^Vk=-\mathcal E_i k\qquad(k\in\mathcal K).}
\tag{6}
$$

Consequently the necessary and sufficient missing condition for Dunkl closure is

$$
\boxed{\mathcal E_i\mathcal K=0\quad\text{for every }i.}
\tag{7}
$$

The matrices in (7) use the same actual $B$ as the determinant problem. Replacing them by independent generic maps would destroy the criterion.

## Why closure would decide every degree

The source standard module is $\Delta_c(2p-1,p)$. For these parameters it has a unique nonzero proper Cherednik submodule, namely $\mathcal Z$. This is the first-linear-strand assertion in the proof of [Berkesch Zamaere–Griffeth–Sam, Theorem 5.1, page 17](https://arxiv.org/pdf/1303.4126). Their $m=2p$, ambient size $3p-1$, and $k=p$ satisfy its hypotheses.

The actual $\mathcal K$ is already an $R$-submodule, is stable under the diagonal $S_N$ action, and is contained in $\mathcal Z$. If (7) held, (6) would make it a Cherednik submodule. A nonzero one would have to equal $\mathcal Z$. This is impossible because [gaudin-specht-resolution.md, equation (10)](gaudin-specht-resolution.md#no-linear-polynomial-kernel-section) proves $\mathcal K_1=0$, whereas $\mathcal Z_1=S^{(2p-2,p,1)}\ne0$.

Therefore

$$
\boxed{
\mathcal K\text{ is stable under every }\mathsf D_i^V
\quad\Longrightarrow\quad\mathcal K=0.}
\tag{8}
$$

Conversely the zero kernel is stable, so this is an exact closure reformulation of full determinant nonvanishing. It applies to all coefficient degrees; no sequence of degree cutoffs is required once closure is established.

## The constant Boolean row space is not closed under the needed commutator

The original row operators are

$$
C_\beta=\pi_p\star(\beta\,\cdot),\qquad
\mathscr C=\operatorname{span}\{C_\beta:\beta\in(T_N)_{p-1}\}.
$$

Every member of $\mathscr C$ is symmetric for the coefficient bilinear form. Equivariance gives $C_{s\beta}=S_sC_\beta S_s$. The operator commutator relevant to differentiating the syzygy conditions is

$$
[\mathsf D_i^V,C_\beta]k
=-c\sum_{j\ne i}[S_{s_{ij}},C_\beta]
\frac{k(a)-k(s_{ij}a)}{a_i-a_j}.
\tag{9}
$$

It cannot be absorbed merely by closing the constant linear span $\mathscr C$. For a fixed $s=s_{ij}$ choose
$\beta=L^{p-2}(z_i-z_j)$. The accepted first-row identity gives $C_\beta$ as a nonzero scalar multiple of $X_i-X_j$. It is nonzero, and $S_sC_\beta S_s=-C_\beta$. Therefore

$$
[S_s,C_\beta]=-2C_\beta S_s\ne0,
\qquad
(C_\beta S_s)^{\mathsf t}=-C_\beta S_s.
\tag{10}
$$

This is a nonzero skew-symmetric operator, while $\mathscr C$ consists of symmetric operators. Thus the constant commutator already leaves the actual row-operator span. The skew term must be handled after imposing the full parameter-dependent syzygy condition; it cannot be discarded because the ideal $I$ is Dunkl-stable.

Equation (10) does not prove that the actual kernel fails to be Dunkl-stable. If the determinant is nonzero, that kernel is zero and is automatically stable. It proves that the immediate constant-row argument for (7) is invalid. A parameter-dependent reduction modulo $\mathcal Z$, a derived resolution identity, or an additional structure on the actual intersection would still be needed.

## Remaining obligation

The full-degree target is now explicit: prove (7) for the actual intersection, or identify a stronger resolution property that implies it. Equations (5)--(6) retain every coefficient-permutation term, and (10) identifies a concrete term that ordinary ideal stability does not cover. Neither (7) nor an alternative full intersection theorem is proved here. The critical scalar $c_p$ and universal RC remain unresolved.

No finite exterior instance or numerical rank computation is used.
