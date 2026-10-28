# Exact second jet criterion for the global kernel

Date: 2026-10-28. Status: the branch elimination, target jet detection, and exact reduction below are proved. Generic injectivity of the final obstruction remains open. No complete RC parameter range is claimed.

On the inherited open where the base and common-column maps are injective, a global kernel section is determined by its restriction to one fixed symplectic line. Its first source correction is unique, and its remaining second source correction is unique modulo the global gauge. Moreover, the global target is detected by the line value, all first transverse derivatives, and one family of unmixed second derivatives. This makes the second-jet criterion sufficient as well as necessary.

The remaining obstruction is an explicit class in the degree-one Cartan quotient of the actual base quotient on $W$. All first-layer terms, the common base, and the central Lefschetz inverse are retained.

## Setup

Use [transverse-separation.md](transverse-separation.md), including its correction that unconstrained first normal maps vanish at maximal coefficient rank. Let

$$
U=\langle e,f\rangle\oplus W,\qquad
\dim W=N=6s+2,\qquad s\ge2,
$$

$$
L_U=ef+L_W,\qquad D_U=L_U^s,
\qquad D=L_W^s,\qquad F=\Lambda W/(D),\qquad T=F_{4s}.
$$

The four actual coefficients are

$$
g=g_0+e g_e+f g_f+ef\tau_g,
\qquad(d_a,d_b,d_c,d_d)=(2s+1,2s+2,2s+2,2s+3),
$$

and $\epsilon_g=(-1)^{d_g}$, so $(\epsilon_a,\epsilon_b,\epsilon_c,\epsilon_d)=(-1,1,1,-1)$.

The source degrees are $r_g=4s+1-d_g$. Write $S=\mathbb C[x,y]$ and retain the complete line map

$$
M:P\otimes S_1\oplus Z\otimes S_2\longrightarrow T\otimes S_2,
\qquad M(u,z)=(xF_f-yF_e)u+Cz,
$$

$$
Cz=\sum_g\epsilon_g[g_0z_g],\qquad
F_i u=\sum_g[g_i u_g].
$$

Assume

$$
C:Z\longrightarrow T\quad\text{injective},
\tag{1}
$$

and, with $\bar T=T/CZ$, $A=\overline F_f$, $B=-\overline F_e$, assume

$$
J:P\longrightarrow\bar T\oplus\bar T,
\qquad Jp=(Ap,Bp),\qquad \ker J=0.
\tag{2}
$$

Both properties hold on the inherited nonempty actual coefficient open. No hypothesis that $M$ is injective is made.

## Elimination of the section with zero line value

The correlated derivative of a global source section vanishing on the line is

$$
\begin{aligned}
\delta u(v,w)&=-x\mathsf B(v)-y\mathsf B(w),\\
\delta z(v,w)&=-x^2\mathsf F(v)
+xy\bigl(\mathsf E(v)-\mathsf F(w)\bigr)+y^2\mathsf E(w),
\end{aligned}
\tag{3}
$$

where one shared triple

$$
\mathsf B:W\to P,\qquad \mathsf E,\mathsf F:W\to Z
$$

controls every transverse direction.

**Lemma.** Under (1)--(2), applying $M$ pointwise to the derivative space (3) is injective.

Indeed, the $x^2$ coefficient at $(v,0)$ and the $y^2$ coefficient at $(0,v)$ give, modulo $CZ$,

$$
A\mathsf B(v)=0,\qquad B\mathsf B(v)=0.
$$

By (2), $\mathsf B=0$. The same two coefficients then give $C\mathsf F=C\mathsf E=0$, and (1) gives $\mathsf E=\mathsf F=0$.

**Theorem.** Restriction to this fixed symplectic line is injective on the global kernel:

$$
\boxed{
H^0(\mathbb P(U),\mathcal K(1))
\longhookrightarrow\ker M.}
\tag{4}
$$

Let a global kernel section have zero line value. Differentiating its zero target equation gives $M(\delta u,\delta z)=0$. The lemma removes its first derivative. By the source classification in the preceding note, its remaining representative is, in each source summand,

