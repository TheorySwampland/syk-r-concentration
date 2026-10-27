# Residual quotient and coefficient continuation

Date: 2026-10-27. Author: Lacia research team.

The exact [Physics Atlas #39 proposition](../input/39-syk-r-charge-concentration.md) remains **neither proved nor refuted**. Its full quantifiers over odd $q\ge3$, every $N\ge q$, and full complex coefficient spaces remain the objective. This batch proves that a substantial part of the ambient normal-failure module is unavoidable, constructs it explicitly, and then excludes it from actual residual placement in every polynomial degree. It also strengthens full-coefficient potential faithfulness and excludes rank-three linear saturation. No complete RC range is added. The new results await independent review.

The [unit entry](../ENTRY.md) was reread in full. Work used general arguments, without finite exterior instances, enumeration, or numerical rank certificates, and kept independent review to the requested minimum. The preceding state is the [Cartan endpoint and actual rank continuation](continuation-20261027-cartan.md).

## Forced penultimate module

Take $q=2s+3\ge7$, $\dim W=N=3q-3$, $D=L^s$, $F=\Lambda W/(D)$, $I=(\alpha,\beta)F$, and $Q=F/I$, with coefficient degrees $q-1,q$. Put $T=2q-4$.

The [deleted-socle theorem](20261027-forced-socle-in-deleted-joint-quotient.md) shows that the proposed deleted-socle vanishing is false on the generic actual coefficient fiber:

$$
\boxed{\dim\operatorname{Soc}(Q/(e))_{T-1}
\ge\binom N{q-3}-1.}
\tag{1}
$$

After deleting $e$, write $L=ef+L_U$ and $F/(e)=B\otimes\Lambda(f)$, where $B=\Lambda U/(L_U^s)$ has top degree $T-1$. The established top joint injection makes the four coefficient images independent in $B_{T-1}$. All four give socle classes: $U$ kills that degree and multiplication by $f$ puts them into the coefficient ideal. A lower-shadow argument proves that the entire pure $B_{T-1}$ survives in $Q/(e)$. Thus the same top injection used earlier actually forces this obstruction.

The [symplectic-contraction theorem](20261027-symplectic-contraction-penultimate-module.md) makes it explicit in every positive polynomial degree. Let $\lambda(v)$ be the symplectic dual covector satisfying $\iota_{\lambda(v)}L=v$. Then

$$
\boxed{
\mathfrak c_d:C_d(I)_r\hookrightarrow C_{d+1}(Q)_{r-1},
\qquad[k]\longmapsto[\iota_{\lambda(v)}k]
}
\tag{2}
$$

is injective for all $d\ge0$ and all exterior degrees. The identity $\iota D=s\,vL^{s-1}$ makes the map well defined, and it is an odd exterior-module map. On the top degree, the source is torsion-free over the polynomial ring, while evaluation at the generic vector reduces injection to survival of the pure $B_{T-1}$. Levelness of every $C_d(I)$ then gives injection in all degrees.

Its image is level of top degree $T-1$. In the quadratic potential degree it gives

$$
\boxed{
C_1(E)_2\oplus C_1(E)_1\hookrightarrow\mathcal L_q,
\qquad
\dim\mathcal L_q\ge N\binom N2-N+N^2-1,
}
\tag{3}
$$

where $E=\Lambda W$ and $\mathcal L_q=\{c\in C_2(Q)_q:E_{q-4}c=0\}$. Ambient vanishing of $\mathcal L_q$ is therefore not a valid generic target at the power coefficient.

## Actual residuals avoid the constructed module

The [primitive-separation theorem](20261027-primitive-separation-and-contraction-exclusion.md) treats the actual deleted symplectic space $U$ of dimension $3q-5$. With $D_U=L_U^s$ and independent coefficient degrees

$$
\deg(a,b,c,d)=(q-2,q-1,q-1,q),
$$

it proves that the full map

$$
(x,y,z,w,t)\longmapsto
D_U(D_Ux+ay+bz+cw+dt)
$$

from $E_U^3\oplus E_U^2\oplus U\oplus U\oplus\mathbb C$ is generically injective. In particular,

$$
\boxed{
(D_U,a,b,c,d)_q\cap\operatorname{Ann}(D_U)_q=0.
}
\tag{4}
$$

The witness comes from the established one-deletion theorem at parameter $q-2$, extended by six symplectic dimensions. Above the endpoint, a common Lefschetz factor reduces the composite to a central isomorphism. At the endpoint, an explicitly supported exterior perturbation lifts its unique source relation; this is a symbolic deformation argument.

For an actual potential $g$ with $Dvg=0$, evaluation at a generic vector and deletion force its representative into the pure primitive degree-$q$ space on $U$. If $[g]$ belongs to (2), its pure component also belongs to the ideal in (4). Hence it is zero. This proves, on one coefficient open and simultaneously for every polynomial degree $\ell$,

$$
\boxed{
\bigl(\operatorname{Ann}_{C_\ell(E)}D\bigr)_q
\hookrightarrow
C_\ell(Q)_q\big/
\mathfrak c_{\ell-1}\bigl(C_{\ell-1}(I)_{q+1}\bigr).
}
\tag{5}
$$

Only the $D$-annihilator placement is needed; the residual need not annihilate $\alpha$ or $\beta$ for this exclusion. The actual compatible normal forms satisfy additional equations.

The quotient after removing the constructed image has the explicit presentation

$$
\frac{S\otimes E}{(v,D,\alpha,\beta,\iota\alpha,\iota\beta)}.
$$

At the generic vector it becomes

$$
\bigl(B/(\alpha_0,\alpha_1,\beta_0,\beta_1)\bigr)\otimes\Lambda(f).
$$

This four-coefficient quotient has not been proved level. Equation (5) removes the specified unavoidable submodule, not every possible remaining part of $\mathcal L_q$.

## Full coefficient faithfulness

The separate [even-placement theorem](20261027-even-placement-faithfulness.md) promotes plain faithfulness to one nonempty open of arbitrary full triples $(D,\alpha,\beta)$:

$$
\boxed{
\bigl(\operatorname{Ann}_{C_d(E)}D\bigr)_q
\hookrightarrow C_d(E/(D,\alpha,\beta))_q
\qquad(d\ge0, q\ge7).
}
\tag{6}
$$

At one fixed deleted vector, the finite coefficient map $(c,u,t)\mapsto\overline D(\overline D c+\overline\alpha u+\overline\beta t)$ has full source rank at the witness supplied by (4). Its nonzero maximal minor gives the full-triple open. For each such triple the minor also works at a generic vector, which makes the proof simultaneous in every polynomial degree.

Compared with the preceding faithful-potential theorem, (6) assumes only even-column placement. Its odd coefficient is generic, whereas the earlier joint-annihilator result allowed every odd coefficient on its specified even-coefficient open. The power-specific quotient in (5) is not promoted by inventing a contraction operator for arbitrary $D$.

## Two actual normal connections

The [relative Tor theorem](20261027-relative-tor-normal-connection.md) proves a new unrestricted pair injection

$$
\alpha E_{q-2}\oplus\beta E_{q-3}\hookrightarrow E_{2q-3}.
$$

Its witness uses $\alpha=L^{s+1}$ and a primitive coefficient tensor with incidence slope below $1/3$. Combining this open with the existing coefficient sequence identifies the pure-column normal tests and the residual with opposite ends of one actual connecting map:

$$
0\to\operatorname{Tor}_4(Q)_{2q-1}
\to\operatorname{Tor}_3((\alpha,\beta)F)_{2q-1}
\xrightarrow{\psi_3}\operatorname{Tor}_2(DE)_{2q-1}
\to\operatorname{Tor}_3(Q)_{2q-1}\to0.
\tag{7}
$$

The pure-column target dual is exactly $\ker\psi_3$. Its first variation is the actual map $[Z]\mapsto[D_1Y]$, where the lift satisfies $\partial Z_B=DY$ in $E/(\alpha,\beta)$. Thus the necessary Cartan test equation remains present. Nonzero kernel and cokernel do not establish a nonzero variation pairing.

The [mixed transgression theorem](20261027-mixed-cartan-transgression-and-reduced-radical.md) removes the compulsory principal pointwise kernel from the other completion obstruction. The second mixed Cartan lift has an exact middle-term criterion with target

$$
\boxed{
K_z^*\cong
\left(\ker(\beta D^{-1}\beta)/\mathbb CD\right)^*.
}
\tag{8}
$$

The first completion row forces a literal primitive identity that kills the principal part. The reduced constant secondary kernel in (8) remains; neither it nor the transgression on the desired tests is proved zero.

## Linear endomorphism and saturation

The [principal-endomorphism theorem](actual-linear-endomorphism-and-rank-three-saturation-20261027.md) identifies every degree-one endomorphism of the full principal kernel:

$$
\boxed{
\operatorname{End}^1(\mathscr K_\gamma)\cong E_{q-1},
\qquad T_c(a)=x\Gamma^{-1}(ca).
}
\tag{9}
$$

The full linear resolution proves exhaustion, and the actual principal pairing makes every such operator self-adjoint. Together with simplicity in degree zero and the absence of negative-degree endomorphisms, this gives no nonzero skew-adjoint endomorphism in degree at most one.

For the saturated actual image $N$, a linear section in rank three defines an alternating determinant pairing. Pulling it back to $\mathscr K_\gamma$ gives a nonzero skew-adjoint map of degree $3-a$, where $\det N=S(-a)$. The established Plücker bound makes $a\ge2$ when $r=\dim bH_\gamma^q>4$, a contradiction. Thus

$$
\boxed{\operatorname{rank}N=3,\quad r>4\quad\Longrightarrow\quad N_1=0.}
\tag{10}
$$

No Gram nondegeneracy is used. More generally $j\le h-2$ independent linear sections force $a\le2h-j-4$. In the quadratic Gram-divisor branch this gives $\operatorname{rank}_K(SN_1)_K\le h-3$. A surviving linear saturation defect in the target interval now requires $h\ge4$; higher-rank exclusion and the projected $9\rho$ bound remain open.

## Constant-kernel transport

For a generic full pair $(D,\beta)$, the [commuting-transport theorem](20261027-full-pair-commuting-kernel-transport.md) packages the actual mirror equations into contraction of one fixed alternating three-form on $E^{q-3}\oplus E^q$. Differentiating constant-rank stationarity produces a faithful commuting family of symplectically self-adjoint operators containing the identity.

Its exterior-specific consequence is

$$
\boxed{
[C_a,C_b]=F_aF_b^*-F_bF_a^*,
\qquad
\operatorname{rank}[C_a,C_b]
\le2\left(\binom N{q-3}-\kappa-1\right)
<\tfrac14\binom Nq,
}
\tag{11}
$$

for actual stationary kernel sources, with $C_a=D^{-1}(a\cdot)$ and $F_a([c])=[C_a,C_c]\beta$. All maps use the same coefficient pair and preserve the odd-coefficient and scalar-source gauges. A sufficiently strong incompatible commutator estimate is still missing. The generic full-pair corank here may be smaller than the power-family corank.

## Critical construction obstruction

The [body-quotient isotropy theorem](20261027-second-wick-body-quotient-isotropy.md) shows that the previous many-row rank gain cannot close its common-first-factor family. If a carrier subspace of dimension $(q+1)/2$ becomes isotropic after deleting one body line, then the full second compound has

$$
\boxed{
\operatorname{corank}M_2
\ge\frac{q-1}{2(q-2)}\binom{2q-1}{q-3}.
}
\tag{12}
$$

The proof uses a literal source subspace whose image lies in a smaller target subspace. The bound is exponential and exceeds the critical allowance for every odd $q\ge5$. It applies to arbitrary cores and arbitrary second entries whenever all first entries share a linear body factor. The earlier normal minor remains correct, but this family retains too much kernel after the rank increase. A successful next construction must break this quotient isotropy.

## Projected-power determinant

For the primitive square map in the Boolean algebra with $3p-1$ variables, the [Vandermonde theorem](20261027-projected-power-vandermonde.md) considers

$$
h(a)=\pi_p\left(\left(\sum_i a_i z_i\right)^p\right),
\qquad M(a):k\longmapsto h(a)k.
$$

Transposition eigenspace defects force a determinant factor along every collision hyperplane. Their total degree exactly fills the determinant degree, giving

$$
\boxed{
\det M(a)=c_p\prod_{i<j}(a_i-a_j)^{\kappa_p},
\qquad
\kappa_p=\frac1{2p-1}\binom{3p-3}{p-1}.
}
\tag{13}
$$

The scalar $c_p$ is **not proved nonzero**. Consequently every distinct-weight configuration is a witness if it is nonzero, while the entire family is singular if it is zero. The exact singular-Dunkl identity has a two-sided reflection term and does not transport the kernel. A leading-weight degeneration retains coupled equations rather than a proved smaller determinant. This is an explicit new candidate, not a rank certificate.

## Weighted source limitation

The [weighted source theorem](weighted-source-projection-and-quartic-test.md) determines the source projection for $F=\eta+uH$, with $u$ of weight five. Its image in $Q=E/(H,\eta)$ is zero below degree $q-4$, equals the reduced secondary kernel there, and equals all of $Q$ above it. All interior weighted cohomology dimensions are therefore determined by $Q$; only the endpoint dimensions retain the unknown secondary corank.

The quartic-annihilation condition tests exactly the pure part $T$ of the fourth radical shadow. One has $\Delta_4\subset T$, $\dim(T/\Delta_4)\le1$, and $KT=0$. The possible extra direction comes from the source boundary $\eta$. Thus actual source products already pass this entire quartic test; it supplies no additional restriction through this projection argument. Mixed division still needs a relation beyond the forced denominator in the previously identified quadratic multiplication kernel.

## Remaining target

The residual route now has a faithful quotient after removing an explicit unavoidable ambient submodule. Its remaining four-coefficient quotient, or another full normal block, must detect any surviving actual residual. The relative Tor map and reduced mixed transgression give exact formulations for that task.

The projected-power route has one scalar nonvanishing problem; the principal route has a rank-four-and-higher saturation problem; and the critical Wick route requires a family without body-quotient isotropy. These are substantive remaining requirements toward the unchanged universal proposition, rather than consequences of the results above.
