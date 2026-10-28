# The actual product-kernel intersection for the second spin compound

Date: 2026-10-28. Status: the injective first-factor reduction, exact antisymmetric intersection, and canonical-next-kernel support and bound below are proved on the specified common open. The remaining intersection with the next noncanonical Tor space is not bounded. Independent review pending.

The unit entry was reread in full. This note is distinct from the frozen [all-channel normal calculation](spin-compound-all-channel.md). It uses the commuting factors of the actual ordinary exterior square and retains the antisymmetric source condition.

## The common coefficient open and actual maps

Let $h\ge2$. Put $q=2h+1$, $r=h+1$, $n=2r$, $U=\operatorname{Sym}^{2h}H$, and $M=\Lambda W$ with $W=Z\oplus\mathbb Cz$ and $\dim Z=2n$. The same arguments apply to $\Lambda Z$ alone. Let $\Omega_g=\rho_h(gB)$ for an invertible relative coefficient change g, and let $P=P_g(B)$ be its actual Pfaffian vector. Write $A_g=S/(P_g)$.

Use the common nonempty Zariski open on which

$$
\boxed{
\ker\bigl(\Omega_-:U\otimes M_{n-2}\to U\otimes M_n\bigr)
=\mathbb CP,\qquad
P:M_2\longrightarrow U\otimes M_n\text{ is injective}.}
\tag{1}
$$

Both assertions hold in the matched model and hence on a common open. The first follows from the completed scalar
$\operatorname{Tor}_2(A_h,M)_{4r-2}=0$ gap and the actual Pfaffian resolution. For the second, its kernel is
$\operatorname{Tor}_3(A_h,M)_{4r}$ in that resolution, which is zero by the completed third-Tor gap. See [the body Tor theorem](spin-body-tor.md). The canonical Pfaffian vector is nonzero throughout the relative family, so rank semicontinuity gives precisely (1), not only a rank inequality. The open intersects the axial family because it contains the matched point there.

The coordinates of P remain linearly independent in $M_{n-2}$. They are the degree-h scalar Pfaffian basis, transported by g, while the invariant body module has no relation in S degree h. In particular the canonical map $a\mapsto P\wedge a$ from U is injective.

For the next degree put

$$
\Omega_+:U\otimes M_n\longrightarrow U\otimes M_{n+2},
\qquad I=\operatorname{im}\Omega_-,
\qquad K=\ker\Omega_+.
\tag{2}
$$

On $U_1\otimes U_2\otimes M$, let $\Omega_1$ act in the first spin factor and $\Omega_2$ in the second. Their spin actions commute, and all B coefficients are even exterior forms, so

$$
[\Omega_1,\Omega_2]=0,\qquad
\Lambda^2\Omega_g=(\Omega_1\Omega_2)|_{\Lambda^2U}.
\tag{3}
$$

No target or source is replaced by a generic subspace.

## The first factor is injective on the alternating source

Let

$$
\mathcal V=\Lambda^2U\otimes M_{n-2},\qquad
F=\Omega_2|_{\mathcal V}.
$$

By (1), the kernel of $\Omega_2$ on the full tensor source is $U_1\otimes\mathbb CP$. It has zero intersection with $\mathcal V$. Indeed, after applying any body coefficient functional, antisymmetry would give $a\otimes p+p\otimes a=0$, which forces the rank-one tensor to vanish in characteristic zero. Since P is nonzero, this forces $a=0$. Thus

$$
\boxed{F:\mathcal V\longrightarrow U\otimes I\text{ is injective}.}
\tag{4}
$$

This eliminates an entire ambiguity that would remain for arbitrary commuting maps. It uses the exact one-dimensional first-factor kernel in the critical body degree.

## An intrinsic antisymmetry obstruction

Let $\tau$ exchange the two spin factors and put $\operatorname{sym}=(1+\tau)/2$. For $Y\in U\otimes I$, choose any preimage $\widetilde X$ under the full $\Omega_2$. Define

$$
\delta(Y)=
[\operatorname{sym}\widetilde X]
\in
\Sigma:=
\frac{\operatorname{Sym}^2U\otimes M_{n-2}}
{\operatorname{sym}(U\otimes\mathbb CP)}.
\tag{5}
$$

The class is independent of the preimage because its ambiguity is exactly $U\otimes\mathbb CP$. A zero class means that this ambiguity can be subtracted to leave an antisymmetric preimage. Consequently

