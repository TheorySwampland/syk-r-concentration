# Full eta repair for the spin Pfaffian candidate

Date: 2026-10-28. Status: the strong two-form primitive condition and first-compound injection below are proved for every odd $q\ge7$, using the complete body and the proved sharper detector. The result also gives generic independent-entry injection and universal polynomial injection for the first compound. Higher compounds and full first-wall exactness remain unresolved.

The unit [entry](../ENTRY.md) was reread in full. The fixed actual coefficient matrix is the [transverse spin three-space](pfaffian-three-span.md). The additional $\eta\in\Lambda^qW$ is unrestricted. All body channels, incoming boundaries, and the actual two-form primitive are retained. No finite parameter rank calculation is used.

## Fixed matrix and primitive quotient

Write

$$
q=2h+1=2r-1,\qquad
U=\operatorname{Sym}^{2h}H,\qquad
Z=E\otimes H,\qquad W=Z\oplus\mathbb Cz,
$$

where $\dim E=2r$ is symplectic. Let $B_+,B_0,B_-$ be the three actual quadratic forms from the spin candidate, and let $\Omega=\rho_h(X(B))$ be its actual odd skew matrix. Put $L=\operatorname{span}(B_+,B_0,B_-)$.

The strong primitive condition at the first compound is

$$
\boxed{
\{y\in U^*\otimes\Lambda^2W:
\eta y\in\Omega(U\otimes\Lambda^qW)\}
=\Omega U.}
\tag{1}
$$

The quotient source for this condition is

$$
Y=(U^*\otimes\Lambda^2W)/(\Omega U),
\qquad
F_\eta:Y\longrightarrow
\operatorname{coker}\left[
\Omega:U\otimes\Lambda^qW\to U^*\otimes\Lambda^{q+2}W
\right].
\tag{2}
$$

Its map is $[y]\mapsto[\eta y]$. It is well-defined since $\eta\Omega v=\Omega\eta v$. The constant map $\Omega:U\to U^*\otimes L$ is injective: its kernel would be a vector annihilated by all three $\mathfrak{sl}_2$ generators in the nontrivial irreducible U.

Under $\operatorname{Sp}(E)\times\operatorname{SL}_2$ and the torus scaling z, Y retains exactly the following eight multiplicity-free types. Write $V_d=\operatorname{Sym}^dH$:

$$
\begin{aligned}
Y\cong{}&\mathbf1\otimes(V_{2h+2}\oplus V_{2h-2})\\
&\oplus\Lambda^2_0E\otimes(V_{2h+2}\oplus V_{2h}\oplus V_{2h-2})\\
&\oplus\operatorname{Sym}^2E\otimes V_{2h}\\
&\oplus zE\otimes(V_{2h+1}\oplus V_{2h-1}).
\end{aligned}
\tag{3}
$$

This follows from $\Lambda^2(E\otimes H)=(\Lambda^2E\otimes\operatorname{Sym}^2H)\oplus(\operatorname{Sym}^2E\otimes\Lambda^2H)$ and Clebsch--Gordan. The quotient removes precisely the single $\mathbf1\otimes V_{2h}$ copy $\Omega U$. Thus (2) does not discard noninvariant primitive body types.

## Actual dual kernel for coefficient evaluation

For fixed y, the rank of $\eta\mapsto F_\eta(y)$ equals the rank of

$$
\boxed{
c\longmapsto\sum_i y_i c_i:
K\longrightarrow\Lambda^{q+3}W,}
\tag{4}
$$

where

$$
K=\ker\left[
\Omega:U\otimes\Lambda^{q+1}W
\longrightarrow U^*\otimes\Lambda^{q+3}W
\right].
$$

Indeed, top-wedge duality identifies K, up to the fixed skew sign and volume line, with the dual of the cokernel in (2). Pairing $\eta y$ with c is $\operatorname{top}_W(\eta\sum_i y_ic_i)$. This identity retains the exact ambient cokernel.

## The complete middle socle supplies a large test space

The actual body contains

