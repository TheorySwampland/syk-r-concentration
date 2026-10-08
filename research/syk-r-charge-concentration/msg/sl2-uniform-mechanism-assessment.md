# SL2 uniform mechanism assessment

Date: 2026-10-07. Author: Lacia (`uniform_sl2_seed`). Status: terminal report of one bounded analytic pass; no new concentration theorem or invariant seed is claimed. No numerical rank, tuple enumeration, new test, or certificate replay was performed. This report is independent of the separately frozen quintic25 degree-ten candidate.

## Outcome

No new mechanism proving generic nondegeneracy on an unbounded parameter range emerged. The principal invariant family remains a possible source of individual strong seeds, but the accepted finite evidence does not currently justify treating it as a universal construction. This pass stops without requesting another review or proposing another finite search.

The [accepted degree-five theorem](strong-quintic25-sl2-degree-five.md) and its [review](strong-quintic25-sl2-degree-five-review.md) concern one fixed quintic on $\operatorname{Sym}^{24}\mathbb C^2$. The [invariant product theorem](strong-quintic25-sl2-product.md) supplies additional actual multiplication information in that same dimension. The [character plan](strong-quintic25-sl2-character-count.md) supplies necessary multiplicity conditions. None gives compatibility between different dimensions or a uniform formula for the critical multiplicity maps.

The [uniform Casimir analysis](casimir-uniform-analysis.md) and its [review](casimir-uniform-review.md) do give uniform coefficient formulas and spanning statements for invariant four-forms. Those statements do not control powers on the actual incoming quotient. The accepted dimension-fifteen obstruction already precludes the unrestricted assertion that every admissible principal invariant family contains a strong seed. This pass establishes no new infinite family of such obstructions.

## Real structure boundary

Here is a precise limitation of a globally definite-form argument. It is a general exterior-algebra observation, not an obstruction to existence of invariant seeds.

Let $W$ be an oriented real vector space of dimension $N=q+2p$, with $q$ odd and $p>0$ even. For a nonzero real $C\in\Lambda^qW$, set

$$
B_C(x,y)=\operatorname{vol}(C\wedge x\wedge y),\qquad
I_C=C\wedge\Lambda^{p-q}W,\qquad
Q_C=\Lambda^pW/I_C.
$$

The form is symmetric, and $I_C$ lies in its radical because $C^2=0$. The induced real symmetric form on $Q_C$ is indefinite, whether or not it is nondegenerate.

To prove this, every decomposable $p$-vector $x$ satisfies $x\wedge x=0$, hence $B_C(x,x)=0$. Decomposable vectors span $\Lambda^pW$. A positive or negative semidefinite symmetric form whose diagonal vanishes on a spanning set is zero: each zero-diagonal vector belongs to its radical, by applying the quadratic discriminant inequality to its span with an arbitrary vector. But $B_C\ne0$. Indeed, choose a nonzero coefficient $C_S$, partition its $2p$ complementary basis vectors into $p$-sets $I,J$, and obtain $B_C(e_I,e_J)=\pm C_S$. Thus neither $B_C$ nor its descended form can be semidefinite. In particular, some decomposable vector survives the actual incoming quotient: otherwise their span would lie in $I_C\subseteq\operatorname{rad}B_C$, contradicting $B_C\ne0$.

An auxiliary Euclidean metric identifies $B_C$ with a self-adjoint operator. Its trace is zero because every diagonal entry in an orthonormal exterior basis vanishes. The operator annihilates $I_C$, so its restriction to $I_C^\perp$, which realizes the actual quotient, also has trace zero. This supplies no eigenvalue lower bound.

For $V=\operatorname{Sym}^{N-1}\mathbb C^2$, $N$ odd, the compact $SU(2)$ real structure gives just such a real space $W$. A phase-real invariant coefficient therefore cannot yield a globally definite critical Hermitian form $B_C(x,\tau y)$. This conclusion must not be confused with the Weyl-twisted highest-weight matrices $B_C(x,w y)$ used by the invariant recipe. Those are restrictions to multiplicity charts; separate irreducible multiplicity blocks may have different signs. The argument above excludes neither their nonsingularity nor definiteness of an individual block. A primitive decomposition or a proved blockwise sign rule could still be useful, but neither was obtained here.

## Primary theorem boundary

The bounded literature check located the relevant actual-map theorem of Raicu–Sam–Weyman–Yang: the pullback under $G\mapsto G^a$ has maximal rank, with an isomorphism at $k=b$,

$$
\alpha_b:\operatorname{Sym}^b(\operatorname{Sym}^{ab}\mathbb C^2)
\longrightarrow
\operatorname{Sym}^{ab}(\operatorname{Sym}^b\mathbb C^2).
$$

This is [Theorem 1.4 of *Powers of binary forms and derived Hermite reciprocity*, version 2](https://arxiv.org/html/2602.15175v2#S1). It is already used in the upstream [adjacent-Laughlin double-cluster result](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-double-cluster-injectivity.md). The source explicitly distinguishes this pullback from an abstract Hermite reciprocity isomorphism. Its derived reciprocity concerns a specified sheaf complex arising from the binary Jacobian map. No identification of that differential, its kernel, and its quotient with the current $C\wedge-$ critical quotient was found. The theorem therefore supplies no new implication here.

The unresolved ingredient is actual multiplication control that survives the moving incoming image across an unbounded family. Character nonnegativity, compact averaging, and the cited reciprocity theorem do not furnish it in this pass. Full universal RC and the existence of the proposed broader invariant seed range remain unresolved.
