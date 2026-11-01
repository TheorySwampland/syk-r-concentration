# The exact fused spectrum of the depth-zero kernel embedding

Date: 2026-11-01. Status: the fused spectrum and actual trace-crossing identity below have complete uniform derivations, pending independent review. Combined with [depth-zero-crossed-racah.md](depth-zero-crossed-racah.md), they evaluate the all-label crossed pairing as an explicit monic polynomial. They do not classify all integer-spin zeros or remove the antisymmetric-lift condition.

Owner resumed the exploration, and the [entry](../ENTRY.md) was reread in full. The completed [next-kernel embedding](depth-zero-next-embedding.md) is used as the starting point without re-review. No finite physical parameter enumeration or numerical rank certificate is used.

## Actual product and normalized quantization

Let $c\ge2$, $h\ge2c-1$, $n=2h$, $U=\operatorname{Sym}^{2h}\mathbb C^2$, and $W=\operatorname{Sym}^{c}\mathbb C^2$. The exact middle-kernel embedding is the matrix-valued polynomial

$$
Y_c=\prod_{r=1}^{c}(\mathsf Q-rI),
\qquad
I=ev-fu,
\qquad
\mathsf Q=euF-(ev+fu)J_z-fvE.
\tag{1}
$$

Introduce the new dual spinor

$$
q=(q_1,q_2)=(v,-u),
\qquad p=(e,f),
$$

so $I=p\cdot q$. The matrix kernel is

$$
\mathsf Q=-p^{\mathsf T}
\begin{pmatrix}J_z&F\\ E&-J_z\end{pmatrix}q.
\tag{2}
$$

For a kernel of bidegree $(c,c)$, define $\operatorname{Op}_c$ by replacing $q$ with derivatives in an input copy of $p$ and dividing by $c!$. Thus

$$
\operatorname{Op}_c(I^c)=\operatorname{id}_W.
$$

Set $R_c=\operatorname{Op}_c(Y_c)$. It is an actual invariant operator on $U\otimes W$. This quantization changes neither the embedding nor its body Frobenius coefficients; it is a faithful matrix realization of the complete middle body.

## Closed eigenvalue on every coupled spin

The tensor product is multiplicity free:

$$
U\otimes W=\bigoplus_{j=0}^{c}R_{h+c/2-j}.
$$

Use rising and falling factorials $(x)_m$ and $x_{\underline m}$, respectively.

**Fused-spectrum theorem.** On total spin $h+c/2-j$,

$$
\boxed{
R_c\big|_{R_{h+c/2-j}}
=r_j\operatorname{id},
\qquad
r_j=(-1)^{c+j}
h_{\underline j}(h+1)_{c-j},
\qquad0\le j\le c.
}
\tag{3}
$$

Every scalar is nonzero in the physical range. In particular the embedding's fused operator is invertible; a later crossed radical is not a missing body-spin component of this operator.

### An exact normal-order identity

Evaluate the output body variable at $(e,f)=(1,0)$. Formula (1) becomes

$$
Y_c=(-1)^c\prod_{r=1}^{c}
\bigl(q_1(J_z+r)+q_2F\bigr).
$$

The exact expansion is

$$
\boxed{
Y_c=(-1)^c\sum_{r=0}^{c}\binom cr
q_2^r q_1^{c-r}F^r(J_z+1)_{c-r}.}
\tag{4}
$$

One derivation uses $[J_z,F]=-F$. For $q_1\ne0$, conjugation gives

$$
J_z+\frac{q_2}{q_1}F
=\exp\!\left(\frac{q_2}{q_1}F\right)
J_z
\exp\!\left(-\frac{q_2}{q_1}F\right).
$$

Repeated commutation with $F$ applies backward finite differences to the rising factorial $(J_z+1)_c$. Its $r$th difference is $c_{\underline r}(J_z+1)_{c-r}$, proving (4). Both sides are polynomial, so the identity extends to $q_1=0$.

### A finite Vandermonde evaluation

Let $a,b$ be auxiliary spinor variables, so $F=b\partial_a$ and $J_z=(a\partial_a-b\partial_b)/2$. A highest vector of coupled spin $h+c/2-j$ is

$$
v_j=(af-be)^j a^{n-j}e^{c-j}.
\tag{5}
$$

Its coefficient of $a^{n-j}b^je^c$ is $(-1)^j$. Apply (4) by the normalized body derivatives. The derivative factor $r!(c-r)!/c!$ cancels $\binom cr$. Extracting that same auxiliary monomial therefore gives

$$
r_j=(-1)^c\sum_{r=0}^{j}(-1)^r\binom jr
(h-j+r+1)_{c-r}(2h-j+1)_r.
\tag{6}
$$

Factor $(h-j+1)_c$. The remaining finite sum is

$$
{}_2F_1\!\left(
\begin{matrix}-j,2h-j+1\\h-j+1\end{matrix};1
\right)
=\frac{(-h)_j}{(h-j+1)_j}.
$$

This is the finite Vandermonde identity, equivalently obtained by coefficient extraction in a product of two binomial expansions. All denominators in this application are nonzero. Since

$$
(-h)_j=(-1)^j h_{\underline j},
\qquad
\frac{(h-j+1)_c}{(h-j+1)_j}=(h+1)_{c-j},
$$

