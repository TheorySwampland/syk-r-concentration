# The complete higher-label source has closed orbital coefficients

Date: 2026-11-15. Status: the complete harmonic decomposition and all Fischer-converted coefficients below have uniform derivations, pending independent review. They evaluate the transformed source in the proved higher-label next-kernel inclusion. The subsequent coefficient-space projection and actual body inverse remain part of the one-site contraction problem; no sign of a higher-label Gram or vector scalar is inferred from these source coefficients.

The [entry](../ENTRY.md) was reread in full. The actual source is fixed by [the higher-label inclusion theorem](higher-label-next-embedding.md), and the Fischer normalization is the one in [the complete spherical pairing](body-spherical-pairing.md). No finite physical-parameter enumeration or numerical rank certificate is used.

## Complete source decomposition

Fix

$$
s\ge0,\qquad c\ge1,\qquad
h\ge\max\{2,s+2c-1\},\qquad
m=s+c,\qquad n=h+m.
$$

A parameter constituent is indexed by $0\le a\le s$, with

$$
j=h+s-2a,\qquad b=a-s-1.
$$

For null vectors $\eta,\xi\in\mathbb C^3$, use the coherent parameter

$$
R=Q^a(\eta\cdot x)^j,
\qquad Q=x\cdot x,
$$

and abbreviate

$$
u=\xi\cdot x,\qquad v=\eta\cdot x,\qquad w=\xi\cdot\eta.
$$

For nonnegative $p,q$, let

$$
\boxed{
\mathcal H_{p,q}
=\sum_{r=0}^{\min(p,q)}
\frac{(-1)^r p_{\underline r}q_{\underline r}}
{2^r r!(p+q-\tfrac12)_{\underline r}}
Q^r w^r u^{p-r}v^{q-r}.
}
\tag{1}
$$

This is the degree-$p+q$ harmonic projection of $u^pv^q$. The subscript underline denotes a falling factorial; a zeroth falling factorial is one.

The actual source in the higher-label inclusion is

$$
F_R=Q^{m+1}\operatorname{STF}
\left[\partial^{\otimes c}(Q^{-s-1}R)\right].
$$

Its contraction against the null tensor has the full decomposition

$$
\boxed{
\xi^{\otimes c}:F_R
=\sum_{k=0}^{c}d_k\,
Q^{a+k}w^k\mathcal H_{c-k,j-k},
}
\tag{2}
$$

with exact coefficients

$$
\boxed{
d_k
=2^{c-k}\binom ck\,
 j_{\underline k}\,b_{\underline{c-k}}
\frac{(j+b+\tfrac12)_{\underline k}}
{(j+c-k+\tfrac12)_{\underline k}}.
}
\tag{3}
$$

The orbital harmonic degrees are precisely

$$
\ell_k=j+c-2k,\qquad0\le k\le c.
\tag{4}
$$

Every one of these $c+1$ components is present in the physical range. The null tensor removes the trace corrections of the generator tensor but removes no orbital component of the actual source. Coherent null powers span the whole parameter representation, and null tensor tests determine every symmetric trace-free generator tensor. Thus (2)–(3) determine the complete equivariant source map on that parameter constituent.

## Exact Fischer-converted source

On a degree-$n$ component $Q^r g_{n-2r}$ with $g_{n-2r}$ harmonic, the retained Fischer-to-sphere conversion is

$$
\mathcal J_n(Q^rg_{n-2r})
=2^n r!\left(\frac32\right)_{n-r}Q^rg_{n-2r}.
$$

Therefore the full transformed source is

$$
\boxed{
\xi^{\otimes c}:\mathcal J_nF_R
=\sum_{k=0}^{c}\widehat d_k\,
Q^{a+k}w^k\mathcal H_{c-k,j-k},
\qquad
\widehat d_k
=2^n(a+k)!\left(\frac32\right)_{n-a-k}d_k.
}
\tag{5}
$$

On the unit sphere the displayed powers of $Q$ equal one. Equations (1), (3), and (5) contain only explicit factorials and finite sums, with no undetermined harmonic projection or source normalization.

It is sometimes convenient to factor out the scalar conversion of the original parameter,

$$
C_{h,s,a}=2^{h+s}a!\left(\frac32\right)_{h+s-a}.
$$

Then

$$
\boxed{
\widehat d_k
=C_{h,s,a}\,2^c(a+1)_k
\left(h+s-a+\frac32\right)_{c-k}d_k,
}
\tag{6}
$$

where unadorned parentheses denote rising factorials. This displays the common scalar normalization separately from the rank-$c$ orbital coefficients.

## Harmonic product lemma

For null $\xi,\eta$, direct differentiation gives

$$
\Delta^r(u^pv^q)
=2^r p_{\underline r}q_{\underline r}
 w^r u^{p-r}v^{q-r}.
$$

Substituting this in the three-dimensional harmonic projector proves (1). There is also the exact inverse decomposition

$$
\boxed{
u^pv^q
=\sum_{r=0}^{\min(p,q)}
\frac{p_{\underline r}q_{\underline r}}
{2^r r!(p+q-r+\tfrac12)_{\underline r}}
Q^rw^r\mathcal H_{p-r,q-r}.
}
\tag{7}
$$

