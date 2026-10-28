# A central shift equation for the actual tau multiplier

Date: 2026-10-28. Status: the faithful multiplier-tensor model, central contiguous equation, denominator reduction, and regular-Jack exclusion below are proved; independent review is pending. They do not diagonalize the square coinvariant blocks or determine their ranks at the actual value $\tau=p+1$.

The unit [entry](../ENTRY.md) and the [hook coefficient](gaudin-hook-coefficient.md) and [hook boundary](gaudin-hook-boundary.md) notes were read in full. The inner-string eigenvalues are the input proved in [the tau-block note](gaudin-tau-block.md); their proof is not repeated here. This note follows that spectrum through the actual Boolean product, Hodge star, and outer primitive projection. No finite physical instance, parameter enumeration, or numerical rank is used.

## Setup and the inherited inner spectrum

Fix $p\ge2$, $N=3p-1$, and put

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
L=\sum_i z_i,\qquad f=\sum_i f_i,
\qquad W=(T_N)_{p-1},\qquad V=P_p(T_N).
\tag{1}
$$

The outer projection $\pi_p:(T_N)_p\to V$ is always the actual primitive projector at dimension $N$. For the parameter vector $a$, let

$$
W_a=\sum_i a_i z_i,\qquad
\mathsf P_\tau
=\sum_{j=0}^p\frac{(-1)^j}{j!(\tau)_j}L^jf^j,
\qquad
h_\tau=\mathsf P_\tau W_a^p.
\tag{2}
$$

The literal matrix under investigation is

$$
A_\tau(a):W\longrightarrow V,
\qquad
A_\tau(a)\beta=\pi_p\star(h_\tau\beta).
\tag{3}
$$

Its coefficient degree is $p$. The accepted covariant-shift argument applies to every $\tau$, so the actual coinvariant degree blocks remain the determinant target.

Write the ordinary Boolean decomposition as

$$
(T_N)_p=\bigoplus_{r=0}^{p}\mathcal L_r,
\qquad
\mathcal L_r=L^rP_{p-r}(T_N).
\tag{4}
$$

These are pairwise inequivalent irreducible $S_N$ modules. The inherited eigenvalue of (2) on $\mathcal L_r$ is

$$
\rho_r(\tau)
=\frac{(\tau-p-r)_r}{(\tau)_r}
=\prod_{s=1}^r\frac{\tau-p-s}{\tau+s-1}.
\tag{5}
$$

In particular $\mathsf P_{p+1}=\pi_p$ and $\mathsf P_\tau\to I$ as $\tau\to\infty$. On the same string, $Lf$ has eigenvalue $r(p+r)$.

For later use, (5) gives the exact contiguous relation

$$
(\tau+r)(\tau-p-r)\rho_r(\tau+1)
=\tau(\tau-p)\rho_r(\tau).
\tag{6}
$$

Thus, as a rational operator identity on $(T_N)_p$,

$$
\boxed{
\left[\tau(\tau-p)I-Lf\right]\mathsf P_{\tau+1}
=\tau(\tau-p)\mathsf P_\tau.
}
\tag{7}
$$

This is an identity of the complete inner coefficient operator. The next section determines exactly what survives when it is passed through (3).

## Faithful tensor model of the full multiplier

Define the fixed linear map

$$
\Phi:(T_N)_p\longrightarrow\operatorname{Hom}(W,V),
\qquad
\Phi(b)(\beta)=\pi_p\star(b\beta).
\tag{8}
$$

It includes the actual product, complementation, and outer projection. It is $S_N$-equivariant for the action

$$
\sigma\cdot M=\rho_V(\sigma)M\rho_W(\sigma)^{-1}
\tag{9}
$$

on the matrix space. Also, for $u\in V$,

$$
\langle u,\Phi(b)\beta\rangle
=[z_{[N]}]\,u\,b\,\beta.
\tag{10}
$$

**Theorem.** The kernel of (8) is exactly

$$
\boxed{\ker\Phi=\mathbb C L^p=\mathcal L_p.}
\tag{11}
$$

Consequently $\Phi$ is injective on every nontrivial string component $\mathcal L_r$, $0\le r\le p-1$.

**Proof.** If $b=L^p$, then $uL^p=0$ for every $u\in P_p$, whose Lefschetz length is $N-2p=p-1$. Equation (10) proves $\Phi(L^p)=0$.