$$
\boxed{
0\longrightarrow\mathcal V
\xrightarrow{F}U\otimes I
\xrightarrow{\delta}\Sigma
\longrightarrow0
}
\tag{6}
$$

is exact. Surjectivity follows by taking the image under $\Omega_2$ of any symmetric source representative.

Identify $K\otimes U$ with its natural position in $U_1\otimes U_2\otimes M_n$, with the first spin factor belonging to K. Define the actual intersection

$$
\mathcal J=(U\otimes I)\cap(K\otimes U).
$$

Then the complete ordinary-compound kernel has the exact description

$$
\boxed{
\ker(\Lambda^2\Omega_g|\mathcal V)
\ \xrightarrow[\ \ F\ \ ]{\ \sim\ }\
\ker(\delta|_{\mathcal J}).}
\tag{7}
$$

This retains the same two copies of the actual first-order map, their shared body coefficients, and the full antisymmetric condition. Dropping $\delta$ would enlarge the source and would not give the compound kernel.

In the Z sector alone there is a further exact relation: the Frobenius middle pairing and the invariant spin pairing give
$\Omega_+=-\Omega_-^{\mathsf T}$, since $\Omega_g$ is skew-symmetric. Thus $K=I^\perp$ in $U\otimes\Lambda^nZ$. This is an actual orthogonal-complement relation, not generic transversality. The middle Frobenius form is not asserted to be positive definite. The spectator sector has different complementary degrees, so this transpose statement is not transferred to it.

## The next canonical kernel and its polynomial bound

Let

$$
C=P\,M_2\subseteq K.
$$

By (1), $C\simeq M_2$. The exact scalar resolution gives

$$
K/C\cong
\operatorname{Tor}_2^S(A_g,M)_{4r}
=:\mathcal T.
\tag{8}
$$

Define $\mathcal X_{\rm can}$ to be the subspace of the full compound kernel whose F image lies in $C\otimes U$. Since F is injective,

$$
\dim\mathcal X_{\rm can}\le q\dim M_2.
\tag{9}
$$

This bound concerns only the canonical part of the next first-order kernel, not the whole compound kernel. Its possible body types initially belong to

$$
M_2=
(\Lambda^2_0E\otimes\operatorname{Sym}^2H)
\oplus(\operatorname{Sym}^2E\otimes\det H)
\oplus\operatorname{Sym}^2H
\oplus z(E\otimes H).
\tag{10}
$$

A sharper exact reduction follows from antisymmetry.

## One-factor Pfaffian-gradient identity

Choose an invariant orthogonal spin basis, so both the coefficient matrix $\Omega_g$ and a compound source X are skew-symmetric matrices with even body entries. Then

$$
F(X)=X\Omega_g^{\mathsf T}=-X\Omega_g.
$$

Let $\alpha_i=\nabla_\Omega P_i|_{\Omega_g}$, with the compatible Pfaffian signs used in [the relative compound proof](spin-compound-relative-module.md). The one-factor identity is

$$
\boxed{
\alpha_i\Omega_g=P e_i^{\mathsf T}-P_iI_U.}
\tag{11}
$$

To verify it, work first on the dense rank-$2h$ locus and split the kernel line from the nondegenerate skew block. The gradient of the nonzero block Pfaffian is its negative inverse multiplied by that Pfaffian. Every other gradient contains the kernel vector; differentiating $\Omega P=0$ fixes its remaining component. These give (11) in that splitting. Equivariance and polynomial continuation give it identically. Multiplying (11) by the other factor recovers the accepted compound identity $\Lambda^2\Omega_g\,\alpha_i=P_i\Omega_g$.

Every $X\in\mathcal X_{\rm can}$ has a unique vector
$\beta\in U\otimes M_2$ such that

$$
F(X)=P\beta^{\mathsf T}.
$$

Uniqueness uses the second assertion of (1). Set

$$
\tau_X=\operatorname{tr}F(X)=P^{\mathsf T}\beta,
\qquad
\Phi(\beta)=-\sum_i\alpha_i(B)\beta_i.
$$

Equation (11) gives

$$
\boxed{
F(\Phi(\beta))=P\beta^{\mathsf T}
-(P^{\mathsf T}\beta)I_U,\qquad
F(X-\Phi(\beta))=\tau_X I_U.}
\tag{12}
$$

