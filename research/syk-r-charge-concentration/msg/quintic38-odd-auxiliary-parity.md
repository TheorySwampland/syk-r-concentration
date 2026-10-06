# Odd auxiliary parity and the next quintic seed

Date: 2026-10-06. Author: `/root/higher_critical_probe`. Status: complete analytic reduction, frozen for a fresh whole-source review. The parent requested a parity and incoming-boundary audit of the one-quadratic route to the first remaining quintic dimension, $N=38$. `/root/higher_critical_probe/replay/casimir_form` independently checked the cone criterion, binomial arithmetic, and role-exchanged sufficient construction. These participants are contributors, not fresh reviewers. Verification used exact binomial arithmetic only. No exterior matrix, coefficient trial, numerical rank, historical certificate replay, immutable input edit, or change to an earlier frozen source was made.

## Result

The immutable archive supplies strong quintic seeds with full quadratic depth in precisely the following accepted nonzero seed bank:

$$
n\in\{5,9,13,15,17,21\}.
$$

For each such old dimension, put $s=38-n$ and consider the complete family polynomial in one actual old quadratic,

$$
F=D+\rho+L\Psi+L^2\tau,
\qquad
D\in\Lambda^5V_n,\quad L\in\Lambda^2V_n,
\quad
(\rho,\Psi,\tau)\in\Lambda^5X_s\oplus\Lambda^3X_s\oplus X_s.
\tag{1}
$$

Five of these six dimension splits are excluded by alternating parity after the actual incoming image is removed. The unique split not excluded is

$$
\boxed{n=13,\qquad s=25.}
$$

For an accepted strong full-depth pair $(D,L)$ on thirteen variables, (1) gives GCW in dimension 38 if and only if the same actual auxiliary coefficients satisfy

$$
\boxed{
\operatorname{supp}H_\rho\subseteq[11,14],
\qquad
\Psi:H_\rho^{11}\longrightarrow H_\rho^{14}
\text{ is an isomorphism}.}
\tag{2}
$$

The cubic map in (2) is an actual alternating pairing on a $2{,}250{,}000$-dimensional cohomology space. Its nondegeneracy is unproved. The condition is equivalent to strongness of the restricted two-variable extension $\rho+xy\Psi$ on 27 variables. Parity permits (2); it does not establish it.

There is a weaker sufficient new input for the original dimension-38 problem: **mere strong quintic existence in dimension 25**. Once that exists, the accepted four-spectator inheritance supplies its bottom quadratic injection, and the already accepted auxiliary thirteen-variable cubic isomorphism supplies the other block. This interchanges the two spaces rather than assuming the unproved cubic isomorphism on 25 variables. Thus a new strong25 seed alone would prove actual and generic GCW/RC38 by an already accepted gluing theorem.

## Accepted old input

For an odd-dimensional strong quintic, write

$$
n=2m+3,
\qquad
\operatorname{supp}H_D\subseteq[m,m+3],
\qquad
(h_m,h_{m+1},h_{m+2},h_{m+3})=(a,b,b,a).
$$

Full quadratic depth here means that the same actual quadratic $L$ injects $H_D^m$ into $H_D^{m+2}$. Its square is zero on all cohomology by support. The archive's accepted inheritance source supplies this property for $n=5,9,13,17,21$; the accepted gluing source supplies it for the independently constructed strong15 locus. In each dimension it can be imposed on a nonempty full coefficient open with a fixed maximal-rank quadratic.

| Old $n$ | $m$ | $a$ | $b$ | $b-a$ |
| --- | --- | --- | --- | --- |
| 5 | 1 | 5 | 10 | 5 |
| 9 | 3 | 75 | 125 | 50 |
| 13 | 5 | 1,000 | 1,625 | 625 |
| 15 | 6 | 3,625 | 5,875 | 2,250 |
| 17 | 7 | 13,125 | 21,250 | 8,125 |
| 21 | 9 | 171,875 | 278,125 | 106,250 |

The archive's later fifteen-variable cubic-port theorem strengthens the input at $n=15$ but supplies no further strong old dimension. Its accepted finite-range composition, item 216 of `input/upstream/output/RESULTS.md`, explicitly uses this same six-element seed bank, proves quintic GCW/RC through 37, and does not assert strong25. GCW in a neighboring odd dimension is not being substituted for strongness.