equation (3) follows.

The consecutive ratio is

$$
\frac{r_{j+1}}{r_j}
=-\frac{h-j}{h+c-j}.
\tag{7}
$$

If $J=h+c/2-j$, this equals $(c/2-J)/(c/2+J)$. Thus the actual product has the rational spin-fusion ratio suggested by a Lax operator, but (3) was derived directly from the retained body polynomial rather than imported from a different $R$-matrix convention.

## The invariant partial transpose is also explicit

Let $t_U$ be transpose in the invariant symmetric form on the integer-spin auxiliary space. Each Lie generator changes sign, so

$$
Y_c^{t_U}=\prod_{r=1}^{c}(-\mathsf Q-rI).
\tag{8}
$$

The same calculation gives

$$
\boxed{
R_c^{t_U}\big|_{R_{h+c/2-j}}
=r'_j\operatorname{id},
\qquad
r'_j=(-1)^j(h+c+1)_{\underline j}(h-c)_{c-j}.}
\tag{9}
$$

For completeness, the normal-ordered expression at output $(e,f)=(1,0)$ is

$$
\sum_{r=0}^{c}\binom cr
q_2^r q_1^{c-r}F^r(J_z-c)_{c-r}.
$$

Its highest-vector coefficient is another finite Vandermonde sum. Evaluating it for generic formal $h$ gives (9), and polynomial continuation removes any artificial denominator in the intermediate sum. The final formula is nonsingular throughout the physical range. Since $h-c\ge c-1\ge1$, every $r'_j$ is nonzero as well.

The ratio in (9) is the crossed spectral ratio with parameter $-c/2-1$. This identity is useful only with the actual invariant transpose; replacing it by Hermitian adjoint would not give (9).

## Exact middle pairing and the crossed placement

The complete middle Frobenius normalization can be chosen as

$$
\mathscr F_c(f,g)
=f(\partial_v,-\partial_u,\partial_f,-\partial_e)g\big|_0.
\tag{10}
$$

The actual exterior-body middle pairing differs by one nonzero channel-wide scalar. In the dual coordinates $q=(v,-u)$, the substitution swaps the old and dual rows and contributes $(-1)^c$.

To see the trace normalization explicitly, let $p_i=e^{c-i}f^i$. The symbol of a matrix $A\in\operatorname{End}(W)$ is

$$
\sum_{i,j=0}^{c}\binom cj A_{ij}p_iq_j.
$$

The cross derivatives contract $p_iq_j$ with $p_jq_i$ and give $(c!)^2/(\binom ci\binom cj)$. Therefore

$$
\boxed{
\mathscr F_c(f,g)
=(-1)^c(c!)^2
\operatorname{Tr}_W\bigl(\operatorname{Op}_c(f)\operatorname{Op}_c(g)\bigr).}
\tag{11}
$$

Write the embedding coefficients as $Y_{ai}$. The actual crossed form from the saved first-factor image condition is $\mathscr F_c(Y_{ai},Y_{bj})$, with row index $(b,i)$ and column index $(a,j)$. If $P_{12}$ exchanges the two auxiliary factors, this placement is exactly

$$
\boxed{
\mathcal C_c=(-1)^c(c!)^2
P_{12}\,t_1\!\left[
\operatorname{Tr}_W(R_{c,1}R_{c,2})
\right].}
\tag{12}
$$

The partial transpose $t_1$ is essential. Equation (12) is not the ordinary two-site transfer trace and is not an ordinary Gram form of the embedding.

## The evaluated crossed scalar and the remaining lift

The independent tensor contraction in [depth-zero-crossed-racah.md](depth-zero-crossed-racah.md) evaluates (12) completely. It gives a real monic polynomial $\mathcal P_c^{(h)}(t)$ of degree exactly $c$, with explicit finite factorial/Pochhammer weights and a terminating Racah sum, such that

$$
\boxed{
\mathcal C_c\big|_{R_T}
=(-1)^T(c!)^2
\mathcal P_c^{(h)}\bigl(T(T+1)\bigr)\operatorname{id},
\qquad0\le T\le2h.}
\tag{13}
$$

Every body-spin coefficient in that sum is nonzero. The crossed radical is the direct sum of the $R_T$ for which the explicit polynomial vanishes. There are at most $c$ such constituents, and their total dimension is at most $c(4h-c+2)$. Spin zero never occurs.

The first-factor map on the complete critical channel is injective. Thus a vector in the crossed radical has a unique preceding first-factor lift, and the unrestricted two-factor product kernel is exactly the corresponding image-intersection space. The raw second compound keeps only lifts antisymmetric in the two auxiliary slots. Since each $R_T$ occurs once in the crossed radical and the product commutes with auxiliary exchange, every surviving $R_T$ lift has one definite exchange sign. That sign has not yet been computed uniformly.

Consequently the exact remaining tasks are either to evaluate these exchange signs and the integer-spin zeros, or to prove an actual normal deformation that removes the relevant kernel representations while retaining their full cokernel. Neither the invertibility of the fused operator (3) nor a zero of the crossed polynomial alone is a full compound conclusion. No all-$c$ generic injection or RC theorem is claimed.
