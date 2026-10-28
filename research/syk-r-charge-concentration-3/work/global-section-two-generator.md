# Global vanishing for at most two linear pencil generators

Date: 2026-10-28. Status: the constant-first-kernel lemma and the generic global-section exclusion for $\dim K_1\le2$ are proved. The proof combines the actual first-response rank floor, the coefficient-plane theorem, and the newly completed fixed-transport Cartan exclusion. The arguments are new and have not received a separate independent review. Higher-dimensional moving second kernels remain open.

The unit [entry](../ENTRY.md) was reread in full. The full actual coefficient family, one fixed line, and the common global source correction are retained. No finite parameter instance or numerical exterior rank is used.

## Fixed actual family

Use $p=2s\ge4$ and the actual base and two first layers from [global-section-closure.md](global-section-closure.md). Work on the common nonempty coefficient open supporting all cited theorems. Let

$$
K=K_1,\qquad h=\dim K,
$$

over the field of the fixed generic base and first layers. The omitted coefficients vary in the actual vector space

$$
\mathcal E=E_{p-1}\oplus E_p^{\oplus2}\oplus E_{p+1}.
$$

The exact compatible first obstruction is an affine family of linear maps on this fixed source:

$$
\Phi_\tau:K\longrightarrow V,
\qquad
\Phi_\tau(k)=c(k)+E_\tau(k).
\tag{1}
$$

Here $c$ includes the complete fixed correction term, and $E_\tau(k)=\widehat E_k(\tau)$ is the actual corrected free response. Its target $V$ is the constrained first-derivative quotient, not the unrestricted cokernel derivative. The source $K$ is identified with the full line kernel using the injective actual base map.

Two established inputs will be used precisely:

* [Joint-column separation](joint-column-separation.md) proves that, for every $k\in K$, the map $\widehat E_k:\mathcal E\to V$ is either zero or has rank at least $p$.
* [Coefficient-plane descent](global-section-pencil-bundle.md) proves that $K\ne0$ implies some nonzero actual first coefficient action. Since the omitted directions $v\tau$ span the full coefficient space, $E$ cannot vanish identically on all of $K$ when $K\ne0$.

## A constant-first-kernel lemma

The following affine matrix statement is useful beyond the present application.

**Lemma.** Let $\Phi_\tau=c+E_\tau:K\to V$ be an affine family over a characteristic-zero field. Suppose every nonzero evaluation map

$$
E_k:\mathcal E\longrightarrow V,\qquad \sigma\longmapsto E_\sigma(k)
$$

has rank at least $p$. If the generic rank $r$ of $\Phi_\tau$ satisfies $r<p$, then its kernel on the maximal-rank open is the fixed subspace

$$
\boxed{
Z_c=\ker c\cap\bigcap_{\sigma\in\mathcal E}\ker E_\sigma.
}
\tag{2}
$$

**Proof.** Choose $\tau_0$ on the maximal-rank open and $k\in\ker\Phi_{\tau_0}$. Local constant rank permits extension of $k$ to a rational or local regular kernel section near $\tau_0$. Differentiation in any omitted-coefficient direction $\sigma$ gives

$$
E_\sigma(k)+\Phi_{\tau_0}(\partial_\sigma k)=0.
$$

Thus

$$
\operatorname{im}E_k\subseteq\operatorname{im}\Phi_{\tau_0},
\qquad \operatorname{rank}E_k\le r<p.
\tag{3}
$$

The assumed positive-rank floor forces $E_k=0$. Equation $\Phi_{\tau_0}k=0$ then gives $c(k)=0$, so $k\in Z_c$. Conversely every $k\in Z_c$ is killed by every $\Phi_\tau$. Equality follows on the maximal-rank open. The same argument after field extension proves the assertion at the generic point. $\square$

This application of the constant-rank derivative identity differs from the discarded unrestricted normal argument: the matrix family here is the already corrected compatible first obstruction itself, and (3) is compared with its proved positive evaluation-rank floor.

For the actual family, if $h\le p$ and $\Phi$ is generically noninjective, then $r\le h-1<p$. Consequently

