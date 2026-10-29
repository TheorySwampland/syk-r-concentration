# Corrected higher compatibility of the mixed coefficient class

Date: 2026-10-28. Status: the all-order commuting-minor identities, their explicit eta homotopies, and the corrected formal normal obstruction below are proved. They permit nonzero individual mixed Ext classes. No vanishing of those classes, generic normal rank theorem, or full second-compound conclusion is asserted.

The unit [entry](../ENTRY.md) was reread in full. The frozen [mixed ideal obstruction](pfaffian-mixed-prolongation.md) and [rank-two operations](pfaffian-rank-two-star.md) are inputs. This note studies their higher compatibility and corrected lifts, rather than replacing the obstruction by a scalar-label test. All polynomial degrees and all eta primitives remain present.

## Actual coefficient complex

Let $q=2h+1\ge7$, $\dim W=2q+3$, $M=H_\eta(W)$ for full generic eta, and let P be the ring of every independent actual two-form-entry coefficient. Use the matrix convention

$$
Q(\Omega)a=\Omega a\Omega.
$$

For a polynomial source kernel of coefficient degree m and physical degree $q-1$, choose its actual representatives

$$
\eta a=0,\qquad Qa=\eta\Gamma,
\qquad\deg_W\Gamma=3.
\tag{1}
$$

The cubic repair is unique. A constant scalar alternating carrier matrix L defines

$$
P_La=La\Omega+\Omega aL,
\qquad
\partial_{L\beta}Q=\beta P_L.
$$

Write $\mathcal C_2=\operatorname{coker}Q$, graded by actual target degree. The frozen mixed class is

$$
z_L=[P_La]\in\operatorname{Ann}_{\mathcal C_2}(\Lambda^2W)^{q+1}.
\tag{2}
$$

It can be nonzero even though every two-form multiple has the explicit differentiated lift. We do not impose $z_L=0$ as a prerequisite for the following identities.

## The first corrected curvature

For two actual labels beta and gamma put

$$
K_L=\beta\partial_{L\gamma}-\gamma\partial_{L\beta},
\qquad H_L=K_La.
$$

The operator K commutes with Q and also fixes $P_M$ for every carrier M. Hence it acts on the actual cokernel and

$$
K_M z_L=[P_LH_M].
$$

Define the mixed-minor derivative

$$
\Delta_{L,M}
=\partial_{L\beta}\partial_{M\gamma}
-\partial_{L\gamma}\partial_{M\beta}.
$$

The exact rank-two identity is

$$
Q\Delta_{L,M}a
=\eta\Delta_{L,M}\Gamma-P_LH_M+P_MH_L.
\tag{3}
$$

Consequently the mixed classes satisfy the genuine integrability equation

$$
\boxed{K_Mz_L-K_Lz_M=0\quad\text{in }\mathcal C_2^{q+3}.}
\tag{4}
$$

Equation (3) is its explicit correction at the chain level: the curvature has Q-preimage $-\Delta_{L,M}a$, together with the cubic eta repair $\Delta_{L,M}\Gamma$. Neither individual class in (2) has been set to zero.

The sources $H_L$ have physical degree $q+1$ and explicit degree-five eta repairs. The first exterior-relation defects from the companion note have physical degree q and degree-four repairs. Equation (3) keeps these shifts separate from the physical-degree-$(q-1)$ corrected preimage.

## Determinantal compatibility in every derivative order

Choose r carrier directions $L_1,\ldots,L_r$ and r actual two-form labels $\beta_1,\ldots,\beta_r$. All coefficient derivatives commute. Define the pure derivative minor

$$
\Delta^{(r)}_{\mathbf L;\boldsymbol\beta}
=\det\bigl(\partial_{L_i\beta_j}\bigr)_{1\le i,j\le r}.
\tag{5}
$$

For any list of $r-1$ carrier directions define the multiplier minor

