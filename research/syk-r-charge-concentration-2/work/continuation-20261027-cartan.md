# Cartan endpoint and actual rank continuation

Date: 2026-10-27. Author: Lacia research team.

The exact [Physics Atlas #39 proposition](../input/39-syk-r-charge-concentration.md) remains **neither proved nor refuted**. The objective still includes every odd $q\ge3$, every $N\ge q$, and the full complex coefficient spaces. This batch proves uniform levelness for the Cartan quotients of one even coefficient, identifies the actual joint-coefficient endpoint by explicit kernel maps, and constructs a simultaneous critical Wick rank increase. It also strengthens the primitive-square obstruction, the Gram residue condition, and the secondary common-annihilator test. No complete RC range is added. The new results await independent review.

The [unit entry](../ENTRY.md) was reread in full. Work used general arguments, without finite exterior instances, enumeration, or numerical rank certificates, and kept independent review to the requested minimum. The preceding state is the [full coefficient normal continuation](continuation-20261027-normal.md).

## Uniform Cartan levelness

Let $E=\Lambda W$, $\dim W=2n$, $1\le s\le n$, and $F=E/(L^s)$ for a symplectic form $L$. Write $v$ for the universal vector and

$$
C_d(F)=\operatorname{coker}\left[v:S_{d-1}\otimes F(-1)\to S_d\otimes F\right],
\qquad T=n+s-1.
$$

The [Cartan-level theorem](20261027-symplectic-quotient-cartan-level.md) proves

$$
\boxed{\operatorname{Soc}C_d(F)\text{ is concentrated in degree }T
\qquad\text{for every }d\ge0.}
\tag{1}
$$

Full linearity of $\operatorname{Ann}(L^s)$ first restricts the possible socle degrees to $T,T-1$. A new deletion criterion removes the second degree: evaluate a polynomial socle representative at a constant vector $e$, use $\operatorname{Soc}(F/(e))_{T-1}=0$, and then apply the lower vector-Koszul exactness. The actual deletion is

$$
F/(e)\cong\bigl(\Lambda U/(L_U^s)\bigr)\otimes\Lambda(f),
\qquad \dim U=2n-2,
$$

which is level of degree $T$ for every nonzero $e$.

The theorem also holds on one nonempty open of **arbitrary** even coefficients $D\in E_{2s}$, simultaneously for every $d$. Maximal ranks of the deleted coefficient maps and the penultimate socle map are open conditions over the proper parameter $\mathbb P(W)$. Their failures project to closed coefficient loci missing $L^s$. Central invertibility supplies the remaining lower exactness. This gives a single full-coefficient open without intersecting infinitely many degree-dependent opens.

Equivalently, every Cartan cycle module of $\operatorname{Ann}(D)$ is generated in its bottom coefficient degree $n-s+1$ on that open. General ideals with linear resolutions need not have this stronger property.

## Exact joint-coefficient endpoint

In the actual column setting, take $q=2s+3\ge7$, $\dim W=3q-3$, $D=L^s$, and

$$
F=E/(D),\qquad Q=F/(\alpha,\beta),\qquad
\deg\alpha=q-1,\quad\deg\beta=q,
\qquad T=2q-4,\quad h=q-4.
$$

The [coefficient-quotient theorem](20261027-coefficient-quotient-and-normal-endpoint.md) retains the actual internal direct sum $\alpha F\oplus\beta F$. For every polynomial degree it proves the exact sequence

$$
\boxed{
0\to C_d(R_\alpha)\langle q-1\rangle
\oplus C_d(R_\beta)\langle q\rangle
\xrightarrow{(\alpha,\beta)} C_d(F)\to C_d(Q)\to0,
}
\tag{2}
$$

where $R_\alpha=E/(D,E_{\ge q-2})$ and $R_\beta=E/E_{\ge q-3}$. The possible tensor correction occurs only above the top degree, where it is removed by the surjective top Tor map. Thus (2) is more than formal right exactness.

For $A=C_2(E)$, $P=C_2(F)$, and $M=C_2(Q)$, put

$$
K=P_{\le q-3}\langle q-1\rangle
\oplus A_{\le h}\langle q\rangle.
$$

Both $K$ and $P$ are level of top degree $T$, and (2) becomes $0\to K\to P\to M\to0$. The penultimate socle of $M$ is exactly the kernel of the induced map

$$
H_y^1(K;T)\longrightarrow H_y^1(P;T),
\qquad H_y^1(V;T)=\frac{W^*\otimes V_T}{yV_{T-1}}.
$$

The leading-normal failure space $\mathcal L_q=\{c\in M_q:E_hc=0\}$ is exactly

$$
\boxed{
\ker\left[
\frac{\operatorname{Hom}(E_h,P_{q-3}\oplus A_h)}{\mu(P_1\oplus A_0)}
\longrightarrow
\frac{\operatorname{Hom}(E_h,P_T)}{\lambda_P(P_q)}
\right],
}
\tag{3}
$$

where the map is induced by $(\alpha,\beta)$ and $\mu$ retains the odd-summand sign. This describes the endpoint through the known power quotient and the actual coefficient images; it assumes no splitting.

The ambient placement of residual potentials is $(\operatorname{Ann}_{C_2(E)}(D,\alpha,\beta))_q$. The preceding faithfulness theorem injects this space into $M_q$. The compatible normal forms impose additional equations, so the remaining target is their intersection with (3), not the vanishing of an arbitrary abstract module. The algebraic statements promote to one nonempty full-triple coefficient open using (1) and the established joint opens.

## Pure column obstruction and missing lift

The [pure-column theorem](20261027-pure-column-symbol-obstruction.md) gives a second necessary obstruction for the actual cubic residual $\Theta=vg_0$. With $K=\operatorname{Ann}(\alpha,\beta)$ and $Z_3$ the polynomial vector cycles, it is

$$
\boxed{
D_1\longmapsto[D_1\Theta]\in
\operatorname{coker}\left[D:Z_3^{q+1}(K)\to Z_3^{2q-2}(K)\right].
}
\tag{4}
$$

Every actual first-order lift along the pure-$W$ variation $D+tD_1$ kills (4). Its exact dual tests satisfy $DY=\partial Z$ modulo $(\alpha,\beta)$; arbitrary tensors of the correct degree are not permitted tests.

For $q\ge7$, a representation-theoretic separation lemma proves that all double contractions of $P\in E_{2q+2}$ have zero projection to the pure-column normal dual if and only if $P$ is a scalar multiple of $L^{q+1}$. The identity $v\Theta=0$ excludes that scalar exception for a nonzero cross-product $\Theta j$. Thus a residual missed by the leading normal operation has a nonzero projected double-contraction product. **Realizing that product by an actual dual test remains unproved.**

The [mixed Cartan lift note](20261027-bottom-cartan-test-and-mixed-lift.md) explains the missing step. Bottom joint-annihilator Cartan cycles give only the leading $z\eta$ detector and have zero pure-$W$ conormal component. An additional full-column test must solve

$$
\partial_Ww_0+zw_1=0,\qquad
\partial_Ww_1+zw_2=0
$$

with all coefficients in the actual cohomological column kernel. The note gives both obstruction quotients. Neither linearity of the literal joint ideal nor the degree match solves these equations. At $q=5$, the full normal coefficient quotient is empty and the proposed contraction detector has no application.

## Simultaneous critical Wick rank increase

The [many-row normal-minor theorem](20261027-second-wick-many-row-normal-minor.md) constructs one actual base and one simultaneous perturbation for the second Wick block, for every odd $q\ge5$, with

$$
\boxed{
\operatorname{rank}\mathcal N\ge2(q-1)(q-2),
\qquad
\operatorname{corank}M_2(\beta_\tau)
\le\operatorname{corank}M_2(\beta_0)-2(q-1)(q-2)
}
\tag{5}
$$

for generic $\tau$. Each carrier pair contributes a literal kernel space of dimension $2q-4$ and an opposite primitive space with a nondegenerate cross pairing. All sources belong to the same base radical. Exact carrier cancellation removes the cross-pair terms; matching differences give the nonzero diagonal coefficients. A Schur complement on the full base radical turns this first normal minor into the actual rank increase.

Every perturbed free-row pair is independent modulo its own core form. The [double-root compatibility theorem](20261027-double-root-core-compatibility.md) proves that the same structured core retains all product Lefschetz inverses, the product-line first common radical, and the zero second common radical. The proof extends the Boolean matching argument to its one repeated coefficient root. The base corank in (5) remains unbounded, so this is not yet a complete critical witness.

## Primitive square and endpoint incidence

For the primitive square map on the Boolean algebra with $3p-1$ variables, the [cubic-kernel theorem](20261027-primitive-square-cubic-kernel.md) proves

$$
\boxed{p\ge7\quad\Longrightarrow\quad
h\delta(h)\equiv0,\ \deg\delta\le3\quad\Longrightarrow\quad\delta=0.}
\tag{6}
$$

The new ingredient classifies cubic norm-preserving vector fields tangent to an essential real hyperplane arrangement: their space has dimension $\binom c2$, where $c$ is the number of irreducible components. The actual coefficient arrangement is irreducible, so it has no such field. Quartic and higher fields remain open.

Independently, the [coordinate-plane theorem](20261027-primitive-square-coordinate-plane.md) constructs every coordinate $r$-plane in the square image whenever $r\ge2$ and $p\ge8r-13$. Four-variable orthogonal harmonic factors kill the cross products while retaining each specified coordinate square. Consequently there is no output equation of degree at most $r$; in particular no quadratic output relation exists for any $p\ge3$. This does not establish dominance.

For the symplectic endpoint, the [global three-plane theorem](symplectic-global-three-plane-normal-incidence.md) makes the complete enhanced quadratic equation space equal to the actual rank-normal image. If its dimension is $k$, its coefficient height is $h$, and the commutator rank is $\kappa$, the parameter rank stratum has codimension at least $k$. The sufficient global criterion for endpoint corank at most three is

$$
\kappa+k+h\ge2\dim Y-6
$$

on every remaining stratum. The [nested higher-symbol theorem](symplectic-nested-high-symbol-product-height.md) proves an additional height and actual denominator rank gain on a family with no quadratic direction. The gain is exponential when its symbol level is proportional to the ambient parameter and remains cubic at the upper endpoint. These symbols are still paired; other global components remain uncontrolled.

## Gram residue and stationary mirror family

The [linear-saturation theorem](actual-linear-saturation-and-gram-residue-20261027.md) separates the projection divisor from the forced orthogonal divisor. With $P=b\mathscr K$, $\overline P=P^{**}\subset N$, determinant inclusion $\sigma$, and the two actual Gram determinants, one has

$$
\boxed{
\Delta=\sigma^2\overline\Delta,
\qquad (\sigma\overline\Delta)N\subset P,
\qquad \deg\overline\Delta\ge2
}
\tag{7}
$$

in the proper-image, generically nondegenerate branch. The annihilator is sharper than the old $\Delta N\subset P$ and still covers higher-codimension defects. Every nonzero linear saturation vector has a genuine cyclic hypersurface residue in an actual Gram cokernel. A vector in $\overline P_1$ has a minimal denominator $d_z\mid\overline\Delta$ and an actual principal lift $bk_z=d_z z$.

The theorem also excludes $N_1$ when $\operatorname{rank}N=2$ and $\dim bA>3$, without assuming Gram nondegeneracy. Higher ranks and the projected $9\rho$ estimate remain open; a positive Gram divisor by itself is not diagnostic of linear saturation.

For the constant secondary kernel, the [mirror-cycle theorem](20261027-mirror-cycle-zero-product-family.md) identifies its zero normal-product branch with an exact coupled coefficient family. If $\widetilde K$ is the unreduced source kernel and $Z=M\beta\widetilde K$, then $ZZ=0$ is equivalent to persistence of the fixed sources along $D_t=\sum t_i a_i$, $\beta_t=\sum t_i z_i$. On a nonempty parameter open both $\widetilde K$ and $Z$ stay fixed and the lower gap persists. Their distinguished boundary lines move together. This characterizes the branch but does not exclude it. Every odd coefficient already lies in a nine-dimensional square-zero space, so the mirror and source relations cannot be discarded.

## Quadratic test for secondary mixed division

For odd $q\ge29$, the [common-annihilator theorem](common-annihilator-quadratic-generation.md) takes the same actual $H\in E^{q-5}$ and $\eta\in E^q$, with $H:E^{q+1}\to E^{2q-4}$ invertible. The quotient $E/(H,\eta)$ has socle only in degrees $2q-6,2q-5$. Frobenius duality gives

$$
\boxed{
\operatorname{Ann}(H,\eta)^{q+5}
=E^2\operatorname{Ann}(H,\eta)^{q+3}.
}
\tag{8}
$$

This generates the entire mixed-division test space, rather than only a selected correction image. On a compatible generic open it also has zero intersection with $(H,\eta)^{q+5}$, by an actual injection $\eta H:E^{10}\hookrightarrow E^{2q+5}$.

Writing $J=(H,\eta)$, membership in the mixed-product ideal now has the exact quadratic test

$$
x\in J^{2q-8}\quad\Longleftrightarrow\quad E^2x\subset J^{2q-6}.
$$

For the actual source-product space $V=K^2$, let $\mu_2(x)(t)=[tx]$ in $E^{2q-6}/J^{2q-6}$. The divisor space is exactly

$$
\boxed{Q_0\cong\ker\mu_2/(K^2\cap H E^{q-3}).}
\tag{9}
$$

A relation beyond the forced denominator is still needed. The ambient annihilator in (8) has not been identified with the selected correction $\Delta_2$. The separate [compact-sign theorem](common-annihilator-compact-sign.md) proves that both signs survive on the full actual test space for every odd coefficient, even after adding its compact conjugate. Restriction to that space alone cannot supply definiteness.

## Remaining target

The leading cubic route now has an explicit coefficient-extension kernel (3) and a distinct pure-column obstruction (4). The next useful step is either an actual residual exclusion from (3), a deleted joint-socle theorem, or a corrected mixed Cartan lift realizing the nonzero contraction product. None follows from single-coefficient levelness alone.

The critical Wick route needs an absolute corank estimate on a coefficient compatible with its new simultaneous normal minor. The endpoint route needs control of all remaining three-plane strata, and the square-map route needs a mechanism beyond bounded-degree fields. Gram residues must be excluded using their actual source lift, while mixed division must produce a kernel beyond the denominator in (9). These remain distinct paths toward the unchanged universal proposition.
