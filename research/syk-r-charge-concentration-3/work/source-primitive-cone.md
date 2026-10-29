# The source Euler cycle and the normalized primitive comparison

Date: 2026-10-28. Status: the incidence contraction chain map, its exact comparison with the normalized primitive family, and the full-normalization connecting class are proved below. The comparison retains a separate source Euler class. It does not prove that all $\Theta_h$ vanish only when all $\Xi_Q(H)$ vanish.

The unit [entry](../ENTRY.md) was reread in full. The actual source defect is fixed in [source-origin-defect.md](source-origin-defect.md), the highest-source and multiplier conventions are those of [highest-vector-pairing.md](highest-vector-pairing.md), and the original half-complex primitive residue is retained from [rectangle-derived-conductor.md](rectangle-derived-conductor.md). The adjacent tail quotient is the completed map in [adjacent-square-restriction.md](adjacent-square-restriction.md). No finite parameter enumeration or numerical rank calculation is used.

## The two full Koszul complexes

Put $N=n+1$. Use independent square-coordinate rings

$$
S_F=\mathbb C[B_0,\ldots,B_{2n}],\qquad
S_G=\mathbb C[C_0,\ldots,C_{2N}],
$$

with the actual square substitutions $\alpha^F$ and $\alpha^G$. Let $E_F$ and $E_G$ have respective bases $e_0,\ldots,e_{2n}$ and $\varepsilon_0,\ldots,\varepsilon_{2N}$. Their independent-coordinate Koszul differentials are

$$
d_Be_r=B_r,\qquad d_C\varepsilon_r=C_r.
$$

The original normalized primitives use only the half subspace $\langle e_0,\ldots,e_n\rangle\subset E_F$; this restriction is kept when constructing them below. The comparison chain map itself uses the full complexes.

The actual square-incidence map and its exterior extension are

$$
\theta_x(C_r)=B_r-2xB_{r-1}+x^2B_{r-2},
$$

$$
\boxed{\Phi_x(\varepsilon_r)
=e_r-2xe_{r-1}+x^2e_{r-2},}
\tag{1}
$$

with out-of-range lower indices zero. On coefficients, $\Phi_x$ acts by $\theta_x$. Directly,

$$
d_B\Phi_x=\Phi_xd_C.
\tag{2}
$$

In particular the two final upper basis elements have images
$-2xe_{2n}+x^2e_{2n-1}$ and $x^2e_{2n}$. No highest x layer is discarded. The upper half subcomplex does not by itself map into the lower half subcomplex, so (1) is not stated as such a map.

## The actual normalized primitive family

For the fixed source Q, retain

$$
Q((t-x)F)=\sum_{r=0}^n f_rx^r,
\qquad c_r=\frac{(-1)^rf_r}{\binom{2n}{r}}.
$$

Assume the full all-$\Theta$ premise for this construction. For every $h\in(R_F)_n$, choose, linearly in h, a normalized ambient primitive

$$
\mathsf k_h\in(S_F)_{n-1}\otimes
\Lambda^2\langle e_0,\ldots,e_n\rangle,
$$

$$
\boxed{d_B\mathsf k_h
=\sum_{r=0}^n(\alpha_n^F)^{-1}(hc_r)e_r.}
\tag{3}
$$

Existence is exactly the actual all-$\Theta$ condition and ordinary Koszul exactness for the independent variables $B_0,\ldots,B_n$. After square substitution, (3) is a permitted primitive of $hz_Q$. If $hp_Q$ is a chosen ordinary primitive, its difference from $\alpha^F\mathsf k_h$ is an arbitrary ordinary second cycle. Nothing in (3) sets that cycle to zero.

For an arbitrary source multiplier $H\in(R_G)_n$, expand

$$
H((t-x)F)=\sum_{s=0}^nh_sx^s,
\qquad
\mathfrak k_H(x)=\sum_{s=0}^nx^s\mathsf k_{h_s}.
\tag{4}
$$