$$
P_r=V_{(2^r)}^{\operatorname{Sp}(E)}
\subset\Lambda^{2r}Z,
$$

annihilated by all three B operators. This is the unique common S-socle channel in that degree, from the [complete body decomposition](spin-body-decomposition.md). Hence

$$
U\otimes P_r\subset K.
\tag{5}
$$

Let $d_m=\dim V_{(2^m)}^{\operatorname{Sp}_{2m}}$. Weyl's formula gives

$$
\frac{d_m}{d_{m-1}}
=\frac{4(2m+1)(2m+3)}{(m+3)(m+4)},\qquad d_0=1.
\tag{6}
$$

For example, this follows by writing the dimension as
$\frac{(m+1)(m+2)}2\prod_{1\le b<a\le m}(a+b+4)/(a+b)$ and taking the ratio. The displayed dimensions below are used only for symbolic inequalities.

For every nonzero class $\gamma\in\Lambda^2W/L$,

$$
\boxed{\operatorname{rank}(\gamma:P_r\to\Lambda^{2r+2}W)
\ge d_{r-2}.}
\tag{7}
$$

To prove this, the quotient has precisely three body types: $\Lambda^2_0E\otimes V_2$, $\operatorname{Sym}^2E\otimes V_0$, and $zE\otimes V_1$. The rank-drop loci are closed and invariant. A highest-weight degeneration therefore reduces the minimum rank to their three highest lines, including arbitrary mixed source classes.

For $\gamma=(e_1\otimes a)(e_2\otimes a)$, take the subspace

$$
(f_1\otimes a)(f_1\otimes b)
(f_2\otimes a)(f_2\otimes b)\,P_{r-2}
\subset P_r,
$$

where juxtaposition denotes the fourfold exterior product and the last factor uses the remaining symplectic pairs. All three B forms kill this subspace: on the first two pairs a repeated f factor occurs, and on the complement they kill $P_{r-2}$. Multiplication by $\gamma$ is injective on it, proving the bound. For the other two highest lines, $\gamma=(e_1\otimes a)(e_1\otimes b)$ and $\gamma=z(e_1\otimes a)$, the analogous twofold f factor times $P_{r-1}$ gives the stronger bound $d_{r-1}$. This proves (7).

The resulting body map is

$$
\Phi_\eta:\Lambda^2W/L\longrightarrow P_r^*,
\qquad
\Phi_\eta(\gamma)(p)=\operatorname{top}_W(\eta\gamma p).
\tag{8}
$$

For every $r\ge6$, the bound in (7) exceeds the projective source dimension:

$$
d_{r-2}>\binom{4r+1}{2}-4.
\tag{9}
$$

At r six, $d_4=594>296$. Equation (6) grows thereafter by a factor greater than seven, while the quadratic expression on the right grows by a factor less than two. Thus (9) holds uniformly. Proper projective incidence proves that $\Phi_\eta$ is injective on a nonempty open of full $\eta$ coefficients.

The complete [spin-compound detector](pfaffian-spin-compound.md) sharpens this incidence to every $r\ge4$. It proves that the three highest source contraction ranks are bounded by the exact traces

$$
c_A=\frac{r d_r}{2(2r+1)},\qquad
c_B=\frac{(r+1)d_r}{2(2r+1)},\qquad
c_V=\frac{d_r}{2},
$$

with rank strictly greater than $c_A$ for the first type. At $r=4$, $c_A=132$ equals the projective source dimension, so the strict inequality is essential. The other two traces are already larger. The proved growth inequality then gives the necessary strict margin for every $r\ge4$. Thus (8) is injective generically in that full range.

Now apply (5) componentwise in the U factor. If $F_\eta(y)=0$, each component $y_i\bmod L$ is killed by (8), hence each $y_i$ belongs to L. Therefore

$$
\ker F_\eta\subset
X:=(U^*\otimes L)/(\Omega U)
\qquad(r\ge4).
\tag{10}
$$

Only the two Sp(E)-trivial types in (3) remain. The incidence is over the body quotient, not the much larger full projective Y, because (5) tests every U component separately.

## The two scalar-body types are detected

