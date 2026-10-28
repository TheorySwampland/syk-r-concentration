# Canonical-next source after the generic-net jet vanishing

Date: 2026-10-28. Status: the exact canonical-next identification and its generic eta-cycle exclusion below are proved. Independent review pending. The even noncanonical-next conductor kernel remains open.

This is a consequence of the actual [product map](spin-compound-product-kernel.md), [fixed-truncation scalar-inverse theorem](conormal-truncation-conductor.md), and [generic-net primitive jet theorem](spin-net-primitive-jet.md). It uses no replacement of an image by its tensor product and no dimension-only identification of the source.

## A trace-free reconstruction from the scalar-inverse theorem

Put $h\ge2$, $q=2h+1$, $r=h+1$, and $W=Z\oplus\mathbb Cz$ with $\dim W=2q+3$. Let $\Omega$ be an actual ternary linear Pfaffian net in the fixed body three-space, with Pfaffian column P. Work on the common net open where the saved first-factor and Pfaffian multiplication statements hold:

$$
\ker\bigl(\Omega:U\otimes\Lambda^{2h}W\to U\otimes\Lambda^{2h+2}W\bigr)=\mathbb CP,
\qquad
P:\Lambda^2W\to U\otimes\Lambda^{2h+2}W
\text{ is injective}.
\tag{1}
$$

The height-three and ideal-square conditions required for the conductor theorem are retained. These actual opens have spin witnesses and may be intersected with the new generic-net jet open.

Let $\mathcal X_{\rm can}$ denote the ordinary second-compound kernel whose first-factor image lies in the canonical part of the next first-order kernel. In fixed dual coordinate bases, an element is a skew matrix X of body degree $2h$ with

$$
F(X)=-X\Omega=P\beta^{\mathsf T},
\qquad \beta\in U\otimes\Lambda^2W.
\tag{2}
$$

By (1), the vector $\beta$ is unique. Let $\alpha_i=\nabla_\Omega P_i$ be the actual universal Pfaffian gradients restricted to the same net, and put

$$
\Phi(\beta)=-\sum_i\alpha_i\beta_i,\qquad
\tau=P^{\mathsf T}\beta.
$$

The literal one-factor identity
$\alpha_i\Omega=Pe_i^{\mathsf T}-P_iI_U$
gives

$$
\boxed{F(X-\Phi(\beta))=\tau I_U.}
\tag{3}
$$

The conductor theorem proves, at exactly these body degrees, that any scalar-inverse equation

$$
Z\Omega=\lambda I_U,\qquad
Z\in\Lambda^2U\otimes\Lambda^{2h}W,\quad
\lambda\in\Lambda^{2h+2}W
$$

forces $Z=0$ and $\lambda=0$. It follows from the complete third-Tor vanishing of the common truncation $S/\mathfrak m^{2h}$, with the actual body resolution retained. Applying it to (3) proves

$$
\boxed{\tau=0,\qquad X=\Phi(\beta).}
\tag{4}
$$

Thus the trace vanishes by an actual map theorem. No generic nondegeneracy of a separately moving Gram subspace is assumed.

Conversely, every $\beta$ with $P^{\mathsf T}\beta=0$ gives an ordinary-compound cycle $\Phi(\beta)$, since its first image is $P\beta^{\mathsf T}$. The reconstruction is injective by (1). Therefore

$$
\boxed{
\mathcal X_{\rm can}
\cong
\ker\bigl[P^{\mathsf T}:U\otimes\Lambda^2W\to\Lambda^{2h+2}W\bigr].}
\tag{5}
$$

## The precise scalar-Tor quotient

The scalar Pfaffian resolution identifies the quotient of (5) by its actual incoming constant $\Omega U$ with

$$
\operatorname{Tor}_1^S(A,\Lambda W)_{2h+2},
\qquad A=S/(P).
$$

Under the one-factor identity, the gradient lift of $\Omega a$ is $P\wedge a$, up to the fixed harmless exterior sign. The map $a\mapsto P\wedge a$ is injective: the Pfaffian coordinates are linearly independent in the actual invariant body degree h, before its first body relation. Hence

$$
\boxed{
0\longrightarrow P\wedge U
\longrightarrow\mathcal X_{\rm can}
\longrightarrow
\operatorname{Tor}_1^S(A,\Lambda W)_{2r}
\longrightarrow0,
\qquad \dim(P\wedge U)=q.}
\tag{6}
$$

All these are actual subspaces and maps for the same net.

For $h\ge3$, the generic-net jet theorem makes the last term zero on a nonempty actual net open. Intersecting the opens therefore gives

$$
\boxed{\mathcal X_{\rm can}=P\wedge U,\qquad
\dim\mathcal X_{\rm can}=q
\quad\text{for generic actual nets and odd }q\ge7.}
\tag{7}
$$

This removes the entire noncanonical part of the canonical-next source. It does not say that the whole second-compound kernel has dimension q: the next noncanonical Tor intersection is separate.

For $h=2$, the generic quadratic inverse system retains the four-dimensional primitive multiplicity. The corresponding actual dimension is
$q+4\dim\Lambda^2_0E=5+4\cdot14=61$.
Equation (7) is not claimed in that range.

## Eta-cycle exclusion at the resulting range

Let $\eta\in\Lambda^qW$ be full generic. Every nonzero vector X in the canonical-next source has at least one nonzero component $\alpha\in\Lambda^{q-1}W$. Its coefficient-evaluation map

$$
\Lambda^qW\longrightarrow\Lambda^{2q-1}W,
\qquad \eta\longmapsto\eta\wedge\alpha
$$

has rank at least

$$
\boxed{\binom{\dim W-(q-1)}q=\binom{q+4}{4}.}
\tag{8}
$$

For example, select a nonzero leading exterior monomial of $\alpha$ and multiply it by the distinct q-subsets of its complementary coordinate set; the corresponding leading output monomials are independent. The tuple evaluation $\eta\mapsto\eta X$ has at least the same rank.

For the q-dimensional source in (7), the projective source has dimension $q-1$, strictly less than (8). The incidence of pairs $(\eta,[X])$ with $\eta X=0$ therefore projects to a proper subset of the eta coefficient space. Consequently

$$
\boxed{\mathcal X_{\rm can}\cap\ker(\eta\wedge-)=0
\quad\text{for generic }(\Omega,\eta),\quad\text{odd }q\ge7.}
\tag{9}
$$

The actual source rank is constant on the net open used in (7), so the same incidence argument applies over that open as a projective bundle. The net and eta conditions are imposed on one common coefficient choice.

At $q=5$, the retained dimension is 61, whereas the lower evaluation rank in (8) is $\binom94=126$. The same argument still proves the canonical-next eta-cycle exclusion, although that source does not reduce to $P\wedge U$. Thus the eta-cycle exclusion itself holds on the stated generic opens for every odd $q\ge5$.

This is an exclusion of eta-closed vectors in the actual raw canonical-next source. It does not settle the separate even noncanonical-next source or arbitrary inhomogeneous eta-boundary primitives. In particular, no stronger eta theorem on $P\cdot\Lambda^2W$ and no $q\ge9$ threshold is needed for (9).

No finite physical instance, numerical rank certificate, independent re-review, RESULT edit, or commit was used.
