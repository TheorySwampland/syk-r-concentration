# Eight auxiliary variables give nonic concentration at dimension 33

Date: 2026-10-06. Author: `/root/upstream_map`. Status: complete analytic proof, frozen for a fresh whole-source review. This theorem uses the separately reviewed strong nonic seed at dimension 21 and the depth-three consequence and exact one-operator model in `nonic-seed-bridge.md`. It requires no new determinant, coefficient search, or numerical rank calculation.

The parent proposed testing eight auxiliary variables after the one-operator theorem was found. The author, `/root/upstream_map/linear_auxiliary_scope`, and `/root/upstream_map/one_operator_formality` independently derived and checked the full string list, the mixed degree-eleven map, and the simultaneous existence conditions. These participants are contributors, not fresh reviewers. The parent also identified the singleton obstruction for positive quadratic powers in larger auxiliary dimension. No immutable input or previously accepted artifact was changed.

## Statement

**Theorem.** Let $D\in\Lambda^9V$ be an actual strong nonic form on a 25-dimensional space, and suppose a single actual quadratic $L\in\Lambda^2V$ has depth three on $H_D$. Thus $\operatorname{supp}H_D\subseteq[9,16]$ and

$$
L^3:H_D^9\hookrightarrow H_D^{15},\qquad
L^2:H_D^{10}\hookrightarrow H_D^{14},\qquad
L:H_D^{11}\hookrightarrow H_D^{13}
$$

are injective. Let $X$ be an eight-dimensional auxiliary space. There exist actual forms $\Psi\in\Lambda^3X$, $\rho\in\Lambda^5X$, and $\sigma\in\Lambda^7X$ such that

$$
\boxed{F=D+L^3\Psi+L^2\rho+L\sigma}
$$

has principal exterior cohomology supported in $[12,21]$. An arbitrary term $L^4\tau$, $\tau\in X$, can also be included without changing its cohomology dimensions. These are actual nonic forms on 33 variables, and $[12,21]$ is exactly the closed GCW at that dimension.

The independent strong alphabet and the accepted depth bridge, as assembled in `nonic-seed-bridge.md`, supply the required pair $(D,L)$. Therefore the theorem gives a nonempty full coefficient Zariski-open locus of nonic forms satisfying GCW at dimension 33. Under the separately accepted GCW-to-RC implication, it gives RC at $(q,N)=(9,33)$.

This adds an isolated dimension beyond the previously accepted range through 31. It does not prove dimension 32 or 34, and it does not assert a consecutive range through 33.

## Simultaneously attainable auxiliary condition

It is enough to choose the auxiliary coefficients with the following properties:

$$
\begin{aligned}
&\mu_\Psi:\Lambda^2X\longrightarrow\Lambda^5X&&\text{injective},\\
&\rho\notin\Psi\wedge\Lambda^2X,\\
&\mu_\rho:X\longrightarrow\Lambda^6X&&\text{injective},\\
&\sigma\ne0.
\end{aligned}
\tag{1}
$$

The first condition is available from the accepted inverse-four-form seed at $(q,N)=(3,7)$. Let $Y$ have dimension seven, let $\Psi\in\Lambda^3Y$ be a strong cubic from that theorem, and write $X=Y\oplus\mathbb Cz$. The map $\Psi:\Lambda^2Y\to\Lambda^5Y$ is an isomorphism, and $\Psi:Y\to\Lambda^4Y$ is injective. On

$$
\Lambda^2X=\Lambda^2Y\oplus(zY),
$$

their images have different $z$-degrees. Hence the same $\Psi$ has the required injective map $\Lambda^2X\to\Lambda^5X$. No cubic rank computation is imported beyond the accepted analytic theorem.

For a fixed nonzero $x\in X$, the condition $x\wedge\rho=0$ is equivalent to

$$
\rho\in x\wedge\Lambda^4(X/\mathbb Cx),
$$

a vector space of dimension $\binom74=35$. The closed incidence over $[x]\in\mathbb P(X)$ consequently has dimension at most

$$
7+35=42<56=\dim\Lambda^5X.
$$

Its projection is closed because the projective factor is proper. Thus the forms for which $\rho:X\to\Lambda^6X$ is injective constitute a nonempty Zariski-open subset of $\Lambda^5X$. For the fixed $\Psi$ chosen above, the subspace $\Psi\wedge\Lambda^2X$ has dimension $\binom82=28<56$. Its complement is another nonempty open. Irreducibility of $\Lambda^5X$ makes their intersection nonempty, so both conditions on $\rho$ hold simultaneously. Finally choose any nonzero $\sigma\in\Lambda^7X$.