Let $p=(p_i)$ be the actual maximal-Pfaffian vector, of W degree $q-1=2r-2$. The scalar Buchsbaum--Eisenbud sequence says

$$
p\cdot:X\longrightarrow S_{h+1}
\text{ is injective}.
$$

In this degree its kernel consists exactly of the linear skew-matrix relations $\Omega U$. The invariant body subalgebra has its first relation in S degree $r+1=h+2$, so the scalar polynomial $p\cdot y$ remains a nonzero actual $2r$-form for every nonzero $[y]\in X$.

The actual dual kernel K contains $p\cdot\Lambda^2W$. Restricting (4) to these vectors gives multiplication by the nonzero form $p\cdot y$ on $\Lambda^2W$. A coefficient-support diagonal minor yields

$$
\operatorname{rank}(\eta\mapsto F_\eta(y))
\ge\binom{2r+1}{2}
>\dim\mathbb P(X)=4r-3.
\tag{11}
$$

Projective incidence on X therefore supplies a generic $\eta$ open with no nonzero X kernel, for every $r\ge2$. Intersect it with the open from (10). This proves the full strong primitive condition (1) for $r\ge4$, equivalently every odd $q\ge7$.

## The actual ambient kernel and its eta removal

The [all-channel body Tor gap](spin-body-tor.md) gives
$\operatorname{Tor}_2^S(A_h,\Lambda W)_D=0$ below $4r$. Applying the actual scalar Pfaffian resolution in total degree $4r-1$ gives

$$
\boxed{
\ker\left[\Omega:U\otimes\Lambda^qW
\to U^*\otimes\Lambda^{q+2}W\right]=p\cdot W.}
\tag{12}
$$

This uses the proven Tor gap and retains the actual body; it is not a flatness assumption.

The map $p\cdot:W\to U\otimes\Lambda^qW$ is injective. Its harmonic coordinate span contains $B_+^h$. On $Z_+=E\otimes a$, symplectic Lefschetz makes $B_+^{r-1}:Z_+\to\Lambda^{2r-1}Z_+$ an isomorphism. On the complementary W directions it is tensor multiplication by a nonzero form. The two image degrees separate, proving injection on all W.

For each nonzero w, some component of $pw$ is a nonzero q-form. Multiplication by varying $\eta$ on that component has coefficient-evaluation rank at least

$$
\binom{(2q+3)-q}{q}=\binom{q+3}{3}
>\dim\mathbb P(W)=2q+2.
$$

The same support diagonal argument proves the bound. Incidence over projective W gives

$$
\boxed{\eta:pW\longrightarrow U\otimes\Lambda^{2q}W
\text{ is injective for generic full }\eta.}
\tag{13}
$$

This proof uses the fixed hyperbody itself, not a different generic two-form witness.

## First-compound cohomological injection

**Theorem.** For the fixed actual three-body matrix $\Omega$ and every odd $q\ge7$, a nonempty open of unrestricted $\eta\in\Lambda^qW$ satisfies

$$
\boxed{\Omega:U\otimes H_\eta^q(W)
\longrightarrow U^*\otimes H_\eta^{q+2}(W)
\text{ is injective}.}
\tag{14}
$$

Indeed, choose actual cycles x representing a kernel class. Then $\Omega x=\eta y$ for a tuple y of two-forms. Condition (1) gives $y=\Omega v$ with v a constant U vector. Thus $x-\eta v\in pW$ by (12). It is still an $\eta$ cycle, so (13) makes it zero. Hence x is the incoming boundary $\eta v$.

Every primitive and quotient in this argument is actual. The open conditions used above are nonempty opens in the same irreducible full $\eta$ coefficient space and can be intersected.

## Independent entries and arbitrary polynomial coefficients

The fixed spin matrix is an actual rank witness for the first compound with independent two-form entries. Restrict $\eta$ to its full constant-rank open, so $H_\eta^q$ and $H_\eta^{q+2}$ form vector bundles. The universal matrix of actual two-form actions is a morphism between the corresponding bundles over the product with the full two-form-entry coefficient space. Its injectivity locus is open and contains the fixed-spin witness. Hence

