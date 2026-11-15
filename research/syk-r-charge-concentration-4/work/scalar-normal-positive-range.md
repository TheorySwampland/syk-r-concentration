# A definite scalar self-normal above an explicit spin threshold

Date: 2026-11-15. Status: the positive middle metric, uniform self-normal criterion, and zero-spin-parameter exclusion below have complete derivations, pending independent review. They retain the complete scalar body and the actual compound-kernel image. They do not prove invertibility of a full joint spin-two normal or generic injection at every scalar depth.

The [entry](../ENTRY.md) was read in full. The actual scalar body is the apolar algebra used in [the scalar Lefschetz comparison](scalar-lefschetz-limit.md). The exact one-site constants are evaluated in [the scalar vector theorem](scalar-one-site-vector.md). The [general normal reduction](positive-depth-ward-normal.md) supplies its covariance identity; at scalar body label the repair vanishes literally, as shown below. No finite parameter enumeration or numerical rank certificate is used.

## The actual positive middle metric

Let $h\ge2$ and $1\le s\le h$. Put $U=R_h$ and

$$
A_s=\mathbb C[x_1,x_2,x_3]/\operatorname{Ann}(Q^s),
\qquad Q(y)=y_1^2+y_2^2+y_3^2.
$$

The critical and middle levels are the complete polynomial spaces $(A_s)_{s-1}=S_{s-1}$ and $(A_s)_s=S_s$. The target $(A_s)_{s+1}$ is the actual quotient, dual to $S_{s-1}$. In a compact real form of $R_h$, use Hermitian angular momentum matrices $J_i$ and the actual alternating net $\Omega=2\sum_iJ_ix_i$. A common nonzero scalar rescaling of this net is immaterial to every rank statement.

For real homogeneous $f,g\in S_s$, the scalar Frobenius form is

$$
\boxed{\langle f,g\rangle_0
=(fg)(\partial)Q^s\big|_0
=2^ss!\,\mathbb E[f(\xi)g(\xi)],}
\tag{1}
$$

where $\xi$ is a standard real three-dimensional Gaussian. Hence this middle form is positive definite on the real polynomial space. Its Hermitian extension agrees, up to a positive common scalar, with integration on the unit sphere, since all products have the same homogeneous degree $2s$. Tensoring with the compact real auxiliary metric gives a positive middle metric on $U\otimes S_s$.

The full next first-factor kernel

$$
N=\ker\bigl[\Omega:U\otimes(A_s)_s\to U\otimes(A_s)_{s+1}\bigr]
$$

is a real invariant subspace. Its whole representation is

$$
\boxed{N=\bigoplus_{a=0}^sR_{j_a},\qquad j_a=h+s-2a.}
\tag{2}
$$

One can obtain (2) from critical first-factor injection and the middle-minus-critical character $\chi_s(z^2)$, including the scalar endpoint. The polynomial first-factor kernel begins in degree $h$, while the critical source degree is $s-1<h$. Duality gives next-factor surjectivity and hence the stated character. The summand $R_0$ occurs only when $h=s$.

Choose equivariant inclusions $Y_j:R_j\to N$ real in these compact forms. For $j>0$, the rank-one selection rule and the two-step spacing of the spins in (2) give

$$
Y^tJ_iY\big|_{R_j}=\gamma_jJ_i^{(j)},
\tag{3}
$$

with no off-diagonal parameter-spin block. Here the transpose is the original middle bilinear transpose; for a real inclusion it also gives the same matrix as the Hermitian adjoint.

## Positive coefficient with exact normalization

Normalize $Y_j$ so its highest body harmonic component $L=s$ has squared norm one in the sphere-normalized metric. The [exact scalar one-site calculation](scalar-one-site-vector.md) proves

$$
\boxed{\gamma_j=
\frac{\bigl((h+j+1)^2-(s+1)^2\bigr)
\bigl((s+1)^2-(h-j)^2\bigr)}
{4(2s+1)j(j+1)}>0,
\qquad j=h+s-2a>0.}
\tag{4}
$$

Both numerator factors are strictly positive. Indeed $|h-j|=|s-2a|\le s$, and $h+j\ge s$ with equality only at the excluded $h=s,j=0$. Formula (4) uses the complete embedded next kernel, rather than just the character (2).

There is a normalization-independent positive ratio. Let $\Gamma_j>0$ be the scalar $Y_j^tY_j=\Gamma_jI$, and let $p_L$ be the fractions of its squared norm in body harmonic spin $L$. Then $p_L\ge0$, $\sum_Lp_L=1$, and $L\le s$. Coupling the auxiliary spin $h$ and body spin $L$ to $j$ gives the usual Casimir identity on that component. Consequently

$$
\boxed{\frac{\gamma_j}{\Gamma_j}
=\frac{j(j+1)+h(h+1)-\sum_Lp_LL(L+1)}{2j(j+1)}
\ge\frac{j(j+1)+h(h+1)-s(s+1)}{2j(j+1)}
\ge\frac12.}
\tag{5}
$$