$$
\mathscr K^{(r-1)}_{\mathbf L';\boldsymbol\beta}
=\det\begin{pmatrix}
\beta_1&\cdots&\beta_r\\
\partial_{L'_1\beta_1}&\cdots&\partial_{L'_1\beta_r}\\
\vdots&&\vdots\\
\partial_{L'_{r-1}\beta_1}&\cdots&\partial_{L'_{r-1}\beta_r}
\end{pmatrix}.
\tag{6}
$$

The first row means actual even exterior multiplication. For $r=1$ this is just multiplication by $\beta_1$, and for $r=2$ it is the operator K above.

These operators obey the exact identities

$$
\boxed{[\mathscr K^{(r-1)},Q]=0,
\qquad [\mathscr K^{(r-1)},P_L]=0,}
\tag{7}
$$

and

$$
\boxed{
[\Delta^{(r)},Q]
=\sum_{i=1}^r(-1)^{i-1}P_{L_i}
\mathscr K^{(r-1)}_{\mathbf L_{\widehat i};\boldsymbol\beta}.}
\tag{8}
$$

To verify them, expand the determinants and apply the product rule. A first derivative of Q replaces its derivative-row entry by the corresponding label times $P_L$. For (7), this duplicates the multiplier row and cancels. Terms with two derivatives on Q cancel by swapping their label columns, because the product of the two actual labels commutes. There are no higher Q derivatives. The surviving first-derivative terms in the pure minor give (8) by expansion along the replaced row. The same row-duplication argument proves the second identity in (7), since $P_L$ is linear in Omega.

Every multiplier minor therefore creates an actual raised-degree kernel:

$$
Q\bigl(\mathscr K^{(r-1)}a\bigr)
=\eta\mathscr K^{(r-1)}\Gamma.
\tag{9}
$$

Its coefficient degree is $m-r+1$, source physical degree is $q+1$, and repair degree is five. In particular, increasing the derivative order in this determinantal operation does not repeatedly raise the physical degree: there is only one multiplier row.

Applying (8) to (1) gives

$$
\boxed{
Q\Delta^{(r)}a
=\eta\Delta^{(r)}\Gamma
-\sum_{i=1}^r(-1)^{i-1}P_{L_i}
\mathscr K^{(r-1)}_{\mathbf L_{\widehat i};\boldsymbol\beta}a.}
\tag{10}
$$

Modulo the actual Q image, this is the all-order compatibility

$$
\boxed{
\sum_{i=1}^r(-1)^{i-1}
\mathscr K^{(r-1)}_{\mathbf L_{\widehat i};\boldsymbol\beta}
z_{L_i}=0
\quad\text{in }\mathcal C_2^{q+3}.}
\tag{11}
$$

At r one it is the annihilator condition in (2); at r two it is (4). The pure minor $\Delta^{(r)}a$ has the original physical degree $q-1$ and coefficient degree $m-r$, but (10) shows why it is not an uncorrected lower-degree kernel. For star carrier directions it lowers the last carrier weight by r; the explicit forcing consists of the actual kernels (9).

If m is the first nonzero coefficient degree for a physical-degree-$(q-1)$ kernel, the lower-degree Q-preimage in (10), when prescribed by its forcing, is unique. This does not force that preimage to vanish: its equation is inhomogeneous. Minimal coefficient degree removes the ambiguity by a lower-degree kernel, not the forcing itself.

## Higher first-exterior relations with one physical-degree shift

There is an odd counterpart that stays in the dual physical degree q at every derivative order. Fix $w\in W$, carrier directions $L_1,\ldots,L_r$, and vectors $v_0,\ldots,v_r\in W$. Define the permanent operator

$$
\mathscr R^{(r)}_{\mathbf L;w;\mathbf v}
=\operatorname{perm}\begin{pmatrix}
v_0&\cdots&v_r\\
\partial_{L_1(w\wedge v_0)}&\cdots&\partial_{L_1(w\wedge v_r)}\\
\vdots&&\vdots\\
\partial_{L_r(w\wedge v_0)}&\cdots&\partial_{L_r(w\wedge v_r)}
\end{pmatrix}.
\tag{11a}
$$

The first row is actual odd exterior multiplication, and the sum has no determinant signs. Carrier rows may repeat. In the commutator with Q, a term with one derivative on Q cancels with the term exchanging its column with the multiplier column, because

$$
v_i\wedge w\wedge v_j+v_j\wedge w\wedge v_i=0.
$$

Terms with two derivatives on Q vanish because both actual two-form labels contain w. Hence $[\mathscr R^{(r)},Q]=0$. This operator anticommutes with eta multiplication and gives

$$
\boxed{
Q\mathscr R^{(r)}a
=-\eta\mathscr R^{(r)}\Gamma.}
\tag{11b}
$$

Its source has coefficient degree $m-r$ and physical degree q, with an explicit quartic eta repair. Unlike an iterated product of first relation operators, (11a) uses only one exterior multiplier, independently of r.

For $q\ge9$, a universal coefficient-constant second-compound kernel in physical degree q is zero in eta cohomology. Indeed, setting only one carrier edge nonzero forces $\beta^2c_{ij}=0$ for every actual beta. Squares span $\Lambda^4W$. The inherited socle range through $3h$ gives joint four-form separation in degree q because $q+3\le3h$ when $h\ge4$. Thus every component $c_{ij}$ is zero in M.

Apply this at $r=m$. The resulting cohomological zero is actually literal:

$$
\boxed{\mathscr R^{(m)}_{\mathbf L;w;\mathbf v}a=0
\text{ in actual exterior representatives}\qquad(q\ge9).}
\tag{11c}
$$

To see this, its only possible incoming eta primitive has degree zero. On the diagonal $v_0=\cdots=v_m=v$, the permanent is $(m+1)!$ times v wedged with the indicated m-fold derivative of a. Wedging once more by v kills it literally. Injectivity of eta on W therefore kills the scalar primitive. The permanent is symmetric multilinear in all the v arguments, so polarization makes its primitive zero off the diagonal as well. This is an all-m coefficient-tensor constraint, not a bound on m.

For example, evaluating the diagonal m-fold derivatives on a common scalar carrier matrix A shows

$$
v\wedge a(A(w\wedge v))=0,
\qquad
w\wedge a(A(w\wedge v))=0.
\tag{11d}
$$

For independent w and v, the restricted literal form is therefore divisible by $w\wedge v$. The complete shared-w permanent family is stronger than a test on one scalar label, but it does not establish full-label balance. In particular the divisibility in (11d) does not assert that its quotient is eta-closed, and restriction to decomposable labels can still leave coefficient components in their Pluecker ideal. Mixed label components remain present in the general source.

## Exact corrected normal deformation

The same issue can be tested concretely at an actual base matrix $\Omega_0$, for example a full framed ternary body point. Keep eta fixed on its full generic cohomology open and set

$$
A=\Lambda^2U\otimes M^{q-1},
\qquad
B=\Lambda^2U^*\otimes M^{q+3},
\qquad
K_0=\ker Q_0,
\qquad C_0=\operatorname{coker}Q_0.
$$

For an actual normal direction delta,

$$
Q(t)=Q_0+tQ_1+t^2Q_2,
$$

where

$$
Q_1x=\delta x\Omega_0+\Omega_0x\delta,
\qquad
Q_2x=\delta x\delta.
\tag{12}
$$

The literal eta-cycle recursion is

$$
\boxed{
Q_0a_j+Q_1a_{j-1}+Q_2a_{j-2}=\eta\gamma_j,
\qquad\eta a_j=0,}
\tag{13}
$$

with negative indices zero. Every $a_j$ has physical degree $q-1$ and every repair $\gamma_j$ degree three. First-order vanishing for an individual leading class does not choose a unique $a_1$: the entire $K_0$ ambiguity remains.

Choose scalar vector-space complements over the generic coefficient field,

$$
A=K_0\oplus A',\qquad B=\operatorname{im}Q_0\oplus C_0,
$$

and let h be the inverse of $Q_0:A'\to\operatorname{im}Q_0$, extended by zero on $C_0$. Let $i:K_0\to A$ and $\pi:B\to C_0$ be the inclusion and projection. These are only scalar linear splittings; no exterior-linear or eta-compatible splitting is assumed. They act on actual eta cohomology, and representatives lift (13) with its unique cubic repairs.

Put $R(t)=tQ_1+t^2Q_2$. Eliminating the complementary source gives the exact formal effective map

$$
\boxed{
S(t)=\pi R(t)(1+hR(t))^{-1}i:
K_0[[t]]\longrightarrow C_0[[t]].}
\tag{14}
$$

The inverse exists because its constant term is the identity. This is the Schur complement of the invertible complementary block. Thus a moving kernel of the actual Q family is equivalent to a formal kernel of S, with all its coefficient-dependent leading vectors and corrections retained. The construction works equally with several independent normal parameters; the inverse is then a formal power series in those parameters.

The first three coefficients are

$$
\begin{aligned}
S_1&=\pi Q_1i,\\
S_2&=\pi(Q_2-Q_1hQ_1)i,\\
S_3&=\pi(Q_1hQ_1hQ_1-Q_1hQ_2-Q_2hQ_1)i.
\end{aligned}
\tag{15}
$$

These are corrected operations, not isolated derivatives of Q. In two normal directions delta and epsilon, the second polarized operation is

$$
\pi\bigl(
Q''_0[\delta,\epsilon]
-Q'_0[\delta]hQ'_0[\epsilon]
-Q'_0[\epsilon]hQ'_0[\delta]
\bigr)i,
\tag{16}
$$

where $Q''_0[\delta,\epsilon]x=\delta x\epsilon+\epsilon x\delta$. This is symmetric in the commuting directions and explicitly retains both first-lift corrections.

## The obstruction quotients retain the prior images

For $a_0\in\ker S_1$, write

$$
a_1=-hQ_1a_0+k_1,\qquad k_1\in K_0.
$$

The next compatibility is

$$
S_2a_0+S_1k_1=0.
\tag{17}
$$

Thus the second obstruction is the class of $S_2a_0$ in $\operatorname{coker}S_1$. It is not required to vanish as an unquotiented vector. If (17) is solved, choose

$$
a_2=hQ_1hQ_1a_0-hQ_2a_0-hQ_1k_1+k_2,
\qquad k_2\in K_0.
$$

The third compatibility is

$$
\boxed{S_3a_0+S_2k_1+S_1k_2=0.}
\tag{18}
$$

Both the choice of first correction and the previous obstruction image remain. Formula (14), rather than a quotient chosen independently at each step, retains the entire sequence without ambiguity.

For several normal parameters the same equations hold over their polynomial or formal power-series ring. A leading section may depend on those parameters. Collective separation of fixed vectors by the individual first-normal maps is not the assertion that the polynomial matrix $S_1$ is injective over their fraction field. Neither statement determines (17)--(18) without the displayed corrections.

If every normal entry has a common exterior vector factor, $\delta=w\Xi$, then $Q_2=0$ literally. Nevertheless

$$
S(t)=\sum_{j\ge1}(-1)^{j-1}t^j
\pi Q_1(hQ_1)^{j-1}i.
\tag{19}
$$

The higher terms need not vanish: the scalar splitting h is not assumed to commute with wedge multiplication by w. Thus even a family linear in its normal parameter can have nontrivial corrected higher obstructions.

## Remaining actual compatibility problem

Equations (4), (10), and (11) are higher compatibility laws for nonzero mixed Ext classes, with explicit eta homotopies. Equations (14)--(19) give an exact actual deformation test that permits corrected higher lifts and retains every kernel ambiguity and obstruction image.

These formulas do not yet show that an allowed leading section fails at some order, or that one corrected normal matrix is generically injective. The individual mixed classes need not be declared zero in advance, but the full corrected effective map must still be evaluated on the actual family. No purely differentiated self-identity, arbitrary exterior-linear splitting, or coefficient cutoff is substituted for that remaining calculation.