$$
\boxed{
\mathbf B:U\otimes H_\eta^q(W)
\longrightarrow U^*\otimes H_\eta^{q+2}(W)
\text{ is injective for generic independent entries and full }\eta,
\quad q\ge7.}
\tag{14a}
$$

There is also an all-coefficient-degree statement. Let $S_\eta$ be the polynomial ring of the actual $\eta$ coefficients, let $P_\beta$ be the polynomial ring of all independent two-form-entry coefficients, and let $\mathcal H_\eta^q$ be the actual universal $\eta$ cohomology. Then

$$
\boxed{
\mathbf B:
U\otimes P_\beta\otimes\mathcal H_\eta^q
\longrightarrow
U^*\otimes P_\beta\otimes\mathcal H_\eta^{q+2}
\text{ is injective for every odd }q\ge7.}
\tag{14b}
$$

The source $\mathcal H_\eta^q$ is torsion-free over $S_\eta$: it embeds in $(S_\eta\otimes\Lambda^qW)/S_\eta\eta$, and that quotient is torsion-free because the universal coefficient entries have greatest common divisor one. After localization to $\operatorname{Frac}S_\eta$, (14a) makes a maximal minor a nonzero polynomial in the independent entry coefficients. Thus the polynomial matrix has zero kernel there. Any kernel before localization would be $S_\eta$-torsion, which source torsion-freeness excludes.

This statement retains arbitrary polynomial dependence on every coefficient. Under the accepted compound-kernel identification it removes the first-compound nonflat Tor kernel in the relevant degree; it does not infer anything about $\Lambda^k\mathbf B$ for $k\ge2$.

## The critical primitive body Tor channel

The actual critical group is

$$
T=\operatorname{Tor}_1^S(A_h,\Lambda Z)_{2r}
=\Lambda^2_0E\otimes\operatorname{Sym}^{2r}H.
$$

It has a concrete representative given by the scalar highest Pfaffian generator tensored with $(e_1\otimes a)(e_2\otimes a)$. It is the $\Lambda^2_0E\otimes V_{2h+2}$ component in (3).

The finite Frobenius graph-Koszul pairing has total internal degree

$$
(4r-8)+4r+6=8r-2.
$$

The three terms are the scalar quotient socle, body top degree, and three graph-generator degrees. It pairs Tor one with Tor two in complementary degree. Since Tor two begins at $4r$, Tor one ends at $4r-2$.

Write $\eta=\eta_0+z\eta_1$ with $\eta_0\in\Lambda^{2r-1}Z$ and $\eta_1\in\Lambda^{2r-2}Z$. The body part $\eta_0$ kills T: its target degree $4r-1$ lies above that Tor-one support. Only the spectator component can act, through

$$
\boxed{
z\eta_1:T\longrightarrow
z\operatorname{Tor}_1^S(A_h,\Lambda Z)_{4r-2}
\cong z\left(\operatorname{Tor}_2^S(A_h,\Lambda Z)_{4r}\right)^*.}
\tag{15}
$$

This actual action is injective for generic $\eta$ in the range proved above. Its representative is $[\eta y]$ in the same matrix cokernel as (2); (1) excludes every nonzero vector in its noninvariant primitive source. Thus the small critical channel is detected, rather than declared absent by a scalar degree count.

The statement is about this actual Tor channel and its multiplication. It does not assert that one pure $M_0$ factor injects into the homology of the entire scalar free-flag module. Its h multiplicity copies and their extension maps remain part of the full Pfaffian problem.

## Remaining range and compound

The present estimates prove the actual $k=1$ compound kernel vanishes for every odd $q\ge7$, with every $\eta$ repair included. They also prove detection of (15). They do not establish the analogous primitive condition for all $2\le k\le h$, nor identify those higher compound maps with independent matrices. The separate case $q=5$ is not decided by this argument.

The full candidate still requires the complete Gaussian residual and its higher $\eta$ repairs. No full first-wall concentration theorem or whole-family obstruction is claimed here.
