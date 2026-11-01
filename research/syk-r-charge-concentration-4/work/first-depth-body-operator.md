# A matrix model for the first positive-depth body channel

Date: 2026-11-01. Status: the complete quadratic multiplier formula below is an exact symbolic derivation in the actual body module $M_{1,2}$. It does not determine the full compound rank for arbitrary auxiliary spin. The active range is $q\ge9$; no finite physical-parameter rank calculation is used.

The [entry](../ENTRY.md) was reread in full. The actual body inverse-system potential is the specialization of [the predecessor middle pairing](../../syk-r-charge-concentration-3/work/spin-compound-trace.md) to scalar depth one. The calculation retains the full nine-dimensional source and its actual nine-dimensional quotient target.

## Complete source and pairing

Use Cartesian coefficient coordinates $x=(x_1,x_2,x_3)$ and $Q=x_1^2+x_2^2+x_3^2$. The source of the critical quadratic multiplication in $M_{1,2}$ is

$$
(M_{1,2})_1=S_1\otimes\mathbb C^3
=\{f(x)=Bx:B\in\operatorname{Mat}_{3\times3}(\mathbb C)\}.
$$

The target is $(M_{1,2})_3$, with all multiples of the first Cartan relation retained. Its dimension is also nine. The actual inverse-system matrix, up to one common nonzero normalization, is

$$
\Phi_{ij}(x)=Q(2x_ix_j-Q\delta_{ij}).
\tag{1}
$$

For vector polynomial representatives $f,g$ of complementary total polynomial degree four, their body Frobenius pairing is

$$
\mathscr F(f,g)=\sum_{i,j}(f_i g_j)(\partial)\Phi_{ij}\big|_0.
$$

This pairing annihilates precisely the body presentation relations and descends to the perfect source-target pairing.

For a symmetric matrix $C$, write $q_C(x)=x^{\mathsf T}Cx$. Define

$$
G(A,B)=\mathscr F(Ax,Q Bx),\qquad
F_C(A,B)=\mathscr F(Ax,q_C Bx).
$$

Directly differentiating (1) gives

$$
\boxed{G(A,B)=28\operatorname{tr}A\operatorname{tr}B
+28\operatorname{tr}(AB)-32\operatorname{tr}(AB^{\mathsf T}).}
\tag{2}
$$

For example, applying $Q(\partial)$ to (1) gives $28x_ix_j-16Q\delta_{ij}$, and the remaining two derivatives give (2).

Write the source decomposition as

$$
B=bI+A+S,\qquad
A^{\mathsf T}=-A,\qquad S^{\mathsf T}=S,\quad\operatorname{tr}S=0.
\tag{3}
$$

These are exactly its spin-zero, spin-one, and spin-two summands. Relative to $\operatorname{tr}(B_1B_2)$, the three coefficients of (2) are respectively $80,60,-4$. They are nonzero, so multiplication by $Q$ is an isomorphism between these two actual body levels.

## Every quadratic multiplier

For traceless symmetric $C$, the same differentiation gives

$$
\boxed{
F_C(A,B)=8\operatorname{tr}\left(
A\left[
C\operatorname{tr}B+I\operatorname{tr}(BC)
+BC+CB+B^{\mathsf T}C-2CB^{\mathsf T}
\right]\right).}
\tag{4}
$$

Here the symbol $A$ in the pairing is an arbitrary test matrix, not necessarily the skew part in (3). To derive (4), apply $q_C(\partial)$ to (1):

$$
q_C(\partial)\Phi_{ij}
=
8\big((Cx)_i x_j+(Cx)_j x_i\big)
+4C_{ij}Q-8\delta_{ij}x^{\mathsf T}Cx.
$$

The remaining derivatives against the two linear vector polynomials give (4).

Let

$$
D_C=Q^{-1}\circ(q_C\wedge-):
(M_{1,2})_1\longrightarrow(M_{1,2})_1,
\tag{5}
$$

where $Q^{-1}$ is the inverse between the two specified graded pieces. This is not localization of the body algebra. Equations (2)--(4) determine (5) uniquely.

**Theorem.** For traceless symmetric $C$, the complete operator is

$$
\boxed{
\begin{aligned}
D_C(bI)&=-8bC,\\
D_C(A)&=-3[C,A]+\frac15\{C,A\},
&& A^{\mathsf T}=-A,\\
D_C(S)&=
\underbrace{\frac{2}{15}\operatorname{tr}(CS)I}_{\text{spin zero}}
+\underbrace{\left(-\{C,S\}+\frac23\operatorname{tr}(CS)I\right)}_{\text{spin two}}
+\underbrace{\frac15[S,C]}_{\text{spin one}},
&& S^{\mathsf T}=S,\quad\operatorname{tr}S=0.
\end{aligned}}
\tag{6}
$$

For arbitrary symmetric $C$, put $C_0=C-(\operatorname{tr}C)I/3$. Then

$$
\boxed{D_C=\frac{\operatorname{tr}C}{3}\operatorname{id}+D_{C_0}.}
\tag{7}
$$

**Proof.** Equation (2) identifies the operator to invert as

$$
B\longmapsto28I\operatorname{tr}B+28B-32B^{\mathsf T}.
$$

Its eigenvalues on (3) are $80,60,-4$. Split the bracket in (4) into the same three parts and divide by these eigenvalues. On a skew matrix $A$, the symmetric part is $12[C,A]$ and the skew part is $12\{C,A\}$; these give the second row of (6). On a symmetric trace-free $S$, the scalar part is $(32/3)\operatorname{tr}(CS)I$, the symmetric trace-free part is $4\{C,S\}-(8/3)\operatorname{tr}(CS)I$, and the skew part is $12[S,C]$. This gives the last row. The scalar source gives $32bC$ in (4), proving the first row. Finally $q_I=Q$, which proves (7). $\square$

In particular the quadratic action mixes the spin-one and spin-two source summands through the displayed commutators. Discarding those entries would change the actual body map.

## The full ordinary compound in this model

Let $J_1,J_2,J_3$ be the actual auxiliary skew-adjoint spin generators on $U$. For a matched or anisotropic net

$$
\Omega=\sum_i t_i x_iJ_i,
$$

the normalized ordinary second compound on the complete channel is exactly

$$
\begin{aligned}
(1\otimes Q^{-1})\Lambda^2\Omega
={}&
\sum_i t_i^2(J_i\otimes J_i)|_{\Lambda^2U}\otimes D_{E_{ii}}\\
&+\sum_{i<j}t_it_j
(J_i\otimes J_j+J_j\otimes J_i)|_{\Lambda^2U}
\otimes D_{(E_{ij}+E_{ji})/2}.
\end{aligned}
\tag{8}
$$

The same three auxiliary matrices occur in every term. Equations (6)--(8) are a complete constant-size body model for the all-auxiliary-spin problem.

At the matched net, the source has body spins $2,1,0$. Coupling them to the odd auxiliary spins in $\Lambda^2U$ gives stable total-spin multiplicities five for odd total spin and four for even total spin; the boundary summands must retain their actual Clebsch--Gordan range. These are the finite multiplicity maps whose determinants and actual normals are being investigated.

Equation (8) does not make those multiplicity matrices generic. Nor does the body isomorphism (2) imply injection of the auxiliary/body compound. The current purpose is a faithful complete model for proving that rank, with the full target quotient already built into (6).
