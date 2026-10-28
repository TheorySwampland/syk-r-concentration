# The actual channel signature and spectral obstruction

Date: 2026-10-28. Status: frozen at the proved all-string J sign, complete source/middle inertia, individual-channel positive-adjoint obstruction for $b\ge4$, and full s-zero null-direction-annihilator injectivity. A uniform bound on the noncanonical-next intersection is not obtained. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full. This note continues the frozen [full metric identity](spin-compound-metric.md), retaining its entire normalized axial compound and true Schur remainder. Put $r=h+1$, $n=2r$, and $L=B_0$. The source is $V=\Lambda^{n-2}Z$, the middle space is $W_0=\Lambda^nZ$, and $G=L^*L$ is the positive source metric. The involution J is the actual Frobenius Riesz sign from that note, not an independently chosen signature matrix.

## Explicit J sign on every string

Write $\ell$ for the Lefschetz-string position in the source, to distinguish it from a body-channel index. On

$$
L^\ell P_L^{n-2-2\ell}\cap\{K=\kappa\},
$$

the K weight is even. With the paired Darboux orientation, the exact sign is

$$
\boxed{J=(-1)^{r-1}\,(-1)^{\ell+\kappa/2}.}
\tag{1}
$$

An overall change of the top orientation multiplies every J by the same sign and has no effect on any adjoint identity.

Here is a coordinate derivation. Choose paired coordinates $a_i,b_i$, $1\le i\le n$, with
$L=\frac12\sum_i a_i\wedge b_i$.
Let $\tau_0$ be the compatible antiunitary map $a_i\mapsto b_i$, $b_i\mapsto-a_i$. The antiunitary $\tau$ used in the metric note is

$$
\tau=\tau_0\exp(-i\pi K/2).
\tag{2}
$$

For a primitive vector of degree $p=n-2-2\ell$, the Frobenius form with $\tau_0$ is a scalar multiple of its ordinary compact-symplectic norm. The scalar sign is obtained on the primitive vector $a_1\wedge\cdots\wedge a_p$: reordering it with its $\tau_0$ image contributes $(-1)^{p(p-1)/2}$. The magnitude on its $L^\ell$ descendant is

$$
\frac{(2\ell+2)!,2^{-2\ell-2}}
{\ell!(2\ell+2)!/((\ell+2)!,4^\ell)}
=\frac{(\ell+1)(\ell+2)}4,
$$

exactly the eigenvalue of G. Compact-symplectic invariance extends this calculation over the full ordinary primitive space; its highest vector generates that irreducible primitive representation. Since $p$ is even, the sign is $(-1)^{r-1-\ell}$. Equation (2) contributes $(-1)^{\kappa/2}$ and proves (1). This is an actual exterior-pairing computation, not a positivity assumption for a hyperkähler form.

The analogous middle-degree Frobenius involution $J_{\rm mid}$ satisfies

$$
\boxed{J_{\rm mid}=(-1)^r(-1)^{\ell+\kappa/2}
\quad\text{on }L^\ell P_L^{n-2\ell}.}
\tag{3}
$$

In particular, multiplication by L identifies the source signature with its middle image. The middle complement must still be retained.

## The complete inertia in every even body channel

Fix a body channel $(a,b)$ with $b=2c$, set $s=r-a-2c\ge0$, and suppose $s+c\ge1$ so the critical source is present. Its Sp4 multiplicity is $M_{s,2c}=V_{(s+2c,s)}$. The exterior source corresponds to relative S degree

$$
D=s+c-1.
$$

The source dimension of this multiplicity space is

$$
\boxed{d_{s,c}
=\frac{s+1}{2}\left[(2c+1)s+2c(c+2)\right].}
\tag{4}
$$

Let $p_{\ell,\kappa}$ be its ordinary L-primitive multiplicity at string position $\ell$ and K weight $\kappa$. Actual Lefschetz injection gives the character identity

$$
\sum_\kappa p_{\ell,\kappa}z^\kappa
=\operatorname{ch}M_{s,2c}[D-\ell](z)
-\operatorname{ch}M_{s,2c}[D-\ell-1](z).
\tag{5}
$$

Consequently (1) computes the signature by evaluating the actual character at $z=i$:

$$
\operatorname{tr}J
=(-1)^{r-1}[t^D]\frac{1-t}{1+t}
\operatorname{ch}M_{s,2c}(t,i).
\tag{6}
$$

The full body character is already proved in [the body decomposition](spin-body-decomposition.md). Through degree D only its first two numerator terms can occur. Since $\chi_{2c}(i)=(-1)^c$, (6) becomes

$$
\begin{aligned}
\operatorname{tr}J
&=(-1)^{r-1}[t^D]
\frac{(-1)^c-(-1)^{s+c+1}t^{s+1}}{(1+t)^3}\\
&=\boxed{(-1)^{r+s}\frac{(s+1)(s+2c)}2.}
\end{aligned}
\tag{7}
$$