To prove its coefficient, apply $\Delta^r$ and then harmonic projection of degree $p+q-2r$. All terms with a smaller radial power have already been killed; all terms with a larger radial power have zero highest harmonic projection. The surviving radial factor has Laplacian coefficient

$$
4^rr!(p+q-2r+\tfrac32)_r
=4^rr!(p+q-r+\tfrac12)_{\underline r}.
$$

Comparing with the preceding explicit derivative gives (7). This proves the complete product decomposition without a finite-degree table.

## Derivation of every source coefficient

Since $Q(\xi)=0$,

$$
D_\xi Q=2u,\qquad D_\xi u=0,
\qquad D_\xi v=w.
$$

The literal null contraction of the source therefore expands as

$$
\begin{aligned}
\xi^{\otimes c}:F_R
&=Q^{m+1}D_\xi^c(Q^bv^j)\\
&=\sum_{r=0}^{c}
\binom cr 2^{c-r}b_{\underline{c-r}}j_{\underline r}
Q^{a+r}w^r u^{c-r}v^{j-r}.
\end{aligned}
\tag{8}
$$

All exponents are nonnegative after the compensated derivative. Insert (7) into each product in (8). Collecting the coefficient of $Q^{a+k}w^k\mathcal H_{c-k,j-k}$ gives

$$
2^{c-k}\binom ck j_{\underline k}b_{\underline{c-k}}
\sum_{t=0}^{k}
\binom kt\frac{(b-c+k)_{\underline t}}
{(j+c-2k+\tfrac32)_t}.
\tag{9}
$$

The remaining sum is a terminating Vandermonde sum. Indeed
$\binom kt(b-c+k)_{\underline t}=(-k)_t(c-b-k)_t/t!$,
so its exact value is

$$
\begin{aligned}
\sum_{t=0}^{k}
\frac{(-k)_t(c-b-k)_t}
{t!(j+c-2k+\tfrac32)_t}
&=\frac{(j+b-k+\tfrac32)_k}
{(j+c-2k+\tfrac32)_k}\\
&=\frac{(j+b+\tfrac12)_{\underline k}}
{(j+c-k+\tfrac12)_{\underline k}}.
\end{aligned}
\tag{10}
$$

The finite identity follows, for example, by coefficient extraction from two binomial expansions; no convergence assumption is needed. Substitution of (10) into (9) proves (3), and hence the complete source identity (2). Equation (5) then follows by the exact positive Fischer factors on the already separated orbital harmonics.

## Nonzero coefficient and exact sign

The physical inequalities imply

$$
j\ge h-s\ge2c-1\ge c,
\qquad b=a-s-1\le-1,
\qquad j+b+\tfrac12=h-a-\tfrac12.
$$

For $0\le k\le c$, every factor of
$j_{\underline k}$ and $(j+b+\tfrac12)_{\underline k}$ is strictly positive. The denominator in (3) is also strictly positive; its smallest possible factor is $j+c-2k+3/2>0$. Finally $b_{\underline{c-k}}$ has sign $(-1)^{c-k}$ and is nonzero. Consequently

$$
\boxed{d_k\ne0,\qquad\widehat d_k\ne0,
\qquad \operatorname{sgn}d_k
=\operatorname{sgn}\widehat d_k=(-1)^{c-k}.}
\tag{11}
$$

This is a sign statement for the chosen real orbital normalization, not for the Frobenius norm of the embedded next kernel. Distinct orbital bands are orthogonal under the componentwise compact spherical product before multiplication by the auxiliary Pfaffian vector. That orthogonality does not remove their subsequent coupling through the full body matrix weight.

## The complete output placement

Let $G_R=P_h(\partial)F_R$, and let $\Pi_m$ be the componentwise spherical projection onto the harmonic degrees $m,m-2,\ldots$ in generator-valued polynomials. The same exact Fischer adjoint argument as at label two gives

$$
\boxed{
\mathcal J_mG_R
=\Pi_m\left[P_h\,\mathcal J_{h+m}F_R\right].
}
\tag{12}
$$

Equation (5) now makes the input of this projection fully explicit in all $c+1$ orbital components. The product with $P_h$ and the degree cutoff in (12) are retained. In particular, an individual source component in (5) is not asserted to survive the cutoff independently or to give an independent body response.

The actual middle representative uses the proven full body pairing and [its constrained spherical inverse](body-spherical-inverse.md). That theorem applies to the full output (12), which satisfies the complete Cartan-annihilator condition, and proves that pointwise multiplication by $W_{s,c}^{-1}$ gives a degree-$m$ polynomial representative of the actual quotient inverse. No such claim is needed for isolated components of (5). The alternating source signs in (11) still do not determine the higher-label scalar contraction signs.

The remaining scalar calculation is the contraction of that complete output against the actual inverse body pairing, including its helicity weights and all orbital mixing. Equations (1)–(12) remove the former unspecified transformed-source coefficients from that calculation, without claiming a higher-label one-site Gram theorem or compound injection.
