# The cycle as an exact bipartite pairing extension

Date: 2026-11-01. Status: the rectangular-rank theorem, exact reduced pairing, and cross-kernel parameterization below have complete derivations, pending independent review. They apply in arbitrary relative body position with an invertible $t^2$ action. The remaining mixed pairing is not proved injective, and no raw-kernel dimension bound or RC conclusion follows yet.

The [entry](../ENTRY.md) was reread in full. This is a second exact model of the actual [cycle net](cycle-compound-transfer.md), preserving its complete body quotient. The [root-position obstruction](auxiliary-edge-gauge.md) remains in force; it is not extended to a generic relative $\operatorname{GL}_3$ recombination. No physical parameter enumeration or matrix rank certificate is used.

## The actual three-block structure

Let $q=2h+1$, and write the auxiliary space as $X\oplus Y$, with

$$
X=\operatorname{Sym}^h\mathbb C^2,\qquad
Y=\operatorname{Sym}^{h-1}\mathbb C^2.
$$

The cycle with its lone $v$ edge removed is the ordinary Kronecker pencil

$$
L=t z_0+u z_1:Y\longrightarrow X,
$$

where the right side denotes binary polynomial multiplication. The removed edge lies entirely in $\Lambda^2X^*$ and joins the two endpoint monomials. Denote its fixed rank-two alternating matrix by $\Xi$. Up to fixed signs and auxiliary basis choices, the full actual family is

$$
\Omega_\epsilon=
\begin{pmatrix}
\epsilon v\Xi&L\\
-L^{\mathsf T}&0
\end{pmatrix}.
\tag{1}
$$

Let $\mathcal B$ be the full critical body source, let $\mathcal B_+$ be its degree-two target, and put $b=\dim\mathcal B=\dim\mathcal B_+$. Assume that $t^2:\mathcal B\to\mathcal B_+$ is an isomorphism. The actual body Frobenius pairing identifies $\mathcal B_+$ with $\mathcal B^*$; all transposes below use that pairing and fixed auxiliary pairings.

Split the complete compound source into

$$
\mathcal A=\Lambda^2X\otimes\mathcal B,
\qquad
\mathcal E=X\otimes Y\otimes\mathcal B,
\qquad
\mathcal F=\Lambda^2Y\otimes\mathcal B.
$$

The ordinary compound of (1) is exactly

$$
\boxed{
K_\epsilon=
\begin{pmatrix}
\epsilon^2 P&\epsilon H&D^*\\
\epsilon H^*&B&0\\
D&0&0
\end{pmatrix}.}
\tag{2}
$$

Here $D$ is the actual quadratic map from $\Lambda^2X\otimes\mathcal B$ to $\Lambda^2Y^*\otimes\mathcal B_+$, $B$ is the actual cross map, $P$ comes from $v^2\Lambda^2\Xi$, and $H$ is the mixed $v\Xi,L$ term. The signs of the cross term are fixed by expanding the ordinary exterior square; absorbing one fixed nonzero sign in $B$ has no effect on its kernel. Formula (2) records the complete positions and powers of $\epsilon$, not an arbitrary block perturbation. In particular no term involving $\Lambda^2Y$ depends on $\epsilon$.

## The rectangular map is always surjective

The transpose $D^*$ is the actual body-evaluated exterior square of binary multiplication:

$$
\Lambda^2L:\Lambda^2Y\otimes\mathcal B
\longrightarrow\Lambda^2X\otimes\mathcal B_+.
$$

Identify an auxiliary exterior-square vector with an alternating polynomial in two binary vectors $z,w$. The map then multiplies that polynomial coefficientwise by

$$
(t z_0+u z_1)(t w_0+u w_1).
\tag{3}
$$

For generic numerical values of $z,w$, multiplication by (3) is an isomorphism on the actual body source and target. Its determinant is a polynomial in $z,w$ that is nonzero at $z=w=(1,0)$, where (3) is $t^2$. Thus if an alternating polynomial source is killed by (3), it vanishes at every point of a dense open set and is identically zero. The fact that an alternating source itself vanishes on the diagonal causes no issue: the nonzero determinant at that point proves a nonempty open of invertible body maps, and the source vanishes on that whole open.

This proves

$$
\boxed{D^*\text{ is injective},\qquad D\text{ is surjective}.}
\tag{4}
$$

In particular, with $\mathcal K=\ker D$,

$$
\boxed{\dim\mathcal K
=b\left[\binom{h+1}{2}-\binom h2\right]=hb.}
\tag{5}
$$

The proof uses the full body map and applies to every complete channel with an invertible $t^2$ action. It requires no depth bound and no assumption that normalized quadratic multipliers commute.

## The complete residual pairing

Choose a vector-space complement $\mathcal A=\mathcal K\oplus\mathcal A_1$ such that $D|_{\mathcal A_1}$ is an isomorphism onto $\mathcal F^*$. The paired block on $\mathcal A_1\oplus\mathcal F$ in (2) is invertible for every $\epsilon$. Its inverse has zero $\mathcal A_1^*\to\mathcal A_1$ block. Since the remaining source couples to this pair only through $\mathcal A_1$, its Schur correction is exactly zero.

Consequently the whole kernel is isomorphic to the kernel of the following actual restricted pairing on $\mathcal K\oplus\mathcal E$:

$$
\boxed{
\mathcal R_\epsilon=
\begin{pmatrix}
\epsilon^2 P_0&\epsilon H_0\\
\epsilon H_0^*&B
\end{pmatrix},
\qquad
P_0=P|_{\mathcal K\times\mathcal K},\quad
H_0=H|_{\mathcal K\times\mathcal E}.}
\tag{6}
$$

