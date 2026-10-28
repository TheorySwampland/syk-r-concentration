# The full critical body pairing as a matrix moment

Date: 2026-10-28. Status: the exact all-factor, all-channel middle pairing and its retained quotient below are proved. Its generic rank is not evaluated. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full. Inputs are the actual [factor inverse system](spin-compound-factor-inverse.md), [body resolution](spin-body-tor.md), and actual body middle symbol recorded at the end of [the next-Tor reduction](spin-compound-next-tor.md). This note does not replace a middle kernel by a pointwise matrix kernel and does not discard incoming boundaries.

## The critical coefficient degree

Let $q=2h+1$, $r=h+1$, and $0\le i\le h-1$. Write $V_i=\Lambda^iU$ for the scalar factor generator. Its socle degree is

$$
t_i=2h-i-2.
$$

Fix a body channel $(a,b)$ with $s=r-a-b\ge0$. Its relative-S body resolution has shifts

$$
0,\quad s+1,\quad s+b+2,\quad 2s+b+3
$$

and coefficient spaces

$$
W_0=\operatorname{Sym}^bH,\qquad
W_1=\operatorname{Sym}^{2s+b+2}H.
$$

For the Z sector at the first-wall total physical degree $3q+1$, the parity condition is

$$
b\equiv i+1\pmod2.
\tag{1}
$$

After removing the scalar physical shift $q+i$ and body bottom degree $2a+b$, the relative S degree is

$$
t=\frac{4h+3-i-2a-b}{2}.
$$

The coefficient degree at the second body-resolution term is

$$
\boxed{
\ell=t-(s+b+2)=h-\frac{i+b+3}{2}.}
\tag{2}
$$

The first body term has coefficient degree $\ell+b+1=t_i-\ell$, exactly complementary for the matrix inverse-system pairing. The third body term has coefficient degree

$$
\boxed{
\ell-s-1=\frac{2a+b-i-7}{2}.}
\tag{3}
$$

Every negative coefficient degree means the zero space. Equations (2)–(3) retain the full incoming term, including the low-b cases in which the scalar coefficient modules already have relations.

## The actual body middle symbol

Put

$$
J=s+\frac b2+1,\qquad W_1=\operatorname{Sym}^{2J}H.
$$

Use compact real adjoint coordinates with $Q_B(x)=x_1^2+x_2^2+x_3^2$, and let $\rho_J(x)$ have eigenvalues $im|x|$ at a real nonzero x, with $m=-J,-J+1,\ldots,J$. Through the fixed invariant identification of $W_1$ with its dual, the actual degree-$(b+1)$ middle map is, up to its fixed nonzero normalization,

$$
\boxed{
\mathcal D_{s,b}(x)=
\begin{cases}
\nu_{s,b}\,\rho_J(x)
\displaystyle\prod_{j=1}^{c}
\left(\rho_J(x)^2+j^2Q_B(x)\right),
&b=2c,\\[6pt]
\nu_{s,b}
\displaystyle\prod_{j=0}^{c}
\left(\rho_J(x)^2+(j+\tfrac12)^2Q_B(x)\right),
&b=2c+1.
\end{cases}}
\tag{4}
$$

The scalar $\nu_{s,b}\ne0$ is determined by the actual resolution normalization; it is not an independent coefficient. For the middle pairing below, the fixed invariant $W_1$ bilinear form is included when (4) is regarded as a map to $W_1^*$.

For completeness, the root condition in (4) retains the actual Cartan map. At a semisimple x its transpose image consists of the weights $m=-b/2,\ldots,b/2$; maximal-spin Cartan coefficients on these weights are nonzero. The middle map vanishes there. Equivariant degree-$(b+1)$ endomorphisms are polynomials of that parity in $\rho_J(x)$ and $Q_B(x)$. The displayed $b+1$ roots determine their polynomial up to a scalar. Actual exactness away the origin makes that scalar nonzero.

Let

$$
\mathcal C_{s,b}(x):
W_0\longrightarrow S_{s+1}\otimes W_1
\tag{5}
$$

denote the actual last Cartan differential of the body resolution, with its fixed twists suppressed. Then
$\mathcal D_{s,b}(x)\mathcal C_{s,b}(x)=0$.
No polynomial solution of the middle equation is identified with this image merely from the pointwise roots.

The invariant form on $W_1$ has transpose parity $(-1)^b$, while the polynomial in (4) has adjoint parity $(-1)^{b+1}$. Consequently the actual bilinear middle matrix is skew-symmetric for every b.

## The exact relative matrix moment

The actual cofactor inverse of scalar factor i is the degree-i matrix
$\mathscr R_i(\Omega(x))$ from the factor-inverse theorem, with denominator $(h-i+1)_j$. Its scalar Frobenius pairing is

$$
\ell_{A_h}\bigl(F^{\mathsf T}\mathscr R_i(x)G\bigr).
$$

Let $g\in\operatorname{GL}_3$ be the relative scalar change, keeping the body fixed. The scalar Frobenius functional is represented by
$Q(g^{-\mathsf T}y)^{h-1}$.
Transport each scalar polynomial coefficient by

$$
\widetilde F(u)=F(g^{-1}u).
$$

This is an invertible degree-preserving change of polynomial coordinates. It removes g from the scalar matrix and inserts precisely $g^{-1}$ in every body differential. In particular it does not independently change the Cartan map and the middle map.

On polynomial representatives of
$(M_i)_\ell\otimes W_1$, define

$$
\boxed{
\mathfrak Q_{i;s,b;g}(\Phi,\Psi)
=
C_h\int_{\mathbb S^2}
\Phi(u)^{\mathsf T}
\left[
\mathscr R_i(\Omega(u))
\otimes\mathcal D_{s,b}(g^{-1}u)
\right]\Psi(u)\,d\sigma(u),
}
\tag{6}
$$

