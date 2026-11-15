# Exact scalar one-site vector compression

Date: 2026-11-15. Status: the complete scalar next-kernel recurrence and explicit vector-compression coefficient below have uniform derivations, pending independent review. They retain the actual scalar apolar body and its full one-site kernel. They do not establish nondegeneracy after restriction to the antisymmetric compound source or settle RC.

The [entry](../ENTRY.md) was read in full. The actual scalar body is the positive quadratic apolar algebra used in [the scalar Lefschetz comparison](scalar-lefschetz-limit.md). The [positive-label normal reduction](positive-depth-ward-normal.md) identifies the vector-compression target; the scalar body has $2\mathbf J_{\rm body}\cdot\mathbf x=0$ directly. The Markdown style skill is applied. No finite parameter enumeration or numerical rank certificate is used.

## Actual scalar middle metric and kernel equation

Fix integers $h\ge s\ge1$, let $U=R_h$, and put

$$
Q=x_1^2+x_2^2+x_3^2,\qquad
A_s=\mathbb C[x_1,x_2,x_3]/\operatorname{Ann}(Q^s).
$$

The complete critical and middle body spaces are $S_{s-1}$ and $S_s$, respectively. The target $(A_s)_{s+1}$ is dual to $S_{s-1}$. The actual matched first factor, up to one fixed nonzero scalar, is $\Omega=\mathbf J_h\cdot\mathbf x$. Its middle kernel is

$$
N=\ker[\Omega:U\otimes(A_s)_s\longrightarrow U\otimes(A_s)_{s+1}].
\tag{1}
$$

The scalar Frobenius pairing on the middle has the exact spherical moment form

$$
(fg)(\partial)Q^s\big|_0
=(2s+1)!\int_{S^2}f(n)g(n)\,d\sigma(n),
\tag{2}
$$

where the sphere measure has total mass one. This follows from the Gaussian identity in the cited scalar note and the radial moment $\mathbb E|\xi|^{2s}=(2s+1)!!$. We normalize the middle form by dividing by $(2s+1)!$, so it is precisely the sphere bilinear form. Its Hermitian version is positive. All integer-spin spaces and the kernel embeddings can be taken over their compact real forms, so the same real contraction coefficients are computed by that Hermitian version and by the actual algebraic transpose. All coefficients below refer to this one common normalization; the unnormalized apolar form multiplies them by $(2s+1)!$.

Restricting homogeneous polynomials to the sphere identifies

$$
S_s\simeq R_s\oplus R_{s-2}\oplus\cdots,
\qquad
S_{s-1}\simeq R_{s-1}\oplus R_{s-3}\oplus\cdots,
\tag{3}
$$

with different body harmonic degrees orthogonal for (2). By the exact adjoint relation to the critical first factor, (1) is the kernel of

$$
\boxed{\operatorname{pr}_{S_{s-1}}
(\mathbf J_h\cdot n):U\otimes S_s\longrightarrow U\otimes S_{s-1}.}
\tag{4}
$$

Thus all lower harmonic conditions, rather than just the highest component of a polynomial, are imposed. Equivalently, $\Omega Y$ is a pure harmonic polynomial of degree $s+1$, which is exactly the degree-$s+1$ apolar relation.

## Exact angular Jacobi matrix

Fix total spin $j$ for one auxiliary slot and the body. In the coupled basis $|(h,L)jM\rangle$, the scalar operator $V=\mathbf J_h\cdot n$ connects only $L$ to $L\pm1$. Its diagonal is zero by parity. Phases can make the adjacent coefficients positive; write

$$
V|L\rangle=t_L|L-1\rangle+t_{L+1}|L+1\rangle,
$$

$$
\boxed{t_L^2=C_L(h,j):=
\frac{[(h+j+1)^2-L^2][L^2-(h-j)^2]}
{4(4L^2-1)}.}
\tag{5}
$$

The boundary coefficients vanish at $L=|h-j|$ and $L=h+j+1$.

One way to fix (5) without a reduced-matrix-element convention is to identify its entire angular matrix with a standard coupled-spin matrix. At the north pole,

$$
Y_{L\mu}(e_z)=\sqrt{2L+1}\,\delta_{\mu0}
$$

in the sphere normalization. Clebsch–Gordan permutation symmetry gives

$$
\sqrt{2L+1}\,
\langle hM;L0\mid jM\rangle
=(-1)^{h-M}\sqrt{2j+1}\,
\langle hM;j,-M\mid L0\rangle,
\tag{6}
$$

