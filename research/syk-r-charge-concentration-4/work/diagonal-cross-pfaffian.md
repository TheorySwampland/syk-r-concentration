# A cross-coefficient chain removes the Pfaffian base scheme

Date: 2026-11-01. Status: the full constant-rank theorem and explicit maximal-Pfaffian vector below have elementary uniform proofs, pending independent review. The construction lies outside the failed one-sided Kronecker-extension family. No body-compound injection or RC theorem is claimed.

The [entry](../ENTRY.md) was reread in full. The [one-sided family obstruction](cycle-mixed-interface.md), its [Pfaffian defect](kronecker-extension-pfaffian.md), and the [full third-coefficient formula](full-third-coefficient.md) motivate retaining a genuine cross block. No finite physical-parameter enumeration or numerical rank is used.

## The actual ternary matrix

Let $h\ge1$, $X=\mathbb C^{h+1}$ with basis $e_0,\ldots,e_h$, and $Y=\mathbb C^h$ with basis $u_0,\ldots,u_{h-1}$. Choose pairwise distinct scalars $t_0,\ldots,t_{h-1}$ and nonzero scalars $a_0,\ldots,a_{h-1}$. Put

$$
f_i=x+t_i y,\qquad
M u_i=f_i e_i+z e_{i+1}.
\tag{1}
$$

Let $\Xi$ be the rank-two alternating top matrix with

$$
\Xi_{i,h}=a_i,\qquad \Xi_{h,i}=-a_i\quad(0\le i<h),
\tag{2}
$$

and all other entries zero. The actual linear alternating net is

$$
\boxed{\Omega=\begin{pmatrix}y\Xi&M\\-M^{\mathsf T}&0\end{pmatrix}.}
\tag{3}
$$

The mixed block in (1) is the old Kronecker pencil plus the independent-looking coefficient $y\Gamma$, where $\Gamma u_i=t_i e_i$. The theorem below does not assert that every parameter $t_i$ survives every auxiliary gauge; only the displayed actual family is used. In particular, no coefficient-separation argument is based on treating these parameters as free detector observations.

## The rectangular rank-drop locus is explicit

If $z\ne0$, the minor in rows $1,\ldots,h$ of $M$ has determinant $z^h$, so $M$ has rank $h$. If $z=0$, it is diagonal in its first $h$ rows with entries $f_i$ and has zero last row. The distinctness of the $t_i$ implies that its only projective rank-drop points are

$$
\boxed{P_i=[x:y:z]=[-t_i:1:0],\qquad0\le i<h.}
\tag{4}
$$

At each $P_i$ the rank is exactly $h-1$, and

$$
\ker M(P_i)=\mathbb C u_i,
\qquad
\ker M(P_i)^{\mathsf T}=\operatorname{span}\{e_i,e_h\}.
\tag{5}
$$

The scheme of maximal minors may be nonreduced; no reducedness assertion is needed. Formula (5) concerns the exact pointwise rank, including every possible point of rank drop.

## The full alternating net has constant maximal rank

At a point where $M$ has rank $h$, its transpose has a one-dimensional kernel $K\subset X$. A vector $(u,v)$ in the kernel of (3) must have $u\in K$ and

$$
y\Xi u+Mv=0.
\tag{6}
$$

Since $\operatorname{im}M=K^\perp$, equation (6) is soluble for every $u\in K$: its sole compatibility condition is $u^{\mathsf T}\Xi u=0$, which holds by skewness. The lower vector $v$ is unique. Hence the kernel of (3) has dimension one.

At $P_i$, take (6) modulo $\operatorname{im}M$. Its restriction to the two-dimensional $K=\ker M^{\mathsf T}$ is the alternating form $y\Xi|_K$. In the basis $(e_i,e_h)$ its nonzero entry is $a_i$, because $y=1$. Thus it is nondegenerate. Equation (6) forces $u=0$, after which $v$ is an arbitrary member of the one-dimensional kernel in (5).

This treats all points of $\mathbb P^2$ and proves

$$
\boxed{\operatorname{rank}\Omega(x,y,z)=2h
\quad\text{for every }[x:y:z]\in\mathbb P^2.}
\tag{7}
$$

Equivalently, the homogeneous maximal-Pfaffian ideal has height three. The coefficient origin remains the only affine common zero. This conclusion holds already for the rank-two top form (2); a full top alternating matrix is unnecessary for (7).

## Every maximal Pfaffian is a polynomial

With empty products interpreted as one, define

$$
p_i=(-1)^i z^{h-i}\prod_{j=0}^{i-1}f_j
\quad(0\le i\le h),
\tag{8}
$$

and

$$
q_i=(-1)^{h+1}y
\sum_{k=0}^{i}(-z)^{i-k}a_k
\left(\prod_{j=0}^{k-1}f_j\right)
\left(\prod_{j=i+1}^{h-1}f_j\right)
\quad(0\le i<h).
\tag{9}
$$

All entries have degree $h$. The first identity is

$$
f_i p_i+z p_{i+1}=0,
$$

so $M^{\mathsf T}p=0$. The consecutive sums in (9) telescope to

$$
f_i q_i+z q_{i-1}=-y a_i p_h
\quad(0\le i<h),\qquad q_{-1}=0,
\tag{10}
$$

while the final row gives

$$
z q_{h-1}=y\sum_{i=0}^{h-1}a_i p_i.
\tag{11}
$$

Equations (10)–(11) are exactly $Mq=-y\Xi p$. Therefore

$$
\boxed{\Omega\begin{pmatrix}p\\q\end{pmatrix}=0.}
\tag{12}
$$

As in the [one-sided Pfaffian calculation](kronecker-extension-pfaffian.md), deleting an $X$ coordinate forces every remaining $Y$ coordinate to pair through $M$. Its Pfaffian is the corresponding determinant minor, giving (8) with one consistent overall sign. Over the fraction field $M$ has full column rank and (3) has a one-dimensional kernel. Hence its remaining signed Pfaffians are exactly (9), with the same overall normalization. No rational denominator is left in these formulas.

At the rectangular rank-drop point $P_i$, every $p_j$ vanishes, and (9) reduces to

$$
\boxed{q_j(P_i)=0\ (j\ne i),\qquad
q_i(P_i)=(-1)^{h+1}a_i\prod_{j\ne i}(t_j-t_i)\ne0.}
\tag{13}
$$

This is also a direct Pfaffian proof that every rectangular base point is removed by the full skew extension.

## The remaining body problem

For the actual body null coordinates $x,z$ with mixed form $y$, choosing all $t_i\ne0$ makes every $f_i=x+t_i y$ nonnull. Its square is therefore a Lefschetz isomorphism between the critical body source and target. These literal inverses may be used in a subsequent compound elimination; their normalized products need not commute.

The earlier $\Gamma$ self-normal vanishes on the unequal-string no-go subspace at the degenerate Kronecker limit. Equations (7) and (13) show that this first-order vanishing does not preserve the Pfaffian base scheme under the full deformation. They do not prove that the corresponding critical body kernel is repaired: a basepoint-free net and a body-compound injection are distinct assertions.

The available new target is an exact chain or resolvent transfer for (3), using the invertible $f_i^2$ maps while retaining all moving sources and parameter correlations. No such transfer-to-injection theorem is supplied here. The general RC objective remains unresolved.
