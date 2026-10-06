# The nonic strong alphabet and its exact extension scope

Date: 2026-10-06. Author: `/root/upstream_map`. Status: source audit and consequence theorem, frozen for a fresh complete review. The strong seed at dimension 21 is a separately certified premise; its proof and computational replay belong to `casimir-strong-nonic-seed.md` and the passing independent review `nonic-casimir-review.md`. This note does not recertify that determinant. All statements depending on that seed import its separate acceptance. The general theorem for one even operator and the seven-auxiliary obstruction below do not depend on the new seed or on depth three.

The parent requested the consequence audit, proposed examining the linear auxiliary term, and suggested the hereditary one-variable module mechanism. `/root/upstream_map/nonic_seed_scope_review` independently checked the accepted source assembly and the initial seven-auxiliary obstruction. The author and `/root/upstream_map/linear_auxiliary_scope` independently derived the elementary free-resolution proof; `/root/upstream_map/one_operator_formality` independently derived a free-presentation version and checked the weighted grading and finite filtration. Those participants are contributors to this note and are not its fresh reviewers. No immutable input, accepted source, or historical certificate was changed or replayed. The only new numerical calculation here is the evaluation of binomial coefficients in the obstruction.

## Strong alphabet

Work over characteristic zero. For an actual nonic form $D\in\Lambda^9V$, write $H_D$ for the cohomology of exterior multiplication by $D$. A form on $n=2m+7$ variables is strong if its cohomology is supported in $[m,m+7]$. Its critical exterior map has source degree $p=m-1$ and target degree $p+9$.

The accepted strong-existence inputs, together with the proposed new seed, give the following exact alphabet.

| Dimension $n$ | Critical source $p$ | Strong bottom $m$ | Strong support | Source |
| --- | --- | --- | --- | --- |
| $9$ | $0$ | $1$ | $[1,8]$ | A volume form |
| $13$ | $2$ | $3$ | $[3,10]$ | Accepted inverse-four-form theorem, RESULTS item 8 |
| $17$ | $4$ | $5$ | $[5,12]$ | Accepted unrestricted quartic theorem, RESULTS item 146 |
| $21$ | $6$ | $7$ | $[7,14]$ | Separate invariant-four-form cube certificate |
| $25$ | $8$ | $9$ | $[9,16]$ | Accepted adjacent Laughlin theorem, RESULTS item 91 |

In particular the dimension-17 input really is available. At $q=9$, the quartic source has dimension $A=\binom{17}{4}=2380$. The factorless stratum has coefficient rank at least

$$
r_0=2\binom{13}{4}-1-\binom94=1303,
\qquad 2r_0>A.
$$

The linear-factor locus has dimension $q+6+\binom{16}{3}=575$, less than its universal coefficient rank bound $\binom{13}{4}=715$. The two-stratum argument proves an unrestricted critical isomorphism. This is the stronger accepted quartic argument, not an inference from the older fixed symplectic slice or from the earlier general numerical criterion.

The new dimension-21 source specifies a rational covariant twelve-form $F=\Theta^3$ on $\operatorname{Sym}^{20}\mathbb Q^2$. Its reported invariant weight-zero determinant is $6611$ modulo $65521$ on a basis of size $1636$. Acceptance of that source supplies precisely the missing critical isomorphism at $p=6$. No success at other dimensions or for other invariant powers is inferred here.

## Depth inheritance

The accepted depth theorem defines depth $h$ at bottom $m$ by the condition that every homogeneous Jordan string of multiplication by the same quadratic $L$ has center at least $m+h$. Equivalently,

$$
L^{h-i}:H_D^{m+i}\longrightarrow H_D^{m+2h-i}
\quad\text{is injective for every }0\le i<h.
$$

If an independently strong target exists after adding $2d$ variables, depth $h$ transfers to a nonempty full coefficient open of strong target forms whenever $d+2h\le q-1$. This is a weighted-cone openness argument on the entire coefficient space. It does not say that the target is a restriction-compatible extension of the old form.

At $q=9$, a volume form has depth $h=3$ for any maximal-rank quadratic. Every step

$$
9\longrightarrow13\longrightarrow17\longrightarrow21\longrightarrow25
$$

adds four variables and satisfies the exact cutoff

$$
d+2h=2+6=8=q-1.
$$

Consequently, if the independent strong-21 premise is accepted, each target has a nonempty full strong coefficient open with depth three for a prescribed maximal-rank quadratic. At dimension 25 this gives a single rank-24 quadratic $L$ and actual strong $D$ satisfying the complete list

