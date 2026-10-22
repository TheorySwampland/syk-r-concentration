# Exceptional quotient continuation

Date: 2026-10-22. This is the fifth general-theory batch on this date, following [the effective-component record](continuation-20261022-effective.md) and commit 7cf8e46. The [entry](../ENTRY.md) was reread in full. The complete RC proposition remains neither proved nor refuted; the objective and its full quantifiers stay active. Established RC parameter coverage is unchanged. No finite-parameter enumeration or numerical rank computation was performed.

The subsequent [stability and quotient continuation](continuation-20261022-stability.md) proves an exponential rank-stratum deficit, closes every independent quadratic coefficient pencil, and caps every moving exceptional quotient. It supersedes the corresponding unresolved pencil branch below while retaining the complete RC objective.

## Uniform action on the exceptional quotient

The strongest direct advance is [scalar reconstruction on every moving exceptional quotient](exceptional-quotient-scalar-rank.md). For odd $q\ge11$, one nonempty open of coefficients $C\in\Lambda^qV$, $\dim V=3q+3$, works for every two-plane $U\subset V$. Put $T=V/U$ and $\beta=C\bmod U$. For

$$
1\le r\le\left\lfloor\frac{q-1}{3}\right\rfloor,
\qquad R_r=\binom{q+r+2}{r},
$$

every $h\in\Lambda^qT\setminus\mathbb C\beta$ has action rank at least $R_r$ on degree-$(q-1)$ coefficient forms modulo the actual $\beta$-image. In particular,

$$
[h]\ne0\in H_\beta^q
\quad\Longrightarrow\quad
\operatorname{rank}\left[\Lambda^{q-1}T\xrightarrow{\ h\ }H_\beta^{2q-1}\right]\ge R_r.
$$

This is valid even when the quotient is exceptional, with $H_\beta^q\ne0$. The earlier generic coefficient theorem could not simply be applied at such a point.

The proof uses degree-$(q-1)$ injection of $\beta$ to make primitives unique. A general good quotient line forces support divisibility of those primitives on general stars. Injection in source degree $2r$ on a general support quotient then gives the scalar reconstruction identity. Its local proportionality extends over the support Grassmannian, where the nonvanishing coefficient section makes the scalar a global regular function and therefore constant.

Only existence of a good line or support is needed for each moving $U$. The locus where every one is bad is closed and lies in a single fixed-quotient bad locus. The accepted conormal-shadow bound gives codimension at least $\binom{q+2}{2}>6q+2$ for odd $q\ge11$, beating the two-plane Grassmannian cost. No additional support-Grassmannian dimension is paid.

Now let a critical quotient stratum have $d=\dim H_\beta^q>0$ and coefficient codimension $c_d$. The exact earlier reduction is

$$
H_C^{q+1}[(U)]\cong\ker\kappa_{C,U},
\qquad
\kappa_{C,U}:(H_\beta^q)^2\to H_\beta^{2q-1},
\quad([h],[d])\mapsto[Ad-Bh],
$$

where $C=\beta+xA+yB+xyD$. Each nonzero projective pair imposes at least $R_r$ independent conditions on $(A,B)$, and its parameter space has dimension $2d-1$. Consequently the full moving incidence has codimension at least

$$
\boxed{c_d+R_r-2d-6q-1.}
$$

Since $c_d\ge1$, generic full coefficients admit no nonzero two-plane class whenever

$$
d\le\left\lfloor\frac{R_r-6q-1}{2}\right\rfloor.
$$

Taking the largest admissible $r$ gives an exponential threshold in $q$. Dependent leading pairs have projective dimension $d$ rather than $2d-1$, and are excluded up to $d\le R_r-6q-2$. The theorem also retains the actual zero-product two-plane incidence as a possible smaller parameter space for independent pairs. Its high-$d$ dimension remains uncontrolled.

## Base codimension and the missing generator

A separate [base-gap calculation](base-gap-conormal-degree-obstruction.md) treats coefficients on dimension $n=3q+1$. The locus on which some line quotient fails injection through degree $q-1$ has codimension at least

$$
\left\lceil\frac{q+1}{4q+2}\binom{2q+1}{q}\right\rceil+1-3q>2n
\qquad(q\ge5\text{ odd}).
$$

Therefore any bad degree-$q$ component of codimension at most $2n$ generically has the all-line lower gap; every degree-$q$ cycle there is line-factor-free. This removes the lower-irregular part from the desired base-codimension estimate. It does not prove that the entire bad locus has codimension greater than $2n$.

For a general coefficient $\beta$ on a remaining component, put

$$
K=\operatorname{Ann}(\beta)^q,
\qquad A=\operatorname{Ann}(\beta)^{q+1}.
$$

