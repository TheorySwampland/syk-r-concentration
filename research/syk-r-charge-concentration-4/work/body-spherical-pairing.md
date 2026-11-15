# The exact spherical pairing at every body label

Date: 2026-11-15. Status: the actual exterior inverse-system potential and the complete pointwise spectrum of its spherical matrix weight are evaluated uniformly. They retain the full Cartan quotient and provide higher-label pairing data. The subsequent [constrained inverse theorem](body-spherical-inverse.md) proves the additional relation-annihilator condition under which pointwise inversion evaluates the compressed body inverse. Independent review is pending.

The [entry](../ENTRY.md) was read in full. The actual body module is the accepted [symplectic Howe component](../../syk-r-charge-concentration-3/work/spin-body-decomposition.md). The exterior-block calculation extends [the predecessor matrix-potential derivation](../../syk-r-charge-concentration-3/work/spin-compound-trace.md) to every even generator label. No finite physical-parameter enumeration or numerical rank calculation is used.

## Actual matrix potential

Let $M=M_{s,2c}$, with $s,c\ge0$, and put $m=s+c$. Its generator and top flavor representations are both spin $c$, denoted

$$
G_c=\operatorname{Sym}^{2c}\mathbb C^2.
$$

The relative degree runs from zero to $2m$. Fix compact Cartesian coefficient coordinates $x=(x_1,x_2,x_3)$ and $Q=x_1^2+x_2^2+x_3^2$. Choose the traceless two-spinor matrix $R(x)$ compatibly with the body quadratic convention so that

$$
R(x)^2=-Q(x)I_2.
$$

One compact realization is $R(x)=i\,x\cdot\boldsymbol\sigma$. Define the actual endomorphism-valued polynomial

$$
T_c(x)=\operatorname{Sym}^{2c}R(x).
$$

Use the invariant symmetric form on the integer-spin module $G_c$ to turn this endomorphism into a bilinear matrix. Up to one common nonzero channel normalization, the complete exterior Frobenius potential is

$$
\boxed{\mathcal F_{s,c}(x)=Q(x)^sT_c(x).}
\tag{1}
$$

We fix the normalization exactly as displayed in (1) for the rest of the note.

Here is the exterior derivation, including every occupied block. In a symplectic $E$ block the generating body two-form is

$$
Xab+\frac Y2(ad-bc)+Zcd.
$$

An empty block contributes its top exponential coefficient $XZ-Y^2/4$. A block singly occupied by a bottom $H$-spinor $\xi$ and its paired dual spinor $\zeta$ contributes

$$
\xi^{\mathsf T}
\begin{pmatrix}Z&-Y/2\\-Y/2&X\end{pmatrix}\zeta.
$$

In symplectic type $(2^a,1^{2c})$, the $a$ doubly occupied blocks are already filled after the primitive multiplicity factor is paired with its dual and contribute a nonzero scalar. The $2c$ singly occupied blocks give the symmetric $2c$th power of the displayed adjugate matrix. The remaining $s$ empty blocks give the $s$th power of its determinant. After the invariant spinor identification and the same Cartesian conversion as in the predecessor, these are exactly $T_c(x)$ and $Q(x)^s$. Their product proves (1) for the actual exterior pairing, rather than for an unrelated apolar model.

For $c=1$, the algebraic identity $T_1(x)=2xx^{\mathsf T}-QI_3$ recovers the retained label-two potential. For $c=0$, (1) is the scalar potential $Q^s$. These are symbolic specializations of the general exterior derivation.

For homogeneous generator-valued polynomials $f,g$ of relative degrees adding to $2m$, the complete pairing is

$$
\mathscr F_{s,c}(f,g)
=\sum_{a,b}(f_ag_b)(\partial)\,
(\mathcal F_{s,c})_{ab}\big|_0.
\tag{2}
$$

It annihilates the full Cartan relation in either slot and descends to the actual finite module. No harmonic component of a generator or relation is deleted in (1)–(2).

## Full spherical matrix weight

