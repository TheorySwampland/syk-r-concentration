# A formal highest-covariant family for the depth-zero lift

Date: 2026-11-01. Status: the fixed finite-dimensional family, exact first-factor matrix, uniform injection and surjection, and normalized exchange action below have complete algebraic derivations. They allow a total-spin parameter to vary without pretending that finite-dimensional spin representations vary continuously. The subsequent [formal crossing identity](depth-zero-formal-crossing.md) and [actual lift-parity theorem](depth-zero-lift-parity.md) complete the continuation described at the end.

The [entry](../ENTRY.md) was read in full. The shifted operator is the actual polynomial operator from [depth-zero-shifted-first-factor.md](depth-zero-shifted-first-factor.md), with an artificial scalar shift. No numerical rank calculation or finite physical-parameter enumeration is used.

## The fixed formal space

Write the auxiliary rows as $A=(a_0,a_1)$ and $B=(b_0,b_1)$, the old body row as $E=(e_0,e_1)$, and the new one as $U=(u_0,u_1)$. Let

$$
n=2h,\qquad d+q=2c,\qquad m=n+c-T,
$$

where $T$ is now an arbitrary complex parameter. On the chart where the first coordinates are nonzero, put

$$
x=\frac{a_1}{a_0},\qquad
y=\frac{b_1}{b_0},\qquad
z=\frac{e_1}{e_0},\qquad
w=\frac{u_1}{u_0}.
$$

Treat $(y-x)^m$ as a formal rank-one differential-module generator, with its usual logarithmic derivative. Define

$$
\boxed{
\Phi_{ij}^{d,q}
=a_0^n b_0^n e_0^d u_0^q
(y-x)^{m-i-j}(z-x)^i(w-x)^j,
\quad
0\le i\le d,\quad0\le j\le q.}
\tag{1}
$$

All expressions are polynomial in the body rows. They have auxiliary Euler degrees $n,n$, body degrees $d,q$, total weight $T$, and are killed by the total raising operator: in affine coordinates that operator is $\partial_x+\partial_y+\partial_z+\partial_w$.

Equivalently, with $R=[AB]$,

$$
\Phi_{ij}^{d,q}
=R^{m-i-j}[AE]^i[AU]^j
a_0^{T-c}b_0^{T-c+i+j}e_0^{d-i}u_0^{q-j}.
\tag{2}
$$

The powers in the auxiliary coordinates may be formal or negative; no finite-dimensional auxiliary representation is asserted at nonintegral $T$. Let $\mathcal V_T^{d,q}$ be the span of (1). Restriction to $A=(1,0)$ gives the independent monomials

$$
\boxed{
\left.\Phi_{ij}^{d,q}\right|_{A=(1,0)}
=b_0^{n-k}b_1^k e_0^{d-i}e_1^i u_0^{q-j}u_1^j,
\qquad k=m-i-j.}
\tag{3}
$$

Thus $\dim\mathcal V_T^{d,q}=(d+1)(q+1)$ for every formal $T$. The total-highest equation reconstructs the omitted $A$ coordinate from this restriction. In particular every actual polynomial highest vector of the specified weights embeds into this space at integral physical parameters, including representation boundaries.

## The exact shifted first-factor matrix

Put

$$
D=U\cdot\partial_E,\qquad
\Delta_{AE}=\partial_{a_0}\partial_{e_1}
-\partial_{a_1}\partial_{e_0},\qquad p_A=[UA],
$$

and write the scalar shift as $\zeta$. The exact map is

$$
\Omega_{A,\zeta}=(h-\zeta)D+p_A\Delta_{AE}.
\tag{4}
$$

On the chart $A=(1,0)$, total-highest covariance gives

$$
\partial_{a_1}
=-b_0\partial_{b_1}-e_0\partial_{e_1}
-u_0\partial_{u_1},
\qquad
a_0\partial_{a_0}=n.
$$

The highest-covariance substitution must be made before differentiating the old row: if $E_{\rm rest}=b_0\partial_{b_1}+e_0\partial_{e_1}+u_0\partial_{u_1}$ and $F$ is highest, then $E_A\partial_{e_0}F=-\partial_{e_0}(E_{\rm rest}F)=-E_{\rm rest}\partial_{e_0}F-\partial_{e_1}F$. This extra derivative gives the $+1$ in the second coefficient below. Substitution into the literal first-factor formula gives

$$
\begin{aligned}
\Omega_{A,\zeta}={}&
(h-\zeta)u_0\partial_{e_0}
-(h+\zeta+1)u_1\partial_{e_1}
-u_1b_0\partial_{b_1}\partial_{e_0}\\
&-u_1e_0\partial_{e_1}\partial_{e_0}
-u_0u_1\partial_{u_1}\partial_{e_0}.
\end{aligned}
\tag{5}
$$

Applying (5) to (3) proves the complete three-band identity

$$
\boxed{
\begin{aligned}
\Omega_{A,\zeta}\Phi_{ij}^{d,q}
={}&(d-i)(h-\zeta-j)\Phi_{i,j}^{d-1,q+1}\\
&-i(h+\zeta+d-i+1)\Phi_{i-1,j+1}^{d-1,q+1}\\
&-(m-i-j)(d-i)\Phi_{i,j+1}^{d-1,q+1}.
\end{aligned}}
\tag{6}
$$

An absent target index has zero coefficient and is omitted. Formula (6) is valid for arbitrary complex $T$. No denominator or normalization depends on $T$.

## Uniform critical injection

