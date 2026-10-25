# Compatible coefficient and primitive structure

Date: 2026-10-25. Author: Lacia.

Status: general analytical progress, awaiting independent review. The exact RC proposition remains neither proved nor refuted. This batch strengthens proportional filtration exclusion, proves a rank-only bound for quadratic polynomial generators, extends seed factor rigidity through excess $q+1$, and closes the proper Grassmannian-section branch of the fixed-column problem. None of these results supplies an unconditional endpoint bound, the full secondary vanishing theorem, or all-$N$ propagation. No complete RC range is added.

The [unit entry](../ENTRY.md) was reread in full. The preceding [carrier continuation](continuation-20261025-carrier.md), committed at `b6aa245`, supplies the starting state. No finite exterior instance, enumeration, or numerical rank certificate is used. Independent review was kept to the minimum requested by the entry; the proofs below remain research results awaiting review.

## Two coefficient blocks

Put $q=2p+5$, $N=3q-3=2n$, $n=3p+6$, and $k=q-4$. On the middle-isomorphism open for the actual even multiplier $H$, write

$$
\mathcal K_{H,\eta}
=\ker(\eta H^{-1}\eta:\Lambda^kW\longrightarrow\Lambda^{2q+1}W).
$$

The [two-block filtration theorem](two-block-filtration-secondary-exclusion.md) first proves every fixed depth fraction below $1/4$. Its [optimized generator choice](optimized-two-block-filtration.md) strengthens this to the explicit endpoint $\theta_*=101/400>1/4$: for every sufficiently large integer $p$, one nonempty open of full actual pairs $(H,\eta)$ satisfies

$$
\boxed{
\mathcal K_{H,\eta}\cap
\bigl((U)^{k-\lfloor101p/400\rfloor}\cap\Lambda^kW\bigr)=0
\quad\text{for every }U\in\operatorname{Gr}(n,W).
}
$$

This includes every ordinary half-dimensional subspace, with every symplectic rank. It also restricts sources with full ordinary support. The preceding proportional support bound remains a separate result.

The proof first works at $H_0=X^p$ and chooses two independent blocks of the same actual coefficient: degree $i=\lfloor9p/16\rfloor$ generates the projected intermediate output, and degree $f=p+6+r$ annihilates the entire source filtration and provides an affine cycle equation. If $u$ is the first coefficient-map rank and $\rho$ the second, independent invariant tensor estimates give source-stratum dimension at most $\lambda u$ and output-stratum dimension at most $\mu\rho$. The two blocks together cost at least

$$
u+\rho-\min(u,\mu\rho)
\ge\frac{u}{\max(1,\mu)}.
$$

Thus the fixed-carrier bad locus has codimension at least

$$
\left(\frac1{\max(1,\mu)}-\lambda\right)u+1.
$$

This charges the zero projected output as well as every low-rank output. All other coefficient contributions remain as affine offsets. No quotient lower-gap assumption is needed, and no Hermitian metric is transported through $H_0^{-1}$. At $(i/p,r/p)\to(9/16,101/400)$, the entropy exponent of $\lambda\mu$ is strictly less than $-207/323200$, while the residual codimension grows exponentially and absorbs the $n^2$-dimensional moving-carrier family. These margins are proved by rational analytic inequalities, without numerical optimization. Proper incidence then promotes the specialization to full pairs. The stated fraction is not claimed optimal.

## Fixed endpoint nullity

The [higher-rank quadratic-span theorem](balanced-kernel-higher-rank-constraint.md) extends the previous sharp rank-two result qualitatively to every fixed rank. Let $S$ be any polynomial ring over $\mathbb C$, let $K\subset S\otimes A$ be saturated with $K_0=K_1=0$, and let $T\subset K_2$ have generic rank $\rho$. There is a function $B$ independent of the number of variables and of $\dim A$ such that

$$
\boxed{\dim T\le B(\rho).}
$$

One precise choice is

$$
P(\rho)=C(1,\rho+1,2\rho),
\qquad B(\rho)=(\rho+1)\binom{P(\rho)+1}{2},
$$

where $C$ is the ascending projective-dimension bound in Ananyan–Hochster's Theorem C. The proof projects the saturated span to $S^{\rho+1}$ and obtains