Let $d\sigma$ be sphere measure of total one. There is a unique matrix polynomial $W_{s,c}(n)$ on $Q(n)=1$, with spherical harmonic degrees $0,2,\ldots,2c$, such that

$$
\boxed{
\mathscr F_{s,c}(f,g)
=\int_{\mathbb S^2}f(n)^{\mathsf T}W_{s,c}(n)g(n)\,d\sigma(n)
}
\tag{3}
$$

whenever $\deg f+\deg g=2m$. The integral is extended complex bilinearly. Compact Hermitian products will only be used below to determine this same real symmetric matrix, not to replace (3) by a positive pairing.

For a direct construction, take the complete harmonic decomposition

$$
T_c(x)=\sum_{k=0}^{c}Q(x)^{c-k}H_{2k}(x),
\qquad \Delta H_{2k}=0,
$$

entry by entry. The exact Fischer-to-sphere identity gives

$$
\boxed{
W_{s,c}(n)
=\sum_{k=0}^{c}2^{2m}(m-k)!
\left(\frac32\right)_{m+k}H_{2k}(n).
}
\tag{4}
$$

Indeed the Fischer norm on $Q^{m-k}\mathcal H_{2k}$ is $2^{2m}(m-k)!(3/2)_{m+k}$ times its spherical norm, and distinct harmonic components are orthogonal. Equation (4) proves (3) for every degree-$2m$ polynomial coefficient in $f_ag_b$.

All components in (4) are explicit. For example,

$$
H_{2k}
=\frac{\operatorname{harm}_{2k}(\Delta^{c-k}T_c)}
{4^{c-k}(c-k)!(2k+3/2)_{c-k}}.
$$

On a homogeneous polynomial $p_n$ in three variables the required harmonic projector is

$$
\operatorname{harm}_n p_n
=\sum_{r=0}^{\lfloor n/2\rfloor}
\frac{(-1)^rQ^r\Delta^rp_n}
{4^rr!(n-1/2)_{\underline r}}.
$$

Thus (4) contains no unspecified matrix-valued harmonic coefficient.

## Closed pointwise spectrum

Let $J_n^{(c)}$ be spin-$c$ angular momentum along a real unit vector $n$, and let $\Pi_\mu(n)$ be its orthogonal weight projector, $-c\le\mu\le c$. Then the entire spherical matrix has the closed spectral decomposition

$$
\boxed{
W_{s,c}(n)=\sum_{\mu=-c}^{c}\lambda_\mu(s,c)\Pi_\mu(n),
}
\tag{5}
$$

where

$$
\boxed{
\lambda_\mu(s,c)
=(-1)^\mu\frac{(2m+2)!\,s!\,(m+c+1)!}
{2(m+1-\mu)!(m+1+\mu)!}
=(-1)^\mu\frac{s!\,(s+2c+1)!}{2}
\binom{2s+2c+2}{s+c+1+\mu}.
}
\tag{6}
$$

Every factorial argument is nonnegative in the stated range. All eigenvalues are nonzero, $\lambda_{-\mu}=\lambda_\mu$, and for $1\le\mu\le c$ their exact ratio is

$$
\frac{\lambda_\mu}{\lambda_{\mu-1}}
=-\frac{m+2-\mu}{m+1+\mu}.
\tag{7}
$$

In particular the signs alternate with magnetic weight. The pointwise matrix is indefinite whenever $c\ge1$.

## Gaussian and coherent-state derivation

It remains to prove the spectrum without inferring it from a few ranks. Compact covariance makes $W_{s,c}(n)$ commute with $J_n^{(c)}$, so it is diagonal in (5). Fix a normalized spin-$c$ coherent vector along the third axis. Its expectation on the potential is

$$
\langle c,c|\mathcal F_{s,c}(x)|c,c\rangle
=(-1)^cQ(x)^s x_3^{2c}.
\tag{8}
$$

For a homogeneous scalar polynomial $p$ of degree $2m$, Fischer adjointness and the Gaussian moment formula give