This list concerns nonzero quintic seeds with $n\ge q=5$, the domain used by the accepted uniform strong-seed theorem. Allowing a zero coefficient on three variables gives a trivial additional depth-one module, but the split $3+35$ would require an impossible strong35 auxiliary form. A zero coefficient on one variable has no quadratic action and would simply require an unknown strong37 form followed by a spectator. It supplies no accepted new route or smaller seed premise.

## Exact model and lower cutoff

Let $t$ denote the induced action of $L$, with $|t|=2$, and set $R_r=\mathbb C[t]/(t^r)$. Duality of the bottom injection gives the surjection $L:H_D^{m+1}\to H_D^{m+3}$. The full homogeneous decomposition is therefore

$$
H_D\cong
aR_2[m]\oplus aR_2[m+1]
\oplus(b-a)R_1[m+1]\oplus(b-a)R_1[m+2],
\tag{3}
$$

where $[u]$ means that the string generator has degree $u$. Every displayed multiplicity is positive.

The reviewed one-even-operator theorem identifies the cohomology of the actual form (1) with that of the exact model on $H_D\otimes\Lambda X_s$. Since $t^2=0$ on (3), the linear auxiliary coefficient $L^2\tau$ has no effect on this model, simultaneously with all other coefficients. This conclusion uses the proved one-operator formality theorem; it does not discard higher terms from an arbitrary contraction.

Up to a constant old-parity sign on each string, the two model differentials are

$$
\delta_1=\rho\quad\text{on }R_1\otimes\Lambda X_s,
\qquad
\delta_2=\rho+t\Psi\quad\text{on }R_2\otimes\Lambda X_s.
\tag{4}
$$

All $s$ here are odd. Put $d=(s-3)/2$. At total dimension 38 the closed quintic window is $[17,21]$, and

$$
m+d=\frac{n-3+s-3}{2}=16.
$$

The length-two string starting at $m$ requires $H^k(\delta_2)=0$ for every $k\le d$. The other length-two string imposes only the smaller cutoff $d-1$. The singleton starting at $m+1$ requires $H_\rho^k=0$ for every $k\le d-1$, while its partner imposes only $d-2$. Because all four multiplicities are positive, these conditions are necessary as well as sufficient for lower vanishing. Actual exterior duality then supplies upper vanishing. Thus

