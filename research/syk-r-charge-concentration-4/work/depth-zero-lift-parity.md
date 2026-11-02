# The actual all-label antisymmetric-lift parity

Date: 2026-11-01. Status: the lift-parity theorem below has a complete uniform derivation, pending independent review. It identifies the actual auxiliary exchange sign on every depth-zero crossed root. It retains the full critical first-factor lift, including every representation boundary. It does not prove nonvanishing of the actual deformation normal or generic all-label injection.

The [entry](../ENTRY.md) was reread in full. The proof combines the [Casimir compression](depth-zero-casimir-compression.md), [complete formal highest family](depth-zero-formal-highest.md), [universal formal crossing](depth-zero-formal-crossing.md), and [actual boundary lift](depth-zero-boundary-lift.md). No finite physical-parameter enumeration or numerical rank calculation is used.

## Statement with the actual critical lift

Let $c\ge2$, $h\ge2c-1$, $n=2h$, and $H=h(h+1)$. The complete depth-zero body channel is $M_{0,2c}$, with critical source and quadratic target

$$
B_-=\operatorname{Sym}^{c+1}E\otimes\operatorname{Sym}^{c-1}U,
\qquad
B_+=\operatorname{Sym}^{c-1}E\otimes\operatorname{Sym}^{c+1}U.
$$

Let $J_c$ be the symmetric compression of the total auxiliary Casimir to magnetic weight $c+1$ and magnetic indices $1,\ldots,c$. Its entries are

$$
(J_c)_{jj}=2H+2j(c+1-j),
$$

$$
(J_c)_{j,j+1}
=\sqrt{[H-j(j+1)][H-(c-j)(c+1-j)]}.
\tag{1}
$$

Write its simple increasing eigenvalues as $\lambda_1<\cdots<\lambda_c$. The reflection $j\mapsto c+1-j$ acts on the $j$th eigenvector by

$$
\varepsilon_j=(-1)^{c-j}.
\tag{2}
$$

The actual crossed polynomial is $\det(tI-J_c)$. If

$$
\lambda_j=T(T+1),\qquad T\in\mathbb Z,\qquad0\le T\le n,
\tag{3}
$$

the crossed radical contains one $R_T$. Its actual critical first-factor lift exists uniquely: for its vector $v$, one solves

$$
\Omega_B X_v=Y_Av,
\qquad
X_v\in R_h\otimes R_h\otimes B_-.
\tag{4}
$$

The first-factor rank theorem gives uniqueness, and the crossed image condition gives existence. Equation (4) lies in the unrestricted two-factor kernel. Since this $R_T$ occurs there once, auxiliary exchange has a definite sign $\sigma_{c,h,T}$ on it.

**Lift-parity theorem.** For every root (3),

$$
\boxed{\sigma_{c,h,T}=-(-1)^T\varepsilon_j.}
\tag{5}
$$

Consequently the actual ordinary second compound retains exactly the roots satisfying

$$
\boxed{\varepsilon_j=(-1)^T.}
\tag{6}
$$

The compression reflection in (2) and the actual source exchange in (5) are different operators. Their relation is proved below through a fixed formal family and its actual boundary lift.

## A positive simple-root path

Introduce the artificial equal scalar shift

$$
\Omega_{A,\zeta}=\Omega_A-\zeta D,
\qquad
\Omega_{B,\zeta}=\Omega_B-\zeta D,
\qquad0\le\zeta\le h-c.
\tag{7}
$$

This is an algebraic device, not an allowed alternating-net deformation. The exact shifted crossing polynomial is the determinant of the symmetric matrix $J_c(\zeta,\zeta)$ with entries

$$
d_j(\zeta)=2H+2(\zeta+j)(\zeta+c+1-j),
$$

$$
b_j(\zeta)
=\sqrt{[H-(\zeta+j)(\zeta+j+1)]
[H-(\zeta+c-j)(\zeta+c+1-j)]}.
\tag{8}
$$

