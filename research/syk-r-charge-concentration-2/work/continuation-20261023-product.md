# Zero-compatibility and actual-product continuation

Date: 2026-10-23. Author: Lacia research team.

The full RC proposition remains neither proved nor refuted. This batch eliminates zero compatibility for every odd $q\ge5$, leaving only compatibility ranks five and six in the current four-column construction. It also proves actual product identities, a stronger secondary condition on row radicals, and injection for all nodal binary monomials. The work follows the [unit entry](../ENTRY.md): general arguments only, with no finite-instance enumeration or numerical rank certificates. The new analytical results await independent review and do not change the established finite RC coverage.

## Zero-compatibility exclusion

Write $q=2s+3\ge7$, $\dim W=3q-1$, and fix a symplectic form $\omega$ with multiplication operator $L$. Put

$$
B=\Lambda^{q-4}W/L^{s-1}W,
\qquad T=\ker(L:\Lambda^{2q-4}W\to\Lambda^{2q-2}W).
$$

Let $\pi_T$ be projection along $L^{s-1}\Lambda^{q+1}W$. The [actual witness theorem](paired-cube-zero-compatibility-witness.md) proves that on a nonempty full joint parameter open,

$$
[h]\longmapsto
\bigl(Q_i\pi_T(\beta h)\bigr)_{i=2}^4
\quad\text{is injective on }B.
$$

This is ambient residual injection; no cycle condition on $h$ is substituted for the actual source. Every zero-compatibility residual is consequently zero, and boundary alignment makes the original cohomology class zero. At $q=5$, ambient symplectic injection gives the same conclusion directly. Intersecting this open with the [preceding rank-criterion open](high-rank-compatibility-criterion.md) leaves only ranks five and six for every nonzero common-column class.

The witness uses $W=H\oplus U_1\oplus U_2\oplus U_3$ with three symplectic planes, $Q_{i+1}=\eta_i$, and

$$
\beta=\omega_H\gamma_0+\sum_i\eta_i\gamma_i
+\sum_\sigma t_\sigma\delta_\sigma.
$$

Here $\gamma_i\in P_H^{2s+1}$, $\delta_\sigma\in P_H^{2s}$, and the eight $t_\sigma$ select one vector from each plane. The pair terms control the sectors with one or two single vectors. The degree-three terms couple the remaining zero-single and three-single sectors. The [primitive row theorem](primitive-row-compatibility-injection.md) proves the required four-row and mixed-row injections with the same actual coefficients. Explicit Lefschetz projection relations then leave only the forced source $L^{s-1}W$; the lowest remaining channel removes eight scalar directions by independence of the $\delta_\sigma$.

Every required rank condition is nonempty and open in that one coefficient slice. Their intersection gives a uniform witness, and its nonzero minor gives a full joint parameter open. The special pair quadrics therefore impose no restriction on the generic quartet used in the final compatibility reduction.

## Actual compatibility product

Write $q=2s+3\ge5$, $\dim W=3q-1$, $H=\omega^{s-1}$, and retain an actual common-column source and its unique division primitives:

$$
\beta a=0,\qquad \beta b_i=Q_iHa,\qquad
k_{ij}=Q_i b_j-Q_j b_i.
$$

The [product identity theorem](actual-compatibility-product-identity.md) differentiates local solution sections on the full generic coefficient space. It proves the literal identities

$$
ab_i=0,\qquad \beta b_i b_j=0,\qquad
b_i k_{jl}=Q_i b_jb_l,\qquad
k_{ij}k_{lm}=0.
$$

Every constant relation among the $k_{ij}$ also holds among the corresponding products $b_i b_j$. The derivative identity behind this transfer is

$$
\xi b_i b_j=H a_\xi k_{ij}
\qquad\text{for every coefficient direction }\xi\in\Lambda^qW.
$$

These identities apply to both remaining nonzero compatibility ranks. Together with four-quadric ideal avoidance, they make $\mathbb C\beta+\operatorname{span}\{k_{ij}\}$ an actual pairwise zero-product space of dimension six at rank five and seven at rank six. At rank five, the normal relation $k_{12}+k_{34}=0$ forces $b_1b_2+b_3b_4=0$, and every triple primitive product vanishes.

There is also an exact ambient coefficient deformation. For a pair of indices put $p_{ij}=b_i b_j$, $c=Ha$, and

$$
\beta_t=\beta+t k_{ij},\qquad c_t=c-tp_{ij}.
$$

The same primitives satisfy $\beta_t b_l=Q_lc_t$ and $\beta_tc_t=0$ for every parameter. At rank five these flows combine over the entire five-dimensional compatibility space. They give actual source deformations automatically at $q=5$. For $q\ge7$, one still needs both $c_t=Ha_t$ and $\beta_ta_t=0$; the latter cannot be obtained by cancelling $H$.

The class of $p_{ij}$ in $\Lambda^{2q-4}W/H\Lambda^{q+1}W$ is invariant under source boundary changes. This quotient is its algebra's highest nonzero degree, represented by $\omega^{s-2}\mathcal P^{q+3}$. Multiplying by quadrics or by $\beta$ therefore cannot remove its obstruction merely through degree arguments.

