# Symplectic incidence for the second Wick block

Date: 2026-10-27. Author: Lacia research team. Status: an exact full-map linearization and an explicit residual map for the split core, awaiting independent review. No nonsingularity or small-corank bound for $M_2$ is asserted.

The [unit entry](../ENTRY.md) was reread in full. This note concerns the actual second compound of one skew matrix of body two-forms. It uses no finite instance, enumeration, or numerical rank certificate. The new split-core family and its all-block Schur reduction are recorded separately in [the split-core note](20261027-critical-split-core-schur.md).

Let $q\ge5$ be odd, $\dim A=q$, $\dim B=2q$, and $d=q-2$. Write $R_j=\Lambda^jB$. All products below are actual exterior products. Fix a body volume functional.

## Exact symplectic Gram identity

Encode a source in $\Lambda^2A\otimes R_d$ by a skew matrix $\Xi=(\xi_{ij})$ with entries in $R_d$, using $\xi_{ij}$ for $i<j$ as its source coordinates. For an arbitrary skew two-form matrix $\beta$, define the linear map
\[
\mathcal L_\beta:\Lambda^2A\otimes R_d
\longrightarrow\operatorname{End}(A)\otimes R_q,
\qquad
\mathcal L_\beta(\Xi)=\Xi\beta.
\tag{1}
\]
The target has the fixed nondegenerate alternating form
\[
\Omega(T,S)=\operatorname{top}_B\operatorname{Tr}(TS).
\tag{2}
\]
Indeed, the carrier trace pairing is symmetric and nondegenerate, while the middle-body pairing on $R_q$ is alternating and nondegenerate because $q$ is odd.

With the second-compound convention
\[
\mathcal M_\beta(\Xi,\Eta)
=\operatorname{top}_B\sum_{i<j,\ k<l}
\xi_{ij}(\beta_{ik}\beta_{jl}-\beta_{il}\beta_{jk})\eta_{kl},
\]
one has the exact identity
\[
\boxed{\qquad
\mathcal M_\beta(\Xi,\Eta)
=\tfrac12\Omega(\mathcal L_\beta\Xi,\mathcal L_\beta\Eta).
\qquad}
\tag{3}
\]
To check the coefficient, expand $\operatorname{Tr}(\Xi\beta\Eta\beta)$ and antisymmetrize in both carrier pairs. The resulting unrestricted sum is twice the second-compound pairing. The body entries of $\beta$ have even degree, so these reorderings introduce no extra body sign. The fixed common sign of the Wick block does not affect any kernel statement.

Let $I_\beta=\operatorname{im}\mathcal L_\beta$. Pullback of a nondegenerate alternating form gives the exact sequence
\[
0\longrightarrow\ker\mathcal L_\beta
\longrightarrow\operatorname{rad}\mathcal M_\beta
\longrightarrow I_\beta\cap I_\beta^{\perp_\Omega}
\longrightarrow0.
\]
Consequently,
\[
\boxed{\qquad
\operatorname{corank}M_2(\beta)
=\dim\ker\mathcal L_\beta
+\dim(I_\beta\cap I_\beta^{\perp_\Omega}).
\qquad}
\tag{4}
\]
This separates linear injectivity from the remaining symplectic incidence problem. Neither factor is replaced by generic position in an unrestricted Grassmannian.

The orthogonal complement in (4) also has a direct exterior description:
\[
I_\beta^{\perp_\Omega}
=\{T\in\operatorname{End}(A)\otimes R_q:
\beta T+T^{\mathsf T}\beta=0\}.
\tag{5}
\]
For proof, pair $\Xi$ with $\beta T$ under the trace. Vanishing for all skew $\Xi$ means that $\beta T$ is symmetric; since $\beta^{\mathsf T}=-\beta$, this is exactly (5). Poincaré duality in body degrees $d,q+2$ makes the statement an equality of actual maps. Applying (5) to $T=\Xi\beta$ yields
\[
\boxed{\qquad
\Xi\in\ker M_2(\beta)
\quad\Longleftrightarrow\quad
\beta\Xi\beta=0.
\qquad}
\tag{6}
\]

Injectivity of $\beta:A\otimes R_d\to A^*\otimes R_q$ implies injectivity of (1), by applying it to each row of $\Xi$. It does not imply that the intersection in (4) vanishes. The established [column-syzygy obstruction](20261027-critical-wick-column-syzygy-propagation.md) remains in force; its propagated second-block vectors can correspond to nonzero vectors in this symplectic intersection.

## Split core and its actual inverse

Put $q=2m+1$ and $A=A'\oplus\mathbb Ca_q$, with $\dim A'=2m$. Consider
\[
\beta=\begin{pmatrix}K&v\\-v^{\mathsf T}&0\end{pmatrix},
\qquad
K=\operatorname{diag}(J\omega_1,\ldots,J\omega_m),
\qquad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\tag{7}
\]
where the $\omega_i$ and all components of $v$ are actual two-forms on $B$.

