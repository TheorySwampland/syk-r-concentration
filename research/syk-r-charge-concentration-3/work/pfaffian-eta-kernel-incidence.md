# Removing a small actual compound kernel by eta

Date: 2026-10-28. Status: the uniform incidence theorem and conditional compound consequence below are proved. The complete anisotropic second-compound kernel has not yet been bounded by the required threshold. No full second-compound injection or first-wall vanishing is asserted.

The unit [entry](../ENTRY.md) and exact input proposition were reread in full. This note retains the actual exterior kernel and the incoming eta boundary. It complements the [cubic primitive theorem](pfaffian-second-primitive.md), whose conclusion removes primitive repairs but leaves that kernel intact. It uses no finite parameter rank calculation.

## A uniform rank bound for exterior multiplication

Let W have dimension n, let $0\ne\alpha\in\Lambda^bW$, and suppose $q+b\le n$. Then

$$
\boxed{
\operatorname{rank}\bigl[\Lambda^qW\xrightarrow{\eta\mapsto\eta\alpha}
\Lambda^{q+b}W\bigr]\ge\binom{n-b}{q}.}
\tag{1}
$$

Choose a basis of W and a diagonal one-parameter subgroup whose weights give distinct weights to the finitely many nonzero monomials of alpha. After rescaling by its lowest nonzero weight, alpha specializes to a single nonzero basis monomial of degree b. Multiplication by that monomial has rank exactly $\binom{n-b}{q}$, since its nonzero products are indexed by q-subsets of the complementary basis. Matrix rank cannot increase under this specialization. This proves (1) for every alpha, without imposing any decomposability condition on alpha itself.

The same lower bound applies to a nonzero tensor $x\in A\otimes\Lambda^bW$ for any finite-dimensional auxiliary A. Choose a linear functional on A for which the resulting component alpha is nonzero. The component projection of $\eta\mapsto\eta x$ is the map in (1), so

$$
\operatorname{rank}\bigl[\Lambda^qW\xrightarrow{\eta\mapsto\eta x}
A\otimes\Lambda^{q+b}W\bigr]\ge\binom{n-b}{q}.
\tag{2}
$$

## Generic eta is injective on every sufficiently small fixed subspace

Let $K\subset A\otimes\Lambda^bW$ be a fixed subspace. Put

$$
R=\binom{n-b}{q}.
$$

If $\dim K\le R$, a nonempty Zariski-open subset of unrestricted $\eta\in\Lambda^qW$ satisfies

$$
\boxed{K\cap\ker(\eta\wedge-)=0.}
\tag{3}
$$

For nonzero K, consider the closed incidence

$$
\mathcal I=\{([x],\eta)\in\mathbb P(K)\times\Lambda^qW:\eta x=0\}.
$$

By (2), every fiber over $[x]$ has codimension at least R in the eta coefficient space. Thus

$$
\dim\mathcal I\le\dim\Lambda^qW-R+\dim K-1
<\dim\Lambda^qW.
$$

Projection to the eta space is closed because $\mathbb P(K)$ is proper. Its image is therefore a proper closed subset, proving (3). The case $K=0$ is immediate.

There is a parameter-uniform version. Let G be a finite-type parameter space of dimension a, and let $K_g$ form an algebraic kernel bundle of rank at most d over G. If

$$
\boxed{d+a\le R,}
\tag{4}
$$

then one nonempty eta open satisfies (3) for every $g\in G$. The relative incidence has dimension at most $\dim\Lambda^qW-R+d-1+a$. Its image has closure of smaller dimension. No properness of G is needed for this dimension conclusion. The same statement holds on any finite stratification by constant-rank kernel bundles.

## The actual first-wall threshold in every compound degree

Now let $\dim W=2q+3$, let $2\le k\le(q-1)/2$, and set

$$
b=q+1-k,\qquad A_k=\Lambda^k\Omega,
$$

where Omega is a fixed actual odd alternating matrix of two-forms. Define its full ambient kernel

$$
K_k=\ker\left[A_k:\Lambda^kU\otimes\Lambda^{q+1-k}W
\longrightarrow\Lambda^kU^*\otimes\Lambda^{q+1+k}W\right].
\tag{5}
$$

Equation (3) gives the uniform sufficient condition

$$
\boxed{
\dim K_k\le R_k:=\binom{q+k+2}{k+2}
\quad\Longrightarrow\quad
K_k\cap\ker(\eta\wedge-)=0
\text{ for generic full eta}.}
\tag{6}
$$

All actual compound correlations remain in $K_k$. No scalar kernel is substituted for it.

Suppose, in addition, that a nonempty eta open satisfies the actual strong primitive condition

$$
\eta\gamma\in\operatorname{im}A_k,
\qquad\gamma\in\Lambda^kU^*\otimes\Lambda^{k+1}W
\quad\Longrightarrow\quad\gamma=0.
\tag{7}
$$

On the intersection of the two opens, the induced cohomological compound is injective:

$$
\boxed{
A_k:\Lambda^kU\otimes H_\eta^{q+1-k}
\hookrightarrow\Lambda^kU^*\otimes H_\eta^{q+1+k}.}
\tag{8}
$$

Indeed, a cohomological kernel has an actual representative x with $\eta x=0$ and $A_kx=\eta\gamma$. The primitive has exactly degree $k+1$. Condition (7) gives $A_kx=0$, and (6) then gives $x=0$. Since $q+1-k<q$, the source has no incoming eta boundary. The target incoming boundary is precisely the term retained in (7); it has not been omitted.

Once (8) is proved for one actual Omega and full generic eta, openness on the constant-rank eta-cohomology bundles promotes it to generic independent two-form entries. Moreover, the universal source in degree $q+1-k<q$ is a kernel inside a free coefficient module and is therefore torsion-free. The same localization argument used for the [first compound](pfaffian-matrix-lower-range.md) then yields injection with arbitrary polynomial dependence on the eta and two-form coefficients. These consequences require both (6) and (7); the present note does not declare either unproved body-kernel bound established.

## The second-compound obligation is a quartic bound

For $k=2$, the threshold in (6) is

$$
\boxed{\dim K_2\le\binom{q+4}{4}.}
\tag{9}
$$

The [cubic primitive theorem](pfaffian-second-primitive.md) proves (7) for every odd $q\ge9$, simultaneously for every matrix whose entries lie in the fixed quaternionic body three-space L. Thus in this range it suffices to find one relative identification of those three actual body forms for which the *complete* kernel satisfies (9). Ambient injectivity or a canonical-kernel-only theorem would be stronger than necessary.

For example, write $\dim E=q+1$ and $P^2E=\ker(\Lambda^2E\to\mathbb C)$. The candidate dimension

$$
d_0=q+4\dim P^2E
=q+4\left(\binom{q+1}{2}-1\right)
=2q^2+3q-4
\tag{10}
$$

lies below (9) for every $q\ge7$. Indeed, $d_0<3q^2$, while

$$
\binom{q+4}{4}
>\frac{q^2(q+1)(q+2)}{24}\ge3q^2
\qquad(q\ge7).
$$

Consequently an exhaustive body-kernel theorem of dimension (10) would suffice, even if it included the indicated noncanonical primitive channel. At this checkpoint (10) is only an illustrative conditional bound, not a claim that these are all body channels. In particular the matched-isotropic Pell kernel is far larger and is not removed by this argument.

The remaining task is the full actual ambient-kernel bound, or a sharper eta incidence theorem if that bound fails. No higher compound, full Gaussian residual, or all-q/all-N RC conclusion is asserted.