$$
\boxed{
F\text{ has GCW38}
\iff
\left\{
\begin{array}{l}
H_\rho^k=0\quad(k\le d-1),\\
H^k(\delta_2)=0\quad(k\le d).
\end{array}\right.}
\tag{5}
$$

The first condition, together with duality on $s=2d+3$ variables, is exactly strongness of $\rho$ with support $[d,d+3]$.

## The remaining cubic is an ordinary cohomology map

The subcomplex $t\Lambda X$ and the quotient of the length-two complex give the exact sequence

$$
0\longrightarrow
\operatorname{coker}\!\left(
\Psi:H_\rho^{k-5}\longrightarrow H_\rho^{k-2}\right)
\longrightarrow H^k(\delta_2)
\longrightarrow
\ker\!\left(
\Psi:H_\rho^k\longrightarrow H_\rho^{k+3}\right)
\longrightarrow0.
\tag{6}
$$

For example, on literal representatives the differential is

$$
\delta_2(\alpha+t\beta)
=\rho\alpha+t(\Psi\alpha+\rho\beta).
\tag{7}
$$

The connecting map in (6) is induced by this same actual $\Psi$; a convention-dependent overall sign would not change either term. If $\rho$ is strong, the cokernel target is below $d$ for all $k\le d$. The kernel term also vanishes for $k<d$. At $k=d$, it is exactly the kernel of $\Psi:H_\rho^d\to H_\rho^{d+3}$. Duality makes these two spaces equidimensional. Consequently (5) becomes

$$
\boxed{
\rho\text{ strong on }s=2d+3,
\qquad
\Psi:H_\rho^d\overset{\sim}{\longrightarrow}H_\rho^{d+3}.}
\tag{8}
$$

No incoming image has been removed from the problem by replacing cohomology with a chain kernel. In particular (8) remains valid when $d\ge5$, which holds in every row used here.

Realize $t=xy$ on two additional ordinary variables. The exterior complex of $\rho+xy\Psi$ is the direct sum of the length-two complex and the two singleton complexes $x\Lambda X$ and $y\Lambda X$. Thus (8) is also equivalent to strong support $[d+1,d+4]$ for this restricted coefficient on $s+2$ variables. This is the quintic specialization of the accepted symplectic-model support identity. It does not assert that every strong form on $s+2$ variables has the displayed decomposition.

## Parity with the incoming image retained

On the length-two Frobenius algebra, put

$$
E_k=\Lambda^kX_s\oplus t\Lambda^{k-2}X_s,
\qquad
e_k=\binom{s}{k}+\binom{s}{k-2},
\tag{9}
$$

with out-of-range binomial coefficients zero. Its top degree is $s+2=2d+5$. The degree-$d$ map is paired with itself by

$$
B(u,v)=[t\operatorname{vol}_{X_s}]\bigl((\rho+t\Psi)uv\bigr),
\qquad u,v\in E_d.
\tag{10}
$$

It is symmetric for even $d$ and alternating for odd $d$. The actual incoming subspace $I=\delta_2E_{d-5}$ lies in its radical because $\delta_2^2=0$. If the necessary lower exactness holds, repeated rank-nullity in the residue chain gives

$$
\begin{aligned}
\dim I&=e_{d-5}-e_{d-10}+e_{d-15}-\cdots,\\
\dim(E_d/I)&=\kappa_s=e_d-e_{d-5}+e_{d-10}-e_{d-15}+\cdots.
\end{aligned}
\tag{11}
$$

Exactness at degree $d$ would make the descended form on $E_d/I$ nondegenerate. Therefore odd $d$ requires even $\kappa_s$. If the lower exactness needed to compute (11) fails, the desired GCW has already failed; no extra premise is being assumed in the exclusion.

The complete length-two table is:

| Old $n$ | Auxiliary $s$ | $d$ | $e_d$ | Required incoming rank | $\kappa_s$ | Length-two verdict |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 33 | 15 | 1,610,324,760 | 106,202,405 | 1,504,122,355 | Alternating odd quotient: excluded |
| 9 | 29 | 13 | 102,461,205 | 4,763,482 | 97,697,723 | Alternating odd quotient: excluded |
| 13 | 25 | 11 | 6,500,375 | 189,725 | 6,310,650 | Alternating even quotient: undecided |
| 15 | 23 | 10 | 1,634,380 | 35,419 | 1,598,961 | Symmetric quotient: test singleton |
| 17 | 21 | 9 | 410,210 | 6,195 | 404,015 | Alternating odd quotient: excluded |
| 21 | 17 | 7 | 25,636 | 137 | 25,499 | Alternating odd quotient: excluded |

For transparency, the residue-chain terms from which the incoming ranks are computed are

$$
\begin{array}{c|l}
s&(e_d,e_{d-5},e_{d-10},e_{d-15})\text{ with negative-degree terms omitted}\\ \hline
33&(1{,}610{,}324{,}760,106{,}445{,}196,242{,}792,1)\\
29&(102{,}461{,}205,4{,}767{,}165,3{,}683)\\
25&(6{,}500{,}375,189{,}750,25)\\
23&(1{,}634{,}380,35{,}420,1)\\
21&(410{,}210,6{,}195)\\
17&(25{,}636,137).
\end{array}
\tag{12}
$$

The old15/aux23 row fails the singleton condition. Strong23 would require exactness in critical degree $p=9$, below its proposed bottom 10. The actual pairing induced by $\rho$ on $\Lambda^9X_{23}$ is alternating. Its source has dimension

$$
\binom{23}{9}=817{,}190.
$$

Strongness would make the incoming $\rho\Lambda^4X_{23}$ have rank $\binom{23}{4}=8{,}855$, since there is no preceding source and $H_\rho^4=0$. The quotient would therefore have odd dimension

$$
817{,}190-8{,}855=808{,}335,
$$

and cannot carry a nondegenerate alternating form. Thus strong23 is impossible, and the positive singleton multiplicities in (3) exclude this final row.

These exclusions are family obstructions, not generic RC counterexamples. They can also be extended to every $(D,L)$ in each of the five excluded old dimensions: the strong full-depth locus is nonempty open in the full old pair space, while GCW of (1) is open in the full polynomial parameter space. A hypothetical GCW parameter outside that old locus would give a nonempty open intersecting it, contradicting the preceding pointwise exclusion there. This extension does not apply to arbitrary quintics outside family (1).

## The surviving actual quotient

For old13/aux25, the critical length-two source is

$$
E_{11}=\Lambda^{11}X_{25}\oplus t\Lambda^9X_{25},
\qquad \dim E_{11}=6{,}500{,}375.
$$

The incoming map has its actual shared-coefficient form

$$
(u,v)\in\Lambda^6X_{25}\oplus\Lambda^4X_{25}
\longmapsto
\bigl(\rho u,\ \Psi u+\rho v\bigr).
\tag{13}
$$

Under the required lower exactness, its kernel is the image from $E_1=X_{25}$, of dimension 25. Since $\dim E_6=177{,}100+12{,}650=189{,}750$, (13) has rank $189{,}725$. The critical alternating quotient therefore has even dimension $6{,}310{,}650$. No unrestricted matrix of that size is being chosen or tested.

The singleton condition independently demands strong25. Its own critical source is $\Lambda^{10}X_{25}$ of dimension $3{,}268{,}760$, with symmetric pairing. Strongness forces incoming rank

$$
\operatorname{rank}(\rho:\Lambda^5X_{25}\to\Lambda^{10}X_{25})
=\binom{25}{5}-1=53{,}129,
$$

because the degree-five kernel is the boundary line $\mathbb C\rho$. Thus the required symmetric quotient has dimension $3{,}215{,}631$. Its odd dimension presents no alternating-parity obstruction. Strongness still requires all lower cohomology vanishings; this one dimension calculation is not asserted to prove them.

Assuming strong25, the residue indices give

$$
(h_{11},h_{12},h_{13},h_{14})
=(2{,}250{,}000,3{,}640{,}625,3{,}640{,}625,2{,}250{,}000).
\tag{14}
$$

For example,

$$
\begin{aligned}
\operatorname{rank}(\rho:\Lambda^6\to\Lambda^{11})&=177{,}100-25=177{,}075,\\
\operatorname{rank}(\rho:\Lambda^{11}\to\Lambda^{16})
&=\operatorname{rank}(\rho:\Lambda^9\to\Lambda^{14})
=2{,}042{,}975-12{,}650=2{,}030{,}325,
\end{aligned}
$$

so $h_{11}=4{,}457{,}400-177{,}075-2{,}030{,}325=2{,}250{,}000$. The last undecided condition has the intrinsic form

$$
\begin{aligned}
H_\rho^{11}&=
\ker(\rho:\Lambda^{11}\to\Lambda^{16})/\rho\Lambda^6,\\
H_\rho^{14}&=
\ker(\rho:\Lambda^{14}\to\Lambda^{19})/\rho\Lambda^9,\\
\mu_\Psi[\alpha]&=[\Psi\alpha].
\end{aligned}
\tag{15}
$$

Under perfect cohomology duality, this is nondegeneracy of

$$
\mathcal B_\Psi([\alpha],[\beta])
=[\operatorname{vol}_{X_{25}}](\Psi\alpha\beta),
\qquad [\alpha],[\beta]\in H_\rho^{11}.
\tag{16}
$$

The expression is independent of boundary representatives because both arguments are $\rho$-cycles. Since their degree is odd, (16) is alternating. Its even dimension permits an isomorphism but provides none. Equations (15)–(16), with the same actual coefficients $\rho$ and $\Psi$, are the reduced unresolved block criterion. Every boundary ambiguity in (13) has been retained through the exact sequence (6).

## A new strong25 alone suffices after exchanging the block

Suppose an actual strong quintic exists on 25 variables. Apply the accepted four-spectator inheritance from the known strong full-depth21 seed. At the spectator coefficient on 25 variables, the fixed quadratic $L_{25}=L_{21}+\omega_4$ is injective in total cohomological degree 11. Weighted-cone vanishing therefore defines a nonempty open in the full quintic coefficient space. Intersect it with the independently assumed nonempty strong25 open. This produces one actual strong $D_{25}$ and a rank-24 quadratic with

$$
L_{25}:H_{D_{25}}^{11}\hookrightarrow H_{D_{25}}^{13}.
\tag{17}
$$

The argument does not assume that the spectator coefficient is strong or that its sparse slice meets the strong locus.

On a disjoint thirteen-variable space, the accepted item-169 construction supplies actual $(E_{13},P_{13})$ with

$$
\operatorname{supp}H_{E_{13}}\subseteq[5,8],
\qquad
P_{13}:H_{E_{13}}^5\overset{\sim}{\longrightarrow}H_{E_{13}}^8.
\tag{18}
$$

The accepted quadratic-cubic gluing theorem now applies to

$$
\boxed{G=D_{25}+E_{13}+L_{25}P_{13}.}
\tag{19}
$$

Its exact twice-transferred differential is the actual quadratic action on $H_{D_{25}}$ times the actual cubic action on $H_{E_{13}}$. It removes both outer degrees of the initial tensor support $[16,22]$, leaving exactly the allowed support $[17,21]$. Therefore (19) gives GCW38, a nonempty full coefficient GCW open, and the accepted GCW-to-RC consequence.

No cubic isomorphism on $H_{D_{25}}^{11}$ is used in (17)–(19). Thus the sufficient new seed problem is strictly less demanding than the unique surviving old13/aux25 criterion (2). Strong23 is impossible by the calculation above, so 25 is the first larger odd strong dimension after the largest accepted old seed21 that is not already excluded by this critical parity test. This statement does not prove a strong25 seed, and does not claim it is necessary for every possible construction of RC38.

## Dependency and scope

The directly used accepted source bindings are:

| Source | SHA-256 | Used assertion |
| --- | --- | --- |
| `input/upstream/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md` | `cb046634bcffec9632f2c784f90f41d6ed3b6dffdf61febfe2e49b5df3bddeb3` | Strong5,9,13,17,21 with bottom quadratic injection; conditional inheritance to25 |
| Its complete fresh review | `57a3088463706aece78556bcb6f8649045aaf34b110ded784874b40618f376c8` | Source-bound acceptance |
| `input/upstream/work/quintic-actual-quadratic-cubic-block-gluing-and-conditional-range.md` | `b6766cf198f2ea7fb648db43d78e3047929fbb8e72e71902a6e80f595ed861be` | Strong15 quadratic injection and actual auxiliary13 gluing |
| Its complete fresh review | `9dc153a282635fdf890393049cb232334c3ef0ff88af104b6cdc232b7e9bd39b` | Complete gluing logic; originally conditional input supplied by accepted archive item169 |
| `input/upstream/work/strong-quintic15-from-actual-psi-volume-repair.md` | `6e3cf2d90f60f2aedeca2f0e177551eb5ff426747f3564384be9d0ce25381993` | Strong15 existence and actual pair (18), especially Section7 |
| Its mandatory tensor-table clarification | `e262b681d01815724a3f59552b709db18ab038506f76804088aefa7f943d44bf` | Accepted corrected source package |
| Its complete pencil review | `86416ae639761925e26d11502cf16a83b24164a4d13d1002d06c556b9622bb0d` | Source-bound actual coefficient and theorem acceptance |
| Its complete stability review | `9b2de13673889585a53899b455ff7f389f2ff764b363e4911e05f242c4bfc2a5` | Independent whole-source acceptance |
| `msg/nonic-seed-bridge.md` | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` | Uniform exact one-even-operator theorem, valid at $q=5$ |
| Its complete fresh review | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` | Exact model and full polynomial coefficient scope |
| `msg/odd-q-quadratic-model-reduction.md` | `28eb6b1a38edaa731a6d394b750092c52808e871c9893530442a2eb29a1852ef` | Consistent uniform support interpretation; positivity here is also explicit in the seed table |
| Its complete fresh review | `52778100885d8d80b34d4eb13d9c086377908e3d1355f190b2e57be1a6a7f7c0` | Reviewed support reduction |

Archive item216 is used to identify the accepted coverage and seed bank, not as a claim of additional strongness. The earlier source and gluing review retain their historically conditional wording; archive items169 and171 explicitly close those premises. No historical finite coefficient certificate was rerun.

The new result is an exact six-branch exclusion/reduction and a precise sufficient new seed premise. It does not add an RC dimension, resolve the strong25 existence problem, or establish a universal iteration. A fresh uninvolved whole-source review is required before promoting this new parity audit.
