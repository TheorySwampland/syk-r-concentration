# A nonsingular quadrupole for every integer spin except three

Date: 2026-11-01. Status: a complete uniform operator derivation, pending independent review. This supplies an actual spin-two normal direction when its reduced coupling on a kernel representation is nonzero. It does not establish that coupling by itself and does not replace the full compound cokernel.

## Actual rank-two tensor operator

Let $R_T$ be the spin-$T$ representation, with integer $T\ge1$, and normalize

$$
J_zv_m=mv_m,\qquad
J_+v_m=\sqrt{H-m(m+1)}\,v_{m+1},\qquad
J_-v_m=\sqrt{H-m(m-1)}\,v_{m-1},
$$

where $H=T(T+1)$ and $-T\le m\le T$. Define the actual spin-two pencil

$$
\boxed{
A_\epsilon=3J_z^2-HI+\frac{\epsilon}{2}(J_+^2+J_-^2).
}
\tag{1}
$$

The normalization of the square roots can be removed by an invertible diagonal basis change; all conclusions are algebraic.

**Theorem.** If $T\ne3$, the polynomial $\det A_\epsilon$ is not identically zero. Thus a generic spin-two tensor operator on $R_T$ is invertible. At $T=3$, every operator in the spin-two summand of $\operatorname{End}(R_3)$ is singular.

## The only possible axial radical

At $\epsilon=0$, the eigenvalues are $3m^2-H$. If none vanishes, there is nothing to prove. Otherwise the kernel consists of the two weights $m,-m$ with

$$
H=3m^2,\qquad m>0.
\tag{2}
$$

The case $m=1$ would require $T(T+1)=3$ and is impossible. The case $m=2$ is exactly $T=3$. We first treat $m>2$.

Let $B=(J_+^2+J_-^2)/2$. Its only neighbors of $v_m$ have weights $m+2$ and $m-2$. Using (2), the squared matrix entries are

$$
b_+^2=\frac{m(4m^2-1)(m-2)}4,\qquad
b_-^2=\frac{m(4m^2-1)(m+2)}4.
\tag{3}
$$

The corresponding axial eigenvalues are

$$
d_+=12(m+1),\qquad d_-=12(1-m).
\tag{4}
$$

Both neighbors exist when $m>2$: the factors in (3) are nonzero, and $T(T+1)>(m+1)(m+2)$ gives $T\ge m+2$.

The complementary axial block is invertible. Its exact Schur complement on $\langle v_m,v_{-m}\rangle$ begins at order $\epsilon^2$, since $B$ has no diagonal entry and does not directly connect these two weights. The diagonal two-step sum is

$$
\boxed{
\frac{b_+^2}{d_+}+\frac{b_-^2}{d_-}
=-\frac{m^2(4m^2-1)}{8(m^2-1)}\ne0.}
\tag{5}
$$

Reflection gives the same diagonal coefficient at $-m$. Every $B$ step changes weight by two, so a path from $m$ to $-m$ uses at least $m>2$ steps. Consequently the off-diagonal Schur entries vanish at order two. The leading Schur matrix is therefore a nonzero scalar multiple of $\epsilon^2 I_2$, and its determinant has a nonzero coefficient at order four. Together with the complementary invertible block, this proves $\det A_\epsilon\not\equiv0$.

No integer parameter instance is being enumerated: (2)--(5) cover every possible axial zero.

## The exceptional spin three

For $T=3$, the weights $\pm2$ have zero axial eigenvalue. In (1), the vector $v_2-v_{-2}$ is killed by both the axial term and $B$, so this pencil is singular.

The whole spin-two operator space is singular as well. Realize $R_3$ as harmonic cubic polynomials in three Cartesian variables, and use rotation generators $L_i$. The harmonic polynomial $xyz$ satisfies

$$
L_1^2(xyz)=L_2^2(xyz)=L_3^2(xyz)=-4xyz.
$$

Hence every diagonal traceless quadratic combination $\sum_i a_iL_i^2$, $\sum_i a_i=0$, kills it. A dense open set of complex symmetric traceless coefficient matrices is orthogonally diagonalizable. Rotation transports the corresponding kernel vector, and the determinant vanishes on that dense open. Polynomial continuation makes it vanish on the entire spin-two space.

This exception is relevant when deciding whether a nonzero reduced spin-two coupling is enough: it is not enough on spin three.

## Use for an actual compound normal

Suppose an actual kernel representation $G\cong R_T$ has multiplicity one, and the self-projection of its full first normal is a nonzero equivariant spin-two tensor. After an invariant identification $G\cong G^*$, that projection is a nonzero scalar multiple of the standard spin-two operator space. Therefore (1) supplies a nonsingular projected normal whenever $T\ne3$.

For several kernel representations, the same parameter $\epsilon$ can be chosen outside the finite union of their determinant-zero sets, provided their full normal cross terms have already been removed by an actual kernel gap or retained in a joint calculation. This does not justify deleting cross terms merely from the separate diagonal results.

In the actual ternary spin-net problem, these spin-two directions arise from symmetric traceless relative coefficient recombination. The axial and biaxial members of (1) correspond to two components of that same relative parameter space; no independent perturbation of matrix entries of the compound is introduced.
