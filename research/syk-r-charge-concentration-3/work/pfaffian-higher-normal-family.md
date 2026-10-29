# Correlated higher dual normal families

Date: 2026-10-28. Status: the finite correlated word construction, its exact normal pairing and body-ideal blindness, the general eta-correction quotient, and canonical normal invisibility below are proved. Detection of each successive source quotient is not proved. No all-word faithfulness is converted into a finite-length rank statement.

The unit [entry](../ENTRY.md) was reread in full. The [all-length annihilator obstruction](pfaffian-normal-annihilator-obstruction.md) is an input: a length-j Omega word with coefficient in $\operatorname{Ann}(\mathscr L^{j+2})^{q-2j}$ is zero for every $j\ge1$. The present family uses a different coefficient space and retains the actual correlated matrix equation instead of requiring its separate body monomials to vanish.

## Actual body and dual degree

Let $q=2h+1\ge9$, $W=Z\oplus\mathbb Cz$, $\dim Z=2q+2$, and let L be the fixed actual three-space of body two-forms. Write $\mathscr L=(L)\subset\Lambda W$ for its exterior ideal. Let $\Omega_0$ be an actual framed ternary skew net with entries in L, on the generic opens of the existing source theorems. Put

$$
Q_0a=\Omega_0a\Omega_0,
\qquad
K_0=\{a\in\Lambda^2U\otimes\Lambda^{q-1}Z:
Q_0a=0,\ \eta a=0\}.
\tag{1}
$$

The strong cubic-primitive and spectator results justify this literal source at the stated generic point. A valid dual cohomology class has physical degree q. The constructions below first produce literal raw dual cycles in that degree and then impose eta closure by an explicit correction.

For an actual normal direction $D\xi$, let

$$
P_Da=Da\Omega_0+\Omega_0aD,
\qquad
Q_1a=\xi P_Da.
\tag{2}
$$

The compressed target is the actual eta-cohomological cokernel of $Q_0$, as in [the first normal map](pfaffian-fourth-label-normal.md). No raw-image quotient replaces its eta-cycle source image.

## The correct contraction coefficient spaces

Let $\mathcal P\subset\Lambda^{q+1}Z$ be the accepted common middle primitive space, killed by every form in L. Define its actual contraction spans

$$
P_k=operatorname{span}\{
\iota_{\zeta_1}\cdots\iota_{\zeta_k}p:
p\in\mathcal P,\ \zeta_i\in Z^*\}.
\tag{3}
$$

Then

$$
\boxed{\deg P_k=q+1-k,
\qquad\mathscr L^{k+1}P_k=0.}
\tag{4}
$$

For the annihilation statement, move a product of $k+1$ even body forms through k contractions. At least one original body multiplier must reach p and kill it. Equivalently, induction follows by differentiating the preceding product-annihilation identity and multiplying by one extra body form. This argument uses actual exterior contractions and does not replace them by independent primitive symbols.

For $0\le j\le h$, use the nonzero coefficient space

$$
\boxed{P_{2j+1}\subset\Lambda^{q-2j}Z,
\qquad\mathscr L^{2j+2}P_{2j+1}=0.}
\tag{5}
$$

It is nonzero because a nonzero degree-$(q+1)$ primitive has a nonzero contraction of every order at most $q+1$. At j zero this is the standard channel $P_1$ from the first normal test. The exponent in (5) is $2j+2$, not the vacuous exponent $j+2$ of the rejected coefficientwise family.

## One explicit actual word map in every stage

Put

$$
L_{\Omega_0}(X)=\Omega_0X+X^{\mathsf T}\Omega_0,
\qquad
\operatorname{ad}_{\Omega_0}(Y)=\Omega_0Y-Y\Omega_0.
$$

For $j\ge1$ define the fixed, correlated degree-j word map

$$
\boxed{
\Phi_j(X)=operatorname{ad}_{\Omega_0}^{\,j-1}
L_{\Omega_0}(X),
\qquad
X\in\operatorname{Mat}(U)\otimes P_{2j+1}.}
\tag{6}
$$

It is alternating and has physical degree q. Its complete word expansion is

$$
\Phi_j(X)=
\sum_{r=0}^{j-1}(-1)^r\binom{j-1}{r}
\Omega_0^{j-1-r}
(\Omega_0X+X^{\mathsf T}\Omega_0)
\Omega_0^r.
\tag{7}
$$

