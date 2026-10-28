# The exact quadratic symmetric-algebra saturation problem

Date: 2026-10-28. Status: the presentation, grading identification, and inverse-chart support restriction below are proved. The critical saturation equality remains unproved. All homology and symmetric powers are ordinary; no restricted Koszul boundary quotient is substituted.

This note makes the [symmetric-square torsion reduction](koszul-derived-depth.md) concrete for the actual truncated-square ideal. The finite syzygy-generation theorem is the reused BGK input recorded in [koszul-primary-structure.md](koszul-primary-structure.md), not a new theorem here.

## The exact presentation and grading

Let $n\ge2$, $R=\mathbb C[a_0,\ldots,a_n]$, and

$$
b_r=\sum_{i+j=r}a_i a_j,\qquad I=(b_0,\ldots,b_n).
$$

Put $S=R[T_0,\ldots,T_n]$, with coefficient bidegrees

$$
\deg a_i=(1,0),\qquad\deg T_i=(0,1).
$$

The actual internal degree represented by bidegree $(c,j)$ is $c+2j$, since $T_i$ represents the degree-two generator $b_i$ of I. Define

$$
L_k=\sum_{j=0}^{k}(3j-2k)a_{k-j}T_j
\quad(1\le k\le n),
$$

$$
V_{ij}=b_iT_j-b_jT_i\quad(0\le i<j\le n),
\qquad \mathcal J=(L_k,V_{ij}),\qquad\mathcal L=(L_k).
\tag{1}
$$

The reused finite first-syzygy theorem states that the corresponding $\mu_k$ and Koszul syzygies generate every relation among the $b_i$. Hence

$$
\boxed{\operatorname{Sym}_R(I)\simeq S/\mathcal J.}
\tag{2}
$$

In particular the ordinary symmetric square is the T-degree-two strand, with internal grading as specified above. The requested ordinary homology degree is therefore

$$
\boxed{
H^0_{\mathfrak m}(H_1)_{n+2}
\simeq
\left[(\mathcal J:\mathfrak m^\infty)/\mathcal J\right]_{(n-2,,2)},}
\tag{3}
$$

where $\mathfrak m=(a_0,\ldots,a_n)$ acts only through the source coefficients. Equation (3) follows from the proved ordinary identification $H^0_{\mathfrak m}(H_1)\simeq H^0_{\mathfrak m}(\operatorname{Sym}^2_R I)$.

The [unit-orbit theorem](koszul-unit-orbit.md) applies to this torsion submodule as well. Equivalently, the right side of (3) is

$$
\boxed{\left[(\mathcal J:a_n^\infty)/\mathcal J\right]_{(n-2,,2)}.}
\tag{4}
$$

Thus (3)--(4) are explicit saturation equalities in one actual bigraded presentation. Finite first-homology generation alone does not prove either equality is zero.

## The actual Rees saturation

Let $\mathcal P$ be the kernel of the map

$$
S\longrightarrow R[s],\qquad T_i\longmapsto b_i s.
$$

It defines the actual Rees algebra. Since $b_0=a_0^2$, after inverting $a_0$ the equations $L_k$ are triangular and imply $T_i=(b_i/b_0)T_0$. The Koszul relations are then redundant. The resulting quotient is the domain $R[a_0^{-1},T_0]$. Consequently

$$
\boxed{\mathcal P=\mathcal L:a_0^\infty
=\mathcal J:a_0^\infty.}
\tag{5}
$$

The module in (3) is a submodule of $\mathcal P/\mathcal J$, but need not equal it. Saturation by $a_0$ removes all source torsion, whereas saturation by $\mathfrak m$ retains only the contribution supported at the source origin. Confusing these two saturations would replace the requested degree-two torsion statement by a stronger unproved linear-type assertion.

## The inverse-chart restriction

The linear equations in (1) have the matrix form

$$
\mathcal N(T)a=0,\qquad
\mathcal N_{k,i}=(k-3i)T_{k-i},
\quad1\le k\le n,\quad0\le i\le n,
\tag{6}
$$

with $T_j=0$ outside $0\le j\le n$. Let $g_0,\ldots,g_n$ be the degree-n inverse coordinates from the formal square root in [koszul-unit-orbit.md](koszul-unit-orbit.md). The signed maximal minors of (6) are one common nonzero scalar times these $g_i$.

Indeed the minor deleting column zero is $(-2)^n n!T_0^n$, and $g_0=T_0^n$. Both the cofactor vector and g belong to the kernel of (6), which has rank one over the fraction field. They therefore agree up to that same scalar on $T_0\ne0$, and hence polynomially. This also proves

$$
\boxed{\sqrt{(g_0,\ldots,g_n)}=(T_0,T_1).}
\tag{7}
$$

For (7), $g_0=T_0^n$, and $g_n\bmod T_0=\binom{1/2}{n}T_1^n$. Every other $g_i$ is divisible by $T_0$.

On each open chart $g_i\ne0$, equation (6) solves a as a scalar multiple of $g(T)$. The quotient by $\mathcal L$ on that chart is consequently a polynomial ring in that scalar over $\mathbb C[T]_{g_i}$ and is a domain. The inverse identity is

$$
b_j(g(T))=T_jT_0^{2n-1}.
\tag{8}
$$

Thus every $V_{ij}$ vanishes in this chart. Moreover the open subset where $T_0\ne0$ and the scalar is nonzero is dense and is already the Rees graph. Therefore

$$
\boxed{\mathcal P_{g_i}=\mathcal J_{g_i}=\mathcal L_{g_i}.}
\tag{9}
$$

It follows that every failure of linear type is supported over the inverse base locus:

$$
\boxed{\operatorname{Supp}_S(\mathcal P/\mathcal J)
\subseteq V(T_0,T_1).}
\tag{10}
$$

In particular the torsion sought in (3) is supported simultaneously at $a_0=\cdots=a_n=0$ and at $T_0=T_1=0$. This is a support restriction, not a degree-two vanishing theorem.

## The remaining finite equality

The exact unresolved target is

$$
\boxed{
(\mathcal J:\mathfrak m^\infty)_{(n-2,,2)}
=\mathcal J_{(n-2,,2)},}
\tag{11}
$$

or its equivalent last-source-variable form (4). All repeated coefficients, the quadratic-generator shifts, and the ordinary boundary module are explicit in (1)--(11).

The original ideal's proved $G_\infty$ property in [koszul-rees-structure.md](koszul-rees-structure.md) is compatible with this presentation. It does not by itself imply (11). Likewise, failure of linear type for the inverse ideal neither proves nor disproves the particular original degree-two saturation equality.
