# The genuine parameter of the spectral star family

Date: 2026-11-01. Status: the fixed-coordinate auxiliary stabilizer and the stated scalar gauge actions below are derived exactly. They do not classify equivalence under arbitrary simultaneous changes of all three body coordinates.

The [entry](../ENTRY.md) was reread in full. The actual family and its constant-rank theorem are accepted inputs; the latter is not reviewed here. No finite physical-parameter instance, numerical rank, or independent edge replacement is used.

## The normalized family

Let $X$ have basis $e_0,\ldots,e_h$ and $Y$ have basis $u_0,\ldots,u_{h-1}$. Write

$$
L_tu_i=(x+t_i y)e_i+z e_{i+1},
\qquad 0\le i<h,
$$

and put

$$
\Omega_{t,c}=\begin{pmatrix}y\Xi_c&L_t\\-L_t^{\mathsf T}&0\end{pmatrix},
\qquad
\Xi_c=ce_h^{\mathsf T}-e_hc^{\mathsf T},
\qquad
c=\sum_{i=0}^{h-1}c_i e_i.
\tag{1}
$$

Assume every $c_i\ne0$. The proposed witness also takes distinct nonzero $t_i$, but the auxiliary rigidity theorem below does not require their distinctness.

The coefficient matrices of $x$ and $z$ in (1) are independent of $t,c$. Their off-diagonal blocks are the standard shift embeddings

$$
A u_i=e_i,\qquad C u_i=e_{i+1}.
\tag{2}
$$

## The full fixed-coordinate auxiliary gauge

Suppose an arbitrary constant auxiliary congruence $g\in\operatorname{GL}(X\oplus Y)$ satisfies

$$
g^{\mathsf T}\Omega_{t,c}(x,y,z)g
=\Omega_{t',c'}(x,y,z)
\tag{3}
$$

with the same normalized form (1). This permits mixing $X$ and $Y$; it is not restricted in advance to a diagonal gauge.

Since the $x,z$ coefficients agree on both sides, $g$ preserves their Kronecker pencil. Its kernel line at $[x:z]$ is spanned by

$$
p(x,z)=\sum_{i=0}^h(-x)^i z^{h-i}e_i.
$$

These lines span $X$, so $g$ preserves $X$. Moreover, it preserves each line separately. The restriction $g|_X$ is therefore scalar: an irreducible rational normal curve of eigenlines of a linear operator lies in one eigenspace, and the curve spans $X$. Write this scalar as $a\ne0$.

The off-diagonal $x,z$ blocks then determine the restriction on the quotient $Y$. Thus

$$
g=\begin{pmatrix}aI_X&R\\0&a^{-1}I_Y\end{pmatrix}.
\tag{4}
$$

The bottom block of the preserved Kronecker pencil says

$$
A^{\mathsf T}R=R^{\mathsf T}A,
\qquad C^{\mathsf T}R=R^{\mathsf T}C.
$$

In coordinates, these are exactly the Hankel conditions

$$
\boxed{R_{ij}=r_{i+j},\qquad 0\le i\le h,\quad0\le j<h.}
\tag{5}
$$

Indeed, symmetry of the first $h$ rows, together with symmetry after shifting the row index by one, gives $R_{i+1,j}=R_{i,j+1}$ throughout the overlap. Every anti-diagonal is consequently constant, including both boundary rows. Conversely (5) satisfies both required symmetries.

The top $y$ block in (3) becomes $a^2\Xi_c$, so necessarily $c'=a^2c$. Its cross block becomes

$$
A\operatorname{diag}(t_i)+a\Xi_cR.
\tag{6}
$$

For $i<h$, the added entry in row $i$, column $j$ is $ac_i r_{h+j}$. The bottom added row is

$$
-a\sum_{i=0}^{h-1}c_i r_{i+j}.
\tag{7}
$$

Assume now $h\ge2$. For each column $j$, choose $i\ne j$ in $\{0,\ldots,h-1\}$. The required vanishing of that off-diagonal entry, and $c_i\ne0$, force

