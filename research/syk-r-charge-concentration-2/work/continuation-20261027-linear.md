# Joint generator and linear kernel continuation

Date: 2026-10-27. Author: Lacia research team.

The exact [Physics Atlas #39 proposition](../input/39-syk-r-charge-concentration.md) remains **neither proved nor refuted**. Its quantifiers over every odd $q\ge3$, every $N\ge q$, and the full complex coefficient spaces are unchanged. This batch closes the final fixed-column generator quotient for every odd $q\ge5$, and separately proves generic reduced degree-one polynomial-kernel vanishing for every odd $q\ge23$. It also strengthens actual curvature, saturation, endpoint, secondary, and critical-block constraints. No complete RC range is added. The new results await independent review.

The [unit entry](../ENTRY.md) was reread in full. The work used general arguments, with no finite exterior instance, enumeration, or numerical rank certificate, and kept independent review to the requested minimum. The preceding state is the [strong-symbol and collective-rank continuation](continuation-20261027-symbol.md).

## Final column generator

Put $q=2s+3\ge5$, $\dim W=6s+6$, $E=\Lambda W$, $D=L^s$ for a fixed symplectic form $L$, and write the actual coefficient on $R=W\oplus\mathbb Cz$ as

$$
\gamma=\beta+z\alpha,\qquad
\alpha\in E_{2s+2},\quad\beta\in E_{2s+3}.
\tag{1}
$$

The [joint strong-symbol theorem](20261027-joint-strong-symbol-socle.md) proves, on a nonempty open in this full actual coefficient pair space,

$$
\boxed{
\operatorname{Soc}\bigl(E/(D,\alpha,\beta)\bigr)_{4s+1}=0
\qquad(s\ge1).
}
\tag{2}
$$

More precisely, with $F=E/(D)$, every solution of

$$
vt=\alpha u(v)+\beta w(v)\quad\text{in }F_{4s+2}
\tag{3}
$$

with linear $u:W\to F_{2s}$, $w:W\to E_{2s-1}$ and constant $t\in F_{4s+1}$ has the form

$$
u(v)=va\pmod D,\qquad w(v)=vb,\qquad
t=\alpha a-\beta b.
\tag{4}
$$

The new input is the full deleted coefficient space. After quotienting by a vector and separating its symplectic partner, the actual top multiplication map has four independent coefficient slots and source

$$
(\Lambda^{2s}V/\mathbb CL_V^s)
\oplus\Lambda^{2s-1}V\oplus\Lambda^{2s-1}V
\oplus\Lambda^{2s-2}V
\longrightarrow P_V^{2s+3},\qquad \dim V=6s+4.
\tag{5}
$$

All effective Lefschetz levels of the coefficient quotients are retained. Their actual nonzero primitive couplings have triangular support, permitting invariant metric balancing. The [uniform Gram bound](20261027-joint-deleted-gram-bound.md) is $\theta_s<10/11<1$ for every $s\ge1$, so the actual tensor incidence proves generic injection of (5). Fixed-vector divisibility, a finite polynomial interpolation set, and vector-Koszul exactness give (4). Restricting the coefficient slots to their highest primitive summands would lose this argument.

The [compatible quadratic bridge](20261027-joint-socle-generator-injection.md) then proves the canonical injection

$$
G_D^*\hookrightarrow
\operatorname{Soc}\bigl(E/(D,\alpha,\beta)\bigr)_{4s+1},
\qquad
G_D=
\frac{H_\gamma^{q+2}}
{R\ker(D:H_\gamma^{q+1}\to H_\gamma^{2q-2})}.
\tag{6}
$$

The bridge retains both compatibility equations of the actual quadratic kernel. Its leading source is $v\lambda(v)$; the second compatibility gives (3). Vanishing of the resulting socle class reduces the quadratic source to $\tau$ times the already controlled forced linear family. Thus the established full forced-kernel theorem proves injectivity in (6). No arbitrary linear-kernel vanishing is needed for this step.

The nonempty full coefficient opens in (2), joint primitive injection, full forced vanishing, balancedness, and column surjectivity intersect. Consequently

$$
\boxed{G_D=0\qquad\text{for every odd }q\ge5.}
\tag{7}
$$

Writing $K_0=\ker(D|_{H_\gamma^{q+1}})$ and $\mathcal N_D=\operatorname{Ann}_{H_\gamma}(D)$, the balanced generation theorem gives

$$
\boxed{\mathcal N_D=\Lambda R\cdot K_0.}
\tag{8}
$$

The [level quotient and nonlinear-strand theorem](20261027-level-column-quotient-and-nonlinear-strand.md) gives the precise module consequence. The dual quotient $Q_D=H_\gamma/DH_\gamma$ is level with sole socle degree $2q-3$, while $H_\gamma/\mathcal N_D$ is a linearly presented two-layer module with pieces $A=H_\gamma^q$ and $A^*$. Nevertheless $\mathcal N_D$ itself has at least $\dim A+1$ minimal quadratic first relations in degree $q+3$, and an entire compulsory nonlinear Tor strand inherited from the balanced universal-vector kernel.

Thus (8) removes the final generator layer without making its module linearly presented. The remaining actual target is $Z_{D,b}=(Q_D)^{2q-3}/\pi(J_bC_b)$, with the paired multiplier kernels of the same $b$. The estimate $\dim Z_{D,b}\le9\rho(b)$, or a corresponding bound on its projective rank stratum, is still unproved.

## Arbitrary linear kernel

The [primitive Hodge raw reduction](20261027-primitive-hodge-raw-infinity-reduction.md) extends the earlier high-singleton elimination to the same primitive Hodge even-coefficient family used by the forced witness. Every raw infinity solution modulo the forced vector-Koszul family is supported on total rotation weights $\pm1,\pm3$. Its actual cubic residual image has dimension at most an explicit $B_s$ satisfying

$$
B_s<2(3s+3)^4\left(\frac{27}{4}\right)^{s+1}.
\tag{9}
$$

This extension uses a primitive completion of all four local coefficient components, so the earlier three-image argument still applies inside the required coefficient family. The single-coefficient strong-symbol theorem already kills the zero-residual part for $s\ge3$.

For a full linear kernel $u(\tau,v)=\tau u_0+u_1(v)$ of the actual homogeneous matrix

$$
T_{\tau,v}=(\tau\beta-v\alpha)M(\tau\beta-v\alpha),
\qquad
M=(D:E_{2s+3}\xrightarrow{\sim}E_{4s+3})^{-1},
\tag{10}
$$

the [mixed-row calculation](20261027-unrestricted-odd-linear-kernel-vanishing.md) gives the exact necessary equation

$$
\beta Q_{u_1}(v)=0,
\qquad Q_{u_1}(v)=\rho_v C_\alpha u_1(v).
\tag{11}
$$

Wedging the mixed equation with $v$ eliminates its constant source and its outer-$v$ term. Equation (11) therefore uses the same unrestricted odd coefficient as the original matrix, with no independent coefficient substitution.

The [full cubic residual theorem](20261027-full-cubic-residual-rank.md) proves the exact uniform minimum, over all nonzero cubic residuals of this form,

$$
\operatorname{rank}(\beta\mapsto\beta Q)\ge r_s,
\qquad
r_s=\binom{4s+2}{2s+3}
+(2s+4)\binom{4s+2}{2s+2}
-\binom{2s+4}{3}.
\tag{12}
$$

The residual representation is an irreducible symplectic hook. A highest-vector calculation retains its full tangent orbit and gives (12); a uniform binomial comparison proves $r_s>B_s$ for every $s\ge10$. Projective incidence on the actual residual image then makes (11) force $Q=0$ for generic unrestricted $\beta$.

The forced-good condition is a fixed-source rank open. Its projection to the even coefficient family has nonempty fibers on a nonempty open, so the incidence-good and forced-good odd fibers meet for one actual even coefficient. This gives

$$
\boxed{
\ker\bigl(T:(\mathbb C\tau\oplus W^*)\otimes
(E_{2s}/\mathbb CD)\to\text{cubic output}\bigr)=0
\qquad(q\ge23\text{ odd})
}
\tag{13}
$$

on a nonempty full coefficient open. The cutoff is sufficient, not optimized. Higher arbitrary polynomial kernels remain uncontrolled; the compatible quadratic space is separately eliminated by (7).

The [deleted Hodge radical calculation](20261027-raw-deletion-hodge-radical.md) explains why the raw-to-strong implication cannot simply be proved pointwise: the relevant actual deleted image has a symplectic radical of dimension at least $\binom{3s+2}{s}^2-1$ for $s\ge3$. The successful proof uses the global polynomial compatibility and the mixed odd coefficient.

## Curvature and saturation

The [degree-$q$ factor theorem](20261027-degree-q-two-factor-bound.md) proves, for generic balanced $\gamma$ and every odd $q\ge7$,

$$
\boxed{\dim\operatorname{Ann}_R(a)\le2
\qquad(0\ne a\in H_\gamma^q).}
\tag{14}
$$

The upper bound is uniform over the classes and uses actual three-plane quotients. Two-factor classes exist for every balanced coefficient, by the determinant section on the two-plane Grassmannian, so this bound is sharp.

For the full curvature $V_b$ of a nonzero actual column class $[b]\in H_\gamma^{q+1}$, let $e$ be the generic rank of its raw factor module $\mathcal P_b$. The [factor-fiber theorem](20261027-curvature-span-from-factor-fiber.md) applies (14) to one actual rational factor map and gives

$$
\boxed{
\dim\operatorname{im}(V_b\to H_\gamma^q)
\ge3q+e-4\ge3q-3.
}
\tag{15}
$$

The generic raw factor rank $e$ need not equal the multiplier rank $\rho(b)$. This is a quantitative lower bound for the full cohomological curvature; it does not prove its survival on the mixed relation kernel controlling admissible coefficient motion.

The [linear saturation theorem](20261027-linear-saturation-socle-and-rational-lift.md) identifies the entire quotient $M/P$ with polynomial vector cohomology of the literal common annihilator

$$
\mathcal C_{\rm lit}=\operatorname{Ann}(\gamma)\cap\operatorname{Ann}(b).
$$

In particular, its fraction-field saturation piece $N_1$ is the degree-two polynomial torsion of that cohomology, rather than only torsion at the polynomial vertex. Equivalently, it is a specified socle class in the actual two-generator presentation which becomes a vector boundary for general $x$. A nonzero class has a rational lift with denominator degree at most twice the actual generic factor rank; a linear polynomial lift is impossible.

The [reflexive extension theorem](actual-linear-saturation-reflexive-extension-20261027.md) further gives, in the established range $u=\dim N_1\le q-4$,

$$
0\longrightarrow S(-1)^u\longrightarrow N\longrightarrow\mathcal Q\longrightarrow0,
\qquad\mathcal Q\text{ reflexive}.
\tag{16}
$$

The extension supplies $u$ independent nonzero extension classes, and the generic factor rank is at least $u+2$. These are exact requirements on a possible saturation defect, not its vanishing. They remain distinct from the fixed-column generator quotient (7).

The [fixed-column torsion bridge](actual-fixed-column-low-kernel-and-restricted-torsion-20261027.md) uses the new generator theorem directly. For $b\in K_0$, the actual first-colon space injects into degree two of the cokernel of the restricted pencil $L_D(x)=Dx$ on $C_b=\ker(b:A\to bA)$, and $N_1$ maps into its full polynomial torsion. Thus a degree-two torsion-vanishing theorem for this actual restricted cokernel would eliminate linear saturation. The unrestricted pencil's absent degree-one kernel does not establish that torsion vanishing.

The same note proves exact polynomial-degree transfer in every degree. The vector kernel on $K_0$ vanishes in polynomial degrees zero, one, and two. Its degree-three piece is exactly the compatible raw cubic quotient $\mathcal Z_3/(\tau D S_2)$, equivalently $\mathcal T_{D,2}/(\mathscr K_\gamma)_2$. The scalar extension in the balanced quadratic kernel is retained. This next obstruction is not removed by the raw degree-one theorem (13).

## Endpoint incidence

For the full endpoint radical, the [coupled incidence bound](symplectic-coupled-commutator-incidence.md) combines the actual scalar equations with the commutator-kernel condition. If $\kappa$ is the rank of the actual commutator and $T_s,R_s$ are the established higher-test constants, the coefficient codimension is at least

$$
F_s(\kappa)=\kappa+\min\{T_s,\max(R_s-\kappa,0)\}.
\tag{17}
$$

The commutator projection from the two-plane Grassmannian is finite, by the exact centralizer theorem. Hence actual plane-stratum dimensions equal those of their commutator images. If every remaining stratum has dimension at most $F_s(\kappa)+1$ for an applicable test level, full generic corank is at most three. That global dimension estimate remains open.

The [quadratic-plane height theorem](symplectic-quadratic-plane-height-lower-bound.md) supplies a genuine uniform lower bound

$$
\operatorname{height}Z_a\ge\binom{4m+1}{2m}
\tag{18}
$$

for the full equations of the previously identified quadratic-plane symbol. Its exact rank-stratum formula and support exclusions delimit components that could attain the known upper bound. Neither equation independence nor this lower bound proves the required height for all symbol strata.

## Secondary correction

The [higher correction theorem](higher-source-correction-module.md) works with the actual secondary map $S_\eta=\eta H^{-1}\eta$, kernel $K$, and outputs $d_c=H^{-1}\eta c$, for odd $q\ge29$ on the established opens. Exactly repaired corrections form an exterior ideal $\Delta$ satisfying

$$
\boxed{K\Delta=H\Delta=\eta\Delta=0,}
\qquad d(K)\Delta=\Delta^2=0
\tag{19}
$$

on the full generic pair open for the latter two identities. The exact repair retains the literal source relation $\sum a_ic_i=Hb$. Starting at source shift three, the larger primitive output intersection has an additional source-cohomology defect, and its product with $K$ need not vanish.

At the terminal degree,

$$
\Delta_q=\operatorname{span}_{\theta\in E^q}
(\partial_\theta S_\eta)K.
\tag{20}
$$

It is the evaluated differential image of the actual kernel map $\eta\mapsto K_\eta$. The known common coefficient kernel is $HW$. Thus generic vanishing of (20) is equivalent to secondary minimality $K=HW$. Conversely, any extra source forces

$$
\dim\Delta_q\ge\binom{q+5}{4},\qquad
\operatorname{rank}d(\eta\mapsto K_\eta)\ge\binom{q+5}{4}.
\tag{21}
$$

These bounds exclude small kernel motion, but there is no upper bound contradicting them. Quotienting all output boundaries would erase the entire terminal obstruction.

The [mixed-curvature calculation](secondary-mixed-curvature-source-product.md) identifies the gauge/arbitrary-coefficient component with the source product

$$
K^2/(HW\cdot K).
\tag{22}
$$

Second section repairs cancel only after the full differentiated equations are used. The quotient (22) vanishes automatically if the extra source space has dimension one, so this component alone cannot remove the last possible source.

Two same-coefficient constructions clarify the positivity gap. [Exact kernel curves](secondary-actual-derivative-edge.md) have nonzero isotropic derivatives modulo the radical and realize both signs in their edge component. The [normal-ordering construction](secondary-normal-ordering-factor-obstruction.md) can simultaneously make the corresponding Hermitian normal-ordered operator invertible on all specified central occupation sectors. These coefficients have a common real linear factor and fail the ordinary lower gap. They show that an eventual positivity argument must use that gap and an actual identity connecting the operator to the exterior cohomological pairing; they do not refute such an argument on the generic open.

## Critical and paired coefficient

For the critical split core, the [distinct-core theorem](20261027-distinct-core-divisibility-vanishing.md) proves

$$
\bigcap_i\omega_i\Lambda^{d-2}B=0
\qquad(d\le q-2)
\tag{23}
$$

on a nonempty simultaneous core open. The [second Wick common-kernel theorem](20261027-second-wick-universal-row-kernel.md) consequently gives $\bigcap_v\ker S_2(K,v)=0$ for the actual full free-row family. This is a common-kernel statement; individual Schur corank remains open. For the first block, (23) removes all nonzero-singleton sectors, leaving its top Boolean intersection.

The [first Wick spectral theorem](20261027-first-wick-spectral-commutator.md) gives

$$
\det(zI-L_\omega^{-1}L_a)
=\left(\frac{\operatorname{Pf}(z\omega-a)}{\operatorname{Pf}\omega}\right)^{\mathrm{Cat}_q}.
\tag{24}
$$

There are $q$ generic eigenvalues, each of Catalan multiplicity. The actual Schur form becomes a correlated block commutator, whose low-corank property does not follow from distinct eigenvalues.

For primitive paired coefficients, [deleting one variable](20261027-primitive-deletion-square-map.md) makes the critical map an exact direct sum. The smaller block is generically injective. The remaining square block is the derivative of

$$
h\longmapsto h^2:
P_p\bigl(\mathbb C[z_1,\ldots,z_{3p-1}]/(z_i^2)\bigr)
\longrightarrow
\bigl(\mathbb C[z_1,\ldots,z_{3p-1}]/(z_i^2)\bigr)_{2p}.
\tag{25}
$$

Dominance of (25) is unproved. Separately, the [exact bottom normal rank](20261027-normal-coefficient-rank-stratum.md) is

$$
\binom{3p}{p-2}+\frac{\binom{3p}{p}}{2p+1}-3p+3,
\tag{26}
$$

strictly larger than the full normal-source dimension for $p\ge3$. A generic unrestricted coefficient therefore has no kernel source in the resulting open source stratum. The remaining lower-rank source locus is proper but not excluded; the result does not imply injection for a single power or a prescribed primitive subfamily.

## Remaining target

The fixed-column generator obstruction is now removed by (7), independently of the stronger arbitrary linear-kernel theorem (13). The balanced route must still control the actual projected product or curvature under simultaneous coefficient and kernel motion; single-degree generation is not that estimate. The endpoint route has the coupled codimension criterion (17) and lacks the global rank-stratum bound. The secondary route has the exact correction ideal and terminal kernel-motion criterion but lacks vanishing or the final off-center pairing. The critical route still needs individual low Schur corank.

The next work should exploit the removed generator layer in the actual product and resolution, while retaining these distinct alternatives. None of the remaining statements can be replaced by an arbitrary matrix rank calculation, a zero common radical, or a special coefficient outside the required generic open. The universal RC proposition remains the active objective.