where

$$
C_h=2^{h-1}(h-1)!(2h-1)!!.
$$

The integrand has degree

$$
2\ell+i+(b+1)=2h-2,
$$

so (6) is exactly the scalar Gaussian moment formula. Equivalently it is the actual M_i apolar pairing applied to $\Phi$ and the actual body-middle image of $\Psi$. This proves equality with the middle body-resolution pairing; it is not a replacement by a freely chosen matrix moment.

The matrix in (6) has transpose parity $(-1)^{i+1}$. In the important second-compound case $i=1$, it is symmetric. Formula (6) is algebraic in g and its inverse, so the compact real derivation extends to every complex invertible relative change. No positivity is inferred from this extension or from the integral itself.

## The complete quotient and radical

Let $\mathcal L_{i,\ell}$ be the actual degree-$\ell$ presentation relation space of $M_i$:

$$
\mathcal L_{i,\ell}
=\operatorname{im}\left[
S_{\ell-h+i}\otimes V_{i+1}^*
\xrightarrow{D_i}
S_\ell\otimes V_i
\right].
\tag{7}
$$

Its negative-degree source is zero. The factor inverse-system theorem identifies
$(S_\ell\otimes V_i)/\mathcal L_{i,\ell}$ with $(M_i)_\ell$ exactly. All these scalar relations are in the radical of (6), since the second argument after applying $\mathcal D$ has the complementary scalar degree $t_i-\ell$.

After this scalar quotient, retain the actual incoming body image:

$$
\boxed{
\mathcal V_{i;s,b;g}
=
\frac{(M_i)_\ell\otimes W_1}
{\operatorname{im}\left[
(M_i)_{\ell-s-1}\otimes W_0
\xrightarrow{\ \mathcal C_{s,b}(g^{-1}u)\ }
(M_i)_\ell\otimes W_1
\right]}.}
\tag{8}
$$

The incoming image lies in the radical because the two body differentials compose to zero. Thus (6) descends to an actual bilinear form $\overline{\mathfrak Q}_{i;s,b;g}$ on (8).

The M_i Frobenius pairing is perfect between degrees $\ell$ and $t_i-\ell$, and the $W_1$ coefficient pairing is nondegenerate. Therefore the middle kernel is exactly the radical of (6). Quotienting by its incoming image yields

$$
\boxed{
\operatorname{Tor}_2^S(M_{i,g},M_{a,b})_t
\cong
\operatorname{rad}
\overline{\mathfrak Q}_{i;s,b;g}.}
\tag{9}
$$

The fixed body bottom shift, scalar physical shift, and full multiplicity
$V_{\operatorname{Sp}(E)}(2^a,1^b)$ are restored after (9). Summing (9) over every channel satisfying (1) gives the complete Z-sector first-wall second Tor of every scalar factor.

This radical criterion is an exact form of the actual all-channel problem. Neither a pointwise kernel of the polynomial inside the integral nor its generic pointwise rank determines the radical after integration and quotienting.

## The second-compound specialization

For $i=1$ and $b=2c$, put $k=a+c$. Then

$$
\ell=h-c-2,\qquad J=s+c+1=h+2-k,\qquad
\ell-s-1=k-4.
\tag{10}
$$

All scalar coefficient degrees in the source and incoming term are below the first M1 relation degree $h-1$ whenever they are nonnegative. Hence here the complete quotient is explicitly

$$
\boxed{
\mathcal V_{1;s,2c;g}
=
\frac{U\otimes S_{h-c-2}\otimes\operatorname{Sym}^{2J}H}
{\mathcal C_{s,2c}(g^{-1}u)
\left(U\otimes S_{k-4}\otimes\operatorname{Sym}^{2c}H\right)}.}
\tag{11}
$$

No scalar presentation relation has been omitted in (11); none has reached these degrees. The last body differential is injective on the free polynomial coefficients here, though the quotient in (11) is still necessary.

The exact form reduces to

$$
\boxed{
\mathfrak Q_{1;s,2c;g}(\Phi,\Psi)
=C_h\int_{\mathbb S^2}
\Phi(u)^{\mathsf T}
\left[\Omega_h(u)\otimes
\mathcal D_{s,2c}(g^{-1}u)\right]\Psi(u)\,d\sigma(u).}
\tag{12}
$$

Thus the pure-M1 part of the remaining second-compound problem is a completely specified symmetric moment form on (11), for every even primitive body channel. It uses one actual relative g in both maps.

For $i>1$, the scalar relation space (7) can already be present when b is small. Removing it would enlarge the source and change the problem. Equations (7)–(9) keep it.

## The remaining full-control obligation

Equation (9) computes an exact criterion for the pure-factor middle kernel. It does not remove the separate inhomogeneous contribution to the ordinary second compound. In the [next-Tor reduction](spin-compound-next-tor.md), the full noncanonical-next source still retains the actual maps $\kappa,\ell,\bar\delta$ and the symmetric lift form, in addition to the pure-M1 radical.

The exterior spectator has complementary Z degrees displaced by one on each side. Its source and target coefficient degrees are therefore not the equal-degree square in (6). It remains in the exact body complexes and the next-Tor note, and no equal-degree radical identity is transferred to it here.

The unresolved task is to establish the appropriate rank and connecting-map condition for these exact forms over the actual relative family, or to find a nonzero uniform obstruction. Equations (6)–(12) do not establish generic anisotropic injection, a quartic full-kernel bound, or RC.

No finite physical instance, numerical rank calculation, independent re-review, RESULT edit, or commit was used.