Every product and auxiliary coefficient in (7) is the one supplied by the actual net. The words are not independently assigned matrices. At j zero take $\Phi_0$ to be the identity on $\Lambda^2U\otimes P_1$.

For $j\ge1$ define the actual allowed coefficient space and raw image by

$$
\mathscr Z_j=ker(Q_0\Phi_j),
\qquad
\mathscr B_j=\Phi_j(\mathscr Z_j).
\tag{8}
$$

The equation in (8) is imposed as a correlated matrix equation. In fact

$$
Q_0\Phi_j(X)=
\operatorname{ad}_{\Omega_0}^{\,j-1}
\bigl(\Omega_0^2X\Omega_0+\Omega_0X^{\mathsf T}\Omega_0^2\bigr),
\tag{9}
$$

because Q commutes with $\operatorname{ad}_{\Omega_0}$. Different summands in (9) may cancel; requiring them to vanish separately would reinstate the invalid coefficientwise annihilator condition.

Equations (5)--(7) also give

$$
\mathscr L^{j+2}\Phi_j(X)=0,
\qquad
\mathscr L^jQ_0\Phi_j(X)=0.
\tag{10}
$$

Thus (8) is a finite, explicit map into the remaining annihilator target, with all auxiliary correlations retained. Quotienting $\mathscr Z_j$ by $\ker\Phi_j$ gives exactly its raw image; no injectivity of the word parametrization is assumed. The case j one is the correlated $P_3$ congruence family. Nontriviality or detection of every higher image is not inferred from the formula alone.

## The exact higher normal matrix element

For alternating matrices use

$$
\langle b,y\rangle=\tfrac12\operatorname{top}_W
\operatorname{tr}(b^{\mathsf T}y).
$$

The transpose adjoint of $\operatorname{ad}_{\Omega_0}$ for this pairing is its negative. If Y is alternating, then

$$
\tfrac12\operatorname{tr}\bigl(L_{\Omega_0}(X)^{\mathsf T}Y\bigr)
=-\operatorname{tr}(X^{\mathsf T}\Omega_0Y).
$$

Therefore the raw higher-family pairing is exactly

$$
\boxed{
\langle\Phi_j(X),Q_1a\rangle
=(-1)^j\operatorname{top}_W
\left[\xi\operatorname{tr}
\bigl(X^{\mathsf T}\Omega_0
\operatorname{ad}_{\Omega_0}^{\,j-1}(P_Da)\bigr)\right].}
\tag{11}
$$

The physical degrees are $q-2j$ for X and $q+1+2j$ for the matrix paired with it before the final two-form xi. They sum to $2q+3$ after that normal multiplier. All entries other than X have even exterior degree, so the displayed transpose calculation introduces no hidden exterior sign.

Let

$$
K_j=K_0\cap
\bigl(\Lambda^2U\otimes
\mathscr L^j\Lambda^{q-1-2j}Z\bigr).
\tag{12}
$$

If $a\in K_{j+1}$, the matrix paired with X in (11) has at least $2j+2$ body-ideal factors: $j+1$ from a and $j+1$ from the displayed Omega words. Equation (5) kills the pairing. Thus

$$
\boxed{\text{Stage j is automatically blind to }K_{j+1}.}
\tag{13}
$$

For $a\in K_j$, the body power is only $2j+1$ and need not vanish. This makes (11) a candidate test of the layer $K_j/K_{j+1}$, not a proof that the layer is detected. The test coefficients must remain in $\mathscr Z_j$, and the actual word combination in (11) cannot be replaced by all auxiliary matrices of that length.

If the normal label xi itself belongs to L, it supplies the missing body-ideal factor and makes the power $2j+2$. Thus the same annihilation proves that the raw stage pairing factors through both the source layer and the actual normal quotient:

$$
\boxed{
(K_j/K_{j+1})\ \times\
\bigl(\Lambda^2U^*\otimes(\Lambda^2W/L)\bigr)
\ \times\ \mathscr Z_j
\longrightarrow\mathbb C.}
\tag{13a}
$$

This is a finite-stage symbol with the original auxiliary correlations. It does not assert that one normal tensor, or the whole family of such tensors, is faithful on the source layer.

## A general eta-correction quotient

Let