$$
\eta_g(e)=\eta_g(f)=0,
\qquad \eta_g(h)=ef\,G_g(h),
\qquad G_g:W\to\Lambda^{r_g-2}W,
\tag{5}
$$

modulo $G_g(h)=h\gamma_g$.

For the unmixed symplectic direction $R_{v,0}$, the second source derivative is $\delta^2z=2x^2vG(v)$. Since both lower derivatives of the source vanished, the second target equation is

$$
2x^2 C(vG(v))=0.
$$

By (1), $vG_g(v)=0$ for every $g,v$. The elementary universal-vector homotopy then gives $G_g(v)=v\gamma_g$, so (5) is gauge. This proves (4).

The same lemma has a useful consequence: if a line kernel has a globally compatible first derivative, its correction triple $(\mathsf B,\mathsf E,\mathsf F)$ is unique. Thus no independent correction freedom remains after solving the first compatibility equation.

## The target is detected by the same second derivative

The global target bundle is

$$
\mathcal T=
\operatorname{coker}\left[
D_U:\Lambda^{2s+1}\mathcal Q
\longrightarrow\Lambda^{4s+1}\mathcal Q\right],
$$

and its restriction to the reference line is $T\otimes\mathcal O(1)$. We use the same symplectic transport as in the preceding note.

**Theorem.** A section of $H^0(\mathcal T(1))$ is zero if its line value, all first transverse derivatives, and all unmixed second derivatives $R_{v,0}^2$ vanish.

Lift the section to $H^0(\Lambda^{4s+1}\mathcal Q(1))$. Such a lift exists because the exterior Euler resolution gives the required $H^1$ vanishing for $\Lambda^{2s+1}\mathcal Q(1)$.

On the line the map induced by $D_U$ has two blocks:

$$
D:\Lambda^{2s+1}W\xrightarrow{\sim}\Lambda^{4s+1}W,
\qquad
D:\Lambda^{2s}W\hookrightarrow\Lambda^{4s}W.
\tag{6}
$$

The first is the central Lefschetz isomorphism and the second is injective. Since the target section has zero line value, subtract a global $D_U$-multiple to make the raw exterior lift have zero line value. This is possible because restriction of the lower exterior source section space is surjective.

Its first derivative then has the correlated form (3), with the appropriate exterior degrees. Its image in the quotient target is zero. The $x,y$ coefficients force its constant source component to lie in the first image of (6), and the $x^2,y^2$ coefficients force the remaining two components to lie in the second image. Their unique Lefschetz preimages retain exactly the correlated form (3). They therefore lift to the derivative of one lower exterior source section vanishing on the line. Subtracting its global $D_U$-multiple kills the raw first derivative as well.

The raw remaining lift has the form

$$
\eta(e)=\eta(f)=0,\qquad \eta(h)=ef\,G(h),
\qquad G:W\to\Lambda^{4s-1}W.
$$

Its second target derivative is $2x^2[vG(v)]$. Vanishing says

$$
vG(v)=D\,Q(v)
\tag{7}
$$

for a quadratic polynomial $Q(v)$ valued in $\Lambda^{2s}W$. Such a polynomial can be obtained with a fixed linear inverse on the image of the injective map in (6). Apply $v\wedge-$ to (7). The first map in (6) gives $vQ(v)=0$. Exactness of the ambient universal-vector complex gives $Q(v)=vH(v)$, with $H$ linear and valued in $\Lambda^{2s-1}W$. Then

$$
v\bigl(G(v)-DH(v)\bigr)=0,
$$

so $G(v)=DH(v)+v\beta$ for constant $\beta\in\Lambda^{4s-2}W$.

The $v\beta$ term is the vector-Koszul gauge, while $efDH(v)=D_UefH(v)$ is a global $D_U$-multiple. Hence the original target section is zero. All uses of ambient universal-vector exactness occur strictly below exterior degree $N$ and follow from the elementary contraction homotopy already recorded in the preceding note.

This theorem is stronger than source jet determination alone. It proves that, for a proposed global source section, satisfying these finitely graded target equations is equivalent to satisfying the full global target equation.

## Unique first correction

Write a line kernel as

$$
u_g=xu_{g,0}+yu_{g,1},\qquad
z_g=x^2z_{g,00}+xyz_{g,01}+y^2z_{g,11}.
$$