Assume that every occurring product map
\[
\omega_i\omega_j\wedge-:R_d\longrightarrow R_{q+2}
\tag{8}
\]
is an isomorphism, including $i=j$. This is a nonempty open condition: setting every $\omega_i$ equal to one symplectic form gives ordinary Lefschetz isomorphisms, as used in the split-core note. Distinct forms can be chosen in the same open.

Under (8), the map on skew $2m$-by-$2m$ source matrices
\[
\mathcal C_K:U\longmapsto KUK
\tag{9}
\]
is an isomorphism from $\Lambda^2A'\otimes R_d$ to its degree-$q+2$ target. In carrier coordinates it permutes each pair of indices to their pairmates and multiplies by the corresponding product in (8), with its fixed sign. Thus (9) is the actual full core inverse required below.

Every single multiplication $\omega_i:R_d\to R_q$ is injective: a vector killed by it is also killed by its square, contradicting (8).

## Explicit full residual map

Write a full skew source matrix as
\[
\Xi=\begin{pmatrix}U&x\\-x^{\mathsf T}&0\end{pmatrix},
\qquad x\in A'\otimes R_d.
\]
The core part of the kernel equation (6) is
\[
KUK-vx^{\mathsf T}K-Kxv^{\mathsf T}=0.
\]
Thus it determines a unique actual correction
\[
U_x=\mathcal C_K^{-1}
\bigl(vx^{\mathsf T}K+Kxv^{\mathsf T}\bigr).
\tag{10}
\]
The expression inside the inverse is skew, as required. The remaining upper-right column of $\beta\Xi\beta$ is
\[
\boxed{\qquad
\mathcal S_{K,v}(x)
=KU_xv-v(x^{\mathsf T}v)
\in A'^*\otimes R_{q+2}.
\qquad}
\tag{11}
\]
The bottom-right entry is $-v^{\mathsf T}U_xv=0$, because $U_x$ is skew and the entries of $v$ commute. The lower-left column is determined by skew symmetry. Therefore no other equations remain:
\[
\boxed{\qquad
\ker M_2(\beta)
=\left\{
\begin{pmatrix}U_x&x\\-x^{\mathsf T}&0\end{pmatrix}:
x\in\ker\mathcal S_{K,v}\right\},
\qquad
\operatorname{corank}M_2(\beta)=\dim\ker\mathcal S_{K,v}.
\qquad}
\tag{12}
\]
This is the complete residual map on $(q-1)\binom{2q}{q-2}$ source dimensions. It is quadratic in the free row $v$. Every inverse in (10) is an inverse between the displayed finite body degrees. No two-form is inverted as an element of the exterior algebra.

Formal localization would miss precisely this issue: over a ring where the $\omega_i$ were invertible, the usual carrier elimination would make the corresponding residual compound zero. In (10), the inverses of the product wedge maps do not generally commute with multiplication by $v$. Their retained commutator contributions constitute the map (11).

## Residual symplectic embedding

There is no linear-kernel loss in the Gram map (1) for the entire family (7), regardless of $v$. Indeed,
\[
\Xi\beta=
\begin{pmatrix}
UK-xv^{\mathsf T}&Uv\\
-x^{\mathsf T}K&-x^{\mathsf T}v
\end{pmatrix}.
\]
If this vanishes, its last row and the injectivity of every $\omega_i:R_d\to R_q$ first force $x=0$. Then $UK=0$ forces $U=0$ entrywise. Hence
\[
\ker\mathcal L_\beta=0
\quad\text{for every free row }v\text{ under assumption (8)}.
\tag{13}
\]

Let $I_0$ be the Gram image of the core source $\Lambda^2A'\otimes R_d$. Its restriction of $\Omega$ is nondegenerate by (3) and (9). Define the corrected residual image by
\[
N_{K,v}(x)
=\begin{pmatrix}U_x&x\\-x^{\mathsf T}&0\end{pmatrix}\beta.
\tag{14}
\]
Equation (10) is exactly the condition that (14) lie in $I_0^{\perp_\Omega}$. Its last row is $(-x^{\mathsf T}K,-x^{\mathsf T}v)$, so the same argument shows that $N_{K,v}$ is injective for every $v$.

The exact Schur form is the pullback of $\tfrac12\Omega$ by (14). Consequently (12) has the equivalent incidence expression
\[
\boxed{\qquad
\operatorname{corank}M_2(\beta)
=\dim\bigl(
\operatorname{im}N_{K,v}
\cap(\operatorname{im}N_{K,v})^{\perp_{\Omega|I_0^\perp}}
\bigr).
\qquad}
\tag{15}
\]
Thus the unresolved issue for this family is entirely symplectic nondegeneracy of an explicitly embedded residual space. Its linear embedding is already proved. At $v=0$, that image is wholly isotropic and (11) is zero, so injectivity of (14) alone supplies no rank estimate.

The exact remaining target is to choose actual $\omega_i,v$ satisfying (8) for which the map (11) has small kernel, or to prove a further obstruction to its rank. No such choice or obstruction is established here. In particular, the nonsingular core, the injective Gram map, and the injective corrected residual map are not asserted to make the full second block nonsingular.