This elementary bound also proves nonvanishing independently of evaluating the finite sum of harmonic weights. The positivity concerns this actual scalar middle Frobenius form. The crossed two-auxiliary compound pairing is not assumed positive.

For $j=0$, the one-site vector compression is zero by the vector selection rule. Formula (4) is not extended through its zero denominator.

## Complete scalar self-normal

Let $\mathbf L=-i\,x\times\partial_x$ be body angular momentum. The scalar body identity

$$
\mathbf L\cdot x=0
$$

holds in the polynomial algebra and descends to the apolar quotient. Hence the operator called $B=2\mathbf J_{\rm body}\cdot\mathbf S$ in the general normal reduction is identically zero here. The same-spin covariance calculation therefore gives, without a projected-complement argument,

$$
\boxed{\langle\tau X,K'_{\rm ax,T}Z\rangle
=\frac4{(T+1)(2T+3)}
\langle\Omega_BX,U_A\Omega_BZ\rangle_0,
\qquad T\ge1,}
\tag{6}
$$

on the actual antisymmetric matched kernel $\mathcal K=\ker(\Omega_A\Omega_B)$. The maps, source, and full cokernel are those of the scalar body. The first factor $X\mapsto\Omega_BX$ is injective because $s-1<h$.

Under (2), and after tensoring with the external spin $h$, the ambient total-spin-$T$ multiplicity form on the right of (6) has the diagonal entries

$$
\boxed{g_j(T)=\frac{\gamma_j}{2}
\bigl[T(T+1)+j(j+1)-h(h+1)\bigr].}
\tag{7}
$$

Only the triangle-compatible $j$ occur. The actual self-normal is the restriction of this form to the image of $\mathcal K_T$, including the first-image and antisymmetric conditions. Positivity of all its ambient entries is a sufficient condition for this restriction to be nondegenerate, because the actual maps and kernel are defined over the compact real form and their complexifications preserve that real positive form.

The least parameter spin is $j_{\min}=h-s$. Therefore

$$
h(h+1)-j_{\min}(j_{\min}+1)=s(2h-s+1).
$$

Together with (4), this proves the uniform criterion

$$
\boxed{T(T+1)>s(2h-s+1)
\quad\Longrightarrow\quad
\text{the complete scalar self-spin normal on }\mathcal K_T
\text{ is nondegenerate}.}
\tag{8}
$$

For $h=s$ the possible $j=0$ summand occurs only at total spin $T=h$, outside the strict inequality. Its equality case is settled next.

## The zero parameter spin cannot be an actual first image

Assume $h=s$. The unique singlet in $N$ is the actual degree-$h$ polynomial Pfaffian vector $P_h(x)$ of the matched spin net. Its components form a basis of the harmonic degree-$h$ polynomials and in particular are linearly independent. Suppose an actual first image lies entirely in this parameter summand:

$$
\Omega_BX=P_A(x)\otimes v_B,
\qquad X\in U_A\otimes U_B\otimes S_{h-1},\quad v_B\in U_B.
\tag{9}
$$

The middle body level is the free polynomial space $S_h$, so (9) is a literal polynomial equality, not an equality modulo a body relation. Applying the polynomial row $P_B(x)^t$, which annihilates $\Omega_B$, gives

$$
0=P_A(x)\bigl(P_B(x)^tv_B\bigr).
$$

The polynomial ring is a domain and $P_A$ is not zero, so $P_B(x)^tv_B=0$. Linear independence of its coordinates forces $v_B=0$. Thus

$$
\boxed{\operatorname{im}\Omega_B\cap(U_B\otimes N_{j=0})=0.}
\tag{10}
$$

This holds before imposing auxiliary antisymmetry. At $T=h=s$, all the entries (7) with $j>0$ are strictly positive, and the only zero block is $j=0$. Equation (10) removes the entire ambient radical from the actual kernel image. The restricted form is therefore nondegenerate in this equality case as well. In particular,

$$
\boxed{h=s,\quad T\ge h
\quad\Longrightarrow\quad
\text{the complete scalar self-spin normal on }\mathcal K_T
\text{ is nondegenerate}.}
\tag{11}
$$

## Remaining joint-normal question

Equations (8)–(11) settle self-spin normal nondegeneracy in an explicit uniform range. They do not remove actual spin-two couplings between different kernel spins. If distinct occurring spins differ by more than two and none equals the quadrupole exception $T=3$, the accepted quadrupole theorem would combine these self blocks into one nonsingular relative normal. Without such a gap, the complete coupled normal still has to be treated.

The lower-spin range $T(T+1)\le s(2h-s+1)$ remains outside the definiteness argument, apart from the equality case in (11). Its ambient diagonal form can have both signs, so one cannot infer nondegeneracy on an arbitrary actual crossed subspace from the separate positivity of every $\gamma_j$. The invariant scalar channel $s=h+1$ is also outside the assumptions: it has a critical first-factor kernel and must not be included by extending the displayed inequalities. These limitations preserve the remaining full-compound and RC obligations.
