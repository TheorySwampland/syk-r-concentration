# Odd-base column and chain continuation

Date: 2026-10-23. Author: Lacia.

Status: general analytical progress, awaiting independent review. The exact RC proposition remains neither proved nor refuted. This continuation supplies a shifted four-column theorem, an optimal seven-form ambient kernel construction, a quartic cycle exclusion, exact principal residuals, and obstructions to several proposed witnesses. The odd-base collective column condition and the three-term principal chain remain open.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank certificate is used. The preceding [four-column continuation](continuation-20261023-column.md) remains the record of the completed theorem on dimension $3q-1$.

The subsequent [25 October continuation](continuation-20261025-chain.md) resolves the literal common-line and linear-primitive steps without assuming quadratic Koszul exactness, restricts the remaining secondary output to a factorless locus, and proves a uniform moving-support cycle exclusion. It is the current record of those advances and their remaining principal gaps.

## Shifted column theorem

Write $q=2s+3\ge5$. On an even space $W$ of dimension $3q-3$, the [shifted paired-cube theorem](shifted-paired-cube-column.md) proves that generic actual $\beta$ and four symplectic forms give an ambient injection

$$
\Lambda^qW/\mathbb C\beta
\longrightarrow
\left(\Lambda^{2q-3}W/\beta\Lambda^{q-3}W\right)^4,
\qquad
[a]\longmapsto[\Omega_i^s a]_i.
$$

No cycle assumption is imposed on $a$. The proof uses $W=H\oplus U_1\oplus U_2\oplus U_3$, with $\dim H=6s$, and the four actual powers of $L=x+\eta_1+\eta_2+\eta_3$ and $L+\eta_i$. Primitive row injections control the residual system uniformly, including its endpoint degrees. The initially independent boundary primitives are glued using separately established quotient injections on the full coefficient space.

This theorem detects every vertical class when $R=W\oplus\mathbb Cz$ and $\gamma=\beta+z\alpha$. It does not by itself detect classes with a nonzero component on $W$.

The [single-power theorem](odd-maximal-power-rank.md), directly on $\dim R=3q-2$, proves for every fixed maximal-rank $\Omega$ that generic $\gamma$ satisfies

$$
\Omega^s h\in\gamma\Lambda^{q-3}R
\quad\Longrightarrow\quad h\in\mathbb C\gamma,
\qquad h\in\Lambda^qR.
$$

Thus the row $H_\gamma^q\to H_\gamma^{2q-3}$ is injective and the dual column $H_\gamma^{q+1}\to H_\gamma^{2q-2}$ is surjective. The proof computes the actual quotient by $\Omega^s$ and uses a primitive tensor slope below $28/39$. It also determines the exact kernel dimension of one column. Collective column injection is a different condition.

## Actual extension residual

The [odd-core calculation](odd-core-column-residual.md) gives an exact formulation for core multipliers $F_i\in\Lambda^{q-3}W$. On the lower-gap open for $\beta$, put

$$
\begin{aligned}
A &:H_\beta^q\longrightarrow(H_\beta^{2q-3})^k,\\
B &:H_\beta^{q+1}\longrightarrow(H_\beta^{2q-2})^k,
\qquad K=\ker B,\qquad
Q=(H_\beta^{2q-3})^k/\operatorname{im}A.
\end{aligned}
$$

For $[u]\in K$, retain the unique primitives $\beta b_i=F_i u$ and choose $\beta y=\alpha u$. The canonical secondary map is

$$
C_\alpha:K\longrightarrow Q,\qquad
[u]\longmapsto([F_i y-\alpha b_i])_i
\pmod{\operatorname{im}A}.
$$

If $G_\gamma$ is the requested odd-base joint column map, then

$$
0\longrightarrow\ker A\longrightarrow\ker G_\gamma
\longrightarrow\ker C_\alpha\longrightarrow0.
$$

The shifted theorem proves the first kernel is zero for four actual powers. Injection of the second map is open. The same note retains an alternative direct residual, including the cycle condition and an unrestricted boundary primitive. An alternating square quotient map is necessarily singular for $q=2^t+1$; consequently the earlier even-base primitive-gluing step cannot simply be repeated.

The [one-variable transfer](odd-column-extension-transfer.md) explains the corresponding limitation of descending from the completed theorem on dimension $3q-1$. Its symmetric block matrices can detect a restricted common kernel through actual secondary terms. Their injection does not imply injection of the restricted odd-base columns. The stronger ambient result does descend in degree $q$, where the source is $\Lambda^qR/\mathbb C\gamma$.

