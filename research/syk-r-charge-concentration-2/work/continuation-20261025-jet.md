# Jet quotient and minimum dual rank

Date: 2026-10-25. Author: Lacia.

Continuation: the [spectral and secondary-closure batch](continuation-20261025-spectral.md) strengthens the universal degree range, closes the higher jet shadow when its generator defect is at most $q$, excludes the pure Lagrangian source cone for generic actual coefficients, and proves near-minimal seed rigidity in an explicit eventual range. The statements below record the preceding stage.

Status: new uniform analytical results and one correction of the remaining column scope, awaiting independent review. The exact RC proposition remains neither proved nor refuted. This batch determines the complete balanced kernel resolution, gives its orthogonal bundle structure, classifies the actual minimum dual-rank stratum, and proves new source exclusions and seed-discriminant constraints. No complete RC range is added.

The [unit entry](../ENTRY.md) was reread in full. The preceding [critical continuation](continuation-20261025-critical.md), committed at `1aca2ca`, supplies the starting state. No finite exterior instance, enumeration, or numerical rank certificate is used.

## Balanced kernel and jet quotient

Let $\gamma$ be balanced on $V$ of dimension $n=3q-2$, put $\mathcal H=H_\gamma$, $A=\mathcal H^q$, $B=\mathcal H^{q+1}$, and $Q=\Lambda V/(\gamma)$. The [complete resolution](balanced-kernel-resolution-and-jet-quotient.md) determines the universal-vector polynomial kernel

$$
\mathscr K=\ker\left[S\otimes A\xrightarrow{z}S(1)\otimes B\right],
\qquad S=\operatorname{Sym}(V^*).
$$

Its minimal resolution is $2$-linear, with

$$
\boxed{
\beta^S_{i,i+2}(\mathscr K)=\dim Q^{2q-2-i},
\quad 0\le i\le2q-2,
\qquad\operatorname{depth}\mathscr K=q.
}
$$

All differentials are actual universal-vector multiplication. Removing the extra scalar quadratic generator leaves the cohomologically generated submodule with regularity $3$ and depth $1$; the scalar extension therefore cannot be discarded in the polynomial module.

For $\gamma=\eta+x\delta$ on $V=W\oplus\mathbb Cx$, every quotient $\eta$ has injection through degree $q-2$. Put $M=H_\eta$ and let $J_x\subset A$ be the first-jet span at $x$ of the actual quadratic generators

$$
\kappa_u(z)=\left[z\Gamma^{-1}(zu)\right],
\qquad \Gamma=\gamma\wedge-:E_V^{q-1}\xrightarrow{\sim}E_V^{2q-1}.
$$

The exact module identity is

$$
\boxed{
\mathcal F_\eta:=\frac{M}{\Lambda W\,M^{q-1}}
\cong\frac{\mathcal H}{x\mathcal H+E_VJ_x},
\qquad
G_\eta:=\mathcal F_\eta^q\cong A/J_x.
}
$$

The module $M$ is generated in degrees $q-1,q$, so $\mathcal F_\eta$ is generated in degree $q$. For the joint action of all degree-$(q-5)$ even forms, the common radical is zero through degree $q+2$ and equals all cohomology from degree $q+4$ onward. Its only undecided transition is

$$
\boxed{(R^{q+3})^*\cong\mathcal F_\eta^{2q-6}.}
$$

This is the precise target of the preceding quadratic-prolongation obstruction. Its vanishing is still unproved; replacing the module quotient by a free exterior module on $G_\eta$ would lose essential relations.

## Orthogonal line geometry

The [kernel-bundle theorem](balanced-kernel-orthogonal-line-geometry.md) gives additional structure beyond the linear resolution. Let $\mathcal K$ be the bundle with fiber $\ker[x:A\to B]$. The constant symmetric form $g(a,b)=\operatorname{top}(\gamma ab)$ on $E_V^{q-1}$ is nondegenerate. For $U_x=x\Lambda^{q-2}(V/\mathbb Cx)$, one has

$$
\mathcal K\cong(\mathcal U^\perp/\mathcal U)\otimes\mathcal O(-1),
\qquad \mathcal K\cong\mathcal K^*\otimes\mathcal O(-2).
$$

Write $k=\operatorname{rank}\mathcal K$. For every two-plane $S\subset V$, let $d_S$ be the actual degree-$(q-2)$ nullity of $\gamma\bmod S$. Then

$$
\boxed{
\mathcal K|_{\mathbb P(S)}
\cong\mathcal O(-2)^{d_S}\oplus
\mathcal O(-1)^{k-2d_S}\oplus\mathcal O^{d_S}.
}
$$

The two extreme multiplicities agree by orthogonality and equal the space of actual two-factor cycles. The quadratic generators are self-adjoint under the cohomology pairing, so their values span all of $A$ globally.