$$
p(\partial)[x_3^{2c}Q^s]\big|_0
=2^ss!\,\mathbb E\left[p(G)\operatorname{He}_{2c}(G_3)\right],
\tag{9}
$$

where $G$ is the standard real three-dimensional Gaussian and $\operatorname{He}_n$ is the probabilists' Hermite polynomial. To verify (9), move $x_3^{2c}$ to $\partial_3^{2c}p$, use $q(\partial)Q^s|_0=2^ss!\mathbb E[q(G)]$ for $\deg q=2s$, and integrate the Gaussian derivatives by parts.

Write $G=Rn$ and use $\mathbb ER^{2d}=(2d+1)!!$. Expanding

$$
\operatorname{He}_{2c}(z)
=(2c)!\sum_{r=0}^{c}
\frac{(-1)^rz^{2c-2r}}{2^rr!(2c-2r)!}
$$

in (9) gives the exact coherent spherical weight. With $t=n_3$, it simplifies to

$$
\boxed{
\varphi_{s,c}(t)
=(-1)^c4^ss!\left(\frac32\right)_s(2c)!
C_{2c}^{s+3/2}(t),
}
\tag{10}
$$

where $C_n^\lambda$ is the Gegenbauer polynomial. For a direct coefficient comparison, its expansion is

$$
C_n^\lambda(t)
=\sum_{r=0}^{\lfloor n/2\rfloor}
\frac{(-1)^r(\lambda)_{n-r}(2t)^{n-2r}}
{r!(n-2r)!}.
$$

The ratio between the radial moment in (9) and this coefficient is the same $4^ss!(3/2)_s(2c)!$ for every $r$, proving (10) as a polynomial identity.

Put $u=(1+t)/2$. Coherent rotation of the diagonal matrix (5) gives

$$
\varphi_{s,c}(2u-1)
=\sum_{k=0}^{2c}\lambda_{k-c}
\binom{2c}{k}u^k(1-u)^{2c-k}.
\tag{11}
$$

The Bernstein polynomials in (11) are linearly independent, so this recovers every eigenvalue. To evaluate the coefficients, use the exact Jacobi relation

$$
C_{2c}^{s+3/2}(t)
=\frac{(2s+3)_{2c}}{(s+2)_{2c}}
P_{2c}^{(s+1,s+1)}(t)
$$

and the binomial expansion

$$
P_{2c}^{(s+1,s+1)}(2u-1)
=\sum_{k=0}^{2c}
\binom{s+2c+1}{k}
\binom{s+2c+1}{2c-k}
u^k(u-1)^{2c-k}.
\tag{12}
$$

These formulas also follow immediately from the polynomial coefficient formula and Rodrigues' formula, respectively. Substitute (12) into (10), compare with (11), and put $k=c+\mu$. The sign is $(-1)^\mu$. Cancelling the factorials, using $4^ss!(3/2)_s=(2s+1)!$, gives precisely (6). This derives the entire spectrum in symbolic $s,c$, with no parameter instances.

As a further closed identity, summing (6) yields

$$
\operatorname{Tr}W_{s,c}=(-1)^c(2m+1)!.
\tag{13}
$$

It follows either from the scalar trace $\operatorname{Tr}T_c(n)=(-1)^c$ and (4), or directly by telescoping the alternating binomial sum in (6). In particular (13) does not assert that all eigenvalues have the trace's sign.

## Relation to the actual quotient

Equations (1)–(6) evaluate the complete Frobenius pairing for every positive label. For middle degree, they say that the actual catalecticant on generator-valued degree-$m$ polynomials is the finite polynomial compression of multiplication by the matrix $W_{s,c}(n)$, with its full Cartan relation as radical before quotienting. Its induced form on $M_m$ is the nondegenerate actual body form.

The pointwise inverse $W_{s,c}(n)^{-1}$ exists because of (6), but that fact alone does not make it an inverse of the finite polynomial compression. The subsequent [constrained inverse theorem](body-spherical-inverse.md) proves that it preserves degree $m$ on the complete spherical relation annihilator, by matching the actual Cartan radical to the omitted orbital space. This supplies the quotient inverse after the required Fischer conversion. It is not a statement that pointwise inversion preserves every degree-$m$ tensor polynomial or the ordinary orthogonal relation complement.

