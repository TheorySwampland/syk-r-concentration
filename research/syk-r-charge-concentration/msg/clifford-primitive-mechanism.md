# Clifford primitive mechanism: terminal analytic audit

Date: 2026-10-07. Author: Lacia. Status: bounded analytical handoff; no new RC parameter, finite rank test, certificate replay, or physical computation. The Markdown style skill is applied.

## Finding

The requested primitive-invariant route is already substantially exhausted in the archive. Its obstruction is stronger than a missing estimate: every invariant odd form on a semisimple Lie algebra of rank greater than its interaction order fails the fixed RC support condition within that special family. The scalar Clifford identity alone also admits concise forms with extensive off-window cohomology in arbitrarily large even dimensions. Genuine normed higher vector cross products cannot provide an alternative odd-order family with $q\ge5$ and $N>q$.

These statements exclude specified constructions, not generic RC. In particular, they do not exclude noninvariant perturbations, primitive families in which $q$ grows with the rank, or weaker identities that are not normed vector cross products. No implication reaching infinitely many previously unknown RC parameters was obtained.

## Archive boundary

The required [entry](../ENTRY.md), [input instruction](../input/README.md), fixed conjecture, and relevant entries in the [side-route index](../work/side-route-index.md) were read before the analysis. The decisive prior sources are:

* [Cartan model](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/algebraic-models.md): exact cubic Casimir identity and Cartan wedge cohomology.
* [Invariant-model follow-up](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/algebraic-models-followups.md), Sections 1 and 4: harmonic highest-weight band for every invariant odd form, and the complete higher Clifford positive-operator identity.
* [Higher-primitive source audit](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-primitive-sources.md): primitive Clifford theorem, distinction from higher BRST cohomology, selected-isotypic freeness, and the additional quintic operator whose square need not vanish.
* [Hamiltonian route](hamiltonian-gap-route.md): the archive comparison and the exclusions on charge-scalar Hamiltonians and vanishing relative scalar approximation.
* [Three-component Jacobi obstruction](graded-jacobi-check.md): the separate failure of the direct higher-degree analogue of the cubic exterior Lie grading.

The first three sources already contain the central mechanism and its failure. The calculations below consolidate its exact RC quantifier and make the scalar-square limitation explicit. They are not presented as a replacement positive theorem or as new numerical evidence.

## Clifford identity

Let $C$ be a real homogeneous odd $q$-form on a Euclidean space. On its complexified exterior algebra put $c_i=\varepsilon_i+\iota_i$, and let $T=c(C)$ be Clifford multiplication. Write

$$
\epsilon=(-1)^{q(q-1)/2},\qquad
T=\sum_{s=q,q-2,\ldots,1}(D_s+\epsilon D_s^*),\qquad D_q=C\wedge-.
$$

Here $D_s$ is the component raising exterior degree by $s$. If $T^2=\epsilon\|C\|^2I$, taking the degree-preserving part gives

$$
\mathcal H_C+R_C=\|C\|^2I,
\qquad
\mathcal H_C=\{D_q,D_q^*\},
\qquad
R_C=\sum_{s=q-2,q-4,\ldots,1}\{D_s,D_s^*\}.
\tag{1}
$$

Every summand is positive. Thus the exact remaining assertion in exterior degree $p$ is

$$
H_C^p=0
\quad\Longleftrightarrow\quad
\lambda_{\max}(R_C|_{\Lambda^p})<\|C\|^2.
\tag{2}
$$

On the left, $H_C^p$ denotes wedge cohomology; $\mathcal H_C$ in (1) denotes the Hamiltonian. Finite-dimensional Hodge decomposition gives this equivalence, including incoming boundaries. Equation (1) only supplies the non-strict inequality in (2).

