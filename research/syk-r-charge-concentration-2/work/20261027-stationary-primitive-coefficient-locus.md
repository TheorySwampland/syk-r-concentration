# Stationary primitive and the coefficient locus

Date: 2026-10-27. Author: Lacia. Status: an actual restriction on simultaneous coefficient transport, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

Fixing a small multiplier kernel and its distinguished Betti class fixes the canonical primitive even when the principal coefficient varies. The normalized cycle then depends linearly on that coefficient. Its remaining cycle condition is quadratic, and this stationary locus cannot dominate the full coefficient space. Thus a formally unrestricted coefficient deformation cannot keep both the multiplier kernel and the distinguished class stationary. This gives a restriction on all-order transport, but not the dimension estimate needed for the projected conormal problem.

## Common target under coefficient variation

Let $q\ge5$ be odd, $\dim R=n=3q-2$, $E=\Lambda R$, and $t=q-3$. Fix a subspace $J\subset E_t$ of codimension $r$ with

$$
r\le2q(q-3),\qquad
r<R_q:=\binom{2q-3}{q-3}.
\tag{1}
$$

Consider actual pairs $(\gamma,b)$ for which $\gamma$ lies on the coefficient open of the [canonical normalization theorem](20261027-hyperplane-incidence-primitive-alignment.md), $b\ne0$ in $H_\gamma^{q+1}$, and the multiplier kernel is exactly $J$.

Fix a volume and set $\widehat B=J^\perp\subset E_{2q+1}$. For every such pair,

$$
\widehat B=bH_\gamma^q
$$

as a literal exterior space. Therefore the full polynomial kernel

$$
M_J=\ker\left[S\otimes\widehat B\xrightarrow{v\wedge}
S(1)\otimes E_{2q+2}\right],
\qquad S=\operatorname{Sym}(R^*),
\tag{2}
$$

is fixed as the coefficient varies. All distinguished classes belong to the single space

$$
\mathcal B_J=\operatorname{Tor}^{S}_{2q-2}(M_J,\mathbb C)_{2q}.
$$

Write $b^\circ$ for the canonical representative and $P_{\gamma,b}:J\to E_{q-2}$ for its primitive:

$$
Fb^\circ=\gamma P_{\gamma,b}(F),
\qquad P_{\gamma,b}|_{J_{\mathrm{dec}}}=0.
\tag{3}
$$

The distinguished cycle is

$$
z_{\gamma,b}(u)(v)
=b^\circ v\Gamma_\gamma^{-1}(vu),
\qquad \Gamma_\gamma=\gamma\wedge:E_{q-1}\xrightarrow{\sim}E_{2q-1}.
\tag{4}
$$

## Equality across different coefficients

**Proposition.** For two actual pairs with this same $J$,

$$
\boxed{
\zeta_{\gamma,b}=\zeta_{\eta,c}\text{ in }\mathcal B_J
\quad\Longleftrightarrow\quad
P_{\gamma,b}=P_{\eta,c}\text{ on }J.
}
\tag{5}
$$

This extends the fixed-coefficient image identification to different coefficient lines; it does not identify their full principal modules.

The bundles $\mathcal E=\Lambda^t\mathcal Q$, $\mathcal T=\Lambda^{t+1}\mathcal Q$, and $\mathcal F=\Lambda^{t+2}\mathcal Q(1)$ depend only on $R$. For either pair, its actual map

$$
\Xi_{\gamma,b}([F])=-\Gamma_\gamma^{-1}(vFb^\circ)
$$

restricts to $vP_{\gamma,b}(F)$ on $J$. The injection of $\mathcal B_J$ into $H^1(\mathcal T\otimes\widetilde M_J)$ and the global lifting construction are the same for both pairs, as proved in the [distinguished-obstruction note](actual-distinguished-betti-obstruction-20261027.md).

If the two classes agree, their obstruction difference lifts to a map whose dual rows lie in $\widetilde M_J(1)$ and hence which vanishes on $J$. Subtracting this lift from $\Xi_{\gamma,b}-\Xi_{\eta,c}$ gives a global map $\mathcal E\to\mathcal T$. The quotient-bundle Hom calculation makes it multiplication by a single vector $a$. Thus

