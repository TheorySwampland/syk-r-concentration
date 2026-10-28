# Uniform exclusion of every actual derivation transport

Date: 2026-10-28. Status: the all-parameter exclusion below is proved, using the accepted simultaneous one-carrier base theorem. The argument is new and has not received a separate independent review. It eliminates the complete pure critical derivation family in the quadratic Cartan kernel, including nilpotent and resonant derivations. It does not classify all Cartan-invisible transports or prove general global-section vanishing.

The unit [entry](../ENTRY.md) was reread in full. No finite physical parameter instance, exterior matrix enumeration, or numerical rank certificate is used. The preceding branch notes are unchanged.

## Actual statement

Put

$$
p=2s\ge4,\qquad N=3p+2,\qquad E=\Lambda W,
\qquad D=L_W^{p/2},
$$

$$
V=E_p/\mathbb CD,\qquad T=E_{2p}/DE_p.
$$

Let $C:Z\hookrightarrow T$ be the actual four-channel base map, and write $\bar T=T/CZ$. The critical first-layer coefficients are the actual independent forms

$$
\alpha=a_f\in V,\qquad \beta=-a_e\in V.
$$

The pure critical derivation transport from [quadratic-jet-separation.md](quadratic-jet-separation.md) must have an underlying endomorphism $\delta\in\operatorname{End}(W)$ satisfying

$$
\delta L_W\in\mathbb CL_W
\tag{1}
$$

and the simultaneous actual image conditions

$$
\delta(\alpha\theta),\ \delta(\beta\theta)\in CZ
\quad\text{in }T\quad\text{for every }\theta\in V.
\tag{2}
$$

Condition (1) makes $\delta$ an element of the conformal symplectic Lie algebra and makes its action on $T$ well defined. No invariance of $CZ$ under $\delta$ is assumed.

**Theorem.** For every $s\ge2$, there is one nonempty Zariski open of the actual base and critical coefficient pair on which (1)--(2) force $\delta=0$.

The derivation is allowed to depend arbitrarily on all the actual coefficients. The theorem excludes it simultaneously, without fixing its orbit, spectrum, rank, or Jordan type in advance. Intersecting with the inherited coefficient opens preserves a nonempty full actual coefficient open. Consequently every actual pure critical derivation transport is zero there.

## The simultaneous carrier input

The theorem in [carrier-source-incidence.md](carrier-source-incidence.md), equation (16), supplies one nonempty actual base open on which

$$
\boxed{CZ\cap(\theta E_p)=0\quad\text{inside }T
\quad\text{for every nonzero decomposable }\theta\in E_p.}
\tag{3}
$$

This is simultaneous for all decomposable carriers, rather than a separate open for each fixed carrier. The cited proof takes incidence over the whole carrier Grassmannian. This distinction is essential: the invariant carrier chosen below depends on $\delta$.

Fix any base on this open. All subsequent rank estimates hold for this same base and every nonzero $\delta$ satisfying (1).

## Exact quotient of a critical decomposable carrier

Let $H\subset W$ be any $p$-plane, with $0\ne\theta\in\Lambda^pH$, and put $Q=W/H$, so $\dim Q=2p+2$. No isotropy of $H$ is required.

**Lemma.** One has

$$
\theta E_p\cap DE_p=\mathbb C D\theta
\quad\text{inside }E_{2p}.
\tag{4}
$$

Consequently the carrier image in $T$ is naturally

$$
\boxed{V_\theta\cong\Lambda^pQ/\mathbb C\overline D,}
\tag{5}
$$

where $\overline D$ is the image of $D$ in $\Lambda^pQ$ and is nonzero.

**Proof.** If $Dh\in\theta E_p$, then $vDh=0$ for every $v\in H$. The central Lefschetz isomorphism

$$
D:E_{p+1}\xrightarrow{\sim}E_{2p+1}
$$

therefore gives $vh=0$ for every $v\in H$. Since $h$ has degree $p=\dim H$, it is a scalar multiple of $\theta$. This proves (4), including the reverse containment. Multiplication by $D$ is injective on $E_p$, so $D\theta\ne0$. Raw multiplication by $\theta$ identifies its image with $\Lambda^pQ$, and (4) removes precisely the displayed one-dimensional line. $\square$

Suppose now that $H$ is invariant under $\delta$, and put

$$
\lambda=\operatorname{tr}(\delta|_H).
$$

Then $\delta\theta=\lambda\theta$. Under (5), the action of $\delta$ on the carrier is induced by

$$
\boxed{\rho_p(\delta_Q)+\lambda I,}
\tag{6}
$$

where $\rho_p$ denotes the exterior Lie algebra action on $\Lambda^pQ$. The line $\mathbb C\overline D$ is invariant: if $\delta L_W=\kappa L_W$, then $\rho_p(\delta_Q)\overline D=(p/2)\kappa\overline D$. Thus taking the quotient in (5) can lower the rank of (6) by at most one.

## A carrier with a large derivation action

Two elementary linear algebra observations give a uniform carrier choice.

**Lemma.** For every nonscalar endomorphism $X$ of an $N$-dimensional complex vector space and every $0\le r\le N-2$, there is an $X$-invariant $r$-plane $H$ such that the induced endomorphism on the quotient is nonscalar.

**Proof.** A nonscalar endomorphism has a nonscalar two-dimensional quotient: in Jordan form, retain two distinct eigenvalues, or retain the last two vectors of a nontrivial Jordan block. Let $K$ be the invariant kernel of that quotient. An invariant full flag in $K$ supplies an invariant $r$-plane $H\subseteq K$. The quotient by $H$ still has the specified nonscalar two-dimensional quotient, and hence is nonscalar itself. $\square$