$$
0\longrightarrow F\longrightarrow S^{\rho+1}
\longrightarrow I(c)\longrightarrow0,
\qquad 2\le c\le2\rho.
$$

Stillman's theorem bounds the projective dimension of $S/I$ independently of the ambient variables. Reduction by a regular sequence of linear forms preserves the minimal resolution and bounds the number of minimal quadratic relations. This supplies the asserted bound. It is not a useful numerical rank-three estimate.

For the actual balanced generator defect $G_\eta$, its quadratic sections have generic rank at most the endpoint nullity $d_x$. Consequently

$$
\boxed{
d_x\le r,\qquad q\ge\max\{7,B(r)\},\qquad q\text{ odd}
\quad\Longrightarrow\quad R^{q+3}=0.
}
$$

Here the last implication uses the existing small-defect closure theorem. Every fixed endpoint-nullity bound therefore suffices eventually in the odd degree. The sharp earlier consequences $\dim G_\eta\le1$ for $d_x\le1$ and $\dim G_\eta\le5$ for $d_x\le2$ remain substantially stronger at those ranks. No bound on the actual generic $d_x$ is proved.

The same note gives a saturated linear-kernel family with $\binom{\rho+2}{3}$ independent quadratic vectors, so a quadratic rank-only upper bound is impossible in that generality. For actual balanced sections, the orthogonal bundle pairing and their common double zero imply

$$
\langle u,\kappa_v(y)\rangle=0
\quad(u,v\in T,\ y\in V).
$$

Formal symmetry and this isotropy identity alone still permit cubic growth; the constant-rank bundle and full exterior origin remain additional constraints.

## Seed factor rigidity

At the even seed let $\dim V=3q+1$, let $\beta$ lie on the established full primitive open, and put

$$
S=\binom{3q}{q-1}.
$$

The [extended shadow theorem](seed-dual-shadow-range-20261025.md) supplies an actual graph chart through annihilator excess $2q-2$ when $q\ge25$ is odd and

$$
\boxed{
4q^2-8\le10^{-9}\min\left\{
\frac{S}{192q},\frac{2\binom{2q+5}{4}}{q-1}
\right\}.
}
$$

This inequality holds for all sufficiently large odd $q$; no first admissible value is evaluated. In that chart the annihilator has the form

$$
U=\{xA+f(A):A\in A_0\},
\qquad A_0\subset\Lambda^{q-2}H,
\qquad\dim H=3q.
$$

The new division mechanism has three parts.

* [Full-curvature duality](seed-full-curvature-duality-20261025.md) converts the entire shadow into a dual graph. One surjective quotient projection of $A_0$ and a sufficiently small pure shadow force $f$ to be multiplication by one vector. The original domain codimension need not be small.
* [Small contraction-space classification](seed-small-contraction-space-20261025.md) shows that, for $\ell\ge5$, a space $B\subset\Lambda^\ell H^*$ of dimension at most $\ell+2$ with dependent contraction at every vector must contain $\Lambda^\ell F$ for a unique $(\ell+1)$-plane $F$. The possible quadratic component of its decomposable locus is excluded using the rank-two Grassmann tensor decomposition theorem, including quadric cones.
* [Contraction-core division](seed-contraction-core-division-20261025.md) removes the one-dimensional quotient-surjectivity obstruction of that complete core by a bundle extension. It allows up to $\ell-2$ further linear constraints. Thus failure of every quotient projection does not prevent division in this classified range.

