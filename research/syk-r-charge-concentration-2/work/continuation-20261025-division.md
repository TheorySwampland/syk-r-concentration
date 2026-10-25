# Universal division and residual source restriction

Date: 2026-10-25. Author: Lacia.

Status: new uniform analytical results, awaiting independent review. The exact RC proposition remains neither proved nor refuted. This batch proves division for all universal cycles in a growing range of coefficient degrees, excludes complete Lefschetz residual source spaces, charges the remaining free source-factor equations, and improves actual principal multiplier ranks. It also strengthens the even-seed primitive recursion. No new complete RC range is claimed.

The [unit entry](../ENTRY.md) was reread in full. The preceding [gauge continuation](continuation-20261025-gauge.md), committed at `874c6a0`, supplies the starting state. No finite exterior instance, enumeration, or numerical rank certificate is used. Scalar polynomial and binomial comparisons establish the stated uniform thresholds.

The subsequent [critical continuation](continuation-20261025-critical.md) extends the division range by one coefficient degree and excludes the entire $H$-linear prolongation. Its stronger bound for every extra universal class is $\deg_Hd\ge2$, $\deg_\eta d\ge q-2$, and total coefficient degree at least $q$. It also records actual column-incidence, dual Gram, and seed-radical bounds. The lower thresholds below describe the state of this preceding batch.

## Universal cycle division

Let $S$ be the polynomial ring in the full coefficients of the universal odd $q$-form $\eta$ on an $N$-dimensional space $V$. The [cycle-division theorem](buffer-universal-cycle-division.md) proves that, for $0\le r<q$ and $m\ge1$,

$$
N\ge\max(2q+r+m,\ q+r+2m-2)
$$

implies exactness at the middle term of

$$
\boxed{
0\longrightarrow S_{m-1}\otimes\Lambda^rV
\xrightarrow{\eta}
S_m\otimes\Lambda^{q+r}V
\xrightarrow{\eta}
S_{m+1}\otimes\Lambda^{2q+r}V.
}
$$

Every such universal cycle has a unique polynomial primitive. The proof first uses unused basis indices to restrict the support of a coefficient. It then constructs the primitive coefficient by coefficient: a graph of admissible complementary $q$-sets is connected, and the actual cycle equation identifies the candidate primitive along every edge. A second complementary-set argument eliminates all residual coefficients. Repeated coefficient variables and exterior signs are retained. The construction is linear and remains valid with arbitrary independent auxiliary polynomial coefficients.

For the secondary problem on $N=3q-3$, this applies in exterior degree $q+1$ through every $\eta$-degree $m\le q-4$. Let

$$
S_{H,\eta}(c,d)=(-\eta d,Hd-\eta c),
\qquad T_{H,\eta}(v)=(Hv,\eta v).
$$

The [universal secondary module theorem](secondary-universal-polynomial-kernel.md) proves that $\operatorname{im}T$ is saturated in the coefficient-polynomial free module. Its rank-drop locus has codimension at least two because it requires both $H$ and $\eta$ to have a linear annihilator. Hence

$$
\mathcal Q=\ker S/\operatorname{im}T
$$

is torsion-free, and generic secondary minimality is equivalent to the literal identity $\mathcal Q=0$ over the polynomial ring.

The same note proves that an output independent of $H$ is always forced, with no restriction on its $\eta$-degree. This uses actual primitive alignment for the full exterior ideal in degree $q-5$. Together with cycle division, every nonzero bihomogeneous class in $\mathcal Q$ must satisfy

$$
\boxed{
\deg_Hd\ge1,\qquad
\deg_\eta d\ge q-3,
\qquad
\deg_{H,\eta}d\ge q-2.
}
$$

Thus all total coefficient degrees below $q-2$ are excluded uniformly. This does not control a rational extra kernel vector after clearing arbitrary higher-degree denominators.

The remaining $H$-linear part has an exact description. For fixed generic $\eta$, a map $L:E^{q-5}\to H_\eta^{q+1}$ must satisfy

$$
M_HL(K)+M_KL(H)=0,
$$

where $M_H$ is the actual symmetric middle multiplier. Its entire image has pairwise literal zero products, and the multiplier rank of a nonzero image vector is at most $\dim\operatorname{im}L-1$. Joint separation by all $H$ is proved, but that does not eliminate these parameter-dependent pencil kernels.

## Lefschetz residual source

Let $q=2s+3$, $N=3q-3$, fix a symplectic $X$, and put

$$
H_0=X^{s-1},\qquad
\mathcal L_k(X)=X^{s-k-1}E^{2k+1},
\qquad
\rho_k=\binom{2q-2k-4}{q-2k}.
$$

The [residual source theorem](lefschetz-residual-source-exclusion.md) proves

$$
q\ge4k+5,\qquad
\rho_k>\binom N{2k+1}-N-1
\quad\Longrightarrow\quad
\boxed{\mathcal K_{H_0,\eta}\cap\mathcal L_k(X)=H_0W}
$$

