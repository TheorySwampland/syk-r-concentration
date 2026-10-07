# Pointwise paired selection at bottom degree two

Date: 2026-10-08. Author: Lacia, `/root/global_exterior_mechanism_reset`. Status: bounded analytic contribution. Root and the uninvolved contributor `/root/kernel_leaf_commutativity` independently checked the complete proof; neither found a mathematical gap. This focused check is not a broader acceptance campaign. Root independently identified the useful dual paired-quintic triangle equations after receiving the initial common-image reduction; the author supplied the Hall assignment and the selection proof below. The already reviewed eight-variable cubic witness is used only as a base case, without replaying its certificate. No coefficient scan or numerical rank calculation was made. The Markdown style skill is applied.

## Statement

Let

$$
V=\bigoplus_{i=1}^K V_i,\qquad V_i=\langle x_i,y_i\rangle,
\qquad p_i=x_i y_i,\qquad E=\Lambda V,
$$

and put

$$
\mathcal B_{K,j}=((p_1,\ldots,p_K)^j)_{2j+1}.
$$

**Theorem.** For every $h\ge2$, set $K=h+2$ and $q=2h+1=2K-3$. For every $D\in\mathcal B_{K,h}$ with actual GCW cohomology, there exists $A\in\mathcal B_{K,h-1}$ such that both $A$ on $V$ and

$$
C=D+xyA\in\mathcal B_{K+1,h}
\tag{1}
$$

on $V\oplus\langle x,y\rangle$ have actual GCW cohomology. For this fixed $D$, the successful choices include a nonempty Zariski-open subset of the full allowed $A$-space.

Thus one can choose a successful bare coefficient for every good old $D$ when its bottom degree is two. This differs from saying that every good $A$ works: the [paired boundary counterexample](pair-order-recursion.md) disproves that latter statement already at $(K,h)=(4,2)$. The theorem does not treat arbitrary bottom degree, supply a fixed-$q$ cofinal recursion, or add a full-space RC parameter.

The proof has two independent ingredients: existence of an injective paired map $A:E^2\to E^{2K-3}$, and vanishing of the intersection of all such images with the allowed $D$-space.

## Paired two-form injection

Write

$$
\mathcal A_K=\mathcal B_{K,K-3}\subseteq E^{2K-5},
\qquad
\mathcal O_K=\{A\in\mathcal A_K:\mu_A:E^2\to E^{2K-3}
\text{ is injective}\}.
\tag{2}
$$

We prove that $\mathcal O_K$ is nonempty for every $K\ge4$.

At $K=4$, the [independently checked paired cubic](pair-order-boundary-counterexample-check.md) has the required injective degree-two multiplication. Only that established assertion is used here.

For $K\ge5$, use coordinate Hodge duality with the standard ordered pair basis. It identifies $\mathcal A_K$ with the paired quintic space

$$
\mathcal B_{K,2}
=\left\{\beta=\sum_{\{i,j,k\}}
\left(p_i p_j v_{ij,k}+p_i p_k v_{ik,j}+p_j p_k v_{jk,i}\right):
v_{ij,k}\in V_k\right\}.
\tag{3}
$$

Under this identification, injectivity in (2) is equivalent to injectivity of the two-contraction map

$$
\iota_{(-)}\beta:\Lambda^2 V^*\longrightarrow\Lambda^3V.
\tag{4}
$$

Indeed the coordinate Hodge isomorphism takes $A\wedge u$ to contraction of $*A$ by the metric-identified bivector $u$, with a fixed harmless sign convention.

Split the domain of (4) into the local pair contractions and the cross terms:

$$
\Lambda^2 V^*
=\bigoplus_i\Lambda^2 V_i^*
\ \oplus\!\!\bigoplus_{i<j}V_i^*\otimes V_j^*.
\tag{5}
$$

Project the target onto the direct sum of the three-singleton spaces $V_i\otimes V_j\otimes V_k$. Local pair contractions have zero projection. In the block indexed by $\{i,j,k\}$, the cross terms have the form

