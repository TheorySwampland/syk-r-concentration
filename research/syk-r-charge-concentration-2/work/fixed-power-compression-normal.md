# Fixed-power normal of the compression

Date: 2026-10-27. Author: Lacia research team. Status: fixed-middle-form identities and a specialization theorem with explicit rank loss, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

The [upper triangular middle-form result](affine-tail-conormal-rank-profile.md#upper-triangular-middle-form) cannot be specialized to $H=X^p$ by assuming its maximal-rank open contains that point. This note gives two ways to retain an actual statement there. A parabolic change-of-basis orbit gives a bivector constraint on the entire fixed-$X$ compression kernel and covector kernel. Strict-upper degeneration gives a stronger product constraint on subspaces of those kernels, with their codimension equal to the possible rank increase.

## Setup

Use

$$
q=2p+5,\qquad k=2p+1,\qquad N=6p+12=2n,
\qquad n=3p+6,\qquad H_0=X^p,
\tag{1}
$$

with $p\ge1$ and a fixed Lagrangian splitting $W=V\oplus Y$. Let

$$
F_j=(V)^{k-j}\cap\Lambda^kW,
\qquad
d_\eta(c)=H_0^{-1}(\eta c),
\qquad
B_\eta(a,c)=\int_W(\eta a)d_\eta(c).
\tag{2}
$$

Fix $0\le r\le p-1$, set

$$
I=\left\lfloor\frac{q+r}{2}\right\rfloor+1,
\qquad
\mathcal T_I=\bigoplus_{i\ge I}
\Lambda^iV\otimes\Lambda^{q-i}Y,
\qquad
r+s+4<I,
\tag{3}
$$

and write $\eta=b+\gamma$, where $b$ has coefficient indices below $I$ and $\gamma\in\mathcal T_I$. The fixed block is

$$
Q_{0,b}=B_\eta|_{F_s\times F_r}:F_r\longrightarrow F_s^*.
\tag{4}
$$

Choose $b$ in its maximal-rank open and put

$$
K_R=\ker Q_{0,b},\qquad
K_L=\ker Q_{0,b}^{\mathsf T},\qquad
m_0=\operatorname{rank}Q_{0,b}.
\tag{5}
$$

The actual mixed-product identity proved in the [compression conormal note](affine-tail-conormal-rank-profile.md#covector-kernel-at-the-fixed-middle-form) is

$$
a\,d_\eta(c)+c\,d_\eta(a)=0
\qquad(a\in K_L,\ c\in K_R),
\tag{6}
$$

for every tail $\gamma$. This statement already holds at the fixed $H_0$ and is the starting point below.

## Fixed bivector constraint

Hard Lefschetz makes

$$
X^{n-2}:\Lambda^2W\longrightarrow\Lambda^{N-2}W
$$

an isomorphism. Define the actual reduced bivector

$$
\Omega_\eta(a,c)
=(X^{n-2})^{-1}\!\left(X^{p-1}d_\eta(a)d_\eta(c)\right)
\in\Lambda^2W.
\tag{7}
$$

**Theorem.** At the fixed $H_0=X^p$, for the whole compression kernel and covector kernel in (5),

$$
\boxed{\Omega_\eta(K_L,K_R)\subseteq\Lambda^2V.}
\tag{8}
$$

Equivalently,

$$
X^{p-1}d_\eta(a)d_\eta(c)
\in\det V\otimes\Lambda^{n-2}Y.
\tag{9}
$$

This holds for every tail $\gamma$, without a genericity assumption on an enlarged middle-form family.

Let $D\in\mathfrak{gl}(W)$ act by the induced degree-zero derivation on the exterior algebra. Change all data by $g=1+tD+O(t^2)$. Covariance gives

$$
B_{gH_0,g\eta}(ga,gc)=\det(g)B_{H_0,\eta}(a,c).
$$

Differentiate at a kernel/covector-kernel pair. The right side is zero. The coefficient derivative vanishes by (6), while the inverse derivative supplies the middle-form term. Consequently

$$
\boxed{
p\int_W(DX)X^{p-1}d_\eta(a)d_\eta(c)
=B_\eta(Da,c)+B_\eta(a,Dc).
}
\tag{10}
$$

If $D$ preserves $V$, it preserves both flags, so the right side vanishes. The bivectors $DX$ from these derivations span

$$
\Lambda^2V\oplus(V\otimes Y).
\tag{11}
$$

Indeed, the diagonal blocks of $D$ give all cross bivectors, and the block $Y\to V$ gives all bivectors in $\Lambda^2V$. Under the perfect pairing
$(u,v)\mapsto\int_WuX^{n-2}v$, the annihilator of (11) is exactly $\Lambda^2V$. Equation (10) therefore proves (8).

There is also an exact rank interpretation. The parabolic group preserving $V$ preserves both source flags and the coefficient tail. Its orbit of $X$ consists of the nondegenerate bivectors with no $\Lambda^2Y$ component. Transport by this group makes the generic compression rank for $H=(gX)^p$ equal to $m_0$. Thus (8) uses a rank-preserving actual orbit through $X^p$, rather than a possibly larger-rank upper-middle-form family.

## Boundary and coefficient dependence

Formula (10) identifies the obstruction to replacing (8) by zero. Write $a_s,c_r$ for the highest $Y$-degree components of $a,c$, and let $D_-:V\to Y$ be the lower block of $D$. Modulo the original flags, the only source derivatives that remain are

$$
Da\bmod F_s=D_-a_s,
\qquad
Dc\bmod F_r=D_-c_r.
\tag{12}
$$

Hence the right side of (10) depends only on these two boundary components. In particular,

$$
\boxed{
a\in K_L\cap F_{s-1},\quad c\in K_R\cap F_{r-1}
\quad\Longrightarrow\quad
X^{p-1}d_\eta(a)d_\eta(c)=0.
}
\tag{13}
$$

Here the assertion applies when the displayed interior flags exist. Every linear derivation then keeps $Da,Dc$ in the original flags; since all $DX\in\Lambda^2W$ occur, (10) and exterior duality prove (13). No factorization of $a$ or $c$ is assumed.

The bivector in (7) is also invariant under the exact coefficient gauge $\eta\mapsto\eta+H_0\tau$, $\tau\in\Lambda^5W$, on these kernel pairs. Indeed $d(a)$ changes to $d(a)+\tau a$, and

$$
(d(a)+\tau a)(d(c)+\tau c)-d(a)d(c)
=\tau\bigl(c\,d(a)+a\,d(c)\bigr)=0
\tag{14}
$$

by (6). The quadratic $\tau$ term vanishes because $\tau$ is odd.

Its tail dependence is especially small. A term involving source layers $h\le r$, $\ell\le s$ and coefficient indices $i,j$ can contribute to the $V$-degree-$v$ part of (7) only when

$$
v=i+j-h-\ell-3\in\{0,1,2\}.
\tag{15}
$$

Therefore $\Omega_\eta|_{K_L\times K_R}$ is independent of the whole tail when $I>r+s+5$. At the tight boundary $I=r+s+5$, its only possible tail contribution is the actual polarization between $b_0$ and $\gamma_I$, evaluated on $a_s,c_r$. It lies in $\Lambda^2V$. Both products

$$
d_{b_0}(a_s)d_{\gamma_I}(c_r)
\quad\text{and}\quad
d_{\gamma_I}(a_s)d_{b_0}(c_r)
\tag{16}
$$

must be retained before applying (7). All later tail blocks and the pure quadratic tail term vanish in this bivector. This describes a concrete remaining boundary invariant, rather than asserting that it vanishes.

For comparison, on the full source $\Lambda^kW$ there is no boundary term. The full general linear group preserves that source, and its orbit of nondegenerate $X$ preserves the generic coefficient rank. Thus, for every fixed symplectic $X$ and generic full $\eta$, the full secondary radical $K$ satisfies

$$
\boxed{X^{p-1}d_\eta(K)d_\eta(K)=0.}
\tag{17}
$$

This recovers the power-tangent identity in [secondary-kernel-incidence.md](secondary-kernel-incidence.md#generic-radical-product-identity), with its fixed-$X$ quantifier made explicit. For $p>1$, it does not imply the stronger full-middle-form condition $d_\eta(K)^2=0$.

## Specialization with a rank increase

Now keep the balanced middle component equal to $H_0$, and vary only

$$
\mathcal U=
\bigoplus_{j=p+1}^{2p}\Lambda^jV\otimes\Lambda^{2p-j}Y,
\qquad H=H_0+U,\quad U\in\mathcal U.
\tag{18}
$$

Every such $H$ is a middle isomorphism: $H_0^{-1}U$ strictly raises $V$-degree, and its inverse Neumann series is finite. The same fixed compression (3)--(4) applies to this whole family.

Let $m_+$ be its generic compression rank, allowing both $U$ and the lower coefficient $b$ to vary, and put

$$
\Delta=m_+-m_0\ge0,
\qquad
\mathcal I_+=(V)^{2p+6}\cap\Lambda^{4p+12}W.
\tag{19}
$$

**Specialization theorem.** For generic $b$ at the fixed $H_0$, there exist subspaces

$$
K_R'\subseteq K_R,\qquad K_L'\subseteq K_L,
\qquad
\operatorname{codim}_{K_R}K_R'
=\operatorname{codim}_{K_L}K_L'=\Delta,
\tag{20}
$$

such that, simultaneously for every tail $\gamma$,

$$
\boxed{d_{b+\gamma}(K_L')d_{b+\gamma}(K_R')\subseteq\mathcal I_+.}
\tag{21}
$$

In particular, if $m_+=m_0$, this product constraint holds for the entire fixed-$X$ kernels. No equality of those ranks is assumed.

First choose $b$ generically so that $Q_{0,b}$ has rank $m_0$ and the generic $U$-fiber has rank $m_+$. This is possible by the nonvanishing minors defining the two ranks. At a maximal-rank point of the enlarged family, differentiation in all $\Phi\in\mathcal U$ gives

$$
\int_W\Phi\,d_{H,\eta}(a)d_{H,\eta}(c)=0
\quad(a\in\ker Q_{H,b}^{\mathsf T},\ c\in\ker Q_{H,b}).
\tag{22}
$$

The strict-upper directions test exactly the product components of $V$-degree $p+6,\ldots,2p+5$. Their common annihilator is $\mathcal I_+$. This threshold is one degree lower than the ideal obtained when the balanced component of $H$ also varies; the missing balanced variation is not silently restored.

Choose a general line $H(t)=H_0+tU_*$ through this family. For general nonzero $t$, its rank is $m_+$. The right and left kernels have Grassmannian limits as $t\to0$, of dimensions $\dim F_r-m_+$ and $\dim F_s-m_+$. The limiting subspaces lie in the two kernels at $t=0$, giving (20).

The inverse $H(t)^{-1}$ is regular at zero. Lifting vectors of the limiting subspaces to regular kernel sections and passing to the limit in (22) therefore proves (21). The kernels do not depend on $\gamma$, and the product condition holds for every $\gamma$ before the limit, so the same limiting subspaces work for all tails.

Together with (8), this also says that the $V$-degree-$(2p+6)$ component of each product in (21) is killed by $X^{p-1}$. The stronger claim that this component itself vanishes is not made.

## Rank certificate for the deformation

The possible rank increase has an intrinsic certificate at the fixed middle form. For $\Phi\in\mathcal U$, define the bilinear matrix

$$
C_\Phi:K_R\longrightarrow K_L^*,
\qquad
C_\Phi(a,c)=\int_W\Phi\,d_{b+\gamma}(a)d_{b+\gamma}(c).
\tag{23}
$$

It is independent of the tail. The degree argument for the fixed compression puts every tail-dependent product in $\mathcal I_+$.

**Proposition.** Every member of the actual linear matrix space $\{C_\Phi:\Phi\in\mathcal U\}$ satisfies

$$
\boxed{\operatorname{rank}C_\Phi\le\Delta.}
\tag{24}
$$

Split off an invertible rank-$m_0$ block of $Q_{0,b}$ and take the Schur complement of $Q_{H_0+t\Phi,b}$ on its kernel and covector kernel. Its constant term is zero, and the inverse derivative gives

$$
S_\Phi(t)=-tC_\Phi+O(t^2).
\tag{25}
$$

A nonzero $\rho$-minor of $C_\Phi$ supplies a nonzero leading $t^\rho$ coefficient of the corresponding Schur minor. Thus the generic rank along this line is at least $m_0+\rho$, while it is at most $m_+$. This proves (24). Both the Schur correction and the source-kernel restriction are included in this argument.

Moreover, the same subspaces from (20) satisfy

$$
C_\Phi(K_L',K_R')=0\qquad\text{for every }\Phi\in\mathcal U.
\tag{26}
$$

Thus the product tensor at $X^p$ has a simultaneous compression of the stated size, as well as the individual matrix-rank bound.

For example, if $\Delta=1$, either a hyperplane in $K_R$ pairs to zero under every $C_\Phi$ with all of $K_L$, or a hyperplane in $K_L$ pairs to zero with all of $K_R$. This is the elementary classification of a linear space of matrices of rank at most one: two rank-one tensors with independent left and independent right factors would have a rank-two sum. Hence all nonzero members have a common left factor or a common right factor. In the first alternative there is a hyperplane $K_R^0$ with

$$
d(K_L)d(K_R^0)\subseteq\mathcal I_+,
\tag{27}
$$

and in the other alternative the corresponding statement holds with a hyperplane $K_L^0$. This is a constraint on kernel subspaces, not an assumption that their exterior forms share linear factors.

## Scope

The bivector constraint (8), its boundary formula (10)--(13), and the coefficient dependence (14)--(16) hold on the whole maximal-rank compression kernel and covector kernel at the fixed $H=X^p$.

The product constraint (21) also holds there, but generally only on subspaces with the explicit codimension loss $\Delta$. Equation (24) provides an actual fixed-$X$ lower certificate for that loss. No assertion that $\Delta=0$, no unrestricted vanishing of the remaining bivector, and no full thick-source exclusion is established.