Define the full contraction functional by

$$
\ell_x(e_r)=(-1)^r\binom{2n}{r}x^r,
\qquad0\le r\le2n.
\tag{5}
$$

For $W=QH$, let

$$
\mathcal K_W(B,x)
=(\alpha_n^F)^{-1}(W((t-x)F)).
$$

The actual product-convolution coefficients and all binomial normalizations give

$$
\boxed{\mathcal K_W
=\iota_{\ell_x}d_B\mathfrak k_H
=-d_B\iota_{\ell_x}\mathfrak k_H.}
\tag{6}
$$

Indeed the first expression is
$\sum_{r,s}x^{r+s}(\alpha_n^F)^{-1}(h_sf_r)$, because the coefficient in (5) cancels the normalization in $c_r$. The second equality is anticommutation of the two contractions. Put

$$
u_H=-\iota_{\ell_x}\mathfrak k_H,
\qquad d_Bu_H=\mathcal K_W.
\tag{7}
$$

This is a specified lower one-chain of coefficient degree $n-1$, not an asserted upper source extension.

## Compatibility of the incidence contractions

On the upper complex define

$$
\ell_x^G(\varepsilon_r)=(-1)^r\binom{2N}{r}x^r.
$$

Then (1) satisfies the exact contraction identity

$$
\boxed{\iota_{\ell_x}\Phi_x=\Phi_x\iota_{\ell_x^G}.}
\tag{8}
$$

On a generator this is the binomial identity

$$
\binom{2n}{r}+2\binom{2n}{r-1}+\binom{2n}{r-2}
=\binom{2n+2}{r},
$$

with out-of-range binomial coefficients zero. Thus (8) includes the last two upper coordinates. It proves compatibility for any upper chain that is actually supplied; it does not prove that the chosen lower family $\mathfrak k_H$ lifts through $\Phi_x$.

## The source Euler term

Let

$$
U_W=(\alpha_N^G)^{-1}(g_0^2W)\in(S_G)_N.
$$

Its canonical Euler one-chain is

$$
\boxed{\mathcal R_W=
\frac1N\sum_{r=0}^{2N}\partial_{C_r}U_W\,\varepsilon_r,
\qquad d_C\mathcal R_W=U_W.}
\tag{9}
$$

The source-square defect is

$$
E_W=\theta_x(U_W)-B_0\mathcal K_W\in I_N^F[x].
$$

There are now two actual lower ambient representatives:

$$
Z_W^{\mathrm{can}}=\Phi_x\mathcal R_W-e_0\mathcal K_W,
$$

$$
Z_W^{\mathrm{prim}}=\Phi_x\mathcal R_W-B_0u_H.
\tag{10}
$$

Both have coefficient degree n and satisfy

$$
\boxed{d_BZ_W^{\mathrm{can}}=d_BZ_W^{\mathrm{prim}}=E_W.}
\tag{11}
$$

The comparison with the normalized primitive family is the literal boundary identity

$$
\boxed{Z_W^{\mathrm{prim}}-Z_W^{\mathrm{can}}
=-d_B(e_0\wedge u_H).}
\tag{12}
$$

Its primitive $e_0\wedge u_H$ has coefficients in $(S_F)_{n-1}[x]$. Thus its square pullback is a permitted primitive, not merely an ordinary one.

After lower square substitution,

$$
\zeta_W=\alpha_n^F(Z_W^{\mathrm{can}})
=\alpha_n^F(\Phi_x\mathcal R_W)
-e_0W((t-x)F)
\tag{13}
$$

is an actual ordinary cycle for the full sequence $b_0,\ldots,b_{2n}$. Equation (12) says that the available normalized primitive family changes this cycle only by an already permitted boundary. It does not eliminate the first term of (13).

Equivalently, (11) is a chain-level lift of the multiplication-square cone