$$
\boxed{
L^3:H_D^9\hookrightarrow H_D^{15},\qquad
L^2:H_D^{10}\hookrightarrow H_D^{14},\qquad
L:H_D^{11}\hookrightarrow H_D^{13}.}
$$

All three maps use the same physical $L$. The intermediate bottoms are $m=1,3,5,7,9$, with the same pattern $L^3:H^m\to H^{m+6}$, $L^2:H^{m+1}\to H^{m+5}$, and $L:H^{m+2}\to H^{m+4}$. Depth three at dimensions 13 and 17 already follows from the accepted inputs without the new seed. The new seed closes the route through 21 to depth three at 25.

Poincaré duality takes a quadratic string of center $c$ to one of center $25-c$. Thus at dimension 25 every string has center 12 or 13. This is maximal parity depth three; depth four would force both centers to be at least 13 and hence also at most 12. The cohomology is nonzero, so this is impossible.

These open conditions need not hold on the particular invariant witness at 21 or on a particular displayed Laughlin form at 25. The conclusion concerns a nonempty open of full strong coefficient space with a fixed $L$. No family compatibility or fusion determinant is supplied.

## Actual extension consequence

The accepted three-variable construction gives the actual nonic form

$$
C_{28}=D+x_1x_2x_3L^3.
$$

Its exact transferred differential on $H_D\otimes\Lambda\langle x_1,x_2,x_3\rangle$ is $x_1x_2x_3L^3$: two perturbing insertions already exceed auxiliary dimension three. The first depth injection kills degree 9, and exterior duality kills degree 19. Hence

$$
\operatorname{supp}H_{C_{28}}\subseteq[10,18],
$$

which is the closed GCW at dimension 28. One free spectator gives support $[10,19]$, the closed GCW at 29. Further spectators preserve vanishing in every degree at most 9 but do not supply the successively moving lower GCW endpoint.

The accepted six-variable theorem uses the first two depth injections. Set

$$
\Psi=x_1x_2x_3+x_4x_5x_6,
\qquad 0\ne\rho\in\Lambda^5\langle x_1,\ldots,x_6\rangle,
$$

and form

$$
\boxed{C_{31}=D+L^3\Psi+L^2\rho.}
$$

The auxiliary map $\Psi:X\to\Lambda^4X$ is injective. Transfer is exactly first order: $\Psi^2=0$ because $\Psi$ is odd, and the other pairwise auxiliary products have degree at least eight. The two depth injections therefore kill degrees 9 and 10; duality kills degrees 22 and 21. It follows that

$$
\operatorname{supp}H_{C_{31}}\subseteq[11,20],
$$

the closed GCW at dimension 31. These witnesses give nonempty full generic opens by rank semicontinuity. Under the separately accepted GCW-to-RC implication they give RC at dimensions 28, 29, and 31, all already in the current accepted nonic range. They do not furnish a new complete RC dimension.

Adding spectators to $C_{31}$ proves generic vanishing in every degree at most 10 for every $N\ge31$. At $N=32$ the guaranteed spectator support is $[11,21]$, whereas the required GCW is $[12,20]$. Thus this tail is not complete RC beyond 31. The six-variable output is not asserted strong, and the theorem provides no iterative strong output. Neither deletion of a variable nor a compatibility closure follows from it.

## A single even operator admits an exact cohomology model

The following elementary formality statement explains why adding the linear auxiliary term cannot evade the obstruction. It applies uniformly to every positive odd differential degree, and to any one commuting operator of positive even degree.

**Theorem.** Let $M$ be a finite-dimensional $\mathbb Z$-graded vector space with differential $d$ of positive odd degree $q$. Suppose $t$ is a linear operator of positive even degree $2e$ with $dt=td$. Regard $M$ as a differential graded module over $R=\mathbb C[t]$, with $|t|=2e$ and zero differential on $R$. Let $X$ be a finite-dimensional auxiliary space in degree one, and choose actual coefficients

$$
\eta_k\in\Lambda^{q-2ek}X,
\qquad k\ge0,\quad q-2ek>0.
$$

Coefficients whose indicated auxiliary degree exceeds $\dim X$ are zero. Set $\theta=\sum_k t^k\eta_k$. On $M\otimes\Lambda X$, use the total differential

$$
\mathcal D(m\otimes\alpha)
=dm\otimes\alpha
+(-1)^{|m|}\sum_k t^km\otimes(\eta_k\wedge\alpha).
$$

