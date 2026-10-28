# The generic global bound after closing the third source threshold

Date: 2026-10-28. Status: the combined bound below is proved from the completed rank-one connection estimate and three actual fixed-source exclusions. The new constituent proofs await separate independent review. Unrestricted global-section vanishing and universal RC remain unresolved.

The unit [entry](../ENTRY.md) was reread in full during this continuation. Every restriction below keeps the same actual base, first layers, omitted coefficients, affine first constant, and global source equation. No finite physical parameter instance or numerical rank calculation is used.

## Full actual source and completed input

Put $p=2s\ge4$. Fix the generic actual base and first layers over their coefficient field $\mathbf k$. Let

$$
K=K_1,\qquad h=\dim_{\mathbf k}K,
\qquad\Phi_\tau=c+E_\tau,
\qquad R=\operatorname{rank}_{\mathbf k(\mathcal E)}\Phi_\tau.
$$

The exact second-jet theorem identifies the generic global kernel with a subspace $G_\tau\subseteq\ker\Phi_\tau$. Write $g=\dim G_\tau$. The previous [combined bound](global-section-rank-stratum-bound.md) is

$$
g\le\max\{0,h-p-2\}.
\tag{1}
$$

For $0<R<p$, the complete first-compatible kernel is a fixed invisible space of dimension $h-R$. The fixed-subspace Cartan theorem therefore gives

$$
g\le\max\{0,h-R-p-1\}.
\tag{2}
$$

The newly completed [rank-one connection theorem](global-section-rank-one-connection-closure.md) strengthens the case $R=1$ to

$$
\boxed{R=1\quad\Longrightarrow\quad
g\le\max\{0,h-p-3\}.}
\tag{3}
$$

This theorem is applied only to the full $K_1$. It obtains an actual nonzero connection defect on its codimension-one invisible subspace, and uses that defect before the fixed Cartan rank estimate.

The other new inputs apply to **any fixed actual source subspace** $L\subseteq K_1$ of dimension $p+3$:

* [global-section-rank-p-three-kernel.md](global-section-rank-p-three-kernel.md) excludes a generic global intersection when the restricted first rank is $p$, retaining its three first-compatible directions.
* [global-section-two-kernel-volume.md](global-section-two-kernel-volume.md) excludes a generic global intersection when that rank is $p+1$, retaining its two first-compatible directions and the distinction between first and global fibers.
* [global-section-third-shadow-cartan.md](global-section-third-shadow-cartan.md) excludes the rank-$p+2$ first line, including its dense source image and proper images of codimension one or two.

None of these three slice theorems requires $L$ to be preserved by raw first-layer derivatives or to be covariant under a change of binary-pencil basis. The rank-one connection theorem is used on the full source before selecting a slice; it is not transferred to an arbitrary subspace.

## The combined theorem

**Theorem.** For generic actual full coefficients,

$$
\boxed{
\dim H^0(\mathbb P(U),\mathcal K(1))
\le\max\{0,\dim K_1-p-3\}
=\max\{0,\dim K_1-2s-3\}.
}
\tag{4}
$$

**Proof.** If $h\le p+2$, (1) already gives zero. For $h\ge p+3$, it suffices by integrality to exclude saturation of (1):

$$
g=h-p-2>0.
\tag{5}
$$

If $R\ge p+3$, first compatibility gives $g\le h-R\le h-p-3$, contradicting (5). If $2\le R<p$, (2) gives the same strict bound. If $R=1$, use (3).

The case $R=0$ would make every first coefficient action vanish on the entire nonzero $K_1$. This is excluded by the actual [coefficient-plane theorem](global-section-pencil-bundle.md) and universal-linear vanishing. Again this input is used on the whole $K_1$, before any slice is chosen.

Consequently (5) can hold only if

$$
R\in\{p,p+1,p+2\}.
\tag{6}
$$

Choose a fixed coefficient-field subspace $L\subseteq K$ of dimension $p+3$ such that, at the generic omitted point,

$$
\operatorname{rank}(\Phi_\tau|_L)=R,
\qquad \dim(G_\tau\cap L)=1.
\tag{7}
$$

Such a choice exists. Over $\mathbf k(\mathcal E)$, preserving the first rank is a nonempty open condition on the source Grassmannian because $R\le p+2<p+3$. A general $(p+3)$-plane meets the $g$-plane $G_\tau$ in dimension

$$
g+(p+3)-h=1
$$

by (5). Thus the second condition is another nonempty open, and the two intersect by irreducibility. Clear the finitely many omitted-variable denominators in their defining minors and retain nonzero polynomial coefficients. This gives a nonempty open of the Grassmannian over $\mathbf k$ where (7) holds generically in $\tau$. The Grassmannian is rational and $\mathbf k$ is infinite, so a $\mathbf k$-point can be chosen there. Hence $L$ is fixed independently of the omitted tuple.

For each of the three ranks in (6), the corresponding fixed-source theorem listed above contradicts the nonzero generic global intersection in (7). This excludes (5), proving (4). $\square$

Every step occurs over the same fixed generic base and first-layer field, then spreads to a nonempty actual coefficient open using the retained nonzero minors. No unrelated target matrix or independently varying source section is substituted for the actual family.

## Consequence and remaining scope

Generic global sections now vanish whenever

$$
\boxed{\dim K_1\le2s+3.}
\tag{8}
$$

A remaining generic survivor therefore requires at least $2s+4$ linear pencil generators, and (4) bounds its dimension by the excess over $2s+3$. The proof supplies no upper bound on $\dim K_1$ and consequently does not prove unrestricted global-section vanishing or RC.

The separate [dense rank-one interval theorem](global-section-dense-rank-one-interval.md) gives a stronger exclusion under its dense first-line image hypothesis, but that hypothesis is not added to (4) or silently assumed for the remaining source sizes.

No RESULT edit or commit was made.