Use the canonical global lift

$$
\eta_g(e)=u_{g,0}+f z_{g,00},\qquad
\eta_g(f)=u_{g,1}-e z_{g,11}+f z_{g,01},\qquad
\eta_g(h)=0.
$$

Let $\mathscr K^{(1)}\subset\ker M$ be the kernel of the corrected first obstruction from the preceding note. For each $k\in\mathscr K^{(1)}$, there is a unique triple $(\mathsf B,\mathsf E,\mathsf F)$ making the first target derivative vanish. Choose the corresponding global lift

$$
\eta_g(h)=\mathsf B_g(h)+e\mathsf E_g(h)+f\mathsf F_g(h),
\tag{8}
$$

with its hidden $ef$ term set to zero. The remaining possible source change is (5).

All formulas below use actual exterior representatives. In the first source component choose a fixed representative modulo $\mathbb C D$; the final obstruction is independent of this choice because it is identified intrinsically with extension of the global section.

## Actual second derivative

Fix $v\in W$ and put $R=R_{v,0}$. The actual coefficient derivatives are

$$
\dot g_0=v g_e,\qquad \dot g_e=0,\qquad
\dot g_f=-\iota_vg_0-v\tau_g,\qquad
\dot\tau_g=-\iota_vg_e,
$$

$$
\ddot g_0=\ddot g_e=0,\qquad
\ddot g_f=2v\iota_vg_e.
\tag{9}
$$

Thus

$$
\dot M(u,z)=\sum_g\epsilon_g[v g_e z_g]
-x\sum_g[(\iota_vg_0+v\tau_g)u_g],
$$

$$
\ddot M(u,z)=2x\sum_g[v\iota_vg_e\,u_g].
\tag{10}
$$

For the corrected source (8), the first derivative at $(v,0)$ is

$$
\dot u=-x\mathsf B(v)-yvz_{11},
\qquad
\dot z=-x^2(\iota_vu_0+\mathsf F(v))
+xy(\mathsf E(v)-\iota_vu_1),
$$

and its second derivative is

$$
\ddot u=-2xv\mathsf E(v),\qquad
\ddot z=2x^2\iota_v\mathsf B(v)-2xyv\iota_vz_{11}.
\tag{11}
$$

The full target residual is

$$
\ddot M k+2\dot M(\dot u,\dot z)+M(\ddot u,\ddot z).
\tag{12}
$$

In particular the middle term in (12), and the source-frame terms (11), are retained. Dropping them changes the obstruction.

## Closed expression for the remaining class

Let

$$
H(v)=D^{-1}\left(\sum_g g_0\mathsf B_g(v)\right)
\in\Lambda^{2s+1}W,
\tag{13}
$$

where the inverse is the first isomorphism in (6). Define the linear map $Q:W\to\Lambda^{4s-1}W$ by

$$
\boxed{
\begin{aligned}
Q(v)={}&\sum_g\Bigl[
\iota_v(g_eu_{g,0})+\tau_g\mathsf B_g(v)\\
&\hspace{35mm}+\epsilon_g\bigl(g_f\mathsf E_g(v)-g_e\mathsf F_g(v)\bigr)
\Bigr]-sL_W^{s-1}H(v).
\end{aligned}}
\tag{14}
$$

Then (12) equals

$$
\boxed{2x^2[vQ(v)]\in T\otimes S_2.}
\tag{15}
$$

Here is the coefficient simplification. Half of the $x^2$ coefficient of (12) is

$$
\sum_g\Bigl[
v\iota_v(g_eu_{g,0})
+\iota_v(g_0\mathsf B_g(v))
+v\tau_g\mathsf B_g(v)
+\epsilon_gv\bigl(g_f\mathsf E_g(v)-g_e\mathsf F_g(v)\bigr)
\Bigr].
$$

Since $\iota_vL_W=-v$,

$$
\iota_v(DH(v))\equiv-svL_W^{s-1}H(v)\pmod{D},
$$

which gives (14)--(15). Half of the $xy$ coefficient is

$$
-v\iota_v\sum_g\bigl(-g_eu_{g,1}+\epsilon_gg_0z_{g,11}\bigr).
$$