Then there is a noncanonical graded $R$-module isomorphism

$$
\boxed{
H(M\otimes\Lambda X,\mathcal D)
\cong
H\!\left(H(M,d)\otimes\Lambda X,
\Gamma_H\sum_k t^k\otimes\mu_{\eta_k}\right).}
$$

Thus every such auxiliary coupling is determined by the graded cohomology module and the action of the single even operator. No separate unknown higher operation is required.

**Proof.** The operator $t$ is nilpotent because it raises degree on a finite graded space. Choose homogeneous Jordan strings, equivalently a graded decomposition

$$
H(M,d)=\bigoplus_x R/(t^{r_x})x.
$$

For each homogeneous generator $x$, choose $a_x\in M$ representing $x$, so $da_x=0$. Since $t^{r_x}x=0$ in cohomology, choose a homogeneous $c_x$ satisfying

$$
dc_x=t^{r_x}a_x,
\qquad |c_x|=|x|+2er_x-q.
$$

If that degree lies outside $M$ and the right side is zero, $c_x=0$ is permitted. Define the free graded $R$-module

$$
P_x=Ru_x\oplus Rv_x,
\qquad |u_x|=|x|,
\qquad |v_x|=|x|+2er_x-q,
$$

with $du_x=0$ and $dv_x=t^{r_x}u_x$. Its differential has precisely physical degree $q$ and odd parity. Multiplication by $t^{r_x}$ is injective on the free $R$-summand, so $H(P_x)=R/(t^{r_x})u_x$. For $P=\bigoplus_xP_x$, the maps

$$
M\longleftarrow P\longrightarrow H(M,d),
\qquad
(u_x,v_x)\longmapsto(a_x,c_x),
\qquad
(u_x,v_x)\longmapsto(x,0)
$$

are degree-preserving, $R$-linear quasi-isomorphisms. This is an explicit construction; it does not assume an abstract identification of weighted or periodic derived categories.

Tensor both maps over $R$ with $K=R\otimes\Lambda X$, whose differential is multiplication by the odd element $\theta$. The tensor sign is $(-1)^{|m|}$ as displayed. All coefficients of $R$ are even, so $R$-linearity makes both resulting maps chain maps. Moreover $\theta^2=0$ in the graded-commutative algebra, and the two odd differentials anticommute by the tensor sign.

Filter each tensor complex by descending auxiliary degree:

$$
F^a=\bigoplus_{j\ge a}(\text{old module})\otimes\Lambda^jX,
\qquad 0\le a\le\dim X+1.
$$

Every term of $\theta$ raises auxiliary degree positively. Thus each associated-graded differential is just the old differential, and the induced maps are finite direct sums of shifted copies of the original quasi-isomorphisms. Induction through the finitely many filtration short exact sequences proves that both tensor maps are quasi-isomorphisms. This requires no unbounded-filtration convergence statement, even though $P$ is free and infinite-dimensional as a vector space. The tensor zigzag gives the claimed cohomology isomorphism, preserving physical degree and the $R$ action.

For an actual odd form $D\in\Lambda^qV$ and a fixed actual even form $B\in\Lambda^{2e}V$, take $M=\Lambda V$, $d=D\wedge-$, and $t=B\wedge-$. The theorem computes the actual principal cohomology of the whole family

$$
D+\sum_{k\ge0,\,q-2ek>0}B^k\eta_k
$$

by the displayed primary action on $H_D\otimes\Lambda X$. Ordering old variables before auxiliary variables gives exactly the tensor sign in the theorem. For several independent even operators, this proof does not apply: the relevant polynomial module need not have a free resolution of length one. The theorem is specific to dependence on one common operator, not to the number of its powers or auxiliary coefficients.

## Seven-variable obstruction for the complete quadratic-power family

There is an unconditional obstruction for the entire literal polynomial family in one quadratic, including a linear auxiliary term.

**Proposition.** Let $D$ be any strong nonic form on a 25-dimensional space $V$, let $L\in\Lambda^2V$ be arbitrary, and let $X$ have dimension seven. For any actual $\tau\in X$, $\Psi\in\Lambda^3X$, $\rho\in\Lambda^5X$, and $\sigma\in\Lambda^7X$, set

$$
F=D+L^4\tau+L^3\Psi+L^2\rho+L\sigma.
$$

Then

$$
\boxed{h_F^{11}=h_F^{21}\ge1{,}529{,}361.}
$$

In particular this entire family fails GCW at dimension 32. Depth three is not needed for this obstruction.