A [supported-coefficient argument](supported-coefficient-column-openness.md) gives another valid conditional route: six actual odd multipliers separating $H_\beta^{q+1}$, together with four shifted even columns, would yield ten odd-base even columns. Constant source and target ranks require only the degree-$(q-2)$ lower gap, so such a supported witness would promote to balanced coefficients. The six-odd-multiplier premise is unproved.

## Seven carrier powers

The [seven-carrier theorem](seven-carrier-column-kernel.md) is an exact ambient construction. Let

$$
R=H\oplus U,\qquad \dim H=6s,\quad\dim U=7,
$$

and choose rank-six carrier forms $\eta_1,\ldots,\eta_7$ whose cubes form a basis of $\Lambda^6U$. Then

$$
\boxed{
\bigcap_{i=1}^7\ker\left[(x+\eta_i)^s:
\Lambda^{q+1}R\to\Lambda^{2q-2}R\right]
=P_H^{q+1}.
}
$$

This holds for every odd $q\ge5$, with the right side zero for $q=5,7,9$. One uniform carrier choice uses the seven coordinate hyperplanes. For each power, Lefschetz injection on the omitted-direction component forces the source into its support hyperplane. Intersecting the seven supports leaves only $\Lambda^{q+1}H$, where the top carrier coefficient gives precisely the stated primitive kernel.

Seven powers are necessary within this architecture for $q\ge9$: the sector $P_H^q\otimes U$ is detected only by the carrier cubes. This is an optimal ambient count in the stated family, not a claim about all possible principal-cohomology constructions.

For larger $q$, generic coefficient injection on the remaining primitive space is still unproved. The [carrier Gram limit](seven-carrier-primitive-gram-limit.md) shows that the equivariant weighted-Gram criterion cannot prove this injection for all large degrees: its slope has asymptotic lower bound $640/379>1$. Collapsing the carrier blocks would incorrectly suggest $64/81<1$. This is a limitation of that estimate, not a counterexample to injection. Even if the literal-cycle question were settled, independent nonzero primitives in $(x+\eta_i)^s a=\gamma b_i$ would still require principal-boundary alignment.

## Construction obstruction

The following failures are actual exterior statements. They exclude the specified witnesses and do not refute RC.

* The [pair-product theorem](odd-pair-product-obstruction.md) makes the weak two-class criterion impossible at $q=5$ for every pair of actual quadratic multipliers and every balanced $\gamma$. Its row kernel has dimension exceeding that of the actual product target $\Lambda^{2q}R$, so homogeneous projective dimension forces a nonzero zero-product tuple. For two odd-Kronecker powers, the sharper target is $\operatorname{Ann}(D)^{2q}\cap\operatorname{Ann}(E)^{2q}$, of dimension $\binom{3q-2}{q-2}-2(3q-2)$. The resulting capacity obstruction does not extend to every larger $q$.
* The [common-support theorem](common-support-pair-obstruction.md) excludes a pair supported on one even hyperplane whenever its first multiplier is a middle isomorphism. It applies to every $\gamma$, without balancedness. Writing $T=D^{-1}E$, a sufficiently large space of simultaneous cycles $a,Ta$ has a projective zero of $aTa$ outside the boundary line.
* The [invariant nilpotent theorem](invariant-nilpotent-pair-obstruction.md) excludes any pencil containing a nilpotent power in the principal $\mathfrak{sl}_2$ multiplier family at an invariant coefficient. A high-weight Lefschetz window constructs literal cycles with a literal zero-product row. The same calculation gives a positive but partial column statement: two opposite nilpotent columns separate the unique highest constituent, and the common column kernel has no constituent above $\lambda_B-2q$.
* The [fixed-core obstruction](fixed-core-carrier-column-obstruction.md) excludes all powers, and all polynomial multipliers of the same degree, supported on one fixed symplectic body plus a five-dimensional odd carrier for odd $q\ge23$. The analogous even six-carrier architecture fails for odd $q\ge21$. Primitive common kernels already exceed the entire cycle target plus the boundary allowance.
* The [fixed-plane eight-power obstruction](fixed-body-eight-power-obstruction.md) is stronger for the three diagonal pair planes with one unused direction: their full common ambient kernel contains nonboundary cycles for every coefficient and every odd $q\ge7$. Its asymptotic dimension divided by the cycle-target dimension is $4096/729$. Allowing all carrier forms, as in the seven-carrier theorem, removes these extra carrier sectors.
* The supported six-odd-column route cannot use only vector multiples of one common symplectic power. In fact, every such family with at most eight vectors fails for all sufficiently large $q$. The proof keeps actual cycles and subtracts the full boundary allowance.