$$
t_{ij}\otimes v_{ij,k}
+t_{ik}\otimes v_{ik,j}
+t_{jk}\otimes v_{jk,i},
\tag{6}
$$

after the fixed symplectic isomorphisms $V_i^*\simeq V_i$ and exterior signs are incorporated. This identity uses the actual coefficients of (3).

Consider the bipartite incidence graph whose left vertices are the pairs $e\subset[K]$ and whose right vertices are the triples containing them. Every left vertex has degree $K-2$ and every right vertex has degree three. For any set $S$ of left vertices, counting its incident edges gives

$$
3|N(S)|\ge(K-2)|S|\ge3|S|.
$$

Hall's theorem therefore supplies distinct triples $T(e)\supset e$ for all pairs $e$. For $e=\{i,j\}$ and $T(e)=\{i,j,k\}$, assign $v_{ij,k}=x_k$ and set the other two coefficient vectors in that triple to zero. Set all vectors in unused triples to zero. There is no conflict because the assigned triples are distinct. Equation (6) in the assigned triple becomes the injective map

$$
t_{ij}\longmapsto t_{ij}\otimes x_k.
$$

Consequently this coefficient has injective cross projection. Thus cross-projection injectivity defines a nonempty open in the irreducible affine space (3).

Independently, the restriction of (4) to the local pair contractions is injective on another nonempty open. A witness is

$$
\beta_0=x_1\sum_{2\le i<j\le K}p_i p_j+x_2p_1p_3.
\tag{7}
$$

For a local pair contraction with coefficients $c_1,\ldots,c_K$, the output coefficients of $x_1p_j$, $2\le j\le K$, are

$$
\sum_{\substack{2\le i\le K\\i\ne j}}c_i.
$$

Their matrix is the invertible $(K-1)\times(K-1)$ matrix $J-I$, so they force $c_2=\cdots=c_K=0$. The coefficient of $x_2p_3$ then forces $c_1=0$.

The two nonempty opens intersect. At a coefficient in their intersection, zero in (4) first forces every cross component to vanish by the three-singleton projection, and then every local pair component to vanish by (7)'s open condition. This proves (4) injective and hence proves $\mathcal O_K\ne\varnothing$ uniformly.

## Common image vanishing

Let

$$
\mathcal D_K=\mathcal B_{K,K-2}\subset E^{2K-3},
\qquad
L_K=\mathcal D_K\cap\bigcap_{A\in\mathcal O_K}A E^2.
\tag{8}
$$

We prove $L_K=0$.

The pair group

$$
G=(\mathrm{GL}(V_1)\times\cdots\times\mathrm{GL}(V_K))\rtimes\mathfrak S_K
$$

preserves $\mathcal A_K$, $\mathcal O_K$, and $\mathcal D_K$. Multiplication is equivariant, so $L_K$ is a $G$-submodule of $\mathcal D_K$.

Moreover, $\mathcal D_K$ is irreducible for this group. Under its connected product subgroup it is the direct sum, indexed by a singleton pair $i$ and a different empty pair $j$, of

$$
V_i\otimes\bigotimes_{\ell\notin\{i,j\}}\det(V_\ell).
\tag{9}
$$

These are pairwise inequivalent irreducible representations, and pair permutations act transitively on them. Thus a $G$-submodule is either zero or the whole space. It remains to show that one image $A E^2$ fails to contain all of $\mathcal D_K$.

Project $E^{2K-3}$ onto the sum of its sectors with exactly three singleton pairs and $K-3$ full pairs; denote this projection by $Q$. It kills $\mathcal D_K$. Fix a triple $S=\{i,j,k\}$. The corresponding part of $A$ is

$$
p_{S^c}(a_i+a_j+a_k),\qquad a_i\in V_i, a_j\in V_j, a_k\in V_k.
$$

On the cross two-forms supported within $S$, its projected image is

$$
a_i\otimes V_j\otimes V_k
\ +\ V_i\otimes a_j\otimes V_k
\ +\ V_i\otimes V_j\otimes a_k.
\tag{10}
$$

