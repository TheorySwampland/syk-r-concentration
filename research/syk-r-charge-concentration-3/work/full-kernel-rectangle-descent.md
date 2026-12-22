# Descent of a full polynomial kernel to the rectangle

Date: 2026-10-28. Status: the symmetrization, finite initial-form descent, exact rectangle-membership test, and converse polynomial lift below are proved; independent review pending. Neither the width test nor the stronger identities $\Theta_h(Q)=0$ are proved for an arbitrary full kernel.

There are two separate bridges. An arbitrary nonzero full polynomial kernel produces a nonzero kernel of the exact finite Grassmannian dual map. Reaching the original rectangle requires an additional width condition. Once a rectangle kernel is obtained, its origin in a full polynomial kernel supplies no extra condition by itself: every rectangle kernel already has such a polynomial lift. In particular parameter multiplication does not automatically turn $\Theta_h(Q)\in I_{n+1}$ into $\Theta_h(Q)=0$.

## Full matrix and degree convention

Put $p=n+1\ge2$, $N=3p-1$, and

$$
R=\mathbb C[a_1,\ldots,a_N],\qquad
S=R^{S_N}=\mathbb C[e_1,\ldots,e_N],\qquad
\mathfrak m=(e_1,\ldots,e_N).
$$

Use $V=P_p(T_N)$, $W=(T_N)_{p-1}$, and the subset coefficient pairing. Define

$$
h(a)=\pi_p\left(\sum_i a_i z_i\right)^p,\qquad
M(a)=\star\circ M_{h(a)}:V\longrightarrow W,
$$

$$
A(a)=M(a)^t:W\longrightarrow V,
\qquad
A(a)\beta=\pi_p\star(h(a)\beta).
\tag{1}
$$

Both matrices have parameter degree $p$. The full kernel condition is $M(a)k(a)=0$ with $k(a)\in R\otimes V$, with no initial equivariance assumed. This is equivalent to the original product condition $h(a)k(a)=0$.

Write

$$
D_\Delta=\binom N2,\qquad
D_t=p(2p-1),\qquad
D_s=2p(p-1)=D_t-p.
\tag{2}
$$

These are respectively the full Vandermonde degree and the two Grassmannian top degrees. They are different from the coefficient degree $n$ of a descended binary source.

## Nonzero equivariantization is available

A nonzero polynomial kernel has a nonzero homogeneous component, since $M$ is homogeneous. Let its degree be $\rho_0$.

There is a scalar polynomial $f$ such that

$$
k^{\mathrm{cov}}=\operatorname{Reyn}_{S_N}(f k)
$$

is a nonzero homogeneous covariant kernel. One can choose a homogeneous $f$ of degree at most $D_\Delta$, giving

$$
\rho_0\le\deg k^{\mathrm{cov}}\le\rho_0+D_\Delta.
\tag{3}
$$

To prove nonvanishing, choose a distinct-site point $a^0$ at which $k(a^0)\ne0$. Its $S_N$ orbit is free. Polynomial interpolation on that orbit chooses $f$ which isolates the identity term of the Reynolds sum at $a^0$. The standard Artin basis of the free $S$-module $R$ has maximum degree $D_\Delta$, and its specialization spans this orbit's coordinate algebra, so $f$ may be chosen in that bounded-degree span. At least one homogeneous component of $f$ still has nonzero Reynolds image. Equivariance of the actual matrix makes every term a kernel vector.

This is a symbolic finite-group interpolation argument; no physical parameter instances are enumerated.

There is a limitation after this step. If $k$ is already covariant, then

$$
\boxed{\operatorname{Reyn}(f k)=\operatorname{Reyn}(f)\,k.}
\tag{4}
$$

Thus scalar multiplication followed by ordinary Reynolds averaging adds only symmetric-invariant scalar multiples of that particular covariant. It does not become multiplication by a selected-subset polynomial.

## Exact finite initial-form descent