The [linear-shadow theorem](balanced-linear-shadow-threshold.md) gives an exact further limitation. For balanced $\gamma$ and a subspace $L\subset R$,

$$
(0:_{H_\gamma}L)^{2q-3}
\cong
\det L\otimes H_{\gamma\bmod L}^{2q-3-\dim L}.
$$

Every nonzero class has linear-shadow rank at least $q+1$, and that bound is attained. Detecting the entire space $H_\gamma^{2q-3}$ requires exactly $2q-3$ generic vectors; every smaller family fails. This does not exclude a small number of specially linked operators on a restricted source.

## Three-term principal chain

The [new carrier criterion](five-variable-chain-criterion.md) replaces the failed two-class residual by the actual chain

$$
J:A^3\longrightarrow(B^*)^2,\qquad
J(h_0,h_1,h_2)=(Dh_0+Eh_1,\ Dh_1+Eh_2),
$$

where $A=H_\gamma^q$ and $B=H_\gamma^{q+1}$. A size-five alternating carrier pencil gives precisely this kernel, provided $D$ is individually injective. Its absence, or absence of nonzero tuples satisfying all three literal product equations $h_i h_j=0$, suffices for the row part of the five-variable extension. If every pencil member is injective, every nonzero chain has coefficient rank exactly three: a dependent chain would define an operator on its span with an eigenvector annihilated by a pencil member.

The full chain has enough target capacity for every odd $q\ge5$: $2\dim B>3\dim A$. If every pencil member is injective, form its actual cokernel bundle

$$
0\longrightarrow A\mathcal O(-1)\longrightarrow B^*\mathcal O
\longrightarrow\mathcal Q\longrightarrow0,
\qquad \mathcal Q=\bigoplus_\nu\mathcal O(k_\nu).
$$

Then $\dim\ker J=\sum_\nu\max(k_\nu-2,0)$. The previous pair criterion requires all $k_\nu\le1$; the chain allows $k_\nu=2$. No bound $k_\nu\le2$ has yet been proved for the actual multiplier pencil.

The [principal-chain residual](principal-kronecker-chain.md) retains all boundary primitives. Let $\mathcal K,\mathcal C$ be the actual graded kernel and cokernel of the ambient chain. There is a canonical connecting map

$$
\Omega:\operatorname{Ann}_\gamma(\mathcal C_{q-3})
\longrightarrow H_\gamma^{2q}(\mathcal K),
\qquad
[a]\longmapsto[\gamma h],\quad Jh=\gamma a,
$$

and an exact sequence

$$
0\longrightarrow H_\gamma^q(\mathcal K)
\longrightarrow\ker\overline J
\longrightarrow\ker\Omega
\longrightarrow0.
$$

Thus ambient-kernel cycles and cokernel primitive classes remain distinct obligations.

One ambient family is removed by the [quartic cycle theorem](quartic-divisible-cycle-exclusion.md). For each fixed maximal-rank quadric $L$, generic balanced $\gamma$ satisfies

$$
\gamma L^2:\Lambda^{q-4}R\hookrightarrow\Lambda^{2q}R.
$$

The actual two-block primitive tensor has slope below $2/3$. A five-by-five quadratic alternating matrix can have one submaximal Pfaffian equal to $L^2$, so its entire polynomial Pfaffian-image cycle family is absent on a nonempty joint open. This neither proves that the Pfaffian image exhausts the exterior kernel nor cancels a common factor from a principal row equation.

## Ambient chain and sharper quotient range

The [ambient Kronecker-chain theorem](odd-kronecker-ambient-chain-obstruction.md) shows why an ambient injection cannot replace the principal condition. In $R=U\oplus F$, with $\dim U=3s+4$ and $\dim F=3s+3$, the pure-$F$ sector has exact chain kernel dimension $\binom{3s+1}{s}$, and its longest pencil index is $q+1$. Every nonzero chain has rank three and all its products vanish. A nonzero pure-$U$ coefficient of $\gamma$ nevertheless removes this whole sector from the actual cycle space.

Dimension forces further ambient kernel in $U$-degrees one through three. The original filtration argument removes these sectors simultaneously over moving pencils for $q\ge15$. The [exact quotient estimate](exact-staircase-threshold.md) strengthens that result to a growing filtration: for $q\ge11$, generic $\gamma$ has no nonzero degree-$q$ cycle in $(F)^{q-r_q}$ for any half-dimensional $F$, where $r_q=\lfloor(q-3)/4\rfloor$.

