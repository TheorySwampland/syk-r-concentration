# The distance-two normal passes through one intervening spin

Date: 2026-11-15. Status: the exact outer-band factorization below follows from the full auxiliary Hessian identity and rank-one angular selection. It retains both auxiliary exchange sectors and the whole intervening old-compound block. It is a structural constraint on the actual normal, not a proof of joint invertibility.

The [entry](../ENTRY.md) was reread in full. The [full tensor Ward theorem](full-relative-ward-normal.md) determines the same-spin and distance-one normal blocks but has an exact zero angular factor at spin distance two. This note specifies an additional actual formula for that remaining band. No finite physical parameter enumeration or numerical rank certificate is used.

## The full old compound and the angular leakage

Let $B_-,B_+$ be the actual critical body and its quadratic target, with the retained graded Frobenius pairing. Keep the complete ordered auxiliary square and its two exchange sectors:

$$
K^\pm:
\operatorname{Sym}_{\pm}^2U\otimes B_-
\longrightarrow
\operatorname{Sym}_{\pm}^2U^*\otimes B_+,
\qquad
\operatorname{Sym}_{-}^2U=\Lambda^2U,
\quad\operatorname{Sym}_{+}^2U=\operatorname{Sym}^2U.
$$

Both are restrictions of the same actual product $K=\Omega_A\Omega_B$. Let $\mathcal K=\ker K^-$ be the complete ordinary-compound kernel. Write $L_i=J_{{\rm body},i}$ for the full body angular momentum and $D_i=J_{A,i}-J_{B,i}$. These are genuine rank-one vector operators for total angular momentum. The first preserves auxiliary exchange parity; the second reverses it.

The exact auxiliary-Hessian identity from the tensor Ward note is

$$
\boxed{
N_G(X,Z)=G_{ij}\left[
\langle L_iX,K^-L_jZ\rangle
+\langle D_iX,K^+D_jZ\rangle
\right],
\quad X,Z\in\mathcal K,
}
\tag{1}
$$

for a symmetric traceless relative coefficient direction $G$. The first and second pairings use the complete antisymmetric and symmetric critical-to-target blocks, respectively. The vectors $L_iX$ and $D_iX$ need not be old kernel vectors. Formula (1) keeps that distinction.

One direct way to obtain (1) is to write the relative derivative as the sum of the two auxiliary double commutators with $K$. The terms with $K$ at an endpoint vanish on the actual kernel and cokernel. Then use

$$
J_A+J_B=J_{m total}-L
$$

and the fact that total angular momentum preserves $\mathcal K$. This leaves (1). Thus no independent entries or free equivariant tensor have replaced the original coefficient deformation.

## Exact highest-component factorization

Put $L_+=L_x+iL_y$, $D_+=D_x+iD_y$, and choose the null vector $q_+=(1,i,0)$, so

$$
G_+=q_+q_+^{\mathsf T}
$$

is a symmetric traceless coefficient matrix. Its normal is the highest spin-two component. Let

$$
Z\in\mathcal K_{T,T},
\qquad
X\in\mathcal K_{T+2,-T-2},
$$

where the second subscript is total magnetic weight and every multiplicity vector is allowed. The use of a lowest vector for $X$ is the invariant bilinear convention; a compact Hermitian convention replaces it by the corresponding highest dual vector.

Because $Z$ is a highest-weight spin-$T$ vector and $L_+,D_+$ are vector components, both $L_+Z$ and $D_+Z$ have magnetic weight $T+1$ and total spin exactly $T+1$ whenever nonzero. The vector selection range is $T-1,T,T+1$, and only its last member can have that magnetic weight.

Let $P_{T+1}^\pm$ denote the exact total-spin projections on the two complete critical exchange sectors. Since $K$ preserves total spin, only the spin-$T+1$ part of the left leakage can pair with these right leakages. Hence (1) becomes

$$
\boxed{
\begin{aligned}
N_{G_+}(X,Z)
={}&\left\langle P_{T+1}^-L_+X,
K^-_{T+1}L_+Z\right\rangle\\
&+\left\langle P_{T+1}^+D_+X,
K^+_{T+1}D_+Z\right\rangle.
\end{aligned}}
\tag{2}
$$

Here $K^\pm_{T+1}$ is the full old compound from critical spin $T+1$ to target spin $T+1$ in the stated exchange sector. No inverse or kernel projection of that block is taken.

The left vector has magnetic weight $-T-1$. Its possible total spins are $T+1,T+2,T+3$, and (2) retains precisely the first. The two displayed pairings therefore have their full invariant magnetic matching. Any absent representation component is simply zero; the formula does not assume a stable large-$h$ coupling grid.

The highest matrix element of a rank-two map $R_T\to R_{T+2}$ is nonzero for the universal Clebsch intertwiner. Consequently (2), for every pair of multiplicity vectors, determines the entire reduced distance-two normal block. Its transpose determines the reverse block. This applies also at $T=0$ when the corresponding kernel constituents exist; no invertible spin-zero self-quadrupole is assumed.

## What the identity constrains

The two terms of (2) give a precise actual factorization of the unresolved outer band through one intervening total spin. The body-angular path stays in the ordinary antisymmetric source, while the auxiliary-difference path passes through the symmetric auxiliary source. Both use the same body quotient and the same undeformed net coefficients as the original compound.

In particular, the absence of a matched kernel at spin $T+1$ does not make (2) zero: an invertible old block can still give a nonzero pairing between the two leakage images. Replacing $K^\pm_{T+1}$ by its kernel, or dropping the symmetric term, would change the normal. The compact Frobenius involution and the one-site vector signs do not give these two quadratic forms a common sign without further work.

At the [invariant scalar boundary](invariant-scalar-next-kernel.md), a canonical endpoint in $P\wedge U$ makes the complete normal vanish because that incoming bundle persists under every actual deformation. Formula (2) then says that its two leakage pairings sum to zero. It does not assert that the two terms vanish separately, and neither exchange sector can be discarded on that basis.

This factorization and the tensor Ward relation together describe the complete spin-two coupling data needed by a joint argument. The same-spin and distance-one blocks are the retained one-site vector compression with known angular factors. Every distance-two block is the explicit sum (2), rather than an arbitrary matrix, but the relative position of its two actual leakage images inside the full old blocks remains to be controlled.

For a joint normal that is singular for every relative direction, these exact block formulas must satisfy the resulting moving-kernel pencil equations simultaneously. A fixed common radical is not required, and the abstract positive-self-block counterfamily remains a warning against replacing those equations by separate sign tests. No contradiction with such a moving kernel, and no general joint-repair theorem, is proved here.
