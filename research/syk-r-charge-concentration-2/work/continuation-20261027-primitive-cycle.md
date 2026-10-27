# Primitive cycle and actual incidence continuation

Date: 2026-10-27. Author: Lacia research team.

The exact [Physics Atlas #39 proposition](../input/39-syk-r-charge-concentration.md) remains **neither proved nor refuted**. The objective retains every odd $q\ge3$, every $N\ge q$, and the full complex coefficient spaces. This batch gives an explicit parametrization and full polynomial resolution of primitive universal-vector cycles. It also classifies quadratic endomorphisms of the actual principal kernel, refines the same-coefficient source-plane incidence, and excludes one proposed positivity argument for the projected-power determinant. No complete RC range is added. The new results await independent review.

The [unit entry](../ENTRY.md) was reread in full. All arguments are general; no finite exterior instance, enumeration, or numerical rank certificate was used. The preceding state is the [residual quotient and coefficient continuation](continuation-20261027-contraction.md).

## Primitive vector cycle

Let $W$ be symplectic of dimension $N=2n$, let $2\le p\le n$, and put

$$
S=\operatorname{Sym}(W^*),\qquad P^p=\ker\Lambda\subseteq\Lambda^pW,
\qquad A=v\wedge-,\qquad B=[\Lambda,A],\qquad\rho_v=AB.
$$

The [explicit homotopy theorem](20261027-primitive-vector-cycle-homotopy.md) identifies the entire polynomial module

$$
Z_d=\{\Theta\in S_d\otimes P^p:A\Theta=0\}:
\qquad
\boxed{Z_0=Z_1=0,\qquad Z_d=\rho_v(S_{d-2}\otimes P^p)\quad(d\ge2).}
\tag{1}
$$

In Darboux coordinates, introduce

$$
a=\sum_i(\partial_{x_i}\iota_{e_i^*}+\partial_{y_i}\iota_{f_i^*}),
\qquad
b=\sum_i(f_i\wedge\partial_{x_i}-e_i\wedge\partial_{y_i}).
$$

The uniform operator identities give $Ba\Theta=0$, $\Lambda ba\Theta=0$, and

$$
ABba\Theta=(d+p-2)(N+d-p)\Theta.
$$

Hence the preimage has the explicit degreewise linear choice

$$
\boxed{H_\Theta=\frac{ba\Theta}{(d+p-2)(N+d-p)},\qquad\Theta=\rho_vH_\Theta.}
\tag{2}
$$

This proves surjectivity onto the primitive vector-cycle module. The earlier symbol-kernel theorem then supplies the exact ambiguity

$$
H'-H=BH_++\pi_p(vH_-),
\qquad
H_\pm\in S_{d-3}\otimes P^{p\pm1},
$$

with the $P^{p+1}$ term omitted at $p=n$. Thus the new result does not infer an image theorem merely from the old kernel theorem.

Put $t=N-p$ and $F=\Lambda W/(L^{n-p+1})$. The full minimal polynomial resolution is

$$
\boxed{
0\longrightarrow S(-t-2)\otimes F_0\longrightarrow\cdots
\longrightarrow S(-3)\otimes F_{t-1}
\longrightarrow S(-2)\otimes F_t
\longrightarrow Z\longrightarrow0.
}
\tag{3}
$$

Every free differential is multiplication by the same universal vector. The final generator map is $\rho_v$ under $F_t\cong P^p$, and

$$
\beta^S_{i,i+2}(Z)=\binom N{p+i}-\binom N{p-2-i}
\qquad(0\le i\le N-p).
\tag{4}
$$

For an actual potential $g$ with primitive residual $\Theta=vg$, ambient Koszul exactness retains its gauge explicitly:

$$
g=BH_\Theta+vc.
$$

In the power-column setting $N=3q-3$, $p=q+1$, a quadratic potential has cubic residual and therefore a **linear** primitive parameter

$$
\boxed{H_\Theta=\frac{ba\Theta}{(q+2)(2q-1)}\in S_1\otimes P^{q+1}.}
\tag{5}
$$

This includes $q=5$. It parametrizes the entire ambient even-placement module; the actual coefficient-image, odd-annihilator, and mixed normal-form conditions remain additional equations. The older compatible normal form already provided a constrained linear parameter for its particular image. The canonical parameter satisfies $aH=bH=0$, and its cubic hook space identifies with the previously retained $\operatorname{Tor}_2(DE)_{2q-1}^*$. Imposing $\alpha\Theta=\beta\Theta=0$ is exactly the old kernel $\ker\psi_3^*$, so the parametrization does not by itself shrink that source or produce a new normal detector.

## Quadratic principal endomorphism

For the balanced principal coefficient on $\dim R=3q-2$, let $\mathscr K$ be the full principal kernel, let $Q=\Lambda R/(\gamma)$, and put $W_0=\mathscr K_2\cong Q^{2q-2}$. The scalar quadratic generator remains included. The [quadratic endomorphism theorem](actual-quadratic-endomorphism-and-skew-wedge-20261027.md) proves

$$
\boxed{
\operatorname{End}^2(\mathscr K)
\cong (W_0\otimes W_0)/\operatorname{im}\mu,
\qquad
\mu:\Lambda^{q-2}R\longrightarrow\Lambda^2W_0.
}
\tag{6}
$$

On literal constant cycles, the relation is the alternating form $\mu(c)(a,a')=\operatorname{top}(a'ac)$. It acts trivially because the actual section satisfies $xa=0$. The full linear resolution proves that these are all relations.

With $B$ the principal symmetric pairing,

$$
\operatorname{End}^2(\mathscr K)_{\mathrm{sym}}\cong\operatorname{Sym}^2W_0,
\qquad
\operatorname{End}^2(\mathscr K)_{\mathrm{skew}}\cong\Lambda^2W_0/\operatorname{im}\mu.
\tag{7}
$$

Thus every skew operator is a constant linear combination of

$$
a\longmapsto B(v,a)u-B(u,a)v,
\qquad u,v\in\mathscr K_2.
$$

Independent $u,v$ give generic rank exactly two. A dimension comparison also proves that commutators of degree-one endomorphisms form a proper subspace of (7). Some individual rank-two wedges lie outside that commutator span.

The same low-rank obstruction persists after requiring factorization through the actual coefficient map $\beta:\mathscr K\to N$. Two constant functionals independent on $N$ give an alternating map $\chi:N\to N^*$ whose pullback $\alpha\beta^*\chi\beta$ is such a rank-two wedge. Consequently neither a universal rank floor above two nor factorization through $\beta$ alone can extend the preceding rank-three saturation exclusion.

For rank four with $\det N=S(-3)$, the unresolved saturation argument requires the specific determinant origin

$$
\chi(n)(n')=\det(z,p,n,n'),\qquad z\in N_1,\ p\in P_2.
$$

An arbitrary constant wedge does not supply this linear section or this determinant expression. In the nondegenerate quadratic-Gram branch, the minimal denominator-clearing lift of a hypothetical linear section is a primitive actual quadratic or cubic vector. Its scalar denominator appears only after projection by the coefficient map; dividing it does not produce a polynomial linear principal lift. The new classification and this primitive-lift constraint preserve the remaining determinant-origin problem.

## Same-coefficient source-plane incidence

Fix a central-invertible $D$ on $\dim W=3q-3$, and write

$$
X=\Lambda^{q-3}W,\qquad B_0=\Lambda^qW,
\qquad C_a=D^{-1}(a\wedge-),\qquad
\Omega_D(u,v)=\int_W Duv.
$$

The [source-plane incidence theorem](20261027-source-plane-rank-incidence.md) first proves the full exterior centroid lemma. Its consequence is

$$
\boxed{\{a\in X:\beta C_a\beta=0\text{ for every }\beta\in B_0\}=\mathbb CD.}
\tag{8}
$$

For a plane $P=\langle D,a,b\rangle$, let $J_P=[C_a,C_b]$, $L_P=\ker J_P$, and $r=\operatorname{rank}J_P$. The actual fiber is

$$
\{[\beta]\in\mathbb P(L_P):\beta C_a\beta=\beta C_b\beta=0\}.
$$

An active plane has at least one nonzero restricted mirror quadric; an invisible plane has all of them identically zero. With $d_B=\dim B_0$, the corresponding incidences satisfy

$$
\dim\mathcal I_r^{\mathrm{act}}\le\dim\mathcal S_r^{\mathrm{act}}+d_B-r-2,
\qquad
\dim\mathcal I_r^{\mathrm{inv}}\le\dim\mathcal S_r^{\mathrm{inv}}+d_B-r-1.
\tag{9}
$$

Invisibility is equivalent to

$$
[C_c,C_a]L_P\subseteq L_P^{\perp_{\Omega_D}}
\quad(c\in X,\ a\in P),
$$

so it forces $\operatorname{rank}[C_c,C_a]\le2r$. Equation (8) excludes the invisible rank-zero stratum completely. A commuting plane still imposes a nonzero mirror quadric.

At a generic full pair, the established commuting transport gives a stronger common-isotropy condition. Its invariant Lagrangian may be chosen to contain the cyclic module generated by the same actual $\beta$. Intersecting that Lagrangian with $B_0$ produces a space $U$ with

$$
\boxed{
\beta,\ C_a\beta\in U,\qquad
\dim U>\frac7{16}\dim B_0,\qquad
\int_W auv=0\quad(a\in\widetilde K,\ u,v\in U).
}
\tag{10}
$$

Every generic kernel plane is therefore restricted to an explicit closed large-common-isotropy locus, with the actual cycle vectors retained. The space $U$ is not proved invariant under $C_a$; transport has off-diagonal blocks.

The remaining gap is a dimension bound for these restricted rank strata. Invisibility also makes each $C_a$ a wedge-product centroid on $L_P$: $uC_av=C_au\,v$ for $u,v\in L_P$. Here the actual rank bound makes $\dim L_P>3\dim B_0/4$. Size alone cannot imply scalarity: the [decomposable-symbol theorem](20261027-decomposable-symbol-centroid-stratum.md) constructs actual nonscalar examples on $L_a=\ker C_a+DE_3$ larger than that threshold. For decomposable $a$, this is the largest centroid subspace containing $\ker C_a$. Its coefficient union is proper for every odd $q\ge5$, which excludes invisible planes containing such an $a$ when the other operator preserves $\ker C_a$. General restricted centroid spaces and the remaining rank strata are unclassified.

## Uniform lower gap along the coefficient gauge

The new [gauge-uniform theorem](20261027-gauge-uniform-lower-gap.md) excludes the canonical centroid family simultaneously for **all** symbols at odd $q\ge7$. Its first step is a quantitative estimate for the actual bad coefficient locus on $N=3q-3$ variables:

$$
\boxed{
\operatorname{codim}\{\eta\in E_q:\eta:E_{q-3}\to E_{2q-3}\text{ is not injective}\}
\ge3\binom{2q-2}{q-1}+1.
}
\tag{11}
$$

For a rank-$r$ stratum of the alternating slice defined by $a\in E_{q-3}$, the exterior tensor marginal gives dimension at most $\frac{q-2}{2(2q-1)}r$. Every nonzero slice has rank at least $\binom{2q}{q}$ by a monomial degeneration. Charging the projective source parameter against the actual kernel fiber gives (12).

For arbitrary fixed $D\in E_{q-3}$ and $\alpha\in E_{q-1}$, adding the natural gauge space $DE_3+\alpha W$ costs at most $\binom N3+N$ dimensions. The remaining codimension is positive uniformly for odd $q\ge7$. Hence a generic $\beta$ satisfies

$$
\boxed{
(\beta+D\theta+\alpha u):E_{q-3}\hookrightarrow E_{2q-3}
\quad\text{for every }\theta\in E_3,\ u\in W.
}
\tag{12}
$$

This also holds on one nonempty open of full coefficient triples. It needs no central invertibility for its fixed even coefficients.

When $D$ is central-invertible, (13) excludes $\beta\in\ker C_a+DE_3$ for every nonzero $a$ at once, since that membership would produce $a(\beta-D\theta)=0$. Thus all canonical large-centroid counterfamilies avoid the generic actual coefficient, even for nondecomposable symbols. It remains unproved that every relevant invisible commutator kernel lies in one of these canonical spaces. Individual mirror solutions outside them are also uncontrolled.

## Projected-power matching row

The [matching-row formula](20261027-projected-power-matching-row.md) computes the exact entries of the projected-power multiplier from primitive matching columns to monomial rows. The remaining primitive projection on an index set $J$ is

$$
\pi_r^J(z_K)=\frac{p!}{(p+r)!}
\sum_{\phi:K\hookrightarrow J\setminus K}\prod_{k\in K}(z_k-z_{\phi(k)}),
\qquad |K|=r,\quad |J|=p+2r-1.
\tag{13}
$$

For every $p\ge3$, one entry of the standard matrix has a linear factor that changes sign inside the strictly ordered real chamber. Consequently fixed signs on rows and columns cannot make that standard matrix entrywise nonnegative throughout the chamber.

The established determinant formula remains $\det M_{h(a)}=c_p\Delta(a)^\kappa$. The scalar $c_p$ is still unresolved. The sign-changing entry excludes only the stated normalization; it does not rule out another basis, a varying transformation, or a different nonvanishing argument.

## Remaining direction

The primitive homotopy supplies a complete ambient parameter space, but a useful next step must retain the actual annihilator or normal-test equations on that parameter. The quadratic principal classification shifts higher-rank saturation toward its determinant origin. The constant-kernel route requires a rank-stratum estimate for the actual exterior family, potentially through its common isotropic space or restricted centroid condition. The projected-power route still requires one uniform proof that $c_p\ne0$, or a proof of its vanishing. None of these unresolved conditions has been replaced by a formal dimension count or an independent-coefficient model.