An explicit lift retains every source correction. The bottom row of (2) first makes the $\mathcal A$ component lie in $\mathcal K$. The cross row is the second row of (6). The remaining top component in $\mathcal A_1^*$ uniquely determines the $\mathcal F$ source through $(D|_{\mathcal A_1})^*$; the top component in $\mathcal K^*$ is the first row of (6). This construction is exact for parameter-dependent and ramified sources as well.

For $\epsilon\ne0$, the diagonal congruence $\operatorname{diag}(\epsilon I_{\mathcal K},I_{\mathcal E})$ identifies (6) with the one fixed pairing

$$
\boxed{
\mathcal R_1=
\begin{pmatrix}P_0&H_0\\H_0^*&B\end{pmatrix}.}
\tag{7}
$$

Thus this edge parameter introduces no uncomputed higher correction. Up to the nonzero determinant of the paired $D$ block, the determinant of the full compound is $\epsilon^{2hb}\det\mathcal R_1$. This agrees with the exact edge-gauge weight from the cycle theorem.

If $B$ were invertible, the remaining condition would be the single exact pairing $P_0-H_0B^{-1}H_0^*$ on $\mathcal K$. The next two sections show why that inversion cannot be assumed for the actual body modules under consideration.

## The cross kernel is a polynomial graph problem

Write

$$
A=(t^2)^{-1}tu,\qquad X=(t^2)^{-1}u^2
$$

for the actual normalized body operators. Use the Fischer auxiliary pairing so that the transpose of binary multiplication is its constant-coefficient derivative. A cross source is a body-valued polynomial $f(z,w)$ of bidegree $(h,h-1)$. After the harmless common normalization, its exact kernel equation is

$$
\boxed{
\bigl[(w_0I+w_1A)\partial_{z_0}
+(w_0A+w_1X)\partial_{z_1}\bigr]f(z,w)=0.}
\tag{8}
$$

The first coefficient is invertible over $\mathbb C(w_0,w_1)$, since its determinant is $w_0^b$ at $w_1=0$. Define the degree-zero rational operator

$$
T(w)=(w_0I+w_1A)^{-1}(w_0A+w_1X).
\tag{9}
$$

Solving the homogeneous transport equation in $z$ gives exactly

$$
\boxed{
f(z,w)=(z_1I-z_0T(w))^h c(w),}
\tag{10}
$$

where $c(w)=f(0,1;w)$ has degree $h-1$. Formula (10) is a polynomial source if and only if

$$
\boxed{c(w),T(w)c(w),\ldots,T(w)^h c(w)
\text{ are all polynomial of degree }h-1.}
\tag{11}
$$

Indeed the coefficients of the distinct $z_0^kz_1^{h-k}$ terms are the nonzero binomial factors times $T(w)^kc(w)$. This is an exact parameterization of $\ker B$; its polynomial condition cannot be replaced by a condition only on a fixed leading vector.

The primitive defect appears explicitly in

$$
T(w)=A+w_1(w_0I+w_1A)^{-1}(X-A^2).
\tag{12}
$$

The order of these operators is part of the formula. No assertion that $A$ and $X$ commute is needed.

## A retained cross kernel in every label-two channel

Let $\ell=u-\lambda t$, and suppose a critical body vector $a$ is literally killed by $\ell$. Then actual commutative multiplication before normalization gives

$$
Aa=\lambda a,\qquad Xa=\lambda^2a.
$$

It follows from (9) that $T(w)a=\lambda a$. Therefore every binary polynomial $g(w)$ of degree $h-1$ supplies the nonzero cross-kernel source

$$
f(z,w)=(z_1-\lambda z_0)^h g(w)a.
\tag{13}
$$

For a generic two-plane $\langle t,u\rangle$ in the ternary body space, its intersection with the null conic consists of two distinct lines $\ell_\pm=u-\lambda_\pm t$. On $M_{s,2}$ at critical degree $s$, the complete null-window theorem gives

$$
\dim\operatorname{Ann}_{\ell_\pm}(M_{s,2})_s=s+1.
$$

The dimension also follows directly from the complete label-two presentation. The first relations are the coefficients of $(x+2\tau y+\tau^2z)^{s+1}(e+\tau f)^2$. Setting $x=0$ gives $\tau^{s+1}(2y+\tau z)^{s+1}(e+\tau f)^2$. Precisely its first $s+1$ relation coefficients vanish, while the remaining $s+4$ coefficients are nonzero of distinct weights. Thus exactly $s+1$ independent first relations are divisible by $x$; division gives the entire degree-$s$ $x$ annihilator, since the source has no relation in that degree. Equivariance gives the same count for every null $\ell$.

These two annihilator spaces have zero intersection by the actual [two-plane annihilator gap](body-middle-two-plane.md). The families (13) consequently give the uniform lower bound

$$
\boxed{\dim\ker B\ge2h(s+1).}
\tag{14}
$$

Thus even in generic relative body position, the cross block cannot simply be inverted. This is an obstruction to that particular elimination, not a kernel of the full compound: its source may be detected by the mixed block $H_0$ in (7). A full cycle witness or a useful kernel bound must control that mixed pairing together with the remaining $\mathcal K$ source.

## The exact remaining condition

The complete cycle kernel is now the kernel of the explicit pairing (7), whose first component has dimension exactly $hb$ and whose cross component has the polynomial description (10)--(11). Neither component is replaced by an abstract generic space. The uniform rectangular rank (4) closes one prior obligation; the retained subspace (14) prevents an invalid inversion of the other block.

A proof that $H_0$ and $P_0$ control this actual cross kernel would advance the relative cycle route. For a coarse eta bound, an upper bound on the whole kernel of (7) could also suffice without proving full injection on every channel. No such bound is supplied here, and the incoming quotient, eta action, higher compounds, and all-dimension RC problem remain separate.