Every $b_j$ is positive throughout the closed interval: its arguments satisfy $\zeta+j,\zeta+c-j\le h-1$. Moreover $d_j>2H$ and $0<b_j<H$, so strict diagonal dominance makes $J_c(\zeta,\zeta)$ positive definite. It is an irreducible Jacobi matrix, hence its ordered eigenvalues

$$
\lambda_1(\zeta)<\cdots<\lambda_c(\zeta)
$$

are positive, simple, and locally real analytic. They define real analytic positive spin parameters

$$
T_j(\zeta)=\frac{-1+\sqrt{1+4\lambda_j(\zeta)}}2.
\tag{9}
$$

Reflection commutes with every matrix on this path, and its sign on the ordered branch remains (2). At the endpoint $\zeta=h-c$, the matrix is the entire total-weight-$n-c+1$ Casimir block, so

$$
\boxed{T_j(h-c)=n-c+j,\qquad1\le j\le c.}
\tag{10}
$$

The nonintegral values in (9) do not label finite-dimensional auxiliary representations. The next step supplies the precise fixed formal spaces in which they are used.

## Fixed formal rank and exact crossing

For $d+q=2c$, the formal-family note constructs a space $\mathcal V_T^{d,q}$ of dimension $(d+1)(q+1)$ for every complex $T$. It consists of highest-covariant expressions with auxiliary Euler degrees $n,n$ and polynomial body degrees $d,q$. In affine spinor coordinates its basis is

$$
\Phi_{ij}^{d,q}
=a_0^nb_0^ne_0^du_0^q
(y-x)^{m-i-j}(z-x)^i(w-x)^j,
\quad
m=n+c-T,
\tag{11}
$$

with $0\le i\le d$, $0\le j\le q$. The common nonintegral power is a formal differential-module generator. The basis remains independent for every $T$, including the endpoint values (10). Every actual polynomial highest vector of these weights embeds in this space.

The literal shifted operator has the exact matrix

$$
\begin{aligned}
\Omega_{A,\zeta}\Phi_{ij}^{d,q}
={}&(d-i)(h-\zeta-j)\Phi_{i,j}^{d-1,q+1}\\
&-i(h+\zeta+d-i+1)\Phi_{i-1,j+1}^{d-1,q+1}\\
&-(m-i-j)(d-i)\Phi_{i,j+1}^{d-1,q+1}.
\end{aligned}
\tag{12}
$$

Grading by $i+j$ makes this matrix block triangular. The explicit nonzero diagonal minors in the formal-family note prove, for every complex $T$ and the whole closed interval in (7),

$$
\Omega_{A,\zeta}:\mathcal V_T^{c+1,c-1}
\hookrightarrow\mathcal V_T^{c,c},
$$

$$
\Omega_{A,\zeta}:\mathcal V_T^{c,c}
\twoheadrightarrow\mathcal V_T^{c-1,c+1}.
\tag{13}
$$

The same holds for $B$. The next kernel is the nonzero line $Y_A^{(\zeta)}w_T$, where $w_T=[AB]^{n-T}a_0^Tb_0^T$. Thus the formal two-factor product has kernel dimension at most one everywhere on the closed interval.

For $0\le\zeta<h-c$, the formal-crossing note constructs a literal algebraic cokernel row $Q_B^{(\zeta)}$. It is the full body Frobenius contraction of the auxiliary-transposed embedding, and has a universal right inverse. The elementary inverse denominators are

$$
(\zeta+r)(\zeta+r+1)-H,\qquad1\le r\le c,
$$

all nonzero in this half-open interval. No denominator depends on $T$. Consequently

$$
\operatorname{im}\Omega_{B,\zeta}
=\ker Q_B^{(\zeta)},
$$

and the universal fused trace gives the exact scalar identity

$$
\boxed{
Q_B^{(\zeta)}Y_A^{(\zeta)}w_T
=(c!)^2\det\!\bigl(T(T+1)I-J_c(\zeta,\zeta)\bigr)w_T.}
\tag{14}
$$