Combining (4) and (7), the unordered positive/negative inertia is

$$
\boxed{
\begin{aligned}
n_{\rm large}&=\frac{s+1}{2}\left[(c+1)s+c(c+3)\right],\\
n_{\rm small}&=\frac{c(s+1)(s+c+1)}2.
\end{aligned}}
\tag{8}
$$

The larger sign is $(-1)^{r+s}$. Tensoring with the full fixed $V_{\operatorname{Sp}(E)}(2^a,1^{2c})$ multiplies both numbers by its dimension. No primitive channel has been dropped.

Every $b=0$ channel has definite J on its whole critical source. Every present $b\ge2$ channel has both signs. Thus the indefinite relation of the frozen metric note becomes an ordinary positive-metric selfadjointness statement on each $b=0$ channel after one scalar sign choice, but not by the same argument on $b\ge2$.

## The exact middle complement

At middle physical degree the relative S degree is $D+1=s+c$. Repeating (5)–(7) with (3) gives

$$
\boxed{
\begin{aligned}
n_{\rm large}^{\rm mid}
&=\frac{(s+1)(c+1)(s+c+2)}2,\\
n_{\rm small}^{\rm mid}
&=\frac{c(s+1)(s+c+1)}2.
\end{aligned}}
\tag{9}
$$

Its larger sign is again $(-1)^{r+s}$. Therefore

$$
\boxed{
\dim P_L^n\big|_{M_{s,2c}}=s+1,
\qquad J_{\rm mid}\big|_{P_L^n}=(-1)^{r+s}.}
\tag{10}
$$

Passing from the critical source to the middle adds exactly $s+1$ directions of the existing majority sign and no minority directions. This is a statement about the whole middle primitive multiplicity, not only the previously analyzed two-spin-weight block.

## A channelwise obstruction beyond the global phase test

For every $b=2c\ge4$ and every $s\ge0$, the actual compressed ratios fail to be adjoints up to any nonzero scalar in any positive metric on that single channel. This is stronger than the frozen common-phase obstruction, and follows from the actual boundary commutator.

The maximal K face of $V_{(s+2c,s)}$ has $K=2(s+c)$. Its extreme weights are $(s+2c,-s)$ and $(s,-s-2c)$, and it is one irreducible L-string of spin c. Let v be its source vector at L weight $-1$. It is at string position $c-1\ge1$.

The complete all-channel calculation gives the exact identity

$$
[T_-,T_+]
=M^{-1}(B_+\Pi B_--B_-\Pi B_+),
\qquad \Pi=1-LM^{-1}L.
\tag{10a}
$$

This commutator kills $L\Lambda^{n-4}Z$. Also $B_+v=0$, since it would raise K beyond its global maximum. Therefore

$$
T_+v=0,\qquad T_+T_-v=0.
\tag{10b}
$$

Nevertheless $T_-v\ne0$. The actual Fock commutator $[C_-,B_-]=-H_2$, with $H_2=(\deg-n-K)/2$, gives

$$
\|B_-v\|^2=(s+c+1)\|v\|^2>0,
\tag{10c}
$$

because $C_-v=0$ by the same maximal-K argument. Under the L algebra, the three operators $B_-,R_-,C_+$ are a spin-one tensor, as their actual commutators with $\Lambda_0$ show. Thus $B_-v$ has only L spins $c-1,c,c+1$. For $c\ge2$ these are all positive, so its middle weight-zero vector cannot lie in the L-spin-zero kernel of L. Hence $LB_-v\ne0$, proving $T_-v=M^{-1}LB_-v\ne0$.

We have obtained an actual nonzero vector

$$
\boxed{0\ne T_-v\in\operatorname{im}T_-\cap\ker T_+}
\tag{10d}
$$

in every such channel. If $T_-=\zeta T_+^\dagger$ for a positive metric and $\zeta\ne0$, then $T_+T_-v=0$ would imply $T_+^\dagger v=0$, and hence $T_-v=0$, a contradiction. No assumption that the metric preserves weights or strings is needed.

The conclusion is about a proposed positive adjoint normalization, not the full compound kernel. The vector in (10d) has not been shown to extend through all actual compound corrections. In fact (10a) identifies precisely the primitive boundary that must eventually enter such a continuation; it cannot be omitted merely because the first commuting steps vanish.

## An exact boundary factorization in the full s-zero family

There is a useful complete test on the null-direction annihilator in the entire $s=0$ family. Here $M_{0,2c}=V_{(2c,0)}^{\operatorname{Sp}_4}=\operatorname{Sym}^{2c}\mathbb C^4$, with $2c\le r=h+1$. This notation records the Sp4 parameters $(s,b)$; its actual Sp(E) channel is $(a,b)=(r-2c,2c)$.

Use the standard polynomial realization with two x variables and two z variables. Its actual operators are

$$
B_+=x_1\partial_{z_2},\qquad
B_-=x_2\partial_{z_1},\qquad
L=\tfrac12(x_1\partial_{z_1}+x_2\partial_{z_2}).
\tag{10e}
$$