**Proof.** Apply the preceding theorem with $q=9$ and $e=1$. Strongness gives $\operatorname{supp}H_D\subseteq[9,16]$, so $L^4=0$ on $H_D$: it raises old degree by eight. Therefore the full family, with arbitrary $\tau$, has the same cohomology as the exact model with differential

$$
d=\Gamma_HL^3\otimes\mu_\Psi+
\Gamma_HL^2\otimes\mu_\rho+
\Gamma_HL\otimes\mu_\sigma,
$$

where $\Gamma_H$ is $(-1)^{\text{old degree}}$. No contraction commuting with $L$ is assumed, and no mixed higher transfer term is discarded without justification: the free-resolution theorem supplies a complete quasi-isomorphic model.

Under the top pairing on the odd-dimensional space $X$, the map $\rho:X\to\Lambda^6X$ corresponds to the alternating bilinear form $(x,y)\mapsto\operatorname{vol}_X(\rho\wedge x\wedge y)$. Every alternating $7\times7$ matrix has nonzero kernel. Choose $0\ne x\in\ker\mu_\rho$.

Strongness and rank-nullity give

$$
\begin{aligned}
h_D^9&=\binom{25}{9}-\binom{25}{18}-1=1{,}562{,}274,\\
h_D^{10}&=\binom{25}{10}-\binom{25}{19}-25=3{,}091{,}635,\\
h_D^{16}&=h_D^9.
\end{aligned}
$$

Indeed the degree-18 and degree-19 groups vanish, so the preceding maps are surjective; the maps from degrees zero and one are injective by strongness. Consequently

$$
K=\ker(L^3:H_D^{10}\to H_D^{16})
\quad\text{satisfies}\quad
\dim K\ge3{,}091{,}635-1{,}562{,}274=1{,}529{,}361.
$$

For every $\alpha\in K$, the total-degree-11 vector $\alpha\otimes x$ is a transferred cycle: the $\Psi$ term vanishes because $L^3\alpha=0$, the $\rho$ term because $\rho x=0$, and the $\sigma$ term because its auxiliary degree would be eight. There is no incoming differential from total degree $11-9=2$, below the old bottom nine. Thus $K\otimes\langle x\rangle$ embeds in cohomology. Actual exterior duality on dimension 32 gives the identical bound in degree 21. This proves the proposition.

For the depth-three pair above, duality makes $L^3:H_D^{10}\to H_D^{16}$ surjective, so $\dim K$ equals the displayed lower bound. This equality for the old kernel is not an assertion that the full new cohomology has only those classes.

## Absorbing the linear term does not evade the obstruction

There is a direct cone interpretation of the strengthened obstruction. If $\tau\ne0$, write $X=\mathbb Cz\oplus Y$ with $z=\tau$ and $\dim Y=6$, and decompose

$$
\Psi=\psi_3+z\psi_2,\qquad
\rho=r_5+zr_4,\qquad
\sigma=zs_6.
$$

All the coefficients on the right are actual exterior forms on $Y$. Then

$$
F=C+zQ,
\qquad
C=D+L^3\psi_3+L^2r_5,
\qquad
Q=L^4+L^3\psi_2+L^2r_4+Ls_6.
$$

Here $C$ is a nonic form on dimension 31 and $Q$ is an actual even eight-form. The exact cone sequence in total degree $p$ is

$$
0\longrightarrow\operatorname{coker}(Q:H_C^{p-9}\to H_C^{p-1})
\longrightarrow H_F^p
\longrightarrow\ker(Q:H_C^p\to H_C^{p+8})\longrightarrow0.
$$

For the depth-three pair $(D,L)$ obtained earlier, if $\psi_3$ is the two-volume cubic and $r_5\ne0$, the accepted construction above gives $\operatorname{supp}H_C\subseteq[11,20]$. The cone is then supported in $[11,21]$; its degree-11 group is exactly

$$
H_F^{11}\cong\ker(Q:H_C^{11}\to H_C^{19}).
$$

Exterior duality takes care of the other forbidden endpoint, degree 21. Thus within this subfamily, GCW32 would be equivalent to injectivity of the concrete map

$$
Q:H_C^{11}\longrightarrow H_C^{19}.
$$

The strengthened proposition proves that this map is never injective for these actual common-quadratic coefficients. Its kernel has dimension at least $1{,}529{,}361$. Absorbing the linear term into this cone therefore does not create a possible exception.