If $d_x$ is the generic value of $d_S$ on two-planes containing $x$, these facts imply

$$
\boxed{
d_x=0\Longrightarrow G_\eta=0,
\qquad d_x\le1\Longrightarrow\dim G_\eta\le1.
}
$$

For the second implication, the dual generator defect gives sections of $\mathcal K^*$ vanishing to order two at $x$. Their restriction to each line has dimension at most $d_S$, so their quadratic kernel vectors generate a module of rank at most one. A primitive generator of that module cannot have degree zero or one; hence it has degree two and all multiples in degree two are constant. No generic endpoint-corank-zero or corank-one theorem is claimed. These implications retain that additional hypothesis.

## Corrected column scope

The [surjective-column reduction](20261025-surjective-column-kernel-reduction.md) removes an unnecessary obligation in the preceding batch. If a class's multiplier kernel contains no surjective column, every surjective column detects that class. It is therefore enough to fix one surjective actual $D_0:B\to A^*$ and work inside $K_0=\ker D_0$.

Writing $\alpha=\dim A$ and $\beta=\dim B$, nine generic additional multipliers detect every remaining class with

$$
\rho(b)\ge\left\lceil\frac{\beta-\alpha}{9}\right\rceil.
$$

Thus the high-rank conclusion is global; the remaining locus consists solely of lower-rank classes in $\mathbb P(K_0)$. The old incidence formulas remain valid. A separate actual decomposable-column calculation shows that the proposed global inequality $c_k\ge\alpha-k$ cannot hold, but that inequality is not needed for this reduction.

The [fixed-column generator theorem](20261025-fixed-column-generator-layer.md) proves that $N_D=(0:_{\mathcal H}D)$ is generated in degrees $q+1,q+2$. Its final generator space and exact dual description are

$$
\boxed{
G_D=\mathcal H^{q+2}/(V K_0),
\qquad
G_D^*\cong
\ker\left[S_1\otimes A\xrightarrow{\ Dx\ }S_2\otimes A^*\right].
}
$$

The pencil $x\mapsto Dx$ is actual and alternating. The proof also gives coefficientwise exactness of the universal-vector complex at every interior degree of balanced cohomology. Neither vanishing of $G_D$ nor the required low-rank conormal estimate is established.

## Actual minimum dual-rank stratum

In the source-factor specialization, put $q=2p+5\ge11$ and let $U$ be symplectic of dimension $3q-5$. The actual even source is $a\in\mathcal A=\Lambda^{q-5}U/\mathbb CL^p$, with coefficient slice $T_a$ and dual Gram matrix $D_a=T_a^*QT_a$.

The [minimum-rank classification](minimum-dual-rank-locus.md) proves

$$
\boxed{
\{[a]:\operatorname{rank}D_a\le\tbinom{q+5}{4}\}
=\operatorname{IG}(q-5,U),
\qquad
\dim=\frac32(q-5)(q+2).
}
$$

This is the entire actual minimum-rank locus, including the smooth and reduced projective rank-minor scheme. Its tangent proof uses exterior coefficient directions that detect every source variation transverse to the isotropic Grassmannian, modulo the forced $L^p$ line. Equivariance and the unique eligible highest-weight orbit then give the global classification.

The [Lefschetz-height theorem](dual-gram-lefschetz-height-exclusion.md) gives another uniform actual estimate. For $1\le T\le\lfloor2p/5\rfloor$ and $b_T=\binom{6p+10}{2T}$,

$$
\boxed{
0\ne a\in L^{p-T}\Lambda^{2T}U/\mathbb CL^p
\quad\Longrightarrow\quad
\operatorname{rank}D_a>15b_T.
}
$$

The coefficient cost exceeds the whole source-family dimension. For fixed $H=X^p$, generic actual $\eta$ therefore excludes every extra secondary source in $xL_\ell^{p-T}\Lambda^{2T}(x^\perp/\ell)$ simultaneously over all lines $\ell=\mathbb Cx$. These source families can have exponential dimension. Mixed line-factor sources and higher Lefschetz height remain outside this conclusion.

## Second variation and its limitation

At a smooth corank-$j$ stratum of $G_\delta=R_\delta^*QR_\delta$, let $T$ be the coefficient tangent space, of codimension $c$. The [second-variation theorem](even-gram-second-variation.md) proves that every diagonal zero $aR_\delta a=0$ in its radical satisfies

$$
\boxed{
D_a|_T=\mathcal B_a^*\overline G_\delta\mathcal B_a,
\qquad
\operatorname{rank}D_a-2c
\le\operatorname{rank}\mathcal B_a
\le\dim\mathcal A-j.
}
$$

