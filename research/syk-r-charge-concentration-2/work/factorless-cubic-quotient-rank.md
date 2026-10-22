# Six-dimensional detection of a cubic linear factor

Date: 2026-10-22. Status: complete elementary derivation, awaiting review. The entry document was reread in full. No classification, finite parameter enumeration, numerical rank computation, or certificate was used. The Markdown style skill is applied.

Let $V$ be a complex vector space of dimension $n$. A cubic $H\in\Lambda^3V$ has a linear factor if $H=\ell\wedge A$ for some nonzero $\ell\in V$ and $A\in\Lambda^2V$. Equivalently, multiplication $V\to\Lambda^4V$ by $H$ has a nonzero kernel: after splitting $V=\mathbb C\ell\oplus V'$, the equality $\ell H=0$ forces the component of $H$ in $\Lambda^3V'$ to vanish.

The result is a uniform quotient theorem. It gives a sharp lower bound for multiplication by every cubic without a linear factor, independently of any SYK genericity hypothesis.

## Quotient detection

**Theorem.** A cubic $H$ has no linear factor if and only if it has an image with no linear factor under some surjection $V\to W$ with $\dim W=6$. When this holds, such quotients form a nonempty Zariski-open dense set among all surjections $V\to\mathbb C^6$.

The dimension six is optimal: every cubic on at most five variables has a linear factor.

We first record a small auxiliary fact.

**Lemma.** Two linearly independent elements $P,Q\in\Lambda^2B$ remain linearly independent in some three-dimensional quotient of $B$.

**Proof.** Evaluate $P,Q$ as alternating bilinear forms on $B^*$. Choose $x,y\in B^*$ with $P(x,y)\ne0$, and replace $Q$ by a scalar translate $Q-\lambda P$ so that $Q(x,y)=0$. The new $Q$ remains nonzero and independent of $P$.

If $Q(x,z)\ne0$ or $Q(y,z)\ne0$ for some $z$, their restrictions to $L=\langle x,y,z\rangle$ are independent: the $xy$ entry detects $P$, while the other indicated entry detects $Q$.

Otherwise $x,y$ belong to the radical of $Q$. Choose $z,w$ with $Q(z,w)\ne0$. For a nonzero scalar $t$ chosen to avoid the at most one zero of $P(x+t z,y)$, put

$$
L=\langle x+t z,y,w\rangle.
$$

On this subspace,

$$
Q(x+t z,y)=0,\qquad
P(x+t z,y)\ne0,\qquad
Q(x+t z,w)=tQ(z,w)\ne0.
$$

Thus $L$ has dimension three and the restrictions are independent. Dualizing its inclusion gives the required quotient $B\to L^*$. $\square$

**Proof of the theorem.** Assume first that $H$ has no linear factor. Choose a nonzero coefficient of $H$ and split $V=A\oplus B$, where $A=\langle a,b,c\rangle$, so that the $\Lambda^3A$ component is $abc$. Its component in $\Lambda^2A\otimes B$ has the form

$$
bc\alpha+ca\beta+ab\gamma,
\qquad \alpha,\beta,\gamma\in B.
$$

The triangular change

$$
a'=a+\alpha,\qquad b'=b+\beta,\qquad c'=c+\gamma
$$

absorbs these three components into $a'b'c'$. All other changes have at most one factor from $A'$. Renaming $A'$ and its basis therefore gives the normal form

$$
H=abc+aP+bQ+cR+S,
\qquad P,Q,R\in\Lambda^2B,\quad S\in\Lambda^3B.
\tag{1}
$$

This is only a triangular linear change of the actual exterior generators.

Suppose $\ell H=0$ and write $\ell=\ell_A+\ell_B$. The component with three $A$ factors and one $B$ factor is $\ell_Babc$, so $\ell_B=0$. If $S\ne0$, the component with one $A$ factor and three $B$ factors is $\ell_A S$, forcing $\ell_A=0$ as well.

If $S=0$, write $\ell_A=ua+vb+wc$. The remaining conditions are

$$
uQ-vP=0,\qquad uR-wP=0,\qquad vR-wQ=0.
\tag{2}
$$

A nonzero solution exists exactly when $\dim\langle P,Q,R\rangle\le1$. Indeed, if one of $u,v,w$ is nonzero, (2) makes $P,Q,R$ proportional. Conversely, a rank-one tensor $aP+bQ+cR$ has a common factor in $A$, which also divides $abc$; when all three forms vanish, every line in $A$ divides $H$.

Consequently (1) has no linear factor exactly when

$$
S\ne0
\quad\text{or}\quad
\dim\langle P,Q,R\rangle\ge2.
\tag{3}
$$

