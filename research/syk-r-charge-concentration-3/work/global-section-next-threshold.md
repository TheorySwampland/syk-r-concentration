# One further generic dimension removed from the global kernel

Date: 2026-10-28. Status: the generic dimension bound below is proved using the completed actual rank-one derivation-family exclusion. The fixed-source restriction argument is stated explicitly. The constituent new proofs have not received a separate independent review, and unrestricted global-section vanishing and universal RC remain unresolved.

The unit [entry](../ENTRY.md) was reread in full. The actual shared base, all coefficient slots, the compatible constant term, and the same global source extension are retained. No finite $(q,N)$ enumeration or numerical rank certificate is used. Earlier notes remain unchanged.

## Actual coefficient field and rank

Put $p=2s\ge4$. Work on the common nonempty actual coefficient open supporting the previously proved source, response, Cartan, carrier, and derivation results. Fix the generic base and two first layers, and let $\mathbf k$ be their coefficient field. The omitted tuple varies in

$$
\mathcal E=\Lambda^{p-1}W\oplus(\Lambda^pW)^2\oplus\Lambda^{p+1}W.
$$

Let

$$
K=K_1,\qquad h=\dim_{\mathbf k}K,
\qquad \Phi_\tau=c+E_\tau:K\longrightarrow V,
\qquad R=\operatorname{rank}_{\mathbf k(\mathcal E)}\Phi_\tau.
$$

By the exact [second-jet criterion](second-jet-compatibility.md), restriction identifies the global kernel with a subspace $G_\tau\subseteq\ker\Phi_\tau$. Denote its generic dimension by $g$.

The [Cartan codimension theorem](global-section-cartan-codimension.md) gives

$$
g\le\max\{0,h-p\}.
\tag{1}
$$

It also gives the stronger conditional bound

$$
R<p\quad\Longrightarrow\quad
g\le\max\{0,h-R-p\},
\tag{2}
$$

because in that range the complete first-compatible kernel is the fixed subspace from the constant-first-kernel lemma.

The new [rank-one derivation-family theorem](global-section-rank-one-derivation.md) excludes, on one actual base and critical-pair open, every linear space $\Delta\subseteq\mathfrak{csp}(W)$ of dimension at least two with a linear functional family $\ell$ and common vectors $t'_0,t'_1$ satisfying

$$
\delta(\alpha\theta)=-\ell(\delta)(\theta)t'_0,
\qquad
\delta(\beta\theta)=-\ell(\delta)(\theta)t'_1
\quad(\delta\in\Delta,\ \theta\in E_p).
\tag{3}
$$

This exclusion is simultaneous in the space, the functional map, and the two response vectors. It is valid for coefficient-dependent families and after coefficient-field extension.

## A fixed subspace version of the boundary exclusion

**Lemma.** Let $L\subseteq K_1$ be a fixed $\mathbf k$-linear subspace of dimension $p+1$. If $\Phi_\tau|_L$ has generic rank $p$, its generic one-dimensional kernel cannot consist of restrictions of global kernel sections.

**Proof.** The boundary argument in [global-section-boundary-response.md](global-section-boundary-response.md) applies to this fixed source $L$ with the following exact dependencies.

* Every vector of $L$ is an actual pencil kernel with the same base and injective joint-column map $J$. Evaluation at a point of the binary pencil is injective on $L$, because a vanishing linear kernel value would give an element of the full $K_0=0$.
* The actual positive response-rank floor holds for every fixed vector of $L$. Differentiation in the omitted variables acts on the matrix $\Phi_\tau|_L$, with $L$ held fixed over $\mathbf k$. It gives the same rank-$p$ equality and dominant first-kernel map into $\mathbb P(L)$.
* The contraction-shadow equality, common-factor classification, and affine constant-term analysis concern the linear maps $k\mapsto\Gamma_k$ and $c|_L$. The fixed Cartan and affine-fiber exclusions apply to all vectors of $L$ whose full coefficient response vanishes, using their unique actual transports through $J$.
* Consequently the only remaining possibility is the full beta response on this source: a space $H\subset W^*$ of dimension $p+1$, an isomorphism $\lambda:L\to\Lambda^pH$, and one nonzero common response $q$ with $\Gamma_k=q\otimes\lambda(k)$.