The scalar square for a homogeneous primitive follows from the primitive Clifford theorem, recorded as Theorem 3.1 and the preceding formula in [Bazlov, *The Harish-Chandra isomorphism for Clifford algebras*, Section 3.3](https://arxiv.org/pdf/0812.2059). The primitive space must be the specified orthogonal complement to products of positive-degree invariants. An arbitrary choice of exterior generators is not an interchangeable hypothesis. [Alekseev–Moreau, *On the Kostant conjecture for Clifford algebras*, Section 3](https://arxiv.org/pdf/1111.2141) separately records this definition and the Clifford isomorphism. Neither theorem identifies the spectrum of $R_C$ on each exterior degree.

For a Cartan cubic, there is one auxiliary positive term and it is the Chevalley–Eilenberg Laplacian, hence a quadratic Casimir. At $q=5$, the archive derives instead

$$
\mathcal H_C+\{s_4,s_4^*\}+\{T_1,T_1^*\}=\|C\|^2I,
$$

where $s_4$ raises degree by three and $T_1$ by one. Its actual $\mathfrak{su}_3$ calculation shows $T_1^2\ne0$. Consequently neither omission of this term nor replacement by the cohomology of a second differential is justified. This report imports that archived conclusion without replaying its computation.

## Scalar-square counterfamily

The scalar-square hypothesis itself cannot imply an RC-width gap, even with no unused variable. Fix odd $q\ge3$, let $V=\bigoplus_{i=1}^b U_i$ with each $U_i$ an orthogonal $q$-space, and take

$$
C=\omega_1+\cdots+\omega_b,
$$

where $\omega_i$ is its unit volume. Distinct Clifford volume operators anticommute because their supports are disjoint and $q$ is odd. Each squares to $\epsilon I$. Therefore

$$
c(C)^2=\epsilon bI=\epsilon\|C\|^2I.
$$

On a single block, volume multiplication pairs degree zero with degree $q$ and leaves precisely degrees $1,\ldots,q-1$ as cohomology. The tensor differential for the sum has the usual exterior signs, so Künneth gives

$$
P_C(t)=\big((1+t)^q-1-t^q\big)^b.
\tag{3}
$$

In particular $h_C^b=q^b>0$ at $N=bq$, and $N-2b=(q-2)b$. For every even $b$ with $(q-2)b>q$, this is off-window cohomology in an even dimension, hence in a nonzero-index residue. Such $b$ are unbounded. The contraction map $v\mapsto\iota_vC$ is injective: its summands live in distinct $\Lambda^{q-1}U_i$, and contraction into each volume is injective. Thus even conciseness does not repair the implication.

This elementary family is already familiar in the Hamiltonian archive as the disjoint-volume construction. Its role here is to show exactly why scalar Clifford square and the positive decomposition (1) cannot by themselves give the required strict inequality.

## Invariant-form obstruction

Let $\mathfrak g$ be complex semisimple of dimension $N=2m+r$ and rank $r$, with a compact invariant Hermitian metric. Let $C\in(\Lambda^q\mathfrak g)^{\mathfrak g}$, where $q\ge3$ is odd. The archive proves the stronger coefficientwise bound

$$
P_C(t)\ge 3^m t^m(1+t)^r.
\tag{4}
$$

For the support obstruction, only the following direct argument is needed. The projection of $C$ onto $\Lambda^q\mathfrak h$ is Weyl invariant. A simple reflection acts by minus one on its coroot direction and fixes the perpendicular hyperplane. Its invariance forces contraction by that coroot to vanish. Since the simple coroots span $\mathfrak h$, the projected positive-degree tensor is zero. This projection property is also recorded in [Bazlov, Section 1.3](https://arxiv.org/pdf/0812.2059).

Every remaining root-basis monomial of $C$ has weight zero and contains a positive and a negative root factor. If

$$
v_+=\bigwedge_{\alpha>0}e_\alpha,
$$

then $C\wedge(v_+\wedge\eta)=0$ because a positive-root factor repeats, while $(C\wedge)^*(v_+\wedge\eta)=0$ because there is no negative-root occupation to annihilate. Thus $v_+\wedge\eta$ is a nonzero harmonic vector for each nonzero Cartan basis wedge $\eta$. In particular,

$$
H_C^{m+j}\ne0\qquad(0\le j\le r).
\tag{5}
$$

The precise consequence is

$$
\boxed{r>q\quad\Longrightarrow\quad C\text{ fails fixed }\mathrm{RC}_{N,q}.}
\tag{6}
$$

If $N$ is even, degree $m$ is off-window and every residue has nonzero index. If $N$ is odd, put $\delta=(r-q)/2>0$. Degree $m$ is in the zero-index residue exactly when $q\mid\delta$. Unless that happens, it already violates RC. If $q\mid\delta$, then $r\ge3q$ and degree $m+1$ is still off-window because $r-2>q$; its residue has nonzero index because $q\nmid\delta-1$. Equation (5) supplies the required class in either case.

For example, no invariant quintic on $\mathfrak{sl}_k$ with $k\ge7$ can be an RC witness, regardless of its scalar Clifford square. More generally, at fixed odd $q$, the $\mathfrak{sl}_k$ primitive family fails for all $k\ge q+2$. These are exclusions of a special family, never generic counterexamples. In particular, the lower bound (4) is already enough to rule out the intended cofinal matrix-size construction, before estimating any higher Clifford component.

## Normed cross-product boundary

Suppose a real $q$-form defines a multilinear map $P:V^{q-1}\to V$ by

$$
\langle P(x_1,\ldots,x_{q-1}),x_q\rangle=C(x_1,\ldots,x_q),
$$

and require both orthogonality to each input and the exact norm identity

$$
\|P(x_1,\ldots,x_{q-1})\|^2
=\det\big(\langle x_i,x_j\rangle\big)_{1\le i,j\le q-1}.
$$

The Brown–Gray classification permits $r$-fold normed vector cross products only for $r=1$ with even $N$, $r=N-1$, $(r,N)=(2,7)$, and $(r,N)=(3,8)$; the three-dimensional binary case belongs to $r=N-1$. This classification is stated by Gray in the original research paper [*Vector cross products on manifolds*, Section 2, pp. 466–468](https://paperzz.com/doc/7170647/vector-cross-products-on-manifolds). The inspected copy reproduces the primary article; publisher and E-Periodica PDF requests were unavailable during this pass.

Taking $r=q-1$, odd $q\ge5$ leaves only $q=N$, the volume case already covered by the elementary range. Thus this exact normed cross-product ansatz has no higher odd-order, larger-dimensional family. This does not apply to generalized products with weakened norm identities, arbitrary complex tensors, or a construction using several mixed contraction operators.

## Remaining step

For an actual primitive family not already excluded by (6), a positive theorem would still require a degree-dependent strict bound in (2), or an independent description of the entire relevant multiplicity-space action. The known Clifford algebra isomorphism, higher BRST Hodge theorem, and selected-isotypic freeness do not supply it. A successful perturbation of an invariant baseline must also remove the explicit harmonic vectors in (5), with the actual incoming boundaries retained.

No such bound or perturbation theorem is proved here. The all-$q$, all-$N$ generic RC target remains unresolved, and the accepted parameter coverage is unchanged.