**Lemma.** Let $M\ge2$, $1\le r\le M-1$, and $X\in\operatorname{End}(Q)$ with $\dim Q=M$. If $X$ is nonscalar, then for every scalar $c$,

$$
\boxed{\operatorname{rank}\bigl(\rho_r(X)+cI\bigr)
\ge\binom{M-2}{r-1}.}
\tag{7}
$$

**Proof.** Replace $X$ by $X+(c/r)I$, which remains nonscalar. Choose a basis in which it has a nonzero off-diagonal entry, say the $(1,2)$ entry. Conjugation by $\operatorname{diag}(t,t^{-1},1,\ldots,1)$, followed by multiplication by $t^{-2}$, has a limit as $t\to\infty$ equal to that entry times $E_{12}$. Every finite nonzero parameter has the same exterior-action rank as $X$. Upper semicontinuity of rank therefore bounds that rank below by the rank of $\rho_r(E_{12})$.

The latter replaces basis vector $2$ by basis vector $1$. Its nonzero inputs are exactly the exterior monomials containing $2$ and not $1$, and their images are distinct. Its rank is $\binom{M-2}{r-1}$. $\square$

Apply the first lemma with $r=p$ and $X=\delta$. If $\delta$ is nonscalar, choose an invariant $p$-plane with nonscalar quotient action. Equations (6)--(7), with $M=2p+2$, show that the action on (5) has rank at least

$$
R_p:=\binom{2p}{p-1}-1.
\tag{8}
$$

If $\delta=cI_W\ne0$, take any $p$-plane. Its action on $\theta E_p$ has the nonzero scalar $2pc$, so its carrier rank is $\binom{2p+2}{p}-1>R_p$.

Thus every nonzero conformal symplectic $\delta$ admits an invariant decomposable carrier on which its action has rank at least $R_p$. The carrier is allowed to be nonisotropic; the simultaneous base theorem (3) covers it.

## Uniform rank in the actual quotient

For a fixed nonzero $\delta$ satisfying (1), define

$$
\mathcal G_\delta:V\longrightarrow\operatorname{Hom}(V,\bar T),
\qquad
\mathcal G_\delta(\alpha)(\eta)
=[\delta(\alpha\eta)].
\tag{9}
$$

The definition is independent of representatives modulo $D$ because $\delta$ preserves the ideal $(D)$.

Choose the invariant carrier from the preceding section and evaluate (9) at its generator $\theta$. Since $\delta\theta=\lambda\theta$,

$$
\delta(\alpha\theta)
=\theta(\delta\alpha+\lambda\alpha)
\in V_\theta\subset T.
$$

By (3), projection of this carrier into $\bar T$ is injective. Multiplication $V\to V_\theta$, $\alpha\mapsto\theta\alpha$, is surjective, so the rank of the evaluated map is exactly the rank of $\delta$ on that carrier. Therefore

$$
\boxed{\operatorname{rank}\mathcal G_\delta\ge R_p
\quad\text{for every }0\ne\delta\in\mathfrak{csp}(W),}
\tag{10}
$$

on the one fixed actual base open. This is a rank bound after the actual base division. Neither a fixed derivation nor an independently chosen base is substituted for the original family.

## Incidence over every derivation

The projective derivation space has dimension

$$
d_p=\dim\mathbb P\mathfrak{csp}(W)
=\frac{(3p+2)(3p+3)}2.
\tag{11}
$$

For each $[\delta]$, equation (2) says that both independent coefficients belong to the same linear kernel:

$$
\alpha,\beta\in\ker\mathcal G_\delta.
$$

By (10), this imposes at least $2R_p$ conditions on $V^2$. Hence the incidence over $\mathbb P\mathfrak{csp}(W)$ has dimension at most

$$
2\dim V-2R_p+d_p.
\tag{12}
$$

The required strict inequality holds uniformly:

$$
\boxed{2R_p>d_p\qquad(p\ge4).}
\tag{13}
$$

For completeness, at the starting value the closed expressions give $2(\binom83-1)=110>105=(14\cdot15)/2$. Moreover,

$$
\frac{\binom{2p+2}{p}}{\binom{2p}{p-1}}
=\frac{(2p+2)(2p+1)}{p(p+2)}>3,
$$

whereas $d_{p+1}/d_p<2$ for $p\ge4$. Subtracting one from the binomial quantities preserves growth by more than a factor of three, proving (13) by induction. These are scalar inequalities in closed formulas, not finite physical-instance calculations.

Thus (12) is smaller than $2\dim V$. The incidence is closed over the projective derivation parameter space, so its projection is a proper closed subset of the actual coefficient-pair space. Its complement excludes every nonzero $\delta$ simultaneously. The bound is uniform over bases satisfying (3), and the same projective incidence in the joint actual base-pair family gives a nonempty coefficient open. This proves the theorem.

## Consequence for the Cartan branch

A pure critical transport induced by a degree-zero exterior derivation has an automatically vanishing quadratic Cartan potential, as proved in [quadratic-jet-separation.md](quadratic-jet-separation.md). Actual factorization nevertheless forces (1)--(2), so the theorem above removes that entire family on one actual coefficient open. This strengthens [derivation-transport-exclusion.md](derivation-transport-exclusion.md): no large-corank nilpotent or resonant derivation remains in the pure derivation branch.

The remaining Cartan problem concerns transports that have not been proved to be derivations, including possible mixed input and output slots and higher operator order. The result does not show that a proper invisible pencil subspace is closed under the endpoint connection. It instead eliminates the complete known ambient derivation failure mechanism after imposing its actual paired factorization.
