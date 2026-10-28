# The combined generic bound after the next response stratum

Date: 2026-10-28. Status: the combined bound below is proved from the completed fixed-subspace Cartan theorem and the two actual response-stratum exclusions. The new constituent proofs await separate independent review. Unrestricted global-section vanishing and universal RC remain unresolved.

The unit [entry](../ENTRY.md) was read in full during this continuation. All source restrictions below retain the same actual base, coefficient layers, compatible constant term, and global source equation. No finite parameter instance or numerical rank calculation is used.

## Fixed actual field and input

Put $p=2s\ge4$. Fix the generic actual base and two first layers over their coefficient field $\mathbf k$. The omitted tuple $\tau$ varies in the full actual omitted space $\mathcal E$. Let

$$
K=K_1,\qquad h=\dim_{\mathbf k}K,
\qquad \Phi_\tau=c+E_\tau:K\longrightarrow V,
\qquad R=\operatorname{rank}_{\mathbf k(\mathcal E)}\Phi_\tau.
$$

The exact [second-jet theorem](second-jet-compatibility.md) identifies the generic global kernel with a subspace $G_\tau\subseteq\ker\Phi_\tau$. Write $g=\dim G_\tau$.

The previous [combined threshold](global-section-next-threshold.md) gives

$$
g\le\max\{0,h-p-1\}.
\tag{1}
$$

If $R<p$, the [constant-first-kernel lemma](global-section-two-generator.md) makes the complete first-compatible kernel a fixed invisible subspace of dimension $h-R$. The strengthened [fixed-subspace Cartan theorem](cartan-fixed-subspace-incidence.md) removes at least $\min\{h-R,p+1\}$ dimensions there. Its quadratic leading minors remain nonzero in the full second matrix. Consequently

$$
\boxed{R<p\quad\Longrightarrow\quad
g\le\max\{0,h-R-p-1\}.}
\tag{2}
$$

The other completed inputs are the rank-$p$ exclusion in [global-section-rank-p-closure.md](global-section-rank-p-closure.md) and the rank-$(p+1)$ exclusion in [global-section-next-shadow.md](global-section-next-shadow.md), on a fixed source of dimension $p+2$.

## Scope of the fixed source slice

Both response-stratum exclusions apply to a fixed coefficient-field subspace $L\subseteq K_1$ of dimension $p+2$.

For restricted first rank $p$, the first-compatible space in $L$ has generic dimension two. The rank-$p$ proof starts with the projective incidence of this entire first-compatible space, and then uses the existence of a nonzero global combination in its exact Cartan equation. It does not assert that every first-compatible vector is global. Its classification and cancellation arguments use only the actual source vectors in $L$, the same injective $J$, the full inherited $K_0=0$, the response rank floor, and the compatible polynomial matrices restricted to $L$.

For restricted first rank $p+1$, the first-compatible space in $L$ is a line. A nonzero global intersection makes that line global, exactly the hypothesis of the next-shadow theorem. Its dense and hypersurface arguments use derivatives only in the omitted tuple, while $L$ is held fixed.

In neither case is raw coefficient-derivative closure of $L$, covariance of $L$ under changes of the binary-pencil basis, or a minimal-generator action on $L$ required. Supplementary statements about the action on the distinguished quadratic generator are not inputs to either exclusion. The fixed Cartan, carrier, and derivation theorems used by these arguments are uniform in the actual source subspaces and coefficient-dependent maps on the common generic base-layer open.

## Saturation and the fixed slice

**Theorem.** For generic actual full coefficients,

$$
\boxed{
\dim H^0(\mathbb P(U),\mathcal K(1))
\le\max\{0,\dim K_1-p-2\}
=\max\{0,\dim K_1-2s-2\}.
}
\tag{3}
$$

**Proof.** If $h\le p+1$, (1) already gives $g=0$. For $h\ge p+2$, dimensions are integers, so it suffices to exclude saturation

$$
g=h-p-1>0
\tag{4}
$$

of (1).

If $R\ge p+2$, first compatibility gives $g\le h-R<h-p-1$. If $0<R<p$, (2) gives the same strict inequality. The remaining possibility $R=0$ would make the whole affine first matrix zero on the full $K_1$. In particular every first free coefficient action on that entire space would vanish, contrary to [global-section-pencil-bundle.md](global-section-pencil-bundle.md) when $K_1\ne0$. This last input is applied only to the full $K_1$, before any source slice is chosen.

Thus (4) forces

$$
R\in\{p,p+1\}.
\tag{5}
$$

Choose a fixed $\mathbf k$-linear $(p+2)$-plane $L\subseteq K$ satisfying, at the generic omitted point,

$$
\operatorname{rank}(\Phi_\tau|_L)=R,
\qquad
\dim(G_\tau\cap L)=1.
\tag{6}
$$

Such a choice exists. Over $\mathbf k(\mathcal E)$ the first condition holds on a nonempty open of the source Grassmannian, since $R\le p+1<p+2$. A general $(p+2)$-plane meets the $g$-plane $G_\tau$ in dimension

$$
g+(p+2)-h=1
$$

by (4), so the second condition is also a nonempty open. Their intersection is nonempty by irreducibility of the Grassmannian. Clearing the finitely many omitted-variable denominators and taking nonzero polynomial coefficients of its defining minors gives a nonempty open over $\mathbf k$ on which these conditions hold generically in $\tau$. Since the Grassmannian is rational and $\mathbf k$ is infinite, it has a $\mathbf k$-point in that open. Hence $L$ can be chosen independently of $\tau$.

If $R=p$, (6) gives a nonzero generic global intersection inside the two-dimensional restricted first kernel, contradicting the completed rank-$p$ slice exclusion. If $R=p+1$, that intersection is the entire restricted first-kernel line, contradicting the completed next-shadow slice exclusion. Their applicability is exactly the fixed-source scope stated above; no additional derivative closure of $L$ is inferred.

Both alternatives in (5) are impossible. Saturation (4) is therefore excluded, proving (3). $\square$

The argument takes place over the field of the fixed generic base and first layers and then spreads to a nonempty actual coefficient open. All finite intersections of coefficient opens and all fixed source choices preserve the original actual coefficient family.

## Consequence

Generic global sections vanish whenever

$$
\boxed{\dim K_1\le2s+2.}
\tag{7}
$$

A remaining generic survivor requires at least $2s+3$ linear pencil generators, and (3) bounds its dimension by the excess over $2s+2$. The proof does not supply an upper bound on $\dim K_1$, so it does not establish unrestricted global-section vanishing or universal RC.