This is an existence argument for one actual tuple satisfying all conditions, followed by openness. It does not choose independent matrices in place of exterior multiplication.

## Complete string calculation

The exact one-even-operator theorem in `nonic-seed-bridge.md` identifies the cohomology of $F$ with the cohomology of

$$
H_D\otimes\Lambda X,
\qquad
\delta=\Gamma_H\left(L^3\otimes\mu_\Psi+L^2\otimes\mu_\rho+L\otimes\mu_\sigma\right).
\tag{2}
$$

Here $\Gamma_H$ is $(-1)^{\text{old degree}}$. The theorem applies even though mixed higher terms need not vanish for an arbitrary chosen contraction on eight auxiliaries. It provides a full graded quasi-isomorphism through an explicit free resolution over $\mathbb C[L]$.

Write $t=L$ and consider a homogeneous string $R/(t^r)u$, where $R=\mathbb C[t]$, $|t|=2$, $|u|=a$, and the string center is $a+r-1$. Depth three gives center at least 12. Exterior duality takes a center $c$ to $25-c$, so every center is 12 or 13. Since the entire module is supported in $[9,16]$, the complete list of possible $(a,r)$ is

$$
(9,4),(10,3),(11,2),(12,1),
\qquad
(10,4),(11,3),(12,2),(13,1).
\tag{3}
$$

On a fixed string, the sign $\Gamma_H=(-1)^a$ is constant, since powers of $t$ have even degree. It is an overall nonzero scalar and does not affect any injectivity test. Formula (2) therefore reduces to multiplication by

$$
t^3\Psi+t^2\rho+t\sigma
\quad\text{on}\quad R/(t^r)u\otimes\Lambda X.
$$

Only strings beginning at degree at most eleven contribute below the desired lower endpoint. The following table lists every required test; entries refer to a component of the differential that is already injective.

| String $(a,r)$ | Total degree 9 | Total degree 10 | Total degree 11 |
| --- | --- | --- | --- |
| $(9,4)$ | $1\mapsto\Psi$ | $x\mapsto\Psi x$ | The mixed map (4) |
| $(10,4)$ | No source | $1\mapsto\Psi$ | $x\mapsto\Psi x$ |
| $(10,3)$ | No source | $1\mapsto\rho$ | $x\mapsto\rho x$ |
| $(11,3)$ | No source | No source | $1\mapsto\rho$ |
| $(11,2)$ | No source | No source | $1\mapsto\sigma$ |
| The three strings beginning at $12$ or $13$ | No source | No source | No source |

The first condition in (1) implies both $\Psi\ne0$ and injectivity of $\Psi:X\to\Lambda^4X$. Indeed a nonzero vector killed by $\Psi$ can be wedged with a suitable other vector to give a nonzero two-vector killed by $\Psi$, a contradiction. The conditions on $\rho$ similarly imply $\rho\ne0$. Thus all entries other than the mixed map follow immediately from (1).

For $(a,r)=(9,4)$ at total degree eleven, the source is

$$
u\otimes\Lambda^2X\ \oplus\ tu\otimes\mathbb C.
$$

Its differential, in the two possibly nonzero target components $t^3u\otimes\Lambda^5X$ and $t^2u\otimes\Lambda^7X$, is

$$
(\alpha,c)\longmapsto
\bigl(\Psi\wedge\alpha+c\rho,\ \rho\wedge\alpha+c\sigma\bigr).
\tag{4}
$$

The omitted $t\sigma\alpha$ term has auxiliary degree nine and is zero because $\dim X=8$; the omitted $t^4\Psi c$ term is zero in the length-four string. If the first component in (4) vanishes, then $c\rho\in\Psi\wedge\Lambda^2X$. The second condition in (1) forces $c=0$, and injectivity of $\mu_\Psi$ then forces $\alpha=0$. Thus even the first component of (4) is injective.

All string summands are preserved by (2), so no cancellation occurs between different strings. The exact model begins in total degree nine. There are no incoming differentials to degrees nine, ten, or eleven, whose possible source degrees would be zero, one, or two. The table proves vanishing in all three degrees, and lower degrees are absent already.

Since $F$ is an actual odd form on 33 variables, principal exterior Poincaré duality identifies cohomology in degree $p$ with the dual of cohomology in degree $33-p$. The lower vanishing through degree eleven therefore gives upper vanishing from degree 22 onward. The remaining support is exactly bounded by