$$
(S_G)_n\xrightarrow{C_0}(S_G)_N,
\qquad
(S_F)_n[x]\xrightarrow{B_0}(S_F)_N[x],
$$

with vertical coefficient map $\theta_x$. The pair $(U_W,\mathcal K_W)$ has cone boundary $E_W$. Equations (9)--(12) specify the actual Koszul lift of that pair; the source Euler term remains part of it.

## The full normalization connecting class

Use the full lower ideal
$J=(b_0,\ldots,b_{2n})\subset R_F$. For every ordinary full two-chain p of coefficient degree $2n-2$, write

$$
dp=\sum_{r=0}^{2n}u_re_r,
\qquad H_r=(\alpha_n^F)^{-1}(u_r).
$$

The full counterpart of the saved normalization connecting map is

$$
\Psi_{\mathrm{full}}(p)=\sum_{r=0}^{2n}B_rH_r\in I_N^F.
\tag{14}
$$

Its kernel is exactly

$$
A_{n-1}^F\otimes\Lambda^2E_F+Z_{2,2n-2}^{\mathrm{full}}.
\tag{15}
$$

The proof is the actual independent-variable Koszul argument: if (14) vanishes, the H-vector has a primitive in $(S_F)_{n-1}\otimes\Lambda^2E_F$, whose pullback differs from p by an ordinary second cycle. The converse follows immediately. Thus all full ordinary second cycles are retained.