Use the fixed covariant bases of [gaudin-covariant-shift.md](gaudin-covariant-shift.md):

$$
A F_W=F_VK.
\tag{5}
$$

The $i$th column of $F_W$ has parameter degree $d_i$, and that of $F_V$ has degree $p+d_i$. Both evaluation matrices are invertible on the distinct-site locus. In these bases $K$ has polynomial entries in $S$, and

$$
K\bmod\mathfrak m=\bigoplus_{t=0}^{D_s}K_t.
\tag{6}
$$

Let $k$ now be a nonzero homogeneous covariant full kernel of degree $\rho$. Define the actual vector of polynomial pairings

$$
\boxed{\xi=F_V^t k\in S^{\dim V}.}
\tag{7}
$$

It is nonzero, because $F_V$ is invertible where the sites are distinct. Transposing (5) gives

$$
F_W^tM=K^tF_V^t,\qquad K^t\xi=0.
\tag{8}
$$

In particular no Fock adjoint is being substituted for finite Poincaré duality here; (8) is a literal coefficient-matrix transpose.

Let $\delta$ be the least $\mathfrak m$-adic order among the components of $\xi$. This is ordinary ideal order, counting the number of invariant factors, while the parameter weight of $e_j$ remains $j$. The nonzero initial vector

$$
\operatorname{in}_{\mathfrak m}\xi
\in(\mathfrak m^\delta/\mathfrak m^{\delta+1})
\otimes\mathbb C^{\dim V}
$$

satisfies $(K\bmod\mathfrak m)^t\operatorname{in}_{\mathfrak m}\xi=0$. Expand it in monomials $e^\alpha$ with $\sum_j\alpha_j=\delta$. Every nonzero coefficient vector $u_\alpha$ is in the kernel of the transposed constant block of degree

$$
\boxed{t=\sum_{j=1}^{N}j\alpha_j-\rho-p.}
\tag{9}
$$

Indeed $\xi_i$ has parameter degree $\rho+p+d_i$, so a fixed $e^\alpha$ can occur only for $d_i=t$. Thus $K_t^tu_\alpha=0$.

The exact finite trace dictionary now supplies a unique nonzero class

$$
P_\alpha\in\mathcal K_d
=\ker\!\left(\mathcal D_p:\mathcal G_p^d
\longrightarrow\mathcal G_{p-1}^{d-p}\right),
\qquad d=D_s-t.
\tag{10}
$$

It is defined by

$$
\int_p\Phi_p(v_i)\,P_\alpha=(u_\alpha)_i
\tag{11}
$$

for the degree-$(p+t)$ primitive target basis $v_i$. Perfect Poincaré duality between the primitive quotient and $\ker\mathcal D_p$ proves existence and uniqueness. By the actual signed adjunction,

$$
\int_p\Phi_p(\overline A_h\beta_F)P_\alpha
=(-1)^p\int_{p-1}F\,\mathfrak B_pP_\alpha.
$$

The left side vanishes by $K_t^tu_\alpha=0$, so finite Poincaré duality on the right proves

$$
\boxed{0\ne P_\alpha\in\ker\mathcal D_p\cap\ker\mathfrak B_p.}
\tag{12}
$$

This uses the full remainder operator of [gaudin-alternant-pairing.md](gaudin-alternant-pairing.md), with no width truncation. A full polynomial kernel therefore always yields a genuine finite joint kernel. Direct reduction of $k$ modulo positive invariants is not needed and might be zero.

## When the finite class is a rectangle source

Let

$$
\mathscr P_p=
\mathbb C[X_1,\ldots,X_p]^{S_p}_{\deg_{X_i}\le n}.
$$

The unique Schur representative of a class in $\mathcal G_p$ has labels in $((2p-1)^p)$. It belongs to $\mathscr P_p$ exactly when

$$
\boxed{\text{every coefficient of }s_\lambda
\text{ with }\lambda_1>n\text{ is zero}.}
\tag{13}
$$