for generic full $\eta$. This holds for the cubic residual space at every odd $q\ge11$, for the quintic residual space at every odd $q\ge17$, and for every fixed residual degree at sufficiently large $q$.

The proof starts from $\eta_0=X^kb$ and differentiates in an arbitrary actual coefficient direction $\theta$. On the quotient $E^{2k+1}/X^kW$, the transverse map is $a\mapsto bP_k(a\theta)$, where $P_k$ is an explicit Lefschetz quotient projection. Symplectic highest-weight degeneration gives a uniform rank bound for $\theta\mapsto P_k(a\theta)$, and the ordinary exterior slice bound controls multiplication by $b$. Incidence over all nonzero source classes yields an injective transverse map. It covers all actual outputs, including the annihilator corrections absent from the earlier displayed exceptional family.

Using the quintic theorem, a perturbation $H=H_0+tX^{s-3}Z_4$ with $Z_4v\in XE^3\Rightarrow v=0$ promotes the cubic exclusion to full coefficients:

$$
\boxed{
q\ge17:\qquad
\mathcal K_{H,\eta}\cap X^{s-2}E^3=0
\quad\text{for generic actual }(H,\eta).
}
$$

Here $X$ is fixed before choosing the coefficient open. A uniform assertion over every moving $X$ is not inferred.

The [local codimension theorem](lefschetz-source-local-codimension.md) quantifies this perturbation. If the residual theorem holds at level $\ell>k$, every bad coefficient component through an aligned point $(X^{s-1},\eta_0)$ has codimension at least

$$
\boxed{
\binom{N-2}{2\ell}-\binom{N-2}{2k}-N+1.
}
$$

The proof controls the full tangent cone by lifting formal arcs and subtracting exact forced sections, so it retains ramified arcs and lower-order source motion. A coefficient slice of degree $2\ell$ reduces the tangent condition to $Zv\in X^{\ell-k}E^{2k+1}$, whose fixed-vector rank is explicit. For moving symplectic $X$, components meeting the aligned open retain this bound minus $\binom N2$. At cubic level the resulting bound is positive for every odd $q\ge17$. Components avoiding the aligned open remain uncontrolled; this is a local restriction, not a global codimension claim.

## Source-factor free equation

For a line $\ell=\mathbb Cx$, let $h_\ell$ be the corank of the secondary form restricted to $xE^{q-5}$ after quotienting by its forced line $\mathbb CHx$. The [free-coefficient theorem](source-factor-corank-barrier.md) proves that, on one generic full-coefficient open for odd $q\ge15$, every surviving nonforced source with factor $x$ satisfies

$$
\boxed{
\binom{2q-5}{q-1}\le\rho_{\ell,c}\le h_\ell+N-2,
}
$$

where $\rho_{\ell,c}$ is the actual multiplication rank of the quotient output $\bar d$ against the free coefficient block. Splitting $\eta=\eta_0+x\eta_1$ makes $d=H^{-1}\eta c$ independent of $\eta_1$. The partial radical is the exact condition $\eta_0\bar d=0$; the remaining affine equation $\eta_1\bar d=\eta_0d_x$ imposes $\rho_{\ell,c}$ actual conditions. Counting its projective partial-radical fiber and the moving line gives the displayed inequality. The inhomogeneous term is retained.

Thus the unavoidable small restricted-Gram degeneracies cannot by themselves produce a full source-factor kernel. A survivor requires exponentially large partial corank and a large quotient-output annihilator.

For $H=X^{(q-5)/2}$, the quotient output is primitive on the Darboux complement $U$, and its forced low multiplication rank lies in a cone of codimension greater than

$$
\frac{17}{48}\dim P_U^{q+1}.
$$

The proof keeps two primitive target weights separate and uses the normalized Hilbert-function inequality for the exterior quotient by $\operatorname{Ann}(\bar d)$. The sharper asymptotic codimension is $3/8$ of that primitive space. Small ambient dimension alone does not prove that this cone avoids the constrained partial-row image; all row ranks must still be controlled.

The [even-block refinement](source-factor-even-block-barrier.md) does control that row-rank issue after a further exact decomposition. For a symplectic power $H$, let $j_\ell$ be the corank of the secondary form on the canonical smaller source space

$$
A_\ell=x\Lambda^{q-5}(x^\perp/\ell)/\mathbb CHx.
$$

For every odd $q\ge31$, one full $\eta$-open satisfies

$$
\boxed{
\text{a nonforced source with factor }x
\quad\Longrightarrow\quad
j_\ell>
\left\lfloor
\frac1{128}\binom{q-6}{(q-7)/2}-2N
\right\rfloor.
}
$$

The new ingredient is a relative intersection bound between the even-source image and each particular odd-source coefficient image. Its loss is proportional to that slice's rank, so it handles small as well as large row ranks. Eliminating a nondegenerate complement in the even-source Gram then leaves only $j_\ell$ parameters. The weighted output rank bound and the two actual free equations give the displayed exponential threshold. Some even-block degeneracy is still forced by its positive determinant line, but that fact does not force such large corank.