The [source-lift note](compatibility-source-lift-obstruction.md) gives the exact primitive pairing test and distinguishes all remaining cycle equations. If $p_{ij}=H\alpha$, the linear lift requires both $\beta\alpha=0$ and $k_{ij}\alpha=0$. Under an explicit pair-exactness hypothesis after quotienting by a common line factor, it also proves $b_i=Q_ih+xd_i$ and $p_{ij}=hk_{ij}$. The full ambient deformation then extends over all six curvature directions and preserves $r=c-\beta h$ exactly. The quotient hypothesis and the physical source lift remain essential.

## Rank-five source locus

Let $M$ be the actual common-column kernel, let $M_0$ be its zero-compatibility subspace, and put $V=M/M_0$. The [constant-relation theorem](rank-five-constant-relation.md) proves that the rank-five locus in $\mathbb P(V)$ is a finite disjoint union of projective linear subspaces. Each subspace has one fixed nondegenerate relation in $\Lambda^2\mathbb C^4$. On the new witness open, $M_0=0$, so this describes the rank-five locus in the entire actual source space.

The relation incidence is projective. Its image avoids the Klein quadric because a decomposable relation would force zero compatibility. A projective set in the affine complement of this quadric is finite. Each fiber is linear, and distinct fibers are disjoint because their intersection would have at least two relations, contrary to the established rank criterion. If every nonzero source has rank five, one relation is therefore fixed on all of $V$.

This is a constraint on the whole linear source space, including fibers that also contain rank-six sources. It does not itself exclude either rank.

## Five-form coefficient fiber

The [five-form fiber theorem](zero-compatibility-fiveform-fiber.md) retains the actual rank-zero residual before imposing the final cycle equation. For $q\ge7$, fix a starting coefficient $\beta_0$ and quadrics, and write

$$
r=Ha_0-\beta_0h,\qquad
r\in\ker\omega\cap\bigcap_{i=2}^4\ker Q_i.
$$

Varying the coefficient by $\beta_\gamma=\beta_0+H\gamma$, $\deg\gamma=5$, leaves the entire residual space fixed. The corrected lift $a_\gamma=a_0+\gamma h$ satisfies the exact identity

$$
\beta_\gamma a_\gamma=\beta_0a_0+\gamma r.
$$

Thus the actual cycle condition is an affine linear family on a fixed source. All varying terms lie in $\mathcal J=\bigcap_i\operatorname{Ann}(Q_i)^{2q+1}$, so the fixed component modulo $\mathcal J$ reduces that source further to a space of dimension $d_0$. If the generic remaining kernel has dimension $k$, scalar Gram identities for the actual symplectic multiplication tensor give

$$
k<\frac{32}{33}d_0,
\qquad
k>0\ \Longrightarrow\ k\le d_0-\binom{q+3}{5}.
$$

The second bound follows from the minimum slice rank of the five-form action. These estimates preserve the cycle equation, rather than just its product by $H$. They do not by themselves put $d_0$ below the elimination threshold. The separate witness above supplies the full generic exclusion; this exact fiber calculation remains useful for the dependence on the original coefficient.

## Integrable radical direction

For an actual independent zero-product triple on a moving two-plane quotient, the [integrable-radical theorem](integrable-radical-direction.md) strengthens the preceding large-curvature-radical requirement. Let $R$ be a balanced further three-plane quotient, put $E=\binom{3q-2}{q-1}$, and suppose its cross-module dimension satisfies $t\le E/2$. For every line $A_1$ in those three transverse directions, more than $E/10$ common radical directions lift to actual cross-relations on the quotient by $A_1$, for every odd $q\ge51$.

The proof charges failure of this lift against the derivative of the original third compatibility equation. If $\ell$ is the dimension of the liftable radical, the full transverse fiber has dimension at most $2t+3t_{q-2}+t_{q-3}+\ell$. If $\ell\le E/10$, the resulting coefficient deficit is

$$
\frac{q^2-17q+10}{30(9q^2-1)}\binom{3q+1}{q},
$$

which absorbs all moving flags and the outer two-plane when $q\ge51$.

Each lift gives an exact affine deformation $w_i\mapsto w_i+x_1z_i$ of the full triple. Every product remains zero because the linear term is the actual cross-relation and the quadratic term contains $x_1^2$. The distinguished coefficient also varies in an affine space of dimension $\ell$. These directions survive beyond the Cartan family, but extension through a fourth independent exterior direction remains unproved.

## Nodal binary multiplier

The [all-node theorem](binary-pencil-nodal-monomial-injection.md) removes the support restriction from the preceding three-node result. In the Boolean algebra $R_\ell=\mathbb C[z_1,\ldots,z_\ell]/(z_i^2)$, let $L=\sum z_i$ and $M=\sum\lambda_i z_i$. One generic distinct-node configuration simultaneously makes every nodal monomial injective:

$$
\prod_i(M-\lambda_iL)^{m_i}:(R_\ell)_j\hookrightarrow(R_\ell)_{j+s},
\qquad m_i\ge0,\quad\sum_i m_i=s,\quad2j+s\le\ell-1.
$$

After collapsing the unmarked nodes, a balanced split of the marked nodes makes the multiplier on the carrier algebra equal to $(1+Y)^{s_A}(1-X)^{s_B}$. Boolean Lefschetz strings reduce the needed injection to a product of binomial Hankel pairings. Their leading minors are nonzero by a lattice-path determinant argument. At most one factor has a single degree-zero/degree-one block, and the available one-degree target margin handles that block. This proves every carrier degree at once, with arbitrary nodal support and multiplicities.

The same note supplies the exact exterior transfer. For a generic diagonal pencil on a $2N$-space, every product of its singular members satisfies

$$
\prod_i(\omega_1-\lambda_i\omega_0)^{m_i}:
\Lambda^pV\hookrightarrow\Lambda^{p+2s}V
\qquad\text{if }p+s\le N-1.
$$

Singly occupied exterior sectors can turn some nodal roots into external parameters. A separate specialization merges those roots with retained nodes, or gives a pure Lefschetz power when no root node remains. Openness then gives the simultaneous exterior statement. Arbitrary moving root locations and arbitrary linear combinations of these products remain outside the theorem. The precise missing one-node derivative injection is recorded in the proof note.

## Secondary radical form

The [secondary-form theorem](line-radical-secondary-form.md) retains further principal structure in the common-line row branch. On $R=W/L$, put $\gamma=\beta\bmod L$, $Z=\operatorname{Ann}(\gamma)^{q-1}$, and $\mathcal R=\{z\in Z:zZ=0\}$. For $z\in\mathcal R$ and every coefficient direction $\eta\in\Lambda^qR$, choose $P_z(\eta)$ with $\gamma P_z(\eta)=\eta z$. Then

$$
H_z(\eta)=zP_z(\eta)
$$

is independent of the primitive choice and is a symmetric form on the coefficient space. Along any smooth coefficient stratum where the radical persists, the products $Z^2$ and the images of every polarized form $H_{z,w}$ lie in the same conormal space. Every stratum met by the line quotients of generic $\beta$ has codimension at most $n=3q-2$. Thus all these images span a space of dimension at most $n$.

The actual factorization through the nondegenerate part of multiplication by $\gamma$ gives

$$
\operatorname{rank}H_z\ge2r(z)-e+k,
\qquad e=\binom{3q-2}{q-1},\quad k=\dim Z,
$$

where $r(z)$ is the degree-$(q-1)$ multiplication rank of $z$. More strongly, the quadratic map $z\mapsto H_z$ takes values in a symmetric-square space of dimension at most $n(n+1)/2$. A radical larger than that has a nonzero vector with $H_z=0$.

For odd $q\ge11$, the existing scalar row rank $\binom{q+6}{4}$ excludes all smaller radicals under four generic unrestricted multipliers, including the moving-line cost. Consequently any surviving common-line row obstruction requires an auxiliary nonzero $z\in\mathcal R$ satisfying

$$
H_z=0
\quad\Longleftrightarrow\quad
z\Lambda^qR\subseteq\gamma\operatorname{Ann}(z)^{q-1}.
$$

This vector has essential support at least $2q$, but need not be a row component. Excluding this actual secondary-null vector, controlling tuples without a common line, and reaching the prescribed power multiplier family remain open.

The same note retains the actual transverse coefficient $\beta=\gamma+tc$. If $H_z=0$, the forms $a_x=xz+tP_z(xc)$ are actual $\beta$-cycles with $a_xa_y=0$ for all $x,y\in R$. Their cohomology span has dimension $n-\dim\operatorname{Ann}(z)^1\ge2q+1$ under the support condition. Adjoining $\beta$ gives a literal pairwise zero-product space of dimension at least $2q+2$. The secondary image is also identified with the image of $z\Lambda^qR$ in the homology of the annihilator ideal $\operatorname{Ann}(z)$; ambient lower-gap vanishing does not control that relative condition.

## Abstract row obstruction

The [module counterfamily](radical-module-flattening-obstruction.md) prevents a shortcut in the row problem. For every even $p\ge6$, a graded exterior module on a $(3p+1)$-space can have a degree-$p$ element acting isomorphically on its generators while its relevant collective flattening has rank

$$
\frac{(2p)(2p-1)}{(p+1)(p+2)}\dim M_0<4\dim M_0.
$$

A variant also has literal square-zero generators. Neither realizes the actual principal-ideal relations. Thus the failure concerns the proposed abstract inference, not RC or the genuine product radical; further progress must retain that principal structure.

## Remaining target

The first uniform missing cohomology group is still $H_C^{q+1}$ at $N=3q+3$, and the full proposition quantifies over all $N$. Zero compatibility is now excluded; the column branch consists only of rank five with its fixed nondegenerate relation, or rank six. The actual product identities, affine radical lifts, and nodal multiplication theorem do not yet exclude these alternatives or supply the independent four-term row injection. The unresolved source-lift and secondary-null radical conditions remain essential.