The product $KA$ is contained in the component conormal space. For $h\in K$, its rank $r_h=\dim(hA)$ is the degree-$q$ coefficient-action rank. The new scalar theorem instead controls multiplication by $h$ on $\operatorname{Ann}(\beta)^{q+2}$. The exact difference is

$$
\mathcal G_\beta=
\frac{\operatorname{Ann}(\beta)^{q+2}}{T\operatorname{Ann}(\beta)^{q+1}}
\cong\frac{H_\beta^{q+2}}{T H_\beta^{q+1}}.
$$

Its dual is the degree-$(2q-1)$ socle of $\Lambda T/(\beta)$, and it is also the relevant internal degree-$(2q+2)$ minimal second-syzygy space. If $g=\dim\mathcal G_\beta$, the established comparison is only

$$
R_r\le n r_h+g.
$$

Thus a sufficient bridge would be $R_r>2n^2+g$, or a direct conormal estimate avoiding this intermediate space. There is no useful uniform bound on $g$ yet. Treating degree-$q$ primitives as unique would assume away this gap.

The exact pinned source for the rank-stratum input was recovered through authenticated GitHub access. Its [unchanged local copy](source/uniform-line-quotient-gap-f429890.md) matches the returned Git blob hash; provenance and the original path are recorded in the base-gap note. Relative links inside that copy belong to the original tree.

## Residual pencil

The [support theorem](zero-product-support-exclusion.md) narrows the remaining odd-degree pair incidence at $n=3q+1$, $q\ge5$. Every nondecomposable $q$-form has multiplication rank at least

$$
\binom{2q+1}{q}+\binom{2q-1}{q-1}
$$

on degree $q$. The extra term comes from a degree-$(q+1)$ initial ideal monomial outside the first monomial's shadow. It excludes every residual pencil with a nonzero member supported on at most $2q+1$ dimensions. Reusing the accepted critical incidence bound on a hyperplane also excludes every pair with proper joint support. A dimension-competitive residual pencil must therefore have full joint support and individual member support at least $2q+2$, in addition to the preceding common-factor exclusions.

The [regular quadratic reduction](zero-product-regular-quadratic-coefficient.md) treats degree-$(q-2)$ odd inputs in a universal zero-product pair. If a quadratic coefficient has a nonzero free even part, an exact polynomial division gives, after a pencil shear,

$$
h=BG+R,\qquad d=cG,\qquad cR=0,
$$

where $B,c$ have degree two and $G$ has odd degree $q-2$. A nonregular residual $c$ is a pure bivector; if it were regular as well, the pair would have a common factor. Counting actual forms, retaining the shear and its scaling fiber, puts this entire branch strictly below the target $\binom nq-n$.

Pure bivector coefficients are subject to cross identities $B_iC_j=B_jC_i$, with no individual square-zero identities. Their complete outputs satisfy $B_i d=C_i h$ for every coefficient column. This yields a further uniform exclusion. If a two-form pencil contains a member of rank at least $2q+2$, then

$$
\dim\{(h,d)\in(\Lambda^q\mathbb C^n)^2:Bd=Ch\}<\binom nq-n^2.
$$

Adding every coefficient-pair parameter still leaves dimension below $\binom nq-n$. The proof fixes a symplectic summand of the high-rank member and degenerates the other coefficient modulo it to one of three highest-weight forms. Exact Lefschetz calculations, including the two boundary ranks, give a sufficient rank bound in all three cases. It controls the entire relation space, rather than only one translated family. The exact generic-pencil Hilbert function from Boij–Lundqvist separately gives relation dimension $\binom n{q-2}+n$, including $n$ non-Koszul dimensions; its genericity is not assumed in the uniform rank theorem.

Every remaining coefficient pencil therefore has maximum rank $2r\le2q$. An elementary support lemma gives joint coefficient support at most $3r$. Indeed, choose a maximum-rank matrix $B=\operatorname{diag}(J,0)$ and write the other coefficient in blocks $(A,D;-D^{\mathsf T},E)$. The vanishing Schur complement of $B+tC$ forces $E=0$ and $D^{\mathsf T}J^{-1}D=0$. Its image is isotropic, so $\operatorname{rank}D\le r$ and the common radical has dimension at least $n-3r$. Thus the remaining coefficient pencils have proper support.

The output pair can nevertheless use all spectator directions. On a hyperplane carrying $B,C$, write $h=h_0+v h_1$ and $d=d_0+v d_1$. The relations retain both degrees $q$ and $q-1$, together with $h_0d_0=0$ and $h_1d_0=h_0d_1$. This coupled problem is still open. The global residual-pair bound would itself be stronger than the RC conclusion, so its absence is not a counterexample to RC.

