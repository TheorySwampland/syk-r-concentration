# A fixed order projector for the actual axial normal

Date: 2026-11-01. Status: the finite highest projection and exact formal-grid axial matrix below have complete derivations. They compute the self-spin part of the actual net derivative with two raising/lowering steps. They do not prove nonvanishing of the resulting kernel-to-cokernel scalar at every crossed root.

The [entry](../ENTRY.md) was reread in full. The inputs are the [formal highest family](depth-zero-formal-highest.md), the [actual normal-lift identity](depth-zero-crossed-normal.md), and the [actual curvature formula](depth-zero-normal-curvature.md). No fixed-label table or finite physical-parameter rank is computed.

## The universal finite projector

Let $\mathsf E,\mathsf F,\mathsf H$ be the total diagonal $\mathfrak{sl}_2$ operators, normalized by $[\mathsf E,\mathsf F]=\mathsf H$. Suppose

$$
\mathsf H W=2T\,W,\qquad \mathsf E^3W=0,
\qquad T\ne-1,-\tfrac32.
$$

Define

$$
\boxed{
\mathsf P_TW=
\left[
1-\frac{\mathsf F\mathsf E}{2(T+1)}
+\frac{\mathsf F^2\mathsf E^2}
{4(T+1)(2T+3)}
\right]W.}
\tag{1}
$$

Then $\mathsf E\mathsf P_TW=0$, and $\mathsf P_T$ acts as the identity on highest vectors of weight $T$.

Indeed, on the specified weight,

$$
\begin{aligned}
\mathsf E\mathsf F\mathsf EW
&=\mathsf F\mathsf E^2W+(2T+2)\mathsf EW,\\
\mathsf E\mathsf F^2\mathsf E^2W
&=2(2T+3)\mathsf F\mathsf E^2W.
\end{aligned}
$$

The two nonhighest terms cancel in (1). The derivation only uses the Lie algebra identities and the condition $\mathsf E^3W=0$.

At physical finite-dimensional parameters, when $W$ is the weight-zero spin-zero-plus-spin-two response to a spin-$T$ highest input, its possible output spins are exactly $T,T+1,T+2$. Formula (1) kills the weight-$T$ vectors in spins $T+1$ and $T+2$, so it is the exact self-spin highest projection. Equivalently, on this response space,

$$
\boxed{
\mathsf P_T=
\frac{
(\mathcal C_{\rm tot}-(T+1)(T+2))
(\mathcal C_{\rm tot}-(T+2)(T+3))
}{
4(T+1)(2T+3)
}.}
\tag{2}
$$

Here $\mathcal C_{\rm tot}=\mathsf F\mathsf E+\mathsf H(\mathsf H+2)/4$. At formal complex $T$, equation (1) remains an algebraic highest projection; no continuously varying finite-dimensional spin representation is assumed.

## Actual axial derivative

Use auxiliary row $A=(a_0,a_1)$, old body row $E=(e_0,e_1)$, and new body row $U=(u_0,u_1)$. Set

$$
\mathsf X=u_0\partial_{e_1},
\qquad
\mathsf t=u_0\partial_{e_0}-u_1\partial_{e_1}.
$$

Thus $\mathsf X=x$ and $\mathsf t=-2y$ in the actual body convention. The literal axial deformation of the first factor is

$$
D_A=J_{A,z}\mathsf t
=\tfrac12\mathsf H_A\mathsf t.
\tag{3}
$$

It is the derivative of $\Omega_A=xF_A-(1+\varepsilon)yH_A-zE_A$ at $\varepsilon=0$. Under the total diagonal action, it has spin-zero and spin-two parts and no spin-one part.

The actual commutators are

$$
\boxed{
[\mathsf E,D_A]=-\mathsf E_A\mathsf t-\mathsf H_A\mathsf X,
\qquad
[\mathsf E,[\mathsf E,D_A]]=4\mathsf E_A\mathsf X,
\qquad
\operatorname{ad}(\mathsf E)^3D_A=0.}
\tag{4}
$$

For a total-highest vector $X_T$, equation (1) therefore gives

$$
\boxed{
\begin{aligned}
\mathsf P_TD_AX_T
={}&D_AX_T\\
&+\frac{\mathsf F(\mathsf E_A\mathsf t+\mathsf H_A\mathsf X)X_T}
{2(T+1)}\\
&+\frac{\mathsf F^2\mathsf E_A\mathsf X X_T}
{(T+1)(2T+3)}.
\end{aligned}}
\tag{5}
$$

All operators in (4)–(5) are from the same actual auxiliary and body representation. In particular the second-order term is retained. The denominators are nonzero throughout the surviving crossed-root range $T\ge c+2$.

## A closed matrix on the formal grid

Use the fixed family $\mathcal V_T^{d,q}$ from the formal-highest note, with $d+q=2c$, $n=2h$, and $m=n+c-T$. On the chart $A=(1,0)$, its basis restricts to

$$
f_{ij}^{d,q}
=b_0^{n-k}b_1^k
e_0^{d-i}e_1^i
u_0^{q-j}u_1^j,
\qquad
k=m-i-j,
\quad0\le i\le d,\quad0\le j\le q.
\tag{6}
$$

The auxiliary exponents may be formal. The body dependence is always polynomial and lies in the complete finite rectangular grid.

Define differential operators on this chart by