Thus the formal product kernel is one dimensional on every interior branch (9). This is an exact image condition, with the constant nonzero normalization $(c!)^2$; no hypothetical identification of a Gram form is involved.

## The actual endpoint and normalized exchange

At $\zeta=h-c$, the [boundary lift theorem](depth-zero-boundary-lift.md) gives the complete actual polynomial product kernel

$$
\bigoplus_{T=n-c+1}^{n}R_T,
\qquad\tau=-I.
\tag{15}
$$

Its proof uses the constant-rank bundle kernel $\mathcal K=\mathcal O(c-n,-c)$ on $\mathbb P^1\times\mathbb P^1$. The exact tensor-kernel sequence has injection $u\mapsto(u,-u)$, which fixes the antisymmetric sign. After the critical twist, its connecting cohomology is exactly the sum in (15). All source and target relations are retained.

The polynomial highest line in each endpoint constituent embeds nontrivially in (11). By (13), the formal product kernel there has dimension at most one, so it is exactly that line. In particular no additional formal endpoint kernel is available to change the exchange sign.

The product matrix (12) varies analytically along (9). It has a one-dimensional kernel at every point of the closed interval, including the endpoint. Constant rank therefore gives a continuous, locally analytic kernel line along that entire branch.

Define the normalized auxiliary exchange $\tau_0$ by leaving the common factor $(y-x)^m$ in (11) fixed and exchanging the rational variables. Its exact matrix is

$$
\boxed{
\tau_0\Phi_{ij}^{d,q}
=\sum_{r\le i,\ s\le j}
(-1)^{r+s}\binom ir\binom js\Phi_{rs}^{d,q}.}
\tag{16}
$$

It is independent of $T,\zeta$, squares to the identity, exchanges $\Omega_A$ and $\Omega_B$, and commutes with their product. Its eigenvalue on a continuous one-dimensional kernel line is therefore constant.

At physical integral parameters the literal exchange restores the common-factor sign:

$$
\boxed{\tau=(-1)^{n+c-T}\tau_0.}
\tag{17}
$$

On the $j$th endpoint branch, equations (10), (15), and (17) give

$$
\tau_0=-(-1)^{2c-j}=(-1)^{j+1}
=(-1)^{c+1}\varepsilon_j.
\tag{18}
$$

This sign remains unchanged along the formal branch. At an actual root at $\zeta=0$, its unique polynomial critical lift exists by the original crossed image condition and embeds into the same one-dimensional formal kernel. Restoring (17), with $n=2h$ even, gives

$$
\tau=(-1)^{n+c-T}(-1)^{c+1}\varepsilon_j
=-(-1)^T\varepsilon_j,
$$

which proves (5) and (6).

## Complete matched kernel and scope

The resulting full matched ordinary second-compound kernel is exactly

$$
\boxed{
\ker\!\left(\Lambda^2\Omega_*\big|_{M_{0,2c}}\right)
=\bigoplus_{\substack{1\le j\le c,\ T\in\mathbb Z\\
\lambda_j=T(T+1),\ \varepsilon_j=(-1)^T}}R_T.}
\tag{19}
$$

The compression root bound already gives $c+2\le T\le2h-1$ for every displayed summand. There are no additional representation-boundary kernels: every unrestricted product kernel is obtained from the crossed radical through the unique critical lift.

Each complete physical symplectic multiplicity is tensored with the same formula. The result is a whole-channel matched-kernel classification, independent of raw-source coefficient rank.

The matching condition (6) also identifies the surviving roots with zeros of one full Clebsch--Gordan coordinate; the resulting uniform spin gap is recorded separately. The remaining deformation task is to evaluate a nonzero actual self-normal on every surviving constituent. Simple crossed roots and the parity theorem alone do not prove that normal statement. Full eta, incoming images, and the all-$q$, all-$N$ RC problem remain separate obligations.