For $n\ge3$, the map (14) is onto. Here is a short verification of the needed ordinary vanishing, rather than an imported full-homology assertion. The established primary regularity theorem [Raicu–Sam–Weyman–Yang, Theorem 1.7](https://arxiv.org/html/2602.15175v2#S1.Thmtheorem1.7), at $a=2,b=n$, gives

$$
\operatorname{reg}(R_F/J)=\lfloor n/2\rfloor+1,
\qquad\operatorname{reg}J=\lfloor n/2\rfloor+2.
$$

The first syzygies of the minimal quadratic generating sequence are therefore generated in internal degrees at most $\operatorname{reg}J+1=\lfloor n/2\rfloor+3$. Their quotient $H_1(K(J;R_F))$ has the same upper bound on generator degrees. Every generator of J annihilates Koszul homology, by exterior multiplication with its Koszul generator. Since $R_F/J$ is Artinian with no component above $\lfloor n/2\rfloor+1$, it follows that

$$
H_1(K(J;R_F))_d=0
\quad\text{for }d>2\lfloor n/2\rfloor+4.
$$

For $n\ge3$, this includes $d=2n+2$. Every cycle obtained from an equation in $I_N^F$ thus has an ordinary primitive in the required coefficient degree, proving surjectivity of (14). Consequently

$$
\boxed{
\frac{R_{2n-2}\otimes\Lambda^2E_F}
{A_{n-1}^F\otimes\Lambda^2E_F+Z_{2,2n-2}^{\mathrm{full}}}
\xrightarrow{\ \sim\ }I_N^F
\qquad(n\ge3).}
\tag{16}
$$

For $n=2$, the comparison still has its exact ordinary-homology obstruction; the displayed regularity bound alone is not used to assert (16).

Choosing any ordinary primitive $p_W$ of (13), equation (14) gives

$$
\boxed{\Psi_{\mathrm{full}}([p_W])=E_W,
\qquad\Psi_{\mathrm{full}}([p_W|_{x=0}])=\Xi_Q(H).}
\tag{17}
$$

This is the requested actual primitive-residue connection. The original half-normalization residue maps into it through the inclusion of half into full exterior coordinates. On normalized first-homology groups in critical degree, the induced map is the inclusion $I_N^F\cap(B_0,\ldots,B_n)\hookrightarrow I_N^F$; the primitive-residue image is the inherited subspace obtained after retaining the ordinary half-homology obstruction. This does not identify (17) with the vanished half-residue of $hp_Q$.

## Tail multipliers are not lost at the origin

Let $u=g_N$ and take $H=u\widetilde H$, with $\deg\widetilde H=n-1$. Then $h_0=0$, and the chosen linear primitive family has

$$
\mathfrak k_H(0)=0,\qquad u_H(0)=0.
$$

Hence the origin representative in (10) is entirely the source Euler term:

$$
\boxed{Z_W^{\mathrm{can}}(B,0)
=Z_W^{\mathrm{prim}}(B,0)
=\Phi_0\mathcal R_W.}
\tag{18}
$$

The adjacently normalized tail theorem in [adjacent-square-restriction.md](adjacent-square-restriction.md) gives a concrete scope check. For
$H_*=g_Ng_0^{n-1}$ and every nonzero highest Q, its specified boundary detector of $\Xi_Q(H_*)$ is

$$
g_0^{n+1}Q|_{g_N=g_n=0}\ne0.
\tag{19}
$$

Thus the source Euler representative cannot be dropped merely because the head multiplier and its lower primitive are zero. Equation (19) is not a counterexample to all-$\Theta$ faithfulness: no nonzero highest source satisfying all $\Theta_h=0$ has been supplied. It identifies the additional class that a valid implication must remove.

## The multiplier derivative in the first incidence jet

Suppose $L_GQ=0$ and let

$$
h=H|_{g_N=0},\qquad l=(L_GH)|_{g_N=0}.
$$

The complete first incidence coefficient of the multiplier is

$$
\boxed{h_1=L_Fh-l.}
\tag{20}
$$

Indeed direct incidence differentiation gives
$h_1=-U_Fh-a_n(\partial_{g_N}H)|_{g_N=0}$, while restriction of $L_GH$ gives
$l=(L_F+U_F)h+a_n(\partial_{g_N}H)|_{g_N=0}$.

Let $\mathcal L_B$ act on the full ambient Koszul complex by the ordinary coefficient translation and
$\mathcal L_Be_r=(2n-r+1)e_{r-1}$. The normalized row and highest-source identity give

$$
\mathcal L_B(d_B\mathsf k_h)=d_B\mathsf k_{L_Fh}.
$$

Thus their difference in degree two is an actual ambient Koszul three-boundary:

$$
\mathcal L_B\mathsf k_h-\mathsf k_{L_Fh}=d_BT_h,
\qquad T_h\in(S_F)_{n-2}\otimes\Lambda^3\langle e_0,\ldots,e_n\rangle.
\tag{21}
$$

Using (20), $\ell'_0(e_1)=-2n$, and
$[\mathcal L_B,\iota_{e_0}]=-2n\iota_{e_1}$, differentiation of (7) yields

$$
\boxed{u_H'(0)
=\mathcal L_Bu_H(0)-u_{L_GH}(0)-d_B(\iota_{e_0}T_h).}
\tag{22}
$$

The derivative multiplier $L_GH$ remains explicitly present. For a tail multiplier, $h=0$ and $l=a_n\widetilde H|_{g_N=0}$, so its first primitive jet is governed by that nonzero multiplier even though (18) has zero primitive head. Equations (20)--(22) do not equate the canonical tailless normalized extension with the source-specific extension $QH$.

## Exact remaining obligation

The normalized all-$\Theta$ family supplies the chain (7), and the binomial incidence chain map is exact. Its contribution to the full source defect is nevertheless only the permitted-boundary change (12). The remaining full primitive residue is the class of the source Euler cycle (13), whose origin value is $\Xi_Q(H)$ by (17).

A proof of all-$\Theta\Rightarrow\Xi=0$ must additionally place this source Euler cycle in the permitted-boundary image for every source multiplier, including (18), with the derivative correction (22) retained. Neither a bare linear-syzygy connecting class, a chosen lower ordinary primitive, nor a zero head multiplier supplies that placement. The first-gamma detector is used only with its stated scope and is not turned into a counterexample to this missing all-$\Theta$ implication.