$$
\mathscr R=ker\bigl(Q_0:
\Lambda^2U\otimes\Lambda^qW
\to\Lambda^2U^*\otimes\Lambda^{q+4}W\bigr),
\qquad
\mathscr P=\Lambda^2U\otimes P_1.
$$

Then $\mathscr P\subset\mathscr R$. The proved cubic detector says that, for full generic eta in the stated range,

$$
\eta:\mathscr P\longrightarrow
\Lambda^2U\otimes\Lambda^{2q}W
\quad\text{is onto}.
\tag{14}
$$

Consequently every raw dual cycle b can be corrected by an actual $\rho\in\mathscr P$ with $\eta\rho=\eta b$. The difference $b-\rho$ is both a raw Q cycle and an eta cycle. Any two choices differ by $\mathscr P\cap\ker\eta$. This proves the exact quotient isomorphism

$$
\boxed{
\frac{\mathscr R\cap\ker\eta}{\mathscr P\cap\ker\eta}
\cong\frac{\mathscr R}{\mathscr P}.}
\tag{15}
$$

It is a linear correction statement on the generic eta open. A chosen right inverse in (14) need not be exterior-linear, and no such commutation is used.

Incoming eta boundaries can be kept without any additional injectivity assertion. Put

$$
\mathscr I=\mathscr R\cap
\eta(\Lambda^2U\otimes\Lambda^0W).
$$

The actual cohomological raw-test space is $(\mathscr R\cap\ker\eta)/\mathscr I$. Modulo the image of the closed standard family, (15) gives

$$
\boxed{
\frac{(\mathscr R\cap\ker\eta)/\mathscr I}
{\operatorname{im}(\mathscr P\cap\ker\eta)}
\cong\frac{\mathscr R}{\mathscr P+\mathscr I}.}
\tag{16}
$$

Thus the corrected word family contributes through its actual image in the right side of (16), with its parameter kernel and incoming equivalence retained. This does not assert that every cohomological dual kernel has a raw representative; additional dual classes with a nonzero quartic eta repair are not excluded.

On the current common generic open, the incoming intersection in (16) is in fact zero. If $\eta C\in\mathscr R$ for a constant auxiliary alternating matrix C, then $\eta Q_0C=0$. Eta is injective on actual four-forms, so $Q_0C=0$. There is no invariant-body relation in polynomial degree two. The scalar net equation therefore holds for every scalar parameter x, giving $C\in P(x)\wedge U$. The actual height-three net has Pfaffian values spanning U; three independent such values already force that intersection to be zero. Hence C is zero and

$$
\mathscr I=0.
\tag{16a}
$$

Thus the closed raw dual families inject into actual cohomology here, and (15) has no hidden incoming-constant quotient. Keeping (16) first records exactly which hypothesis removes that quotient.

For a source already in $K_1$, the correction does not change any normal matrix element. Indeed $P_Da$ lies in $\mathscr L^2$, which kills $P_1$. Hence $\langle\rho,Q_1a\rangle=0$ for every raw $\rho\in\mathscr P$. In particular, on the candidate layer $K_j$ for $j\ge1$, the eta-corrected family has exactly the raw pairing (11). No condition $\eta X=0$ is required on its word coefficient. This correction preserves (13) and loses no test value on those higher source layers.

## Why the canonical correlated family is still invisible

There is a natural scalar-Pfaffian cancellation that illustrates the necessary distinction. For an actual Pfaffian gradient $\alpha_i=\nabla_{\Omega_0}P_i$, the exact one-factor identities give

$$
L_{\Omega_0}(\alpha_iw)
=(e_iP^{\mathsf T}-Pe_i^{\mathsf T})w,
\qquad w\in W.
\tag{17}
$$

These are canonical raw dual cycles of physical degree q. Their entire raw span has dimension at most $q(2q+3)$. Every nonzero degree-q tuple has eta-evaluation rank at least $\binom{q+3}{3}$ by a nonzero leading exterior monomial. For $q\ge7$,

$$
\binom{q+3}{3}-q(2q+3)+1
=\frac{(q-7)^3+15(q-7)^2+56(q-7)+12}{6}>0.
$$

Thus generic eta removes every nonzero eta-closed vector in this uncorrected canonical span. However, (15) can still eta-correct its raw vectors by subtracting the standard family; lack of initial eta closure alone is not an absolute obstruction to that correction.