Here $\mathcal B_a$ is the actual first-order source repair modulo the radical. The normal acceleration of the coefficient stratum cancels because of the diagonal exterior identity; it is not silently discarded. On the remaining small-codimension source-factor strata, the previously constructed large isotropic source space is therefore forced into actual dual rank below $1/16$ of the coefficient dimension, while retaining the repair equation and all its product constraints.

The [Lagrangian cone calculation](lagrangian-dual-rank-cone.md) shows why the source conditions alone still do not contradict one another. For $q\ge15$, the entire space $\Lambda^{q-5}V$ of a Lagrangian half lies in that severe actual rank cone. It contains large linear subspaces avoiding all previously excluded bounded-sum sources. A proper balanced coefficient slice even gives their diagonal product vanishing. The calculation does not give the same coefficient's Gram-radical equation, full row injection, or repair factorization. Those coupled conditions remain essential.

## Seed divisor and factor locus

At the even seed $N=3q+1$, suppose a general nonzero raw-radical vector $a$ lies in the zero-derivative branch. Put $K=\operatorname{Ann}(a)^q$, $k=\dim K$, and $r=\dim(aE^{q-1})$. The coefficient fiber contains an open subset of $K$. The [primitive-discriminant theorem](seed-radical-primitive-discriminant-20261025.md) proves that literal multiplication $\gamma:K\to E^{2q}$ has a compulsory rank-drop divisor $\Delta$ on $\mathbb P(K)$, with

$$
\boxed{r-1\le\deg\Delta\le k-2.}
$$

It clears all actual primitive equations simultaneously: every $t\in aE^{q-1}$ has a polynomial $P_t$ of degree $\deg\Delta-1$ with $\gamma P_t=\Delta t$. At poles, the leading coefficients give genuine exceptional degree-$q$ cycles in $K$. The note also proves that at most $k-2$ successive symbolic obstructions decide persistence along a fixed primitive pencil; no numerical test is run.

The [minimal-annihilator bound](seed-radical-minimal-annihilator-20261025.md) gives

$$
k\ge\binom{3q}{q-1}+1.
$$

If $k=\binom{3q}{q-1}+b$ with $1\le b\le2q$, the reduced Plücker degree of $[\gamma]\mapsto\gamma K$ is at most $b-1$ in the zero-derivative branch. For $b\le2$, the actual multiplication image is constant: $K^2=\beta K=\gamma K$ for generic $\gamma\in K$. No factor classification follows from this Hilbert information alone.

The [affine factor-locus theorem](seed-affine-linear-factor-locus-20261025.md) proves that the factor-bearing representatives of a nonzero class $c$ are exactly an affine space $\alpha+\beta L(c)$ of dimension at most $q+1$. Hence general raw-radical vectors have a linear factor exactly when the entire common radical is incoming. Separately, cube-zero of $K$ and two linear annihilators force $K$ to be the corresponding two-plane ideal, which generic coefficients avoid.

The [product-carrier estimate](seed-zero-derivative-product-carrier-exclusion-20261025.md) combines the previous coupled rank lower bound with actual coefficient incidence. For all sufficiently large odd $q$, a generic zero-derivative branch cannot be carried by a single product with both factors nonlinear, or by a border sum of two products whose factors all have degree at least three. The factorless, larger-strength branch and its required divisor remain unresolved.

## Universal matching homology

The [matching-complex reduction](universal-cycle-matching-complex.md) supplies a different route to the universal coefficient-degree problem. The actual universal $\eta$-cycle cohomology is a Schur functor of complete $q$-uniform matching homology, with a sign twist. Repeated polynomial coefficient edges survive through their clone stabilizers, and divided-power normalization gives the exact transpose of the original differential.

At $N=3q-3$, exterior degree $q+1$, and the first open coefficient degree $m=q-2$, nonzero universal cohomology is equivalent to a Specht constituent of

$$
\widetilde H_{q-3}(\mathcal M_q(q^2-4);\mathbb C)
$$

whose first row has length at most $3q-3$. The note also identifies the transposed stable Veronese-module group and gives a coarse exponential upper bound on the first nonzero coefficient degree. Unrestricted matching or Veronese nonvanishing does not suffice: the partition-width restriction is essential. No new vanishing degree or compatible secondary class is constructed.

## Remaining direction

The next syzygy target is the actual graded jet quotient $\mathcal F_\eta^{2q-6}$; the orthogonal line geometry gives conditional bounds on its generators. The next Gram target is a higher dual-rank stratum together with its coefficient-dependent repair, beyond the now classified minimum stratum. The column target is low rank inside one fixed surjective column kernel. The zero-derivative seed branch must exhibit the newly constrained exceptional divisor without falling into the excluded factor families. The matching formulation offers an independent representation-theoretic route to the first open universal degree.

These constraints remain necessary or conditional pieces of the proof. None supplies the all-$q$, all-$N$ RC conclusion or a generic counterexample.