For $r\le p-1$, put $k=p-r$. Choose $p$ disjoint pairs of sites and split them into a group of $k$ pairs and a group of $r$ pairs. Set

$$
b_k=\prod_{\ell=1}^{k}(z_{i_\ell}-z_{j_\ell}),
\qquad
b_r=\prod_{\ell=k+1}^{p}(z_{i_\ell}-z_{j_\ell}),
\qquad
b=L^rb_k,\qquad
u=b_kb_r.
\tag{12}
$$

The disjoint difference products are primitive, so $b\in\mathcal L_r$ and $u\in V$. Let $S$ be the union of the first $k$ pairs, and let $R$ be the $N-2p=p-1$ unpaired sites. Since each pair sum annihilates its difference,

$$
bu=(-2)^kz_S\,b_r\,L_R^r,
\qquad
L_R=\sum_{i\in R}z_i.
\tag{13}
$$

This is nonzero because $r\le|R|=p-1$, and the remaining supports are disjoint. Some coefficient of $bu$ in degree $2p$ is therefore nonzero. Multiplication by its complementary monomial $\beta\in(T_N)_{p-1}$ makes (10) nonzero.

Thus $\Phi$ is nonzero on every $\mathcal L_r$ with $r<p$. Equivariance and irreducibility make each restriction injective. Since the string types are inequivalent, their images have direct sum. The only kernel is $\mathcal L_p$. $\square$

Let

$$
\mathscr U=\operatorname{im}\Phi,\qquad
\mathscr U_r=\Phi(\mathcal L_r)\quad(0\le r<p).
\tag{14}
$$

Then

$$
\mathscr U=\bigoplus_{r=0}^{p-1}\mathscr U_r,
\qquad
\dim\mathscr U=\binom Np-1.
\tag{15}
$$

Every actual matrix $A_\tau(a)$ lies in this fixed tensor space. At $\tau=p+1$, it lies in the single summand $\mathscr U_0=\Phi(P_p)$.

Injectivity of $\Phi$ is a statement about the coefficient-to-matrix tensor. It does not say that the square matrix $\Phi(b):W\to V$ is injective for a nonzero $b$. These are different ranks.

## Exact central shift on actual matrices

For a transposition $s_{ij}$, put

$$
\mathsf T_{ij}(M)=\rho_V(s_{ij})M\rho_W(s_{ij}),
\qquad
\Omega_{\operatorname{Hom}}
=\sum_{i<j}(I-\mathsf T_{ij}),
\qquad
\mathscr J=2p^2I-\Omega_{\operatorname{Hom}}.
\tag{16}
$$

The inverse on the right in (9) has disappeared because a transposition is an involution. Formula (16) is a constant operator on the matrix space; it is not multiplication of $M$ by one fixed matrix on only one side.

On a subset monomial $z_I$ of degree $p$, the sum
$\Omega_{T_p}=\sum_{i<j}(I-s_{ij})$ has diagonal coefficient $p(N-p)$ and one negative entry for each crossing swap. Meanwhile $Lf$ has diagonal coefficient $p$ and one positive entry for each of the same swaps. Hence

$$
Lf=p(N-p+1)I-\Omega_{T_p}
=2p^2I-\Omega_{T_p}.
\tag{17}
$$

Equivariance of (8) now gives the literal intertwining relation

$$
\mathscr J\Phi=\Phi Lf.
\tag{18}
$$

Combining (7), (8), and (18) proves the promised identity for the whole actual map:

$$
\boxed{
\left[\tau(\tau-p)I-\mathscr J\right]A_{\tau+1}(a)
=\tau(\tau-p)A_\tau(a).
}
\tag{19}
$$

This retains the outer primitive projector exactly. On $\mathscr U_r$, the operator $\mathscr J$ has eigenvalue $r(p+r)$, so, if $E_r$ denotes its spectral projector on $\mathscr U$,

$$
\boxed{
A_\tau(a)
=\sum_{r=0}^{p-1}
\rho_r(\tau)\,E_r A_\infty(a).
}
\tag{20}
$$

Here $A_\infty=\Phi(W_a^p)$ is the actual singular unprojected-power matrix. The spectral projectors can be written without choosing bases:

