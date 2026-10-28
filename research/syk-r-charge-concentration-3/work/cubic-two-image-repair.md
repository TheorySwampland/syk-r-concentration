# Cubic repair as separation of two actual endpoint images

Date: 2026-10-28. Status: the exact reduction and necessary dimension condition below are proved. Separation of the two images is not proved. This is a condition for the common-variable induction architecture, not a counterexample to full-space RC. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. This note uses the saved [lowest-degree factor theorem](radical-action-stratum.md#the-lowest-degree-factor-theorem) and keeps its actual incoming quotient. It does not impose an endpoint multiplicity selector or replace an exterior coefficient action by an arbitrary matrix.

## The exact quotient map

Set $q=3$, let $\dim V=2p+2$, and suppose $C\in\Lambda^3V$ has the lower gap

$$
H_C^j=0\qquad(j<p).
\tag{1}
$$

Fix a nonzero vector v, choose a complement W, and write

$$
C=C_0+vC_1,\qquad
C_0\in\Lambda^3W,\quad C_1\in\Lambda^2W,
\qquad M=H_{C_0}(W).
$$

Thus $\dim W=2p+1$. Put

$$
U=M^{p-1},\qquad J=M^p.
$$

The cone argument in the factor theorem gives

$$
M^j=0\quad(j<p-1),\qquad
C_1:U\longrightarrow M^{p+1}\text{ is injective},
\tag{2}
$$

and multiplication by v identifies

$$
\ker\bigl(v:H_C^p\to H_C^{p+1}\bigr)=vU.
\tag{3}
$$

The first assertion of (2) follows from the lower cokernel recurrence. The second is the kernel term of the cone sequence in degree $p-1$, which vanishes by (1). The map $U\to H_C^p$ in (3) is injective.

Now write an actual quadratic coefficient as

$$
B=B_0+vB_1,\qquad B_0\in\Lambda^2W,\quad B_1\in W.
$$

On a class $v\beta$ from (3), the B action is $vB_0\beta$. At the target degree, the same cone sequence gives

$$
\ker\bigl(v:M^{p+1}\to H_C^{p+2}\bigr)=C_1U.
\tag{4}
$$

Consequently,

$$
\boxed{
\ker(B|_{H_C^p})\cap\ker(v|_{H_C^p})
\simeq
\ker\!\left(
B_0:U\longrightarrow M^{p+1}/C_1U
\right).}
\tag{5}
$$

The identification sends the right-hand class $\beta$ to $v\beta$. In particular $B_1$ has no effect on this joint kernel. Equation (4), including the quotient by $C_1U$, is essential; ambient injectivity of $B_0$ on representatives would not prove (5)'s right-hand map injective.

Since $C_1|_U$ is injective, projection to the second summand identifies the kernel of

$$
\Phi_{C_1,B_0}:U\oplus U\longrightarrow M^{p+1},
\qquad
(\alpha,\beta)\longmapsto C_1\alpha+B_0\beta
\tag{6}
$$

with the kernel in (5). The first component is uniquely determined by the second. Thus

$$
\boxed{
(B,v):H_C^p\longrightarrow H_C^{p+2}\oplus H_C^{p+1}
\text{ is injective}
\iff
\Phi_{C_1,B_0}\text{ is injective}.}
\tag{7}
$$

This is a two-image separation problem on the preceding odd-dimensional endpoint: both actual quadratic maps must be injective and their images must intersect trivially.

## The generic coefficient interpretation

For a generic triple $(C,B,D)$ with $D\in V$, one may normalize the nonzero vector D to v by a linear change of coordinates. In the resulting decomposition, $C_0,C_1,B_0,B_1$ remain independent exterior coefficient blocks. On a fixed cohomology-rank open, all the maps in (2)--(7) are maps of vector bundles, so injectivity is an open rank condition.

Therefore, assuming the old generic even-dimensional RC statement needed for (1), generic actual cubic column repair is equivalent to injectivity of (6) for the full generic odd coefficient $C_0$ and two independent generic quadratic coefficients $C_1,B_0$. The first quadratic image is already injective because the old even coefficient is RC. The additional requirement is that the second image avoid the first one.

This reformulation does not control $\dim U$. That dimension is an allowed odd endpoint multiplicity. It is not replaced by its parity-minimal value.

## A primitive target and an architecture obstruction

For full generic $C_0$, the inherited [coefficient-differentiation identity](uniform-construction.md) gives

$$
\Lambda^{\ge3}W\,M=0.
\tag{8}
$$

Hence every quadratic image of U is annihilated by W. Top-wedge duality on the $(2p+1)$-dimensional space identifies

$$
\operatorname{Soc}(M)^{p+1}
=\{\xi\in M^{p+1}:W\xi=0\}
\simeq\bigl(J/(WU)\bigr)^*.
\tag{9}
$$

Indeed $M^{p+1}$ pairs perfectly with J, and the condition $W\xi=0$ is precisely orthogonality to $WU\subseteq J$. Write

$$
G=J/(WU),\qquad u=\dim U,\quad g=\dim G.
$$

Both maps in (6) therefore have the same fixed target $G^*$. In particular,

$$
\boxed{
\dim\bigl(\ker B\cap\ker v\bigr)
=\dim\ker\Phi_{C_1,B_0}
\ge\max\{0,2u-g\}.}
\tag{10}
$$

Equivalently, after dividing out the already injective image $C_1U$, the actual repair map has source dimension u and target dimension $g-u$:

$$
B_0:U\longrightarrow G^*/C_1U.
\tag{11}
$$

Thus

$$
\boxed{g\ge2u}
\tag{12}
$$

is necessary for generic cubic repair in this architecture. This requirement is stronger than the $g\ge u$ required merely for the first quadratic image to inject.

No inequality violating (12) is proved here for the actual generic endpoint module. Conversely, (12) alone does not imply separation: the family of quadratic actions may occupy a proper matrix space with intersecting images. If a violation were established, it would obstruct the common-variable construction on the stated coefficient stratum. It would not refute RC for the full coefficient space in dimension $2p+4$.

## Remaining coefficient condition

The reduction exchanges a moving B radical in even dimension for the actual two-copy endpoint map (6) in one lower odd dimension. It retains the quotient coefficient, both independently variable quadratic blocks, and the incoming image in (4).

The unresolved statement is actual two-image separation in the primitive target (9). Collective faithfulness, a small number of endpoint classes in particular dimensions, or a dimension comparison by itself does not prove it. For the first-wall even-action route, the analogous one-copy map is already a substantive open condition; the cubic all-dimensional common-variable route asks for this stronger two-copy version.
