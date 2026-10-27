# Full coefficient normal continuation

Date: 2026-10-27. Author: Lacia research team.

The exact [Physics Atlas #39 proposition](../input/39-syk-r-charge-concentration.md) remains **neither proved nor refuted**. The objective still covers every odd $q\ge3$, every $N\ge q$, and the full complex coefficient spaces. This batch proves a full linear resolution of the actual joint annihilator, makes unrestricted even-column variation explicit, identifies an actual leading Tor obstruction to carrying the cubic residual along that variation, and proves that a constant Gram discriminant is impossible in the proper-image range. It also gives an actual endpoint rank increase on a specified flag family and excludes quadratic moving kernels of the primitive square map. No complete RC range is added. These results await independent review.

The [unit entry](../ENTRY.md) was reread in full. Work used general arguments, without finite exterior instances, enumeration, or numerical rank certificates, and kept independent review to the requested minimum. The preceding state is the [uniform Koszul and discriminant continuation](continuation-20261027-koszul.md).

## Full joint linear resolution

For $q=2s+3\ge5$, let $\dim W=3q-3$, $E=\Lambda W$, and initially take $D=L^s$. The [joint-resolution theorem](20261027-joint-quotient-linear-resolution.md) strengthens the preceding penultimate vanishing to

$$
\boxed{
H_d^r(E/(D,\alpha,\beta))=0
\qquad\text{for every }d\ge0\text{ and every }r<2q-4
}
$$

on one nonempty full coefficient-pair open. Multiplying any lower deleted joint relation up to the known top degree forces one coefficient to vanish and the other's whole exterior shadow to lie in the scalar $D$ line. A nonzero lower form has shadow dimension greater than one, so that coefficient also vanishes. The two vector-Koszul lifts for $E/(D)$ work throughout the lower exterior interval. Interpolation and the finite-module base-change argument then make exactness simultaneous in both indices.

Consequently

$$
\boxed{
J=\operatorname{Ann}_E(D,\alpha,\beta)
\text{ has a full }(q+1)\text{-linear minimal exterior resolution},
\qquad
Q=E/(D,\alpha,\beta)\text{ is level of top degree }2q-4.
}
$$

The theorem determines the entire Hilbert function and hence every Betti number of that linear resolution. It also promotes to one nonempty open in the full triple space $(D,\alpha,\beta)\in E_{q-3}\oplus E_{q-1}\oplus E_q$: central invertibility and the known maximal joint injection fix the quotient dimensions, and the same finite-module argument makes all lower exactness persist generically. The separate power witness retains its own coefficient open.

This removes every nonlinear Tor strand of the literal joint ideal. Its surviving linear strand, including $\operatorname{Tor}_2(J)_{q+3}$, remains relevant to the actual cubic normal obstruction below. The cohomological column annihilator is a different module and retains its previously identified nonlinear strand.

## Full column transfer

Let $q\ge5$ be odd, $R=W\oplus\mathbb Cz$, $\dim R=3q-2$, and retain the unrestricted coefficients

$$
D=D_0+z\varepsilon,\qquad
\gamma=\beta+z\alpha,\qquad x=v+\tau z,
\qquad \deg D=q-3.
$$

Assume balancedness and central invertibility of $D_0$ on $W$, on their nonempty coefficient open. The [full-column theorem](20261027-full-column-two-pencil-and-lefschetz-divisor.md) replaces the fixed power inverse by the two actual pencils

$$
D_h=\tau D_0-v\varepsilon,
\qquad \beta_h=\tau\beta-v\alpha.
$$

The degree-$e$ column kernel modulo the full principal quadratic module is exactly the quotient of degree-$(e+1)$ pairs $(h,\xi)$ satisfying

$$
\boxed{
D_hh+\beta_h\xi=0,\qquad \beta_hh=0,
\qquad vh(0,v)=v\xi(0,v)=0,
}
\tag{1}
$$

by the scalar gauge $(h,\xi)\mapsto(h+\beta_h f,\xi-D_hf)$. The reconstruction keeps literal principal cycles, their boundary correction, and both infinity conditions. The established finite-degree generator and linear-kernel results promote from their power witness to a nonempty open in the full pair space. On that open the first remaining vector kernel is still the degree-three quotient of (1).

For $\mathcal Q$ the universal quotient on $\mathbb P(R)$, the projected even column gives an alternating pairing on $\Lambda^q\mathcal Q$ valued in $\det\mathcal Q$. Its Pfaffian is a genuine hyperplane Lefschetz divisor $\ell_D$ of degree

$$
\boxed{
\mu=\frac{q-3}{6q-6}\binom{3q-3}{q}>0.
}
\tag{2}
$$

In the chart above,

$$
\operatorname{Pf}(D_h)
=c\,\tau^{\binom{3q-4}{q-1}}\ell_D(v+\tau z).
$$

For the power column $D=L^{(q-3)/2}$, one has $\ell_D=c_D\tau^\mu$. At a point of this hyperplane the central kernel is $P_\omega^qU$, where $\dim U=3q-5$, and has dimension $2\mu$. Full even-column variation restricts to the actual pairing $\operatorname{top}_U(\theta uw)$ for arbitrary $\theta\in\Lambda^{q-5}U$. The power $\theta=\omega^{(q-5)/2}$ is nondegenerate. This computes the exact leading normal block of the divisor; it does not make the divisor disappear or establish pole cancellation for cubic solutions of (1).

## Actual cubic normal obstruction

For a fixed balanced $\gamma$, put $A=H_\gamma^q$ and $K_D=\ker(D:H_\gamma^{q+1}\to A^*)$. The [normal-deformation theorem](20261027-column-normal-deformation-obstruction.md) proves that a cubic class $z=xa\in\mathcal U_{D,3}$ lifts to first order along $D+t\Delta$ exactly when

$$
\boxed{
\nu_z(\Delta)=[\Delta z]=0
\quad\text{in}\quad
\mathcal C_{D,3}
=\frac{S_3\otimes A^*}{Dx(S_2\otimes A)}.
}
\tag{3}
$$

This quotient is essential. The target is dual to $\operatorname{Tor}_3^E(H/\operatorname{Ann}_H D,\mathbb C)_{q+3}$. At a generic point of the power stratum, all tangent directions $L^{s-1}\Lambda^2R$ lift, so the new information lies in the actual normal coefficient quotient.

The same theorem identifies its exact conormal image. If

$$
\mathcal W_D
=\operatorname{im}\partial\cap
(\operatorname{Sym}^2R\otimes K_D),
$$

where $\partial$ is the actual Cartan differential, then

$$
\operatorname{codim}\ker\nu_z
=\dim\Pi_z(\mathcal W_D),
\qquad \Pi_z(w)=-\langle a,w\rangle_{\mathrm{pol},\wedge}.
$$

This product is independent of representatives and of the full principal quadratic kernel. Its image is annihilated by $L^{s-1}$, exactly as required by duality with the coefficient normal space.

There is a smaller explicit leading test. At $D=L^s$, normalize the compatible cubic as $\xi=\tau\chi$, $h=\tau g$, and put $\Theta=vg_0$. The [leading normal theorem](20261027-leading-normal-tor-obstruction.md) gives the canonical operation

$$
\boxed{
\mathfrak o_\Theta(\eta)=[\eta g_0]
\in
H_2^{2q-4}(Q),
\qquad Q=\Lambda W/(D,\alpha,\beta).
}
\tag{4}
$$

It is independent of the ambient Koszul primitive of $\Theta$. An actual lift in direction $D_1+z\eta$ requires (4) to vanish; $D_1$ first enters the next coefficient of $\tau$ and cannot cancel this row. The target is dual to the **linear** strand $\operatorname{Tor}_2^{\Lambda W}(\operatorname{Ann}(D,\alpha,\beta),\mathbb C)_{q+3}$, distinct from the strand removed in the preceding batch. Moreover,

$$
\operatorname{rank}\nu_z\ge\operatorname{rank}\mathfrak o_\Theta,
\qquad
\mathfrak o_\Theta:
\frac{\Lambda^{q-4}W}{L^{s-1}W}longrightarrow H_2^{2q-4}(Q).
$$

The coefficient quotient is zero at $q=5$ and nonzero starting at $q=7$. Detection of every nonzero actual $\Theta$, or a sufficient rank estimate for this operation, is not yet proved.

## Faithful potential and the remaining layer

Full linearity gives a further precise restriction. The [Cartan generator theorem](20261027-cartan-cycle-generator-and-detection-gap.md) proves that the second Cartan cycle module of $J$ is generated in coefficient degrees $q+1$ and $q+2$. Consequently

$$
C_2(Q)=\operatorname{coker}
[v:S_1\otimes Q(-1)\to S_2\otimes Q]
$$

has socle only in exterior degrees $2q-4$ and $2q-5$. The canonical submodule $\mathcal L$ missed by multiplication to the top is level in degree $2q-5$. The leading normal operation vanishes exactly when $[g_0]\in\mathcal L_q$. Symbolic linear ideals show why the additional Cartan boundary generators cannot be discarded solely from the linear-resolution theorem; those examples are outside the actual three-generator coefficient family.

The [actual potential-elimination theorem](20261027-actual-invisible-potential-elimination.md) now removes the possible zero-class branch entirely. At a power column, one nonempty complex open of even $\alpha$ works for every $\beta$ and every homogeneous polynomial degree:

$$
\boxed{
vg\in S_{d+1}\otimes J_{q+1},\qquad
[g]=0\text{ in }C_d(Q)_q
\quad\Longleftrightarrow\quad vg=0.
}
$$

Compact conjugation makes the primitive pairing definite and separates $(D,\alpha)_{q+1}$ from its annihilator for real even coefficients. A maximal-rank minor promotes this separation to the complex open. If a potential vanishes in the quotient, the only term left after this even-ideal separation is a scalar polynomial times the linear class $[\beta v]$. Its unique lift to $J_{q+1}$ is a linear vector-Koszul cycle; central invertibility of $D$ makes that lift zero. The same finite-rank separation promotes the theorem to a nonempty full even-pair open $(D,\alpha)$, still uniformly for every $\beta$ and polynomial degree.

Thus nonzero actual residuals have nonzero potential classes. The only remaining leading-detection failure is a nonzero actual class in $\mathcal L_q$. The Cartan boundary pairing gives another necessary condition for such a failure: its cubic coefficients must have a nonzero exterior product with $J_{q+1}$. If all these products vanished, the top normal vanishing would annihilate both Cartan generator degrees, make $[g_0]=0$, and then force $\Theta=0$ by the new theorem.

## Stationary odd coefficient and normal product

For the actual constant secondary form $A_\beta=\beta M\beta$ on $V=\Lambda^{q-3}W/\mathbb CD$, the [effective-coefficient theorem](20261027-effective-odd-coefficient-and-stationary-kernel.md) proves

$$
\boxed{
\operatorname{rad}_{\rm coeff}(\beta M\eta+\eta M\beta)=D\Lambda^3W.
}
\tag{5}
$$

There is no additional linear translation gauge. The parity of $\dim V$ is also explicit: it is even precisely for $q=8u+3$ with $u\ge1$ having no adjacent binary ones. In every other odd degree the constant kernel has odd dimension at least one. Neither parity minimum is asserted to be attained.

At a maximum-rank odd coefficient, let $K=\ker A_\beta$ and $w_c=M(\beta c)$. Actual coefficient differentiation gives the exterior identity

$$
k w_c=c w_k\qquad(k,c\in K).
$$

Consequently both early compressed Schur rows vanish for **every** generic constant corank, not only corank one. The final raw row and the infinity condition are the remaining restrictions on a quadratic polynomial solution.

Full even-column variation has a different compression:

$$
\boxed{
\langle k,\dot A_\Delta c\rangle
=-\operatorname{top}(\Delta w_k w_c),
\qquad L^{s-1}w_k w_c=0.
}
\tag{6}
$$

Thus $k\wedge c\mapsto w_kw_c$ is an actual normal product, invariant under the full odd coefficient gauge (5). A nonzero product supplies a transverse even-column direction lowering constant corank by at least two. Its nonvanishing is unproved; when all products vanish, this entire first-order mechanism is stationary.

## Forced Gram discriminant

The [principal simplicity theorem](actual-principal-simplicity-and-forced-gram-divisor-20261027.md) changes the interpretation of the preceding Gram alternative. The full principal polynomial kernel has only scalar degree-zero endomorphisms. A constant nonzero Gram determinant would split its projection to the saturated actual image $N$ by an explicit degree-zero section. This is impossible for a proper nonzero image.

In particular, in the entire actual small-rank range $0<r\le q^2-9$, a generically nondegenerate Gram form must have a positive discriminant. Actual full fiber span also excludes a linear Plücker image when $r>h+1$. Hence in the established target interval and for odd $q\ge19$,

$$
\boxed{
2\le a\le h-1,
\qquad
2\le\deg\Delta_b=2(h-a)\le2h-4\le4q-6.
}
\tag{7}
$$

These inequalities hold independently of $N_1$. Thus excluding all positive Gram divisors cannot prove $N_1=0$: such a divisor is forced even in its absence. The previous all-codimension annihilator certificate $\Delta_bN\subseteq P$ remains valid. The next task needs a property of the module carried by the divisor that specifically follows from a surviving degree-one saturation class, or control of the generic Gram radical.

## Endpoint height and transport

The [triple-pencil theorem](symplectic-triple-pencil-transport.md) identifies the enhanced product equation on $\ker[J_a,J_b]$ with the actual first variation of the commutator under a change of its even denominator. It descends through both forced parameter and coefficient quotients. An invertible change of principal symbol inside $\operatorname{span}(I,J_a,J_b)$ preserves commutator rank exactly and transports the complete scalar equation space. It cannot improve the rank stratum by itself.

For the actual flag plane

$$
a=z_1\omega^{m-1},\qquad b=z_1z_2\omega^{m-2},
\qquad p=2m+1,\quad m\ge2,
$$

the [product-height theorem](symplectic-flag-plane-product-height.md) retains all six product blocks on the commutator kernel. Two independent blocks give

$$
\boxed{
\operatorname{codim}Z_{\langle a,b\rangle}^+
\ge\kappa+G_m,
\qquad
\frac{G_m}{\dim P_W^p}\longrightarrow\frac49,
\qquad \dim W=6m.
}
\tag{8}
$$

The same height implies an actual transverse denominator direction increasing commutator rank by at least $G_m$. This is a strict improvement over the earlier coupled bound on this flag family. That family contains a quadratic symbol and is already excluded generically; extension to the remaining high-symbol strata is unproved. Independence modulo all old scalar equations is not claimed.

## Critical free row

The [second Wick normal-map theorem](20261027-second-wick-row-pair-normal-map.md) strengthens the dependent-pair obstruction: dependence of the two free entries **modulo the core form** already forces corank at least $q^2-9$. A successful construction needs independent classes in that quotient for every carrier pair.

At a dependent-pair base $(f,0)$, the selected pair block is itself singular, with a literal $2q$-dimensional kernel. The full first normal form for the second entry $g$ factors through $\Lambda^2B/\langle\omega,f\rangle$. Its coupling of this canonical kernel to the complete base radical is exactly

$$
\operatorname{top}_B(ghb\,Z(Y)),
\qquad
\mathcal J=hZ(\ker M_2),
\qquad \omega\mathcal J=f\mathcal J=0.
$$

If this actual coupling has rank $r$, the full corank drops by at least $2r$. The size of $\mathcal J$ is unresolved. An unrestricted common-annihilator space or an uncorrected second-order compression cannot replace it.

## Primitive square moving kernel

Let $T=\mathbb C[z_1,\ldots,z_{3p-1}]/(z_i^2)$ and consider $h\mapsto h^2$ on $P_p(T)$. The [low-degree kernel theorem](20261027-primitive-square-low-degree-kernel.md) proves that every polynomial kernel field preserves each coordinate quadratic radical. A matching polarization argument then recovers the coefficient hyperplanes in every degree $d$ with $2d\le p-1$.

Such a field is tangent to the actual coefficient hyperplane arrangement. A positive-definite arrangement lemma excludes degree at most two, giving

$$
\boxed{
p\ge5\quad\Longrightarrow\quad
h\delta(h)\equiv0, \deg\delta\le2
\quad\Longrightarrow\quad\delta=0.
}
\tag{9}
$$

This removes quadratic moving kernels as well as fixed linear symmetries. A rational kernel could still clear denominators to a polynomial field of higher degree, so dominance is not proved. A separate [polar-map obstruction](20261027-primitive-square-polar-obstruction.md) excludes transforming the actual map into a cubic gradient in the same dimension: an invertible symmetrizer would contradict the scalar commutant and the distinct permutation representations of source and dual target.

## Secondary mixed division

For odd $q\ge29$, the [saturated-source theorem](saturated-source-mixed-division-certificate.md) gives a new sufficient certificate for growth of the correction annihilator. If a lower form $b\in E^{q-8}$ has its entire fourth exterior shadow in the actual source kernel $K$, then

$$
\boxed{
E^4b\subseteq K
\quad\Longrightarrow\quad
bH^{-1}(\eta tb)=0\quad(t\in E^4).
}
\tag{10}
$$

The proof retains the exact first correction, glues its decomposable divisibilities into one exterior form, and kills that form by the polarized source conormal relation. The resulting linear constraint on the actual odd coefficient has rank at least $\binom{q+7}{7}$ at the power witness. Projective incidence and rank openness exclude this saturation for all lower forms of border length at most

$$
T_q=\left\lfloor
\frac{\binom{q+7}{7}}{(q-8)(2q+5)+1}
\right\rfloor=\Theta(q^5)
$$

on a nonempty full-pair open. Thus any nonzero member of the actual mixed division space $Q_0$ in this border family proves $\epsilon_0\ge1$. Existence of such a member is unproved.

The same note proves the complete low relation statement for $(H,\eta)$ through total degree $2q-5$. It implies that the entire current conormal iteration is stationary when $\dim(K/HW)\le1$. Growth by this mechanism therefore requires collective extra-source products.

A separate [weighted-cycle theorem](weighted-source-product-cycle.md) packages those products as classes of $\beta(c,c')=c(d_{c'}+uc')$ for the odd weighted coefficient $F=\eta+uH$, with $u$ of weight five. Actual coefficient differentiation proves $E^4[\beta(c,c')]=0$ with an explicit primitive. Mixed division is equivalent to representing this class by a pure common $H,\eta$ cycle; it is weaker than making it a boundary. The exact dual test space is $\operatorname{Ann}(H)^{q+5}\cap\operatorname{Ann}(\eta)^{q+5}$, whose generation by the known fourth shadow is not proved.

## Remaining target

Full coefficient motion is now governed by the exact pair system (1), the normal map (3), and the leading actual Tor operation (4). The complete joint linear resolution and faithful potential theorem reduce the leading detection issue to the specified penultimate-level submodule. A useful next step is to exclude its intersection with the actual residual image, or to detect the surviving cross-products through another block of the full normal map. For constant secondary corank, the corresponding target is nonvanishing of the normal product (6).

The Gram route must use more than the existence of a low-degree divisor, which is now proved unavoidable. Endpoint transverse rank growth must reach the high-symbol strata, critical row coupling must be bounded on its exact full-kernel image, and the primitive square route must control higher polynomial kernel fields. These are distinct unresolved mechanisms toward the original universal RC target.