$$
r_h=r_{h+1}=\cdots=r_{2h-1}=0.
$$

The zero bottom row (7), starting with $j=h-1$ and proceeding downward, then gives $r_{h-1}=r_{h-2}=\cdots=r_0=0$, because $c_0\ne0$. Hence $R=0$.

We have proved the complete fixed-coordinate statement:

$$
\boxed{
h\ge2:\quad
g^{\mathsf T}\Omega_{t,c}g=\Omega_{t',c'}
\iff
t_i'=t_i\text{ for every }i,
\quad c_i'=a^2c_i\text{ for every }i,
\quad g=\operatorname{diag}(aI_X,a^{-1}I_Y).}
\tag{8}
$$

Thus the ordered node parameters are genuine under all constant auxiliary congruences with the body coordinates fixed. The star weights are genuine projective parameters: only their common factor is removable. In particular, neither a permutation of the nodes nor independent normalization of the star edges is an auxiliary gauge of this normalized family.

## The one-column exception

When $h=1$, the off-diagonal argument above is absent. The surviving Hankel matrix is

$$
R=\begin{pmatrix}0\\r_1\end{pmatrix},
$$

and (6) gives

$$
\boxed{t_0'=t_0+ac_0r_1,\qquad c_0'=a^2c_0.}
\tag{9}
$$

There is no bottom skew condition on a one-dimensional $Y$. Thus the single node can be shifted arbitrarily by the actual auxiliary gauge. The rigidity claim (8) must not be extended to $h=1$.

## Scalar coordinate changes and the body torus

For completeness, consider the explicit diagonal coefficient substitution

$$
x\mapsto\alpha x,\qquad y\mapsto\beta y,\qquad z\mapsto\gamma z,
\qquad \alpha\beta\gamma\ne0.
$$

An auxiliary diagonal congruence restores both normalized cross coefficients in (1). Put

$$
r=\frac\alpha\gamma,\qquad
e_i\mapsto a_0r^i e_i,\qquad
u_i\mapsto(\alpha a_0r^i)^{-1}u_i.
$$

The resulting parameters are exactly

$$
\boxed{
t_i'=(\beta/\alpha)t_i,
\qquad c_i'=\kappa r^i c_i,
\qquad \kappa=\beta a_0^2r^h.}
\tag{10}
$$

An arbitrary triple $(\alpha,\beta,\gamma)$ changes the actual relative body geometry. It is not automatically a body-module gauge. In standard null coordinates, where the body quadratic is proportional to $xz-y^2$, a diagonal conformal body symmetry must satisfy

$$
\alpha\gamma=\beta^2.
$$

Then, writing $\lambda=\beta/\alpha$, equation (10) reduces to the genuine diagonal body-torus action

$$
\boxed{t_i'=\lambda t_i,\qquad c_i'=\kappa\lambda^{-2i}c_i.}
\tag{11}
$$

For nonzero $t_0,c_0$, a complete set of parameters for this stated scalar action can be taken as

$$
\frac{t_i}{t_0}\quad(1\le i<h),
\qquad
\frac{c_i}{c_0}t_0^{2i}\quad(1\le i<h).
\tag{12}
$$

Equivalently one may set $t_0=c_0=1$ using (11), while retaining the remaining values in (12). This normalization does not make the surviving columns or edge operators independent.

A simultaneous affine shift of all $t_i$ can be written formally as the coefficient shear $x\mapsto x+\delta y$. That shear does not preserve the body quadratic with $y,z$ fixed, and (8) shows that it is not a fixed-coordinate auxiliary gauge for $h\ge2$. It therefore cannot be discarded on either of those grounds. No claim about a more general combined coordinate transformation is needed here.

## Consequence for operator parameters

The nodes in (8), or their ratios after (11), are genuine family parameters. This does not imply algebraic independence of their body-evaluated inverse operators. Every $f_i=x+t_i y$ is obtained from the same two actual body multipliers, and the graded resolvent identities retain that correlation. Parameter freedom and independent matrix-entry freedom are different statements; only the former is established here.