## Cubic carrier

Two further notes control the entire common annihilator of selected pure cubic coefficient spaces, including every lower input and every coefficient-base parameter. At physical dimension $3p$, for even $p\ge8$, their images have dimension strictly below the linear-factor locus.

| Coefficient condition | Result and remaining scope |
| --- | --- |
| Five-plane carrier, coefficient dimension at least seven | The [small-carrier theorem](square-zero-cubic-small-carrier.md) bounds the local annihilator by profile $(0,0,3,10,5,1)$. Coefficient dimension six remains outside this assertion. |
| Six-plane carrier, self-annihilating coefficient space of dimension at least eight, no common linear annihilator | An elementary bivector-shadow lemma gives annihilator profile at most $(0,0,4,12,15,6,1)$. Smaller spaces and common-factor spaces remain. |
| A specified sparse star plus volume | The exact common annihilator is $(x\wedge B,\operatorname{vol}_B,\operatorname{vol}_D\wedge B)$ with $\dim B=3$, $\dim D=2$, and has the same sufficient envelope as the five-plane case. |
| Sparse triangle with selected row profiles $(2,2,2)$ or $(1,2,3)$ | The [sparse-triangle theorem](square-zero-sparse-triangle.md) gives exact annihilator forms and explicit conditions for eliminating or retaining the degree-zero remainder. The smallest six-row rectangular core remains. |
| Rank-one tensor projection without a common linear annihilator | The coefficient space is exactly $\Lambda^3E$ for a four-plane $E$. Its annihilator is $(\Lambda^2E)$, leaving a genuine Pfaffian equation among six even coefficients. |

The last residual is

$$
P_{12}P_{34}-P_{13}P_{24}+P_{14}P_{23}=0.
$$

The higher $E$-degree terms are unrestricted by this equation. A common additional linear factor of the six coefficients is excluded by a five-plane carrier estimate, but the full equation is not solved.

A degree hierarchy alone has a precise limitation. Fix any reduced coefficient family $B\subset\Lambda^p\mathbb C^m$ of square-zero forms. Its coordinate exterior polynomial in $m$ independent weight-one generators is a natural square-zero covariant on every ambient vector space; evaluating those generators at a fixed basis recovers $B$. Thus an arbitrary coefficient base with only degree-one inputs can already encode any fixed finite-dimensional component. Reducing input degrees cannot replace control of the physical image or an effective restriction on that base. The carrier bounds above avoid this issue by bounding actual annihilator families.

## Supported coefficient

The [supported-coefficient criterion](supported-coefficient-descendant.md) continues the independent principal hook route. At a minimal upper-torsion support prime, let $A$ be the local coefficient ring, $I=H_{\mathfrak m}^{\dim A}(A)$, and $D(-)=\operatorname{Hom}_A(-,I)$. With $M$ the top cohomology, $T$ its coefficient torsion, $L=M/T$, and $Q$ the upper torsion, the correction obstruction

$$
B=\Psi(M)/\Psi(T)
$$

has the exact description

$$
D(B)=(V H_I^q)\cap D(L).
$$

Its vanishing is equivalent to disjointness of their socles. The socle of $V H_I^q$ may contain products from higher coefficient layers; it need not equal the ordinary physical descendant space. A specific Tor-dual kernel measures the excess. A finite coefficient thickening already captures the entire condition.

Coefficient derivations act on the supported principal complex and make all degree-$q$ exterior actions nullhomotopic. Consequently the physical $(q-1)$-form action of a saturated descendant has rank at most $\beta_1(Q)$. The first coefficient jet gives the sharper ordinary-descendant bound by the rank of the presentation's linear part.

This is a necessary constraint, not a vanishing argument. Since $Q\ne0$ already supplies an ordinary descendant, any action lower bound valid at that support prime forces the same Betti lower bound independently of the correction obstruction. A putative inequality $R>\beta_1(Q)$ would exclude the prime itself. The higher-layer Tor map and its intersection with persistent classes are still uncontrolled; coefficient differentiation does not provide polynomial degree descent.

## State

The first uniform missing group remains $H_C^{q+1}$ at $N=3q+3$, and all-dimensional propagation remains necessary. The most direct new target is the high-$d$ critical-quotient stratum or the missing generator space $\mathcal G_\beta$, because its control would connect the new uniform action theorem to the actual two-plane obstruction. The residual component classification and the supported-coefficient intersection provide separate routes with explicit remaining conditions.

All new deductions await review. The entry prioritizes exploration; no independent audit of the batch or inherited dependency chain was commissioned, and unchanged certificates were not replayed. All delegated work reached a terminal state. Input files, the older research unit, repository instructions, and retained large artifacts were left unchanged.