These steps differentiate only in the omitted tuple when using $L$. They do not require that $L$ be preserved by raw first-layer coefficient derivatives, or that it be covariant under changes of the ordered binary-pencil basis. The supplementary statement about $D_\theta q$ at the end of the boundary note is not used here. In particular, the proof is not applying the whole-$K_1$ coefficient-plane theorem to $L$.

The [full beta Cartan factorization](global-section-boundary-cartan.md) then uses this isomorphism, the unrestricted actual coefficient directions, and the common generalized transport through $J$. Its vector-slice gluing and fixed-source fiber argument work with $L$ in place of the full line-kernel space. The [carrier gauge theorem](global-section-carrier-gauge.md) produces an injective linear map

$$
L\longrightarrow\mathfrak{csp}(W),\qquad k\longmapsto\delta_k,
$$

whose image satisfies the actual paired defect (3), with one common pair $t'_0,t'_1$. Injectivity follows from the same endpoint normalization $u_0(k)=-\delta_k\alpha$, $u_1(k)=-\delta_k\beta$: a zero derivation makes both endpoints zero and hence $k=0$.

Thus $\Delta$ has dimension $p+1\ge2$, contradicting the new theorem (3). Every input of this last theorem holds uniformly on the same actual coefficient open, independently of the chosen subspace $L$. $\square$

## Saturation of the previous bound is impossible

**Theorem.** For generic actual full coefficients,

$$
\boxed{
\dim H^0(\mathbb P(U),\mathcal K(1))
\le\max\{0,\dim K_1-p-1\}
=\max\{0,\dim K_1-2s-1\}.
}
\tag{4}
$$

**Proof.** If $h\le p$, (1) already gives $g=0$. Assume $h\ge p+1$. Since dimensions are integers, it suffices to exclude saturation $g=h-p>0$ in (1).

If $R>p$, first compatibility alone gives $g\le h-R<h-p$. If $0<R<p$, (2) also gives $g<h-p$. Finally, $R=0$ would make the entire affine first matrix zero. Its free part would vanish on the entire full space $K_1$, contrary to the [whole-pencil coefficient-plane theorem](global-section-pencil-bundle.md) when $K_1\ne0$.

This use of the whole-pencil theorem occurs before any source subspace is chosen and concerns the full $K_1$. It makes no closure assumption on a later slice.

Therefore saturation forces

$$
R=p,
\qquad
\dim G_\tau=h-p=\dim\ker\Phi_\tau
\quad\text{generically}.
$$

Since restriction gives an inclusion, this means

$$
\boxed{G_\tau=\ker\Phi_\tau\quad\text{on a generic omitted open}.}
\tag{5}
$$

Choose a fixed $\mathbf k$-linear subspace $L\subset K$ of dimension $p+1$ such that $\Phi_\tau|_L$ has generic rank $p$. Such a choice exists over the fixed coefficient field: over $\mathbf k(\mathcal E)$, a general $(p+1)$-plane surjects onto the rank-$p$ image; a corresponding nonzero minor gives a nonempty open in the Grassmannian over $\mathbf k$. The Grassmannian is rational and $\mathbf k$ is infinite, so that open has a $\mathbf k$-point. Equivalently, one may choose fixed linear combinations of a rational basis of $K$ outside the closed locus where every such minor vanishes identically in $\tau$.

The chosen $L$ is thus independent of the omitted tuple. Its restricted first kernel has generic dimension one, and by (5) this entire line consists of actual global restrictions. That contradicts the fixed-subspace boundary lemma. Saturation is impossible, proving (4). $\square$

All assertions can be made over the generic coefficient field and then spread to a nonempty actual coefficient open by clearing the finitely many denominators and retaining the relevant nonzero minors. The derivation-family theorem is already uniform in all coefficient-dependent spaces and maps, so the choice of $L$ introduces no new unproved uniformity requirement.

## Consequence and remaining threshold

The bound gives generic global-section vanishing whenever

$$
\boxed{\dim K_1\le2s+1.}
\tag{6}
$$

In particular, the complete first remaining boundary from the preceding batch is now excluded. A possible generic global survivor requires at least $2s+2$ linear pencil generators, and the generic global dimension is at most the excess over $2s+1$.

The stronger bound (2) remains available whenever the full first rank is below $p$. No conclusion that $\dim K_1$ satisfies (6) has been established, and (4) does not settle the unrestricted exploration goal.