In the first case, choose a three-dimensional quotient of $B$ in which $S$ is nonzero. In the second case with $S=0$, apply the lemma to two independent elements of $\langle P,Q,R\rangle$. Extend the quotient by the identity on $A$. In either case the image on the resulting six-dimensional space still satisfies (3), and hence has no linear factor.

Conversely, a quotient of $\ell A$ is either zero or has the factor given by the image of $\ell$. It can never be a nonzero cubic without a linear factor. The quotient property is open because it is injectivity of the six-column multiplication map $W\to\Lambda^4W$; the space of surjections is irreducible, so the nonempty open set is dense.

Finally, if $\dim V\le5$ and $H\ne0$, the normal form has $\dim B\le2$. Then $S=0$ and $\dim\Lambda^2B\le1$, so (3) cannot hold. This proves optimality of six. $\square$

## Sharp multiplication bound

Use the convention $\binom ab=0$ for $b<0$ or $b>a$.

**Corollary.** If $H\in\Lambda^3V$ has no linear factor, then, for every integer $d$,

$$
\boxed{
\operatorname{rank}\bigl(H:\Lambda^dV\longrightarrow\Lambda^{d+3}V\bigr)
\ge
\binom{n-3}{d}+3\binom{n-5}{d-1}.
}
\tag{4}
$$

This uniform bound is sharp in every source degree, simultaneously.

**Proof.** Choose the quotient $W$ from the theorem and a section, writing $V=W\oplus K$. Scale $K$ by $t$. For $t\ne0$ the resulting cubic is linearly equivalent to $H$, and at $t=0$ it becomes the quotient cubic $\overline H\in\Lambda^3W$. Matrix rank cannot increase at this specialization. Hence it suffices to calculate multiplication by $\overline H$ on $\Lambda W\otimes\Lambda K$.

On six variables, the ranks in source degrees $0,1,2,3$ are respectively

$$
1,\quad6,\quad6,\quad1.
\tag{5}
$$

The first rank is nonzeroness; the second is absence of a linear factor. Top-wedge duality gives the other two ranks. All remaining source degrees have zero rank. Thus the tensor product gives

$$
\begin{aligned}
\operatorname{rank}(H|_{\Lambda^dV})
&\ge
\binom{n-6}{d}
+6\binom{n-6}{d-1}
+6\binom{n-6}{d-2}
+\binom{n-6}{d-3}\\
&=\binom{n-3}{d}+3\binom{n-5}{d-1}.
\end{aligned}
\tag{6}
$$

For sharpness, take any cubic without a linear factor on a six-dimensional summand and extend it by unused exterior variables. The calculation in (5)--(6) then gives equality. Such a cubic exists, for example the sum of the volume forms of two complementary three-dimensional summands: multiplication of a vector by this sum has independent components in bidegrees $(1,3)$ and $(3,1)$, and is injective. $\square$

Equivalently, the degree-$d$ annihilator obeys

$$
\dim\operatorname{Ann}(H)_d
\le
\binom nd-\binom{n-3}{d}-3\binom{n-5}{d-1}.
\tag{7}
$$

The improvement over the single-monomial degeneration bound is exactly $3\binom{n-5}{d-1}$. It uses the actual absence of a linear factor, rather than replacing that hypothesis by a support count or a genericity assumption. The result alone makes no assertion that the residual cubics in a separate RC reduction meet this hypothesis, and does not settle RC.

## Local cohomology product

The following calculation concerns two explicit six-dimensional models. It does not invoke or assert an exhaustive orbit classification. Write $V=A\oplus B$, with ordered bases $a_1,a_2,a_3$ and $b_1,b_2,b_3$, and volumes $\omega_A,\omega_B$. For any cubic without a linear factor on this space,

$$
H_C^2=\ker(C:\Lambda^2V\to\Lambda^5V),
\qquad
H_C^4=\Lambda^4V/(CV),
$$

both of dimension nine by (5). Exterior multiplication induces $H_C^2\times H_C^2\to H_C^4$: multiplying a boundary by a cycle gives zero already in the exterior algebra.

For the stable model $C=\omega_A+\omega_B$, bidegree gives

$$
H_C^2=A\otimes B,
\qquad
H_C^4=\Lambda^2A\otimes\Lambda^2B.
\tag{8}
$$

If $s(S)=\sum_{i,j}S_{ij}a_i b_j$, then $s(S)^2$ has coefficients equal, up to the common nonzero factor $-2$ and the fixed complementary-index signs, to the $2\times2$ minors of $S$. Therefore

$$
s(S)^2=0\text{ in }H_C^4
\quad\Longleftrightarrow\quad
\operatorname{rank}S\le1.
\tag{9}
$$