This is an explicit coefficient criterion for each $P_\alpha$ in (12), or for a linear combination of the initial coefficient vectors in a fixed grade. It is not implied merely by nonzero finite descent.

If a nonzero class in (12) passes (13), the exact rectangle reduction gives

$$
\mathfrak B_pP=C_p\Psi_pP,\qquad
C_p=\frac{p!p}{2p-1}.
$$

The polynomial $\Psi_pP$ has separate degree at most $p+1=n+2$, while the full output Grassmannian basis has width $2p$. This bounded space injects into $\mathcal G_{p-1}$. Therefore finite vanishing is ordinary polynomial vanishing:

$$
\boxed{P\in\mathscr P_p,\quad\mathfrak B_pP=0
\quad\Longrightarrow\quad\Psi_pP=0.}
\tag{14}
$$

There is a useful sufficient degree condition: the accepted finite-test theorem gives
$\mathcal K_d=\mathscr P_p^d$ for $0\le d\le p$. A nonzero initial class in that range automatically passes (13). No such conclusion holds from that theorem for arbitrary deficits; already at $d=p+1$ the full finite test space has an additional direction.

A rectangle source has root degree at most $pn=n(n+1)$, whereas (10) can have degree up to $D_s=2pn$. Symmetric-invariant scalar multiplication of a covariant kernel shifts the invariant coefficient weight and the parameter degree together; it does not by itself lower this finite root degree.

## Direct Vandermonde criterion on a full kernel

There is also a criterion before any finite descent. Work over $L=\mathbb C(a_1,\ldots,a_N)$ and put