$$
E_r
=\prod_{\substack{0\le s<p\\s\ne r}}
\frac{\mathscr J-s(p+s)I}{r(p+r)-s(p+s)}
\quad\text{on }\mathscr U.
\tag{21}
$$

Thus (20) is an exact spectral identification of the complete multiplier tensor. It is stronger than diagonalizing only the inner coefficient vector, since (11) shows precisely which tensor channels have been lost.

Two useful consequences concern the parameter dependence alone. First,

$$
\boxed{(\tau)_{p-1}A_\tau(a)\ \text{is polynomial in }\tau
\text{ of degree at most }p-1.}
\tag{22}
$$

The possible pole at $\tau=-(p-1)$ in the defining inner expression is removable for the full map: it belongs to the scalar channel killed by (11). Second, the poles of the formal inverse of the left operator in (19) occur at

$$
\tau=p+r\quad\text{or}\quad\tau=-r,
\qquad 0\le r<p.
\tag{23}
$$

In particular a naive shift across $\tau=p$ cannot transport a determinant statement to $\tau=p+1$: at that step (19) only asserts $\mathscr J A_{p+1}=0$. This selects $\mathscr U_0$ but says nothing about the rank of its individual matrices.

Even away from (23), invertibility of the operator on $\mathscr U$ in (19) does not preserve ranks of its elements as maps $W\to V$. The shift is a sum of two-sided conjugations, not an established left-right basis change. Likewise the coinvariant degree block obtained from (20) is a sum of the corresponding channel matrices, not a direct sum of their eigenvalues. The source filtration proved in [gaudin-tau-block.md](gaudin-tau-block.md) does not provide a target flag diagonalizing those sums.

There is a uniform actual illustration of this distinction. The same tau-block note proves a zero degree-one block, with an explicit polynomial kernel, at

$$
\tau_*=\frac{(p-1)^2}{p+1}.
\tag{23a}
$$

For every $p\ge2$, one has $0<\tau_*<p+1$. Hence every scalar $\rho_r(\tau_*)$ is finite and nonzero. The inner coefficient operator and its spectral transform on $\mathscr U$ are both invertible there, while the actual square multiplier is singular. This uses the saved symbolic family, not a finite-parameter rank calculation.

## Reflection and coefficient-space unitarity

Define the spectral transform on the actual multiplier space by

$$
\mathscr R_\tau=\sum_{r=0}^{p-1}\rho_r(\tau)E_r,
\qquad A_\tau=\mathscr R_\tau A_\infty.
\tag{23b}
$$

The product in (5) gives the exact parameter reflection

$$
\rho_r(p+1-\tau)=\rho_r(\tau)^{-1},
\qquad
\boxed{\mathscr R_{p+1-\tau}\mathscr R_\tau=I_{\mathscr U}},
\tag{23c}
$$

where both sides are defined and invertible. Each transposition action in (16) is selfadjoint for the Hilbert–Schmidt inner product, so $\mathscr J$ and its spectral projectors $E_r$ are selfadjoint on $\mathscr U$. On the line $\operatorname{Re}\tau=(p+1)/2$, reflection equals complex conjugation and therefore

$$
\mathscr R_\tau^*\mathscr R_\tau=I_{\mathscr U}.
\tag{23d}
$$

At the real midpoint, $\rho_r((p+1)/2)=(-1)^r$, so the transform is an orthogonal involution. These statements concern the Hilbert–Schmidt norm of matrices regarded as coefficient tensors. They do not assert that $A_{p+1-\tau}(a)$ is the matrix inverse or adjoint of $A_\tau(a)$, and they do not transport square-matrix rank. The reflected parameter of the actual value $p+1$ is the singular parameter zero, where the invertible form of (23c) is unavailable.

## Why a direct scalar shift is already incompatible with the endpoint blocks

The bottom source covariant is $L^{p-1}$. Only the primitive inner channel survives its multiplication and outer projection, giving

$$
A_\tau(L^{p-1})
=(-1)^p(p-1)!\,\pi_pW_a^p,
\tag{24}
$$

independent of $\tau$. In contrast, the inherited top block has factor

$$
\frac{\tau-1}{\tau+p-2}.
\tag{25}
$$

For $p\ge2$, (24)--(25) preclude a single scalar rescaling that identifies the entire family at consecutive parameters. The central equation (19) is therefore genuinely an equation on the matrix tensor, rather than a scalar Bernstein factor for its determinant.