When all three vectors are nonzero, this space has dimension seven: its quotient in $V_i\otimes V_j\otimes V_k$ is the one-dimensional tensor product of the three line quotients.

Choose $\lfloor K/3\rfloor$ disjoint triples. The corresponding cross source spaces and projected output spaces give independent diagonal blocks in (10). A cross source supported in one selected triple cannot produce a three-singleton output supported on a disjoint triple. All the required coefficient vectors being nonzero is a nonempty coefficient open, and therefore intersects $\mathcal O_K$. For $A$ in this intersection,

$$
\operatorname{rank}(Q\mu_A)\ge7\lfloor K/3\rfloor>K,
\qquad K\ge4.
\tag{11}
$$

Since $\mu_A$ is injective,

$$
\begin{aligned}
\dim(AE^2\cap\mathcal D_K)
&\le \dim E^2-\operatorname{rank}(Q\mu_A)\\
&<\binom{2K}{2}-K
=2K(K-1)
=\dim\mathcal D_K.
\end{aligned}
\tag{12}
$$

Thus $L_K$ is a proper $G$-submodule, proving $L_K=0$.

In particular, for every nonzero $D\in\mathcal D_K$, there exists $A\in\mathcal O_K$ with

$$
D\notin AE^2.
\tag{13}
$$

This exchanges no classwise injectivity quantifiers. It is a common-image theorem for actual raw multiplication maps, established by a group action and the explicit projection bound.

## Actual exterior extension

Now take the $D$ of the theorem. At $q=2K-3$, old GCW implies that $D:E^1\to E^{2K-2}$ is injective. Choose $A$ as in (13), and put $C=D+xyA$.

A two-form on the extended space has a unique expression

$$
u+xv+yw+xyc,\qquad u\in E^2,\ v,w\in E^1,\ c\in\mathbb C.
$$

The equation that $C$ annihilates it gives, by spectator degree,

$$
Du=0,\qquad Dv=0,\qquad Dw=0,\qquad Au+cD=0,
\tag{14}
$$

up to irrelevant signs in the two middle equations. Old injectivity gives $v=w=0$. By (13), the last equation gives $c=0$; injectivity of $A:E^2\to E^{2K-3}$ then gives $u=0$. Thus multiplication by $C$ is injective in degree two.

Degree-two injectivity also forces injectivity in degrees one and zero: any nonzero lower-degree annihilator can be multiplied by exterior vectors to produce a nonzero degree-two annihilator. These degrees have no incoming boundary since $q\ge5$. Exterior top-pairing duality therefore proves all the required vanishing for $C$, whose strict lower GCW degrees at dimension $2K+2$ are exactly $0,1,2$.

The same argument for $A$ proves its GCW, because its degree is $2K-5$ and its strict lower degrees on $2K$ variables are also $0,1,2$. The implication from degree-two injectivity to the lower degrees remains valid in the cubic base case.

Finally, on $\mathcal O_K$, condition (13) is open: it is the condition that adjoining the fixed column $D$ to the matrix of $\mu_A$ raises its rank. Its nonemptiness was proved above. This supplies the promised nonempty open of successful choices for each fixed good $D$.

## Scope and archive comparison

The [paired order source](pair-order-recursion.md) proves every-good-$D$ bare selection at $K=h+1$ and exhibits a failed prescribed $A$ at $K=h+2$. Its current source was read in full. The theorem here advances the pointwise existence assertion to $K=h+2$ while preserving that prescribed-choice counterexample. The [paired ghost-socle theorem](pair-socle-ghost-bound.md) separates classes by the full allowed coefficient family, but its separation assertion is not used to infer the present single-coefficient choice.

A bounded archive search for paired injections, common intersections of images, pair-group actions, and three-singleton decompositions found related decompositions and generic-intersection warnings, but no preceding version of the Hall triangle assignment or of the pointwise common-image argument above. This is a local overlap check, not a literature novelty claim.

The next bottom degree admits incoming sources of positive dimension in the repair target. Equation (13), which avoids one fixed vector $D$, then no longer describes all the boundary constraints. No claim about that larger common-image problem or about arbitrary $K$ is made.