The remaining actual conormal is explicit: at a constant-corank stratum of the even block, with radical $J$ and primitive outputs $z_a$, its codimension is at least the dimension of the span of $a z_{a'}+a'z_a$ for $a,a'\in J$. A lower bound exceeding the moving-line cost on the required high-corank locus would finish this source-factor branch. It is not yet proved. The even-block refinement is stated for the power specialization, not for arbitrary full $H$.

## Principal multiplier

On a balanced odd base of dimension $3q-2$, let $b\ne0$ be a degree-$(q+1)$ cohomology class and let $\rho(b)$ be the rank of all degree-$(q-3)$ actual multipliers. The [penultimate-shadow theorem](20261025-penultimate-shadow-rank.md) proves

$$
\partial_{q-3}(\rho(b))\le(\rho(b)-q)(2q-2),
$$

where $\partial$ is the Kruskal–Katona lower-shadow function. The same actual penultimate cyclic space has a lower bound from exterior monomial shadows and an upper bound because its matrix space avoids all linear-shadow ranks at most $q$. This gives, for every odd $q\ge7$,

$$
\boxed{
\rho(b)\ge
\left\lceil\frac{\sqrt{8q^2+24q+1}-7}{2}\right\rceil
\ge q+2.
}
$$

Its leading growth is $\sqrt2\,q$, improving the previous $q+1$ bound. The note also supplies an exact paired-kernel conormal quotient for the required rank-stratum dimension estimate. No bound sufficient for ten multipliers is yet proved.

The [balanced quadratic-kernel theorem](20261025-balanced-quadratic-kernel.md) determines the entire polynomial kernel of universal vector multiplication on bottom cohomology. For $Q=E/(\gamma)$, $A=H_\gamma^q$, $B=H_\gamma^{q+1}$, and $S=\operatorname{Sym}(R^*)$,

$$
\mathscr M=\ker(S\otimes A\xrightarrow{x}S\otimes B)
$$

has the exact presentation

$$
S(-3)\otimes Q^{2q-3}
\xrightarrow{x}
S(-2)\otimes Q^{2q-2}
\longrightarrow\mathscr M\longrightarrow0.
$$

Its quadratic generator associated with $u$ is $[x\Gamma^{-1}(xu)]$, using the actual balanced inverse $\Gamma=\gamma:E^{q-1}\to E^{2q-1}$. The cohomological generator hyperplane misses exactly a residue-field quotient $\mathbb C(-2)$; the resulting extension is nonsplit. Thus the scalar exception is retained globally and disappears modulo cohomological generators after multiplication by any polynomial variable. An associated full-domain, gauge-invariant curvature tensor has rank exactly $\rho(b)$, including after projection to actual cohomology. Its constrained rank strata remain to be bounded.

## Even-seed primitive action

At the accepted even seed $N=3q+1$, let $a$ lie in the raw common middle radical, let $K_a=\operatorname{Ann}(a)^q$, and retain

$$
W_a=\{P\in E^q:\beta P\in aE^{q-1}\}\subseteq K_a.
$$

The [second-order closure](seed-radical-second-order-closure-20261025.md) and [saturation theorem](seed-radical-saturated-primitive-action-20261025.md) prove

$$
\boxed{(W_aK_a)\cap\beta E^q=\beta K_a.}
$$

Thus whenever the product of a division primitive with an actual annihilator is a boundary, every next primitive still annihilates $a$. The canonical derivative map from $K_a/\mathbb C\beta$ to middle cohomology modulo the common radical has an image simultaneously isotropic for every actual middle multiplier. Its kernel is exactly the set of $Q$ with $QW_a\subseteq\beta K_a$.

If this full derivative image vanishes, then $W_aK_a=\beta K_a$ and $W_a^2K_a=0$ literally in degree $N-1$. The same raw radical vector then persists along a nonempty open of the actual coefficient subspace $\beta+W_a$. If the image is nonzero, its actual alternating product tensor yields additional residual-corank constraints.

For a coefficient pencil $\beta+zP$, recursive equations $\beta Q_{j+1}=-PQ_j$ now define an exact partial endomorphism on $K_a/\langle\beta,P\rangle$. Successful steps stay in $K_a$ automatically. All obstructions remain in exterior degree $2q$, so exterior degree does not force termination. No common-radical vanishing or unconditional propagation follows yet.

## Next target

The universal module route has a concrete growing degree gap and a saturated quotient; its unresolved part begins with higher coefficient-degree syzygies of the actual middle pencil. The source route now excludes full fixed residual families and forces surviving line sources into much smaller, highly degenerate coefficient strata. These strata must be controlled with their coupled equations, not by replacing their row images with generic subspaces. On the column and seed sides, the new quadratic presentation and saturated primitive action retain the actual boundary information needed for a further rank theorem. The full all-$q$, all-$N$ RC objective remains active.