$$
\boxed{h\le p\text{ and generic first compatibility survives}
\quad\Longrightarrow\quad
\ker\Phi_\tau=Z_c\text{ generically}.}
\tag{4}
$$

Thus in this range the first-compatible kernel cannot move with the omitted coefficients. It may still have dimension greater than one, and its subsequent second-compatible kernel can move inside it.

## The fixed quadratic input

The completed combination of

* [Cartan product factorization](cartan-product-factorization.md),
* [critical product derivation classification](critical-product-derivation.md), and
* [actual derivation closure](global-section-derivation-closure.md)

proves the following simultaneous actual statement. For every nonzero fixed $k\in K$ invisible to all first free directions, its quadratic Cartan potential

$$
\mathcal P_k(\tau)
=\left[\sum_g\tau_g T_{k,g}(v\tau)\right]
\tag{5}
$$

is not identically zero in $\tau$. Here $T_k$ is the unique actual coefficient transport through the same injective joint-column map. In fact the weaker identity obtained by wedging (5) with $v$ cannot hold for all $\tau$ unless $k=0$.

The statement is uniform in $k$ on one coefficient open. The finite carrier choices in the product reduction are made independently of the proposed transport, and the derivation theorem excludes every coefficient-dependent conformal symplectic derivation simultaneously.

If $k\in Z_c$, its first correction exists for every $\tau$ and is uniquely affine-linear in $\tau$. By the exact second-jet formula, the second obstruction on this fixed vector is a polynomial

$$
\Theta_\tau(k)=\Theta^{(0)}(k)+\Theta^{(1)}_\tau(k)+\Theta^{(2)}_\tau(k),
$$

whose quadratic part equals (5), up to the fixed sign convention. Therefore

$$
\boxed{0\ne k\in Z_c\quad\Longrightarrow\quad
\Theta_\tau(k)\text{ is not identically zero}.}
\tag{6}
$$

The lower-degree terms cannot cancel a nonzero homogeneous quadratic part.

## Exclusion of one or two generators

**Theorem.** If the generic actual pencil has $h=\dim K_1\le2$, then for generic actual omitted coefficients

$$
\boxed{H^0(\mathbb P(U),\mathcal K(1))=0.}
\tag{7}
$$

**Proof.** If $h=0$, restriction injection already proves the assertion. Assume $1\le h\le2$ and let $r$ be the generic first-obstruction rank.

If $r=h$, first compatibility is injective and there is no global kernel. Suppose instead that $r<h$. Since $p\ge4$, one has $r<p$, so the lemma identifies the first-compatible kernel with the fixed subspace $Z_c$.

Moreover $r\ne0$. Rank zero would make the entire affine matrix (1) zero, so every first free action on $K$ would vanish. The coefficient-plane theorem excludes this when $K\ne0$. Hence $r\ge1$.

For $h=1$, these inequalities are already contradictory. For $h=2$, the only deficient case is $r=1$, and $Z_c$ is a fixed line. Choose $0\ne k\in Z_c$. Equation (6) says that $\Theta_\tau(k)$ is a nonzero polynomial, hence is nonzero for generic $\tau$. Any element of the first-compatible kernel, even one with a rational $\tau$-dependent scalar, is a multiple of this same fixed $k$. It cannot belong to the second-compatible kernel there.

The exact second-jet theorem identifies that remaining kernel with the global section space, and restriction is injective. This proves (7). All generic assertions can be expressed by nonvanishing minors and nonzero polynomial coefficients, so they give nonempty Zariski opens in the actual full coefficient family. $\square$

The same reasoning gives a more general sufficient condition: if $r<p$ and $h-r\le1$, then the global kernel is generically zero. If $h-r=0$ it is excluded at first order; if $h-r=1$, the fixed quadratic theorem supplies the second-order exclusion.

Consequently any remaining generic global-section branch must have

$$
\boxed{\dim K_1\ge3.}
\tag{8}
$$

When additionally $h\le p$, a surviving branch must have a fixed first-compatible subspace $Z_c$ of dimension at least two. The unresolved motion then occurs entirely in the second Cartan kernel inside that fixed space. Collective nonvanishing (6) does not establish injectivity of one evaluated second-obstruction map on a higher-dimensional $Z_c$, and no such inference is made here.