$$
P_{\gamma,b}(F)-P_{\eta,c}(F)=Fa\qquad(F\in J).
$$

Both normalized primitives vanish on $J_{\mathrm{dec}}$. Hyperplane coverage makes the intersection of all decomposable supports in $J$ zero, so $a=0$. This proves one implication in (5).

Conversely, equal primitive maps make $\Xi_{\gamma,b}-\Xi_{\eta,c}$ vanish on $J$. Its dual rows already belong to $\widetilde M_J(1)$, so it is a global lift of the obstruction difference. The difference class is zero, proving (5).

## Linear reconstruction on a stationary fiber

Fix a class $\zeta\in\mathcal B_J$ occurring in this actual family. By (5), it fixes one normalized primitive map $P:J\to E_{q-2}$.

Define the linear map

$$
\mu_J:E_{q+1}\longrightarrow\operatorname{Hom}(J,E_{2q-2}),
\qquad c\longmapsto(F\mapsto Fc).
$$

It is injective under (1). Otherwise a nonzero $c$ would have literal degree-$t$ multiplication rank at most $r$, whereas its nonzero coefficient minor gives rank at least $R_q$.

Consequently the linear coefficient space

$$
D_P=\{\eta\in E_q:(F\mapsto\eta P(F))\in\operatorname{im}\mu_J\}
\tag{6}
$$

has a unique linear map

$$
T_P:D_P\longrightarrow E_{q+1},
\qquad F T_P(\eta)=\eta P(F)\quad(F\in J).
\tag{7}
$$

Every actual pair in the fixed-$(J,\zeta)$ fiber therefore satisfies

$$
\boxed{\gamma\in D_P,\qquad b^\circ=T_P(\gamma),\qquad
\gamma T_P(\gamma)=0.}
\tag{8}
$$

The last equation is homogeneous quadratic in the coefficient. Conversely, impose it on $D_P$, and restrict to points where the coefficient lies in the stated open, $[T_P(\gamma)]\ne0$, and the multiplier kernel is exactly $J$. Equation (7) makes $P$ the unique primitive, and $P|_{J_{\mathrm{dec}}}=0$ makes $T_P(\gamma)$ the canonical representative. This open part is precisely the actual stationary fiber.

Thus that fiber is a quadratic locus in a linear coefficient space, with its normalized cycle recovered linearly. No arbitrary deformation of a projected image is substituted for these equations.

## Universal linear cycle lemma

**Lemma.** Let $q$ be odd, $n\ge2q+2$, and let $T:\Lambda^qR\to\Lambda^{q+1}R$ be linear. If

$$
\eta T(\eta)=0\qquad(\eta\in\Lambda^qR),
$$

then $T(\eta)=\eta a$ for one vector $a\in R$.

Polarization gives $\eta T(\theta)+\theta T(\eta)=0$. Choose a coordinate $q$-set $S$. Suppose a nonzero coefficient of $T(e_S)$ has support $U$ of size $q+1$ with $S\not\subseteq U$. Choose $i\in S\setminus U$ and a $q$-set $T_0$ disjoint from $U\cup\{i\}$; this is possible because $n-q-2\ge q$. In the polarized identity for $e_{T_0},e_S$, the coefficient on $U\cup T_0$ receives a nonzero contribution from $e_{T_0}T(e_S)$. The other term contains $i$ and contributes zero. This contradiction proves

$$
T(e_S)=e_S a_S
$$

for some $a_S$ modulo the span of $S$.

For disjoint $q$-sets $S,T_0$, polarization and oddness of $q$ give $a_S-a_{T_0}\in\operatorname{span}(S\cup T_0)$. Fix a coordinate $i$ outside both sets. Its coefficients in $a_S$ and $a_{T_0}$ therefore agree. The graph of $q$-sets avoiding $i$, with disjoint pairs joined, is connected: two sets differing in one element have a common disjoint $q$-set, because $n-q-2\ge q$, and the ordinary one-element-exchange graph is connected. Thus the coefficient of every coordinate $i$ is independent of $S$ whenever $i\notin S$. These coefficients define one vector $a$ with $e_Sa_S=e_Sa$ for every $S$. Linearity proves the lemma.