One can instead first absorb the linear term by setting $E=D+zL^4$ on dimension 26. Since $L^4$ raises old cohomological degree by eight and $H_D$ is supported in $[9,16]$, it acts as zero on $H_D$. The cone sequence therefore gives graded vector-space exact sequences

$$
0\longrightarrow zH_D^{k-1}\longrightarrow H_E^k\longrightarrow H_D^k\longrightarrow0.
$$

In fact these sequences split as graded $\mathbb C[L]$-modules. For a homogeneous cyclic generator $x$ of $H_D$ with relation $L^rx=0$, one has $r\le4$. Choose $Da=0$ representing $x$ and $Dc=L^ra$. Ordering the displayed $z$ on the left, the class

$$
s(x)=[a+zL^{4-r}c]
$$

is an $E$-cycle: the two contributions $zL^4a$ cancel because $D$ is odd. It projects to $x$, and $L^rs(x)=[Ec]=0$. Extending separately on every cyclic summand gives a graded $\mathbb C[L]$-linear section. Its $z$-multiple is $[za]$, so this also gives the expected action of $z$.

The general formality theorem is the stronger statement needed for all remaining auxiliary terms simultaneously. Although an arbitrary chosen contraction can display nonzero mixed higher terms, the free-resolution zigzag removes them without changing cohomology. The linear term is therefore harmless for every choice of the other common-quadratic coefficients. Arbitrary independent old coefficients, including dependence on several independent even operators, remain outside this obstruction.

## Source binding and review boundary

The following immutable files are under `input/upstream/work/`. The audit read the complete main source/review pairs and the indicated accepted result entries. The adjacent endpoint is bound to the complete uniform algebraic review, not only to its earlier short descent review.

| Source | SHA-256 |
| --- | --- |
| `inverse-fourform-seeds.md` | `e5c8a0e91369df2fa09fb3197da62e43ceb82895bd13e9ac62d2680b6700307d` |
| `inverse-fourform-independent-review.md` | `67f7f3d3543037fd9e3570dc0b60e5d7febbe90c939c878914c381ab7044292f` |
| `critical-even-source-refined-incidence-and-quartic-tail.md` | `1dec28f49dceb6c149521c36a38ba8f6a238143e7bb93329b896daf844a8dbdf` |
| `critical-even-source-refined-incidence-and-quartic-tail-fresh-review.md` | `e31a8a2244372cebe4dca77604accdf72106fd1f04f8be0d4a6b6f81a192f006` |
| `adjacent-laughlin-contravariant-ideal-descent.md` | `a8c9d83dbfe06a34e9494c739ab1a1e1f5ad25290c846dace24d8c6da1fae0ce` |
| `adjacent-laughlin-uniform-algebraic-review.md` | `64933d8d6cd93596003dd27b0a2c1ebcc785cb944364333241931cce4846f128` |
| `all-odd-q-lefschetz-depth-and-conditional-first-gap.md` | `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8` |
| `all-odd-q-lefschetz-depth-and-conditional-first-gap-fresh-review.md` | `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4` |
| `all-odd-q-six-auxiliary-extension-and-septic25.md` | `1ab4a09385e715fc3583c668764d68d003e2d9ed339fe072fc3b2a50b7ea1171` |
| `all-odd-q-six-auxiliary-extension-and-septic25-scaling-fresh-review.md` | `af1b634983039b8bf0351f0dbff753c65366b354914d266a0841711f02bf05b9` |

The new premise is bound separately to `msg/casimir-strong-nonic-seed.md`, SHA-256 `9b409e559dbc8570267934c74a8bf89217c0797d25cf09e47d381b94ef0be2ba`. Its deterministic generator and recorded certificate have hashes `c10d38cd9dc3dda373b0c6c9ee0a8f16873f989a97a777bc3b07137166a6addf` and `6166dc959d5137c42c174a35ca0c77e62ae5f4d294972ec8f77e60c7b7f05482`, respectively. The independent full proof and replay review is `msg/nonic-casimir-review.md`, SHA-256 `1b56dc19658ff36a7c4316994c6330d235caeb0bb01f839f2a799389d7563c50`. This note imports only the strong-21 conclusion after its separate acceptance and makes no independent computational certification claim.

The new depth-three consequence, general one-operator formality theorem, and unconditional seven-variable obstruction require a fresh complete source-bound review of this note before promotion. Accepting the new seed does not bypass that review or prove a general compatibility theorem. The applications of the earlier three- and six-variable bridges above give no complete RC dimension beyond 31.
