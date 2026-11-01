# A kernel gap criterion for removing low-rank sources

Date: 2026-11-01. Status: the abstract deformation criterion below is proved. Its required neighboring-kernel calculations are now supplied by [the drop-three theorem](top-block-three.md) and [the drop-four theorem](top-block-four.md); the complete application is [the deformation closure](rank-three-deformation-closure.md). This note retains the exact hypotheses of the criterion. Generic RC remains unresolved.

## Actual normal and the closed rank locus

Let $X=A\otimes B$ be a finite-dimensional complex representation of $G=\operatorname{SL}_2$, with its coefficient-rank-at-most-$r$ cone $\Sigma_r\subset X$. This cone is assumed $G$-stable, as it is for the auxiliary/body tensor action. Let

$$
T(t)=T_0+tT_1+O(t^2):X\longrightarrow X^*
$$

be an algebraic family of linear maps. Assume $T_0$ is $G$-equivariant and symmetric under the displayed duality. Put $K=\ker T_0$. Symmetry identifies its full cokernel with $K^*$, and the actual first normal is

$$
\nu:K\longrightarrow K^*,\qquad \nu(a)=[T_1a].
$$

Let $K=G_0\oplus W$ be a $G$-stable decomposition. Denote by $\pi_{G_0}:K^*\to G_0^*$ the dual projection.

**Theorem.** Suppose

$$
\pi_{G_0}\nu|_{G_0}:G_0\xrightarrow{\sim}G_0^*,
\qquad \pi_{G_0}\nu(W)=0,
\tag{1}
$$

and every Borel-fixed point of

$$
\mathbb P(K)\cap\mathbb P(\Sigma_r)
\tag{2}
$$

lies in $\mathbb P(G_0)$. Then a nonempty Zariski-open set of parameter values satisfies

$$
\boxed{\ker T(t)\cap\Sigma_r=\{0\}.}
\tag{3}
$$

First, the closed projective $G$-stable locus $\mathbb P(W)\cap\mathbb P(\Sigma_r)$ is empty. Otherwise the Borel fixed-point theorem supplies a Borel-fixed point there, contrary to the hypothesis. Equation (1) says that every vector in $\ker\nu$ has zero $G_0$ projection. Therefore

$$
\ker\nu\cap\Sigma_r=\{0\}.
\tag{4}
$$

Suppose (3) failed generically. The closed incidence of $\mathbb P(\Sigma_r)$ with $\ker T(t)$ is projective over the parameter line. A component dominating that line has, after a finite parameter extension, a formal branch through a point of its fiber at zero. Write the parameter as $t=z^e$ and normalize its projective source to

$$
a(z)=a_0+a_1z+\cdots,\qquad a_0\ne0,
\qquad a_0\in K\cap\Sigma_r.
$$

The coefficient of $z^e$ in $T(z^e)a(z)=0$ is

$$
T_0a_e+T_1a_0=0.
$$

Thus $\nu(a_0)=0$, contradicting (4). This also handles a ramified branch and lower-order source changes in $K$; such changes do not enter the first coefficient containing $T_1$. The bad parameter image is therefore proper and closed, proving (3).

The theorem uses the full normal map into the full cokernel. An invertible scalar-prolongation map before an additional connecting quotient does not satisfy (1) without a separate argument.

## A finite representation gap supplies the cross-term condition

Suppose $G_0$ is a single spin-$T$ representation and the chosen direction belongs to a pure spin-$d$ normal module. Equivariance of the derivative as a function of its direction implies that a kernel spin $J$ can couple to $G_0^*$ only if

$$
|J-T|\le d\le J+T.
$$

Consequently, if $G_0$ has multiplicity one in $K$ and $K$ contains no other spin in the interval $[T-d,T+d]$, the second equation of (1) follows. For a spin-two direction, both differences one and two must be retained. There is no automatic rule excluding the odd differences.

A direction with a component tangent to an auxiliary congruence has zero actual normal from that component. Thus an axial relative change may be treated by its genuine spin-two component after this tangent contribution has been removed.

## The remaining second-label-two application

The [top resonance classification](spin-top-label-two-resonance.md), together with [the triangle exclusion](label-two-triangle.md), isolates the possible highest rank-three resonance at

$$
n=4s+8,\qquad T=n+s-2=5s+6,\qquad s\ge1.
$$

The top total-spin ceiling is $n+s$. At spin $T$, the complete highest-source space has coefficient rank at most three. Its kernel is therefore the single classified resonance copy. The ceiling and the next spin have coefficient rank at most one and two respectively, so their actual kernels vanish by the established rank-one and rank-two results.

For an axial spin-two normal, the gap required by this criterion is precisely

$$
\boxed{K_{T-1}=0,\qquad K_{T-2}=0.}
\tag{5}
$$

These are statements about the entire actual highest blocks, including every body multiplicity and the source boundaries at small depth. They cannot be inferred from the absence of rank-three highest vectors in those blocks: a higher-rank kernel vector could still contribute to the cross term in (1).

If (5) and invertibility of the compressed axial normal are established, the criterion removes every rank-at-most-three source along that actual net line. It does not require the whole rank-three locus at $t=0$ to lie inside $G_0$; a vector with a nonzero $W$ component is still excluded by its nonzero $G_0$ projection and the decoupling in (1). This is the reason the neighboring-kernel calculation is the relevant additional obligation.

The result can be applied to a single complete body module before tensoring its symplectic multiplicity space. If it eliminates rank at most three there, an arbitrary nonzero full tensor of rank at most three would give a nonzero such tensor after some multiplicity-functional projection, a contradiction. Different body modules can then use their own nonempty actual-net opens and intersect them in the common irreducible parameter space.
