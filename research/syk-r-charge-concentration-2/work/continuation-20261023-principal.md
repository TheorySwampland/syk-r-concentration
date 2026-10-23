# Principal restriction and transverse continuation

Date: 2026-10-23. This general-theory batch follows [the conormal continuation](continuation-20261023.md) and commit ff439bf. The unit entry was read in full on resumption. The exact all-$q$, all-$N$ RC proposition remains neither proved nor refuted. Established RC coverage is unchanged. No finite exterior instance, enumeration, numerical multiplication-rank certificate, or independent mathematical audit was performed.

## Principal quotient cap

The strongest new quotient theorem is the [principal conormal restriction cap](principal-conormal-quotient-cap.md). Put $n=3q+1$ and $M=\binom nq$. For every odd $q\ge51$, one nonempty full coefficient open on dimension $3q+3$ satisfies

$$
\dim\operatorname{Ann}(C\bmod U)^q<M/27
\qquad\text{for every two-plane }U.
$$

This improves the preceding asymptotic $M/9$ bound using additional principal-annihilator structure. For $\beta=C\bmod U$, let $K=\operatorname{Ann}(\beta)^q$ and $A=\operatorname{Ann}(\beta)^{q+1}$. The accepted restriction-core theorem gives one further three-plane quotient $\gamma$ injective through degree $q-1$. On that same quotient, $K$ stays injective, while $A$ loses at most $3\binom{3q-1}{q-1}$ dimensions. The product dimension does not increase.

Applying the exact shadow inequality after this restriction yields

$$
k+\operatorname{KK}_{2q-2,q+1}
\left(\max\left\{0,k-c\binom{2q+1}{q}\right\}\right)
\le D_3,
\qquad
\frac{D_3}{M}=\frac{7q^2-2q+1}{3(3q-1)(3q+1)},
$$

where $k=\dim K$ and $c=\dim(KA)$. Actual conormal containment gives $c$ at most the coefficient-stratum codimension. The exact two-coordinate shadow threshold then gives

$$
k<\binom{3q-4}{q-2}+c\binom{2q+1}{q}
\qquad(q\ge25).
$$

For $c\le2n$, elementary uniform binomial inequalities put the right side below $M/27$ for odd $q\ge51$. A generic full coefficient avoids the remaining higher-codimension strata on all moving quotients. This theorem needs no FKN threshold.

The full implicit inequality is stronger asymptotically. If $k/M\to\alpha>0$, it gives $x+2x^\rho\le7/8$, with $x=27\alpha/8$ and $\rho=\log(2/3)/\log(1/3)$. The bound remains a positive fraction and does not prove vanishing. Restricting to four further variables cannot repeat the same argument, since degree-$(q-1)$ injection there is dimensionally impossible.

## Same-generator transverse condition

The [surface note](fixed-syzygy-schubert-surface.md) and the [integrated criterion](principal-cap-schubert-criterion.md) retain one square-zero three-space $W=\langle\beta,h,u\rangle$ throughout. Assume the established strong gap on every two-plane quotient of $\beta$; its FKN threshold remains additional. For a general three-plane $A\subset T$, put

$$
R=T/A,\qquad r=q-2,\qquad D=\binom{3q-1}{q-2},
$$

and write $Z_j=\ker(W_R\otimes\Lambda^jR\to\Lambda^{q+j}R)$ and $C_j$ for the corresponding cokernel. The three first transverse coefficient maps give an intrinsic map

$$
\Phi_A:Z_r\longrightarrow A\otimes C_{r-1},\qquad
g_A=\dim\ker\Phi_A.
$$

If $a=\dim Z_r$ and $b=\dim Z_{r-1}$, a general Schubert line inside $A$ has constant pencil kernel $j_0\le(a+2g_A)/3$. The pencil's image-bundle degree then gives

$$
s_r(T/L,W_L)_{\mathrm{gen},\ell}
\le b+\frac{2a+g_A}{3}.
$$

Thus $g_A\le D/2$ at one admissible $A$ implies the quotient syzygy bound $(31q-17)D/[6(3q-1)]$. Combined with the new $M/27$ cap, this excludes the corresponding independent-pair obstruction for odd $q\ge51$ under the strong-gap hypothesis. The exact margin is

$$
\frac{3q^2-45q-22}{108(3q-1)(3q+1)}M>5(3q+1)-4,
$$

so all linear incidence costs are retained. The condition $g_A\le D/2$ is not established. It is substantially weaker than the previous short-polynomial relation allowance of order $D/q$, but does not settle the first wall or its other branches.

The actual transverse maps have additional restrictions. Their images lie in $\operatorname{soc}(\Lambda R/(W_R))_{2q-3}$, dual to degree-$(q+1)$ minimal generators of the common annihilator. On a balanced quotient, the same maps are expressed using two self-adjoint operators and three vectors in their commutator kernel. These are actual compatibility equations, not a generic matrix model.