$$
F_a(t)=\prod_{i=1}^{N}(t-a_i),\qquad
r_I=\frac{\Delta(a_I)^2}{\prod_{i\in I}F_a'(a_i)}
\quad(|I|=p).
$$

Use the orientation $\Delta(a_I)=\prod_{i<j,\ i,j\in I}(a_j-a_i)$ with indices in increasing order. For a full vector $k=\sum_I k_Iz_I$, form

$$
w=\sum_{|I|=p}w_I\,e_I,\qquad
w_I=\frac{\Delta(a_I)}{r_I}k_I,
\tag{15}
$$

as an alternating $p$-tensor on $L^N$. Set

$$
H=\operatorname{span}_L\{(a_i^j)_{i=1}^{N}:0\le j\le2p-2\}.
$$

The source vector $k$ belongs to the rational rectangle span
$R_p[L\otimes\mathscr P_p]$ exactly when

$$
\boxed{w\in\bigwedge^p H.}
\tag{16}
$$

To prove this, multiply a Schur evaluation column by its subset Vandermonde:

$$
\Delta(a_I)s_\lambda(a_I)
=\det\bigl(a_i^{\lambda_j+p-j}\bigr)_{i\in I,\,1\le j\le p},
$$

up to the one fixed reversal of exponent-column order. The labels $\lambda\subseteq(n^p)$ correspond precisely to the $p$-element exponent sets inside $\{0,\ldots,2p-2\}$. These are the coordinates of $\bigwedge^pH$, proving (16).

The annihilator of $H$ has the explicit basis

$$
\ell_s=\left(\frac{a_i^s}{F_a'(a_i)}\right)_{i=1}^{N},
\qquad 0\le s\le p-1.
$$

The Lagrange identity $\sum_i a_i^m/F_a'(a_i)=0$ for $m\le N-2$ shows that each annihilates $H$. Their independence is an ordinary Vandermonde fact, and their number is the codimension $N-(2p-1)=p$. Thus the completely explicit width test is

$$
\boxed{\iota_{\ell_s}w=0\qquad(0\le s\le p-1).}
\tag{17}
$$

Here contraction uses the standard exterior signs on $e_I$. These equations are additional to the actual full row equation; no implication from that row equation to (17) is proved here.

The tensor $w$ is polynomial when $k$ is polynomial. In fact, if
$C_I=\prod_{i\in I,j\notin I}(a_i-a_j)$, then

$$
r_I=\frac{(-1)^{\binom p2}}{C_I},
\qquad
w_I=(-1)^{\binom p2}\Delta(a_I)C_Ik_I.
\tag{18}
$$

Scalar multiplication cannot repair a failure of (16): the rectangle span is an $L$-subspace, so $fk$ belongs to it for nonzero $f\in L$ if and only if $k$ does.

## Positive implication when the width test passes

The pinned [exact rectangle action theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-rectangle-operator.md) says, with exactly the sign in (18),

$$
\boxed{
M R_p[P]=-C_pR_{p-1}[\Psi_pP],
\qquad P\in\mathscr P_p.}
\tag{19}
$$

Both $R_p$ on the source rectangle and the output evaluation map on width $p+1$ are injective at every distinct-site configuration. Hence they remain injective over $L$, and (19) extends $L$-linearly.

It follows that a nonzero full kernel satisfying (17) has a unique nonzero rectangle coordinate vector $P(a;X)\in L\otimes\mathscr P_p$ with

$$
\Psi_pP(a;X)=0
\quad\text{in }L\otimes\mathbb C[Y]^{S_{p-1}}.
$$

Since $\Psi_p$ has constant coefficients, clearing parameter denominators and extracting any nonzero parameter coefficient gives

$$
\boxed{0\ne P_0(X)\in\mathscr P_p,\qquad\Psi_pP_0=0.}
\tag{20}
$$

No assumption that the original kernel had parameter-independent rectangle coordinates is needed.

The parameter grading is explicit. If $k$ has degree $\rho$ and
$P(a;X)=\sum_\lambda u_\lambda(a)s_\lambda(X)$, then

$$
\deg_a u_\lambda=\rho+D_t-|\lambda|.
\tag{21}
$$

A common homogeneous denominator $b(a)$ makes the coefficient of $a^\beta$ a homogeneous rectangle source of root degree
$d=\rho+D_t+\deg b-|\beta|$.
For example a Vandermonde minor on any fixed $2p-1$ sites clears the coordinates obtained by inverting the exterior-power Vandermonde matrix: its inverse entries have that common denominator by complementary-minor identities. Equations (18) and (21) show that no separate-width claim is being inferred from the parameter degree.

## Coefficient descent and the \(\Theta\) boundary

A symmetric rectangle polynomial $P_0$ is uniquely represented by a homogeneous coefficient polynomial

$$
Q(g_0,\ldots,g_p),\qquad \deg_{\mathrm{coeff}}Q=n,
$$

such that, on the monic chart,

$$
P_0(X)=Q\!\left(\operatorname{coeff}\prod_{i=1}^{p}(t-X_i)\right).
\tag{22}
$$

Indeed products of at most $n$ elementary symmetric functions have separate root degree at most $n$ and form the coefficient-coordinate basis of this rectangle; homogenizing their ordinary coefficient degree with $g_0$ gives (22). If $P_0$ has root degree $d$, then $Q$ has weight $d$ under $\operatorname{wt}(g_j)=j$.

At this step introduce independent binary coefficient variables
$\eta_0,\ldots,\eta_n$, unrelated to the ambient site parameters $a_i$.
Put $R_{\mathrm{bin}}=\mathbb C[\eta_0,\ldots,\eta_n]$ and
$S_{\mathrm{bin}}=\mathbb C[B_0,\ldots,B_{2n}]$.
The accepted square-coordinate isomorphism is
$\alpha_n:(S_{\mathrm{bin}})_n\to(R_{\mathrm{bin}})_{2n}$.
For $F(t)=\sum_{i=0}^{n}\eta_it^{n-i}$, write

$$
Q((t-x)F(t))=\sum_{r=0}^{n}f_r(\eta)x^r,\qquad
c_r(\eta)=\frac{(-1)^rf_r(\eta)}{\binom{2n}{r}}.
$$

The $\mathscr P_p$ kernel condition is exactly
$\mathcal B_nQ=\sum_r b_rc_r=0$. The canonical square lift therefore gives

$$
\boxed{
\Theta_h(Q)=\sum_{r=0}^{n}B_r\alpha_n^{-1}(h c_r)
\in I_{n+1}
\qquad(h\in(R_{\mathrm{bin}})_n).}
\tag{23}
$$

This is ideal membership, not polynomial zero. The exact further criterion for all $\Theta_h(Q)$ to vanish is the vanishing of their full normal responses. With the notation of [paired-normal-operator.md, equation (7)](paired-normal-operator.md), it is

$$
h(F)\sum_{r=0}^{n}c_r(F)A_{t^j,r}(Y)
+\sum_{r=0}^{n}b_r(F)\mathcal N_{t^j}(hc_r)(Y)=0
\tag{24}
$$

for $0\le j<n$ and every degree-$n$ monomial $h$ in the binary coefficients. By linearity those monomials suffice. The accepted square-locus theorem proves that (23) together with (24) is equivalent to $\Theta_h(Q)=0$ for every $h$: tangent derivatives already vanish, and degree-$n$ equations of the square locus are absent.

No full-kernel descent above proves (24). Its second term contains derivatives of the canonical inverse square-coordinate lift. Scalar site-parameter multiplication and its derivatives do not supply those independent normal directions without a further transport identity.

## Every rectangle kernel already has a full polynomial lift

The converse is particularly important for the proposed bridge. Let
$0\ne P_0\in\mathscr P_p$ satisfy $\Psi_pP_0=0$. Put
$\Delta_{\mathrm{all}}(a)=\prod_{i<j}(a_j-a_i)$. Every cross product $C_I$ in (18) divides this Vandermonde up to sign. Therefore

$$
\boxed{
k_{P_0}(a)=\Delta_{\mathrm{all}}(a)R_p[P_0](a)
}
\tag{25}
$$

is a nonzero polynomial primitive vector. Equation (19) gives $M k_{P_0}=0$. If a covariant rather than a sign-covariant vector is desired, use $\Delta_{\mathrm{all}}^2R_p[P_0]$ instead. For a root-homogeneous source of degree $d$, the two parameter degrees are respectively

$$
D_\Delta+d-D_t,\qquad 2D_\Delta+d-D_t.
\tag{26}
$$

Thus every ordinary rectangle kernel already originates from a genuine full polynomial kernel, with all polynomial multiples still in that full kernel. Such origin does not by itself distinguish a stronger subclass of rectangle kernels satisfying (24).

In particular, asserting that full polynomial origin forces all $\Theta_h(Q)=0$ would require the independent statement

$$
\ker\Psi_p\subseteq\bigcap_{h\in(R_{\mathrm{bin}})_n}\ker\Theta_h.
\tag{27}
$$

The converse construction (25) shows why (27) cannot be obtained merely by pointing to scalar multiplication in the full kernel.

## Remaining implication

The proved bridge is constructive:
a full polynomial kernel can be equivariantized, its invariant-adic initial pairing yields a nonzero finite joint kernel, and an explicit Schur-width or Vandermonde-contraction test yields a nonzero descended rectangle source. The direct contractions (17) are the exact additional width obligation.

After that descent, the actual row gives (23). Obtaining every zero identity $\Theta_h(Q)=0$ still requires the normal transport (24). The full multiplier's row equation has not been shown to imply either the general width test or those normal equations. The source detector for an already vanishing $\Theta$ family is a separate task and is not assumed here.

The complementary [full-kernel jet note](full-kernel-normal-jet.md) retains the site-parameter Leibniz and gauge terms and supplies an unrestricted width-$(2p-1)$ interpolant. Those formulas do not silently replace the width-$n$ criterion (17).

No full determinant nonvanishing, complete rectangle injection, or RC conclusion follows from this note.