These are the same Sp4 root operators: their Fock commutators reproduce those in the all-channel note. Physical central weight is x degree minus z degree. Thus the critical source consists of polynomials of bidegree $(c-1,c+1)$, and

$$
\ker B_+
=\{f(x_1,x_2)z_1^{c+1}:f\in\operatorname{Sym}^{c-1}\mathbb C^2\}.
\tag{10f}
$$

This is the whole annihilator, since multiplication by $x_1$ is injective in the polynomial ring. All B products commute. The exact ordinary compound on (10f) is therefore

$$
\boxed{
\Lambda^2\Omega_\lambda
\bigl(f(x)z_1^{c+1}\bigr)
=c(c+1)\left(\Lambda^2 A_\lambda(x)\right)f(x)
\,z_1^{c-1},\qquad
A_\lambda(x)=\tfrac\lambda2 x_1H_0-x_2F.}
\tag{10g}
$$

Here f may have arbitrary coefficients in $\Lambda^2U$. This retains all spin weights and is an exact polynomial factorization, not a leading-order approximation.

For every $\lambda\ne0$, the binary Borel pencil $A_\lambda$ has rank $2h$ at every nonzero x. Its kernel vector is the degree-h homogeneous version of
$\exp(tF)e_0$,
where t is the appropriate nonzero multiple of $x_2/(\lambda x_1)$. Its h+1 nonzero coordinates are a full degree-h Veronese system, and the other h spin coordinates vanish. Consequently its kernel line on $\mathbb P^1$ is $\mathcal O(-h)$, and

$$
U\otimes\mathcal O\big/\mathcal O(-h)
\cong\mathcal O(1)^h\oplus\mathcal O^h.
$$

The pointwise exterior-square kernel, before adding the quadratic presentation shift, is therefore the actual bundle

$$
\boxed{\ker\Lambda^2 A_\lambda
\cong\mathcal O(1-h)^h\oplus\mathcal O(-h)^h.}
\tag{10h}
$$

Indeed the exterior-square kernel is the kernel line wedged with the quotient bundle. This is valid at every point, including the nilpotent endpoint $x_1=0$. The Veronese quotient splitting follows directly from its linear staircase syzygies, as in the conic note.

The allowed body degrees satisfy $c-1<h-1$. Thus (10h) has no section after twisting by $c-1$, and (10g) proves

$$
\boxed{\ker\Lambda^2\Omega_\lambda\cap
\bigl(\Lambda^2U\otimes\ker B_+\bigr)=0
\quad(s=0,\ \lambda\ne0).}
\tag{10i}
$$

This uniformly excludes a permanent compound source confined to the full null-direction annihilator in these large channels. In particular, the commuting-ratio vectors in (10d) cannot yield an exact kernel by remaining in that annihilator. A parameter-dependent source with other body components is not excluded by (10i); the actual higher repairs can leave the subspace (10f).

## The retained spectral criterion

Let $\mathcal A_{s,c}(\lambda)$ be the full normalized quadratic compound on
$\Lambda^2U\otimes M_{s,2c}[D]$,
as specified in the metric note. Its full Schur complement at $\lambda=\infty$ is $\mathcal S_{s,c}(\epsilon)$, $\epsilon=\lambda^{-1}$. Both keep the actual relative axial matrix and all source corrections. On channels other than $0$ and $(1,1)$, the frozen [product-kernel theorem](spin-compound-product-kernel.md) identifies every actual kernel vector with the noncanonical-next intersection.

An identically zero axial eigenbranch in such a channel is therefore equivalent to

$$
\ker_{\mathbb C(\lambda)}\mathcal A_{s,c}(\lambda)\ne0,
\qquad\text{equivalently}\qquad
\ker_{\mathbb C((\epsilon))}\mathcal S_{s,c}(\epsilon)\ne0.
\tag{11}
$$

Equations (1), (8), and (10) give the exact metric and inertia for this criterion, including every L-string. They do not imply either vanishing or a bound for (11). In the definite $b=0$ case, a Hermitian polynomial family can still have a permanent kernel; the actual coefficients must exclude it. In the indefinite case, the next kernel $K=I^\perp$ from the product theorem need not have the definite sign of the middle primitive complement: the actual image I is not identified with $LV\otimes U$ away from the leading coefficient. Neither an independent replacement of I nor an inertia-only transversality assertion is made here.

The remaining target is a coefficient-dependent factorization or spectral argument for (11), or a uniform permanent-channel obstruction, after the already bounded canonical-next kernel has been removed. The [actual next-Tor quotient](spin-compound-next-tor.md) identifies the even-sector obligation with the cokernel of its actual multiplication map $\kappa$ and the radical of its lift-independent connecting form. No rank for either is supplied here. The signature calculation gives a complete interface for that argument but does not yet supply the required quartic full-kernel bound.

No finite physical instance, numerical rank calculation, independent re-review, RESULT edit, or commit was used.