The sum in parentheses is the original $y^2$ line equation and is a $D$-multiple. Its displayed contraction, multiplied by $v$, is again a $D$-multiple, so the mixed coefficient vanishes in $T$. There is no $y^2$ coefficient in (12).

Adding the hidden source term (5) changes (15) by

$$
2x^2C(vG(v))=2x^2\left[v\sum_g g_0G_g(v)\right].
\tag{16}
$$

The signs $\epsilon_g$ in $C$ cancel exactly when $v$ is moved past $g_0$.

## Exact Cartan obstruction

Set

$$
R_0=\Lambda W/(D,g_{a,0},g_{b,0},g_{c,0},g_{d,0}),
$$

and define its degree-one Cartan quotient in exterior degree $4s-1$ by

$$
\mathcal C_1(R_0)_{4s-1}
=\frac{W^*\otimes(R_0)_{4s-1}}
{v(R_0)_{4s-2}}.
\tag{17}
$$

The denominator uses the universal vector $v\in W^*\otimes W$. For $k\in\mathscr K^{(1)}$ define

$$
\boxed{\Theta_g(k)=[Q]\in\mathcal C_1(R_0)_{4s-1}.}
\tag{18}
$$

**Theorem.** Under (1)--(2), restriction identifies

$$
\boxed{
H^0(\mathbb P(U),\mathcal K(1))\cong\ker\Theta_g.}
\tag{19}
$$

To prove this, a hidden correction exists precisely when

$$
v\left(Q(v)+\sum_g g_0G_g(v)\right)=0\quad\text{in }F_{4s}.
\tag{20}
$$

The universal-vector complex of $F=\Lambda W/(D)$ is exact in exterior degree $4s-1$. For completeness, if $vY=DB$, applying $v$ and the first map in (6) gives $vB=0$, hence $B=vH$ by ambient exactness; then $Y-DH=v\beta$. Therefore (20) is equivalent to

$$
Q(v)+\sum_g g_0G_g(v)=v\beta+DH(v),
$$

which is exactly $[Q]=0$ in (17). Every coefficient in the ideal component of degree $4s-1$ is obtained from an allowed $G_g(v)$, whose exterior degree is $r_g-2=4s-1-d_g$.

If $[Q]=0$, choose the corresponding hidden correction. The proposed source section then has zero target value, zero first derivative, and zero unmixed second derivative. The target detection theorem proves that its full global target is zero. Conversely a global kernel section must satisfy these equations and hence $[Q]=0$. Finally, (4) proves uniqueness of the global extension, giving (19).

The maps and quotient class in (18) are independent of the auxiliary lifts: changing a lift changes the hidden correction or the global gauge, which does not change solvability of (20); the intrinsic second residual gives the same class under the natural identification (17). All operations are linear in $k$ for fixed actual coefficients.

## Consequence and remaining rank problem

On the inherited global top-injection open, four-coefficient levelness is equivalent to the vanishing of $H^0(\mathcal K(1))$. Equation (19) therefore gives the exact sufficient and necessary test

$$
\Theta_g:\mathscr K^{(1)}\longrightarrow
\mathcal C_1(R_0)_{4s-1}\quad\text{injective}.
$$

The entire branch of global sections with zero fixed-line value is eliminated uniformly. The first source correction and the hidden second correction have no ambiguity beyond the stated global gauge. This removes the need to use arbitrary independent source corrections at either order.

For a fixed line kernel $k$, the first correction is affine-linear in the omitted coefficients $\tau$ whenever the first compatibility equation is solvable. Formula (14) then has degree at most two in $\tau$; its possible quadratic part is the actual product $\sum_g\tau_g\mathsf B_g^{\mathrm{lin}}(v)$. The common base quotient (17) is retained, so a nonzero unprojected quadratic product alone is not a proof of separation.

No general rank theorem for (18) is proved here. Proving it, or excluding a nonzero compatible kernel with zero class in (17), remains the next mathematical obligation. The argument uses only exterior identities, the inherited actual injections, and symbolic coefficient manipulation; it constructs no finite exterior instance and no numerical rank certificate.
