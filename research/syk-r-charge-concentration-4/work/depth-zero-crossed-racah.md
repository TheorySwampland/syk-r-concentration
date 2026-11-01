# Exact depth zero crossed scalar through a Racah sum

Date: 2026-11-01. Status: the reduced embedding weights and complete crossed scalar below have uniform derivations, pending independent review. The actual crossed form is a monic degree-$c$ polynomial in the total Casimir, multiplied by its specified exchange sign and a nonzero normalization. Its integer-spin zeros and the final antisymmetric lift remain to be classified.

The [entry](../ENTRY.md) was reread in full. The completed [next-kernel embedding](depth-zero-next-embedding.md) and [homogeneous body model](depth-zero-body-model.md) are used as inputs. The calculation does not re-review that embedding and does not use finite physical-instance enumeration or numerical rank certificates.

## Actual input and fixed normalization

Let $h$ be an integer, $c\ge2$, and $h\ge2c-1$. Put

$$
N=2h,\qquad d_h=N+1,\qquad j=\frac c2,
\qquad U=R_h,\qquad W=R_j.
$$

The complete middle body is $B_0=\operatorname{Sym}^c\langle e,f\rangle\otimes\operatorname{Sym}^c\langle u,v\rangle$. Its exact next-kernel embedding is the matrix-valued polynomial

$$
Y_c=\prod_{\ell=1}^{c}(\mathsf Q-\ell I),
\qquad
I=ev-fu,\qquad
\mathsf Q=euF-(ev+fu)J_z-fvE.
\tag{1}
$$

Introduce the new dual coordinate $q=(q_1,q_2)=(v,-u)$. Then $I=e q_1+f q_2$. Let $\operatorname{Op}_c$ replace $q$ by derivatives in $e,f$ and divide by $c!$. In particular

$$
\operatorname{Op}_c(I^c)=\operatorname{id}_W.
$$

Write $R_c=\operatorname{Op}_c(Y_c)\in\operatorname{End}(U\otimes W)$. It is invariant under the diagonal $\operatorname{SL}_2$.

Choose the middle Frobenius normalization

$$
\mathscr F_c(f,g)
=f(\partial_v,-\partial_u,\partial_f,-\partial_e)\,g\big|_0.
\tag{2}
$$

This is the symplectic invariant middle pairing in the homogeneous model. The actual exterior-body Frobenius pairing differs from this choice by one nonzero channel-wide scalar, which never changes a radical. The relative signs between body spins are fixed by (2), not chosen separately.

For polynomial kernels $f,g$ of old/new bidegree $(c,c)$, the exact quantization identity is

$$
\boxed{
\mathscr F_c(f,g)
=(-1)^c(c!)^2
\operatorname{Tr}_W\bigl(\operatorname{Op}_c(f)\operatorname{Op}_c(g)\bigr).
}
\tag{3}
$$

Indeed, in the $q$ coordinates the derivative substitution in (2) swaps the old and dual rows and contributes $(-1)^c$. A normalized rank-one matrix kernel $K_{ab}$ then satisfies $\mathscr F_c(K_{ab},K_{de})=(-1)^c(c!)^2\delta_{ae}\delta_{bd}$, proving (3). It is a trace product, not a positive Gram product.

## Unit tensor convention

For spin $s$, use Hilbert–Schmidt orthonormal irreducible tensor operators