## No unrestricted stationary coefficient lift

**Theorem.** A nonempty fixed-$(J,\zeta)$ fiber satisfying (1) cannot dominate the full coefficient space $E_q$.

If it did, the linear space $D_P$ would be all of $E_q$, and its quadratic equation in (8) would hold identically. Since $n=3q-2\ge2q+2$ for $q\ge5$, the lemma would give $T_P(\eta)=\eta a$. Every cycle in (8) would then be an incoming boundary, contradicting the nonzero-class condition.

Equivalently, at least one genuine linear or quadratic coefficient equation remains in the stationary locus. Its projectivized coefficient image is a proper closed subset after taking closure. This statement does not provide a uniform codimension larger than one.

There is an all-order formal consequence. A lift over the full completed coefficient neighborhood, with all coefficient directions independent, cannot keep $J$ and $\zeta$ fixed while lifting a nonzero class. Such a lift would force $D_P=E_q$ and the quadratic equation in (8) to vanish as a formal identity, hence as a polynomial identity, giving the same contradiction. The classification of full balanced-kernel deformations makes these genuine principal coefficient directions; no unclassified ambient graded deformation is needed for this exclusion.

The obstruction is already detected at order at most two. The fixed-$J$ bundle and Koszul calculations in (5), and the injective map $\mu_J$, persist after tensoring with an Artinian $\mathbb C$-algebra; the balanced inverse remains defined. Thus fixing the class also fixes $P$ over that base. If $D_P\ne E_q$, a direction outside $D_P$ fails at first order. Otherwise put $Q(\eta)=\eta T_P(\eta)$. This quadratic polynomial is not identically zero by the lemma and the nonzero-class condition. If its derivative at the actual coefficient $\gamma$ is nonzero, some first-order direction fails. If that derivative is zero, choose $\xi$ with $Q(\xi)\ne0$; then

$$
Q(\gamma+t\xi)=t^2Q(\xi),
$$

so the coefficient deformation $\gamma+t\xi$ cannot lift with fixed $(J,\zeta)$ over $\mathbb C[t]/(t^3)$. This is an existence statement for an obstructed coefficient direction at each actual stationary pair, not a lower bound on the tangent codimension at a singular point.

## Differential meaning and limit

For a stationary tangent direction $\xi$ with $J$ and $\zeta$ fixed, (5)--(8) force

$$
\dot P=0,\qquad
\dot b^\circ=T_P(\xi),\qquad
F\dot b^\circ=\xi P(F),\qquad
\gamma\dot b^\circ+\xi b^\circ=0.
\tag{9}
$$

The actual derivative of the candidate colon operator is

$$
\dot L(z)
=\dot b^\circ\Gamma_\gamma^{-1}(z)
-b^\circ\Gamma_\gamma^{-1}\bigl(\xi\Gamma_\gamma^{-1}(z)\bigr).
\tag{10}
$$

Stationarity makes this difference a degree-one colon boundary in the fixed $M_J$. Indeed, writing $y=\Gamma_\gamma^{-1}(z)$, equations (3) and (9) give $F\dot L(z)=\xi P(F)y-\gamma P(F)\Gamma_\gamma^{-1}(\xi y)=0$ for every $F\in J$. Thus $R\dot L(z)\subset\widehat B$, exactly the degree-one colon condition. The boundary is unique by the hyperplane-coverage vanishing of $H^0(\mathcal T\otimes\widetilde M_J)$. Formula (8) shows that its compatible coefficient changes cannot be formally unrestricted to all orders.

Under the additional scheme-alignment range $r\le q^2-9$, the fixed primitive belongs to $E_{q-2}\otimes T_J$, with $T_J$ the degree-one irrelevant torsion of the Plücker coordinate quotient. The argument does not bound $T_J$ or show that this primitive is zero. It also does not exclude a coefficient-dominating family in which $J$ or $\zeta$ moves. Controlling the cost of that motion remains necessary for a projected $9\rho$ estimate. No new RC case follows from the stationary-fiber exclusion alone.
