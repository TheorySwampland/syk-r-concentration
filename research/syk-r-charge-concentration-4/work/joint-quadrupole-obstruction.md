# Positive self blocks do not imply joint quadrupole repair

Date: 2026-11-15. Status: the uniform equivariant counterfamily below has a complete algebraic derivation, pending independent review. It is an obstruction to a proposed general inference from the [scalar self-normal theorem](scalar-normal-positive-range.md). It is not asserted to be the actual SYK normal and gives no RC counterexample.

The [entry](../ENTRY.md) was read in full. The argument keeps a symbolic family of representation degrees and uses no finite physical-parameter enumeration or numerical rank certificate. Every constituent below has spin at least four; thus excluding the exceptional spin three from the [single-spin quadrupole theorem](quadrupole-repair.md) does not remove the obstruction.

## Uniform statement

For every integer $k\ge1$, put $n=6k$ and let $S_n$ be the real homogeneous polynomials of degree $n$ in three variables. Write $Q=\sum_i x_i^2$ and $\mathcal H_L=\ker\Delta\cap S_L$. In the orthogonal Fischer decomposition, define

$$
V_n=\bigoplus_{L=4,6,\ldots,n}Q^{(n-L)/2}\mathcal H_L.
\tag{1}
$$

This is a multiplicity-free orthogonal $\operatorname{SO}_3$ representation with spins $4,6,\ldots,n$. Its dimension is $\binom{n+2}{2}-6$. Let $P_n:S_n\to V_n$ be the Fischer-orthogonal projector. For a real symmetric traceless $3\times3$ matrix $G$, set

$$
A_G=\sum_{i,j}G_{ij}x_i\partial_{x_j},\qquad
\boxed{N_G=-P_nA_G|_{V_n}.}
\tag{2}
$$

Then the following statements hold simultaneously.

* $G\mapsto N_G$ is a real symmetric, $\operatorname{SO}_3$-equivariant linear spin-two family.
* Its self block on every spin $L$ is a strictly positive scalar multiple of the usual quadrupole $\mathcal Q_G^{(L)}=\sum_{i,j}G_{ij}J_iJ_j$.
* Every $N_G$ is singular, even after complexifying all parameters.
* The family has zero common kernel.

Thus positivity of every reduced self block, multiplicity one, exclusion of spins zero and three, and collective faithfulness still do not imply a nonsingular joint member.

## Exact self block

Use Hermitian angular momentum $\mathbf J=-i\,x\times\partial$. On $\mathcal H_L$, the traceless symmetric component of $A_G$ is a spin-two tensor. This tensor type occurs once in $\operatorname{End}(\mathcal H_L)$ for $L\ge1$, so its harmonic projection is proportional to the standard quadrupole.

For $G=\operatorname{diag}(-1,-1,2)$ and the highest harmonic $(x_1+ix_2)^L$, the derivative $A_G$ has eigenvalue $-L$, whereas $\mathcal Q_G^{(L)}=3J_z^2-L(L+1)$ has eigenvalue $L(2L-1)$. Hence

$$
\boxed{\pi_LA_G|_{\mathcal H_L}
=-\frac1{2L-1}\mathcal Q_G^{(L)}.}
\tag{3}
$$

Here $\pi_L$ denotes highest-harmonic projection in $S_L$. Put $q_G=x^{\mathsf T}Gx$. For harmonic $H_L$, one has $\Delta(q_GH_L)=4A_GH_L$. The Laplacian of the $Q\mathcal H_L$ component of $q_GH_L$ is $(4L+6)$ times its harmonic coefficient. Consequently

$$
\operatorname{pr}_{Q\mathcal H_L}(q_GH_L)
=\frac{2Q}{2L+3}\pi_LA_GH_L.
\tag{4}
$$

For $a=(n-L)/2$, the actual derivative is $A_G(Q^aH_L)=2a q_GQ^{a-1}H_L+Q^aA_GH_L$. Using (3)–(4) gives the complete diagonal block of (2):

$$
\boxed{N_G\big|_{L\to L}
=\frac{2n+3}{(2L-1)(2L+3)}\mathcal Q_G^{(L)}.}
\tag{5}
$$

Every coefficient is strictly positive. The off-diagonal blocks are the actual harmonic projections of (2); they connect neighboring spins differing by two and are not selected independently.

With the positive Fischer product, $(x_i\partial_{x_j})^*=x_j\partial_{x_i}$. Thus $A_G$ and its orthogonal compression are self-adjoint for symmetric $G$. Rotation covariance is literal, since $P_n$ commutes with rotations. This proves the first two assertions.

## A kernel for every diagonal parameter

Consider the single polynomial

$$
p_k=(x_1x_2x_3)^{2k}\in S_{6k}.
\tag{6}
$$

It is invariant under coordinate permutations and independent coordinate sign changes. Its harmonic spin-two projection is zero: an invariant quadratic is a multiple of $Q$, while an invariant harmonic quadratic vanishes. The harmonic projectors commute with these orthogonal transformations. Accordingly

$$
\boxed{p_k=a_kQ^{n/2}+w_k,\qquad w_k\in V_n,\qquad w_k\ne0.}
\tag{7}
$$

The nonzero assertion follows because $p_k$ is not radial: it vanishes on each coordinate plane, whereas a nonzero power of $Q$ does not. Its scalar coefficient is also nonzero by averaging $p_k\ge0$ on the sphere, although only $w_k\ne0$ is needed.

For diagonal traceless $G=\operatorname{diag}(\lambda_1,\lambda_2,\lambda_3)$, one has $A_Gp_k=2k(\lambda_1+\lambda_2+\lambda_3)p_k=0$. But

$$
A_G(Q^{n/2})=nQ^{n/2-1}q_G
$$

lies entirely in the discarded spin-two component. Projecting the differentiated equation (7) therefore gives

$$
\boxed{N_Gw_k=0}
\tag{8}
$$

for every diagonal traceless parameter. The same nonzero vector works throughout that diagonal two-plane.

Every real symmetric $G$ is conjugate to such a diagonal matrix by an orientation-preserving orthogonal transformation. Covariance transports $w_k$ to a nonzero kernel vector for every real $G$. Since the determinant is polynomial in the five independent real parameters, its vanishing on the whole real vector space is a polynomial identity after complexification. Thus every complex $N_G$ is singular too.

## The common radical is zero

The common kernel $\bigcap_G\ker N_G$ is rotation invariant. Since (1) is multiplicity free, a nonzero common kernel would contain an entire spin summand $\mathcal H_L$. Equation (5) would then make every quadrupole on that summand zero, contradicting its nonzero axial highest value $L(2L-1)$. Therefore

$$
\boxed{\bigcap_G\ker N_G=0.}
\tag{9}
$$

The persistent kernel depends on the parameter's eigenframe. Equations (8)–(9) retain that motion explicitly; a kernel at every parameter is not a fixed common kernel.

## Consequence for the actual normal route

The [scalar one-site formula](scalar-one-site-vector.md) and its [definite self-normal range](scalar-normal-positive-range.md) remain valid actual results. This counterfamily shows why they cannot be followed by a general theorem asserting joint injection from positive self coefficients and the absence of spin three alone. The additional absence of a common radical is insufficient as well.

This family is not identified with any actual SYK compound normal. It neither disproves a joint-repair theorem using the specific off-diagonal coefficients of that normal nor rules out the uniform spin-gap route. A successful continuation must control those actual cross-spin entries, prove a sufficient gap, or find a further property excluding the mechanism (7)–(8).