up to a common phase independent of $L$. At the north pole $V$ is multiplication by $M$ on the auxiliary spin component. The coefficients on the right of (6) are the orthogonal change from product magnetic weights $(M,-M)$ to total spin $L$, in the magnetic-zero part of $R_h\otimes R_j$. Therefore $V$ has exactly the matrix of $J_{h,z}$ on that coupled-spin space.

The vector selection rule, the identity $\mathbf J_h^2=h(h+1)$, and the diagonal Landé projection determine the squared adjacent reduced weight there as

$$
\frac{[(h+j+1)^2-L^2][L^2-(h-j)^2]}{4L}.
$$

Indeed its neighboring weights satisfy the same trace recurrence derived in [the one-site vector calculation](depth-zero-one-site-vector.md), with lower boundary zero. Writing $H=h(h+1)$ and $J=j(j+1)$, its diagonal trace is $(2L+1)[L(L+1)+H-J]^2/[4L(L+1)]$ for $L>0$, and the sum of the diagonal and two neighboring traces is $(2L+1)H$. When the lower boundary is $L=0$, the diagonal trace is zero and its first adjacent trace is $H$, retaining that boundary separately. The magnetic-zero vector coupling multiplies the displayed adjacent weight by $L/[(2L-1)(2L+1)]$, giving exactly (5). This establishes the operator and its normalization throughout the complete angular range.

## Complete next-kernel embedding

For the total spin $j=h+s-2a$, $0\le a\le s$, put

$$
L_0=|h-j|=|s-2a|,\qquad
K=\min(a,s-a).
$$

The actual source harmonics are $L=s,s-2,\ldots,L_0$. Normalize its unique kernel vector by setting the top $L=s$ coefficient equal to one. Equations (4)–(5) then give the complete recurrence

$$
\boxed{y_s=1,\qquad
y_{L-2}=-\frac{t_L}{t_{L-1}}y_L
\quad(L=s,s-2,\ldots,L_0+2).}
\tag{7}
$$

Every displayed divisor is nonzero. The coefficients give an actual equivariant embedding $Y_j:R_j\hookrightarrow R_h\otimes S_s$, not merely its representation label. Its squared harmonic weights are

$$
\boxed{w_k=|y_{s-2k}|^2
=\prod_{r=0}^{k-1}
\frac{C_{s-2r}(h,j)}{C_{s-2r-1}(h,j)},
\qquad0\le k\le K,\quad w_0=1.}
\tag{8}
$$

All weights are strictly positive. Its scalar Gram coefficient is $\Gamma_j=\sum_{k=0}^K w_k$.

This exhausts (1). For a spin $j$ whose minimum allowed $L$ has the same parity as $s$, the source has one more angular summand than the target, and (7) determines its one-dimensional kernel multiplicity. If the parity is opposite, the angular map has equal source and target multiplicities and a nonzero bidiagonal determinant from (5). Therefore

$$
\boxed{N\cong\bigoplus_{a=0}^s R_{h+s-2a}.}
\tag{9}
$$

The endpoint $j=0$ occurs only at $h=s$, $a=s$. It has the single body harmonic $L=h$, and its vector compression is zero by equivariance. It is retained as an actual one-site kernel constituent; nothing here removes its possible coupling to the compound source.

There is also a direct ordinary-polynomial realization. Let $P_h(x)$ be the normalized harmonic Pfaffian vector of the matched spin net, and let $\Phi_s(f)=f(\partial)Q^s$ be the complete scalar middle catalecticant. Then

$$
F\longmapsto\Phi_s^{-1}P_h(\partial)F
\quad\text{identifies}\quad
S_{h+s}/Q^{s+1}S_{h-s-2}\ \xrightarrow{\sim}\ N.
\tag{9a}
$$

The negative-degree polynomial space is zero. The accepted matched Pfaffian ideal is $\operatorname{Ann}(Q^{h-1})$. Its degree-$(h+s)$ inverse system is $Q^{s+1}S_{h-s-2}$, so this is exactly the kernel of $P_h(\partial)$ on $S_{h+s}$. The polynomial Pfaffian identity gives $\Omega(\partial)P_h(\partial)F=0$, which is the actual dual first-factor equation. The quotient dimension is $(2h+1)(s+1)$, agreeing with (9), so no kernel component is omitted.

The inverse in (9a) is explicit on every harmonic component. For $L=s-2k$,

$$
\boxed{\Phi_s(Q^kH_L)
=2^s s!\,\frac{(s+\tfrac12)_{\underline k}}{k!}\,Q^kH_L.}
\tag{9b}
$$

This follows from $H_L(\partial)Q^s=2^L s_{\underline L}Q^{s-L}H_L$ and $\Delta(Q^rH_L)=4r(r+L+\tfrac12)Q^{r-1}H_L$. All scalar factors in (9b) are positive. The parameter spin $j=h+s-2a$ is represented by $F=Q^aH_j$ modulo (9a). Its top body harmonic is nonzero by (7), so rescaling it gives exactly the normalization used in (8).