The [dual lift note](balanced-transverse-lift.md) identifies $(\ker\Phi_A)^*$ with the cokernel of the first-order common-annihilator lift map. By contrast, the raw degree-$q$ kernel cap controls a reconstruction that includes three second-order alternating obstructions and one third-order obstruction. Their higher transverse coefficients cannot be discarded when comparing the two dimensions. This is the specific remaining obstacle to using the raw cap directly as a bound on $g_A$.

## Symplectic row theorem

The [single row theorem](symplectic-row-injectivity.md) proves that, for fixed symplectic $\omega$ on dimension $3q-1$ and generic full $\beta$,

$$
\beta b\in\omega^{(q-3)/2}\Lambda^q
\quad\Longrightarrow\quad
b\in\mathbb C\omega^{(q-3)/2},
\qquad \deg b=q-3.
$$

Consequently all maps $\omega^j:H_\beta^q\to H_\beta^{q+2j}$ are injective for $0\le j\le(q-3)/2$. This holds for every odd $q\ge5$ with fixed $\omega$. For odd $q\ge17$, one generic coefficient works simultaneously for every symplectic form.

The proof retains the actual boundary intersection. Primitive symplectic representations balance the quotient multiplication tensor, giving rank-stratum slope less than $41/120$. Highest-weight degeneration gives every nonzero coefficient slice rank at least $\binom{2s}{s-1}$, $s=(q-3)/2$. The resulting exponential codimension absorbs the moving symplectic parameter space in the stated range.

This removes the single-multiplier row kernel in the [four-variable witness](four-variable-cubic-extension.md). It does not remove cancellation among four distinct multipliers, or prove the separate four-column separation condition. Even proportional cycle tuples require control of linear combinations of the four powers, which need not be powers themselves.

The [Clifford note](clifford-boundary-symmetry-obstruction.md) gives two precise limitations on a symmetry shortcut. Under the lower gap, $\beta\Lambda^p$ determines the coefficient line for $0\le p\le q-2$, so quaternionic symmetry cannot preserve that boundary for odd $\beta$. Separately, four Clifford quadrics have explicit nonboundary first Koszul classes in the required ambient degree. Neither result refutes nonequivariant four-multiplier separation on the actual principal cohomology.

## Polynomial transfer

The [global polynomial refinement](polynomial-bgg-transfer-kernel.md) identifies

$$
\mathcal B^{q+4}_2\cong
\ker\bigl[\mathcal H^{2q+2}\xrightarrow{\ell}
S_1\otimes\mathcal H^{2q+3}\bigr](1)
$$

over the whole coefficient ring for odd $q\ge7$. Upper coefficient torsion remains inside this exact formula. The central transfer has an exact torsion-kernel sequence ending in $I(2)\otimes\det V$, where $I$ is the ideal of volume coefficients admitting two successive polynomial principal primitives.

The ideal $I$ is already the unit ideal on the open where all physical degrees below $q$ are exact; its bad support has codimension at least $\binom{q+4}{q}$. Hence the known central depth defect is absent at the relevant minimal upper-torsion primes in that open. The paired module's depth problem there splits exactly into simultaneous representative correction and depth at least two for the torsion-free top module. Both remain unproved.

The [endomorphism append](principal-quadratic-bgg-transfer.md#endomorphism-invariant) computes the endomorphism homology of $D_C=\ell+C$ as $\Lambda V$, with $x_i$ acting as $-\iota_iC$. Its homotopy annihilator is exactly the kernel of this exterior-gradient map. At the first wall, its generic maximal-ideal exponent is four. Transferring the null-homotopies gives quadratic reverse operations factoring quartic scalar actions through the unresolved BGG partner. It does not imply quartic annihilation of that module itself.

The [determinant refinement](generic-defect-divisibility.md#rectangular-determinant-obstruction) uses the unique predecessor of a rectangular representation in the accepted matching-Laplacian estimate. For odd $q\ge13$, it excludes determinant-character constituents of $\mathcal H^{q+1}$ through coefficient degree $17(q+1)$. A reflexive rank-one defect must therefore start at degree at least $19(q+1)$ or $20(q+1)$ according to $q$ modulo three; rank one remains impossible when $3\mid q$. There is still no upper degree bound or generic vanishing conclusion.

## Next target

The first uniform missing group remains $H_C^{q+1}$ on dimension $3q+3$, and the all-$N$ problem remains larger than that first step. The most concrete next target from this batch is the half-$D$ common-kernel bound for the three actual transverse maps, using their socle image and the full higher-order lift compatibility. An alternative positive route is simultaneous four-multiplier control in the explicit witness, beyond the new individual injection theorem. The polynomial route now has a more precise local saturation target and should use that distinction rather than the already excluded central countermodel.

All these deductions remain research results awaiting independent review. The previous requested resource pause ended on resumption; this batch records mathematical progress, with the research goal active and unresolved.