For $c=1$, (6) gives $\lambda_0=\kappa_m(m+2)$ and $\lambda_{\pm1}=-\kappa_m(m+1)$, with $\kappa_m=2^m(m-1)!(2m+1)!!$. Hence (5) becomes the established matrix $\kappa_m[(2m+3)nn^{\mathsf T}-(m+1)I]$. The higher-label formula retains all $2c+1$ magnetic weights, rather than extrapolating its radial/tangential split.

To evaluate a higher-label one-site scalar $\gamma_a$, the actual embedded next-kernel vector must still be inserted into (3), including the harmonic Schur projection or another exact construction of that inclusion. Equations (5)–(7) provide its full signed body weight but do not determine those embedded coefficients. Their evaluation, the crossed image intersection, and the complete generic compound theorem remain separate tasks.

## The complete differential inclusion

The differential formula below gives the complete actual inclusion by [the higher-label next-kernel theorem](higher-label-next-embedding.md). The formula and its original quotient-descent argument are retained here; the linked theorem proves the full Cartan annihilation, injectivity, and exhaustion as well. Its actual middle representative is obtained through the quotient catalecticant, now evaluated by the constrained inverse theorem just linked.

For $c\ge1$, $m=s+c$, and physical $h\ge\max\{2,s+2c-1\}$, let $R\in S_{h+s}$ and define the symmetric trace-free rank-$c$ polynomial

$$
\mathcal D_{s,c}R
=Q^{s+c+1}\operatorname{STF}\!\left[
\partial^{\otimes c}(Q^{-s-1}R)\right],
\qquad
G_R=P_h(\partial)\mathcal D_{s,c}R.
\tag{14}
$$

The trace-free tensors are identified with generator spin $c$. Leibniz expansion shows that the displayed power of $Q$ cancels every denominator: $\mathcal D_{s,c}R$ is polynomial of degree $h+m$, and $G_R$ has degree $m$. For $c=1$, the expression in (14) is exactly $Q\nabla R-2(s+1)xR$, the established label-two dual embedding.

The formula descends through the required parameter quotient. If $R=Q^{s+1}R_0$, then

$$
\mathcal D_{s,c}R
=Q^{m+1}\operatorname{STF}(\partial^{\otimes c}R_0).
\tag{15}
$$

When the derivative is nonzero, its degree is $h-m-2$. The accepted harmonic-Pfaffian apolar identity says that every coordinate of $P_h(\partial)$ kills $Q^{m+1}S_{h-m-2}$ in degree $h+m$. At the boundaries $h-m-2<0$, the derivative in (15) is zero. Hence (14) factors through

$$
S_{h+s}/Q^{s+1}S_{h-s-2}.
$$

Moreover $\Omega_h(\partial)G_R=0$ componentwise by the literal polynomial identity $\Omega_hP_h=0$. Both assertions retain the same auxiliary Pfaffian vector.

The full Cartan annihilator condition follows from the exact null-direction identity $D_\xi^{s+1}[Q^{m+1}D_\xi^c(Q^{-s-1}R)]=Q^cD_\xi^{m+1}R$, followed by the same harmonic-Pfaffian apolar kernel. On every surviving parameter spin, a nonzero coherent null contraction has radial exponent $a\le s<m+1$, proving injectivity; the complete next-kernel dimension then gives exhaustion. The linked theorem retains the literal Cartan test, every boundary, and the actual catalecticant placement. The higher-label one-site contraction scalars are still unevaluated here.

The superficially similar exponent choice $Q^{m+c}\operatorname{STF}\partial^{\otimes c}(Q^{-m}R)$ does not have the same descent argument when $c\ge2$: substitution of $R=Q^{s+1}R_0$ leaves a nonzero leading pole from $Q^{1-c}R_0$, with insufficient guaranteed radial divisibility after compensation. That failed exponent choice remains distinct from the corrected and now proved inclusion (14).