## Boundary evaluation of the vector coefficient

Let $j>0$, $H=h(h+1)$, and $J=j(j+1)$. Write the actual vector compression, with transpose taken using (2) and the fixed invariant parameter form, as

$$
Y_j^tJ_{h,i}Y_j=\gamma_j J_i^{(j)}.
\tag{10}
$$

The angular Landé projection gives the exact weighted expression

$$
\gamma_j
=\frac1{2J}\sum_{k=0}^K
w_k\left[J+H-(s-2k)(s-2k+1)\right].
\tag{11}
$$

There is a complete boundary telescope for this sum. In the dual coupled-spin realization from (6), put $Z=J_{h,z}$ and let $\mathcal L^2$ denote the total Casimir of $R_h\otimes R_j$. On the magnetic-zero space, $J_{j,z}=-Z$. The elementary commutator is

$$
\boxed{[Z,[Z,\mathcal L^2]]=
\mathcal L^2-H-J+2Z^2.}
\tag{12}
$$

For clarity, $\mathcal L^2=H+J+2\mathbf J_h\cdot\mathbf J_j$; the double commutator keeps exactly its transverse $x,y$ products, while the magnetic-zero identity replaces its $z$ product by $-Z^2$.

View the kernel vector $y$ in (7) as a vector in the entire coupled-spin space, with all $L>s$ coefficients zero. Its internal equations cancel every lower output, so its only exit is

$$
Zy=t_{s+1}|s+1\rangle.
\tag{13}
$$

The top coefficient is one by normalization. Taking the expectation of (12) and evaluating the two sides using (13) gives

$$
\begin{aligned}
\langle y,\mathcal L^2y\rangle-(H+J)\Gamma_j+2C_{s+1}
&=2\langle Z^2y,\mathcal L^2y\rangle
-2\langle Zy,\mathcal L^2Zy\rangle\\
&=-4(s+1)C_{s+1}.
\end{aligned}
$$

Thus the complete weighted sum satisfies

$$
\boxed{
(H+J)\Gamma_j-
\sum_{k=0}^K(s-2k)(s-2k+1)w_k
=2(2s+3)C_{s+1}.}
\tag{14}
$$

Substitution into (11) proves the promised closed formula

$$
\boxed{\gamma_j
=\frac{(2s+3)C_{s+1}(h,j)}{j(j+1)}
=\frac{[(h+j+1)^2-(s+1)^2]
[(s+1)^2-(h-j)^2]}
{4(2s+1)j(j+1)}.}
\tag{15}
$$

Equivalently, for $j=h+s-2a>0$,

$$
\boxed{\gamma_a=
\frac{(h-a)(h+s-a+1)(2a+1)(2s-2a+1)}
{(2s+1)(h+s-2a)(h+s-2a+1)}>0.}
\tag{16}
$$

Every factor is positive in the stated nontrivial parameter-spin range. The formula refers to the actual top-harmonic normalization (7); normalizing the whole embedding to have Gram one replaces $\gamma_a$ by $\gamma_a/\Gamma_j$.

For that Gram-one normalization, the positive weights in (11) also give

$$
\frac{\gamma_a}{\Gamma_j}
\ge\frac12+\frac{h(h+1)-s(s+1)}{2j(j+1)}
\ge\frac12.
\tag{17}
$$

This positivity is a theorem for the actual scalar middle metric. It is not transferred to positive body labels, whose middle pairing has different signs and embedding data.

## Exact remaining compound restriction

Tensor the next kernel with the external auxiliary spin $R_h$, and fix total spin $T$. The ambient self-normal multiplicity form has one entry for every admissible $j=h+s-2a$:

$$
\frac{\gamma_a}{2}
\left[T(T+1)+j(j+1)-h(h+1)\right].
\tag{18}
$$

All $\gamma_a$ with $j>0$ are now explicit and positive. However, the bracket in (18) can have different signs, and the $j=0$ constituent has zero vector contribution. Moreover the actual antisymmetric compound kernel maps into a correlated crossed-image subspace of this parameter multiplicity space. Positivity of the one-site coefficients alone does not make the restriction in (18) nondegenerate, and it does not remove couplings between different total spins.

The completed result is the exact actual scalar embedding (7)–(9) and the evaluated one-site coefficient (15)–(16). The next target is the actual antisymmetric image restriction of (18), with its zero-spin and joint-normal cases retained. The invariant scalar body $s=h+1$, where the critical first factor has its canonical kernel, is outside the present statement.