$$
\overline E=b_0\partial_{b_1}
+e_0\partial_{e_1}+u_0\partial_{u_1},
\qquad
\overline F=b_1\partial_{b_0}
+e_1\partial_{e_0}+u_1\partial_{u_0}.
\tag{7}
$$

For a highest input, $\mathsf E_AX_T=-\overline E X_T$ on the chart, and $\mathsf H_A=n$. Moreover restriction of $\mathsf F^rY$ equals $\overline F^{\,r}(Y|_{A=(1,0)})$ for every $r$ and every response considered here, which is regular on this chart: the omitted lowering operator is $a_1\partial_{a_0}$, and its terms retain a positive power of $a_1$ under every further lowering operation.

Consequently the self-spin axial derivative is represented on the formal grid by the single fixed-order operator

$$
\boxed{
\mathcal D_{A,T}^{d,q}
=
h\,\mathsf t
+\frac{\overline F(-\mathsf t\,\overline E+n\mathsf X)}
{2(T+1)}
-\frac{\overline F^{\,2}\mathsf X\,\overline E}
{(T+1)(2T+3)}.}
\tag{8}
$$

Its source is the grid (6), and its target is the complete grid of bidegrees $(d-1,q+1)$. Multiplication and differentiation are in the displayed order. For example $\overline F$ acts after $\mathsf t\overline E$ or $\mathsf X$, so its body degrees are the target degrees. Formula (8) uses only two powers of $\overline F$ and one of $\overline E$.

To obtain a matrix, apply (8) to the monomials (6) and collect them in the target grid. The usual falling-factorial derivative applies to the formal powers of $b_0,b_1$. No enlargement by nonpolynomial body terms, numerical recoupling coefficient, or parameter table is required.

The result reconstructs a highest vector by (1), and the chart restriction is injective on the fixed formal highest family. Thus (8) is an exact matrix for the self-spin part of the actual axial derivative, rather than an unprojected response evaluated on a highest input.

The normalized exchange $\tau_0$ of the formal-highest note has parameter-independent matrices. It gives the other auxiliary derivative exactly:

$$
\boxed{
\mathcal D_{B,T}^{d,q}
=\tau_{0}^{d-1,q+1}\,
\mathcal D_{A,T}^{d,q}\,
\tau_{0}^{d,q}.}
\tag{9}
$$

The superscripts indicate the source or target grid on which exchange acts.

## Exact self-spin compound normal

Write $M_A^{d,q}$ and $M_B^{d,q}$ for the actual matched first-factor matrices on these grids. The matched factors commute with the total $\mathfrak{sl}_2$ action. Hence the highest projection can be moved through either matched factor.

For the critical source $(d,q)=(c+1,c-1)$, the complete self-spin derivative of the ordinary product is therefore

$$
\boxed{
\mathcal N_T^{\rm ax}
=
\mathcal D_{A,T}^{c,c}M_B^{c+1,c-1}
+M_A^{c,c}\mathcal D_{B,T}^{c+1,c-1}.}
\tag{10}
$$

Both terms use the same axial net direction. This retains the actual first-factor image and the full target; it does not differentiate a matched scalar spectral formula or assume that symmetric fusion remains valid under deformation.

At an isolated simple crossed root, let $v_T$ be the actual formal-grid right kernel vector and let $\ell_T$ be a nonzero left cokernel functional for the matched product. Then

$$
\boxed{\nu_T^{\rm ax}=\ell_T\mathcal N_T^{\rm ax}v_T}
\tag{11}
$$

is the actual self-spin kernel-to-cokernel normal, up to the explicit chosen normalizations of $v_T,\ell_T$. Formula (11) is invariant under adding a matched-image term to the response. Its nonvanishing is independent of rescaling either kernel or cokernel vector.

The total-highest projection loses no self-spin normal information: the invariant cokernel pairing in spin $T$ annihilates the output constituents of spins $T+1,T+2$. When the surviving root spins are separated by at least three, a spin-two deformation has no inter-root block, so (11) supplies the exact remaining scalar for each surviving root. The root separation and lift parity remain separate accepted inputs.

## Scalar subtraction and normalization

Let $G_0=\operatorname{diag}(-1,-1,2)$. Its traceless relative direction satisfies

$$
D_{G_0}=3D_{\rm ax}-\Omega.
$$

Thus the projected two-factor derivatives obey

$$
\mathcal N_T^{G_0}
=3\mathcal N_T^{\rm ax}-2K_T,
\tag{12}
$$

where $K_T$ is the matched product on the same formal grid. The last term vanishes from kernel to cokernel, so the traceless normal is exactly three times (11).

If the kernel and cokernel are normalized by the invariant highest pair and the actual critical lifts in the normal-lift theorem, its reduced coefficient is

$$
\kappa_c(h,T)
=\frac{3\nu_T^{\rm ax}}{T(2T-1)}.
\tag{13}
$$

For arbitrary formal-grid kernel/cokernel normalizations, the right side has the corresponding nonzero normalization factor; the nonvanishing question is unchanged.

Equations (8)–(11) give a complete fixed-order route to the actual axial self-normal, including the projection correction that an unprojected axial grid would omit. They do not establish $\nu_T^{\rm ax}\ne0$ or a sign for it. A uniform evaluation or a nonvanishing identity for (11) is still required to close the all-label normal argument.