Assume $c\ge2$, $h\ge2c-1$, and $0\le\zeta\le h-c$. For the critical map take $(d,q)=(c+1,c-1)$ and grade the grid by $\ell=i+j$. The first two bands in (6) preserve $\ell$; the third raises it by one.

For $\ell<c$, the source and target diagonal blocks have indices $i=0,\ldots,\ell$. The first band is a nonzero triangular diagonal, because

$$
d-i>0,\qquad h-\zeta-j\ge c-j>0.
$$

For $\ell=c$, the source indices are $i=1,\ldots,c$, and the target indices are $i=0,\ldots,c$. Choose target indices $0,\ldots,c-1$ and use the second band.

For $\ell>c$, the source interval is $i=\ell-c+1,\ldots,c+1$, and the target interval is $i=\ell-c,\ldots,c$. The second band is a nonzero square triangular diagonal. Its coefficient never vanishes since $i\ge1$ and

$$
h+\zeta+c+2-i\ge h+\zeta+1>0.
$$

Every diagonal block is therefore injective. Taking the lowest nonzero $\ell$ of a putative kernel vector proves injection of the full filtered matrix:

$$
\boxed{
\Omega_{A,\zeta}:
\mathcal V_T^{c+1,c-1}\hookrightarrow
\mathcal V_T^{c,c}
\quad\text{for every complex }T.}
\tag{7}
$$

This proof also chooses a nonzero maximal minor whose determinant is independent of $T$: retain the indicated diagonal-block rows and use the block-triangular determinant.

## Uniform next surjection

For the next map take $(d,q)=(c,c)$. If $\ell<c$, use the first-band square diagonal block. If $\ell=c$, use source indices $i=1,\ldots,c$ and the second band onto target indices $0,\ldots,c-1$. If $\ell>c$, the second-band square block maps the full source interval onto the full target interval.

Every selected coefficient is nonzero in the same range. Solving successively by increasing $\ell$ proves

$$
\boxed{
\Omega_{A,\zeta}:
\mathcal V_T^{c,c}\twoheadrightarrow
\mathcal V_T^{c-1,c+1}
\quad\text{for every complex }T.}
\tag{8}
$$

The kernel has dimension $(c+1)^2-c(c+2)=1$. The shifted product embedding $Y_c^{(\zeta)}$ supplies its actual generator when applied to the formal auxiliary highest vector

$$
w_T=[AB]^{n-T}a_0^Tb_0^T.
$$

This generator never vanishes: at $U=(1,0)$ its coefficient of $e_0^c$ is $F_A^cw_T$, whose leading $a_0^n$ term has the nonzero coefficient $n_{\underline c}$.

## The normalized auxiliary exchange

An ordinary analytic continuation of a nonintegral power through $R\mapsto-R$ would introduce a branch choice. Instead define an algebraic normalized exchange $\tau_0$ by keeping the common formal factor $(y-x)^m$ fixed and exchanging the rational auxiliary variables. The binomial expansion gives its exact matrix:

$$
\boxed{
\tau_0\Phi_{ij}^{d,q}
=\sum_{\substack{0\le r\le i\\0\le s\le j}}
(-1)^{r+s}\binom ir\binom js\,\Phi_{rs}^{d,q}.}
\tag{9}
$$

The substitution is the reflection
$(z-x)/(y-x)\mapsto1-(z-x)/(y-x)$ and similarly for the $U$ variable, so $\tau_0^2=1$. Its matrix is independent of $h,T,\zeta$. It exchanges the two first factors:

$$
\tau_0\Omega_{A,\zeta}
=\Omega_{B,\zeta}\tau_0,
$$

with the appropriate source and target versions of (9). Consequently (7) and (8) hold equally for the $B$ first factor, and the two-factor product commutes with $\tau_0$.

At physical integral parameters, ordinary exchange has the extra sign of the common factor:

$$
\boxed{\tau=(-1)^m\tau_0,\qquad m=n+c-T.}
\tag{10}
$$

This sign is necessary when relating a formal kernel line to actual auxiliary antisymmetry.

## The completed crossing step

Equations (7) and (8) give complete first-factor ranks on a fixed formal space for all complex $T$. They do not alone evaluate the scalar obstruction for the next $A$-kernel line to lie in the critical $B$ image.

If that scalar obstruction is identified with the shifted compression polynomial, up to a nowhere-zero factor on a chosen root branch, the normalized exchange sign on its simple kernel line is locally constant. At the fusion anchor $\zeta=h-c$, the shifted compression is the full total-weight-$2h-c+1$ Casimir. Its ordered root spins are

$$
T_j=2h-c+j,\qquad1\le j\le c.
$$

If the actual boundary kernel has exchange sign $-1$, equation (10) gives normalized sign $(-1)^{j+1}$. The compression reflection sign is $\varepsilon_j=(-1)^{c-j}$, so this normalized sign is $(-1)^{c+1}\varepsilon_j$. Restoring (10) at an actual matched root would yield

$$
\tau=-(-1)^T\varepsilon_j.
$$

The last paragraph states the precise continuation mechanism. Its scalar-obstruction premise is now proved in [depth-zero-formal-crossing.md](depth-zero-formal-crossing.md), with a universal right inverse and constant nonzero normalization. The actual boundary sign is proved in [depth-zero-boundary-lift.md](depth-zero-boundary-lift.md). Together they give the complete theorem in [depth-zero-lift-parity.md](depth-zero-lift-parity.md); the finite-dimensional spin labels themselves have not been varied continuously.