$$
T^{(s)}_{LM}
=\sqrt{\frac{2L+1}{2s+1}}
\sum_{m,m'}
\langle s m,L M\mid s m'\rangle
\,|s m'\rangle\langle s m|.
\tag{4}
$$

Thus $T_{00}^{(s)}=\operatorname{id}/\sqrt{2s+1}$,

$$
(T_{LM}^{(s)})^\dagger=(-1)^M T_{L,-M}^{(s)},
\qquad
\operatorname{Tr}(T_{LM}^{(s)}T_{L'M'}^{(s)})
=(-1)^M\delta_{LL'}\delta_{M,-M'}.
$$

Define the invariant contractions

$$
O_L(s,t)=\sum_{M=-L}^{L}(-1)^M
T^{(s)}_{LM}\otimes T^{(t)}_{L,-M}.
\tag{5}
$$

The complete operator (1) has the unique expansion

$$
\boxed{R_c=\sum_{L=0}^{c}y_L(h,c)\,O_L(h,j).}
\tag{6}
$$

These coefficients encode every body spin in the embedding. The $6j$ conventions below are those of the [NIST definition](https://dlmf.nist.gov/34.4) and [orthogonality and symmetry identities](https://dlmf.nist.gov/34.5). Hahn and Racah series use the [NIST explicit representation convention](https://dlmf.nist.gov/18.20).

## Closed reduced embedding weight

For $0\le L\le c$, put

$$
d=c-L,\qquad M=N-L,\qquad a=L-h+1.
$$

Define the finite moment

$$
\boxed{
\mu_d(h,L)=
\frac{\displaystyle
\sum_{r=0}^{M}
\binom{r+L}{L}\binom{M-r+L}{L}(r+a)_d}
{\displaystyle\binom{N+L+1}{2L+1}}.
}
\tag{7}
$$

Here $(x)_d$ is a rising factorial. An equivalent formula whose sum length is only $d+1$ is

$$
\boxed{
\mu_d(h,L)=
\sum_{r=0}^{d}
\binom dr
(a+r)_{d-r}\,
\frac{M_{\underline r}(L+1)_r}{(2L+2)_r}.
}
\tag{8}
$$

The falling factorial $M_{\underline r}$ makes terms with $r>M$ zero. Formula (8) has no singular denominator at the negative integral values of $a$ present in the physical range. In regularized hypergeometric notation it is

$$
(a)_d\,
{}_3F_2\!\left(
\begin{matrix}-d,-M,L+1\\ a,2L+2\end{matrix};1
\right),
\tag{9}
$$

with its polynomial meaning defined by (8), rather than by dividing by a vanishing Pochhammer symbol.

**Reduced-weight theorem.** In convention (4),

$$
\boxed{
y_L(h,c)=(-1)^c
\frac{L!}{(2L+1)!}
\sqrt{
\frac{(N+L+1)!(c+L+1)!}
{(N-L)!(c-L)!}
}\,
\mu_{c-L}(h,L).
}
\tag{10}
$$

Thus the squared weight, with no phase or square root left, is

$$
\boxed{
w_L:=y_L^2=
\frac{(L!)^2}{((2L+1)!)^2}
\frac{(N+L+1)!(c+L+1)!}
{(N-L)!(c-L)!}
\,\mu_{c-L}(h,L)^2.
}
\tag{11}
$$

### Derivation by a discrete Rodrigues identity

Take the highest body diagonal matrix element of $R_c$. The coefficient of $e^cq_1^c$ in (1) gives exactly

$$
\langle j,j|R_c|j,j\rangle
=(-1)^c(J_z+1)_c.
\tag{12}
$$

The highest diagonal element of a unit tensor is

$$
\tau_s(L)=
\langle s,s|T_{L0}^{(s)}|s,s\rangle
=
\sqrt{
\frac{(2L+1)((2s)!)^2}
{(2s-L)!(2s+L+1)!}
}.
\tag{13}
$$

Let $x=h+m\in\{0,\ldots,N\}$ label auxiliary $J_z$ eigenvalues. The full diagonal unit tensor is

$$
T_{L0}^{(h)}(m)
=(-1)^L\tau_h(L)\,
Q_L(x),
$$

where

$$
Q_L(x)={}_3F_2\!\left(
\begin{matrix}-L,L+1,-x\\1,-N\end{matrix};1
\right).
\tag{14}
$$

This is the unique degree-$L$ polynomial orthogonal to lower degrees on the uniform grid, normalized by $Q_L(0)=1$. It follows either from the Clebsch–Gordan formula (4) or the following discrete Rodrigues formula:

$$
Q_L(x)=
\frac{\Delta_x^L F_L(x)}
{L!\,N_{\underline L}},
\qquad
F_L(x)=x_{\underline L}(N-x+1)_L.
\tag{15}
$$

The polynomial $F_L$ vanishes at $0,\ldots,L-1$ and $N+1,\ldots,N+L$. Consequently finite summation by parts gives

$$
\sum_{x=0}^{N}p(x)Q_L(x)
=
\frac{(-1)^L}{L!\,N_{\underline L}}
\sum_{z=L}^{N}F_L(z)\,\nabla^L p(z).
\tag{16}
$$

For $p(x)=(-1)^c(x-h+1)_c$,

$$
\nabla^L p(z)
=(-1)^c c_{\underline L}(z-h+1)_{c-L}.
$$

Using $z=r+L$ in (16), the remaining sum is exactly the beta-binomial moment (7). Projection of (12) against the orthonormal tensor $T_{L0}^{(h)}$ gives

$$
y_L\tau_j(L)=
\operatorname{Tr}_U\bigl((-1)^c(J_z+1)_cT_{L0}^{(h)}\bigr).
$$

Substitute (13)–(16) and simplify factorials. This yields (10), with its complete sign and normalization.

To obtain (8), view the weights in (7) as the beta-binomial distribution with parameters $M,L+1,L+1$. Its falling moments are

$$
\mathbb E[Y_{\underline r}]
=\frac{M_{\underline r}(L+1)_r}{(2L+2)_r}.
$$

Expand $(Y+a)_d$ in falling factorials by the finite Vandermonde identity. The result is (8).

### Every body spin occurs

The distribution in (7) is symmetric under $Y\mapsto M-Y$. Write $Z=Y-M/2$. Then

$$
Y+a=Z+\frac L2+1.
$$

The even part of $\bigl(Z+\frac L2+1\bigr)_d$ has strictly positive coefficients in $Z^2$: it is the even part of a product of linear factors whose constants are all positive. Its constant term is positive. Therefore

$$
\boxed{\mu_d(h,L)>0,\qquad
(-1)^c y_L(h,c)>0.}
\tag{17}
$$

In particular no body-spin component of the complete embedding disappears in the physical range.

## The actual crossing and its scalar

Let $P$ exchange the two auxiliary copies of $U$. Let $t_1$ denote transpose in the first auxiliary factor with respect to the invariant symmetric spin form. This is not Hermitian adjoint. On irreducible tensors it acts as

$$
(T_{LM}^{(h)})^{t}=(-1)^L T_{LM}^{(h)}.
$$

The crossed coefficient placement of the next-kernel embedding gives exactly

$$
\boxed{
\mathcal C_c=
(-1)^c(c!)^2
P\,t_1\!\left[
\operatorname{Tr}_{W}(R_{c,1}R_{c,2})
\right].
}
\tag{18}
$$

The trace product in (3) and the tensor normalization in (4) give

$$
\operatorname{Tr}_{W}(R_{c,1}R_{c,2})
=\sum_{L=0}^{c}y_L^2\,O_L(h,h).
\tag{19}
$$

On total auxiliary spin $T$, the swap has eigenvalue $(-1)^T$, while

$$
O_L(h,h)\big|_{R_T}
=(-1)^T(2L+1)
\begin{Bmatrix}h&h&T\\h&h&L\end{Bmatrix}.
$$

Hence the full crossed scalar is

$$
\boxed{
\chi_T=
(-1)^c(c!)^2
\sum_{L=0}^{c}
(-1)^L(2L+1)y_L(h,c)^2
\begin{Bmatrix}h&h&T\\h&h&L\end{Bmatrix},
\qquad0\le T\le2h.
}
\tag{20}
$$

The Frobenius sign, invariant transpose, and crossing are all retained. Replacing any one of them by an ordinary Gram contraction gives a different scalar.

## A monic polynomial in the total Casimir

Put $t=T(T+1)$ and define the finite Racah polynomial

$$
\mathcal R_L^{(h)}(t)=
{}_4F_3\!\left(
\begin{matrix}-L,L+1,-T,T+1\\1,-2h,2h+2\end{matrix};1
\right).
\tag{21}
$$

The product $(-T)_r(T+1)_r=(-1)^r\prod_{j=0}^{r-1}(t-j(j+1))$ shows directly that (21) is a degree-$L$ polynomial in $t$. Its denominator never vanishes before the terminating index $L\le c\le2h$. The symmetric $6j$ evaluation is

$$
\begin{Bmatrix}h&h&T\\h&h&L\end{Bmatrix}
=\frac{(-1)^{T+L}}{2h+1}\,
\mathcal R_L^{(h)}(t).
\tag{22}
$$

Thus define

$$
\boxed{
\mathcal P_c^{(h)}(t)=
\frac{(-1)^c}{2h+1}
\sum_{L=0}^{c}(2L+1)w_L\,\mathcal R_L^{(h)}(t),
}
\tag{23}
$$

where the explicit factorial/Pochhammer weight $w_L$ is (11). Equations (20)–(23) give

$$
\boxed{\chi_T=(-1)^T(c!)^2
\mathcal P_c^{(h)}\bigl(T(T+1)\bigr).}
\tag{24}
$$

**Polynomial theorem.** The polynomial $\mathcal P_c^{(h)}$ is real and monic of degree exactly $c$.

Only the term $L=c$ contributes its leading coefficient. Since $\mu_0=1$,

$$
w_c=\frac{(c!)^2}{(2c+1)!}
\frac{(N+c+1)!}{(N-c)!},
$$

whereas the leading coefficient of $\mathcal R_c^{(h)}$ is

$$
\frac{(-1)^c(2c)!}
{(c!)^2N_{\underline c}(N+2)_c}.
$$

Substitution in (23) makes the leading coefficient exactly one. This proves the theorem without estimating or sampling any matched matrix.

## Uniform consequence and retained gap

The exact crossed radical is now

$$
\boxed{
\operatorname{rad}\mathcal C_c
=
\bigoplus_{\substack{0\le T\le2h\\
\mathcal P_c^{(h)}(T(T+1))=0}}R_T.
}
\tag{25}
$$

There are at most $c$ such total-spin values. Therefore

$$
\boxed{
\dim\operatorname{rad}\mathcal C_c
\le c(4h-c+2).
}
\tag{26}
$$

This is the sum of the $c$ largest possible dimensions $2T+1$, not a replacement of the actual zero set by generic roots.

Moreover $T=0$ never occurs: each $\mathcal R_L^{(h)}(0)=1$ and every $w_L>0$, so

$$
(-1)^c\mathcal P_c^{(h)}(0)
=\frac1{2h+1}\sum_{L=0}^{c}(2L+1)w_L>0.
\tag{27}
$$

The first two symbolic identities, valid for variable $h$, fix the relation to the previously analyzed channels. With $H=h(h+1)$,

$$
\mathcal P_1^{(h)}(t)=t-2H-2,
$$

$$
\mathcal P_2^{(h)}(t)
=(t-3H-2)(t-H-6).
\tag{28}
$$

The second identity separates the two parity-dependent factors found in the complete label-four compound analysis. It does not identify every crossed radical vector with an actual antisymmetric compound source.

Equations (10), (20), and (23) evaluate the entire all-$c$ crossed pairing in closed finite factorial/hypergeometric form. What remains is the classification of its zeros at the allowed integer spins and the preceding first-factor lift's auxiliary antisymmetry. Neither a real root of the monic polynomial nor an abstract $R_T$ in (25) alone is a raw second-compound kernel. The full eta and all-dimensional RC obligations are unchanged.
