# Hodge witness and constant critical-block continuation

Date: 2026-10-27. Author: Lacia research team.

The exact [Physics Atlas #39 proposition](../input/39-syk-r-charge-concentration.md) remains **neither proved nor refuted**. The objective still covers every odd $q\ge3$, every $N\ge q$, and the full complex coefficient spaces. This batch proves a same-family witness eliminating the entire forced linear branch for every odd $q\ge5$, and reduces the actual high odd critical Wick block's generic corank to at most five. It also strengthens the full endpoint exclusion and identifies the actual moving-kernel and quadratic-boundary constraints. No complete RC range is added. The results await independent review.

The [unit entry](../ENTRY.md) was reread in full. Work stayed in this unit, used no finite exterior instance, enumeration, or numerical rank certificate, and kept independent review to the requested minimum. The preceding state is the [almost-mirror continuation](continuation-20261027-mirror.md).

## Full forced branch

Put $q=2s+3\ge5$, $\dim W=6s+6$, $E=\Lambda W$, and $D=L^s$ for a fixed symplectic form $L$. The [Hodge coefficient theorem](20261027-hodge-coefficient-forced-injection.md) uses a compatible rotation splitting $W=X\oplus Y$, and the actual primitive coefficient spaces

$$
\alpha\in P^{s+1,s+1},\qquad
\beta=\beta_++\overline{\beta_+},\qquad
\beta_+\in P^{s+2,s+1}.
$$

There is one pair in this family satisfying the required compact reality conditions for which

$$
\boxed{
C_\alpha u-C_\beta w=0,
\quad (u,w)\in(E^{2s}/\mathbb CD)\oplus E^{2s-1}
\quad\Longrightarrow\quad u=w=0.
}
\tag{1}
$$

Here $C$ is the actual primitive multiplication factor, with $\alpha u\equiv L^{s-1}C_\alpha u\pmod D$, and likewise for $\beta w$. The same coefficients occur in every weight block.

For each nonnegative rotation weight, the coefficient and target slots are irreducible and the source is multiplicity-free. A three-slot matching of the Darboux generators proves that every source summand couples. The [central-weight estimate](20261027-central-weight-incidence-slope.md) bounds the actual rank-stratum slope by

$$
\theta_\ell<\frac{499}{525}<1
\qquad(s\ge1,\ 0\le\ell\le s).
\tag{2}
$$

Consequently one coefficient pair gives all adjacent-weight injections. Descending from the highest positive weight, and then from the lowest negative weight, removes every odd source; the middle even source is removed by the remaining block. The real form is Zariski dense, so this construction preserves the compact conjugation conditions rather than intersecting unrelated coefficient families.

For a forced linear source $u_h(\tau,v)=\tau u-vw$, the full pencil implies

$$
p=C_\alpha u-C_\beta w,
\qquad
\alpha\rho(\mathfrak{sp}(W))p
=\beta\rho(\mathfrak{sp}(W))p=0.
$$

The established compact-orbit positivity theorem gives $p=0$ for this same pair. Equation (1) then proves

$$
\boxed{\text{the entire full forced linear kernel vanishes.}}
\tag{3}
$$

The constant infinity kernel also vanishes. The [zero-primitive row sequence](20261027-zero-primitive-forced-row-sequence.md), with $\gamma=\beta+z\alpha$, therefore gives at this witness

$$
\boxed{
\operatorname{Ann}(\gamma)^{q-3}=0,
\qquad
D:H_\gamma^q\hookrightarrow H_\gamma^{2q-3}.
}
\tag{4}
$$

No prior balancedness assumption is needed for this consequence. Absence of forced kernels is a rank-open condition on a fixed source, so the witness also yields a nonempty open in the unrestricted coefficient space.

The remaining raw leading condition is different. For $p(v)=C_\alpha u_1(v)$ it is

$$
\alpha\rho_vp(v)=0\qquad(v\in W).
\tag{5}
$$

The same $v$ occurs in the operator and in its argument. Thus the constant Casimir argument does not apply coefficientwise. Even the stronger condition $\rho_vp(v)=0$ has the exact residual

$$
0\longrightarrow E^{q-4}\longrightarrow\mathcal L_\alpha
\longrightarrow\operatorname{Soc}(E/(D,\alpha))^{2q-5}
\longrightarrow0.
\tag{6}
$$

The existing reduction of arbitrary linear kernels to the forced family is proved for generic diagonal $\alpha$. The witness (1) uses the larger primitive weight-zero coefficient space. No intersection of those different-family conditions has been proved. Neither the upgrade of (5) nor the socle vanishing in (6) follows from (1). This is the precise remaining gap before raw linear-kernel vanishing.

## Full even factor and diagonal restriction

The independent derivation in the [full even primitive note](20261027-full-even-primitive-injection.md) recovers the full-source injection already contained in the earlier corank-two row theorem:

$$
C_\alpha:E^{2s}/\mathbb CL^s\hookrightarrow P_L^{2s+4}
\tag{7}
$$

for every $s\ge1$, already with $\alpha\in P_L^{2s+2}$. Its bad coefficient locus, both in that primitive space and in the full coefficient space, has codimension greater than

$$
\frac7{12}\operatorname{Cat}_{s+4}+1.
\tag{8}
$$

Highest-source coefficient slices supply the Catalan rank floor; Hermitian balancing gives a rank-stratum slope below $5/12$. For odd $q\ge9$, the margin absorbs the entire moving symplectic-form parameter space. Thus one full coefficient open makes (7) injective for **every symplectic $L$ simultaneously**. This does not assert that this open meets a specified diagonal family.

Several complementary results retain that diagonal restriction. The [primitive paired constant witness](20261027-primitive-paired-constant-witness.md) constructs one compact pair eliminating the full constant kernel. Its paired part is detected by the differences across every edge of a Johnson graph. The [extreme-weight theorem](20261027-fixed-diagonal-extreme-weight-peeling.md) eliminates the top and bottom odd-source weights for a fixed generic diagonal even coefficient, using a uniform coefficient-rank incidence estimate; it does not continue the peeling through mixed lower weights.

The [rotation-slice cutoff](20261027-rotation-slice-normal-incidence.md) retains compact odd weights $\pm1$ and detects the entire source with at most $2A+1$ singleton pairs. Its explicit slope condition includes $A=0$ for $s\ge3$, $A=1$ for $s\ge18$, and $A=\lfloor s/16\rfloor$ for $s\ge256$. In the full forced kernel, the conclusion is an injection into the complementary source quotient, so low components of an arbitrary surviving vector are not individually zero.

The [diagonal orbit cutoff](20261027-diagonal-orbit-singleton-cutoff.md) eliminates nonzero even singleton sectors with $s\le |I|\le2s+2$ from the diagonal orbit annihilator. The all-singleton sector of degree $2s+4$ remains there for degree reasons. The [Boolean coordinate-rank theorem](20261027-normal-boolean-coordinate-rank.md) gives one generic positive-weight configuration for which every subset of monomial columns has at least its rank-density fraction, uniformly at least $1/(8s)$. These statements preserve the remaining linked-source and same-coefficient cancellations; neither independently proves the raw reduction needed after (3).

## Constant high odd corank

For every odd $q\ge5$, the [constant-corank assembly](20261027-high-odd-constant-assembly.md) proves, on a nonempty open of the unrestricted actual two-form parameter space,

$$
\boxed{
\operatorname{corank}M_{q-2}(\beta)
\le4+\epsilon_q\le5,
\qquad\epsilon_q=\binom q3\bmod2.
}
\tag{9}
$$

This supersedes the preceding cubic estimate for that block. The construction begins at $\beta^0_{ij}=x_i y_j-x_j y_i$, with its complete known radical $\mathbb C\beta^0\oplus W_e\oplus W_s$. The [Cartan triangle identity](20261027-high-odd-cartan-triangle.md) and [mixed derivative identity](20261027-high-odd-mixed-derivative.md) give the full first variation, including the moving-Jacobian terms.

The [root-sector calculation](20261027-high-odd-root-zero-sector.md) makes every root and four-distinct opposite-weight sector nondegenerate. For the combined zero sector, the [full Cartan reduction](20261027-high-odd-full-zero-cartan.md) identifies its noncanonical part with

$$
\mathcal A=\{X\in\operatorname{Mat}_q:
X\mathbf1=X^{\mathsf T}\mathbf1=0,\ \operatorname{diag}X=0\}
\subset\mathfrak{sl}(\mathbf1^\perp),
$$

and its alternating form with a nonzero multiple of $\operatorname{tr}(\xi[X,Y])$. The [explicit centralizer witness](20261027-high-odd-zero-centralizer-witness.md) constructs a regular $\xi\in\mathcal A$ for which

$$
\mathcal A\cap\mathfrak z(\xi)=\mathbb C\xi.
\tag{10}
$$

It uses a rank-one perturbation of a diagonal matrix, a cyclic Vandermonde basis, and independent diagonal moments. Since $\mathcal A$ has codimension $q-1$ and the ambient centralizer has dimension $q-2$, (10) bounds the restricted corank by three. Adding the canonical line leaves at most four zero-weight dimensions. This argument bounds the restricted radical without identifying it with the centralizer intersection.

The remaining extreme-weight space has dimension $3\binom q3$. The [extreme matching theorem](20261027-high-odd-extreme-weight-matching.md) first leaves one line per triple, then couples those lines by independently controlled Johnson-graph edges. A uniform matching leaves at most $\epsilon_q$ dimensions. The direction has the form $\eta^0+s\eta^1+s^2u\eta^2$; its leading residual matrix is $s^2(uF_{\eta^2}+Q)$ with the Schur correction $Q$ retained. The matching minor has nonzero leading coefficient in $u$. A final Schur argument transfers that rank to the full actual block, proving (9).

The independent [root Schur lift](20261027-high-odd-root-schur-lift.md) and its [linear assembly](20261027-high-odd-linear-assembly.md) give the intermediate bound $(q+7)/2$. Their exact quadratic correction remains recorded, although (9) is stronger.

The total forced Wick floor is $F_q=q+1-2^{c(q)}$, where $c(q)$ counts adjacent binary ones. This particular block has forced minimum $2-\epsilon_q$. **If every other block attained its forced minimum**, equation (9) would give

$$
\operatorname{corank}C\le F_q+2+2\epsilon_q\le q+3.
\tag{11}
$$

For every odd $q\ge13$, this fits the required allowance $q+\lfloor\sqrt{q-4}\rfloor$. The hypothesis about the other blocks is unproved: $M_1$, $M_2$, and the remaining unclosed blocks retain separate rank problems. Equation (9) does not establish a full critical seed.

## Full endpoint complexity

For the endpoint parameter $p=2m+1$, the [higher-test commutator theorem](symplectic-higher-test-commutator-height.md) extends the quadratic test sector to

$$
Y_s=L^{m-s}\Lambda^{2s}H,
\qquad\dim H=6m+4.
$$

It proves a uniform mixed commutator rank floor, and a complete-intersection criterion for the actual scalar equations on one coefficient. Quartic tests work for every $p\ge13$. When the criterion holds, the **full** Schur radical meets $Y_s$ only in the forced line; the equations are not restricted to the radical of a projected block.

The [border-rank theorem](symplectic-radical-border-rank-growth.md) combines this with the contraction flattening bound

$$
\operatorname{rank}\bigl(\Lambda^mH^*\xrightarrow{\ a\ }\Lambda^mH\bigr)
\ge\binom{2s}{s}\binom{6m+4-4s}{m-s}
\qquad(0\ne a\in Y_s).
\tag{12}
$$

Choosing $s=\lfloor m/8\rfloor$ proves that, for sufficiently large $m$, generic actual coefficients have no nonzero full-radical symbol of exterior border rank at most $2^m$. Explicit finite expressions and sufficient scalar inequalities are retained in the proof. This is an exponential complexity exclusion, not a bound on the full radical's dimension.

A complementary [common-odd-factor calculation](symplectic-odd-common-factor-commutator.md) gives exact commutator rank $4m+6=2p+4$ for $a=E_Ge_1$, $b=E_Ge_2$, $|G|=2m-1$, and identifies the generated irreducible operator component. These symbols do not commute. Their decomposable family is already excluded from the actual full radical in the established range; the example supplies no counterexample to the desired endpoint bound.

## Moving primitive and raw boundary

In balanced dimension $3q-2$, retain the actual small kernel $J$, its relation module $K$, and its canonical primitive curvature $\Theta:K\to\operatorname{Ann}\gamma$. The [compatible tangent theorem](20261027-compatible-curvature-and-moving-column-tangent.md) identifies the full primitive-motion space as

$$
\mathcal C_J\cong\operatorname{Hom}_E(K,\operatorname{Ann}\gamma)_1.
$$

For a moving kernel tangent $h:J\to E^{q-3}/J$, every relevant relation $w$ obeys the exact equation

$$
\boxed{
\operatorname{top}(\xi\Theta(w))+\langle h,\nu_b(w)\rangle=0,
}
\tag{13}
$$

where $\nu_b(w)$ is the actual projected relation image. The actual cycle condition adds at most $\operatorname{codim}J$ linear obstructions. The [motion and absorption note](20261027-kernel-motion-and-curvature-absorption.md) bounds the direct kernel-motion cost on nonlinear relation generators polynomially, but proves that independent curvature motion absorbs every coefficient direction. Flatness of the ideal tail alone also permits exponentially many kernel directions. Thus cross-generator compatibility in (13) must be retained to obtain the projected $9\rho$ estimate.

The [quadratic-curvature identification](20261027-quadratic-curvature-and-raw-generator-quotient.md) gives the exact bridge to boundary absorption:

$$
\boxed{
\left[P_2/(P_2\cap S_1M_1)\right]^*
\cong\operatorname{im}\Theta_1.
}
\tag{14}
$$

Here $P$ is the actual raw boundary module, $M_1$ is the full degree-one colon space, and the scalar quadratic direction is retained. A quadratic source is absorbed into linear boundary generation exactly when it annihilates this curvature image.

For odd $q\ge19$ and multiplier rank $r\le q^2-9$, the [low-rank absorption incidence](actual-raw-boundary-low-rank-incidence-20261027.md) shows that nonzero absorption forces an affine family of dimension at least $2q-1$ of relations using at most three colon vectors. Their projected quadrics are nonzero and determine those relation tensors uniquely. The actual coefficient and primitive inverse remain in the relation equation. No upper bound excluding that incidence has yet been proved.

## Secondary correction and curvature

For odd $q=2p+5\ge29$, the [linear-annihilator theorem](primitive-correction-linear-annihilator-bound.md) proves, on its stated generic opens,

$$
\dim(\mathcal D_1\cap W\rho)\le p-1
\qquad(0\ne\rho\text{ in the actual radical}).
\tag{15}
$$

In particular, a one-dimensional radical has correction dimension at most $(q-7)/2$. A single boundary repair works on the entire annihilator subspace, and a free coefficient direction gives the required uniform incidence estimate. The collective bound for a growing radical remains insufficient.

The [stationary source pencil](stationary-fiber-source-pencil.md) characterizes the full correction dimension exactly as

$$
\boxed{
\delta_1=\dim F_R-\max_{\Phi\in T_R}\operatorname{rank}L_\Phi,
\qquad \eta L_\Phi(z)=\Phi z.
}
\tag{16}
$$

Thus one injective stationary witness would remove the correction, even outside the ambient middle-isomorphism open. The same note proves literal correction invariance under $\eta\mapsto\eta+H\tau$. The possibility that the stationary direction space is only $\mathbb CH$ remains unresolved.

The [varying-symplectic curvature theorem](varying-symplectic-secondary-curvature.md) fixes the actual odd coefficient and varies $L$. For the remaining secondary radical $K_L$ and its intrinsic derivative $\phi_M:K_L\to C/K_L$,

$$
L^{p-1}de=0,
\qquad L^{p-2}de\in L^{n-4}P_L^4,
$$

$$
\overline B_L(\phi_Nd,\phi_Me)+\overline B_L(\phi_Md,\phi_Ne)
=p(p-1)\int L^{p-2}MNde.
\tag{17}
$$

The remaining second variation is therefore exactly a primitive four-form component. A precise same-coefficient definiteness condition would make the derivative vanish, force a locally constant kernel, and then eliminate that kernel by the established cohomological multiplier bound. Compact conjugation changes the odd coefficient, so it does not automatically provide that condition. The off-center string multiplicity isolated in the preceding batch remains open.

## Moment-plane obstruction

The [moment-power normal-kernel theorem](20261027-moment-power-normal-kernel.md) resolves a proposed independent-power specialization negatively at first order. In the Boolean algebra on $3p$ variables, let $A^{[2]}$ have the squared weights of $A$, and set $d=\lfloor(p-2)/2\rfloor$. For every $D\in\langle A,A^{[2]}\rangle$, the actual first normal map obeys

$$
\boxed{A^{p-2-d}T_d\subseteq\ker N_D,
\qquad\dim\ker N_D\ge\binom{3p}{d}.}
\tag{18}
$$

The same subspace is killed by every binary degree-$p$ coefficient in that moment plane. The proof retains both dual annihilator conditions, and handles the even filtration boundary through a primitive residual pairing. The choice $L,A,A^{[2]}$ is genuinely independent for distinct weights, so mere independence of three two-forms does not give first-normal injection. Higher-order pencil injection and a second power outside this moment plane remain possible.

## Remaining target

The most direct next target after (3) is the raw linear infinity condition on the primitive Hodge family, including its actual socle quotient. The high odd block estimate (9) is already within a constant of its parity floor; the critical route now needs the other actual Wick blocks. The endpoint route needs control of high-complexity symbol strata beyond the exponential exclusion. The balanced route needs the dimension of the compatible projected relation image in (13), while the secondary route needs either the final same-coefficient pairing or an injective stationary witness in (16).

All these targets retain the original coefficients and quotients. The forced-branch witness, the individual critical-block bound, and the excluded endpoint strata do not settle the full universal RC proposition.