The known zero top block at $\tau=1$ and the singular limit at $\tau=\infty$ remain unchanged. Formula (19) does not turn either into a nonzero determinant seed.

## A regular-Jack identification is excluded uniformly

The actual coefficient class from [the hook formula](gaudin-hook-coefficient.md) is

$$
Q_{p,\tau}(X)
=\sum_{\lambda\vdash p}
\frac{(p-\ell(\lambda))!}{(\tau)_{p-\ell(\lambda)}}m_\lambda(X),
\qquad |X|=p.
\tag{26}
$$

This coefficient is not, in general, a single Jack polynomial with a reparametrized Jack parameter.

**Theorem.** Let $p\ge4$ and let $\tau$ be finite with $(\tau)_{p-1}\ne0$. If $Q_{p,\tau}$ is a nonzero scalar multiple of a standard Jack polynomial at a regular Jack parameter, then $\tau=1$ and that polynomial is the one-row Schur function $h_p$.

**Proof.** The coefficient of $m_{(p)}$ in (26) is nonzero. Jack dominance triangularity therefore forces the Jack shape to be the single row $(p)$.

For the one-row Jack, [Stanley, Proposition 2.2(a)](https://math.mit.edu/~rstan/pubs/pubfiles/73.pdf#page=5) gives, up to a scalar independent of the partition, the monomial coefficient

$$
[m_\lambda]J_{(p)}^{(\alpha)}
\ \propto\
\prod_i\frac{\prod_{j=0}^{\lambda_i-1}(1+j\alpha)}{\lambda_i!}.
\tag{27}
$$

The exact overall normalization is irrelevant to the following ratio. For the distinct length-two partitions $(p-1,1)$ and $(p-2,2)$,

$$
\frac{[m_{(p-1,1)}]J_{(p)}^{(\alpha)}}
{[m_{(p-2,2)}]J_{(p)}^{(\alpha)}}
=
\frac{2(1+(p-2)\alpha)}
{(p-1)(1+\alpha)}.
\tag{28}
$$

Both corresponding coefficients of (26) are equal and nonzero. Thus an equality with a regular Jack polynomial makes the ratio in (28) equal to one. It follows that

$$
(p-3)(\alpha-1)=0,
$$

and hence $\alpha=1$. This conclusion also covers regular specializations of the rational formula: the two coefficients must be finite and nonzero if the asserted equality holds.

At $\alpha=1$, a one-row Jack is a scalar multiple of $h_p$, whose monomial coefficients are all equal. In (26), the ratio of the length-one and length-two coefficients is

$$
\frac{[m_{(p)}]Q_{p,\tau}}
{[m_{(p-1,1)}]Q_{p,\tau}}
=\frac{p-1}{\tau+p-2}.
\tag{29}
$$

Equality to one forces $\tau=1$. Conversely $Q_{p,1}=h_p$ by the established hook formula. $\square$

The statement concerns identities in the selected-root symmetric polynomial ring. It also applies to that coefficient in the Grassmannian coinvariant realization: at a selected $p$-subset, the first Grassmannian relation has degree $N-p+1=2p$, so no degree-$p$ relation can conceal a different Jack identification.

At the actual value $\tau=p+1$, the theorem excludes a direct single-Jack coefficient identification for every $p\ge4$. It does not exclude a Jack transform, an admissible negative-parameter branching construction, or a larger space with an additional intertwiner. Such a construction would still have to recover (3), including both the inner deformation and the outer projection. The theorem also makes no assertion about the exceptional small symbolic degrees outside its stated range; no finite-degree rank check is being substituted for that missing identification.

## Remaining spectral question

The exact data now separate two issues. The tensor family has the complete central spectrum (20) and the contiguous identity (19), while the desired determinant is the rank of each resulting square map and of its actual coinvariant degree blocks. There is no established operator on those source and target blocks whose left-right action realizes the central shift.

A successful spectral continuation would need such a block intertwiner, or a determinant/root theorem for the coupled sum in (20). Knowing all scalar $\rho_r$, the faithfulness of $\Phi$, the positivity of the hook coefficient, or the regular-Jack exclusion does not supply it. The actual value $\tau=p+1$ remains undecided.