$$
\left\lceil\frac{33-9}{2}\right\rceil=12,
\qquad
\left\lfloor\frac{33+9}{2}\right\rfloor=21.
$$

This proves the actual-witness assertion. Vanishing of finitely many cohomology groups is a rank-open condition in the full affine space $\Lambda^9(V\oplus X)$. The witness makes that open nonempty, and irreducibility makes it dense. No compatibility-family closure is used.

Finally, $L^4H_D=0$ because $H_D$ is supported in $[9,16]$. The exact one-operator theorem therefore makes an arbitrary added $L^4\tau$ invisible in model (2), proving the extra assertion in the theorem.

## Range and the positive-power limitation

The construction proves the complete closed GCW only at $N=33$. A free spectator would give support $[12,22]$ at dimension 34, whereas that dimension requires $[13,21]$. No assertion at 32 or 34 follows. Further spectators do give generic vanishing in every fixed degree at most eleven for every $N\ge33$.

The string multiplicities clarify why merely adding more auxiliaries to the same positive-power family cannot advance the lower endpoint. Strongness gives

$$
\begin{aligned}
h_D^9&=\binom{25}{9}-\binom{25}{18}-1=1{,}562{,}274,\\
h_D^{10}&=\binom{25}{10}-\binom{25}{19}-25=3{,}091{,}635,\\
h_D^{11}&=\binom{25}{11}-\binom{25}{20}-\binom{25}{2}=4{,}403{,}970,\\
h_D^{12}&=\binom{25}{12}-\binom{25}{21}-\binom{25}{3}=5{,}185{,}350.
\end{aligned}
$$

Duality pairs the two center types of each length with equal multiplicities. Comparing these four successive dimensions with (3) gives

| Length | Paired starting degree | Multiplicity of each string type |
| --- | --- | --- |
| $4$ | $9,10$ | $1{,}562{,}274$ |
| $3$ | $10,11$ | $1{,}529{,}361$ |
| $2$ | $11,12$ | $1{,}312{,}335$ |
| $1$ | $12,13$ | $781{,}380$ |

For this depth-three pair, the $781{,}380$ singleton strings beginning in degree twelve are annihilated by every positive power of $L$. For any number of auxiliaries, a coupling of the restricted form

$$
D+L^4\eta_1+L^3\eta_3+L^2\eta_5+L\eta_7
\tag{5}
$$

therefore leaves at least $781{,}380$ cohomology classes in degree twelve. This follows from the exact one-operator model; the singleton summands have zero induced differential and there is no incoming total degree-three space. Since GCW excludes degree twelve at every $N\ge34$, family (5) cannot give the desired concentration in those dimensions for a depth-three old pair.

This restriction deliberately excludes a pure auxiliary term $\eta_9$. Once the auxiliary dimension is at least nine, such a term exists in the complete polynomial family and acts on the singleton strings. The argument above does not exclude that enlarged family. It also says nothing against arbitrary independent old coefficients, and it is not a refutation of generic RC in any dimension.

## Frozen dependency and review boundary

The exact foundation is `msg/nonic-seed-bridge.md`, SHA-256 `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81`. It proves the needed depth-three pair from the independently strong alphabet and states and proves the uniform one-even-operator model used here. Its full source/review bindings are part of that frozen source.

The only additional input is the accepted cubic instance of `input/upstream/work/inverse-fourform-seeds.md`, SHA-256 `e5c8a0e91369df2fa09fb3197da62e43ceb82895bd13e9ac62d2680b6700307d`, with independent review `inverse-fourform-independent-review.md`, SHA-256 `67f7f3d3543037fd9e3570dc0b60e5d7febbe90c939c878914c381ab7044292f`. This source proves the required actual cubic seed analytically; no saved numerical certificate was replayed.

The strong-21 premise is `msg/casimir-strong-nonic-seed.md`, SHA-256 `9b409e559dbc8570267934c74a8bf89217c0797d25cf09e47d381b94ef0be2ba`, with the independent complete proof and replay review `msg/nonic-casimir-review.md`, SHA-256 `1b56dc19658ff36a7c4316994c6330d235caeb0bb01f839f2a799389d7563c50`.

A fresh uninvolved reviewer must read this whole source and its exact foundation before promotion. The argument is a new eight-variable extension, not a consequence already asserted by the earlier three- or six-variable theorem. Its dimension-33 conclusion is independent of any later experiment with nine or more auxiliary variables.