Its affine square-zero locus has dimension five. Every linear subspace of square-zero classes has dimension at most three, sharply. Indeed, a linear space of rank-at-most-one tensors has either a common first factor or a common second factor: two rank-one tensors with independent factors on both sides have a rank-two sum. If two independent tensors have one common factor, comparison with both forces every further tensor to have that same factor. The maximal spaces are thus $a\otimes B$ and $A\otimes b$ for fixed nonzero $a,b$.

For the specified unstable model put

$$
A_i=\iota_{a_i^*}\omega_A,
\qquad
B_i=\iota_{b_i^*}\omega_B,
\qquad
C_0=\sum_{i=1}^3 A_i b_i.
\tag{10}
$$

This is equivalent by basis relabeling and signs to $e_{123}+e_{145}+e_{246}$. Multiplication by $C_0$ on $A$ is an isomorphism onto $\Lambda^3A\otimes B$, and its multiplication on $B$ is injective into $\Lambda^2A\otimes\Lambda^2B$. Those target bidegrees differ, so $C_0$ has no linear factor.

In degree two, $\Lambda^2A$ is killed. On the mixed piece,

$$
C_0s(S)=-\omega_A\sum_{i,j}S_{ij}b_i b_j,
$$

so the kernel consists of symmetric matrices. Multiplication on $\Lambda^2B$ is an isomorphism onto $\Lambda^2A\otimes\Lambda^3B$. Consequently

$$
H_{C_0}^2=\Lambda^2A\oplus\{s(S):S=S^{\mathsf T}\}.
\tag{11}
$$

Identify $\Lambda^2A\otimes\Lambda^2B$ with matrices in the bases $A_iB_j$. The incoming subspace $C_0B$ is precisely the skew-symmetric matrix subspace, while $C_0A=\Lambda^3A\otimes B$. Thus

$$
H_{C_0}^4\cong
\frac{\operatorname{Mat}_{3\times3}}{\operatorname{Skew}_{3\times3}}
\oplus(A\otimes\Lambda^3B).
\tag{12}
$$

The $\Lambda^2A$ summand in (11) has zero product with all of $H_{C_0}^2$: its product with the mixed piece lies in the incoming space $\Lambda^3A\otimes B$. For symmetric $S$, direct exterior expansion gives

$$
s(S)^2=-2\sum_{i,j}\operatorname{cof}(S)_{ij}A_iB_j.
\tag{13}
$$

The cofactor matrix of a symmetric matrix is symmetric, so (13) vanishes in the quotient by skew-symmetric matrices exactly when it is zero. Hence

$$
(u+s(S))^2=0\text{ in }H_{C_0}^4
\quad\Longleftrightarrow\quad
\operatorname{rank}S\le1,
\qquad u\in\Lambda^2A.
\tag{14}
$$

Polarizing (13) gives the entire product on the symmetric summand. That product has zero radical: diagonalize a nonzero symmetric $S$ by congruence, then choose a diagonal $T$ supported at a different index from one nonzero diagonal entry of $S$; a polarized complementary cofactor is nonzero. Thus the full product radical in (11) is exactly $\Lambda^2A$. The affine square-zero locus is the product of a three-dimensional vector space and the three-dimensional symmetric rank-one cone, and therefore has dimension six.

Every linear subspace $L\subset H_{C_0}^2$ with $L\cdot L=0$ has dimension at most four, sharply. Its projection to the symmetric summand consists of rank-at-most-one symmetric matrices and has dimension at most one: two independent matrices $vv^{\mathsf T}$ and $ww^{\mathsf T}$ have a rank-two sum. The kernel of that projection has dimension at most three. Equality is attained by

$$
\Lambda^2A\oplus\mathbb C\,s(vv^{\mathsf T}).
\tag{15}
$$

The change from the sharp bound three in (9) to four in (15) occurs under an explicit degeneration. Set

$$
F(t)=\prod_{i=1}^3(a_i+t b_i).
$$

Exterior expansion gives

$$
\frac{F(t)-F(-t)}{2t}=C_0+t^2\omega_B.
\tag{16}
$$

For $t\ne0$, the subspaces spanned by $a_i+t b_i$ and $a_i-t b_i$ are complementary, so (16) is a stable sum of two complementary volume forms. At $t=0$ it is $C_0$. All these cubics have no linear factor, so both cohomology dimensions remain nine; the product and its square-zero subspaces nevertheless change. Thus constant cohomology dimensions do not make the stable product bound persist at this degeneration.

These local product calculations do not prove that a cubic on arbitrary dimension with no stable six-dimensional quotient must be supported on six variables; that classification question remains unresolved here. Nor do they control a larger coefficient space without bounds for the image and kernel of its actual cohomology maps. Shared exterior coefficients must be retained. For example, if $t$ is one shared odd form and $z_i=t\ell_i$, then $z_i z_j=0$ identically. Treating the $z_i$ as independent even coefficient variables would impose unsupported additional equations on their accompanying cubic channels.