Also $F(X)P=0$, hence

$$
P\tau_X=0.
\tag{13}
$$

Most importantly, if $\tau_X=0$, the injectivity (4) forces the exact reconstruction $X=\Phi(\beta)$.

Thus the trace-zero part is precisely the gradient lift of the actual scalar syzygy space:

$$
\boxed{
\ker(\tau|\mathcal X_{\rm can})
\cong
\ker\bigl(P^{\mathsf T}:U\otimes M_2\to M_n\bigr).}
\tag{14}
$$

The map is injective: if $\Phi(\beta)=0$ for a scalar syzygy, then $P\beta^{\mathsf T}=0$, and (1) gives $\beta=0$.

For $\beta=\Omega_g a$ with $a\in U$, equation (12) and injectivity give $\Phi(\Omega_g a)=P\wedge a$. The map $\Omega_g$ on constant U is injective, since the three spin generators have no common invariant vector. Therefore (14) contains the full q-dimensional canonical Pfaffian image, and its quotient by that image is exactly
$\operatorname{Tor}_1^S(A_g,M)_{2r}$.
The persistent primitive two-form classes from the relative theorem consequently belong to this actual first-image intersection, rather than an abstract unrelated Tor copy.

## Only the primitive two-form type can carry the trace

The equation $F(X-\Phi(\beta))=\tau_XI_U$ is a scalar-inverse equation in the body presentation. In the trivial, $\operatorname{Sym}^2E$, and spectator E types of (10), the target body degree n lies strictly below the first relation degree of their multiplicity modules:

$$
\begin{array}{c|c|c}
\text{Body type}&\text{S degree at target}&
\text{First relation S degree}\\ \hline
0&h+1&h+2\\
(2)&h&h+1\\
z(1)&h&h+1.
\end{array}
\tag{15}
$$

Hence in each of these types the equation lifts to the free polynomial presentation over S. Multiplying the polynomial scalar-inverse equation by the nonzero polynomial Pfaffian vector gives $P_g\tau_X=0$ over the domain S, so $\tau_X=0$.

The only remaining type is $(1,1)$. Its target has S degree h, exactly its first Cartan relation degree, so the same domain argument is not available. The exact relative scalar first-Tor theorem says that (14), modulo the canonical source, is supported only in this same type. Consequently

$$
\boxed{
\mathcal X_{\rm can}
\text{ is supported only in body types }0\text{ and }(1,1).}
\tag{16}
$$

Write $D=\dim\Lambda^2_0E=h(2h+3)$ and let $b_g$ be the dimension of the relative joint harmonic space: $b_g=4$ in the nonconformal case and $b_g=2h+3$ in the conformal case. The relative theorem gives

$$
\dim\ker(\tau|\mathcal X_{\rm can})=q+b_gD.
$$

In type $(1,1)$, the scalar relation map has domain dimension $3qD$ and kernel dimension $b_gD$. The trace image is contained in its image. Therefore

$$
\boxed{\dim\mathcal X_{\rm can}\le q+3qD
=q+3q\,h(2h+3).}
\tag{17}
$$

This is a bound on an actual complete subkernel, with the persistent $4D$ nonconformal classes retained. It is not a bound on the remaining noncanonical-next intersection, and no incidence threshold is inferred from it here.

## The exact remaining intersection

Project the F image of the full compound kernel through
$K\otimes U\to\mathcal T\otimes U$, using (8), and call its image
$\mathcal T_{\rm alt}$. This definition retains both membership in $U\otimes I$ and the obstruction $\delta=0$ from (5). Then

$$
\boxed{
0\longrightarrow\mathcal X_{\rm can}
\longrightarrow\ker\Lambda^2\Omega_g
\longrightarrow\mathcal T_{\rm alt}
\longrightarrow0.}
\tag{18}
$$

In particular every body type other than $0$ and $(1,1)$ in the compound kernel injects into this specified subspace of the next scalar second Tor. It cannot arise from the canonical part of the next first-order kernel.

The factorization has therefore reduced the full raw bound to an explicit residual intersection, while bounding and describing its entire canonical-next part. No argument presently bounds $\mathcal T_{\rm alt}$ or proves it contains only small body types. Replacing it by a generic intersection, by all of $\mathcal T\otimes U$, or by an independently chosen next kernel would lose the actual problem.

No finite instance, numerical rank calculation, independent review, RESULT edit, or commit was used.