The same exact estimate improves the entire physical-space quotient staircase from the former sufficient threshold $q\ge51$ to $q\ge13$, and proves its odd-base counterpart for $q\ge9$. It uses the identity $(1-\lambda_{q,r})R_{q,r}=\binom{q+r}{r+1}-\binom{2r+1}{r}$. For the specific odd-base three-plane step, $q\ge7$ already suffices; consequently no nonzero degree-$q$ cycle can have three independent linear factors on that open.

The [high-bidegree construction](high-bidegree-chain-obstruction.md) also gives actual rank-three zero-product ambient chain spaces in every sector $4\le a\le q-2$ for odd $q\ge13$. Their dimension is $\binom{3s-a-4}{s-5}$, so ambient injection fails even in the balanced sector $a=4$. Every entry retains at least three fixed linear factors. The three-plane theorem therefore removes the entire constructed spaces from the actual cycle locus, uniformly under changes of basis. Unclassified ambient kernels and principal boundary primitives remain unresolved.

The [exterior border-rank bound](exterior-border-rank-cycle.md) gives another uniform restriction on any remaining actual cycle. Generic $\gamma$ has no nonzero degree-$q$ cycle of exterior border rank at most $\lfloor\binom{2q-2}{q}/(q(2q-2)+1)\rfloor$. The proof uses the Plücker secant dimension and a coordinate multiplication-rank minor. It applies after arbitrary boundary changes, but supplies no bound on the complexity of every ambient chain.

The [two-factor sharpness theorem](two-factor-cycle-sharpness.md) establishes a necessary limit: every balanced odd-base coefficient has a nonboundary degree-$q$ cycle with two linear factors, and each prescribed line belongs to some such factor plane. For generic $\gamma$ and odd $q\ge7$, these classes form a locus of dimension at least $6q-8$; every class has a unique two-factor representative and factor plane, and none has three independent factors. A positive determinant line forces a singular two-plane quotient. When $q-1$ has no adjacent ones in binary, parity forces every two-plane quotient to be singular. The actual multiplier chain conditions remain essential.

## Common-line chain residual

A final bounded attempt considered chains whose actual entries share a fixed line $x$. Put $W=R/\mathbb Cx$, $\eta=\gamma\bmod x$, and write $h_i=xu_i$. On the quotient lower-gap open, the actual principal equations become

$$
\eta u_i=0,\qquad
Du_0+Eu_1=\eta c_0,\qquad
Du_1+Eu_2=\eta c_1,
\quad
\deg u_i=q-1,\quad\deg c_i=q-4.
$$

Indeed, reducing each boundary primitive modulo $x$ first forces it to contain $x$. The transverse coefficient in $\gamma=\eta+x\alpha$ does not enter these equations. The two remaining primitives cannot be discarded.

For $D=X^s$, $E=X^{s-1}Y$ on $\dim W=6s+6$, with $X$ symplectic and $Y$ a two-form, hard Lefschetz makes $H=X^{s-1}:\Lambda^{q+1}W\to\Lambda^{2q-4}W$ an isomorphism. Applying $\eta$ after its inverse gives the necessary secondary conditions

$$
\eta H^{-1}\eta c_i=0.
$$

The kernel contains $HW$. Even equality with this forced kernel would only reduce the equations to $Xu_0+Yu_1=\eta v_0$ and $Xu_1+Yu_2=\eta v_1$, with $v_i\in W$. Injection of $\eta:W\to[\Lambda W/(X,Y)]^{q+1}$ would then remove these primitives, but neither that injection nor the minimal-secondary-kernel statement has been established.

There is a further ambient requirement: the remaining quadratic chain must be generated by $(Y^2v,-XYv,X^2v)$, with $\deg v=q-5$. The quartic cycle theorem would exclude this generated family after multiplication by $x$. Generation of the entire kernel at the needed degree remains unproved. Thus this specialization does not yet exclude common-line chains; it retains three explicit gaps rather than a valid cancellation argument. The separate diagonal-power specialization $D=X^s,E=Y^s$ also remains unresolved at the ambient three-chain stage.

## Remaining target

The current five-variable strategy has two independent, still-open requirements: at most ten actual even multipliers jointly detecting $H_\gamma^{q+1}$, and a three-term principal chain with no nonzero pairwise zero-product tuple. Their witness coefficients need not agree, because the full parameter opens can be intersected.

The seven-carrier support construction and the exact chain residual give focused starting points. The proved failures specify which simpler specializations must be avoided. None of these results adds an RC range, and a complete first-wall argument would still require further work to reach every $N$.