Their [combined seed consequence](seed-first-dependent-contraction-rigidity-20261025.md#one-further-contraction-dimension) is

$$
\boxed{
\dim\operatorname{Ann}(a)^q\le S+q+1
\quad\Longrightarrow\quad
a\text{ has a nonzero linear factor}.
}
$$

It holds for raw radical representatives and does not assume a zero primitive derivative. The affine factor-locus argument then gives the full pointwise restriction

$$
\boxed{
R_\beta\ne0\quad\Longrightarrow\quad
\dim\operatorname{Ann}(a)^q\ge S+q+2
\quad(0\ne a\in\mathcal R_\beta),
}
$$

and, for every line $z$,

$$
\boxed{
\dim H_{\beta\bmod z}^{q}\ge q+1.
}
$$

Equivalently, one critical line quotient with $\dim H^q\le q$ suffices to kill the common radical under the displayed threshold. The preceding version through excess $q$ retains its separate, less restrictive threshold. Neither version constructs the required quotient or a jointly injective pair of actual middle multipliers.

The [critical Pfaffian forest formula](critical-pfaffian-forest-criterion-20261025.md) gives an exact alternative target. Every critical principal Pfaffian is a signed sum of rooted forests in the hypergraph of partitions into three $q$-sets, with shared coefficient monomials determined by vertex degrees. A nonzero signed degree-fiber sum with at most $q+1$ roots, of the appropriate parity, would supply the new quotient bound. Equal coefficient values force substantial cancellation; unsigned forest existence is insufficient. No nonzero degree fiber is proved.

## Proper multiplier section

For a balanced $\gamma\in\Lambda^qR$, $\dim R=3q-2$, and $0\ne b\in H_\gamma^{q+1}$, put

$$
J_b=\ker\left[\Lambda^{q-3}R\xrightarrow{b}H_\gamma^{2q-2}\right],
\qquad r=\rho(b)=\operatorname{codim}J_b,
$$

$$
X_b=\operatorname{Gr}(q-3,R)\cap\mathbb P(J_b),
\qquad M=(q-3)(2q+1).
$$

The [proper-section theorem](20261025-proper-grassmann-section-alignment.md) proves that if $r<M$ and the scheme-theoretic section $X_b$ has codimension $r$, then the actual primitive map has one common vector:

$$
P_b(F)=Fu\quad(F\in J_b),
\qquad
\rho(b)\ge\binom{2q-3}{q-3}.
$$

The proof descends the primitive to a section of the universal quotient bundle and uses Bott cohomology with the Koszul resolution of the actual linear section. Reducible and nonreduced proper sections are included. In particular,

$$
\boxed{
0<\rho(b)<\min\left\{M,\binom{2q-3}{q-3}\right\}
\quad\Longrightarrow\quad\dim X_b\ge M-\rho(b)+1.
}
$$

No assumption that $J_b$ is a generic subspace is made. The remaining branch is an actual excess-dimensional section. The companion [decomposable gluing theorem](20261025-decomposable-primitive-gluing.md) obtains common primitives from irreducibility, spanning, and three mutually transverse supports, using a uniform exclusion of decomposable cycles through degree $2q-5$.

Three further exact structures retain the common coefficient.

* [Factor-generated relations](20261025-factor-generated-linear-relation.md) prove that every linear exterior relation is spanned by $x\otimes c$ with $xc=0$. This gives an explicit presentation of the projected conormal quotient, but no $9\rho(b)$ dimension bound.
* [Flat transport](20261025-fixed-column-flat-transport.md) preserves the first two fixed-column annihilator layers under $\gamma\mapsto\gamma+D\psi$, $b\mapsto b+\psi P_b(D)$. Multiplier rank has a separate explicit curvature obstruction; the transport does not automatically preserve it.
* [Primitive product coherence](20261025-all-degree-primitive-product-coherence.md) extends the generic mixed-curvature identity across all complementary degrees and gives an odd exterior-linear primitive operator through degree $2q-3$. Extension to the entire ideal is impossible for nonzero $b$: by input degree $2q$, it would send a relation $a\gamma=0$ to $ab\ne0$.

## Actual mixed equation

The remaining secondary problem has stronger formulations, but none has yet supplied its generic injectivity.

| Result | Proved content | Remaining requirement |
| --- | --- | --- |
| [Joint critical normal quadric](joint-critical-normal-quadric.md) | The same-coefficient incidence gains $2\binom{q+3}{3}$ conditions on the minimum dual-rank source orbit. The complete repair and free-equation bound is $\operatorname{codim}\ge m+n_S+\rho-f+1$. | Uniform mixed-rank lower bounds on the thick source family. |
| [Affine tail repair](affine-tail-secondary-repair.md) | The coefficient tail $2I>q+r$ makes the secondary map affine on the source filtration, with an exact polarized Schur repair hierarchy. | A rank estimate retaining both mixed terms; the favorable parameter scale below $\theta=2/3$ is not an exclusion theorem. |
| [Primitive mixed family](primitive-mixed-coefficient-family.md) | Explicit actual mixed ranks $\binom{p+h+5}{k}\binom{p-h+1}{k}$, also within the coefficient-critical kernel for $1\le k\le p-h$. | Control of general sources; the level-zero cancellation prevents dropping either term. |
| [Symplectic block law](secondary-symplectic-block-law.md) | Exact common radicals and nonzero witnesses for all allowed diagonal blocks; the bottom primitive multiplication factor is generically injective for every odd $q\ge9$. | Nondegeneracy of the pairing restricted to that injective image, and coupling to other blocks. |
| [Primitive moment map](20261025-fixed-column-primitive-moment-map.md) | Generic injectivity of the actual fixed-column multiplication factor for every odd $q\ge5$; a constant kernel forces $\gamma\,\mathfrak{sp}(W)p=0$ for a nonzero primitive $p$. | Triviality of the pulled-back common radical with the remaining coefficient equations. The uniformly balanced Casimir estimate fails asymptotically. |
| [Shared color cancellation](secondary-cartan-cycle-cancellation.md) | Every maximal shared-color mixed chain is an explicit boundary; all surviving ordinary representations satisfy first row at most $a+b$. Cartan coefficient cycles also cancel. | Cancellation of the remaining persistent constituents. |
| [Polynomial-loss pencil](secondary-pencil-polynomial-loss.md) | A nonzero actual maximal minor is equivalent to polynomial-loss coercivity. The integral comparison $g\mathcal J_b\subseteq\mathcal I_b\subseteq\mathcal J_b$ has a lower-order torsion quotient. | A nonzero compressed maximal minor. The comparison preserves the unknown leading kernel rank. |

The pencil also has genuine rank drop on corank-two symplectic-power fibers for sufficiently large fixed $\eta$-coefficient degree. These special fibers do not imply a nonzero generic kernel. Likewise, absence of a common fixed radical does not establish pointwise generic nondegeneracy.

## Endpoint construction obstruction

The [two-body theorem](alternating-endpoint-two-body-obstruction.md) rules out every coefficient built polynomially from two actual body quadrics and an odd carrier of dimension $d\le q+2$. On $3q-4$ variables its endpoint kernel has dimension at least

$$
2^{q-3}\binom{(3q-4-d)/2}{q-3}.
$$

This covers nonsemisimple and degenerate quadratic pairs by closedness of the rank condition. Adding a [decomposable third body quadric](alternating-endpoint-rank-two-third-body-obstruction.md) still leaves endpoint nullity at least $q-2$ when $d=q$ or $d=q+2$. The proof identifies a complete diagonal $\operatorname{SL}_2$ isotypic component with odd multiplicity, so its radical is a literal kernel of the full endpoint map.

These results eliminate specific witness architectures, not the generic endpoint conjecture. Higher-rank third forms and odd body components are outside these obstructions. The qualitative rank-only theorem reduces what a useful endpoint witness must accomplish, but such a witness remains missing.

The [rank-four continuation](alternating-endpoint-rank-four-body-boundary.md) distinguishes symmetry from coefficient freedom. For $q=2s+1$ and carrier dimension $q$, the two-body carrier kernel lines are evaluations of one degree-at-most-$s$ Pfaffian vector. Their perturbation matrix therefore has the actual form $R=V^{\mathsf T}SV$ and rank at most $2\lfloor(s+1)/2\rfloor$; independent matrix entries are unavailable. A generic rank-four third body nevertheless reduces the common body stabilizer to $\{\pm I\}$ for $q\ge7$. This removes the preceding continuous-symmetry obstruction, while leaving the full endpoint rank unproved.

## Research target

The main unresolved targets remain the actual secondary kernel, the fixed-column projected $9\rho$ estimate, a sufficiently small critical quotient, and an all-dimensional propagation argument. This batch supplies new constraints and closes several branches within those targets. It does not replace the original universal proposition by any of them.

The most direct continuation is to use the extra structure where the previous estimates failed: actual excess Grassmannian sections, the coupled primitive moment-map equations, the mixed normal system on thick sources, and endpoint coefficients beyond the obstructed two-body families. The seed classification also isolates the next task as a larger locally dependent contraction space; abstract low-dimensional operator models do not automatically preserve its exterior origin.