The stronger normal obstruction is exact. Any raw dual family $b(\Omega)$ that extends as a raw Q-cycle in every actual coefficient direction satisfies

$$
Q_0\dot b+Q_1b=0.
$$

For a literal source $a\in K_0$, the top pairing and $Q_0a=0$ give

$$
\boxed{\langle b,Q_1a\rangle
=-\langle\dot b,Q_0a\rangle=0.}
\tag{18}
$$

The canonical Pfaffian cycles (17) have precisely such a full-coefficient extension. On $K_1$, their standard-channel eta corrections also pair to zero. Thus these corrected canonical tests remain invisible. A useful replacement must use body-specific correlated raw classes whose continuation in the full normal family is obstructed, rather than merely another universal scalar Pfaffian syzygy.

## Finite stage range and the remaining detection problem

The source filtration has $K_{h+1}=0$ for physical-degree reasons. The coefficient spaces (5) and actual maps (6)--(9) are therefore defined in the finite stage range $0\le j\le h$. This is a degree bound on the proposed family, not a statement that any selected stage detects its source quotient.

Here is the precise common-normal criterion. Fix the same actual net and eta throughout, and let $\mathcal N=\Lambda^2U^*\otimes(\Lambda^2W/L)$ be the common normal parameter space. For $j\ge1$, let $\mathcal T_j$ be the image of the eta-corrected family from (8); for j zero use the closed standard family $\mathcal T_0=\mathscr P\cap\ker\eta$. At a normal tensor $\delta\in\mathcal N$, the actual paired stage map is

$$
\Theta_{j,\delta}:K_j/K_{j+1}\longrightarrow\mathcal T_j^*,
\qquad
[a]\longmapsto\bigl(b\mapsto\langle b,\nu_\delta(a)\rangle\bigr).
\tag{19}
$$

The quotient is valid by (13), with the corrected interpretation above. Suppose, for every $0\le j\le h$, the injectivity locus of (19) is a nonempty open in this same parameter space. The intersection of these finitely many opens is nonempty because $\mathcal N$ is irreducible. Choose one delta there. If $\nu_\delta(a)=0$ for a in $K_0$, the j zero test puts a in $K_1$; each successive test puts it in the next filtration term. Finally a lies in $K_{h+1}=0$. Thus

$$
\boxed{
\text{Nonempty injectivity opens for all stages in one common normal space}
\ \Longrightarrow\
\text{one actual normal compression }\nu_\delta\text{ is injective on }K_0.}
\tag{20}
$$

The actual Schur rank criterion then gives a full-rank nearby coefficient point and a nonempty generic injectivity open in the independent-entry family. This argument does not split the source filtration or the canonical extension. It also does not infer a common normal from separate collective-faithfulness assertions: the hypothesis is an evaluated injective stage map on a nonempty open for every j.

No such collection of nonempty stage opens is proved here. The construction does not prove nontriviality of every higher correlated image, and does not identify the sum of these families with the whole dual kernel. The separate [correlated second-normal calculation](pfaffian-correlated-second-normal.md) supplies the exact stage-one adjoint and blind-source condition, with its actual auxiliary correlation and eta correction retained.

The collision branch's [finite curvature formula](spin-cycle-curvature.md) retains specific ordered words, a Green row, and the actual incoming quotient. Its subsequent [finite observation theorem](spin-cycle-finite-observation.md) proves the sharp channel lengths $s-1$ for the $b=0$ channels and $s+b/2$ for $b\ge2$. The [raw-source observation theorem](spin-cycle-raw-observation.md) treats the two short state lines through the incoming and trace maps and proves injectivity of the length-$(h-1)$ observation on its entire actual raw kernel. These are genuine finite statements, stronger than the earlier dimension-minus-one bound.

They still do not identify the normal-word maps (6)--(11) with those observations. Nor do they prevent cancellation of nonzero observations after the actual signed Green assembly. The missing comparison with the stage maps (19) is therefore retained; no auxiliary word spanning or normal rank conclusion is imported from all-word or finite-word faithfulness.

The completed alternative to the vacuous annihilator ladder is the correlated kernel construction (8), the exact pairing (11), and the eta-correction quotient (16). The open obligation is actual detection on the finite ideal layers, with all auxiliary word correlations and incoming equivalences retained.
